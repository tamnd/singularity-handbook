---
title: "Change of generator, rigidity of FIN, and blocked monomial towers"
nodes: []
sources: [Kuh-book, Lan02]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Change of generator, rigidity of FIN, and blocked monomial towers

Section 9.18 ends with Question 9.18.21. Its part 1 asks for FIN at $U = k(x, t_2)$ on (O2), and its strategy asks first for a full check of the change of generator of Remark 9.18.13. This section does that check, and it adds three things. First, the change of generator under FIN becomes a proposition: the new field $F_V = K_0(t_1, V)$ lies in (O2), it has the same henselization and the same status of M as $F$, and it has no gap at its new base (Proposition 9.19.3). With FIN at both bases, every field of (O2) can be moved to a field of (O2) with no gap on either side (Corollary 9.19.6). So FIN at both bases does not give M on (O2) by itself: a second statement is needed. Second, FIN at $U$ is the statement that the gaps of the finite extensions of $h(U)$ inside $A(U)$ reach $0$ (Propositions 9.19.9 to 9.19.11). If FIN fails, there is a chain of fields of (O2) with the same henselization, the same failure of M and gaps that tend to $0$. Every result of the handbook that excludes a field from (O2) holds for each member of this chain, so none of them can see the chain (Remark 9.19.16). Third, we return to the monomial twisted towers of Section 9.18. Without resonance the residuals of such a tower have an exact formula, and the tower is blocked when a sequence built from its values has finitely many right records (Theorem 9.19.22). This blocks explicit sequences with values of order $2^{-n}$, where Theorem 9.18.17 says nothing (Corollary 9.19.23).

A simple remark comes first. On cell 4 with $\tau(F) = 2$, a field lies in (O) exactly when M fails for it (Remark 9.19.1). So the question "does M hold on (O2)?" is the question "is (O2) empty?". We reword Questions 9.10.17 and 9.11.18 in this form.

