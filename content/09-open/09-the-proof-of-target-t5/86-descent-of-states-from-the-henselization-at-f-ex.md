---
title: "Descent of states from the henselization at F_ex"
nodes: []
sources: [EP, Mat, Lan02, Stacks, EGA4]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Descent of states from the henselization at $F_{ex}$

Section 9.85 proved a weak form of M at the field $F_{ex}$. Each finite problem of monomialization of $F_{ex}$ is solved by a state of some finite extension $F(r_n)$ of $F_{ex}$ inside the henselization (Corollary 9.85.15 and Remark 9.85.16). This weak form is M$^h$($F_{ex}$) of Definition 9.85.13. What is left is to bring these states down to $F_{ex}$. Section 9.85 asked this as Question 9.85.25: does M$^h$($F$) imply M($F$)? At $F_{ex}$ a positive answer is equivalent to M($F_{ex}$) (Remark 9.85.26, item 2). This section studies that descent.

We give four answers. They do not decide the question, but they make it precise.

1. Under M($F$), every state of every finite extension of $F$ inside $F^h$ lies inside the henselization of a state of $F$, with matching parameters (Theorem 9.86.3). So M($F$) is equivalent to the statement that these states descend in this sense (Corollary 9.86.4).
2. Question 9.85.25 for a field $F$ is the descent of states SD of Definition 14.17.13, for all finite extensions of $F$ inside $F^h$ (Proposition 9.86.6). In general this question contains an open case of local uniformization: the Kummer test fields of Section 14.17 have M$^h$ (Proposition 9.86.7).
3. A state whose ring is the local ring of an isolated chart, in the sense of Theorem 14.15.6, descends to a state of $F$ that solves the same problems (Proposition 9.86.8).
4. At $F_{ex}$, the level $n$ at which a problem is solved depends only on the degree of the problem (Theorem 9.86.15). The extension $F(r_n)/F_{ex}$ is split at $\nu$, and the obstacle to the descent sits at its other places, the conjugate places (Proposition 9.86.9 and Remark 9.86.10). Section 9.87 shows that this obstacle is a lower bound on $\nu(\pi)$, removes it with fine special states, and reduces the isolation of a fine special state to a residue condition.

Part F looks at what a counterexample to Question 9.85.25 must look like.

This section does not decide M($F_{ex}$).

### Setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. We use the valued function fields of Definition 3.45.1, and the property M of Definition 3.45.3.

States. A state of a valued function field $(F, \nu)$ over $k$ is a pair $(A, D)$ as in Definition 3.45.2. The ring $A$ is a regular local ring, essentially of finite type over $k$, with fraction field $F$, and dominated by $\nu$: $\mathfrak{m}_F \cap A = \mathfrak{m}_A$, where $\mathfrak{m}_F$ is the maximal ideal of the valuation ring $\mathcal{O}_F$. The set $D$ is a part of a regular system of parameters of $A$. A monomial of $(A, D)$ is an element $v\,x^a$ with $v \in A^\times$, $x$ the family of the elements of $D$, and $a$ an integer vector. For $a, b \in F^\times$ we say that $a$ divides $b$ in $A$ if $b/a \in A$. A state $(A', D')$ is later than $(A, D)$ if $A \subseteq A'$ and each element of $D$ is a monomial of $(A', D')$. We use the three rules of Definition 3.45.2.

- (U) An element $x \in A$ with $\nu(x) = 0$ is a unit of $A$.
- (C) If $a, b \in F^\times$ are comparable for divisibility in $A$ and $\nu(a) \le \nu(b)$, then $a$ divides $b$. In particular an element $x$ with $\nu(x) \ge 0$ that is comparable with $1$ lies in $A$.
- (D) If $A \subseteq A'$ are local rings dominated by $\nu$, then $A^\times \subseteq A'^\times$. So a monomial of $(A, D)$ is a monomial of $(A', D')$ when $(A', D')$ is later than $(A, D)$.

The henselization. We write $F^h$ for the henselization of $F$ (Section 3.45, fact (a)). It is a separable algebraic and immediate extension of $F$. For a normal local domain $S \subseteq \mathcal{O}_F$, essentially of finite type over $k$, with fraction field $F$ and dominated by $\nu$, Lemma 3.45.7, part 1, views the henselization $S^h$ as a subring of $\mathcal{O}_{F^h}$. The map $S^h \to \mathcal{O}_{F^h}$ is local, so $\mathfrak{m}_{S^h} = \mathfrak{m}_{F^h} \cap S^h$ (Step 3 of the proof of Lemma 3.45.7). Put
$$\operatorname{Ext}(F) = \{G : F \subseteq G \subseteq F^h,\ G/F \text{ finite}\},$$
each $G$ with the restriction of the valuation of $F^h$. Each $G \in \operatorname{Ext}(F)$ is a valued function field over $k$, and $F^h$ is a henselization of $G$ (Corollary 14.15.4). So $G^h = F^h$, and $\operatorname{Ext}(G) \subseteq \operatorname{Ext}(F)$.

Problems. A problem of $F$ is a triple $(A_0, D_0, \Sigma)$ with $(A_0, D_0)$ a state of $F$ and $\Sigma \subseteq F^\times$ finite. A state $(R, D)$ of a field $G \in \operatorname{Ext}(F)$ solves it if $A_0 \subseteq R$, each element of $D_0$ and of $\Sigma$ is a monomial of $(R, D)$, and $\Sigma$ is totally ordered by divisibility in $R$. For $G = F$ this says that $(R, D)$ is later than $(A_0, D_0)$, with the conditions on $\Sigma$. So M($F$) says: $F$ has a state, and each problem of $F$ is solved by a state of $F$. For $F$ of rank one, M$^h$($F$) of Definition 9.85.13 says: $F$ has a state, and each problem of $F$ is solved by a state of some $G \in \operatorname{Ext}(F)$.

Scope. Definition 9.86.1, Lemma 9.86.2, Theorem 9.86.3, Proposition 9.86.6 in its family form, and Proposition 9.86.8 hold for every valued function field over $k$. The statements that use M$^h$ are for rank one, as Definition 9.85.13 is.

Hasse derivatives. For a polynomial $P$ over a field and $i \ge 0$, the Hasse derivative $P^{[i]}$ is defined by $P(X + W) = \sum_{i \ge 0}P^{[i]}(X)W^i$, as in Section 3.45.

The field $F_{ex}$. We use Setting 9.71.6 with its choices (a) to (h): $m \ge 2$, $\Gamma = \bigoplus_i\mathbb{Z}\gamma_i$, $\mathbb{M} = k((t^{\mathbb{Q}\Gamma}))$, $x_i = t^{\gamma_i}$, $K_0 = k(x)$, $E = K_0(t_1)$, $U = K_0(t_2) = k(x, t_2)$ and $F = F_{ex} = K_0(t_1, t_2)$. Henselizations and algebraic closures are taken in $\mathbb{M}$. We write $N(U) = h(U)$, $U^{ac}$ for the algebraic closure of $U$ in $\mathbb{M}$, $A(U)$ for the set of the elements of $F^h$ that are algebraic over $U$, and $L_{t_2}$ for the closure of $U$ in $\mathbb{M}$ (Definition 9.8.1). From Step 8 of the proof of Theorem 9.71.8 we use the polynomials $A^{(j,n)}$, $S_{n,j}$, $R_n$ and $D_n$, the elements $r_n$ and $b_n = S_{n,0}(r_n)$, and the group $W_n$ of the roots of $D_n$. For $n \ge 1$ we put $P = P_n = A^{(0,n)}$, $V_n = U(r_n)$ and $G_n = F(r_n)$.

We use these facts on $F_{ex}$.

- (T1) $t_1$ is transcendental over $U$, and $F = U(t_1)$, since $\operatorname{trdeg}_kF = m + 2$ and $\operatorname{trdeg}_kU = m + 1$ (Setting 9.71.6 and the paragraph "At $F_{ex}$" after Setting 9.85.11).
- (T2) For $n \ge 2$, $h(K_0(r_n)) = N(U)(r_n)$, and this extension of $N(U)$ is separable and immediate of degree $Q_n/q_1$ (Theorem 9.71.9, part 2).
- (T3) $t_1$ is transcendental over $L_{t_2}$ (Theorem 9.71.9, part 4).
- (T4) The $N(U)$-conjugates of $b_n$ are the elements $b_n + P(w)$ with $w \in W_n$, and distinct $w$ give distinct conjugates (Theorem 9.71.10, part 1, and Step 3 of its proof, which gives $W_n \cap Z_n = \{0\}$ for the group $Z_n$ of the roots of $P$). Also $\nu(t_1 - b_n) = n\zeta + \theta_n + \sigma_{n+1}$ (Theorem 9.71.10, part 2), and $\nu(P(w)) < \nu(t_1 - b_n)$ with $P(w) \ne 0$ for $w \in W_n \setminus \{0\}$ (Step 5 of that proof). The polynomial $R_n(X) - t_2 = D_n(X) + R_n(0) - t_2 \in U[X]$ is monic and separable, with the roots $r_n + w$, $w \in W_n$, and $|W_n| = Q_n/q_1$ (Step 6 of that proof).
- (T5) $t_2 = R_n(r_n)$, so $K_0(r_n) = V_n$, and $r_n \in A(U) \subseteq F^h$. Also $S_{n,0}(X + Y) = S_{n,0}(X) + P(Y)$, and $r_1 = t_2$, so $G_1 = F$ (Step 8 and Step 10 of the proof of Theorem 9.71.8).
- (T6) M($V_n$) holds, $F$ has a state, M$^h$($F$) holds, and every problem of $F$ is solved by a state of $G_n$ for some $n$, of the special form of Theorem 9.85.14 with $V = V_n$ (Corollary 9.85.15 and Remark 9.85.16).
- (T7) $G_n = E(r_n) = K_0(t_1, r_n)$ lies in $F^h$, it is finite over $F$, and M($G_n$) holds if and only if M($F$) holds (Corollary 9.79.15). For $\eta \in F^h$ with $F \subseteq E(\eta)$, M($E(\eta)$) implies M($F$) (Theorem 9.79.14).

### Part A. Descendable states

Lemma 9.85.23 brings a state down from $G \in \operatorname{Ext}(F)$ to $F$ when the state of $G$ is the étale ring $R'_G$ over a state $(S, D)$ of $F$. That is a strong condition: the state upstairs must be exactly this ring. We weaken it. We only ask that the ring upstairs lies in $S^h$, and that its parameters are units of $S^h$ times monomials of $(S, D)$. This weaker condition still lets the state descend, and it is the condition that M($F$) always gives.

**Definition 9.86.1 (descendable states).** Let $(F, \nu)$ be a valued function field over $k$, let $G \in \operatorname{Ext}(F)$, let $(R, D)$ be a state of $G$, and let $(S, D_S)$ be a state of $F$. We say that $(R, D)$ is $F$-descendable by $(S, D_S)$ if $R \subseteq S^h$ inside $\mathcal{O}_{F^h}$, and each $d \in D$ is $d = u\,y$ with $u \in (S^h)^\times$ and $y$ a monomial of $(S, D_S)$. We say that $(R, D)$ is $F$-descendable if it is $F$-descendable by some state of $F$.

Status: a definition of this project from the desc research notes, checked by the referee report on them, which found it correct.

Lean: `Singularity.T5DescentStates.IsDescendableBy` (tamnd/singularity-lean#1169), with any $k$-subalgebra $H$ of $\Omega$ in place of $S^h$: $R \subseteq H$, and each $d \in D$ is $d = u\,y$ with $u \ne 0$, $u, u^{-1} \in H$ and $y$ a monomial of $(S, D_S)$. `Singularity.T5DescentStates.IsDescendable` is the second part, with `hens S` in place of $S^h$ for a map `hens` (see the Lean line of Corollary 9.85.24). The Lean definitions are for any field $G$ between $F$ and $\Omega$. The paragraph after the definition is not in Lean: Lean does not prove that $(R'_G, D_S)$ is a state of $G$.

Let $(R, D)$ be $F$-descendable by $(S, D_S)$. Then $G$, the fraction field of $R$, lies in the fraction field of $S^h$. So the ring $R'_G$ of Lemma 3.45.7 for $S$ and $G$ is defined. By part 4 of that lemma, $R'_G = S^h \cap G$. By parts 2 and 5, $(R'_G, D_S)$ is a state of $G$, since $S$ is regular. This is the étale state of Lemma 9.85.23.

**Lemma 9.86.2 (descendable means below the étale state).** Let $(F, \nu)$ be a valued function field over $k$, let $G \in \operatorname{Ext}(F)$, let $(R, D)$ be a state of $G$, and let $(S, D_S)$ be a state of $F$ such that $G$ lies in the fraction field of $S^h$. Then $(R, D)$ is $F$-descendable by $(S, D_S)$ if and only if the state $(R'_G, D_S)$ of $G$ is later than $(R, D)$.

Status: a result of this project from the desc research notes, checked by the referee report on them, which found it correct. It rests on Lemma 3.45.7, parts 2, 4 and 5.

Lean: `Singularity.T5DescentStates.isDescendableBy_iff` (tamnd/singularity-lean#1169), with any $k$-subalgebra $H$ of $\Omega$ with $S \subseteq H$ in place of $S^h$, and with the elements of $D$ and of $D_S$ not zero. It states that $(R, D)$ is $F$-descendable by $(S, D_S)$ if and only if $R \subseteq R'_G = H \cap G$ and each element of $D$ is a monomial of $(R'_G, D_S)$. The form with states is `Singularity.T5DescentStates.isDescendableBy_iff_isLaterState`. It takes the claim that $(R'_G, D_S)$ is a state of $G$ as a hypothesis.

*Proof.* Write $x$ for the family of the elements of $D_S$. Let $(R, D)$ be $F$-descendable by $(S, D_S)$. Then $R \subseteq S^h \cap G = R'_G$. Let $d \in D$, with $d = u\,y$, $u \in (S^h)^\times$ and $y$ a monomial of $(S, D_S)$. Then $y \in F \subseteq G$, so $u = d/y \in G$. Both $u$ and $u^{-1}$ lie in $S^h \cap G = R'_G$, so $u \in (R'_G)^\times$. Write $y = v\,x^a$ with $v \in S^\times$. Then $v$ and $v^{-1}$ lie in $S \subseteq R'_G$. So $d = (uv)\,x^a$ is a monomial of $(R'_G, D_S)$. So $(R'_G, D_S)$ is later than $(R, D)$.

Conversely, let $(R'_G, D_S)$ be later than $(R, D)$. Then $R \subseteq R'_G \subseteq S^h$. Each $d \in D$ is $v\,x^a$ with $v \in (R'_G)^\times$. Since $R'_G \subseteq S^h$, we have $v \in (S^h)^\times$, and $x^a$ is a monomial of $(S, D_S)$. $\square$

The next theorem is the main result of Part A. Part 1 says that a descendable state that solves a problem can be replaced by a state of $F$ that solves it. Part 2 says that M($F$) makes every state descendable.

**Theorem 9.86.3 (descent and ascent of descendability).** Let $(F, \nu)$ be a valued function field over $k$, and let $G \in \operatorname{Ext}(F)$.

1. Let a state $(R, D)$ of $G$ solve a problem $(A_0, D_0, \Sigma)$ of $F$, and let it be $F$-descendable by $(S, D_S)$. Then $(S, D_S)$ solves $(A_0, D_0, \Sigma)$.
2. Assume M($F$). Let $(R, D)$ be a state of $G$, and let $(A_0, D_0)$ be a state of $F$. Then there is a state $(S, D_S)$ of $F$, later than $(A_0, D_0)$, such that $(R, D)$ is $F$-descendable by $(S, D_S)$.

Status: a result of this project from the desc research notes, checked by the referee report on them, which found it correct. We use its repair R3 in the proof of part 2. Part 1 rests on Lemma 9.85.23. Part 2 rests on Lemma 3.45.7, parts 1 and 4, its proof, and Steps 1 to 3 of the proof of Lemma 3.45.8.

Lean: part 1 is `Singularity.T5DescentStates.solves_of_isDescendableBy` (tamnd/singularity-lean#1169), with any $k$-subalgebra $H$ of $\Omega$ with $S \subseteq H$ and $H \cap F \subseteq S$ in place of $S^h$, and for any field $G$ between $F$ and $\Omega$. Its form with $S^h$ is `Singularity.T5DescentStates.exists_solves_of_isDescendable`, with the named hypothesis `Singularity.T5DescentStates.IsHenselizationOfStates` (see the Lean line of Corollary 9.85.24). Part 2 is `Singularity.T5DescentStates.exists_isDescendableBy`, with the named hypothesis `IsHenselizationOfStates`, $G \subseteq F^h$, M($F$), and the hypothesis `himm` that each $z \in G$ with $z \ne 0$ has $c \in F$ with $\nu(z - c) > \nu(z)$ (the immediacy of $F^h/F$ that Step 1 uses). In rank one, `Singularity.T5DescentStates.exists_valuation_sub_lt_of_rankOne` gives `himm` (Lemma 4.5.1).

*Proof.* 1. By Lemma 9.86.2, $(R'_G, D_S)$ is later than $(R, D)$. Both $R$ and $R'_G$ are dominated by $\nu$ (Definition 3.45.2 and Lemma 3.45.7, part 2). So by rule (D) each monomial of $(R, D)$ is a monomial of $(R'_G, D_S)$. Also $A_0 \subseteq R \subseteq R'_G$, and if $s$ divides $s'$ in $R$, then $s'/s \in R \subseteq R'_G$. So $(R'_G, D_S)$ solves the problem. These are the hypotheses of Lemma 9.85.23 for $S$, $G$, $(A_0, D_0)$ and $\Sigma$. That lemma gives that $(S, D_S)$ is later than $(A_0, D_0)$, that the elements of $\Sigma$ are monomials of $(S, D_S)$, and that $\Sigma$ is totally ordered by divisibility in $S$. The elements of $D_0$ are monomials of $(S, D_S)$, because $(S, D_S)$ is later than $(A_0, D_0)$. So $(S, D_S)$ solves the problem.

2. Step 1 (the data of $(R, D)$). Write $R = C_{\mathfrak q}$ with $C = k[g_1, \dots, g_l] \subseteq R$ and $\mathfrak q$ a prime of $C$. Since $R$ is dominated by $\nu$, $\mathfrak q = \mathfrak{m}_G \cap C$. The $g_i$ lie in $R \subseteq \mathcal{O}_G \subseteq \mathcal{O}_{F^h}$. Let $d \in D$. Then $d \ne 0$. As in Step 2 of the proof of Lemma 3.45.8, there is $d_0 \in F^\times$ with $\nu(d - d_0) > \nu(d)$, because $F^h/F$ is immediate. Put $v_d = d/d_0$. Then $\nu(v_d - 1) > 0$, so $v_d$ and $v_d^{-1}$ lie in $\mathcal{O}_{F^h}$.

Step 2 (one ring $S_1$). Let $\mathcal{S}$ be the directed set of Step 1 of the proof of Lemma 3.45.8, with $K = F$: the local domains $S \subseteq \mathcal{O}_F$, essentially of finite type over $k$, with fraction field $F$ and dominated by $\nu$. Apply Steps 1 and 3 of that proof to the finite set of the elements $g_i$, $v_d$ and $v_d^{-1}$ of $\mathcal{O}_{F^h}$. This gives $S_1 \in \mathcal{S}$ such that each of these elements is an image of an element of $S^h$ for every $S \in \mathcal{S}$ with $S_1 \subseteq S$. Write $S_1 = (C_1)_{\mathfrak q_1}$ with $C_1 = k[h_1, \dots, h_s]$.

Step 3 (one use of M($F$)). Let $\Sigma_F$ be the set of the elements $1$, the nonzero $h_j$, and $d_0$ for $d \in D$. By M($F$) there is a state $(S, D_S)$ of $F$, later than $(A_0, D_0)$, in which the elements of $\Sigma_F$ are monomials and $\Sigma_F$ is totally ordered by divisibility. Each nonzero $h_j$ has $\nu(h_j) \ge 0$ and is comparable with $1$, so $h_j \in S$ by rule (C). The elements of $C_1 \setminus \mathfrak q_1$ have the value $0$, so they are units of $S$ by rule (U). So $S_1 \subseteq S$. The ring $S$ is regular, so it is normal, and $S \in \mathcal{S}$. By Step 2 and Lemma 3.45.7, part 1, the elements $g_i$, $v_d$ and $v_d^{-1}$ lie in $S^h \subseteq \mathcal{O}_{F^h}$.

Step 4 (descendability). We have $C \subseteq S^h$, since the $g_i$ lie in $S^h$. Recall $\mathfrak{m}_{S^h} = \mathfrak{m}_{F^h} \cap S^h$ (Step 3 of the proof of Lemma 3.45.7). An element $c \in C \setminus \mathfrak q$ has $\nu(c) = 0$. So $c \notin \mathfrak{m}_{S^h}$, and $c$ is a unit of $S^h$. So $R = C_{\mathfrak q} \subseteq S^h$. For $d \in D$ the element $d_0$ is a monomial of $(S, D_S)$, and $v_d$ is a unit of $S^h$, since $v_d$ and $v_d^{-1}$ lie in $S^h$. So $d = v_d\,d_0$ is a unit of $S^h$ times a monomial of $(S, D_S)$. $\square$

The proof of part 2 is the proof of Lemma 3.45.8 run backwards. There M($K$) is used to build a state of the bigger field inside $S^h$. Here M($F$) is used to put a given state of the bigger field inside $S^h$. M($F$) is used once, in Step 3.

We can now say in this language what Corollary 9.85.24 says. If M($F$) holds, then each problem of $F$ has a solving state that is $F$-descendable: the solving state $(S, D_S)$ of $F$ is $F$-descendable by itself, since $S \subseteq S^h$ and $d = 1 \cdot d$. Conversely, if $F$ has a state and each problem of $F$ has an $F$-descendable solving state, then M($F$) holds by part 1. This equivalence is Corollary 9.85.24 in another form. Indeed, by Lemma 9.86.2 and the proof of part 1, a problem of $F$ has a solving state that is $F$-descendable by $(S, D_S)$ if and only if the ring $R'_G$ of Lemma 9.85.23 for $S$ satisfies the hypotheses of that lemma for the problem. For the direction "if", note that $(R'_G, D_S)$ is itself $F$-descendable by $(S, D_S)$: $R'_G \subseteq S^h$, and the elements of $D_S$ are monomials of $(S, D_S)$. So this equivalence gives no new handle on M. The new content of Theorem 9.86.3 is part 2.

**Corollary 9.86.4 (M as descendability).** Let $(F, \nu)$ be a valued function field over $k$ of rank one with M$^h$($F$). The following statements are equivalent.

1. M($F$).
2. For each $G \in \operatorname{Ext}(F)$, each state of $G$ is $F$-descendable.
3. Each problem of $F$ is solved by an $F$-descendable state of some $G \in \operatorname{Ext}(F)$.

Let $F = F_{ex}$ for an admissible choice of Setting 9.71.6. Call a state of $G_n$ special if it is $(R_V[\omega]_{(\mathfrak m, \omega)}, D_V)$, where $(R_V, D_V)$ is a state of $V_n$ with maximal ideal $\mathfrak m$, and $\omega = (t_1 - b)/\pi$ with $b \in V_n$, $\pi \in V_n^\times$ and $\nu(\omega) > 0$. Then statements 1 to 3 are also equivalent to each of these.

4. For each $n \ge 2$, each special state of $G_n$ is $F_{ex}$-descendable.
5. Each problem of $F_{ex}$ is solved by an $F_{ex}$-descendable special state of $G_n$ for some $n \ge 2$.

Status: a result of this project from the desc research notes, checked by the referee report on them, which found it correct. We use its repairs R1 (rank one, as in Definition 9.85.13) and R2 (the equivalence of 1 and 3 is Corollary 9.85.24; statements 2 and 4 are new).

Lean: the equivalence of statements 1 and 2 is `Singularity.T5DescentStates.hasPropertyM_iff_forall_isDescendable`, and the equivalence of statements 1 and 3 is `Singularity.T5DescentStates.hasPropertyM_iff_exists_isDescendable` (tamnd/singularity-lean#1169). Both take M$^h$($F$), the named hypothesis `Singularity.T5DescentStates.IsHenselizationOfStates` and the hypothesis `himm` for all of $F^h$ (see the Lean line of Theorem 9.86.3) as hypotheses. They do not assume rank one. In rank one, `Singularity.T5DescentStates.exists_valuation_sub_lt_of_rankOne` gives `himm`. Statements 4 and 5 are not in Lean.

A special state is a state of $G_n$. Indeed $\omega$ is transcendental over $V_n$ by (T1), $V_n(\omega) = V_n(t_1) = G_n$, and Lemma 3.45.17, with the base $V_n$, $s = 1$ and $t_1 = \omega$, gives the state.

*Proof.* (1 ⇒ 2) This is Theorem 9.86.3, part 2. (2 ⇒ 3) By M$^h$($F$) each problem has a solving state of some $G \in \operatorname{Ext}(F)$, and this state is $F$-descendable by statement 2. (3 ⇒ 1) The field $F$ has a state, because M$^h$($F$) contains this. Theorem 9.86.3, part 1, turns each $F$-descendable solving state into a solving state of $F$. So M($F$) holds.

At $F_{ex}$. (2 ⇒ 4) Each $G_n$ lies in $\operatorname{Ext}(F_{ex})$ by (T7), so this is a special case. (4 ⇒ 5) Let a problem of $F_{ex}$ be given. Run the proof of Theorem 9.85.14 with $V = V_n$ and $b = b_n$, as Remark 9.85.16 allows. Its Step 2 needs only $\nu(t_1 - b_n) > \max(\gamma_0, \lambda + \gamma_1)$, and $\nu(t_1 - b_n) \to \infty$ by (T4). So it works for every large $n$, in particular for some $n \ge 2$. It gives a solving state of $G_n$ of the special form, with $\pi \in U^\times \subseteq V_n^\times$ and $\nu(\omega) > 0$. By statement 4 this state is $F_{ex}$-descendable. (5 ⇒ 3) This is a special case. $\square$

The equivalence is not circular: no direction assumes what it proves. But it is not a reduction. The direction from 1 to 2 uses M($F$) itself, and statements 2 and 4 are checked against states of $F$ that only M($F$) is known to give. So Corollary 9.86.4 says where the difficulty sits, in the same way as Proposition 14.17.14 does for the Kummer tower.

**Remark 9.86.5 (the étale form of Section 9.85).** The paragraph after Corollary 9.85.24 asks whether the special states of Theorem 9.85.14 at $F_{ex}$ can be chosen étale over states of $F_{ex}$. It shows that this is sufficient for M($F_{ex}$), and it leaves the converse open. There are two readings of the question.

1. The descendable reading. A special state lies below an étale state $(R'_G, D_S)$ that solves the same problem, with its parameters units of $S^h$ times monomials of $(S, D_S)$. By Lemma 9.86.2 this is $F_{ex}$-descendability. Theorem 9.86.3, part 2, shows that under M($F_{ex}$) every special state of every $G_n$ is of this kind. So in this reading the converse holds: the special states can be chosen descendable if and only if M($F_{ex}$) holds (Corollary 9.86.4, item 4).
2. The strict reading. The special state is itself the étale state $(R'_G, D_S)$ for a state $(S, D_S)$ of $F_{ex}$. This implies M($F_{ex}$) by Lemma 9.85.23. The converse is not known in this reading.

Item 4 of What stays open of Section 9.85 asks the question in the strict reading. Its descendable form is equivalent to M($F_{ex}$). For $m = 2$ the descendable form holds, since M($F_{ex}$) holds (Theorem 9.92.5). The strict reading stays open.

Status: a remark of this project from the desc research notes, checked by the referee report on them, which found it correct. We use its repair R2: the equivalence holds in the descendable reading only.

This statement is not in Lean.

### Part B. The descent of states

Definition 14.17.13 gives a name to the descent that we need. For a valued function field $(K, \nu)$ over $k$ and a finite extension $K'$ of $K$ inside $h(K)$, SD($K'/K$) says: each problem of $K$ that is solved by a state of $K'$ is solved by a state of $K$. In the words of the Setting, a state of $K$ solves a problem $(A_0, D_0, \Sigma)$ exactly when it is later than $(A_0, D_0)$ and has the required properties for $\Sigma$. So this is the statement of Definition 14.17.13. For $G \in \operatorname{Ext}(F)$, the statement SD($G/F$) makes sense, since $G$ is finite over $F$ and lies in $F^h = h(F)$.

**Proposition 9.86.6 (Question 9.85.25 as a descent of states).** Let $(F, \nu)$ be a valued function field over $k$ with a state. Let $\mathcal{G} \subseteq \operatorname{Ext}(F)$ be a family such that each problem of $F$ is solved by a state of some $G \in \mathcal{G}$. Then M($F$) holds if and only if SD($G/F$) holds for each $G \in \mathcal{G}$. In particular:

1. Let $F$ have rank one and M$^h$($F$). Then M($F$) holds if and only if SD($G/F$) holds for each $G \in \operatorname{Ext}(F)$. So, for a field $F$ of rank one with the residue field $k$ and with M$^h$($F$), Question 9.85.25 asks whether SD($G/F$) holds for all $G \in \operatorname{Ext}(F)$.
2. Let $F = F_{ex}$ for an admissible choice of Setting 9.71.6. Then M($F_{ex}$) holds if and only if SD($G_n/F_{ex}$) holds for each $n \ge 2$.

Status: a result of this project from the desc research notes, checked by the referee report on them, which found it correct. We use its repair R1: part 1 is for rank one, as Definition 9.85.13 is, and the family form holds in general.

Lean: the family form is `Singularity.T5DescentStates.hasPropertyM_iff_forall_stateDescent` (tamnd/singularity-lean#1169), with SD($G/F$) as `Singularity.T5DescentStates.StateDescent`, for any family of fields between $F$ and $\Omega$. Its hypothesis `Singularity.T5DescentStates.HasPropertyMIn` is that $F$ has a state and each problem of $F$ is solved by a state of some field of the family. Part 1 is `Singularity.T5DescentStates.hasPropertyM_iff_forall_stateDescent_of_hasPropertyMh`, with M$^h$($F$) as a hypothesis, and it does not assume rank one. The last sentence of part 1 and part 2 are not in Lean. The Lean form of Corollary 9.85.15 gives M$^h$($F_{ex}$), not that each problem of $F_{ex}$ is solved by a state of some $G_n$.

*Proof.* Assume M($F$). Then each problem of $F$ is solved by a state of $F$, so SD($G/F$) holds for each $G \in \operatorname{Ext}(F)$. Conversely, assume SD($G/F$) for each $G \in \mathcal{G}$. Let a problem of $F$ be given. It is solved by a state of some $G \in \mathcal{G}$, and SD($G/F$) gives a state of $F$ that solves it. Since $F$ has a state, M($F$) holds.

Part 1 is the case $\mathcal{G} = \operatorname{Ext}(F)$, which is allowed by M$^h$($F$). Part 2 is the case $\mathcal{G} = \{G_n : n \ge 2\}$. It is allowed: $F_{ex}$ has a state by (T6), each $G_n$ lies in $\operatorname{Ext}(F_{ex})$ by (T7), and the proof of Corollary 9.86.4, (4 ⇒ 5), gives for each problem of $F_{ex}$ a solving state of $G_n$ for every large $n$, so for some $n \ge 2$. The level $n = 1$ is not needed. It would add nothing, since $G_1 = F$ by (T5) and SD($F/F$) holds trivially. $\square$

By Theorem 9.86.3, part 1, SD($G/F$) holds as soon as each state of $G$ that solves a problem of $F$ is $F$-descendable.

Lean: this is `Singularity.T5DescentStates.stateDescent_of_forall_isDescendable`, with the named hypothesis `Singularity.T5DescentStates.IsHenselizationOfStates` (tamnd/singularity-lean#1169).

Proposition 9.86.6 is the analogue of Proposition 14.17.14 for the Kummer tower. Like that proposition, it is a reformulation. It does not make the problem smaller, because M($F$) gives SD trivially. It says where the difficulty sits. The two situations differ in two ways. First, the extension $F_N/F_n$ of Section 14.17 is a tame Kummer extension of degree a power of a prime $\ell \ne p$. The extension $G_n/F_{ex}$ is separable of degree $Q_n/q_1$, a power of $p$ (Proposition 9.86.9). Second, Section 14.17 has an explicit level $N = n + m$ with $\ell^m$ larger than the degree of the data (Theorem 14.17.10). At $F_{ex}$ the level of Theorem 9.86.15 below also depends only on the degree, but it comes from a compactness bound (Lemma 9.14.9).

The next proposition shows that Question 9.85.25, asked for all fields, contains an open case of local uniformization. So it is a reason to ask Question 9.85.25 at $F_{ex}$ only.

**Proposition 9.86.7 (the Kummer test fields have M$^h$).** Let $(F, \nu)$ be the pair of Example 14.9.20 or of Example 14.9.22, and let $F_n = F(u^{\ell^{-n}})$, $n \ge 0$, be as in the setting of Section 14.17. Then each $F_n$ is a valued function field over $k$ of rank one with the residue field $k$, it has a state, and M$^h$($F_n$) holds. So, if Question 9.85.25 has a positive answer for every valued function field over $k$ of rank one with the residue field $k$, then M($F_n$) holds for each $n$, and the test valuation of the example has local uniformization on $F$.

Status: a result of this project from the desc research notes, checked by the referee report on them, which found it correct. We use its repair R4: the residue field is $k$, and the value groups are quoted correctly. It rests on Theorem 14.17.10, Proposition 14.17.14 and its proof, Corollary 14.17.3, part 1, and Lemma 3.45.6.

This statement is not in Lean.

*Proof.* The value groups are $\mathbb{Z}[1/(\ell_1\ell_2\ell_3)]$ for Example 14.9.20 and $\mathbb{Z}[1/(\ell_1\ell_2)] + \mathbb{Z}\sqrt 2$ for Example 14.9.22. They lie in the groups $G = \mathbb{Q}$ and $G = \mathbb{Q} + \mathbb{Q}\sqrt 2$ of the setting of Section 14.17, so they are subgroups of $\mathbb{R}$, and $\nu$ has rank one. The residue field is $k$ (Example 14.9.20, and the same argument for Example 14.9.22, as the text before Example 14.9.18 explains). The field $F_n$ lies in $h(F)$ and $F_n/F$ is immediate (the setting of Section 14.17). So $F_n$ also has rank one and the residue field $k$. It is finite over $F$, so it is a valued function field over $k$.

The field $F_n$ has a state, by the proof of Corollary 14.17.3, part 1, which works for both examples, as the proof of Proposition 14.17.14 says. Let $(A_0, D_0, \Sigma)$ be a problem of $F_n$. Theorem 14.17.10 gives $N > n$ and a state of $F_N$ that solves it. The field $F_N = F_n(w_N)$, with $w_N^{\ell^{N - n}} = w_n$, is finite over $F_n$. It lies in $h(F)$, and $h(F) = h(F_n)$ by Corollary 14.15.4. So $F_N \in \operatorname{Ext}(F_n)$, and M$^h$($F_n$) holds. A positive answer to Question 9.85.25 for $F_n$ gives M($F_n$). Lemma 3.45.6 then gives local uniformization of $\nu$ on $F_n$. For $n = 0$ this is local uniformization on $F = F_0$. $\square$

The content of Proposition 9.86.7 is that of Theorem 14.17.10, Proposition 14.17.14 and Remark 14.17.15. What is new is the explicit statement M$^h$($F_n$) and the comparison with Question 9.85.25. Statement 1 of Remark 14.14.16 for the test valuations is open, and these fields have transcendence degree $4$. So Question 9.85.25 in general is at least as hard as an open case of local uniformization in transcendence degree $4$. At $F_{ex}$ the question is equivalent to M($F_{ex}$) (Remark 9.85.26, item 2), and the rest of this section works there.

### Part C. Isolated charts

Section 14.15 gives a descent of regularity inside the henselization. An ideal $I'$ of the integral closure $A'$ that avoids the other primes over the center descends to an ideal of $A$ with a regular chart (Theorem 14.15.6). We now lift this to states. Monomials add one hypothesis: the parameters of the state upstairs must be units times elements of $F$.

We use the setting of Section 14.15 with $F' = G \in \operatorname{Ext}(F)$ and $\nu'$ the valuation of $G$. So we use affine models $A$ of $\nu$, the integral closure $A'$ of $A$ in $G$, the center $\mathfrak{p}$ of $\nu$ on $A$ and the center $\mathfrak{p}'$ of $\nu'$ on $A'$, the other primes of $A'$ over $\mathfrak{p}$, the adapted models of Definition 14.15.1, and the local rings $\mathcal{O}(R, I, \mu)$ of Lemma 14.13.5.

**Proposition 9.86.8 (descent through an isolated chart).** Let $(F, \nu)$ be a valued function field over $k$, let $F' = G \in \operatorname{Ext}(F)$ with the valuation $\nu'$, let $Z' \subseteq \mathcal{O}_{\nu'}$ be finite with $F' = F(Z')$, and let $A$ be an affine model of $\nu$ adapted to $Z'$. Let $I' \subseteq A'$ be a nonzero ideal with the property (Iso) of Theorem 14.15.6, and put $T = \mathcal{O}(A', I', \nu')$. Let $I$, $f$ and $B = A[I/f]$ be as constructed in the proof of Theorem 14.15.6 ($B = A$ in Case 1; Steps 3 and 4 in Case 2). Let $\mathfrak{c}$ be the center of $\nu$ on $B$. Then:

1. the map $B_{\mathfrak{c}} \to T$ is flat and local, $\mathfrak{m}_{B_{\mathfrak{c}}}T = \mathfrak{m}_T$, and the residue fields of $B_{\mathfrak{c}}$ and $T$ are equal;
2. $T \cap F = B_{\mathfrak{c}}$, and $\dim T = \dim B_{\mathfrak{c}}$;
3. let $(T, D_T)$ be a state of $F'$ such that each $d \in D_T$ is $d = u_d f_d$ with $u_d \in T^\times$ and $f_d \in F$. Then $f_d \in B_{\mathfrak{c}}$, the ring $B_{\mathfrak{c}}$ is regular, $(B_{\mathfrak{c}}, \{f_d : d \in D_T\})$ is a state of $F$, and it solves each problem of $F$ that $(T, D_T)$ solves.

Status: a result of this project from the desc research notes, checked by the referee report on them, which found it correct. We use its repair R5: $I$ and $f$ are those constructed in the proof of Theorem 14.15.6, and the inclusion $T \subseteq B_{\mathfrak{c}}^h$ after the proof is argued. It rests on Theorem 14.15.6 and Steps 3 and 4 of its proof, Lemma 14.15.2, part 2, and [Mat, Theorems 15.1 and 23.7].

This statement is not in Lean.

*Proof.* Put $S = A_{\mathfrak{p}}$, $R' = A'_{\mathfrak{p}'}$, $\kappa = S/\mathfrak{m}_S$ and $B_S = S[I/f]$. By Lemma 14.15.2, part 2, $S \to R'$ is flat and local, $\mathfrak{m}_SR' = \mathfrak{m}_{R'}$, and $R'/\mathfrak{m}_{R'} = \kappa$.

1. In Case 1 of the proof of Theorem 14.15.6, $B = A$, $B_{\mathfrak{c}} = S$ and $T = R'$, and part 1 is Lemma 14.15.2, part 2. In Case 2, Steps 3 and 4 of that proof show four things: $T$ is the local ring of $R'[I/f]$ at the center $\mathfrak{P}$ of $\nu'$; $R'[I/f] = R' \otimes_S B_S$; the center $\mathfrak{c}_S$ of $\nu$ on $B_S$ is $\mathfrak{P} \cap B_S$, and the local ring of $B_S$ at $\mathfrak{c}_S$ is $B_{\mathfrak{c}}$; and $B_{\mathfrak{c}} \to T$ is flat and local. The ring $B_S$ lies in $\mathcal{O}_\nu$, so $\mathfrak{c}_S \cap S = \mathfrak{m}_\nu \cap S = \mathfrak{m}_S$. So the residue field $\kappa(\mathfrak{c}_S)$ is a $\kappa$-algebra, and the fiber of $R' \otimes_S B_S$ over $\mathfrak{c}_S$ is
$$(R' \otimes_S B_S) \otimes_{B_S} \kappa(\mathfrak{c}_S) = R' \otimes_S \kappa(\mathfrak{c}_S) = (R'/\mathfrak{m}_SR') \otimes_\kappa \kappa(\mathfrak{c}_S) = \kappa \otimes_\kappa \kappa(\mathfrak{c}_S) = \kappa(\mathfrak{c}_S).$$
The elements of $B_S \setminus \mathfrak{c}_S$ lie outside $\mathfrak{P}$. So $T/\mathfrak{c}_ST$ is a localization of this fiber ring, which is a field. A localization of a field at a prime is the field. So $T/\mathfrak{m}_{B_{\mathfrak{c}}}T = \kappa(\mathfrak{c}_S)$ is a field. Hence $\mathfrak{m}_{B_{\mathfrak{c}}}T$ is the maximal ideal of $T$, and the residue field of $T$ is $\kappa(\mathfrak{c}_S)$, which is the residue field of $B_{\mathfrak{c}}$.

2. A flat local homomorphism of local rings is faithfully flat. So $bT \cap B_{\mathfrak{c}} = bB_{\mathfrak{c}}$ for each $b \in B_{\mathfrak{c}}$. Let $x \in T \cap F$. Write $x = a/b$ with $a, b \in B_{\mathfrak{c}}$ and $b \ne 0$, since $F$ is the fraction field of $B_{\mathfrak{c}}$. Then $a = bx \in bT \cap B_{\mathfrak{c}} = bB_{\mathfrak{c}}$, so $x \in B_{\mathfrak{c}}$. Conversely $B_{\mathfrak{c}} \subseteq T \cap F$. By [Mat, Theorem 15.1] and part 1, $\dim T = \dim B_{\mathfrak{c}} + \dim T/\mathfrak{m}_{B_{\mathfrak{c}}}T = \dim B_{\mathfrak{c}}$.

3. The ring $T$ is regular, because $(T, D_T)$ is a state. So $B_{\mathfrak{c}}$ is regular by [Mat, Theorem 23.7 (i)], as in Step 4 of the proof of Theorem 14.15.6. Let $d \in D_T$. Then $f_d = d\,u_d^{-1} \in T \cap F = B_{\mathfrak{c}}$. By part 1 and flatness, the natural map
$$\mathfrak{m}_{B_{\mathfrak{c}}}/\mathfrak{m}_{B_{\mathfrak{c}}}^2 \to \mathfrak{m}_T/\mathfrak{m}_T^2$$
is an isomorphism of vector spaces over the common residue field. The images of the elements of $D_T$ in $\mathfrak{m}_T/\mathfrak{m}_T^2$ are linearly independent, because $D_T$ is a part of a regular system of parameters of $T$. The image of $f_d$ is the image of $d$ times the residue of $u_d^{-1}$, which is not $0$. So the images of the $f_d$ are linearly independent, and $\{f_d\}$ is a part of a regular system of parameters of $B_{\mathfrak{c}}$. The ring $B_{\mathfrak{c}}$ is the local ring of the affine model $B$ at the center of $\nu$. So it is essentially of finite type over $k$, it has the fraction field $F$, and it is dominated by $\nu$. So $(B_{\mathfrak{c}}, \{f_d\})$ is a state of $F$.

Let $(T, D_T)$ solve the problem $(A_0, D_0, \Sigma)$ of $F$. Then $A_0 \subseteq T \cap F = B_{\mathfrak{c}}$. Let $s \in D_0 \cup \Sigma$, and write $s = v\prod_dd^{a_d}$ with $v \in T^\times$. Then $s = v'\prod_df_d^{a_d}$ with $v' = v\prod_du_d^{a_d} \in T^\times$, and $v' = s\prod_df_d^{-a_d} \in F$. So $v'$ and $v'^{-1}$ lie in $T \cap F = B_{\mathfrak{c}}$, and $s$ is a monomial of $(B_{\mathfrak{c}}, \{f_d\})$. If $s$ divides $s'$ in $T$ for $s, s' \in \Sigma$, then $s'/s \in T \cap F = B_{\mathfrak{c}}$. So $(B_{\mathfrak{c}}, \{f_d\})$ solves the problem. $\square$

The hypothesis of Corollary 14.15.7, part 1, gives such an ideal. Let $B' \supseteq A'$ be an affine model of $\nu'$ with $B' \subseteq A'_{\mathfrak{q}}$ for each other prime $\mathfrak{q}$ over $\mathfrak{p}$, and write $B' = A'[b_1, \dots, b_s]$. The proof of that corollary gives $h \in A'$ such that the ideal $I' = (h, hb_1, \dots, hb_s)$ has (Iso). Then $T$ is the local ring of $B'$ at the center of $\nu'$.

Part 1 is the fact that Theorem 14.15.6 makes $T$ essentially étale over $B_{\mathfrak{c}}$. Indeed, the map $B_{\mathfrak{c}} \to T$ is flat, it is unramified with the trivial residue field extension, and it is essentially of finite type. Now assume the hypothesis of part 3. Then $B_{\mathfrak{c}}$ is regular, so it is normal, and Lemma 3.45.7 applies to it. By the universal property of the henselization ([Stacks], the section on henselization, and [EGA4, Section 18.6], as in fact (d) of Section 3.45), there is exactly one local $B_{\mathfrak{c}}$-homomorphism from $T$ to each henselian local ring $H$ with a local homomorphism $B_{\mathfrak{c}} \to H$. Take $H = \mathcal{O}_{F^h}$, which is henselian. The inclusion $T \subseteq \mathcal{O}_{F^h}$ is such a map. The map $T \to B_{\mathfrak{c}}^h$, followed by the local map $B_{\mathfrak{c}}^h \to \mathcal{O}_{F^h}$ of Lemma 3.45.7, part 1, is another. So they agree, and $T \subseteq B_{\mathfrak{c}}^h$ inside $\mathcal{O}_{F^h}$. Each $d \in D_T$ is $u_d f_d$ with $u_d \in T^\times \subseteq (B_{\mathfrak{c}}^h)^\times$, and $f_d$ is a monomial of $(B_{\mathfrak{c}}, \{f_d\})$. So $(T, D_T)$ is $F$-descendable by $(B_{\mathfrak{c}}, \{f_d\})$. So part 3 is a case of Theorem 9.86.3, part 1, in which the regularity of $B_{\mathfrak{c}}$ is derived and not assumed.

The hypothesis "$D_T \subseteq T^\times \cdot F$" is what monomials add to the regularity statement of Theorem 14.15.6. It holds, for instance, when $D_T \subseteq F$. When the residue field of $\nu$ is $k$ and $T$ is regular, the hypothesis can be dropped: Corollary 9.95.11 gives a state of $F$ that solves each problem that $(T, D_T)$ solves, after at most $|D_T| - 1$ blowups of $B_{\mathfrak{c}}$ along ideals of $B_{\mathfrak{c}}$ and its blowups.

### Part D. The levels $F(r_n)$

By Proposition 9.86.6, part 2, M($F_{ex}$) is the descent SD($G_n/F_{ex}$) for all $n \ge 2$. We now compute the extension $G_n/F_{ex}$. It is split at $\nu$, and it has other places, at which the approximation $b_n$ of $t_1$ is far from $t_1$.

**Proposition 9.86.9 (the extension $F(r_n)/F_{ex}$).** Let $F = F_{ex}$ for an admissible choice of Setting 9.71.6, and let $n \ge 2$. Let $\Phi_n \in U[X]$ be the minimal polynomial of $b_n$ over $U$.

1. $R_n(X) - t_2$ is the minimal polynomial of $r_n$ over $U$ and over $F$. So $[V_n : U] = [G_n : F] = Q_n/q_1 = |W_n|$, a power of $p$, and $G_n/F$ is separable.
2. The $F$-embeddings of $G_n$ into $\mathbb{M}$ are the maps $\tau_w$, $w \in W_n$, with $\tau_w(t_1) = t_1$ and $\tau_w(r_n) = r_n + w$. They satisfy $\tau_w(b_n) = b_n + P(w)$. So $U(b_n) = V_n$, $F(b_n) = G_n$, and
$$\Phi_n = \prod_{w \in W_n}(X - b_n - P(w)).$$
3. The norm of $t_1 - b_n$ from $G_n$ to $F$ is $\Phi_n(t_1)$, and
$$\nu(\Phi_n(t_1)) = \nu(t_1 - b_n) + \sum_{w \in W_n \setminus \{0\}}\nu(P(w)).$$
4. The extensions of $\nu|_F$ to $G_n$ are the valuations $\nu_w = \nu \circ \tau_w$, $w \in W_n$, some of which may coincide. The extension $\nu_0 = \nu$ is the one given by $G_n \subseteq F^h$. For $w \ne 0$, $\nu_w(t_1 - b_n) = \nu(P(w)) < \nu(t_1 - b_n)$. So $\nu|_F$ has at least two extensions to $G_n$, and the extension $\nu$ has the local degree $[G_n^h : F^h] = 1$.
5. $\nu|_U$ has exactly one extension to $V_n$, and $V_n/U$ is immediate. The extension $N(U)(r_n)/N(U)$ of henselian fields is immediate of degree $Q_n/q_1$, so its defect is $Q_n/q_1$.

Status: a result of this project from the desc research notes, checked by the referee report on them, which found it correct. We use its repair R6 for the local degree in part 4, the immediacy in part 5, and the distinctness of the conjugates in part 2. It rests on Theorem 9.71.9, part 2, Theorem 9.71.10 with Steps 3, 5 and 6 of its proof, Step 8 of the proof of Theorem 9.71.8, Corollary 14.15.4, and standard valuation theory ([EP], [Lan02]).

This statement is not in Lean.

*Proof.* 1. By (T4), $R_n(X) - t_2 \in U[X]$ is monic and separable, of degree $|W_n| = Q_n/q_1$, with the root $r_n$. By (T2), $[N(U)(r_n) : N(U)] = Q_n/q_1$. The minimal polynomial of $r_n$ over $N(U)$ divides its minimal polynomial over $U$, so $[V_n : U] \ge Q_n/q_1$, and $R_n - t_2$ is irreducible over $U$. By (T1), $F = U(t_1)$ is purely transcendental over $U$. So $F$ is a regular extension of $U$, and it is linearly disjoint from the algebraic extension $V_n$ of $U$ [Lan02, Chapter VIII, Theorem 4.12]. So $R_n - t_2$ stays irreducible over $F$, and $[G_n : F] = Q_n/q_1$. (Gauss's lemma in $U[t_1][X]$ gives the same.) The $q_i$ are powers of $p$ (Setting 9.71.6, (b)), and the polynomial is separable.

2. An $F$-embedding of $G_n = F(r_n)$ into $\mathbb{M}$ fixes $t_1$ and maps $r_n$ to a root of $R_n - t_2$, so it is one of the $\tau_w$. By part 1 each $\tau_w$ is an embedding. The coefficients of $S_{n,0}$ lie in $K_0 \subseteq F$, and $S_{n,0}(X + Y) = S_{n,0}(X) + P(Y)$ by (T5). So $\tau_w(b_n) = S_{n,0}(r_n + w) = b_n + P(w)$. These elements are pairwise distinct (T4, from Step 3 of the proof of Theorem 9.71.10). So $b_n$ has $Q_n/q_1$ conjugates over $F$, and $F(b_n) = G_n$ by part 1. The $U$-embeddings of $V_n$ are the restrictions of the $\tau_w$, by the same argument over $U$. So $U(b_n) = V_n$, and $\Phi_n$ has the roots $b_n + P(w)$.

3. The extension $G_n/F$ is separable, so the norm is the product over the embeddings:
$$\prod_{w \in W_n}\tau_w(t_1 - b_n) = \prod_{w \in W_n}(t_1 - b_n - P(w)) = \Phi_n(t_1).$$
For $w \ne 0$ we have $\nu(P(w)) < \nu(t_1 - b_n)$ by (T4), so $\nu(t_1 - b_n - P(w)) = \nu(P(w))$. This gives the value.

4. Let $F^{ac}$ be the algebraic closure of $F$ in $\mathbb{M}$, with the restriction $\bar\nu$ of $\nu$. Each extension of $\nu|_F$ to $G_n$ is the restriction of an extension to $F^{ac}$. The extensions to $F^{ac}$ are the valuations $\bar\nu \circ \sigma$, with $\sigma$ an automorphism of $F^{ac}$ over $F$ [EP]. The restriction of $\sigma$ to $G_n$ is one of the $\tau_w$. So the extensions are the $\nu_w$. By part 3, $\nu_w(t_1 - b_n) = \nu(\tau_w(t_1 - b_n)) = \nu(P(w))$ for $w \ne 0$. This is less than $\nu(t_1 - b_n) = \nu_0(t_1 - b_n)$, so $\nu_w \ne \nu$. Since $|W_n| = Q_n/q_1 \ge q_2 > 1$, there is such a $w$. Last, $G_n \subseteq F^h$, so the henselization of $G_n$ is $F^h$ (Corollary 14.15.4), and the local degree $[G_n^h : F^h]$ is $1$.

5. The extensions of $\nu|_U$ to $V_n$ correspond to the irreducible factors of $R_n - t_2$ over the henselization $N(U)$ [EP]. By (T2) the root $r_n$ has the degree $Q_n/q_1 = \deg(R_n - t_2)$ over $N(U)$. So $R_n - t_2$ is irreducible over $N(U)$, and there is one extension. Next, $K_0 \subseteq U \subseteq V_n \subseteq F^h$, by (T5). So $\Gamma \subseteq \Gamma_U \subseteq \Gamma_{V_n} \subseteq \Gamma_{F^h} = \Gamma$, and the residue field of $V_n$ is $k$, as in the paragraph "At $F_{ex}$" after Setting 9.85.11. So $V_n/U$ is immediate. The extension $N(U)(r_n)/N(U)$ is immediate of degree $Q_n/q_1$ by (T2). Its ramification index and residue degree are $1$, so its defect is $Q_n/q_1$ (Volume 3, Definition 3.2.1). This is a power of $p$, in accordance with Volume 3, Theorem 3.1.4. $\square$

So $G_n/F_{ex}$ is a separable extension of degree a power of $p$. It is split at $\nu$, since the local degree is $1$. It is not trivial at the conjugate places $\nu_w$, $w \ne 0$. There the element $t_1 - b_n$, which is very small at $\nu$, has the much smaller value $\nu(P(w)) < \nu(t_1 - b_n)$. The defect of $V_n/U$ does not show at $\nu$ in $G_n/F$. It is the reason why $b_n$ is not in $F$: the element $b_n$ has $Q_n/q_1$ conjugates over $N(U)$, and $U$ is relatively algebraically closed in $F$.

Proposition 9.86.8 needs a chart that avoids the other primes over the center. The conjugate places are the natural source of such primes. The next remark explains, as a heuristic, why the special states of Corollary 9.86.4 are not known to be isolated. Section 9.87 proves that the special states with $\nu(\pi) < \max_{w \ne 0}\nu(P(w))$ are not isolated (Theorem 9.87.8) and corrects the conclusion of the remark (Remark 9.87.10).

**Remark 9.86.10 (heuristic: the conjugate places and isolation).** This remark is a heuristic. It is not a proof. Let $(T, D_V)$ be a special state of $G_n$, with $T = R_V[\omega]_{(\mathfrak m, \omega)}$ and $\omega = (t_1 - b)/\pi$, as in Corollary 9.86.4. In the proof of Theorem 9.85.14 with $V = V_n$, we have $b = b_n$, $\pi = \pi_1^N \in U$, and $\lambda \le \nu(\pi) < \lambda + \gamma_1$, where $\lambda$ is the number of Step 2 of that proof. To use Corollary 14.15.7, part 1, or Proposition 9.86.8, one needs an affine model $B' \supseteq A'$ of $\nu'$ whose local ring at the center is $T$, with $B' \subseteq A'_{\mathfrak{q}}$ for each other prime $\mathfrak{q}$ over $\mathfrak{p}$.

The other primes are centers on $A'$ of the valuations of $G_n$ over $\nu|_F$ that have a center other than $\mathfrak{p}'$. The places $\nu_w$ of Proposition 9.86.9, part 4, are the natural candidates. Suppose that the element $\omega$ lies in $B'$. Let the center of $\nu_w$ on $A'$ be another prime $\mathfrak{q}$, and let $\omega \in A'_{\mathfrak{q}}$. Then $\nu_w(\omega) \ge 0$. Since $\pi \in U$ is fixed by $\tau_w$, we get
$$\nu_w(\omega) = \nu(P(w)) - \nu(\pi) \ge 0.$$
So this route needs $\nu(\pi) \le \min\nu(P(w))$, over the $w \ne 0$ whose places have centers other than $\mathfrak{p}'$. By Corollary 9.87.2 these are all $w \ne 0$. Step 2 of the proof of Theorem 9.85.14 takes $\nu(\pi) \ge \lambda$, so that the hypotheses of Lemma 9.85.12 hold. At $n = 2$, $\nu(P(w)) = \zeta + q_2\theta_1/(q_2 - 1)$ for every $w \ne 0$ (the paragraph after the proof of Theorem 9.71.10). So at the level $2$ this route can work only for problems with
$$\lambda \le \zeta + \frac{q_2\theta_1}{q_2 - 1}.$$
This route does not lead to isolation. If $\nu(\pi) < \nu(P(w))$ for some $w \ne 0$, then $\nu_w$ dominates $T$ (Lemma 9.87.7), and $T$ is not isolated (Theorem 9.87.8). So isolation needs $\nu(\pi) \ge \nu(P(w))$ for every $w \ne 0$, the opposite inequality, and the route above needs $\nu(\pi) = \nu(P(w))$ for every $w \ne 0$. For $n \ge 3$ the values $\nu(P(w))$ are not all equal (Theorem 9.87.9), so for $n \ge 3$ no model $B'$ as above contains $\omega$ if $T$ is isolated. At $n = 2$ the route needs $\nu(\pi) = \zeta + q_2\theta_1/(q_2 - 1)$ exactly. The minimum $\min_{w \ne 0}\nu(P(w))$ is $\zeta + q_2\theta_1/(q_2 - 1)$ at every level $n \ge 2$ (Theorem 9.87.9). Remark 9.87.10 gives the details.

Two points are not proved here. First, that the centers of the $\nu_w$, $w \ne 0$, on $A'$ are other primes over $\mathfrak{p}$. Second, that $\omega \in A'_{\mathfrak{q}}$ is needed: the condition $B' \subseteq A'_{\mathfrak{q}}$ needs it, but another $B'$ with the same local ring $T$ at the center could exist. So this remark explains why Proposition 9.86.8 does not apply directly. It does not show that it fails. Section 9.87 settles both points. The centers differ from $\mathfrak{p}'$ (Corollary 9.87.2). The membership $\omega \in A'_{\mathfrak{q}}$ leads to the wrong inequality: the obstruction from the conjugate places is a lower bound on $\nu(\pi)$, namely $\nu(\pi) \ge \max_{w \ne 0}\nu(P(w))$, and it disappears for the fine special states of Definition 9.87.13 (Proposition 9.87.14). Whether a fine special state is isolated is a residue condition (Theorem 9.87.18), and it is open.

Status: a remark of this project from the desc research notes, checked by the referee report on them, which found it correct as a heuristic. We use its repair R7: the chart variable is $\omega$, since $w$ runs over $W_n$. The referee report on the iso research notes found that the conclusion of the remark points the wrong way as a condition for isolation, although the computation is right inside its route. Its corrections (repair R5 there) are applied here: the words "this route needs", the bound $\lambda \le \dots$ at the level $2$, and the paragraph that replaces the sentence on lower bounds for larger $n$.

This statement is not in Lean.

### Part E. A level uniform in the degree

Corollary 9.85.15 lets the level $n$ depend on the problem. Theorem 9.85.21 shows that no level resolves all Taylor jumps. Between these two facts there is room for a level that depends only on the size of the problem. We measure the size by the degree in $t_1$, and we show that the level depends only on it. The tool is a bound on how well elements of bounded degree over $U$ approximate $t_1$.

In this part all roots are taken in $\mathbb{M}$, which is algebraically closed (Setting 9.71.6).

**Lemma 9.86.11 (Hasse derivatives and roots).** Let $P = a\prod_{j=1}^e(X - c_j) \in U[X]$ with $a \ne 0$ and roots $c_j \in U^{ac}$, listed with multiplicity. Let $t \in \mathbb{M}$ with $P(t) \ne 0$.

1. For $i \ge 0$, $P^{[i]}(t)/P(t) = e_i\big(1/(t - c_1), \dots, 1/(t - c_e)\big)$, the $i$-th elementary symmetric function. So $\nu(P^{[i]}(t)) - \nu(P(t)) \ge -i\mu_P$ whenever $P^{[i]}(t) \ne 0$, where $\mu_P = \max(0, \max_j\nu(t - c_j))$.
2. Let $Q \in U[X]$ be nonconstant with roots $c'_j$, let $Q(t) \ne 0$, and let $b \in \mathbb{M}$ with $\nu(t - b) > \max_j\nu(t - c'_j)$. Then $\nu(Q(b)) = \nu(Q(t))$, and in particular $Q(b) \ne 0$.

Status: a result of this project from the desc research notes, checked by the referee report on them, which found it correct. It is elementary.

This statement is not in Lean.

*Proof.* 1. We have
$$P(X + W) = a\prod_j\big((X - c_j) + W\big) = a\sum_{i \ge 0}W^i\sum_{|J| = e - i}\ \prod_{j \in J}(X - c_j),$$
where $J$ runs over the subsets of $\{1, \dots, e\}$. So $P^{[i]}(X) = a\sum_{|J| = e - i}\prod_{j \in J}(X - c_j)$. Divide by $P(t) = a\prod_j(t - c_j)$. The term for $J$ becomes the product of the $1/(t - c_j)$ over the $j \notin J$, so the sum is $e_i(1/(t - c_j))$. Each term of $e_i$ is a product of $i$ factors $1/(t - c_j)$, and each factor has the value $-\nu(t - c_j) \ge -\mu_P$.

2. We have
$$\frac{Q(b)}{Q(t)} = \prod_j\frac{b - c'_j}{t - c'_j} = \prod_j\Big(1 + \frac{b - t}{t - c'_j}\Big),$$
and each factor is $1$ plus an element of positive value. So each factor has the value $0$. $\square$

**Definition 9.86.12 (the approximation bound $\delta_d$).** Let $F = F_{ex}$ for an admissible choice of Setting 9.71.6. For $d \ge 2$ put
$$\delta_d = \sup\{\nu(t_1 - c) : c \in U^{ac},\ [U(c) : U] < d\}.$$

Status: a definition of this project from the desc research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

**Proposition 9.86.13 (the bound is finite and grows).** In Definition 9.86.12:

1. $\delta_d < \infty$ for each $d \ge 2$;
2. $0 < \varepsilon_0 \le \delta_2 \le \delta_3 \le \cdots$;
3. $\nu(t_1 - b_n) \le \delta_d$ whenever $Q_n/q_1 < d$, and $\delta_d \to \infty$ as $d \to \infty$.

Status: a result of this project from the desc research notes, checked by the referee report on them, which found it correct. We use its repair R8: Lemma 9.14.9 applies as stated, and the second proof of the finiteness of $\delta_2$ is Theorem 9.85.21. It rests on Lemma 9.14.9 and Theorem 9.71.9, part 4.

This statement is not in Lean.

*Proof.* 1. The field $L = L_{t_2}$ is the closure of $U$ in the complete field $\mathbb{M}$ (Definition 9.8.1). So it is complete, and its valuation is not trivial. By (T3), $t_1$ is transcendental over $L$. Setting 9.71.6 is the setting of Section 9.9 with the group $\Gamma$, so Lemma 9.14.9 applies to $L$, $\tau = t_1$ and $d - 1 \ge 1$. Let $c \in U^{ac}$ with $[U(c) : U] < d$. Then $c \in L^{ac}$ and $[L(c) : L] \le [U(c) : U] \le d - 1$. So $\delta_d$ is at most the supremum of Lemma 9.14.9, which is finite.

2. The sets in the definition grow with $d$. The element $c = 0$ has degree $1$ over $U$, so $\delta_2 \ge \nu(t_1) = \varepsilon_0$, and $\varepsilon_0 > 0$ (Setting 9.71.6, (d) and (e), or Proposition 9.84.9, part 1).

3. By Proposition 9.86.9, part 2, for $n \ge 2$, and since $b_1 \in U$, the element $b_n$ has the degree $Q_n/q_1$ over $U$. So $\nu(t_1 - b_n) \le \delta_d$ when $Q_n/q_1 < d$. Since $\nu(t_1 - b_n) = n\zeta + \theta_n + \sigma_{n+1} > n\zeta$ by (T4), we get $\delta_d > n\zeta$ for $d > Q_n/q_1$. With part 2, $\delta_d \to \infty$. $\square$

The number $\delta_2 = \sup_{c \in U}\nu(t_1 - c)$ is finite also by Theorem 9.85.21, which shows that $t_1$ does not lie in the closure $L_{t_2}$ of $U$.

**Definition 9.86.14 (the degree of a problem).** Let $(A_0, D_0, \Sigma)$ be a problem of $F_{ex}$. Write $A_0 = C_{\mathfrak q}$ with $C = k[g_1, \dots, g_l]$. Put $\Sigma' = \Sigma \cup D_0 \cup \{g_i : g_i \ne 0\} \cup \{1\}$, and write each $s \in \Sigma'$ as $s = P_s(t_1)/Q_s(t_1)$ with nonzero $P_s, Q_s \in U[X]$, as in Step 1 of the proof of Theorem 9.85.14. The problem has *degree at most $D$* if these choices can be made with all $P_s$ and $Q_s$ of degree at most $D$ in $X$.

Status: a definition of this project from the desc research notes, checked by the referee report on them, which found it correct.

This statement is not in Lean.

Each problem has a finite degree, because $F_{ex} = U(t_1)$ by (T1). The proof of Theorem 9.85.14 does not use the products of numerators and denominators (the paragraph after that proof). So the degree bound needs no doubling, in contrast to the degree $D$ of Theorem 14.17.10.

**Theorem 9.86.15 (the level is uniform in the degree).** Let $F = F_{ex}$ for an admissible choice of Setting 9.71.6. Fix $\pi_1 \in K_0$ with $\gamma_1 = \nu(\pi_1) > 0$, for example $\pi_1 = x_i$ or $\pi_1 = x_i^{-1}$ with the right sign of $\gamma_i$. For $D \ge 1$ let $n_0(D)$ be any integer $n_0 \ge 2$ with
$$n_0\zeta \ge \delta_{D+1} + \gamma_1.$$
Then for each $n \ge n_0(D)$, every problem of $F_{ex}$ of degree at most $D$ is solved by a state of $G_n = F(r_n)$, of the special form of Corollary 9.86.4 with $b = b_n$ and $\pi \in U$.

Status: a result of this project from the desc research notes, checked by the referee report on them, which found it correct. We use its repair R8 for the citations of Theorem 9.85.14 and Remark 9.85.16. It rests on Steps 2 to 4 of the proof of Theorem 9.85.14, Remark 9.85.16, Lemma 9.86.11, Proposition 9.86.13 and Theorem 9.71.10, part 2.

This statement is not in Lean.

*Proof.* Such an $n_0$ exists, because $\delta_{D+1} < \infty$ (Proposition 9.86.13). Let $n \ge n_0(D)$. By (T4), $\theta_n > 0$ and $\sigma_{n+1} > 0$, so
$$\nu(t_1 - b_n) = n\zeta + \theta_n + \sigma_{n+1} > n_0\zeta \ge \delta_{D+1} + \gamma_1.$$
Let the problem have degree at most $D$, and let $\mathcal{P}$ be the set of the polynomials $P_s$ and $Q_s$ of Definition 9.86.14. Run the proof of Theorem 9.85.14 with $B = U$, $t = t_1$, $V = V_n$ and $b = b_n \in V_n$. Remark 9.85.16 allows this: $V_n$ is finite over $U$, it lies in $F^h$, M($V_n$) holds by (T6), and $V_n(t_1) = G_n$. Step 2 of that proof needs two numbers.

- The number $\lambda$, the maximum of $(\beta_{P,0} - \beta_{P,i})/i$ over $P \in \mathcal{P}$ and $i \ge 1$ with $P^{[i]} \ne 0$, where $\beta_{P,i} = \nu(P^{[i]}(t_1))$. By Lemma 9.86.11, part 1, at $t = t_1$, $\lambda \le \max_{P \in \mathcal{P}}\mu_P$. The roots $c$ of $P \in \mathcal{P}$ have $[U(c) : U] \le \deg P \le D$, so $\nu(t_1 - c) \le \delta_{D+1}$. With Proposition 9.86.13, part 2, this gives $\mu_P \le \delta_{D+1}$, and $\lambda \le \delta_{D+1}$.
- A number $\gamma_0$ such that $\nu(t_1 - b) > \gamma_0$ gives $\nu(P^{[i]}(b)) = \beta_{P,i}$ and $P^{[i]}(b) \ne 0$, for all $P \in \mathcal{P}$ and $i \ge 0$ with $P^{[i]} \ne 0$. We take $\gamma_0 = \delta_{D+1}$. If $P^{[i]}$ is constant, there is nothing to check. Otherwise its roots have degree at most $\deg P^{[i]} \le D$ over $U$, so they have the distance at most $\delta_{D+1}$ from $t_1$, and Lemma 9.86.11, part 2, with $Q = P^{[i]}$, $t = t_1$ and $b = b_n$ applies.

So the condition $\nu(t_1 - b) > \max(\gamma_0, \lambda + \gamma_1)$ of Step 2 holds for $b = b_n$. Step 2 then gives $\pi = \pi_1^N \in U^\times$ with $\lambda \le \nu(\pi) < \lambda + \gamma_1$. Steps 3 and 4 of that proof give a state of $V_n(t_1) = G_n$ that solves the problem, of the form $R_V[\omega]_{(\mathfrak m, \omega)}$ with $\omega = (t_1 - b_n)/\pi$. $\square$

So the level depends on the problem only through its degree. The condition on $n$ forces $Q_n/q_1 > D$. Indeed, if $Q_n/q_1 \le D$, then $\nu(t_1 - b_n) \le \delta_{D+1}$ by Proposition 9.86.13, part 3, against the inequality in the proof. Theorem 9.86.15 is the analogue at $F_{ex}$ of Theorem 14.17.10, where the shift $m$ depends only on the degree $D$. There the level is explicit. Here it comes from the compactness bound of Lemma 9.14.9.

**Remark 9.86.16 (what Theorem 9.86.15 does not give).**

1. It does not give one level for all problems, because the degree of a problem is not bounded. Theorem 9.85.21 shows that no level resolves all Taylor jumps, and Proposition 9.86.13 shows that the bound of Theorem 9.86.15 grows with $D$. Neither fact shows that no level $n$ has M($G_n$) or SD($G_n/F_{ex}$). A level could work through states of another form.
2. It gives no descent. The states it gives are the special states of Remark 9.86.10. With the default $\pi = \pi_1^N$ they are not isolated at every level $n \ge n_0(D) + 1$ (Proposition 9.87.11). Fine special states give the same theorem (Proposition 9.87.14).

We checked these other routes to a uniform level or to a descent.

- Lemma 3.45.17 is the source of the special states, through Lemma 9.85.12. So it gives nothing beyond Theorem 9.86.15.
- Theorem 11.31.6 does not apply. It is an ascent along a Kummer step $\theta^\ell = g$ with $\nu(g) \notin \ell\Gamma_E$, or along an Artin-Schreier step with $\Gamma_F \ne \Gamma_E$. Each $G \in \operatorname{Ext}(F)$ has $\Gamma_G = \Gamma_F$, since $F^h/F$ is immediate. So neither the theorem nor its proof says anything on the descent from $G$ to $F$.
- Theorem 11.31.12, part 2, is circular at $F_{ex}$. The field $F_{ex}$ is a T5 field of itself (Proposition 9.84.9, part 3), so the equivalence of M($F$), a full good ring of corank $2$, and $F \subseteq K^h$ gives nothing new. Proposition 9.84.9 already gives a full good ring of corank $2$ without deciding M.
- A uniform level would follow from a degree reduction over the states of $F_{ex}$: a number $d_0$ such that for each problem $\Pi$ of $F_{ex}$ there is a problem $\Pi'$ of $F_{ex}$ of degree at most $d_0$, with the property that each state of $F_{ex}$ that solves $\Pi'$ also solves $\Pi$. With SD($G_{n_0(d_0)}/F_{ex}$) for this one field, this would give M($F_{ex}$). Indeed, Theorem 9.86.15 gives a state of $G_{n_0(d_0)}$ that solves $\Pi'$, SD gives a state of $F_{ex}$ that solves $\Pi'$, and this state solves $\Pi$. This degree reduction is open (Definition 9.89.4 and Question 9.89.14). The stronger form, in which each state of each $G \in \operatorname{Ext}(F_{ex})$ that solves $\Pi'$ also solves $\Pi$, is false for every $d_0$ (Theorem 9.89.2). The degree depends on the presentation $F = U(t_1)$, and another presentation changes the tower and the elements $b_n$. If another presentation has a level theorem of the shape of Theorem 9.86.15, the stronger form also fails for it (Remark 9.89.3).

Status: a remark of this project from the desc research notes, checked by the referee report on them, which found it correct. The referee report on the h4 research notes found that the last bullet called a false statement open: the degree reduction over the states of all $G \in \operatorname{Ext}(F_{ex})$ is false (Theorem 9.89.2). The last bullet is corrected.

This statement is not in Lean.

### Part F. What a counterexample looks like

A counterexample to Question 9.85.25 is a field with M$^h$ and without M. We split the counterexamples into two types, by whether some field of $\operatorname{Ext}(F)$ has M. The names Type I and Type II in this part concern only counterexamples to Question 9.85.25.

**Definition 9.86.17 (counterexamples of Type I and Type II).** Let $(F, \nu)$ be a valued function field over $k$ of rank one with the residue field $k$. A counterexample to Question 9.85.25 is such a field $F$ with M$^h$($F$) and without M($F$). It is of Type I if some $G \in \operatorname{Ext}(F)$ has M($G$), and of Type II otherwise.

Status: a definition of this project from the desc research notes, checked by the referee report on them, which found it correct. We use its repair R9: the field has rank one and the residue field $k$, as in Question 9.85.25, and M$^h$($F$) contains the condition that $F$ has a state.

This statement is not in Lean.

**Proposition 9.86.18 (Type I is Question 3.59.15).** Let $(F, \nu)$ be a valued function field over $k$ of rank one with the residue field $k$.

1. $F$ is a counterexample of Type I to Question 9.85.25 if and only if $F$ has a state and Question 3.59.15 has the answer no for $F \subseteq F'$, for some $F' \in \operatorname{Ext}(F)$.
2. Let $G \subseteq G'$ be fields of $\operatorname{Ext}(F)$. Then M($G$) implies M($G'$). So the fields $G \in \operatorname{Ext}(F)$ with M($G$) form an upward closed set. In Type II this set is empty. In Type I it is not empty, and it contains each $G' \in \operatorname{Ext}(F)$ that contains one of its members.

Status: a result of this project from the desc research notes, checked by the referee report on them, which found it correct. We use its repair R9: part 1 rests on Remark 9.85.26, item 1, and part 2 on Corollary 14.15.4 and Lemma 3.45.8.

This statement is not in Lean.

*Proof.* 1. Let $F$ be a counterexample of Type I, with $G \in \operatorname{Ext}(F)$ and M($G$). Then $F$ has a state, since M$^h$($F$) holds. M($G$) holds and M($F$) fails, so Question 3.59.15 has the answer no for $F \subseteq G$. Conversely, let $F$ have a state, and let M($F'$) hold and M($F$) fail for some $F' \in \operatorname{Ext}(F)$. The argument of Remark 9.85.26, item 1, gives M$^h$($F$) with the single field $F'$: each problem of $F$ is solved by a state of $F'$. So $F$ is a counterexample, and $F'$ shows that it is of Type I.

2. The field $G'$ is finite over $G$, since it is finite over $F$. By Corollary 14.15.4, $F^h$ is a henselization of $G$. So $G \subseteq G' \subseteq G^h$, and Lemma 3.45.8 with $K = G$ gives M($G'$). The rest follows from the definition. $\square$

In Type II, M$^h$($F$) holds while M($G$) fails for every $G \in \operatorname{Ext}(F)$. We do not know whether a single $G$ can then solve every problem of $F$. If it can, then SD($G/F$) is the only thing that is missing for this $G$.

**Corollary 9.86.19 (pairs of kind (K2) and (K3) with a state).** Recall Setting G of Section 9.60 (rank one, residue field $k$) and the kinds of Section 9.74.

1. Let $(F, x)$ be a pair of kind (K2) with a normal form $(s, \eta)$, and let $F$ have a state. Then $F$ is a counterexample of Type I to Question 9.85.25, with $G = F(\eta)$.
2. Let $(F, x)$ be a pair of kind (K3), let $t'$ be a henselian presentation of $F^h$ with M, as in Corollary 9.77.3, part 2, and let $F$ have a state. Then $F$ is a counterexample of Type I to Question 9.85.25, with $G = F(t'_1, t'_2)$.
3. So a positive answer to Question 9.85.25 for the pairs of Setting G of Section 9.60 (rank one, residue field $k$) implies that no pair of kind (K2) or (K3) has a field with a state.

Status: a result of this project from the desc research notes, checked by the referee report on them, which found it correct. We use its repair R10 for the setting in part 3. It is conditional: it says nothing unless such a pair has a field with a state. It is relative to Corollary 9.77.3, parts 1 and 2.

This statement is not in Lean.

*Proof.* A field of Setting G has rank one and the residue field $k$, so the hypotheses of Question 9.85.25 hold. Corollary 9.77.3, part 1, says that $F(\eta)$ is finite over $F$ and lies in $F^h$, that M($F(\eta)$) holds, and that M($F$) fails. Corollary 9.77.3, part 2, gives the negative instance $F \subseteq F(t'_1, t'_2)$ of Question 3.59.15, with $F(t'_1, t'_2) \in \operatorname{Ext}(F)$. In both cases Proposition 9.86.18, part 1, applies. Part 3 is the contrapositive of parts 1 and 2. $\square$

Corollary 9.77.3, part 4, already shows that a positive answer to Question 3.59.15 for $\tau = 1$ makes the kinds (K2) and (K3) empty. Corollary 9.86.19 adds to it only the link to Question 9.85.25, under the hypothesis that $F$ has a state. We do not know whether the fields of kind (K2) or (K3) have a state. Theorem 9.88.2 gives an exact criterion: $F$ has a state if and only if $F \subseteq \operatorname{Frac}(S_y^h)$ for a transcendence basis $y \subset \mathfrak{m}_F$ of $F$, with $S_y = k[y]_{(y)}$. Lemma 3.45.17 is the special case of a field purely transcendental over a subfield with a state. By Corollary 9.88.11, a field of kind (K2) or (K3) with a state with parameters $y$ makes $k(y)$ a counterexample of Type I as well, so the question is one about purely transcendental fields (Theorem 9.88.13). The kinds (K2) and (K3) are empty for $m = 1$ (Remark 9.88.14). If such a field has no state, then M($F$) and M$^h$($F$) both fail, and it is not a counterexample to Question 9.85.25. Whether kind (K2) is empty is Question 9.77.12, which is open. If it is empty, kind (K3) remains (Proposition 9.88.22). So Corollary 9.86.19 is conditional on the existence of such pairs.

**Proposition 9.86.20 ($F_{ex}$ as a counter-scenario).** Let $F = F_{ex}$ for an admissible choice of Setting 9.71.6.

1. $F_{ex}$ is a counterexample to Question 9.85.25 if and only if M($F_{ex}$) fails.
2. Assume that M($F_{ex}$) fails, and let $G \in \operatorname{Ext}(F_{ex})$ have M($G$). Then $G$ is not contained in any field $E(\eta)$ with $\eta \in F^h$. In particular $G$ is not purely transcendental over $E$, and $G$ is none of the fields $G_n$.
3. So, if M($F_{ex}$) fails, then $F_{ex}$ is of Type I if and only if some $G \in \operatorname{Ext}(F_{ex})$ that is not contained in any field $E(\eta)$, $\eta \in F^h$, has M($G$). Otherwise it is of Type II.

Status: a result of this project from the desc research notes, checked by the referee report on them, which found it correct. It rests on (T6), (T7), Lemma 3.45.8 and Theorem 9.79.14.

This statement is not in Lean.

*Proof.* 1. The field $F_{ex}$ has rank one and the residue field $k$, it has a state, and M$^h$($F_{ex}$) holds, by (T6).

2. Let $G \subseteq E(\eta)$ with $\eta \in F^h$. Then $F \subseteq G \subseteq E(\eta) \subseteq F^h$. The field $E(\eta)$ is finitely generated over $k$. It is algebraic over $G$, so it has the transcendence degree $m + 2$ over $k$, the same as $G$, and so it is finite over $G$. Since $G^h = F^h$, Lemma 3.45.8 with $K = G$ gives M($E(\eta)$) from M($G$). Theorem 9.79.14 then gives M($F_{ex}$), against the assumption. Next, $\operatorname{trdeg}_kG = m + 2$ and $\operatorname{trdeg}_kE = m + 1$. So a field $G \supseteq E$ that is purely transcendental over $E$ has the form $E(\eta)$ with $\eta \in G \subseteq F^h$. The fields $G_n = E(r_n)$ have this form by (T7).

3. This is Definition 9.86.17, with part 2. $\square$

So, if M($F_{ex}$) fails, the levels $G_n$ and all the fields $E(\eta)$ fail M as well. An obstruction must survive every finite extension of $F_{ex}$ inside $F^h$ that lies in such a field, and in Type II it must survive every field of $\operatorname{Ext}(F_{ex})$.

**Remark 9.86.21 (heuristic: we do not expect a counterexample).** This remark is a heuristic. It is not a proof. A counterexample at $F_{ex}$ would be a function field of transcendence degree $m + 2$ over an algebraically closed field without M. This is against the expectation of Remark 9.84.11, item 6: M is expected to follow from the embedded local uniformization of valuations of rank one. Remark 9.84.11 lists what a proof that M($F_{ex}$) fails must survive. Proposition 9.86.20 adds one item to that list: the obstruction must survive every finite extension inside $F^h$ that lies in a field $E(\eta)$, $\eta \in F^h$, and in Type II every finite extension inside $F^h$. Theorem 9.86.15 says where the problems of $F_{ex}$ are solved, not whether they descend. It gives no bound on the degree of a problem of $F_{ex}$ without a solving state of $F_{ex}$. A failure of M($F_{ex}$) could come from one problem of small degree whose solving states on the levels $G_n$, $n \ge n_0(D)$, are not $F_{ex}$-descendable. We do not expect a counterexample. For $m = 2$ there is none: M($F_{ex}$) holds (Theorem 9.92.5), so Proposition 9.86.20 has no case at $m = 2$.

Status: a remark of this project from the desc research notes, checked by the referee report on them, which found it correct as a heuristic. We use its repair R11: the claim that an obstruction of Type II must live in problems of unbounded degree is not supported, and we replace it by the two sentences on Theorem 9.86.15.

This statement is not in Lean.

### A worked example

We take the smallest choice of Example 9.84.12: $p = 2$, $q_1 = 16$, $\gamma = (1, \sqrt 2)$, $z = x_1$, $\zeta = 1$, $q_2 = 256$, $\kappa_1 = 1/15$ and $\kappa_2 = 1/255$. We look at the level $n = 2$.

The degree. By Proposition 9.86.9, part 1, $[G_2 : F_{ex}] = Q_2/q_1 = q_2 = 256$.

The conjugates. By the paragraph after the proof of Theorem 9.71.10, $D_2(Y) = Y^{256} - (z - m_1)Y$ with $m_1 = t^{\theta_1}$. Setting 9.71.6, (f), gives $\theta_1 \in (\kappa_1, \kappa_1 + \zeta/q_1) = (1/15, 1/15 + 1/16)$. So $\nu(m_1) = \theta_1 < 1 = \nu(z)$, and $\nu(z - m_1) = \theta_1$. A root $w \ne 0$ of $D_2$ has $w^{255} = z - m_1$, so
$$\nu(w) = \frac{\theta_1}{255}.$$
Next $P = A_1 \circ A_2$, with $A_j(X) = X^{q_j} - zX$. We have $A_2(w) = w(w^{255} - z) = -m_1w$, with the value
$$\nu(A_2(w)) = \theta_1 + \frac{\theta_1}{255} = \frac{256\,\theta_1}{255} > \frac{1}{15}.$$
For $\nu(y) > 1/15$ we have $16\,\nu(y) > 1 + \nu(y)$, so $\nu(A_1(y)) = \nu(zy) = 1 + \nu(y)$. So every $w \ne 0$ in $W_2$ gives
$$\nu(P(w)) = 1 + \frac{256\,\theta_1}{255},$$
which lies in the interval $(1.0669, 1.1297)$. This is the value $\zeta + q_2\theta_1/(q_2 - 1)$ of Section 9.71.

The approximation and the norm. By (T4), $\nu(t_1 - b_2) = 2 + \theta_2 + \sigma_3$, with $\theta_2 \in (1/255, 1/255 + 1/256)$. Each conjugate place $\nu_w$, $w \ne 0$, of Proposition 9.86.9, part 4, gives $t_1 - b_2$ the value $1 + 256\theta_1/255$, which is less than $2$. By part 3 of that proposition the norm of $t_1 - b_2$ has the value
$$\nu(\Phi_2(t_1)) = \nu(t_1 - b_2) + 255\Big(1 + \frac{256\,\theta_1}{255}\Big) = \nu(t_1 - b_2) + 255 + 256\,\theta_1.$$

A small set of polynomials. Step 2 of the proof of Theorem 9.85.14 depends on a problem only through its set $\mathcal{P}$ of polynomials. Take $\mathcal{P} = \{X - c\}$ with $c \in U$, and take $\pi_1 = x_1$, so $\gamma_1 = 1$. Here $P^{[1]} = 1$, so $\lambda = \nu(t_1 - c)$, and we may take $\gamma_0 = \lambda$. The level $2$ works for $\mathcal{P}$ if $2 + \theta_2 + \sigma_3 > \lambda + 1$, that is, if $\lambda < 1 + \theta_2 + \sigma_3$. For $c = 0$ we get $\lambda = \nu(t_1) = \varepsilon_0 < 1$, so $N = 1$, $\pi = x_1$ and $\omega = (t_1 - b_2)/x_1$, with $\nu(\omega) = 1 + \theta_2 + \sigma_3$. At a conjugate place, $\nu_w(\omega) = \nu(P(w)) - 1 = 256\theta_1/255 > 0$. So every conjugate place $\nu_w$, $w \ne 0$, dominates $T$ (Lemma 9.87.7). Hence $T$ is not isolated, whatever the ring $R_V$ is, and Proposition 9.86.8 does not apply to it (Theorem 9.87.8 and Proposition 9.87.11). The choice $\pi = x_1^2$, which Steps 2 to 4 of the proof of Theorem 9.85.14 also allow, has $\nu(\pi) = 2$ in the window $[\max(\lambda, 1 + 256\theta_1/255), \nu(t_1 - b_2))$. For it no conjugate place has a center on $T$, and with the numbers $E_i$ of Section 9.87 added to $\Sigma_V$ the special state is fine (Proposition 9.87.14). Whether that state is isolated is open (Section 9.87, The next step).

### Exercises

1. Let $(S, D_S)$ be a state of $F$. Show that it is $F$-descendable by itself. Let $G \in \operatorname{Ext}(F)$ lie in the fraction field of $S^h$. Show that $(R'_G, D_S)$ is $F$-descendable by $(S, D_S)$. *Hint:* $S \subseteq S^h$, and $d = 1 \cdot d$. For the second claim use $R'_G = S^h \cap G$ (Lemma 3.45.7, part 4).
2. At the smallest choice of Example 9.84.12, show that $[G_2 : F_{ex}] = 256$ and that $\nu(P(w)) = 1 + 256\theta_1/255$ for each $w \ne 0$ in $W_2$. *Hint:* follow the worked example. Check that $\nu(A_2(w)) > \kappa_1$, so that the term $zy$ of $A_1(y)$ dominates.
3. Prove Lemma 9.86.11, part 1, for $e = 2$ by a direct computation. *Hint:* for $P = a(X - c_1)(X - c_2)$ compute $P^{[1]}$ and $P^{[2]}$, and divide by $P(t)$.
4. Let $G \subseteq G'$ be fields of $\operatorname{Ext}(F)$ with M($G$). Show M($G'$). *Hint:* Corollary 14.15.4 shows that $F^h$ is a henselization of $G$. Then use Lemma 3.45.8.
5. Show that $G_1 = F_{ex}$. Explain why Proposition 9.86.6, part 2, starts at $n = 2$. *Hint:* Step 10 of the proof of Theorem 9.71.8 gives $R_1 = X$ and $r_1 = t_2$. The level $1$ gives SD($F/F$), which holds trivially, and Proposition 9.86.9 needs $n \ge 2$ for a nontrivial extension.

### What stays open

1. M($F_{ex}$). By Proposition 9.86.6 it is SD($G_n/F_{ex}$) for all $n \ge 2$. For $m = 2$ it holds for each admissible choice (Theorem 9.92.5 and Corollary 9.92.7). For $m \ge 3$ it holds for the paddings of fields with $m = 2$, and it is conditional otherwise (Remark 9.92.12).
2. The strict étale form of the special states (Remark 9.86.5). It is sufficient for M($F_{ex}$). We do not know whether it is necessary.
3. Isolation. The centers of the conjugate places $\nu_w$, $w \ne 0$, on $A'$ differ from the center of $\nu$ (Corollary 9.87.2). There is no lower bound for $\min_{w \ne 0}\nu(P(w))$ that grows with $n$: the minimum is $\zeta + q_2\theta_1/(q_2 - 1)$ at every level (Theorem 9.87.9). A special state with $\nu(\pi) < \max_{w \ne 0}\nu(P(w))$ is not isolated (Theorem 9.87.8); fine special states avoid the conjugate places (Proposition 9.87.14). It is open whether some fine special state that solves a given problem is isolated with $D_V \subseteq T^\times \cdot F$. A positive answer for every problem would give M($F_{ex}$) (Corollary 9.87.23).
4. The degree reduction over the states of $F_{ex}$ of Remark 9.86.16: a number $d_0$ such that for each problem $\Pi$ of $F_{ex}$ there is a problem $\Pi'$ of degree at most $d_0$, and each state of $F_{ex}$ that solves $\Pi'$ also solves $\Pi$. With SD for the one level $G_{n_0(d_0)}$, it would give M($F_{ex}$). The form that also uses the states of the fields $G \in \operatorname{Ext}(F_{ex})$ is false (Theorem 9.89.2).
5. Do the fields of kind (K2) or (K3) have a state? If yes, they are counterexamples of Type I to Question 9.85.25 (Corollary 9.86.19). If Question 9.77.12 has the answer no, the question remains for kind (K3) (Proposition 9.88.22). There is nothing to check if the kinds (K2) and (K3) are both empty, in particular for $m = 1$ (Remark 9.88.14). Section 9.88 reduces the question to purely transcendental fields (Theorem 9.88.13) and shows that on a field with a state the outcome of M is forced (Proposition 9.88.26).
6. If M($F_{ex}$) fails, is $F_{ex}$ of Type I or of Type II? That is: is there $G \in \operatorname{Ext}(F_{ex})$ with M($G$), not contained in any field $E(\eta)$ with $\eta \in F^h$ (Proposition 9.86.20)? By Lemma 9.89.6 these are the fields $G$ that are not purely transcendental over $E$. Such fields exist (Example 9.89.8).
7. Question 9.85.25 in general. By Proposition 9.86.7 it contains statement 1 of Remark 14.14.16 for the two Kummer test valuations, which is an open case of local uniformization.

### What this section does not prove

1. It does not decide M($F_{ex}$) for any choice. Section 9.92 decides it for $m = 2$ (Theorem 9.92.5).
2. It does not answer Question 9.85.25 or Question 3.59.15.
3. It does not prove SD($G_n/F_{ex}$) for any $n \ge 2$. Section 9.92 proves it for $m = 2$ (Corollary 9.92.7).
4. It does not show that no level $G_n$ has M, and it does not show that an obstruction must live in problems of unbounded degree.
5. It does not treat the tower $E(s_n)$ on the side of $E$ of Remark 9.84.11, item 7. That tower does not satisfy Setting 9.85.11 (Remark 9.85.10). The tower over $U$ of Section 9.85 is a different tower. For it the weak form M$^h$ holds (Theorem 9.85.14), with a level uniform in the degree (Theorem 9.86.15). Item 7 is still not covered.
6. It formalizes only some of its statements in Lean, and some only in part (see their Lean lines). The Lean forms take any ring $H$ with $S \subseteq H$ and $H \cap F \subseteq S$ in place of $S^h$, or a map $S \mapsto S^h$ with the named hypothesis `Singularity.T5DescentStates.IsHenselizationOfStates`. They do not prove that $(R'_G, D_S)$ is a state. The statements of this section on $F_{ex}$ are not in Lean.

### The next step

The smallest test of Proposition 9.86.8 at $F_{ex}$ is the isolation of a fine special state at the level $n = 2$ for the smallest choice of Example 9.84.12. There $\nu(P(w)) = 1 + 256\theta_1/255$ for all $w \ne 0$ (the worked example). The special states with $\pi = x_1$ are not isolated (Proposition 9.87.11). Take $\mathcal{P} = \{X\}$ and $\pi = x_1^2$, with the numbers $E_i$ in $\Sigma_V$. The task is to decide whether the residue map $\rho$ of Proposition 9.87.16 maps $T \cap F$ onto $R_V$ (Theorem 9.87.18), for instance by finding generators $Y_j(b_2)$ of the maximal ideal of $R_V$ whose scaled Taylor coefficients lie in $R_V$ (Corollary 9.87.19). By Proposition 9.87.20 the $Y_j$ cannot all be constant.

### Status

- Definitions 9.86.1, 9.86.12, 9.86.14 and 9.86.17, Lemmas 9.86.2 and 9.86.11, Theorems 9.86.3 and 9.86.15, Corollaries 9.86.4 and 9.86.19, Propositions 9.86.6, 9.86.7, 9.86.8, 9.86.9, 9.86.13, 9.86.18 and 9.86.20, and Remarks 9.86.5, 9.86.10, 9.86.16 and 9.86.21 are results, definitions and remarks of this project from the desc research notes, checked by the referee report on them, which found them correct after its repairs. Remarks 9.86.10 and 9.86.21 are heuristics. We apply the repairs R1 (the 9.85 numbers, and rank one in Corollary 9.86.4 and Proposition 9.86.6), R2 (Corollary 9.86.4 and Remark 9.86.5), R3 (the proof of Theorem 9.86.3, part 2), R4 (Proposition 9.86.7), R5 (Proposition 9.86.8 and the paragraphs after it), R6 (Proposition 9.86.9), R7 (Remark 9.86.10), R8 (Proposition 9.86.13 and Theorem 9.86.15), R9 (Definition 9.86.17 and Proposition 9.86.18), R10 (Corollary 9.86.19), R11 (Remark 9.86.21), R12 (What this section does not prove, item 5) and R13 (one new section, with pointers elsewhere).
- The referee report on the iso research notes found that Remark 9.86.10 draws the wrong conclusion for isolation and that the worked example, What stays open, item 3, and The next step rested on it. They are corrected, with pointers to Section 9.87 (Corollary 9.87.2, Theorems 9.87.8 and 9.87.9, Remark 9.87.10, Proposition 9.87.11).
- The referee report on the h4 research notes found that the last bullet of Remark 9.86.16 and What stays open, item 4, called a false statement open. The degree reduction over the states of all $G \in \operatorname{Ext}(F_{ex})$ is false (Theorem 9.89.2). The form over the states of $F_{ex}$ is open (Definition 9.89.4). They are corrected, with pointers to Section 9.89.
- Left out: the summary, Section 2.3 and the error list of the research notes, and their plan for the handbook, which the referee report replaces (repair R13). The sentence "With this reading the equivalence is correct" is left out, because the equivalence holds only in the descendable reading (repair R2). The sentence that an obstruction of Type II would have to live in problems of unbounded degree is left out, because it is not supported (repair R11). The hedge on the residue field of the test valuations and the misquoted value groups are left out (repair R4). The note's point that Theorem 9.86.15 covers the tower of Remark 9.84.11, item 7, is left out, because that is a different tower (repair R12). The parenthesis on the use of Lemma 9.14.9 is replaced by the direct citation (repair R8).
- Relativity: the results on $F_{ex}$ are relative to Theorems 9.71.8, 9.71.9 and 9.71.10, Corollary 9.85.15 and Corollary 9.79.15. Proposition 9.86.13 rests on Lemma 9.14.9, which has had no outside reading. Proposition 9.86.7 rests on Section 14.17. Corollary 9.86.19 is relative to Corollary 9.77.3, parts 1 and 2. Theorem 9.86.3 and Proposition 9.86.18 use Lemma 3.45.8, which an outside expert has not read.
- In Lean (tamnd/singularity-lean#1169): Definition 9.86.1; Lemma 9.86.2, in part; Theorem 9.86.3; Corollary 9.86.4, statements 1 to 3; Proposition 9.86.6, except part 2 and the last sentence of part 1; and the remark after Proposition 9.86.6. The Lean line of each statement gives the details and the named hypotheses. The other statements of this section are not in Lean.
- Section 9.95 removes the hypothesis $D_T \subseteq T^\times \cdot F$ from Proposition 9.86.8, part 3, for a regular $T$ when the residue field is $k$ (Corollary 9.95.11). We add one sentence after the proof of Proposition 9.86.8.
- No outside expert has read this section.

### Notes and references

The section rests on two observations. The first is that M($F$) is a statement about the henselizations of the states of $F$: under M($F$) every state of every finite extension inside $F^h$ fits inside the henselization of a state of $F$. So the descent from the henselization is equivalent to M, and it can be tested state by state. The second is a compactness bound. Elements of bounded degree over $U$ cannot approximate $t_1$ too well (Lemma 9.14.9), and the Taylor jumps of a polynomial are bounded by the distance from $t_1$ to its roots. So the level at which the tower over $U$ solves a problem depends only on the degree of the problem.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: henselizations are immediate in rank one, and the extensions of a valuation to a finite extension are conjugate under the automorphisms of a normal hull and correspond to the irreducible factors over the henselization, in Proposition 9.86.9.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Theorem 15.1 (the dimension formula for a flat local homomorphism) and Theorem 23.7 (i) (the descent of regularity along a flat local homomorphism), in Proposition 9.86.8.
- [Lan02] S. Lang, Algebra, revised third edition, Graduate Texts in Mathematics 211, Springer, 2002. Used: Chapter VIII, Theorem 4.12 (a regular extension and a free extension are linearly disjoint), in Proposition 9.86.9, part 1.
- [Stacks] The Stacks project, the chapter on commutative algebra, the section on henselization. Used: the universal property of the henselization of a local ring, in the paragraph after Proposition 9.86.8.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV, Section 18.6. Used: the same universal property, as in fact (d) of Section 3.45.