The section does not prove FIN on any part of (O), it does not prove M on any class of cell 4, and it does not build a tower for (IT'). It ends with an updated map of cell 4 and with the question for the next round (Question 9.19.26).

The tools are Theorem 9.4.6, Lemma 9.11.8, the Galois theory of finite $p$-groups, the lemma of König on finitely branching trees, and Hensel's lemma. Each statement that uses a result from outside the handbook says so.

### Setting

We keep the Setting of Section 9.18: the data of T5-R, the big field $\mathbb{M}$, the fields $K_0 = k(x)$, $E = K_0(t_1)$ and $U = K_0(t_2)$, the henselizations inside $F^h$, and the numbers $\delta^{ac} = \operatorname{dist}(t_1, U^{ac})$ and $\delta^* = \operatorname{dist}(t_1, K^*)$ with $K^* = K^*_U$. For a field $B$ with $K_0 \subseteq B \subseteq F^h$ we write $N(B) = h(B)$ and $A(B) = B^{ac} \cap F^h$, and $K^*_B$ is the perfect hull of the absolute ramification field of $h(B)$. For a second field $F'$ with $B \subseteq F'^h$ we write $A_{F'}(B) = B^{ac} \cap F'^h$. FIN at $B$ means $[A(B) : N(B)] < \infty$.

The data $(x, t_1, t_2)$ have two sides. Side 2 is the base $k(x, t_2)$ with the element $t_1$: this is the side of Sections 9.16 to 9.18, with the numbers $\delta^{ac}$ and $\delta^*$. Side 1 is the base $k(x, t_1)$ with the element $t_2$. A gap on side 2 means $A(U) \ne N(U)$. By Theorem 9.16.18, part 4, and Theorem 9.17.12, part 3, this is the same as $\delta^* < \delta^{ac}$.

A field $N$ with $N(U) \subseteq N \subseteq A(U)$ and $[N : N(U)] < \infty$ is called a *finite N*. For a finite N we put
$$\delta^*_N = \operatorname{dist}(t_1, N \cdot K^*), \qquad \operatorname{gap}(N) = \delta^{ac} - \delta^*_N.$$
Since $N \cdot K^* \subseteq U^{ac}$, we have $\operatorname{gap}(N) \ge 0$ when $\delta^{ac} < \infty$.

We use these results of other sections by number.

- Theorem 4.1.2 (the henselian rational form) and Theorem 4.2.11 (henselization).
- Theorem 3.47.2, part 3, Definition 3.58.2, Lemma 3.58.4, Theorem 3.58.7, Definition 3.59.1 and Corollary 3.59.11.
- Lemma 9.1.2, the table of cells of Section 9.1 with its paragraphs on good pairs and on the algebraic type, and Example 9.1.8.
- Lemma 9.2.2 and Theorem 9.2.4.
- Proposition 9.3.2.
- Theorem 9.4.6 and Proposition 9.4.15.
- Definition 9.8.1, Lemma 9.8.2, Proposition 9.8.8, part 2, Lemma 9.8.14, Theorem 9.8.15 and Question 9.8.26.
- Definition 9.10.15, Theorem 9.10.16, parts 3 and 5, and Question 9.10.17.
- Lemma 9.11.8, Theorem 9.11.10 and Question 9.11.18.
- Corollary 9.12.3, part 1.
- Theorem 9.16.2, part 1, Proposition 9.16.10, Theorem 9.16.18, Remark 9.16.21, part 2, Lemma 9.16.23, and Propositions 9.16.24 and 9.16.25.
- Lemmas 9.17.1 and 9.17.3, Proposition 9.17.9, Theorem 9.17.10, Remark 9.17.11, Theorem 9.17.12, and Propositions 9.17.13, 9.17.18 and 9.17.20.
- Theorem 9.18.1, Corollary 9.18.2, Proposition 9.18.7, Lemma 9.18.10, Corollary 9.18.11, Remark 9.18.13, Lemmas 9.18.14 to 9.18.16, Theorem 9.18.17, Corollary 9.18.18, Example 9.18.19, Remark 9.18.20 and Question 9.18.21.

### The class (O2) and the change of generator

**Remark 9.19.1 (on (O2), M fails by definition).** Let $F$ lie in cell 4, with $\tau(F) = 2$. Then $F$ lies in (O) if and only if M($F$) fails. So (O2) is the class of the fields of cell 4 with $\tau(F) = 2$ for which M fails, and
$$\text{M holds on (O2)} \iff \text{(O2) is empty} \iff \text{M holds on each field of cell 4 with } \tau(F) = 2.$$
A negative answer to Question 9.8.26 makes (O2) empty. The converse is not known: (O2) is empty if M holds on each field of cell 4 with $\tau(F) = 2$, even if such fields exist. So Question 9.8.26 asks for strictly more than the emptiness of (O2).

Status: a result of this project. It comes from the round 14 research notes, and the referee report on them checked it. The text after Theorem 9.10.16 nearly says this already. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Let $F$ lie in (O), and suppose that M($F$) holds. We check that $B = E$ and $\eta = t_2$ form a datum of Theorem 9.4.6. The field $F$ is a valued function field over $k$ of rank one (Lemma 9.1.2, part 3). We have $k \subseteq E \subseteq F$, $t_2 \in F \subseteq F^h$, $F = E(t_2) \subseteq h(E(t_2))$, and M($E(t_2)$) is M($F$). Since $\tau(F) = 2$, the field $F$ lies in no closure $\operatorname{cl}(u)$ with $u \in \mathbb{M}$, so $F \not\subseteq \operatorname{cl}(t_1) = \operatorname{cl}(E)$. Lemma 9.11.8 with $B = E$ and $\eta = t_2$ gives $\operatorname{dist}(t_2, E^{ac}) < \infty$. So condition 3 of Definition 9.10.15 fails, against $F \in$ (O). Theorem 9.10.16, part 5, with $B = E$ and $\eta = t_2$, gives the same conclusion.

Conversely, let M($F$) fail. Condition 1 of Definition 9.10.15 is cell 4. Condition 2 holds, because (C) holds at no $V$ when $\tau(F) = 2$ (Proposition 9.8.8, part 2). Condition 3 holds, because a datum of Theorem 9.4.6 would give M($F$). So $F$ lies in (O), and in (O2). $\square$

So the second half of Question 9.11.18, "if so, does M($F$) hold for it?", has the answer no for each field, and the real content of the question is whether (O2) is empty. We reword Questions 9.10.17 and 9.11.18 in this form. The remark also gives a way to recognize (O2) without a check of condition 3 of Definition 9.10.15 by hand: it is enough to know cell 4, $\tau(F) = 2$ and the failure of M.

**Remark 9.19.2 ($\tau$ depends only on $F^h$).** Let $F'$ be a field with $F'^h = F^h$ inside $\mathbb{M}$. Then $\tau(F') = \tau(F)$.

Status: a result of this project. It comes from the round 14 research notes, and the referee report on them checked it and gave the short proof below. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Let $S \subseteq \mathbb{M}$. The field $\operatorname{cl}(S)$ is algebraically closed (Lemma 9.8.2, part 1), and $F^h$ is algebraic over $F$. So $F \subseteq \operatorname{cl}(S)$ if and only if $F^h \subseteq \operatorname{cl}(S)$. The same holds for $F'$, and $F'^h = F^h$. So $F \subseteq \operatorname{cl}(S)$ if and only if $F' \subseteq \operatorname{cl}(S)$. Definition 9.8.1 uses only the sets $S = \emptyset$ and $S = \{u\}$ with $u \in \mathbb{M}$, and not the generators of $F$. So it gives the same value of $\tau$ for $F$ and $F'$. $\square$

The next proposition is Remark 9.18.13 with all clauses checked. Its proof uses FIN only in the first step.

**Proposition 9.19.3 (change of generator under FIN).** Let $F$ lie in (O2), and let FIN hold at $U$. Then there is $V \in A(U)$, transcendental over $K_0$, with $\operatorname{dist}(V, K_0) < \infty$ and $A(U) = h(K_0(V)) = U^h(V)$. Put $F_V = K_0(t_1, V)$. Then:

1. $F_V \subseteq F^h$, $F \subseteq h(F_V)$, $F_V^h = F^h$, $\hat F_V = \hat F$ and $\tau(F_V) = 2$.
2. $(x, t_1, V)$ are data of Target T5 for $F_V$, with $\lambda_1(F_V) = \lambda_1 < \infty$ and $\lambda_2(F_V) = \sup\nu(V - E) \le \operatorname{dist}(V, E^{ac}) < \infty$. So they are data of T5-R.
3. M($F$) holds if and only if M($F_V$) holds. So M($F_V$) fails.
4. $V$ has algebraic type over $E$, the data $(x, t_1, V)$ are in Setting S in the main case, there is no good pair inside $F_V$, and $F_V$ lies in cell 4 and in (O2).
5. $A_{F_V}(K_0(V)) = A(U) = h(K_0(V))$. So side 2 of $F_V$ has no gap. Also $\operatorname{dist}(t_1, K^*_{K_0(V)}) = \operatorname{dist}(t_1, K_0(V)^{ac}) = \delta^{ac}$, and $t_1$ has transcendental type over $K^*_{K_0(V)}$.
6. Side 1 does not change: $A_{F_V}(E) = A(E)$ and $N_{F_V}(E) = h(E)$. So $F_V$ has a gap on side 1 if and only if $F$ has one, and FIN at $E$ holds for $F_V$ if and only if it holds for $F$.

Status: a result of this project. It comes from the round 14 research notes, and the referee report on them checked it after repairs, which we apply: we cite Theorem 9.10.16, part 3, for $\lambda_1 < \infty$ and Lemma 9.18.10 for $V$, we apply Theorem 9.17.12 to the data $(x, t_1, V)$ directly and with no swap, we say that clause 1 of Definition 3.59.1 is M($E$), and we mark the numbers of part 5 as relative to [Ax70, p. 417]. That mark is now dropped: the numbers of part 5 come from Theorem 9.17.12, parts 3 and 4, which no longer need [Ax70]. The field statement of part 5 needs no outside input. The proposition upgrades Remark 9.18.13. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Step 0 (the element $V$). By FIN, Lemma 9.18.10, part 1, applies to $N = A(U)$. It gives $V \in A(U)$, transcendental over $K_0$, with $A(U) = h(K_0(V))$ and $\operatorname{dist}(V, K_0) < \infty$. The element $t_2$ lies in $U^h \subseteq A(U) = h(K_0(V))$, so it is algebraic over $K_0(V)$. The element $V$ lies in $U^{ac}$. Both are transcendental over $K_0$, so $K_0(V)^{ac} = U^{ac}$. The field $U^h(V)$ is finite over the henselian field $U^h$, so it is henselian. It contains $K_0(V)$, so it contains $h(K_0(V)) = A(U)$ (Theorem 4.2.11, part 1). It lies in $A(U)$. So $A(U) = U^h(V)$.

From now on the proof uses only these facts: $V \in F^h$, $V$ is transcendental over $K_0$, and $t_2 \in h(K_0(V))$. It uses FIN only in Step 0.

(1) We have $t_1 \in F^h$ and $V \in F^h$, so $F_V \subseteq F^h$. Inside the henselian field $F^h$, the henselization of a subfield is the smallest henselian subfield that contains it, so it is monotone in the subfield (Theorem 4.2.11, part 1). So $t_2 \in h(K_0(V)) \subseteq h(F_V)$, and $F = K_0(t_1, t_2) \subseteq h(F_V)$. Hence $F^h \subseteq h(F_V) \subseteq F^h$. The valuation has rank one, so a henselization lies in the completion, and $\hat F_V = \hat F$. Remark 9.19.2 gives $\tau(F_V) = \tau(F) = 2$.

(2) Clauses 1 to 3 of Definition 9.1.1 hold for $F_V$, because $F_V \subseteq F^h$ carries the restricted valuation, and $x$, $t_1$ and $E$ do not change. Clause 4: $t_1$ is transcendental over $U^{ac} = K_0(V)^{ac}$, so $t_1$ and $V$ are algebraically independent over $K_0$, and $V$ is transcendental over $E$. We have $F_V = E(V) = k(x, t_1, V)$. The extension $F_V/E$ is immediate, because $E \subseteq F_V \subseteq F^h$ and $F^h$ is immediate over $K_0$ (Lemma 9.1.2, part 2, and a henselization is immediate). So $(x, t_1, V)$ are data of Target T5. The number $\lambda_1$ does not change, and it is finite by Theorem 9.10.16, part 3. For $\lambda_2(F_V)$: we have $F \subseteq h(E(V))$ by part 1, and $F \not\subseteq \operatorname{cl}(E) = \operatorname{cl}(t_1)$ because $\tau(F) = 2$. Lemma 9.11.8 for $F$, with $B = E$ and $\eta = V$, gives $\operatorname{dist}(V, E^{ac}) < \infty$. So $\lambda_2(F_V) = \sup\nu(V - E) \le \operatorname{dist}(V, E^{ac}) < \infty$.

(3) The fields $F$ and $F_V$ are valued function fields over $k$ of rank one (Lemma 9.1.2, part 3, for both data). We apply Theorem 9.4.6 twice. First, let M($F_V$) hold. Take the ambient field $F$, $B = E \subseteq F$ and $\eta = V \in F^h$. Then $F \subseteq h(E(V))$ by part 1, M($E(V)$) is M($F_V$), and $\operatorname{dist}(V, E^{ac}) < \infty$ by part 2. So M($F$) holds. Second, let M($F$) hold. Take the ambient field $F_V$, $B = E \subseteq F_V$ and $\eta = t_2 \in F^h = F_V^h$. Then $F_V \subseteq F^h = h(E(t_2))$, M($E(t_2)$) is M($F$), and $\operatorname{dist}(t_2, E^{ac}) < \infty$ by Lemma 9.11.8 for $F$ with $B = E$ and $\eta = t_2$. So M($F_V$) holds. By Remark 9.19.1, M($F$) fails, so M($F_V$) fails.

(4) The element $V$ is transcendental over $E$ and $F_V/E$ is immediate, so $\nu(V - E)$ has no largest element (Lemma 9.2.2, part 1). Since $\lambda_2(F_V) < \infty$, the element $V$ is not dense over $E$. So its approximation type over $E$ is transcendental or algebraic (Definition 3.58.2). If it is transcendental, then $V$ is a limit of a pseudo Cauchy sequence in $E$ of transcendental type (Lemma 3.58.4), and Theorem 3.58.7, with M($E$) from Proposition 9.3.2, gives M($E(V)$) = M($F_V$). This contradicts part 3. So $V$ has algebraic type over $E$.

The paragraph of Section 9.1 on the algebraic type uses only the data of T5-R and the algebraic type of the second generator. Applied to $(x, t_1, V)$, it gives Setting S in the main case: clause 1 of Definition 3.59.1 is M($E$), which holds by Proposition 9.3.2 and does not depend on the second generator; clause 2 is part 2 above; and clauses 3 to 5 come from the algebraic type of $V$ over $E$, with a new pseudo Cauchy sequence in $E$ with the limit $V$, a new least degree $d_V$, a new polynomial $g_V$ and new roots. If $F_V = k(x, u, v)$ for a good pair $(u, v)$ in $F_V$, then $x, u, v$ are algebraically independent (Lemma 9.1.2, part 3), and Corollary 3.59.11 gives M($F_V$), against part 3. So $F_V$ lies in cell 4. With $\tau(F_V) = 2$ and the failure of M($F_V$), Remark 9.19.1 gives $F_V \in$ (O2).

(5) By Step 0 and part 1, $K_0(V)^{ac} = U^{ac}$ and $F_V^h = F^h$. So $A_{F_V}(K_0(V)) = U^{ac} \cap F^h = A(U) = h(K_0(V))$. Side 2 of the data $(x, t_1, V)$ is the base $k(x, V)$ with the element $t_1$, and $V$ plays the role of $t_2$. So Theorem 9.17.12 applies to these data, which are data of T5-R by part 2. Its part 3, in the direction "$A = N$ gives $\delta^* = \delta^{ac}$", gives $\operatorname{dist}(t_1, K^*_{K_0(V)}) = \operatorname{dist}(t_1, K_0(V)^{ac})$, and the right side is $\operatorname{dist}(t_1, U^{ac}) = \delta^{ac}$. Its part 4 on (O2), which uses the same direction, gives the transcendental type.

(6) The field $E$ does not change, and $F_V^h = F^h$. So $A_{F_V}(E) = E^{ac} \cap F^h = A(E)$, and the henselization of $E$ inside $F_V^h$ is $h(E)$. $\square$

*What the change costs.* No clause of Definition 9.1.1, of the main case of Definition 3.59.1, of cell 4 or of Definition 9.10.15 fails for $F_V$. The auxiliary data of Setting S on side 1 change: the pseudo Cauchy sequence, the degree $d$, the polynomial $g$, the root $\eta$ and the number $\delta$ are now those of $V$ over $E$, and $\lambda_2(F_V) = \sup\nu(V - E)$ is only known to be finite. The numbers of side 2 also change with the element: $\delta^{ac}$ stays the same, but $\lambda'_2 = \operatorname{dist}(t_1, K_0(V))$ need not equal $\operatorname{dist}(t_1, U)$. A statement about $F$ that uses $g$, $d$ or condition H2 on side 1 must be proved again for $F_V$. Since $F_V$ lies in (O2), each result of the handbook stated for (O2) applies to $F_V$ as it stands.

The proof of parts 1 to 4 gives a test for M on cell 4 that does not assume the failure of M.

**Corollary 9.19.4 (a good pair after a change of generator gives M).** Let $F$ lie in cell 4, with $\tau(F) = 2$. Let $V \in F^h$ be transcendental over $K_0$ with $t_2 \in h(K_0(V))$, and put $F_V = K_0(t_1, V)$. If $V$ has transcendental type over $E$, or if $F_V = k(x, u, v)$ for a good pair $(u, v)$ in $F_V$, then M($F$) holds.

Status: a result of this project. The referee report on the round 14 research notes asks for this form. We state it with no hypothesis on M and with no FIN hypothesis. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The facts $F_V \subseteq F^h$, $F \subseteq h(E(V))$ and $\operatorname{dist}(V, E^{ac}) < \infty$ follow as in the proof of Proposition 9.19.3, parts 1 and 2, which uses only that $F$ is data of T5-R with $\tau(F) = 2$. As there, $(x, t_1, V)$ are data of Target T5, so $F_V$ is a valued function field over $k$ of rank one, and $x, t_1, V$ are algebraically independent over $k$. If $V$ has transcendental type over $E$, Lemma 3.58.4, Theorem 3.58.7 and Proposition 9.3.2 give M($F_V$). If $F_V = k(x, u, v)$ for a good pair, Corollary 3.59.11 gives M($F_V$). In both cases Theorem 9.4.6, with the ambient field $F$, $B = E$ and $\eta = V$, gives M($F$). $\square$

So, on cell 4 with $\tau(F) = 2$, a good pair need not be looked for among the elements of $F$ only. Any second generator $V \in F^h$ with $t_2 \in h(K_0(V))$ may be used, and by Lemma 9.18.10, part 1, such generators exist for each finite N.

The next proposition needs no hypothesis on (O) or on $\tau$. Without $\tau(F) = 2$ the data $(x, t_1, V)$ need not be data of T5-R, because $V$ can be dense over $E$ when $F \subseteq \operatorname{cl}(t_1)$. So we state it with the field statement "$A = N$" in place of "no gap".

**Proposition 9.19.5 (FIN does not depend on the generator).** Let $F$ be data of T5-R, and let $V \in A(U)$ be transcendental over $K_0$.

1. $K_0(V)^{ac} = U^{ac}$, $K_0(V)^{ac} \cap F^h = A(U)$, and $[A(U) : h(K_0(V))] < \infty$ if and only if $[A(U) : U^h] < \infty$.
2. FIN holds at $U$ if and only if there is $V' \in F^h$, algebraic over $U$ and transcendental over $K_0$, with $K_0(V')^{ac} \cap F^h = h(K_0(V'))$. For such $V'$ we have $t_2 \in h(K_0(V'))$, $K_0(t_1, V')^h = F^h$ and $A(U) = U^h(V') = h(K_0(V'))$.
3. If FIN fails at $U$, then $[A(U) : h(K_0(V))] = \infty$. If also $t_2 \in h(K_0(V))$, then $F_V = K_0(t_1, V)$ has $F_V^h = F^h$ and $A_{F_V}(K_0(V)) = A(U) \ne h(K_0(V))$.

Status: a result of this project. It comes from the round 14 research notes, and the referee report on them checked it after a repair, which we apply: with no hypothesis on $\tau$ we do not claim that $F_V$ is data of T5-R, and we read "no gap" as $A = N$. Part 2 improves Remark 9.18.13, part 4: it derives $t_2 \in h(K_0(V'))$ and does not assume it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The element $V$ is algebraic over $U$ and transcendental over $K_0$, so $U$ is algebraic over $K_0(V)$, and $K_0(V)^{ac} = U^{ac}$. So $K_0(V)^{ac} \cap F^h = A(U)$. Let $C$ be the compositum of $U^h$ and $h(K_0(V))$ inside $A(U)$. The field $U^h(V)$ is finite over $U^h$, henselian, and it contains $K_0(V)$, so it contains $h(K_0(V))$, and $C = U^h(V)$. The field $h(K_0(V))(t_2)$ is finite over $h(K_0(V))$, henselian, and it contains $K_0(V, t_2) \supseteq U$, so it contains $U^h$, and $C = h(K_0(V))(t_2)$. So $C$ is finite over both fields, and $[A(U) : U^h]$, $[A(U) : C]$ and $[A(U) : h(K_0(V))]$ are all finite or all infinite.

(2) Let FIN hold. The proof of Lemma 9.18.10, part 1, uses only the data of T5-R, Theorem 9.2.4, Theorem 9.16.2, part 1, and Theorem 4.1.2. With $N = A(U)$ it gives $V' \in A(U)$, transcendental over $K_0$, with $A(U) = h(K_0(V'))$. By part 1, $K_0(V')^{ac} \cap F^h = A(U) = h(K_0(V'))$. Conversely, let $V'$ be as stated. By part 1, $A(U) = K_0(V')^{ac} \cap F^h = h(K_0(V'))$. Since $t_2 \in A(U)$, we get $t_2 \in h(K_0(V'))$, so $F \subseteq h(K_0(t_1, V'))$ and $K_0(t_1, V')^h = F^h$. The proof of part 1 gives $U^h(V') = C \supseteq h(K_0(V')) = A(U)$, so $A(U) = U^h(V')$, which is finite over $U^h$.

(3) The first claim is part 1. If $t_2 \in h(K_0(V))$, the proof of Proposition 9.19.3, part 1, gives $F_V^h = F^h$, and then $A_{F_V}(K_0(V)) = U^{ac} \cap F^h = A(U)$, which is not $h(K_0(V))$ by the first claim. $\square$

So FIN at $U$ is a property of the field $A(U)$ and not of the generator $t_2$: it holds for one generator $V \in A(U)$ if and only if it holds for each.

**Corollary 9.19.6 (both sides at once).** Let $F$ lie in (O2), and let FIN hold at $E$ and at $U$. Then there are $W \in A(E)$ and $V \in A(U)$, transcendental over $K_0$, with finite distance to $K_0$, such that the field $F_{W,V} = K_0(V, W)$, with the data $(x, V, W)$, satisfies:

1. $F_{W,V}^h = F^h$, $F_{W,V}$ lies in (O2), and M($F_{W,V}$) holds if and only if M($F$) holds;
2. $K_0(W)^{ac} \cap F^h = h(K_0(W)) = A(E)$ and $K_0(V)^{ac} \cap F^h = h(K_0(V)) = A(U)$, so $F_{W,V}$ has no gap on either side;
3. $V$ has transcendental type over $K^*_{K_0(W)}$, and $W$ has transcendental type over $K^*_{K_0(V)}$; and $V$ has algebraic type over $h(K_0(W))$, and $W$ has algebraic type over $h(K_0(V))$.

So M holds on (O2), that is (O2) is empty, as soon as both of these statements hold:

- (a) FIN holds at both bases for each field of (O2);
- (b) no field of (O2) has $A(E) = N(E)$ and $A(U) = N(U)$ at once.

FIN at both bases is not enough by itself: statement (b) is also needed. By Remark 9.19.1, statement (b) says that each field of cell 4 with $\tau(F) = 2$ and with no gap on either side has M.

Status: a result of this project. It comes from the round 14 research notes, and the referee report on them checked it. The sentence on (b) and part 3 are from the referee report. Part 3 was relative to [Ax70, p. 417] in its first half. It no longer needs [Ax70]: the first half uses Theorem 9.17.12, part 4, which now has a proof without [Ax70]. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1), (2) Proposition 9.19.3 gives $V \in A(U)$ and $F_V = K_0(t_1, V)$ in (O2), with $F_V^h = F^h$, the same status of M as $F$, and $A_{F_V}(E) = A(E)$ finite over $h(E)$ (part 6). By Theorem 9.11.10, part 3, the swapped data $(x, V, t_1)$ of $F_V$ also lie in (O2). Their side 2 is the base $K_0(t_1) = E$ with the element $V$, and its field $A$ is $E^{ac} \cap F^h = A(E)$, which is finite over $h(E)$. So FIN holds at the base of side 2 of the swapped data, and Proposition 9.19.3 applies to them. It gives $W \in A(E)$, transcendental over $K_0$, with $\operatorname{dist}(W, K_0) < \infty$ and $A(E) = h(K_0(W))$, and the field $K_0(V, W)$ with the data $(x, V, W)$ in (O2), with the same henselization $F^h$ and the same status of M as $F_V$, hence as $F$. Its side 2, with the base $K_0(W)$, has $A = K_0(W)^{ac} \cap F^h = A(E) = h(K_0(W))$ by part 5 of Proposition 9.19.3 for the swapped data. Its side 1, with the base $K_0(V)$, does not change by part 6 of the same result: $A = K_0(V)^{ac} \cap F^h = A(U) = h(K_0(V))$.

(3) The data $(x, V, W)$ and, by Theorem 9.11.10, part 3, the data $(x, W, V)$ lie in (O2), and both sides have $A = N$. Theorem 9.17.12, part 4, for these two data gives the transcendental types. Lemma 9.18.10, part 2, applied to the data $(x, V, W)$ with $N = h(K_0(W))$, and to the data $(x, W, V)$ with $N = h(K_0(V))$, gives the algebraic types.

For the consequence, let $F$ lie in (O2), and let (a) hold. Then $F_{W,V}$ lies in (O2) and has no gap on either side, against (b). $\square$

So on a field of (O2) with no gap on either side, the whole change from algebraic to transcendental type on each side happens between the henselization of the base and the perfect hull of its tame closure, as in Corollary 9.18.11. Statement (b) is again a statement about fields for which M fails, so the obstruction of Remark 9.19.16(d) below applies to it as well.

The mechanism of Proposition 9.19.3 can be seen in the field $F_*$, which lies in cell 3 (Corollary 9.18.2). The next example uses the change $t_1 \to \vartheta'$ on side 1 of $F_*$. It also answers Exercise 9 of Section 9.18.

**Example 9.19.7 (FIN at both bases of $F_*$).** Let $F = F_*$ (Theorem 9.8.15), with $p = 2$, $t_1 = \vartheta'^2 + \vartheta'$, $t_2 = \vartheta' + z$ and $E = K_0(t_1)$, and put $F' = K_0(\vartheta', t_2)$ and $E' = K_0(\vartheta')$.

1. $\vartheta' \in A(E) \setminus E^h$, and $F'^h = F_*^h$.
2. $(x, t_2, \vartheta')$ are data of T5-R for $F'$.
3. $\operatorname{dist}(t_2, E') = \operatorname{dist}(t_2, K^*_{E'}) = \operatorname{dist}(t_2, E'^{ac}) = 2$, and $t_2$ has transcendental type over $E'$. So $(\vartheta', t_2)$ is a good pair in $F'$.
4. $A(E) = h(E') = E^h(\vartheta')$, and $[A(E) : E^h] = 2$.

With Theorem 9.18.1, part 3, FIN holds at both bases of $F_*$. The gap of $F_*$ on side 1 (Proposition 9.17.18, part 1: $\operatorname{dist}(t_2, K^*_E) = 0 < 2$) disappears after the change of generator $t_1 \to \vartheta'$.

Status: a computation. It comes from the round 14 research notes, and the referee report on them checked it and gave the stronger part 3. It uses only the direction "$\delta^* = \delta^{ac}$ gives $A = N$" of the gap criterion, so it needs no outside input beyond Theorem 9.8.15, Lemma 9.8.14 and Proposition 9.17.18, part 1.

This statement is not in Lean.

*Proof.* (1) Proposition 9.17.18, part 1, gives $\vartheta' \in A(E) \setminus E^h$, so $\vartheta' \in F_*^h$ and $F' \subseteq F_*^h$. Also $F_* = K_0(\vartheta'^2 + \vartheta', t_2) \subseteq F'$. So $F'^h = F_*^h$.

(2) Each field between $K_0$ and $F_*^h$ is immediate over $K_0$, because $F_*^h$ is. So $K_0(t_2)/K_0$ and $F'/K_0(t_2)$ are immediate. The element $t_2$ is transcendental over $K_0$, and $\vartheta'$ is transcendental over $K_0(t_2)$, because $F'$ is algebraic over $F_*$ and so has transcendence degree $2$ over $K_0$. Finally $\sup\nu(\vartheta' - K_0(t_2)) \le \operatorname{dist}(\vartheta', K_0(t_2)^{ac}) < \infty$ by Theorem 9.8.15, part 4.

(3) The field $E'$ contains $E$, and $\vartheta'$ is algebraic over $E$, so $E'^{ac} = E^{ac}$, and $\operatorname{dist}(t_2, E'^{ac}) = \operatorname{dist}(t_2, E^{ac}) = 2$ by Proposition 9.17.18, part 1. By Lemma 9.8.14, part 3, $(z_N)$ is a pseudo Cauchy sequence in $E'$ of transcendental type with the limit $z$, and $\nu(z - z_N) \to 2$. Put $b_N = \vartheta' + z_N \in E'$. Then $\nu(t_2 - b_N) = \nu(z - z_N) \to 2$. So
$$2 \le \operatorname{dist}(t_2, E') \le \operatorname{dist}(t_2, K^*_{E'}) \le \operatorname{dist}(t_2, E'^{ac}) = 2.$$
The sequence $(b_N)$ is a pseudo Cauchy sequence in $E'$ with the limit $t_2$. For $f \in E'[X]$, put $g(Z) = f(\vartheta' + Z) \in E'[Z]$. Then $f(b_N) = g(z_N)$, and $\nu(g(z_N))$ is eventually constant. So $(b_N)$ is of transcendental type, and $t_2$, which is transcendental over $E'$ since $z$ is, has transcendental type over $E'$ (Lemma 3.58.4).

(4) By part 3, the numbers $\delta^*$ and $\delta^{ac}$ of side 2 of the data $(x, t_2, \vartheta')$ (the base $k(x, \vartheta')$ with the element $t_2$) are equal. Theorem 9.16.18, part 4, for these data of T5-R gives $E'^{ac} \cap F'^h = h(E')$. The left side is $E^{ac} \cap F_*^h = A(E)$. The field $E^h(\vartheta')$ is henselian, it contains $E'$, and it lies in $h(E')$, which contains $E^h$ and $\vartheta'$. So $h(E') = E^h(\vartheta')$. Its degree over $E^h$ is $2$, because $\vartheta'$ is a root of $X^2 + X + t_1$ and $\vartheta' \notin E^h$. $\square$

### FIN through gaps and Frobenius levels

In this part $F$ lies in (O2). Then $\delta^{ac}$ is finite: it is the constant $\delta_1$ of Corollary 9.12.3, part 1 (Remark 9.16.21, part 2). We do not prove FIN at $U$. We show that it is the statement that the gaps of the finite N reach $0$, and that a failure of FIN gives a chain of fields of (O2) that no exclusion result of the handbook can see.

**Lemma 9.19.8 (two identities).** Let $N$ be a finite N.

1. The absolute ramification field of $N$ is $N \cdot U^r$, and $K^*_N = N \cdot K^*$. So $\delta^*_N = \operatorname{dist}(t_1, K^*_N)$.
2. If $N = h(K_0(V))$ with $V \in N$ transcendental over $K_0$, then $K_0(V)^{ac} = U^{ac}$ and $K^*_{K_0(V)} = N \cdot K^*$.

Status: a result of this project. It comes from the round 14 research notes, and the referee report on them checked it. It holds for each field of the data of T5-R. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The field $N$ is separable over $U^h$ (Theorem 9.16.2, part 1), so $U^{sep}$ is also a separable closure of $N$. Let $G = \operatorname{Gal}(U^{sep}/U^h)$, let $G^r$ be its ramification subgroup, with the fixed field $U^r$, and let $G_N = \operatorname{Gal}(U^{sep}/N)$. The ramification subgroup of $G_N$ is defined by the same condition on the same automorphisms, for the unique extension of the valuation [Kuh-book], so it is $G^r \cap G_N$. By Galois theory, its fixed field is the compositum of the fixed fields, $N \cdot U^r$. A separable algebraic extension $B$ of $U^r$ has the perfect hull $B \cdot (U^r)^{1/p^\infty}$ (Exercise 4 of Section 9.18). With $B = N \cdot U^r$ we get $K^*_N = N \cdot U^r \cdot K^* = N \cdot K^*$.

(2) The element $V$ lies in $U^{ac}$, and $t_2 \in N = h(K_0(V))$ is algebraic over $K_0(V)$. So $K_0(V)^{ac} = U^{ac}$. The henselization of $K_0(V)$ is $N$, so part 1 gives $K^*_{K_0(V)} = K^*_N = N \cdot K^*$. $\square$

With $N = A(U)$ under FIN, part 2 says that the field $K^*_{K_0(V)}$ of Proposition 9.19.3, part 5, is $A(U) \cdot K^*$. So that part says again what Corollary 9.18.11, part 2, says.

**Proposition 9.19.9 (the change of generator at each finite level).** Let $F$ lie in (O2), and let $N$ be a finite N. By Lemma 9.18.10, part 1, $N = h(K_0(V_N))$ for some $V_N \in N$, transcendental over $K_0$, with $\operatorname{dist}(V_N, K_0) < \infty$. Put $F_N = K_0(t_1, V_N)$. Then, with no FIN hypothesis:

1. $F_N^h = F^h$, $\hat F_N = \hat F$ and $\tau(F_N) = 2$;
2. $(x, t_1, V_N)$ are data of T5-R;
3. M($F_N$) holds if and only if M($F$) holds, so M($F_N$) fails;
4. $F_N$ lies in cell 4 and in (O2);
5. side 2 of $F_N$ has the base $K_0(V_N)$, with $A_{F_N}(K_0(V_N)) = A(U)$, $N_{F_N}(K_0(V_N)) = N$, the number $\delta^{ac}$ and the number $\delta^*_N$. So $F_N$ has a gap on side 2 if and only if $N \ne A(U)$, and then $\delta^*_N < \delta^{ac}$. If $N = A(U)$, then $\delta^*_N = \delta^{ac}$;
6. side 1 does not change: $A_{F_N}(E) = A(E)$ and $N_{F_N}(E) = h(E)$.

Status: a result of this project. It comes from the round 14 research notes, and the referee report on them checked it after repairs, which we apply: we cite Lemma 9.18.10, part 1, we apply Theorem 9.17.12 to the data $(x, t_1, V_N)$ with no swap, and we mark the last claim of part 5 as relative to [Ax70, p. 417]. That mark is now dropped: the last claim of part 5 comes from Theorem 9.17.12, part 3, which no longer needs [Ax70]. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The proof of Proposition 9.19.3 uses FIN only in Step 0. From part 1 on it uses only $V \in F^h$, $V$ transcendental over $K_0$, and $t_2 \in h(K_0(V))$. These hold for $V_N$, since $t_2 \in U^h \subseteq N = h(K_0(V_N))$. So the proofs of parts 1 to 4 and 6 of Proposition 9.19.3 go through with $V = V_N$. For part 5: $K_0(V_N)^{ac} = U^{ac}$ (Lemma 9.19.8, part 2), so $A_{F_N}(K_0(V_N)) = U^{ac} \cap F^h = A(U)$ and $\operatorname{dist}(t_1, K_0(V_N)^{ac}) = \delta^{ac}$. By Lemma 9.19.8, part 2, the number $\delta^*$ of side 2 of $F_N$ is $\operatorname{dist}(t_1, N \cdot K^*) = \delta^*_N$. Theorem 9.16.18, part 5, for the data $(x, t_1, V_N)$ gives $\delta^*_N < \delta^{ac}$ when $N \ne A(U)$, and Theorem 9.17.12, part 3, gives $\delta^*_N = \delta^{ac}$ when $N = A(U)$. $\square$

**Proposition 9.19.10 (the gaps along the discs).** Let $F$ lie in (O2), and let $N(s)$ for $s < \delta^{ac}$ be the fields of Proposition 9.17.9.

1. Each $N(s)$ is a finite N, and $A(U)$ is the increasing union of the $N(s)$.
2. $\delta^*_{N(s)} \ge s$, that is $\operatorname{gap}(N(s)) \le \delta^{ac} - s$.
3. The supremum of $\delta^*_N$ over the finite N is $\delta^{ac}$, and $\operatorname{gap}(N) = 0$ if and only if $N = A(U)$.
4. FIN holds at $U$ if and only if the infimum of $\operatorname{gap}(N)$ over the finite N, which is $0$ by part 3, is attained.
5. If FIN holds at $U$, the set of the numbers $\operatorname{gap}(N)$ is finite. If FIN fails, it is an infinite subset of $(0, \infty)$ with the infimum $0$.

Status: a result of this project. It no longer needs [Ax70]: it uses Proposition 9.17.9, Theorem 9.17.12, part 1, and Proposition 9.19.9, part 5, and none of them now uses [Ax70]. It comes from the round 14 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By Proposition 9.17.9, parts 1 and 2, each $N(s)$ is finite and separable over $N(U) = U^h$, the fields $N(s)$ increase with $s$, and their union is $A(U)$. So each $N(s)$ lies in $A(U)$.

(2) Theorem 9.17.12, part 1, gives $\operatorname{dist}(t_1, N(s) \cdot K^*) \ge s$.

(3) The first claim follows from part 2 and from $\delta^*_N \le \delta^{ac}$. The second is Proposition 9.19.9, part 5.

(4) If FIN holds, $N = A(U)$ is a finite N with $\operatorname{gap}(N) = 0$. If FIN fails, no finite N equals $A(U)$, so each gap is positive by part 3, and the infimum $0$ is not attained.

(5) If FIN holds, the finite N are the fields between $U^h$ and $A(U)$, and the finite separable extension $A(U)/U^h$ has only finitely many intermediate fields. If FIN fails, the gaps are positive with the infimum $0$ (parts 2 and 4), so they take infinitely many values. $\square$

**Proposition 9.19.11 (the chain).** Let $F$ lie in (O2), and let FIN fail at $U$. Then there are real numbers $s_1 < s_2 < \cdots < \delta^{ac}$ with $s_j \to \delta^{ac}$ such that the fields $N_j = N(s_j)$ increase strictly. Put $V_j = V_{N_j}$ and $F_j = F_{N_j}$ as in Proposition 9.19.9. Then:

1. $N_j = h(K_0(V_j))$, $N_1 \subsetneq N_2 \subsetneq \cdots$, and $\bigcup_jN_j = A(U)$. Each $N_j$ is finite, separable and immediate over $U^h$, so $(N_j)$ is a chain as in Lemma 9.16.23, part 1, and (IT') holds for $U^h$.
2. Each $F_j$ lies in (O2), $F_j^h = F^h$, M($F_j$) fails, $A_{F_j}(K_0(V_j)) = A(U)$, and $0 < \operatorname{gap}(N_j) \le \delta^{ac} - s_j$, so $\operatorname{gap}(N_j) \to 0$.
3. Along the chain these do not change: $F^h$, $\hat F$, $\tau = 2$, $\delta^{ac}$, $A(U)$, $A(E)$, $h(E)$ and the status of M. These change: the base $K_0(V_j)$ of side 2, its henselization $N_j$, the number $\delta^*_{N_j}$, the number $\lambda_2(F_j) = \sup\nu(V_j - E)$, the distance $\operatorname{dist}(V_j, E^{ac})$, and the data of Setting S of $V_j$ over $E$.

Status: a result of this project. It no longer needs [Ax70]: it uses Propositions 9.17.9 and 9.19.10, and neither now uses [Ax70]. It comes from the round 14 research notes, and the referee report on them checked it. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The fields $N(s)$ are finite over $U^h$, they increase with $s$, and their union $A(U)$ is infinite over $U^h$. So for each $s < \delta^{ac}$ there is $s' > s$ with $N(s') \ne N(s)$: otherwise $A(U) = N(s)$. Take any $s_1 < \delta^{ac}$. Given $s_j$, choose $s_{j+1} > \max(s_j, \delta^{ac} - 1/j)$ with $N(s_{j+1}) \ne N(s_j)$. This is possible, because $N(s) \supseteq N(s_j)$ for $s \ge s_j$, and there is such an $s$ above any number below $\delta^{ac}$. Then $s_j \to \delta^{ac}$, the $N_j$ increase strictly, and their union is $A(U)$, since the $N(s)$ increase. Each $N_j$ is immediate over $U^h$, because $N_j \subseteq F^h$. The rest is Propositions 9.19.9 and 9.19.10. The list in part 3 follows from $F_j^h = F^h$, from $K_0(V_j)^{ac} = U^{ac}$ and from part 6 of Proposition 9.19.9. $\square$

The link to (IT') goes one way only. Proposition 9.16.24, part 1, says that a failure of FIN gives (IT') at $U^h$, and Proposition 9.19.11 gives an explicit chain that exhausts $A(U)$. The construction in the other direction, Proposition 9.16.24, parts 2 and 3, builds from a chain for (IT') a field $F'$ with $F' \subseteq \operatorname{cl}(u)$, so $\tau(F') \le 1$. It never returns to (O2). So (IT') for $U^h$ alone cannot decide FIN on (O2). A blocking result for (IT') at $U^h$ would prove FIN at $U$ on (O2), by Proposition 9.16.24, part 1. The only blocking results we have are for monomial twisted towers (Theorem 9.18.17 and the last part of this section), and the chain of Proposition 9.19.11 is not of that shape (Remark 9.19.16(b)).

**Proposition 9.19.12 (the chain at the perfect level).** Let $F$ lie in (O2), let FIN fail at $U$, and put $I = A(U) \cdot K^*$. By Theorem 9.17.10, $I = \operatorname{IC}(K^*(t_1)/K^*)$. There are fields $K^* = K'_0 \subsetneq K'_1 \subsetneq K'_2 \subsetneq \cdots$ inside $I$, with union $I$, such that:

1. each $K'_{i+1}/K'_i$ is Galois of degree $p$, so $K'_{i+1} = K'_i(b_i)$ with $b_i^p - b_i \in K'_i$, and it is immediate;
2. each $K'_i$ is a perfect tame base, and for each $b \in K'_{i+1} \setminus K'_i$ we have $\mu_{K'_i}(b) = \kappa_{K'_i}(b) = \operatorname{dist}(b, K'_i)$;
3. the numbers $\gamma_i = \operatorname{dist}(t_1, K'_i)$ do not decrease, $\gamma_i < \delta^{ac}$ for each $i$, and $\gamma_i \to \delta^{ac}$.

Status: a result of this project. It no longer needs [Ax70]: it uses Proposition 9.19.11 and Theorem 9.17.10, and neither now uses [Ax70]. It comes from the round 14 research notes, and the referee report on them checked it after repairs, which we apply: the $p$-groups come from Lemma 9.17.1 inside the handbook, and the strictness of the chain comes from the linear disjointness of Theorem 9.16.18, part 2. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Let $N_j$ be the chain of Proposition 9.19.11, and put $N_0 = U^h$. By Theorem 9.16.18, part 2, $A(U)$ and $K^*$ are linearly disjoint over $U^h$. So $[N_jK^* : K^*] = [N_j : U^h]$, which increases strictly with $j$, and $N_jK^* \subsetneq N_{j+1}K^*$. The field $K^*$ is a perfect tame base (Theorem 9.16.18, part 1), so each $N_jK^*$, which is finite over $K^*$, is a perfect tame base (Lemma 9.17.1, part 2). The extension $N_{j+1}K^*/N_jK^*$ is finite and separable. Let $M_j$ be its Galois closure inside $U^{ac}$. By Lemma 9.17.1, part 3, $P = \operatorname{Gal}(M_j/N_jK^*)$ is a $p$-group. Let $Q = \operatorname{Gal}(M_j/N_{j+1}K^*)$. In a finite $p$-group each subgroup is joined to the whole group by a chain of subgroups, each normal of index $p$ in the next [Lan02, Chapter I, Section 6]. So there is a chain $Q = P_0 \subsetneq P_1 \subsetneq \cdots \subsetneq P_r = P$ with $P_l$ normal of index $p$ in $P_{l+1}$. The fixed fields give a chain of fields from $N_jK^*$ up to $N_{j+1}K^*$, each Galois of degree $p$ over the one before. By Lemma 9.17.1, parts 2 and 3, each such step over a perfect tame base is an Artin-Schreier extension. We join these chains for $j = 0, 1, 2, \dots$ and number the fields $K'_i$. They lie in $I$, and their union is $\bigcup_jN_jK^* = A(U) \cdot K^* = I$.

(1) The steps are Galois of degree $p$ and Artin-Schreier by construction. They are immediate by Lemma 9.17.1, part 1.

(2) Lemma 9.17.1, part 2, and Lemma 9.17.3.

(3) The fields increase, so the $\gamma_i$ do not decrease. Each $K'_i$ lies in some $N_{j+1}K^*$, and $\operatorname{dist}(t_1, N_{j+1}K^*) = \delta^*_{N_{j+1}} < \delta^{ac}$ by Proposition 9.19.9, part 5, since $N_{j+1} \ne A(U)$. Each $N_jK^*$ is some $K'_i$, and $\delta^*_{N_j} \ge s_j$ by Proposition 9.19.10, part 2, with $s_j \to \delta^{ac}$. $\square$

So a failure of FIN gives an infinite tower of immediate Artin-Schreier extensions of perfect tame bases, along which the distance of $t_1$ rises strictly below $\delta^{ac}$ and tends to $\delta^{ac}$. Proposition 9.17.13 is the statement at one level.

**Proposition 9.19.13 (the Frobenius levels).** Let $F$ lie in (O2). For a finite N and $l \ge 0$ put
$$D(N, l) = p^{-l}\operatorname{dist}(t_1^{p^l}, N), \qquad \varepsilon_l(N) = p^l\delta^{ac} - \operatorname{dist}(t_1^{p^l}, N) = p^l(\delta^{ac} - D(N, l)).$$

1. $D(N, l)$ does not decrease in $l$ or in $N$, and $\lim_lD(N, l) = \delta^*_N$. Also $\varepsilon_l(N) \ge 0$ and $\varepsilon_{l+1}(N) \le p\,\varepsilon_l(N)$.
2. $\lim_lp^{-l}\varepsilon_l(N) = \operatorname{gap}(N)$. So FIN holds at $U$ if and only if $\varepsilon_l(N) = o(p^l)$ for some finite N, and then $N = A(U)$.
3. If $\sup_l\varepsilon_l(N) < \infty$ for some finite N, then $N = A(U)$, and FIN holds at $U$.

Two further facts are known. By Lemma 9.18.10, part 2, $\varepsilon_0(N) > 0$ for each finite N, so level $0$ always has a gap. By Corollary 9.18.11, $\lim_lp^{-l}\operatorname{dist}(t_1^{p^l}, A(U)) = \delta^{ac}$ in all cases.

Status: a result of this project. It comes from the round 14 research notes, and the referee report on them checked it. Part 1 is Proposition 9.18.7 at the base $N$. In part 2 the direction "FIN gives $\varepsilon_l(N) = o(p^l)$" uses Proposition 9.19.9, part 5. It was relative to [Ax70, p. 417] through that part, and it no longer needs [Ax70], since that part now rests on Theorem 9.17.12, part 3. The other direction and part 3 need no outside input. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Proposition 9.18.7, parts 1 to 3, for the data $(x, t_1, V_N)$ of Proposition 9.19.9, whose base has the henselization $N$, gives that $D(N, l)$ does not decrease in $l$, with the limit $\operatorname{dist}(t_1, K^*_{K_0(V_N)})$, which is $\delta^*_N$ by Lemma 9.19.8, part 2. It also gives $\operatorname{dist}(t_1^{p^l}, U^{ac}) = p^l\delta^{ac}$, so $\varepsilon_l(N) \ge 0$. The monotonicity in $N$ holds by inclusion. The inequality $\varepsilon_{l+1}(N) \le p\,\varepsilon_l(N)$ is the monotonicity in $l$, multiplied by $p^{l+1}$.

(2) By part 1, $p^{-l}\varepsilon_l(N) = \delta^{ac} - D(N, l)$ tends to $\delta^{ac} - \delta^*_N = \operatorname{gap}(N)$. If $\varepsilon_l(N) = o(p^l)$, then $\operatorname{gap}(N) = 0$, and $N = A(U)$ by Proposition 9.19.9, part 5, in its direction with no outside input. If FIN holds, then $N = A(U)$ is a finite N with $\operatorname{gap}(N) = 0$, by Proposition 9.19.9, part 5.

(3) A bounded sequence $\varepsilon_l(N)$ is $o(p^l)$. Part 2 gives $N = A(U)$. $\square$

At the base $U^h$ three regimes are possible a priori on (O2): (i) $\sup_l\varepsilon_l(U^h) < \infty$; (ii) $\varepsilon_l(U^h) \to \infty$ with $\varepsilon_l(U^h) = o(p^l)$, so no gap but no bound; (iii) $\varepsilon_l(U^h) \ge cp^l$ with $c > 0$, that is a gap. We can exclude none of them. Part 3 has no known converse: regime (ii) at $N = A(U)$ is not excluded. No example on (O2) can be given while no field of cell 4 with $\tau(F) = 2$ is known (Question 9.8.26). Outside (O2), the next example shows regime (iii) at a base, and regime (i) with the bound $0$ after a change of generator.

**Example 9.19.14 (the Frobenius levels of $F_*$ on side 1).** Let $F = F_*$, and work on side 1: the base is $E = K_0(t_1)$ and the element is $t_2$. Put $\varepsilon_l(B) = 2^l\operatorname{dist}(t_2, E^{ac}) - \operatorname{dist}(t_2^{2^l}, B)$. Then for each $l \ge 0$,
$$\varepsilon_l(E^h) \ge 2^{l+1}, \qquad \varepsilon_l(A(E)) = 0.$$
So at the base $E^h$ the whole of $\operatorname{dist}(t_2, E^{ac}) = 2$ is a gap at each level, and after the change of generator $t_1 \to \vartheta'$ of Example 9.19.7 the gap is $0$ at each level.

Status: a computation. It comes from the round 14 research notes, and the referee report on them checked it. It rests on Proposition 9.17.18, part 1, Lemma 9.8.14 and Example 9.19.7.

This statement is not in Lean.

*Proof.* By Proposition 9.17.18, part 1, $\operatorname{dist}(t_2, E^{ac}) = 2$. The field $E^{ac}$ is perfect, and $a \mapsto a^{2^l}$ is a bijection of $E^{ac}$ that multiplies values by $2^l$. So $\operatorname{dist}(t_2^{2^l}, E^{ac}) = 2^{l+1}$. For $c \in E$ we have $c^{1/2^l} \in E^{1/2^l} \subseteq K^*_E$, so
$$\nu(t_2^{2^l} - c) = 2^l\nu(t_2 - c^{1/2^l}) \le 2^l\operatorname{dist}(t_2, K^*_E) = 0,$$
again by Proposition 9.17.18, part 1. So $\operatorname{dist}(t_2^{2^l}, E) \le 0$. The valuation has rank one, so $E$ is dense in $E^h$, and as in the proof of Proposition 9.18.7, part 1, $\operatorname{dist}(t_2^{2^l}, E^h) = \operatorname{dist}(t_2^{2^l}, E) \le 0$. This gives the first claim. For the second, $A(E) \supseteq E' = K_0(\vartheta')$ by Example 9.19.7, part 4. With the elements $z_N \in E'$ of Lemma 9.8.14, part 3, we have $(\vartheta' + z_N)^{2^l} \in E'$ and
$$\nu\big(t_2^{2^l} - (\vartheta' + z_N)^{2^l}\big) = 2^l\nu(z - z_N) \to 2^{l+1}.$$
So $\operatorname{dist}(t_2^{2^l}, A(E)) \ge 2^{l+1} = \operatorname{dist}(t_2^{2^l}, E^{ac})$, and equality holds, since $A(E) \subseteq E^{ac}$. $\square$

So a bound uniform in the Frobenius level must be asked for some finite N, not for the base $U^h$, and in the only computed example it holds with the bound $0$ after the change of generator.

**Lemma 9.19.15 (the closure of $U$ meets $F^h$ only in $A(U)$).** Let $F$ lie in (O2). Then $\operatorname{cl}(U) \cap F^h = A(U)$. Let $L = L_{t_2}$, and let $S_L$ be the set of elements of $\hat F$ that are separable algebraic over $L$. Then $\hat S_L \cap F^h = A(U)$.

Status: a result of this project. It comes from the round 14 research notes, and the referee report on them checked it. The algebraic closedness of $\operatorname{cl}(U)$ is Lemma 9.8.2, part 1; the underlying fact is that the completion of an algebraically closed valued field of rank one is algebraically closed [BGR, Proposition 3.4.1/3]. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* We have $A(U) \subseteq U^{ac} \subseteq \operatorname{cl}(U)$. Let $y \in \operatorname{cl}(U) \cap F^h$, and suppose that $y$ is transcendental over $U$. The field $F^h$ is algebraic over $F$, so it has transcendence degree $2$ over $K_0$. So $t_1$ is algebraic over $K_0(t_2, y) \subseteq \operatorname{cl}(U)$. The field $\operatorname{cl}(U)$ is algebraically closed (Lemma 9.8.2, part 1), so $t_1 \in \operatorname{cl}(U)$. By Lemma 9.8.2, part 3, $\delta^{ac} = \operatorname{dist}(t_1, U^{ac}) = \infty$. This contradicts $\delta^{ac} < \infty$ on (O2). So $y$ is algebraic over $U$, and $y \in U^{ac} \cap F^h = A(U)$.

For the second claim, $S_L \subseteq L^{ac} \subseteq \operatorname{cl}(U)$, and $\operatorname{cl}(U)$ is closed, so $\hat S_L \subseteq \operatorname{cl}(U)$. Also $A(U) \subseteq S_L$ (Theorem 9.16.2, part 2). So $A(U) \subseteq \hat S_L \cap F^h \subseteq \operatorname{cl}(U) \cap F^h = A(U)$. $\square$

So if FIN fails on (O2), then $\hat S_L$ is a closed subfield of $\hat F$ that is transcendental over $L$, lies in the kernel $M_0 = \hat F^p \cdot L$ of Proposition 9.16.10, part 2, and in $\operatorname{cl}(U)$, and meets $F^h$ only in $A(U)$. This sharpens Proposition 9.16.10, parts 3 and 4: no element of $\hat S_L \cap F^h$ is transcendental over $U$. It gives no contradiction. The invariant $\tau$ records only whether $F$ lies in a closure $\operatorname{cl}(S)$, and not how large the closed field $\operatorname{cl}(U) \cap \hat F$ is.

**Remark 9.19.16 (attempts at a contradiction, and the forms of FIN).** We list the routes to FIN at $U$ on (O2) that we tried, and why each one stops. The chain is that of Proposition 9.19.11.

- (a) Transcendental type over $A(U)$. If $\operatorname{dist}(t_1, A(U)) = \delta^{ac}$, then $t_1$ has transcendental type over the henselian field $A(U)$. This contradicts nothing. Theorem 3.58.7 would give M for $A(U)(t_1)$, but this field is not a function field over $k$, and no descent from it to $F$ is known: Lemma 3.45.8 goes up only. Also we cannot prove $\operatorname{dist}(t_1, A(U)) = \delta^{ac}$: Corollary 9.18.11 gives the Frobenius form, and Theorem 9.17.12 gives it only after $K^*$ is adjoined.
- (b) The chain as a tower for (IT'). The blocking results for (IT') are for monomial twisted towers $s_n = s_{n+1}^p - c_ns_{n+1}$ with monomials $c_n \in K_0$. The chain of Proposition 9.19.11 is not of this shape, for three reasons. (1) $A(U)/U^h$ need not be Galois, and a step $N_{j+1}/N_j$ need not split into Artin-Schreier steps over $U^h$. This happens only over $U^r$ or over $K^*$ (Proposition 9.19.12). (2) Even then, the constant of the next Artin-Schreier step is any element of $K'_i$. It is not tied to $b_{i-1}$ by a fixed additive polynomial with constants in $K_0$, which is the hypothesis of Theorems 9.12.7 and 9.13.1 and of Section 9.18. We know no normal form that turns an Artin-Schreier tower of defect extensions into a twisted tower. (3) Over a field that contains $K^*$ the value group is $p$-divisible, so condition (V1) of Theorem 9.13.1 fails. And we cannot assume an embedding of $F^h$ into the Hahn field $H$ over $K_0$, where the results on towers live.
- (c) The derivation. On (O2) the continuous extension $D$ of $\partial_1$ kills $\hat S_L$ and $t_1^p$ (Proposition 9.16.10). It kills each $t_1^{p^l}$ with $l \ge 1$, so it sees nothing of the levels $l \ge 1$ of Proposition 9.19.13, where a gap lives. At level $0$ it gives $\operatorname{dist}(t_1, \hat S_L) \le \delta_1 = \delta^{ac}$, which is known.
- (d) Blindness. Each exclusion result for (O2) in the handbook (Theorem 9.10.16, parts 5 and 6, and Theorem 9.11.10, part 4) is proved by building a datum that would give M($F$), against Remark 9.19.1. By Proposition 9.19.11 each $F_j$ lies in (O2), with the same failure of M. So each such result holds for each $F_j$, and none of them can contradict the chain. More is true. Each invariant of the pair $(F^h, t_1)$, or of $\hat F$, is the same along the chain: the $p$-degree of $\hat F$ (Corollary 9.12.3), the derivation $\partial_1$ and the kernel of $\partial_2$ (Proposition 9.16.10), $\tau$, $\delta^{ac}$, $A(U)$ and the closure of $S_L$. (The field $L$ changes with the generator, but $L_{V_j}$ is the closure of $N_j$ by Lemma 9.8.2, part 4, so the closure of $L \cdot A(U)$ does not.) So a proof of FIN must use a quantity attached to the second generator, one of those listed in Proposition 9.19.11, part 3.
- (e) Theorems 9.12.7 and 9.13.1 directly. They treat towers whose members are tied by $s_n = \varphi_n(s_{n+1})$ with coefficients of value at least some $\beta > 0$. The generators $V_j$ come from Theorem 4.1.2 by existence only, and nothing ties $V_{j+1}$ to $V_j$ by such a relation. Proposition 9.19.12 gives Artin-Schreier relations, but over the fields $K'_i$, which do not lie in $\hat F$ and have $p$-divisible value groups.
- (f) The swap. Theorem 9.11.10 sends $F_j$ to the data $(x, V_j, t_1)$ in (O2). Their side 1 has the base $K_0(V_j)$ and the element $t_1$, and the field $A$ of that base is again $A(U)$. So the swap renames the question and does not change it.

By Proposition 9.19.10, FIN at $U$ on (O2) is equivalent to each of these two statements:

- (FIN-gap) for each $F$ in (O2), the infimum of $\operatorname{gap}(N)$ over the finite N is attained;
- (FIN-rigid) for each $F$ in (O2), the positive numbers $\operatorname{gap}(N)$ are bounded away from $0$.

We take (FIN-rigid) as the official form of Question 9.18.21, part 1. A stronger statement is gap rigidity: (GR) there is $\epsilon > 0$, depending only on $F^h$ and $t_1$, such that each datum $F'$ of (O2) with $F'^h = F^h$ and first generator $t_1$ has no gap on side 2 or has a gap at least $\epsilon$. By Proposition 9.19.11, (GR) gives FIN at $U$ on (O2). But (GR) quantifies over all second generators $V \in F^h$, and the proof uses only the $V_j$ with $h(K_0(V_j)) \subseteq A(U)$. Restricted to these, (GR) is (FIN-rigid) for the single field $F$. So it adds nothing to (FIN-rigid). Heuristically, (GR) asks for a bound $\kappa_{K'_i}(b_i) \le \delta^{ac} - \epsilon$ for those Artin-Schreier steps of Proposition 9.19.12 that are strict Krasner approximants of $t_1$, since the only known lower bounds for a gap are for one step (Proposition 9.17.13 and Lemma 9.17.3). We do not prove a link in either direction, and we see no reason in the hypotheses of (O2) for such a bound.

Status: a remark. It comes from the round 14 research notes, with the strengthened form of (d), the wording of (b)(3) and the reading of (GR) from the referee report on them. The equivalence of (GR) with a bound on $\kappa$ that the notes claim is not proved, and we state it only as a heuristic.

### Blocked monomial towers

We return to the monomial twisted towers of Section 9.18 and keep its notation: the Hahn field $H = k((t^\Gamma))$ with $\Gamma$ free of finite rank, so $\bigcap_jp^j\Gamma = 0$; levels $n \ge n_1$; elements $s_n \in H$ and monomials $c_n \in K_0$ with
$$s_n = s_{n+1}^p - c_ns_{n+1}, \qquad \nu(s_n) = 0, \qquad \beta_n = \nu(c_n) > 0;$$
the residues $a_n \in k^\times$ of $s_n$, the residuals $r_n = s_n - a_n$ with values $w_n$; the maps $\varphi_m(Y) = Y^p - c_mY$ and $\Phi_{n,N}$; the functions $f_m(e) = \min(pe, e + \beta_m)$ and $F_{n,N}$; and $\Lambda_n = \liminf_NF_{n,N}(\beta_N)$. A level $N$ is good if $w_N \ge \beta_N$ (Lemma 9.18.16), and resonant if $pw_{N+1} = \beta_N$. We assume in addition that $c_n^{1/(p-1)} \in K_0$ for each $n$, as in Lemma 9.18.15, and that some $u \in K_0[s_{n_1}]$ is transcendental over $K_0$. Put $U = K_0(u)$. The normalization of the proof of Proposition 9.17.20, part 3, has these properties, with $u = \theta_0$, $s_n = \theta_n/\rho_n$ and $c_n = \rho_{n+1}^{1-p}$, so $c_n^{1/(p-1)} = \rho_{n+1}^{-1} \in K_0$.

For $n \ge n_1$ we have $s_{n_1} = \Phi_{n_1,n}(s_n)$, so $u \in K_0[s_n]$. So $s_n$ is transcendental over $K_0$ and algebraic over $U$, $K_0(s_n)/K_0$ is immediate, and inside $H$ we have $h(K_0(s_n)) = U^h(s_n)$. The step at $n$ is *proper* if $h(K_0(s_n)) \ne h(K_0(s_{n+1}))$. In the setting of Proposition 9.17.20 we have $U^h(\theta_0, \dots, \theta_n) = U^h(s_n)$, so the proper steps are the steps of degree $p$ of its part 2. A tower with infinitely many proper steps gives (IT') for $U^h$. We also put
$$g_n = p^n\beta_n, \qquad \bar\beta_n = \sup_{m \ge n}\beta_m, \qquad T_n = \sum_{m \ge n}\beta_m, \qquad H_{\ge e} = \{y \in H : \nu(y) \ge e\}.$$
A *right record* of $(g_m)$ is an $n$ with $g_n \le g_m$ for each $m > n$.

**Lemma 9.19.17 (the scaled recursion).** Let $n_1 \le n \le N$. Put $e_N = \beta_N$, $e_m = f_m(e_{m+1})$ for $n \le m < N$, and $E_m = p^me_m$. Then $E_m = \min(E_{m+1}, E_{m+1}/p + g_m)$, and
$$p^{-n}\min_{n \le m \le N}g_m \le F_{n,N}(\beta_N) \le p^{-n}g_N.$$
So $p^{-n}\inf_{m \ge n}g_m \le \Lambda_n \le p^{-n}\liminf_Ng_N$. In particular, if $p^N\beta_N$ does not tend to $\infty$, then $\Lambda_n < \infty$ for each $n$ and $\Lambda_n \to 0$, and Theorem 9.18.17 says nothing.

Status: a result of this project. It comes from the round 14 research notes, and the referee report on them checked it. The upper bound is Corollary 9.18.18, part 4, and Remark 9.18.20 states its meaning. The lower bound is new. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Multiply $e_m = \min(pe_{m+1}, e_{m+1} + \beta_m)$ by $p^m$. This gives the recursion. So $E_m \le E_{m+1}$, and $E_n \le E_N = g_N$. Also $E_{m+1}/p + g_m \ge g_m$, so $E_m \ge \min(E_{m+1}, g_m)$, and induction from $E_N = g_N$ gives $E_n \ge \min(g_n, \dots, g_N)$. Since $F_{n,N}(\beta_N) = e_n = p^{-n}E_n$, the bounds follow. Take the lower limit in $N$. If $\liminf_Ng_N < \infty$, the upper bound is finite and tends to $0$ with $n$. $\square$

So the line that Theorem 9.18.17 cannot cross is the growth of $p^N\beta_N$. A tower with $\Lambda_n = \infty$ needs $\sum_m\beta_m = \infty$ (Corollary 9.18.18, part 3) and $p^N\beta_N \to \infty$.

**Example 9.19.18 (spikes with $\Lambda_n$ of order $p^{-n}$).** Let $\Gamma$ have rank at least $2$, so that $(p - 1)\Gamma$ is dense in $\mathbb{R}$. Let $S$ be an infinite set of integers $m \ge n_1$ whose complement in $\{m \ge n_1\}$ is infinite, and let $0 < c < C$. Choose $\beta_m \in (p - 1)\Gamma$ with $1 \le \beta_m \le 2$ for $m \in S$ and $cp^{-m} \le \beta_m \le Cp^{-m}$ for $m \notin S$. Let $m_0 \ge n_1$ be such that $Cp^{-m} < 1$ and $p^m \ge c$ for $m \ge m_0$. Then:

1. $\sum_m\beta_m = \infty$;
2. $cp^{-n} \le \Lambda_n \le Cp^{-n}$ for $n \ge m_0$, so $\Lambda_n$ is finite and positive;
3. for $N \in S$ and $n_1 \le n \le N$ we have $F_{n,N}(\beta_N) \ge 1 + \#(S \cap [n, N))$, so $\limsup_NF_{n,N}(\beta_N) = \infty$.

Status: a computation. It comes from the round 14 research notes, and the referee report on them checked it after two repairs, which we apply: the claims are for $n \ge m_0$, and the values lie in $(p - 1)\Gamma$. We also allow spike values in $[1, 2]$, as in Example 9.18.19, and so we prove part 3 with a lower bound in place of the equality of the notes.

This statement is not in Lean.

*Proof.* (1) Infinitely many terms are at least $1$.

(2) For $N \notin S$ we have $g_N \le C$, so Lemma 9.19.17 gives $F_{n,N}(\beta_N) \le Cp^{-n}$ along these $N$, and $\Lambda_n \le Cp^{-n}$. For $m \ge m_0$ we have $g_m \ge c$ if $m \notin S$, and $g_m \ge p^m \ge c$ if $m \in S$. So Lemma 9.19.17 gives $F_{n,N}(\beta_N) \ge cp^{-n}$ for each $N \ge n \ge m_0$.

(3) With $e_m$ as in Lemma 9.19.17, the sequence $e_N, e_{N-1}, \dots, e_n$ does not decrease, and $e_m - e_{m+1} = \min((p - 1)e_{m+1}, \beta_m)$. Since $e_{m+1} \ge e_N = \beta_N \ge 1$, each step $m \in S$ adds at least $\min(1, 1) = 1$, and the other steps add at least $0$. So $e_n \ge \beta_N + \#(S \cap [n, N)) \ge 1 + \#(S \cap [n, N))$. $\square$

So Theorem 9.18.17 does not see the spikes: the lower limit picks the levels $N \notin S$. Example 9.18.19 has spikes with $\Lambda_n = 0$; here $\Lambda_n$ is positive of exact order $p^{-n}$. Corollary 9.19.23 below blocks some of these towers.

**Lemma 9.19.19 (existence of towers).** Let $L$ be a field, and let $\psi_n \in L[Y]$ for $n \ge n_1$ be polynomials of degree at least $1$. Put $\Psi_{n,N} = \psi_n \circ \cdots \circ \psi_{N-1}$. For $y \in L$ there is a sequence $(y_n)_{n \ge n_1}$ in $L$ with $y_{n_1} = y$ and $y_n = \psi_n(y_{n+1})$ for each $n$ if and only if $y \in \bigcap_N\Psi_{n_1,N}(L)$.

Status: a result of this project. It comes from the round 14 research notes, and the referee report on them checked it and noted that it holds in each field. It is the lemma of König on finitely branching trees. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The condition is necessary, because $y = \Psi_{n_1,N}(y_N)$. Let $y \in \bigcap_N\Psi_{n_1,N}(L)$. For $n \ge n_1$ let $Z_n$ be the set of $y' \in L$ with $\Psi_{n_1,n}(y') = y$. It is not empty, and it is finite, because $\Psi_{n_1,n}(Y) - y$ is a polynomial of degree at least $1$. For $N \ge n$ we have $\Psi_{n,N}(Z_N) \subseteq Z_n$. These sets are not empty, and they decrease as $N$ grows, so they are constant for large $N$, equal to a nonempty set $P_n \subseteq Z_n$. Take $N$ large for both $n$ and $n + 1$. Then $P_n = \Psi_{n,N}(Z_N) = \psi_n(\Psi_{n+1,N}(Z_N)) = \psi_n(P_{n+1})$. Put $y_{n_1} = y \in P_{n_1}$, and choose inductively $y_{n+1} \in P_{n+1}$ with $\psi_n(y_{n+1}) = y_n$. $\square$

**Proposition 9.19.20 (small towers).** Let $T_{n_1} < \infty$. For $n \ge n_1$ put $R_n = \bar\beta_n/(p - 1) + T_n$ and $e^{(n)}_m = \bar\beta_n/(p - 1) + T_m$ for $m \ge n$. Then for each $m \ge n$, $\varphi_m$ maps $H_{\ge e^{(n)}_{m+1}}$ bijectively onto $H_{\ge e^{(n)}_m}$. So for each $y \in H_{\ge R_n}$ there is a unique sequence $(\sigma_m)_{m \ge n}$ with $\sigma_n = y$, $\sigma_m = \varphi_m(\sigma_{m+1})$ and $\sigma_m \in H_{\ge e^{(n)}_m}$. Each $\sigma_m$ lies in each henselian subfield of $H$ that contains $K_0$ and $y$.

Status: a result of this project. It comes from the round 14 research notes, and the referee report on them checked it. It uses $c_m^{1/(p-1)} \in K_0$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Fix $m \ge n$ and write $e' = e^{(n)}_{m+1}$. Then $(p - 1)e' = \bar\beta_n + (p - 1)T_{m+1} > \bar\beta_n \ge \beta_m$, because $T_{m+1} > 0$, and $e' + \beta_m = e^{(n)}_m$.

Into: if $\nu(X) \ge e'$, then $\nu(X^p) \ge pe' > e' + \beta_m$ and $\nu(c_mX) \ge e' + \beta_m$, so $\nu(\varphi_m(X)) \ge e^{(n)}_m$.

One to one: $\varphi_m$ is additive, and a nonzero $X$ with $\varphi_m(X) = 0$ has $X^{p-1} = c_m$, so $\nu(X) = \beta_m/(p - 1) < e'$.

Onto: let $\nu(y') \ge e' + \beta_m$, and let $W$ be a henselian subfield of $H$ that contains $K_0$ and $y'$. Put $\gamma = c_m^{1/(p-1)} \in K_0$. For $X = \gamma Y$ we have $\varphi_m(X) = \gamma^p(Y^p - Y)$. Put $b = y'/\gamma^p \in W$. Then $\nu(b) = \nu(y') - p\beta_m/(p - 1) \ge e' - \beta_m/(p - 1) > 0$. The residue polynomial of $Y^p - Y - b$ is $Y^p - Y$, and $0$ is a simple root of it. By Hensel's lemma, $Y^p - Y - b$ has a root $Y_0 \in W$ with $\nu(Y_0) > 0$, and then $\nu(Y_0) = \nu(b)$. So $X = \gamma Y_0 \in W$ has $\varphi_m(X) = y'$ and $\nu(X) = \nu(y') - \beta_m \ge e'$.

The sequence $(\sigma_m)$ exists and is unique by these three facts, applied with $W = H$ for $m = n, n + 1, \dots$. By the onto step and induction on $m$, each $\sigma_m$ lies in each henselian subfield of $H$ that contains $K_0$ and $y$. $\square$

**Theorem 9.19.21 (the distance bound for summable values).** Let $T_{n_1} < \infty$, and let the tower have infinitely many proper steps. Then for each $n \ge n_1$,
$$w_n \le \operatorname{dist}(s_n, K_0) \le R_n = \frac{\bar\beta_n}{p - 1} + \sum_{m \ge n}\beta_m.$$
If $\beta_m \le Cp^{-m}$ for each $m \ge n_1$, then $p^n\operatorname{dist}(s_n, K_0) \le C(p + 1)/(p - 1)$. For $p = 2$ this is $2^n\operatorname{dist}(s_n, K_0) \le 3C$.

Status: a result of this project. It comes from the round 14 research notes, and the referee report on them checked it after a repair, which we apply: Proposition 9.16.25 is stated for elements of $\mathbb{M}$, and we use that its proof applies with an algebraic closure of $H$ in place of $\mathbb{M}$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The lower bound holds because $a_n \in k \subseteq K_0$ and $\nu(s_n - a_n) = w_n$. Suppose that $\operatorname{dist}(s_n, K_0) > R_n$, and choose $c \in K_0$ with $\nu(s_n - c) > R_n$. Let $(\sigma_m)_{m \ge n}$ be the sequence of Proposition 9.19.20 for $y = s_n - c$. Put $W = h(K_0(s_n)) \subseteq H$. It is henselian and contains $K_0$ and $y$, so $\sigma_m \in W$ for each $m \ge n$. Put $\kappa_m = s_m - \sigma_m$. Then $\kappa_n = c$, and $\varphi_m$ is additive, so $\kappa_m = \varphi_m(\kappa_{m+1})$ and $\Phi_{n,m}(\kappa_m) = c$. The polynomial $\Phi_{n,m}(X) - c \in K_0[X]$ is separable: its derivative is the constant $\prod_{n \le j < m}(-c_j) \ne 0$. So $\kappa_m$ is separable algebraic over $K_0$. Hence $W(s_m) = W(\kappa_m)$ is a finite separable extension of $W$ inside $K_0^{ac} \cdot W$, and it is immediate over $W$, because it lies in $H$, and $H$ and $W$ both have the value group $\Gamma$ and the residue field $k$.

Proposition 9.16.25, part 3, with $u = s_n$, says that such an extension is trivial. Its hypotheses are that $s_n$ is transcendental over $K_0$ and that $K_0(s_n)/K_0$ is immediate, which hold. It is stated for $u \in \mathbb{M}$, but its proof uses only these two hypotheses, Theorem 4.2.5, the defectlessness of $K_0^h$ and general facts on finite extensions of henselian fields, so it applies with an algebraic closure of $H$ in place of $\mathbb{M}$. So $W(s_m) = W$. The field $h(K_0(s_m))$ lies in the henselian field $W(s_m)$, and it contains $h(K_0(s_n)) = W$, because $s_n \in K_0[s_m]$. So $h(K_0(s_m)) = W$ for each $m \ge n$, and no step after $n$ is proper. This contradicts the hypothesis.

If $\beta_m \le Cp^{-m}$, then $\bar\beta_n \le Cp^{-n}$ and $T_n \le Cp^{-n} \cdot p/(p - 1)$, so $R_n \le Cp^{-n}(1 + p)/(p - 1)$. $\square$

So in the summable regime the elements $s_n$ of a tower for (IT') must come close to the constants $a_n$ at a rate set by the tail of $(\beta_m)$, but they must stay at distance at most $R_n$ from $K_0$: they cannot come closer to $K_0$ than $R_n$.

**Theorem 9.19.22 (blocking without resonance).** Let $n_2 \ge n_1$, and assume

- (A) $\beta_n \notin p\Gamma$ for each $n \ge n_2$.

1. No level $n \ge n_2$ is resonant. If $s_{n_1} \notin K_0$, then for each $n \ge n_2$,
$$w_n = \min_{j \ge 0}p^j\beta_{n+j} = p^{-n}\min_{m \ge n}g_m,$$
the minimum is attained, and the good levels $n \ge n_2$ are exactly the right records $n \ge n_2$ of $(g_m)$.
2. If $(g_m)$ has only finitely many right records, then $s_{n_1} \in K_0$. This is impossible, because $u \in K_0[s_{n_1}]$ is transcendental over $K_0$. So no tower with these $c_n$ exists in $H$, and in particular none gives (IT') for $U^h$.
3. Part 2 applies if (A) holds together with (B) $\beta_n \ge p\beta_{n+1}$ for each $n \ge n_2$. Then $(g_m)$ decreases strictly from $n_2$ on, and no $n \ge n_2$ is a right record.
4. Without (A): if (B) holds, then each good level $n \ge n_2$ is resonant, or $n + 1$ is resonant.

Status: a result of this project. It comes from the round 14 research notes, and the referee report on them checked it. Part 2 also follows from Lemma 9.18.16, which gives infinitely many good levels when $s_{n_1} \notin K_0$, together with part 1. The new content is part 1: the exact formula for the residuals and the identification of good levels with right records. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) A resonance at $n$ means $pw_{n+1} = \beta_n$, which puts $\beta_n$ in $p\Gamma$, against (A). Let $s_{n_1} \notin K_0$. As in the proof of Lemma 9.18.16, all $r_n$ with $n \ge n_1$ are nonzero, so the $w_n$ are positive elements of $\Gamma$. In the identity $r_n = r_{n+1}^p - c_nr_{n+1} - c_na_{n+1}$ of Lemma 9.18.14, part 1, the three terms have the values $pw_{n+1}$, $\beta_n + w_{n+1} > \beta_n$ and $\beta_n$. Without resonance the least of these values is attained once only, so $w_n = \min(pw_{n+1}, \beta_n)$ for $n \ge n_2$. By induction, for each $J \ge 1$,
$$w_n = \min(\beta_n, p\beta_{n+1}, \dots, p^{J-1}\beta_{n+J-1}, p^Jw_{n+J}).$$
If $w_n = p^Jw_{n+J}$ for each $J$, then $w_n \in \bigcap_Jp^J\Gamma = 0$, which is false. So for some $J$ the minimum is $p^j\beta_{n+j}$ for some $j < J$. The formula for $J' = j' + 1$ gives $w_n \le p^{j'}\beta_{n+j'}$ for each $j' \ge 0$. So $w_n = \min_{j \ge 0}p^j\beta_{n+j}$, and the minimum is attained. Multiply by $p^n$. Finally, $w_n \ge \beta_n$ if and only if $\min_{m \ge n}g_m \ge g_n$, that is if and only if $n$ is a right record.

(2) Suppose that $s_{n_1} \notin K_0$, and let $n \ge n_2$ be larger than each right record. By part 1 the minimum of $g_m$ over $m \ge n$ is attained at some $m \ge n$. Then $g_m \le g_{m'}$ for each $m' > m$, so $m$ is a right record and $m \ge n$. This is a contradiction. So $s_{n_1} \in K_0$, and then $u \in K_0[s_{n_1}] = K_0$.

(3) By (B), $g_{n+1} = p^{n+1}\beta_{n+1} \le p^n\beta_n = g_n$, and equality would give $\beta_n = p\beta_{n+1} \in p\Gamma$, against (A). So $g_{n+1} < g_n$ for each $n \ge n_2$, and no $n \ge n_2$ is a right record.

(4) Let $n \ge n_2$ be good, and suppose that neither $n$ nor $n + 1$ is resonant. Without resonance at $n + 1$ we have $w_{n+1} = \min(pw_{n+2}, \beta_{n+1}) \le \beta_{n+1}$, so $pw_{n+1} \le p\beta_{n+1} \le \beta_n$ by (B). Without resonance at $n$ this is strict, and $w_n = \min(pw_{n+1}, \beta_n) = pw_{n+1} < \beta_n$. So $n$ is not good, a contradiction. $\square$

**Corollary 9.19.23 (explicit blocked sequences for $p = 2$).** Let $p = 2$ and $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$. The set $\Gamma \setminus 2\Gamma$ of the $a + b\sqrt2$ with $a$ or $b$ odd is dense in $\mathbb{R}$, since it contains $1 + 2\Gamma$.

1. Choose $\beta_{n_2} \in (\Gamma \setminus 2\Gamma) \cap (2^{-n_2}, 2^{1-n_2})$, and inductively $\beta_{n+1} \in (\Gamma \setminus 2\Gamma) \cap (2^{-n-1}, \beta_n/2)$. Then $2^{-n} < \beta_n < 2^{1-n}$, so $\sum_n\beta_n < \infty$ and $\Lambda_n$ is of order $2^{-n}$, and (A) and (B) hold. So no monomial twisted tower with these values exists in $H$ with $u$ transcendental over $K_0$.
2. In Example 9.19.18 with $p = 2$, take the spike values $\beta_m = 1$ for $m \in S$, and off-spike values $\beta_m \in \Gamma \setminus 2\Gamma$ such that $g_m = 2^m\beta_m$ decreases strictly along the $m \notin S$. Then (A) holds for each $m \ge n_1$, and $(g_m)$ has only finitely many right records. So these spike towers are blocked by Theorem 9.19.22, part 2, although $\Lambda_n < \infty$ and $\sum_m\beta_m = \infty$.
3. If instead the off-spike $g_m$ increase to a limit at most $C$, then $(g_m)$ has infinitely many right records, and Theorem 9.19.22 gives only the formula for $w_n$. We can neither block nor build a tower in this case.

Status: a result of this project. It comes from the round 14 research notes, and the referee report on them checked it. For $p = 2$ the condition $c_n^{1/(p-1)} \in K_0$ is empty, and each value in $\Gamma_{>0}$ is the value of a monomial in $K_0$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The intervals are not empty, since $\beta_n > 2^{-n}$ gives $\beta_n/2 > 2^{-n-1}$. By induction, $\beta_n < \beta_{n-1}/2 < \cdots < 2^{n_2 - n}\beta_{n_2} < 2^{1-n}$. So the sum is finite, and Lemma 9.19.17 with $1 < g_m < 2$ gives $2^{-n} \le \Lambda_n \le 2^{1-n}$. (B) holds by construction and (A) by the choice in $\Gamma \setminus 2\Gamma$. Apply Theorem 9.19.22, part 3.

(2) The off-spike values exist by density: choose them one by one along the $m \notin S$, with $\beta_m \in (\Gamma \setminus 2\Gamma) \cap (c2^{-m}, 2^{-m}g_{m'})$, where $m'$ is the previous off-spike level, and with $\beta_m \le C2^{-m}$ for the first one. The spike value $1$ is not in $2\Gamma$, so (A) holds. Let $m_0$ be as in Example 9.19.18 with also $2^{m_0} > C$. A spike $m \ge m_0$ has $g_m = 2^m > C \ge g_{m'}$ for each later off-spike $m'$, and there is one, because the complement of $S$ is infinite. So it is not a right record. An off-spike $m$ is not a right record, because the next off-spike level has a smaller $g$. So each right record is below $m_0$.

(3) An off-spike $m$ is a right record if each later $g_{m'}$ is at least $g_m$. When the off-spike $g_m$ increase and the spike values $2^m$ are larger than $C$, this holds for each off-spike $m \ge m_0$. Part 1 of Theorem 9.19.22 then gives the formula for $w_n$ and nothing more. $\square$

**Remark 9.19.24 (conditions (A) and (B) for $\theta_n$ and $\pi_n$).** Take the normalization of the proof of Proposition 9.17.20, part 3: $\theta_0 = u$, $\theta_{n+1}^p - \theta_{n+1} = \pi_n\theta_n$ with monomials $\pi_n$, $\mu_n = \nu(\theta_n) < 0$ for $n \ge n_1$, monomials $\rho_n \in K_0$ with $\rho_{n+1}^p = \pi_n\rho_n$, $s_n = \theta_n/\rho_n$ and $c_n = \rho_{n+1}^{1-p}$. Then $\beta_n = (p - 1)(-\mu_{n+1})$, and $p\mu_{n+1} = \nu(\pi_n) + \mu_n$ (Proposition 9.17.20, part 2). So:

- (A) holds from $n_1$ on if and only if $\mu_n \notin p\Gamma$ for each $n > n_1$, because $p - 1$ is a unit modulo $p$ and $\Gamma/p\Gamma$ is a vector space over $\mathbb{F}_p$;
- (B) holds from $n_1$ on if and only if $\nu(\pi_n) \ge 0$ for each $n > n_1$, because $\beta_n \ge p\beta_{n+1}$ means $p\mu_{n+2} \ge \mu_{n+1}$, that is $\nu(\pi_{n+1}) \ge 0$.

So Theorem 9.19.22, part 3, says: a monomial twisted tower in this normalization with $\mu_n < 0$ for large $n$, with $\mu_n \notin p\Gamma$ for large $n$ and with $\nu(\pi_n) \ge 0$ for large $n$ does not exist in $H$ with $u$ transcendental over $K_0$. Under (B), $|\mu_{n+1}| \le |\mu_n|/p$, so $\mu_n \to 0$, and Proposition 9.17.20, part 3, does not exclude these towers. The statement needs the exact relation $\rho_{n+1}^p = \pi_n\rho_n$ with monomials $\rho_n \in K_0$, which holds when the exponents of the $\pi_n$ lie in the right lattice. For towers with $\pi_n = x^{-\gamma_n}$ and $\nu(x^{\gamma_n}) > 0$ we have $\nu(\pi_n) < 0$, so (B) fails, and these towers stay open.

Status: a remark with a proof. It comes from the round 14 research notes, and the referee report on them checked the algebra and asked us to state the monomial scope, which we do.

**Remark 9.19.25 (what stays open for monomial towers).** Let $p = 2$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $\beta_n \le C2^{-n}$. For monomial twisted towers with $\mu_n < 0$ for large $n$:

- (A) with finitely many right records of $(g_m)$, in particular (A) with (B): blocked (Theorem 9.19.22).
- (A) with infinitely many right records, for example $g_n$ increasing to a finite limit: open. A tower would have $w_n = 2^{-n}\min_{m \ge n}g_m$, its good levels would be the right records, its steps of degree $2$ would need $w_{n+1} < \beta_n$ (Lemma 9.18.15), and it would have $2^n\operatorname{dist}(s_n, K_0) \le 3C$ (Theorem 9.19.21).
- (A) fails at infinitely many $n$, so resonance is possible: open. Under (B), resonance is the only way out (Theorem 9.19.22, part 4).
- Towers with $\mu_n \ge 0$ for infinitely many $n$, and chains that are not twisted towers: open.

To build a tower, Lemma 9.19.19 says that a tower through $s_{n_1}$ exists if and only if $s_{n_1}$ lies in each set $\Phi_{n_1,N}(H)$. Composing the maps of Proposition 9.19.20 shows that each $\Phi_{n_1,N}(H)$ contains $H_{\ge R_{n_1}}$. Towers through points within $R_{n_1}$ of $K_0$ are useless by Theorem 9.19.21. We could not decide, for any explicit sequence in the open cases, whether the sets $\Phi_{n_1,N}(H)$ have a common point outside these regions.

The results of this part do not bear on (O2) as they stand. By Remark 9.19.16(b), the chain that a failure of FIN gives has no known normal form as a monomial twisted tower, and the construction of Proposition 9.16.24 gives fields with $\tau \le 1$. A blocking result of this kind would prove FIN on (O2) only after a normal form theorem that we do not have.

Status: a remark. It comes from the round 14 research notes, and the referee report on them checked it and asked for the last paragraph.

### The map of cell 4 and the next target

We update the map of Section 9.18. The conventions are those of Section 9.17. The rows (O1-K) and (O1-W, disc) do not change, and we do not repeat them.

| Class | Derivations | What is new |
|---|---|---|
| (O2) | $\partial_1$ and $\partial_2$ continuous | (O2) is the class of fields of cell 4 with $\tau(F) = 2$ for which M fails (Remark 9.19.1), so M on (O2) means that (O2) is empty. Under FIN at $U$ the change of generator gives a field $F_V$ of (O2) with the same $F^h$ and no gap at its base (Proposition 9.19.3). With FIN at both bases, M on (O2) reduces to statement (b) of Corollary 9.19.6, so FIN is not enough. FIN at $U$ is (FIN-rigid): the positive gaps of the finite N are bounded away from $0$ (Proposition 9.19.10, Remark 9.19.16). If FIN fails, a chain of fields of (O2) with the same $F^h$ and gaps that tend to $0$ exists (Proposition 9.19.11), with an Artin-Schreier tower at the perfect level (Proposition 9.19.12), and no exclusion result of the handbook sees it. FIN is open. |
| (O1-W, cont) | $\partial_1$ continuous | As in Section 9.17. The finiteness of the orbit of $t_1$ under $G_{K^*}$ is still open. |
| Test fields | | $F_*$ lies in cell 3, and FIN holds at both of its bases, with $A(E) = E^h(\vartheta')$ of degree $2$ (Example 9.19.7). Whether the field of Test 2 lies in cell 4 is open. Question 9.8.26 is open. |
| Towers for (IT') | | Monomial twisted towers without resonance are blocked when $(g_m)$ has finitely many right records (Theorem 9.19.22). This blocks explicit sequences with $\beta_n$ of order $2^{-n}$ and some spike sequences, where $\Lambda_n < \infty$ (Corollary 9.19.23). In the summable regime a tower needs $\operatorname{dist}(s_n, K_0) \le R_n$ (Theorem 9.19.21). Towers with infinitely many right records or with resonance are open (Remark 9.19.25). |

We propose to set FIN aside for the next round, as step 4 of the strategy after Question 9.18.21 already suggests for $\delta^* = \delta^{ac}$. There are two reasons. First, blindness: each invariant of $F^h$, $\hat F$ or $t_1$ is the same along the chain of Proposition 9.19.11, and each exclusion result for (O2) holds for each member of the chain (Remark 9.19.16(d)). Second, insufficiency: FIN at both bases still leaves statement (b) of Corollary 9.19.6, which is again about fields for which M fails. An explicit computation is not blind in this sense: an explicit field does not satisfy each property of (O2) for empty reasons. So the next target is a computation.

**Question 9.19.26 (the next target).**

1. Let $p = 2$, and take the data of Test 2 (Example 9.1.8), with $z \in H$ transcendental over $K_0(\vartheta)$, $\nu(z) > 0$ and $t_2 = \vartheta + z$. Give an explicit $z$ such that $\vartheta$ has algebraic type over $K_0(z)$ with $\operatorname{dist}(\vartheta, K_0(z)) < \infty$, so that Proposition 9.4.15 does not give M. For such a $z$, decide $\tau(F)$ and the cell of $F$. If $\tau(F) = 2$ and no good pair appears, compute $\delta^{ac}$, $\delta^*$ and $A(U)$ for this $F$.
2. Are $\tau(F)$ and the cell of $F$ invariant under changes of the data that keep the field $F$, for example the change $x'_1 = x_1(1 + y)$ with $y \in F$ and $\nu(y) > 0$, which keeps the value of $x_1$ but changes $K_0$, $U$ and the closures $\operatorname{cl}(S)$?
3. Is statement (b) of Corollary 9.19.6 true?

Status: open.

This statement is not in Lean.

*A strategy for Question 9.19.26.* We state a plan, and we prove none of its steps. It comes from the referee report on the round 14 research notes.

1. For part 1, discard first the $z$ for which M is known: Proposition 9.4.15 gives M when $\vartheta$ is dense or of transcendental type over $K_0(z)$. A first try is a $z$ built from the series $w$ at shifted exponents, so that the leading terms of $\vartheta$ can be matched by elements of $K_0(z)$ up to a finite level only.
2. For such a $z$, compute $\tau(F)$ in $F^h$, which is allowed by Remark 9.19.2. Use the method of Theorem 9.18.1 for $F_*$: look for an explicit pseudo Cauchy sequence in $F$ of transcendental type over one of the bases, if needed after a change of generator as in Corollary 9.19.4.
3. If a good pair appears, record the mechanism and test it on a second $z$. If $\tau(F) = 2$ and no good pair appears, compute $\delta^{ac}$, $\delta^*$ and $A(U)$, with Proposition 9.17.18 as a template. This would give the first explicit candidate for (O2), and FIN could then be tested on an example.
4. For part 2, the cells and the good pairs depend on the data $(x, t_1, t_2)$, while M depends only on $F$. Proposition 9.19.3 treats a change of $t_2$ inside $F^h$, and Corollary 9.19.6 a change of both generators. If $\tau$ or the cell can change under a change of $x$, look for a change that produces a good pair, which would attack statement (b). If they cannot, record the invariance as a lemma.
5. Do not work on (FIN-rigid) or (GR) in general, on $\delta^* = \delta^{ac}$ for a fixed generator, on Question 3.45.16 in general, or on the open regimes of Remark 9.19.25. The last one is of interest in itself, but it does not bear on (O2).

### Exercises

1. Prove Remark 9.19.2 in detail: show that $F \subseteq \operatorname{cl}(S)$ if and only if $F^h \subseteq \operatorname{cl}(S)$. Hint: $\operatorname{cl}(S)$ is algebraically closed (Lemma 9.8.2, part 1), and $F^h$ is algebraic over $F$.
2. In Proposition 9.19.5, part 1, show that $U^h(V) = h(K_0(V))(t_2)$. Hint: both fields are henselian and finite over a henselian field. Use that inside $F^h$ the henselization of a subfield is the smallest henselian field that contains it (Theorem 4.2.11).
3. Let $G$ be a profinite group acting on a field $\Omega$ with the fixed field $K$, and let $G_1$ and $G_2$ be closed subgroups with the fixed fields $K_1$ and $K_2$. Show that the fixed field of $G_1 \cap G_2$ is the compositum $K_1K_2$. Where is this used in Lemma 9.19.8? Hint: the group of $\Omega$ over $K_1K_2$ is the set of elements that fix $K_1$ and $K_2$.
4. In Example 9.19.14, check directly that $\operatorname{dist}(t_2^2, E) \le 0$. Hint: for $c \in E$, $\nu(t_2^2 - c) = 2\nu(t_2 - c^{1/2})$ and $c^{1/2} \in K^*_E$.
5. Let $\beta_m = p^{-m}$ for each $m \ge n_1$, and ignore whether these values lie in $\Gamma$. Show that $F_{n,N}(\beta_N) = p^{-n}$ for each $N \ge n$, so $\Lambda_n = p^{-n}$. Hint: $g_m = 1$, so $E_m = \min(E_{m+1}, E_{m+1}/p + 1)$ with $E_N = 1$.
6. In the proof of Lemma 9.19.19, show that the polynomial $\Psi_{n_1,n}(Y) - y$ has degree $\prod_{n_1 \le j < n}\deg\psi_j$, and that the sets $\Psi_{n,N}(Z_N)$ decrease as $N$ grows. Give an example of maps $\psi_n$ of an infinite set with infinite fibres for which the conclusion fails. Hint: for the example, let each fibre be infinite and let the images shrink to the empty set.
7. In Proposition 9.19.20, show that $\Phi_{n,N}$ maps $H_{\ge e^{(n)}_N}$ onto $H_{\ge R_n}$, so $H_{\ge R_n} \subseteq \Phi_{n,N}(H)$ for each $N \ge n$. Hint: compose the bijections of the proposition.
8. Let $p = 2$ and $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$. Show that $\Gamma \setminus 2\Gamma$ is dense in $\mathbb{R}$, and give three values $\beta_5, \beta_6, \beta_7$ as in Corollary 9.19.23, part 1, with $n_2 = 5$. Hint: $2\Gamma$ is dense in $\mathbb{R}$, and $1 + 2\Gamma \subseteq \Gamma \setminus 2\Gamma$.
9. In Remark 9.19.24, check that $\beta_n \ge p\beta_{n+1}$ if and only if $\nu(\pi_{n+1}) \ge 0$. Hint: $\beta_n = (p - 1)(-\mu_{n+1})$ and $p\mu_{n+2} = \nu(\pi_{n+1}) + \mu_{n+1}$.

### What this section does not prove

- It does not prove FIN of Question 9.7.4 at any base on (O), and it gives no field where FIN fails.
- It does not prove (FIN-gap), (FIN-rigid) or (GR), and it gives no lower bound for a positive gap on (O2).
- It does not prove a link between (GR) and a bound on the Krasner numbers of the steps of Proposition 9.19.12. We state such a link only as a heuristic.
- It does not prove statement (b) of Corollary 9.19.6.
- It does not decide whether some field of cell 4 has $\tau(F) = 2$ (Question 9.8.26), and it does not decide whether the field of Test 2 lies in cell 4.
- It does not decide whether $\operatorname{dist}(t_1, A(U)) = \delta^{ac}$ on (O2), or whether FIN gives a bound on $\varepsilon_l(A(U))$ that is uniform in $l$.
- It does not prove that $A(U)$ is dense in the closure of $S_L$, and it uses no such fact.
- It does not prove (IT') for any $h(k(x, u))$ with value group $\mathbb{Z}^m$. It does not exclude monomial twisted towers with infinitely many right records of $(g_m)$, with resonance at infinitely many levels, or with $\mu_n \ge 0$ for infinitely many $n$.
- It gives no normal form that turns the chain of Proposition 9.19.11 into a monomial twisted tower.
- It does not treat the orbit question on (O1-W, cont).
- It does not prove M on any class of cell 4.
- It does not prove $\mathrm{Res}(p, 4)$, or local uniformization in characteristic $p$ in dimension 4 or more.

### Status

- Proposition 9.19.3, parts 1 to 4 and 6, and the field statement of its part 5, Corollary 9.19.4, Proposition 9.19.5, Corollary 9.19.6, parts 1 and 2, the second half of its part 3 and the consequence, Lemma 9.19.8, Proposition 9.19.9, parts 1 to 4 and 6, and the first claim of its part 5, Proposition 9.19.13, part 1, the direction "$o(p^l)$ gives FIN" of its part 2 and its part 3, Lemma 9.19.15, Lemmas 9.19.17 and 9.19.19, Proposition 9.19.20, Theorems 9.19.21 and 9.19.22 and Corollary 9.19.23 are results of this project with complete proofs. They rest on the statements of other sections that they cite.
- No statement of this section uses [Ax70]. The numbers of Proposition 9.19.3, part 5, the first half of Corollary 9.19.6, part 3, the last claim of Proposition 9.19.9, part 5, Propositions 9.19.10 to 9.19.12, and the direction "FIN gives $o(p^l)$" of Proposition 9.19.13, part 2, were relative to [Ax70, p. 417] through Proposition 9.17.9, Theorem 9.17.10 and Theorem 9.17.12. These three results now have proofs without [Ax70] (Lemma 9.17.8, part 2).
- Remarks 9.19.1 and 9.19.2 are short results with proofs. Examples 9.19.7, 9.19.14 and 9.19.18 are computations. Remarks 9.19.16, 9.19.24 and 9.19.25 are remarks; Remark 9.19.24 contains a proof. Question 9.19.26 is open, and the strategy after it is a plan.
- A reading inside the project (research notes, round 14, with a referee report on them) checked the proofs of these statements in an earlier form. This section makes these repairs. Proposition 9.19.3 cites Theorem 9.10.16, part 3, for $\lambda_1 < \infty$ and Lemma 9.18.10 for $V$, applies Theorem 9.17.12 to $(x, t_1, V)$ with no swap, says that clause 1 of Definition 3.59.1 is M($E$), and adds the remark on $\lambda'_2$. Corollary 9.19.4 is the separate contrapositive asked for. Proposition 9.19.5 claims no data of T5-R for $F_V$ and reads "no gap" as $A = N$, and it drops the undefined label of the notes. Corollary 9.19.6 says that FIN at both bases is not sufficient. Example 9.19.7 uses the strong form of the distances and is unconditional. Proposition 9.19.9 cites Lemma 9.18.10 and applies Theorem 9.17.12 with no swap. Proposition 9.19.12 takes its $p$-groups from Lemma 9.17.1 and its strictness from Theorem 9.16.18, part 2, and it cites no pro-$p$ theorem of an outside book. Proposition 9.19.13 keeps only the new parts and cites Proposition 9.18.7, Lemma 9.18.10, part 2, and Corollary 9.18.11 for the rest. Lemma 9.19.15 cites the algebraic closedness of the completion. Remark 9.19.16 has the strengthened form of (d), says "we cannot assume an embedding of $F^h$ into $H$" in (b)(3), presents (FIN-rigid) as the target, and states (GR) and its link to $\kappa$ as a remark and a heuristic. Example 9.19.18 starts at $m_0$ and takes values in $(p - 1)\Gamma$. Theorem 9.19.21 applies Proposition 9.16.25 inside an algebraic closure of $H$. Theorem 9.19.22 credits Lemma 9.18.16. Remark 9.19.24 states the monomial scope. The results on towers use the bound $\beta_n/(p - 1)$ of Lemma 9.18.15.
- This section also weakens some statements of the notes beyond these repairs. The spike values of Example 9.19.18 may lie anywhere in $[1, 2] \cap (p - 1)\Gamma$, and part 3 gives a lower bound in place of an equality. Remark 9.19.24 does not say which earlier section first used the towers with $\pi_n = x^{-\gamma_n}$. The notes say that $A(U)$ is dense in the closure of $S_L$; we do not use or claim this. The notes cite an independence result of [Kuh10b] for the steps of Proposition 9.19.12, and a book of Endler for the pro-$p$ property; we drop both. Corollary 9.19.4 is stated for each field of cell 4 with $\tau(F) = 2$ and each $V$ with $t_2 \in h(K_0(V))$, with no hypothesis on M and no FIN hypothesis. Proposition 9.19.5, part 3, is stated for data of T5-R and not only on (O2).
- No outside expert has read this section.
- None of these statements is in Lean.

### Notes and references

The statements of this section come from the fourteenth round of research notes on Target T5 and from the referee report on it. Remarks 9.19.1 and 9.19.2, Propositions 9.19.3, 9.19.5 and 9.19.9 to 9.19.13, Corollary 9.19.6, parts 1 and 2, Example 9.19.7, Lemma 9.19.8, Example 9.19.14, Lemma 9.19.15, Lemmas 9.19.17 and 9.19.19, Example 9.19.18, Proposition 9.19.20, Theorems 9.19.21 and 9.19.22, Corollary 9.19.23 and Remark 9.19.24 are from the notes. The repairs listed in the Status, Corollary 9.19.4, part 3 of Corollary 9.19.6, the strengthened form of Remark 9.19.16(d), the reading of (GR), the last paragraph of Remark 9.19.25, Question 9.19.26 and the strategy after it are from the referee report. The proofs here were written for this section. The exercises are new.

The fact behind Lemma 9.17.1, part 3, that the ramification group of a henselian field with residue characteristic $p$ is a pro-$p$ group, is standard. We do not use it in this form. For a reader who wants an outside source: F.-V. Kuhlmann, Valuation theoretic and model theoretic aspects of local uniformization, arXiv:1003.5689, Theorem 5.8; I. Efrat, Valuations, Orderings, and Milnor K-Theory, Math. Surveys Monogr. 124, AMS 2006, Theorem 16.2.3; and A. J. Engler and A. Prestel, Valued Fields, Springer 2005, Section 5.3.

- [Ax70] J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417-428. Not used. Earlier versions used the Theorem on p. 417 through Proposition 9.17.9, Theorem 9.17.10 and Theorem 9.17.12, in Propositions 9.19.3, 9.19.9 to 9.19.13 and Corollary 9.19.6. Section 9.17 now proves these results without it.
- [BGR] S. Bosch, U. Güntzer and R. Remmert, Non-Archimedean Analysis, Springer, 1984. Used: Proposition 3.4.1/3 (the completion of an algebraically closed valued field is algebraically closed), behind Lemma 9.8.2, part 1, in Lemma 9.19.15.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: ramification groups of finite extensions of a henselian field in Lemma 9.19.8.
- [Lan02] S. Lang, Algebra, revised third edition, Springer (2002). Used: Chapter I, Section 6 (subgroups of finite $p$-groups), in Proposition 9.19.12.
