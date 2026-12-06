---
title: "The reductions of CP3' and the exact obstructions on (O1-W, disc)"
nodes: []
sources: [KT18]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The reductions of CP3' and the exact obstructions on (O1-W, disc)

Remark 9.69.11 splits the fields of (O) of deficient $p$-degree into two leaves. CP2' is the statement that M holds on (O1-K) (Definition 9.69.1, part 3). CP3' is the statement that M holds on (O1-W, disc) (Remark 9.69.11, item 2). The section on the Krasner class for every m (Section 9.100) proves CP2' for every $m \ge 2$. So CP3' is now the only open leaf of the deficient part of (O). This section does not prove CP3'. It reduces CP3' to smaller statements, and it shows exactly where the known methods stop on (O1-W, disc).

The class (O1-W, disc) is hard for a simple reason. On it, $t_1$ lies in $\operatorname{cl}(t_2)$ and $\partial_1$ is not continuous, as on the Krasner class. But $t_1$ is not Krasner approximable over $L = L_{t_2}$. Every method that gives M on the Krasner class starts from Krasner approximants: the rational Krasner towers of Section 9.96, the captured roots of Sections 9.95 and 9.98, and the towers of Section 9.100. On (O1-W, disc) there are no Krasner approximants past a fixed depth. So we ask three questions. Can a change of the order of the generators, of the base field, or of the coordinates move a field of (O1-W, disc) into the Krasner class? Where exactly do the known methods fail? And what is left?

We prove these things.

- The swap reduction (Proposition 9.101.2). The class (O1-W, disc) has two parts. On the part Q3 where $F \not\subseteq \operatorname{cl}(t_1)$, M always fails, so CP3' asks that Q3 be empty. On the bi-closed part, the swap of $t_1$ and $t_2$ sends a field into (O1-K), where CP2' applies, or into the class R_bi of fields that are weak in both orders. So, given CP2', CP3' holds if and only if Q3 is empty and M holds on R_bi.
- The deficit (Part B). The pair $(x, t_2)$ is a $p$-basis of $L$, and $\delta(F) = 1$ if and only if it stays $p$-independent in $\hat F$ (Lemmas 9.101.3 and 9.101.4, Corollary 9.101.5). If $\delta(F) = 2$ and $S_L$ is dense, then the derivative $d/dt_2$ is not bounded on $S_L$ (Proposition 9.101.8). FIN at $U$ fails on the fields of (O1-W, disc) with $\delta = 1$, so on all of Q3, with no outside input (Corollary 9.101.7). At $\delta = 2$ this is open.
- No window in the original coordinates (Part C). No generator $v$ of $F$ over $U$ is Krasner approximable over any field between $U$ and $L$ (Theorem 9.101.13). So no form of Target T* applies to $v$, and a captured root in the sense of Section 9.95 exists only in a bounded window (Corollary 9.101.14).
- Change of base inside $A(U)$ (Part D). For each finite $N$ with $N(U) \subseteq N \subseteq A(U)$, there is a new generator $V$ with $N = h(K_0(V))$, and the field $K_0(t_1, V)$ lies in Q3 or in the part of (O1-K) that is not bi-closed (Theorem 9.101.19). So the fields of Q3 that are weak over every base $L \cdot N$ are all of Q3, if (O1-K) has no field that is not bi-closed (Corollary 9.101.20).
- Change of coordinates inside $F$ (Part E). Given CP2', a pair $(u, v)$ of generators of $F$ with $v$ Krasner approximable over $L_u$ gives M($F$), with no descent (Proposition 9.101.24). On Q3 no such pair exists. On R_bi such a pair needs $u \notin U \cup E$ (Corollary 9.101.25).
- The reduction with CP2' (Corollary 9.101.27). Since CP2' holds, (O1-K) has no field that is not bi-closed. So Q3 is empty if and only if (N1) holds, and Q3 equals the class Q3$^\infty$ of fields that are weak over every base $L \cdot N$. CP3' holds if and only if (N1) holds and M holds on R_bi.

Three questions stay open, and we state them as Questions 9.101.10 (does $\delta = 2$ occur on (O1-bi, disc)?), 9.101.23 (is Q3$^\infty$ empty?) and 9.101.26 (KR-MOVE: can a new coordinate pair make the second coordinate Krasner approximable on R_bi?).

The idea of Part C is short. The Krasner property of $t_1$ over $L$ does not change under a Möbius map with coefficients in $L$, and it cannot appear when the base gets smaller. Each generator of $F = U(t_1)$ over $U$ is a Möbius image of $t_1$ over $U$. So a change of coordinates that keeps the base $U$, or a smaller base, cannot help. A real change must move the first coordinate out of $U$, or move the base up inside $A(U)$. Parts D and E study these two moves.

### Setting

We keep the data of T5-R (Definition 9.1.1, with $\lambda_2 < \infty$). So $k$ is algebraically closed of characteristic $p > 0$, $K_0 = k(x)$ with $x = (x_1, \dots, x_m)$, $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$, the valuation has rank one, $F = K_0(t_1, t_2)$ is immediate over $K_0$, $E = K_0(t_1)$ and $U = K_0(t_2)$. By Theorem 9.2.4, $m \ge 2$. We fix a big field $\mathbb{M}$ with its valuation $\nu$, as in Section 9.8. It is complete and algebraically closed, and it contains $\hat F$. All conjugates and distances are taken in $\mathbb{M}$. We use the closures $\operatorname{cl}(S)$, the fields $L_u$ and the invariant $\tau(F)$ of Definition 9.8.1, and we put $L = L_{t_2}$. We put $N(U) = U^h$, $A(U) = U^{ac} \cap F^h$, and we let $S_L$ be the set of elements of $\hat F$ that are separable algebraic over $L$. By Theorem 9.16.2, $A(U)$ is separable over $N(U)$, $S_L = L \cdot A(U)$, and $[S_L : L] = [A(U) : N(U)]$. FIN at $U$ means $[A(U) : N(U)] < \infty$. The derivation $\partial_1$ of $F$ over $U$ has $\partial_1t_1 = 1$, and $\partial_2$ of $F$ over $E$ has $\partial_2t_2 = 1$. The deficit is $\delta(F) = m + 2 - \log_p[\hat F : \hat F^p]$ (Definition 9.78.1).

The classes (O), (O2), (O1), (O1-K), (O1-W), (O1-W, disc), (O1-W, cont), (O1-bi) and (O1-bi, disc) are those of Theorem 9.11.17 and Sections 9.13, 9.46 and 9.62. The data are *bi-closed* if $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$ (Section 9.46). The statement (N1) says that the data of each field of (O) with $\tau(F) = 1$ are bi-closed (Section 9.46). The statements CP2' and (N1-K) are those of Definition 9.69.1, and CP3' is that of Remark 9.69.11, item 2. Each class and each statement is taken for all data of T5-R. The swapped data $(x, t_2, t_1)$ of a field of (O) are again data of T5-R (Theorem 9.11.10), and (O) does not change under the swap (Theorem 9.11.17). So "for all data" covers both orders of $t_1$ and $t_2$.

Krasner approximation. We use the conjugate distance $\kappa_B(a)$ and the condition CKA($B, y$) of Definition 9.98.3, for any subfield $B$ of $\mathbb{M}$. We say that $y \in \mathbb{M}$ is *Krasner approximable over $B$* if CKA($B, y$) holds: for each real $D$ there is $a$ separable algebraic over $B$ with $\nu(y - a) > \max(D, \kappa_B(a))$. For $B = L$ this is the notion of Theorem 9.11.17. A real number $c$ is a *weak constant of $y$ over $B$* if no $a$ separable algebraic over $B$ has $\nu(y - a) > \max(c, \kappa_B(a))$. So $y$ is Krasner approximable over $B$ if and only if $y$ has no weak constant over $B$. A field $F$ of (O1) lies in (O1-W) if and only if $t_1$ has a weak constant over $L$.

Facts we use often. We collect them here, with their sources.

- (F1) On (O), condition (C) fails, so $t_1$ is transcendental over $L$. Indeed $t_2 \notin \operatorname{cl}(\emptyset)$ always holds, and Theorem 9.58.2, part 2, with $i = 1$, shows that (C) holds if $t_1$ is algebraic over $L$.
- (F2) $\tau(F) = 1$ if and only if $[\hat F : \hat F^p] \le p^{m+1}$ (Theorem 9.93.2, part 3). So $\tau(F)$ does not depend on the order of the generators. Also $\tau(F) = 1$ whenever $F \subseteq \operatorname{cl}(u)$ for some $u$, by Definition 9.8.1 and Proposition 9.8.6.
- (F3) If $F$ lies in (O) and the data are not bi-closed, then M($F$) fails (Corollary 9.46.4, part 2). If $F$ lies in cell 4 and M($F$) fails, then $F$ lies in (O) (Corollary 9.46.4, part 1).
- (F4) Let $F$ lie in (O1-W) with $F \not\subseteq \operatorname{cl}(t_1)$. Then $\partial_1$ is not continuous, so $F$ lies in (O1-W, disc) (Corollary 9.93.9, part 6). Also $\partial_2$ is continuous, $[\hat F : \hat F^p] = p^{m+1}$, and $(x, t_2)$ is a $p$-basis of $\hat F$ (Corollary 9.12.3, part 3). So $\delta(F) = 1$.
- (F5) M holds on (O) if and only if (O2) is empty and M holds on (O1-K) and on (O1-W, disc) (Corollary 9.93.10, part 3). (O1-W, cont) $\subseteq$ (O1-bi, disc), and after the swap a field of (O1-W, cont) lies in (O1-K) or in (O1-W, disc) (Corollary 9.93.10, parts 1 and 2).
- (F6) (N1) holds if and only if no field of (O1-K) and no field of (O1-W, disc) has $F \not\subseteq \operatorname{cl}(t_1)$ (Corollary 9.93.9, part 7).
- (F7) CP2' holds for every $m \ge 2$ (the section on the Krasner class for every m, Section 9.100). Since CP2' implies (N1-K) (Proposition 9.69.2, part 2, or directly by (F3)), no field of (O1-K) has data that are not bi-closed.

We state the results of Parts A and E with the hypothesis CP2', in the form in which they were checked. By (F7) this hypothesis holds. Part F draws the unconditional consequences.

### Part A. The swap reduction

A field of (O1-W, disc) lies in $\operatorname{cl}(t_2)$. Either it lies in $\operatorname{cl}(t_1)$ too, or it does not. The two cases behave in opposite ways. If $F \not\subseteq \operatorname{cl}(t_1)$, the data are not bi-closed, and (F3) says that M($F$) fails. So for these fields CP3' is a question of emptiness. If $F \subseteq \operatorname{cl}(t_1)$, we can swap the generators. The new data again have $F$ in the closure of the second generator, so $F$ lies in (O1-K) or (O1-W) for them. The first case is covered by CP2'. We give names to the two parts that are left.

**Definition 9.101.1 (the parts Q3, R_bi and Q3$^\infty$).**

1. Q3 is the class of the fields of (O1-W, disc) with $F \not\subseteq \operatorname{cl}(t_1)$. By (F4), it is also the class of the fields of (O1-W) with $F \not\subseteq \operatorname{cl}(t_1)$.
2. R_bi is the class of the fields $F$ of (O1-W, disc) whose data are bi-closed and for which $F$ also lies in (O1-W) for the swapped data $(x, t_2, t_1)$.
3. Q3$^\infty$ is the class of the fields $F$ of Q3 such that, for every field $N$ with $N(U) \subseteq N \subseteq A(U)$ and $[N : N(U)] < \infty$, $t_1$ is not Krasner approximable over the compositum $L \cdot N$.

Status: a definition of this project from the cp3 research notes, checked by the referee report on them.

This statement is not in Lean.

Membership in each class depends on the order of $t_1$ and $t_2$. Since $N = N(U)$ gives $L \cdot N = L$, a field of Q3$^\infty$ lies in Q3 for a stronger reason: no base $L \cdot N$ inside the separable tower $S_L$ makes $t_1$ Krasner approximable.

**Proposition 9.101.2 (the swap reduction).**

1. Assume CP2'. Then M holds on each field of (O1-W, disc) if and only if Q3 is empty and M holds on each field of R_bi.
2. M holds on each field of (O) if and only if (O2) is empty, CP2' holds, Q3 is empty, and M holds on each field of R_bi.

Status: a result of this project from the cp3 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) Let M hold on (O1-W, disc). A field of Q3 lies in (O) and its data are not bi-closed, so M fails on it (F3). So Q3 is empty. Also R_bi $\subseteq$ (O1-W, disc), so M holds on R_bi. Conversely, let Q3 be empty and let M hold on R_bi. Let $F$ lie in (O1-W, disc). Since Q3 is empty, $F \subseteq \operatorname{cl}(t_1)$, and $F \subseteq \operatorname{cl}(t_2)$ holds on (O1). So the data are bi-closed. Consider the swapped data $(x, t_2, t_1)$. They are data of T5-R, $F$ lies in (O) for them (Theorem 9.11.17), $\tau(F) = 1$ does not depend on the order (F2), and $F$ lies in the closure of the new second generator $t_1$. So $F$ lies in (O1) for the swapped data. By Theorem 9.11.17 it lies in (O1-K) or in (O1-W) for them, according to whether $t_2$ is Krasner approximable over $L_{t_1}$. In the first case CP2' gives M($F$). In the second case $F$ lies in R_bi, so M($F$) holds.

(2) If M holds on (O), then (O2) is empty (Remark 9.19.1), and M holds on (O1-K) and on (O1-W, disc). So CP2' holds, and part 1 gives the rest. Conversely, CP2' and part 1 give M on (O1-K) and on (O1-W, disc), and (F5) gives M on (O). $\square$

Let $F$ lie in R_bi. Then $\partial_1$ is not continuous. For the swapped data $F$ lies in (O1-W, disc) or in (O1-W, cont). The second case is not excluded. But then (F5), applied to the swapped data, sends $F$ back to the original order, where it lies in (O1-W, disc). So the second case gives no further reduction. Part F removes the hypothesis CP2' from part 1, by (F7), and adds the facts that Q3 is empty exactly when (N1) holds and that Q3 = Q3$^\infty$ (Corollary 9.101.27).

### Part B. The deficit and the $p$-basis of $L$

The field $\hat F$ has $p$-degree $p^{m+1}$ or $p^m$ on (O1-W, disc), so $\delta(F) \in \{1, 2\}$. We show that $\delta$ measures one simple thing: whether the natural $p$-basis $(x, t_2)$ of $L$ stays $p$-independent in $\hat F$. This is the hypothesis of a separable density theorem in an external note, and it explains which fields such a theorem can reach. We first find the $p$-basis of $L$.

**Lemma 9.101.3 (the $p$-basis of $L$).** Assume the data of T5-R. Then $t_2 \notin L^p(x)$, $(x, t_2)$ is a $p$-basis of $L$, and $[L : L^p] = p^{m+1}$. Put $\Lambda = \operatorname{dist}(t_2, K_0^{ac})$. Then $\Lambda < \infty$, and the derivation $d/dt_2$ of $U$ over $K_0$ satisfies $\nu(df/dt_2) \ge \nu(f) - \Lambda$ for all $f \in U$. So it extends to a continuous derivation $D_L$ of $L$ with $D_L(x_i) = 0$ and $D_L(t_2) = 1$.

Status: a result of this project from the cp3 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The element $t_2$ does not lie in $\operatorname{cl}(\emptyset)$ (Theorem 9.58.2, part 2, the clause for $i = 1$). By Lemma 9.8.2, part 3, with $S = \emptyset$, $\Lambda < \infty$. We use the general setting of Section 9.93 with $N = m + 1$ and $y = (x_1, \dots, x_m, t_2)$. Then the field $k(y)$ of that setting is $U$, and for $y_j = t_2$ we have $B_j = K_0$. The valuation is not trivial on $U$. Theorem 9.93.5, part 6, gives $\nu(\partial_j^{[n]}f) \ge \nu(f) - n\Lambda$ for all $n$ and all $f \in U$. For $n = 1$, $\partial_j^{[1]} = d/dt_2$. So $\nu(df/dt_2 - dg/dt_2) \ge \nu(f - g) - \Lambda$, and $d/dt_2$ is uniformly continuous on $U$. It extends to a continuous additive map $D_L$ of the closure $L$, and the Leibniz rule passes to limits. Clearly $D_L(x_i) = 0$ and $D_L(t_2) = 1$.

Let $y \in L$, and write $y = \lim f_n$ with $f_n \in U$. Then $y^p = \lim f_n^p$ and $D_L(f_n^p) = 0$, so $D_L(y^p) = 0$. So $D_L$ vanishes on $L^p(x)$, and $t_2 \notin L^p(x)$. The elements $x_1, \dots, x_m$ are $p$-independent in $L$ (Lemma 9.8.19). So $(x, t_2)$ is $p$-independent in $L$, and $[L : L^p] \ge p^{m+1}$.

For the upper bound, let $W$ be the $L^p$-span in $L$ of the $p^{m+1}$ monomials $x^\alpha t_2^j$ with $0 \le \alpha_i < p$ and $0 \le j < p$. The map $y \mapsto y^p$ is a bijection from $L$ onto $L^p$ with $\nu(y^p) = p\nu(y)$, so $L^p$ is complete. So $W$ is a finite-dimensional space over a complete field of rank one, and it is closed in $L$, by the closed-span argument of the proof of Lemma 9.73.4. The monomials span $U$ over $U^p$, because $U = k(x, t_2)$ and $k$ is perfect. So $U \subseteq W$, and $W = L$ because $U$ is dense in $L$. So $[L : L^p] \le p^{m+1}$. $\square$

**Lemma 9.101.4 (the deficit when $\partial_1$ is not continuous).** Assume the data of T5-R and $t_1 \in \hat F^p(x, t_2)$, that is, $\partial_1$ is not continuous. Then $\delta(F) = 2$ if and only if $t_2 \in \hat F^p(x)$. Equivalently, $\delta(F) = 1$ if and only if $(x, t_2)$ stays $p$-independent in $\hat F$.

Status: a result of this project from the cp3 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* By Lemma 9.11.11, part 1, $\partial_1$ is not continuous. So $\delta(F) \in \{1, 2\}$, and $\delta(F) = 2$ if and only if $t_1, t_2 \in \hat F^p(x)$ (Proposition 9.78.2, part 1). If $t_2 \in \hat F^p(x)$, then $t_1 \in \hat F^p(x, t_2) = \hat F^p(x)$, so $\delta(F) = 2$. The converse is clear. Since $x$ is $p$-independent in $\hat F$ (Lemma 9.8.19), $(x, t_2)$ is $p$-independent in $\hat F$ if and only if $t_2 \notin \hat F^p(x)$. $\square$

**Corollary 9.101.5 (the deficit and the $p$-basis of $L$).** Assume the data of T5-R with $\partial_1$ not continuous. This holds on (O1-W, disc) by definition, and on (O1-K) by Proposition 9.11.14, part 1. Then the following are equivalent.

1. $\delta(F) = 1$.
2. The $p$-basis $(x, t_2)$ of $L$ stays $p$-independent in $\hat F$.
3. Some $p$-basis of $L$ stays $p$-independent in $\hat F$.
4. Every $p$-basis of $L$ stays $p$-independent in $\hat F$.

Status: a result of this project from the cp3 research notes, checked by the referee report on them, with its repairs to the scope, which we apply in Remark 9.101.6. We state it without reference to the external note.

This statement is not in Lean.

*Proof.* Lemmas 9.101.3 and 9.101.4 give 1 $\Leftrightarrow$ 2. Let $b$ be any $p$-basis of $L$. Then $L^p(b) = L = L^p(x, t_2)$. So $\hat F^p(b)$ contains $L$, hence $x$ and $t_2$, and $\hat F^p(x, t_2)$ contains $L$, hence $b$. So $\hat F^p(b) = \hat F^p(x, t_2)$. Both $b$ and $(x, t_2)$ have $m + 1$ elements, by Lemma 9.101.3. So $b$ is $p$-independent in $\hat F$ if and only if $[\hat F^p(b) : \hat F^p] = p^{m+1}$, if and only if $(x, t_2)$ is $p$-independent in $\hat F$. This gives 2 $\Leftrightarrow$ 3 $\Leftrightarrow$ 4. $\square$

**Remark 9.101.6 (the hypothesis of a separable density theorem).** An external note proves a separable density theorem: if a $p$-basis of $L$ stays $p$-independent in $\hat F$, $t_1 \in \operatorname{cl}(t_2)$ and $t_1$ is transcendental over $L$, then $S_L$ is dense in $\hat F$. Its proof has been audited, but no referee report has checked it, and nothing in this section uses it. By Corollary 9.101.5, on (O1-W, disc) and on (O1-K) its hypothesis is exactly $\delta(F) = 1$. Three remarks fix the scope of this fact.

1. On (O1-K), $S_L$ is dense in $\hat F$ for every value of $\delta$ (Proposition 9.11.14, part 1). So $\delta = 2$ is a real gap of that theorem only on (O1-W, disc). There $\delta = 2$ forces bi-closed data (Proposition 9.101.9, part 1). So the question "does $\delta = 2$ occur on (O1-K) or on (O1-W, disc)" is the question "does $\delta = 2$ occur on (O1-bi)", and it is Question 9.101.10.
2. At $\delta = 1$, $S_L$ and $A(U)$ are dense in $\hat F$ on (O1-W, disc), with no outside input (Corollary 9.103.16, part 1). At $\delta = 2$ this is open. The earlier argument for all values of $\delta$ used Theorem 9.15.17, part 5, and Proposition 9.55.7, part 2, so the forward direction of [KT18, Lemma 2.4](b). Section 9.104 refutes that direction in characteristic $p$, and it shows that Proposition 9.55.7, part 2, is false at $\delta = 2$. So $\delta = 2$ is a real gap on (O1-W, disc).
3. "Gap" means that the hypothesis of the theorem fails. It does not mean that its conclusion fails. Proposition 9.101.8 and Question 9.101.10 consider fields with $\delta = 2$ on which $S_L$ is dense.

Status: a remark written for this section from the referee report on the cp3 research notes. The external theorem is only named here. It is not used.

This statement is not in Lean.

The next corollary is the form of the density statement that we can prove now. Its first part is elementary. Its second part holds at $\delta = 1$ with no outside input.

**Corollary 9.101.7 (density and FIN on (O1-W, disc)).**

1. Assume the data of T5-R, let $t_1$ be transcendental over $L$, and let $S_L$ be dense in $\hat F$. Then FIN fails at $U$.
2. Let $F$ lie in (O1-W, disc) with $\delta(F) = 1$. Then $A(U)$ and $S_L$ are dense in $\hat F$, and FIN fails at $U$. In particular this holds on Q3. At $\delta = 2$ this is open (Section 9.104).

Status: part 1 is a result of this project from the referee report on the cp3 research notes, which replaces a step of the notes that used [Du22] through Theorem 9.16.8. The cp3 notes stated part 2 on all of (O1-W, disc), relative to [KT18, Lemma 2.4], through Proposition 9.55.7, part 2. Part 2 holds at $\delta = 1$ with no outside input by Section 9.103 (Corollary 9.103.16, part 1). It is open at $\delta = 2$, because Section 9.104 refutes the direction of [KT18, Lemma 2.4](b) that the old proof used. Fields of (O1-W, disc) with $\delta = 2$ have bi-closed data (Proposition 9.101.9, part 1), so they are of the type of R_bi. Neither part uses [Du22] or the external theorem of Remark 9.101.6.

This statement is not in Lean.

*Proof.* (1) Suppose that FIN holds at $U$. Then $[S_L : L] = [A(U) : N(U)] < \infty$ (Theorem 9.16.2, part 3). So $S_L$ is a finite extension of the complete field $L$ of rank one, and it is complete. It is dense in $\hat F$, so $S_L = \hat F$. So $t_1 \in S_L$, and $t_1$ is algebraic over $L$. This is false.

(2) On (O1-W, disc), $\partial_1$ is not continuous. Since $\delta(F) = 1$, Corollary 9.103.11 gives that $A(U)$ is dense in $\hat F$. Since $A(U) \subseteq S_L$, also $S_L$ is dense. The field $F$ lies in (O), so $t_1$ is transcendental over $L$ (F1). Part 1 gives the claim. $\square$

What this says about the route of Corollary 9.55.6. That corollary assumes FIN at $U$ for each field of (O1) whose data are not bi-closed. On (O1), the data are not bi-closed exactly when $F \not\subseteq \operatorname{cl}(t_1)$. Such a field lies in (O1-K) or in Q3, since (O1-W, cont) is bi-closed (F5). On (O1-K), FIN at $U$ always fails (Theorem 9.11.17). On Q3, FIN at $U$ fails with no outside input (Corollary 9.101.7, part 2, since $\delta = 1$ on Q3 by (F4)). So the hypothesis of Corollary 9.55.6 holds if and only if no field of (O1-K) and no field of Q3 has $F \not\subseteq \operatorname{cl}(t_1)$, that is, if and only if (N1) holds (F6). The route is not refuted. But it gives no reduction: its hypothesis is (N1) itself.

At $\delta = 2$ something specific breaks. The derivative $d/dt_2$ is bounded on $L$ (Lemma 9.101.3). It cannot stay bounded on a dense separable extension.

**Proposition 9.101.8 ($d/dt_2$ is not bounded at $\delta = 2$).** Assume the data of T5-R, $\delta(F) = 2$, and $S_L$ dense in $\hat F$. Let $D$ be a derivation of $S_L$ with $D(x_i) = 0$ for each $i$ and $D(t_2) = 1$. Then $D$ is not bounded: there is no real $C$ with $\nu(Ds) \ge \nu(s) - C$ for all $s \in S_L$. In particular this holds for the unique extension $D_S$ of $D_L$ to the separable algebraic extension $S_L$ of $L$.

Status: a result of this project from the cp3 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The extension $D_S$ exists and is unique, because $S_L/L$ is separable algebraic. Suppose that $\nu(Ds) \ge \nu(s) - C$ for all $s \in S_L$. Then $\nu(Ds - Ds') \ge \nu(s - s') - C$, so $D$ is uniformly continuous. It extends to a continuous additive map $\hat D$ of the closure of $S_L$, which is $\hat F$, and the Leibniz rule passes to limits. So $\hat D$ is a derivation of $\hat F$. Each $y \in \hat F$ is a limit of elements $s_n \in S_L$, so $\hat D(y^p) = \lim D(s_n^p) = 0$. Also $\hat D(x_i) = 0$. So $\hat D$ vanishes on $\hat F^p(x)$. Since $\delta(F) = 2$, $[\hat F : \hat F^p] = p^m$, and $[\hat F^p(x) : \hat F^p] = p^m$ by Lemma 9.8.19. So $\hat F = \hat F^p(x)$, and $\hat D = 0$. This contradicts $\hat D(t_2) = 1$. $\square$

Where the bound is lost. For a field $N$ with $N(U) \subseteq N \subseteq A(U)$ and $[N : N(U)] < \infty$, let $C_N \in (-\infty, \infty]$ be the least constant $C$ with $\nu(D_Ss) \ge \nu(s) - C$ for all $s \in L \cdot N$, with $C_N = \infty$ if there is none. For $N = N(U)$ we have $L \cdot N = L$, and $C_N \le \Lambda$ by Lemma 9.101.3. Each element of $A(U)$ is separable algebraic over $N(U)$, so it lies in such a field $N$. The compositum of two such fields is again such a field. So $S_L = L \cdot A(U)$ is the directed union of the fields $L \cdot N$. A common bound for all $C_N$ would bound $D_S$ on $S_L$. So, under the hypotheses of Proposition 9.101.8, $\sup_N C_N = \infty$. The derivative is lost along the tower $A(U)/N(U)$, and this can be tested on a given tower. Whether the hypothesis "$S_L$ dense" holds on the fields of (O1-W, disc) with $\delta = 2$ is open (Remark 9.101.6, item 2). So it is not known whether the proposition applies to them.

**Proposition 9.101.9 (what $\delta = 2$ forces).**

1. Let $F$ lie in (O1-W, disc) with $\delta(F) = 2$. Then the data are bi-closed, and $\partial_2$ is not continuous. So $F$ lies in (O1-bi, disc), and both $\partial_1$ and $\partial_2$ are not continuous.
2. Let $\partial_1$ or $\partial_2$ be not continuous. Then $\delta(F) = 2$ if and only if $\hat F = \hat F^p(x)$, if and only if $K_0F^p = K_0(t_1^p, t_2^p)$ is dense in $F$.
3. $\delta(F)$ depends only on $\hat F$ and $m$. So it does not change under the swap of $t_1$ and $t_2$, under the change of base of Theorem 9.101.19, where $\hat F_V = \hat F$, under the rungs $P_{i,n}$, and under Frobenius.

Status: a result of this project from the cp3 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) On Q3, $\delta = 1$ (F4). So $F \subseteq \operatorname{cl}(t_1)$, and the data are bi-closed. By Proposition 9.78.2, part 1, $t_2 \in \hat F^p(x) \subseteq \hat F^p(x, t_1)$, so $\partial_2$ is not continuous (Lemma 9.11.11, part 1).

(2) By Lemma 9.8.19, $[\hat F^p(x) : \hat F^p] = p^m$. So $\hat F = \hat F^p(x)$ if and only if $[\hat F : \hat F^p] = p^m$, that is, $\delta(F) = 2$. The field $K_0F^p$ is $K_0(t_1^p, t_2^p) = P_{12}$, because $k$ is perfect. Proposition 9.78.2, part 1, gives the second equivalence.

(3) The first claim is the definition of $\delta$. The rest follows from it, with Theorem 9.101.19, part 1, and Proposition 9.78.2, parts 2 and 3. $\square$

**Question 9.101.10 (Q4, the deficit two).** Does some field of (O1-bi, disc) have $\delta(F) = 2$? Equivalently, by Remark 9.101.6, item 1: does some field of (O1-K) or of (O1-W, disc) have $\delta(F) = 2$?

Status: open. A question of this project from the cp3 research notes, checked by the referee report on them. Proposition 9.101.9 collects what is known. Proposition 9.101.8 gives a test: show that $d/dt_2$ stays bounded along $A(U)$.

This statement is not in Lean.

### Part C. No window in the original coordinates

We now show that in the original coordinates the Krasner property cannot be repaired. The proof rests on two invariance facts. The conjugate distance can only go down when the base field grows. And the Krasner property does not change under a Möbius map over the base.

**Lemma 9.101.11 (the conjugate distance and a larger base).** Let $B \subseteq B'$ be subfields of $\mathbb{M}$, and let $a$ be separable algebraic over $B$. Then $a$ is separable algebraic over $B'$, and $\kappa_{B'}(a) \le \kappa_B(a)$. So, for $y \in \mathbb{M}$, if $y$ is Krasner approximable over $B$, then it is Krasner approximable over $B'$. Equivalently, a weak constant of $y$ over $B'$ is a weak constant of $y$ over $B$.

Status: a result of this project from the cp3 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The minimal polynomial of $a$ over $B'$ divides the minimal polynomial over $B$, so it is separable, and its roots are among the $B$-conjugates of $a$. So the set of the values $\nu(a - a')$, with $a'$ a $B'$-conjugate and $a' \ne a$, is a subset of the same set over $B$. This gives $\kappa_{B'}(a) \le \kappa_B(a)$. If $\nu(y - a) > \max(D, \kappa_B(a))$, then $\nu(y - a) > \max(D, \kappa_{B'}(a))$. This gives the other claims. $\square$

**Lemma 9.101.12 (Möbius invariance).** Let $B$ be a subfield of $\mathbb{M}$, and let $t \in \mathbb{M}$ be transcendental over $B$. Let $g(X) = (\alpha X + \beta)/(\gamma X + \epsilon)$ with $\alpha, \beta, \gamma, \epsilon \in B$ and $\alpha\epsilon - \beta\gamma \ne 0$. Then $t$ is Krasner approximable over $B$ if and only if $g(t)$ is Krasner approximable over $B$.

Status: a result of this project from the cp3 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The map $g$ is a composite of maps $X \mapsto \alpha'X + \beta'$ with $\alpha' \ne 0$ and of the map $X \mapsto 1/X$, all with coefficients in $B$. The inverse of $g$ has the same form. The image of $t$ under each of these maps is again transcendental over $B$. So it is enough to show one direction for each of the two kinds of maps.

The affine map $s = \alpha t + \beta$, with $\alpha \ne 0$. Let $\nu(t - a) > \max(D, \kappa_B(a))$, and put $a' = \alpha a + \beta$. Then $B(a') = B(a)$, and the $B$-conjugates of $a'$ are the elements $\alpha a_i + \beta$ for the $B$-conjugates $a_i$ of $a$. So $\kappa_B(a') = \nu(\alpha) + \kappa_B(a)$, and $\nu(s - a') = \nu(\alpha) + \nu(t - a) > \max(D + \nu(\alpha), \kappa_B(a'))$. Since $D$ is arbitrary, $s$ is Krasner approximable over $B$.

The inversion $s = 1/t$. Here $t \ne 0$. Put $w = \nu(t)$. Let $D > w$, and let $\nu(t - a) > \max(D, \kappa_B(a))$. Then $\nu(a) = w$, so $a \ne 0$, and $a' = 1/a$ is separable algebraic over $B$, with the $B$-conjugates $1/a_i$. We have $\nu(s - a') = \nu(a - t) - 2w$. Let $a_i \ne a$ be a conjugate. If $\nu(a_i) \ge w$, then $\nu(a' - 1/a_i) = \nu(a - a_i) - w - \nu(a_i) \le \kappa_B(a) - 2w < \nu(s - a')$. If $\nu(a_i) < w = \nu(a)$, then $\nu(a - a_i) = \nu(a_i)$, so $\nu(a' - 1/a_i) = -w$. Since $\nu(t - a) > D > w$, we get $-w < \nu(t - a) - 2w = \nu(s - a')$. So $\kappa_B(a') < \nu(s - a')$, and $\nu(s - a') > D - 2w$. This tends to $\infty$ with $D$. $\square$

**Theorem 9.101.13 (no Krasner window in the original coordinates).** Let $F$ lie in (O1-W), and let $c$ be a weak constant of $t_1$ over $L$.

1. Let $B \subseteq L$ be a subfield, and let $a$ be separable algebraic over $B$ with $\kappa_B(a) < \nu(t_1 - a)$. Then $\nu(t_1 - a) \le c$.
2. Let $v \in F$ with $F = U(v)$. Then $v$ is not Krasner approximable over any field $B$ with $U \subseteq B \subseteq L$.
3. Let $u, v \in F$ with $u \in U$, $u$ transcendental over $K_0$, and $F = K_0(u, v)$. Then $v$ is not Krasner approximable over $L_u$.
4. $F \cap L = U$. So each subfield $E'$ of $L$ with $F = E'(v)$ for some $v$ is a subfield of $U$.

Status: a result of this project from the cp3 research notes, checked by the referee report on them. Part 4 is the side observation of the referee report.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.101.11, $a$ is separable algebraic over $L$, and $\kappa_L(a) \le \kappa_B(a) < \nu(t_1 - a)$. If $\nu(t_1 - a) > c$, then $\nu(t_1 - a) > \max(c, \kappa_L(a))$. This is against the choice of $c$.

(2) The element $v \in U(t_1)$ is transcendental over $U$. The degree $[U(t_1) : U(v)]$ is the degree of $v$ as a rational function of $t_1$ over $U$. Since $U(v) = F = U(t_1)$, this degree is $1$. So $v = g(t_1)$ for a Möbius map $g$ with coefficients in $U$. The element $t_1$ is transcendental over $L$ (F1), and so is $v$. Suppose that $v$ is Krasner approximable over $B$. Then it is Krasner approximable over $L$ (Lemma 9.101.11). By Lemma 9.101.12 over $L$, with the coefficients of $g^{-1}$ in $U \subseteq L$, $t_1 = g^{-1}(v)$ is Krasner approximable over $L$. This is against the choice of $F$ in (O1-W).

(3) We have $K_0(u) \subseteq U \subseteq F = K_0(u, v)$, so $F = U(v)$. Also $L_u \subseteq L$, since $K_0(u) \subseteq U$. If $v$ were Krasner approximable over $L_u$, then also over $L$ (Lemma 9.101.11). Part 2 with $B = L$ excludes this.

(4) Clearly $U \subseteq F \cap L$. Let $y \in F \cap L$ with $y \notin U$. Write $y = f(t_1)/g(t_1)$ with $f, g \in U[X]$ coprime and not both constant. Then $t_1$ is a root of $f(X) - yg(X)$, which is a nonzero polynomial over $L$. So $t_1$ is algebraic over $L$, against (F1). $\square$

So, for a fixed field $F$ and the fixed subfield $U$, the answer to the Krasner question does not depend on the generator $v$ of $F$ over $U$, nor on the base $B$ with $U \subseteq B \subseteq L$. It is always no on (O1-W).

**Corollary 9.101.14 (no Krasner tower, and a bounded window for captured roots).** Let $F$ lie in (O1-W), and let $v$ be a generator of $F$ over $U$.

1. There is no sequence $(b_n)$ of elements of $\mathbb{M}$, separable algebraic over $U$, with $\nu(v - b_n) > \kappa_U(b_n)$ for each $n$ and $\nu(v - b_n) \to \infty$. In particular, $v$ has no rational Krasner tower over $U$ (Definition 9.96.1, with $v$ in place of $t_1$), no tower as in Theorem 9.96.18, no relative tower as in Theorem 9.96.19, and no tower of the section on the Krasner class for every m (Section 9.100), whose levels lie in $F^h$, are separable algebraic over $U$, and satisfy (R3) and (R4).
2. Let $E' \subseteq L$ be a subfield with $F = E'(v)$, so $E' \subseteq U$ by Theorem 9.101.13, part 4. Use Part D of Section 9.95 with $E'$ in place of $E$, $t = v$, $\tilde\Omega$ the algebraic closure of $F^h$ in $\mathbb{M}$, and $\bar\nu = \nu$. Let (Cap) hold with the polynomial $Q$, the root $a$ and the elements $e, d, d_1$. Then $\kappa < \nu(d) < \nu(d_1) < c_v$ for each weak constant $c_v$ of $v$ over $L$. Such constants exist by Theorem 9.101.13, part 2. So captured roots exist only in a bounded window.

Status: a result of this project from the cp3 research notes, checked by the referee report on them. Part 1 is stated for all sequences, so that it covers every form of tower named in it. Part 2 uses (Cap) as in Section 9.95, Part D.

This statement is not in Lean.

*Proof.* (1) Such a sequence would make $v$ Krasner approximable over $U$, against Theorem 9.101.13, part 2, with $B = U$. Now let $(b_n)$ be the levels of a tower of one of the named forms. Each $b_n$ lies in $F^h$: in Definition 9.96.1 and in Theorem 9.96.18, $b_n \in V_n = K_0(z_n) \subseteq F^h$; in Theorem 9.96.19, $b_n \in V_n = K_n(z_n) \subseteq F^h$. In each case $V_n = U(b_n)$ has the transcendence degree of $U$ over $k$, so $b_n$ is algebraic over $U$. The field $F = U(v)$ is purely transcendental over $U$, and $F^h/F$ is separable algebraic, so $F^h$ is separable over $U$, and $b_n$ is separable algebraic over $U$. The field $F^h$ is henselian, so $\nu$ has one extension to its algebraic closure, and the conjugate distances do not depend on where they are computed. In Definition 9.96.1 and Theorem 9.96.19, (R3) is $\nu(v - b_n) > \kappa_U(b_n)$. In Theorem 9.96.18, (R3*) bounds $\nu(v - b_n)$ below by the largest distance between distinct roots of $\Phi_n$, and these roots include the $U$-conjugates of $b_n$, so again $\nu(v - b_n) > \kappa_U(b_n)$. In every form, (R4) is $\nu(v - b_n) \to \infty$. So the levels form a sequence as in the first claim, and it cannot exist.

(2) By Theorem 9.101.13, part 2, with $B = L$, $v$ has a weak constant $c_v$ over $L$. The polynomial $Q$ is irreducible and separable over $E'$, so $\kappa = \kappa_{E'}(a)$. The element $e + a$ is a root of $Q(X - e)$, so $\kappa_{E'}(e + a) = \kappa$. It is separable algebraic over $L \supseteq E'$, and $\kappa_L(e + a) \le \kappa$ (Lemma 9.101.11). (Cap) gives $\nu(v - (e + a)) > \nu(d_1) > \nu(d) > \kappa \ge \kappa_L(e + a)$. So $\nu(v - (e + a)) > \max(\nu(d_1), \kappa_L(e + a))$. If $\nu(d_1) \ge c_v$, this is against the choice of $c_v$. So $\nu(d_1) < c_v$. $\square$

**Remark 9.101.15 (what a bounded window leaves open).** Corollary 9.101.14, part 2, does not say that captured roots are useless on (O1-W). It says that they occur only at depths below $c_v$. As a heuristic remark only: the proofs of M through towers choose a level deep enough to beat bounds that depend on the problem, so a bounded window gives no such choice. Whether one captured root at bounded depth, with Theorem 9.95.18, gives M($F$) is open. Section 9.95 does not claim it.

Status: a remark written for this section from the cp3 research notes and the referee report on them. The sentence marked as heuristic is not a theorem, and the last question is open.

This statement is not in Lean.

**Corollary 9.101.16 (the swapped order).**

1. Let $F$ lie in Q3. Then for the swapped data $(x, t_2, t_1)$, $F$ lies in neither (O1-K) nor (O1-W). For every subfield $B \subseteq \operatorname{cl}(t_1)$ there is a real $c'$ with $\nu(t_2 - a) \le c'$ for every $a$ algebraic over $B$.
2. Let $F$ lie in R_bi. Then Theorem 9.101.13 and Corollary 9.101.14 hold with $t_1$ and $t_2$ exchanged, and with $E$ in place of $U$.

Status: a result of this project from the cp3 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) For the swapped data, (O1) asks $F \subseteq \operatorname{cl}(t_1)$, which is false on Q3. The field $\operatorname{cl}(t_1)$ is complete and algebraically closed (Lemma 9.8.2, part 1). So it is closed in $\mathbb{M}$, and it contains $B^{ac}$. Since $F \subseteq \operatorname{cl}(t_2)$ and $F \not\subseteq \operatorname{cl}(t_1)$, we have $t_2 \notin \operatorname{cl}(t_1)$. So a ball around $t_2$ misses $\operatorname{cl}(t_1)$, and so it misses $B^{ac}$.

(2) The swapped data are data of T5-R (Theorem 9.11.10), and $F$ lies in (O1-W) for them, by the definition of R_bi. Apply Theorem 9.101.13 and Corollary 9.101.14 to the swapped data. $\square$

Section 9.94 gives a second view of the coordinates. It shows that in no coordinate pair of $F^h$ is the second coordinate good over the first. We record what this means for a change of coordinates.

**Remark 9.101.17 (Section 9.94 and new coordinate pairs).** Let $F$ lie in (O) with $\tau(F) = 1$. By Corollary 9.94.9, part 1, $F^h$ has no henselian good pair (Definition 9.24.17, part 1). Let $u, v \in F^h$ with $u$ transcendental over $K_0$, $v$ transcendental over $K_0(u)$, and $F^h = h(K_0(u, v))$. Then $v$ is not good over $h(K_0(u))$, so by Lemma 9.24.15 it is not good over $K_0(u)$. By the definition of goodness in Section 9.24, this means: $\operatorname{dist}(v, K_0(u)) < \infty$, and $v$ does not have the transcendental type over $K_0(u)$. The extension $K_0(u, v)/K_0(u)$ is immediate, since it lies in $F^h$, so the set $\nu(v - K_0(u))$ has no largest element (Lemma 9.2.2, part 1). By Definition 3.58.2, $v$ then has the algebraic type over $K_0(u)$. So in every coordinate pair of $F^h$ the second coordinate has the algebraic type over the first. A new coordinate pair in the sense of Question 9.101.26 is always of algebraic type. So Section 9.94 neither helps nor blocks Question 9.101.26.

Status: a remark of this project from the cp3 research notes, checked by the referee report on them, with its repair: we cite Lemma 9.24.15, and we drop a comparison with Theorem 9.58.6 that the report found wrong.

This statement is not in Lean.

### Part D. Change of base inside $A(U)$

Part C shows that no base between $U$ and $L$ helps. The next idea is to make the base larger, inside the separable tower $A(U)$ over $N(U)$. A finite step $N$ of this tower is the henselization of a field $K_0(V)$ with one new generator $V$. So we can replace $t_2$ by $V$, and $L$ by $L_V = L \cdot N$. We first restate two facts from the proofs of Lemma 9.18.10 and Theorem 9.55.5 as a lemma. Those proofs say that the facts hold in more generality than the statements show. Here we give the proofs in the general form.

**Lemma 9.101.18 (the new generator and its field).**

1. Assume the data of T5-R. Let $N$ be a field with $N(U) \subseteq N \subseteq A(U)$ and $[N : N(U)] < \infty$. Then there is $V \in N$, transcendental over $K_0$, with $N = h(K_0(V))$ and $\operatorname{dist}(V, K_0) < \infty$. For each such $V$, $t_2 \in h(K_0(V))$.
2. Let $F$ lie in (O) with $\tau(F) = 1$, $F \subseteq \operatorname{cl}(t_2)$ and $F \not\subseteq \operatorname{cl}(t_1)$. Let $V \in F^h$ be transcendental over $K_0$ with $t_2 \in h(K_0(V))$, and put $F_V = K_0(t_1, V)$. Then $K_0(V)^{ac} = U^{ac}$, and:
   - (a) $F_V \subseteq F^h$, $F \subseteq h(F_V)$, $F_V^h = F^h$, $\hat F_V = \hat F$ and $\tau(F_V) = 1$;
   - (b) $(x, t_1, V)$ are data of T5-R for $F_V$, with $\lambda_1(F_V) = \lambda_1 < \infty$ and $\lambda_2(F_V) \le \operatorname{dist}(V, E^{ac}) < \infty$;
   - (c) $F_V \subseteq \operatorname{cl}(V) = \operatorname{cl}(t_2)$ and $F_V \not\subseteq \operatorname{cl}(t_1)$;
   - (d) M($F_V$) fails, $V$ has the algebraic type over $E$, and $F_V$ lies in cell 4 and in (O1) for the data $(x, t_1, V)$.

Status: a result of this project. It restates as a lemma two facts that the proofs of Lemma 9.18.10, part 1, and of Theorem 9.55.5, parts 1 to 4, state about themselves: part 1 is the remark that the proof of Lemma 9.18.10, part 1, which is Step 0 of the proof of Theorem 9.55.5, uses only the data of T5-R, and part 2 is the sentence of that proof that parts 1 to 4 use only the three facts on $V$ and the hypotheses other than FIN. The referee report on the cp3 research notes checked both facts against these proofs and asked for this lemma. The proof below follows those proofs. It uses Theorem 4.1.2 in part 1.

This statement is not in Lean.

*Proof.* (1) By Theorem 9.16.2, part 1, $A(U)$ is separable over $N(U)$. So $N = N(U)(a)$ for an element $a$ that is separable algebraic over $U$. Put $F' = U(a)$. It is a finite separable extension of $U = k(x, t_2)$. It is immediate over $K_0$, because $F' \subseteq F^h$ and $F^h/K_0$ is immediate. Since $K_0$ is dense in $K_0^h$ and $K_0 \subseteq E$, we have $\operatorname{dist}(t_2, K_0^h) = \operatorname{dist}(t_2, K_0) \le \lambda_2 < \infty$. Also $m \ge 2$ (Theorem 9.2.4), $k$ is algebraically closed, and $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$ (Definition 9.1.1). So Theorem 4.1.2, part 1, with $t = t_2$ and the field $F'$, gives $V \in F'^h$, transcendental over $K_0$, with $F'^h = h(K_0(V))$ and $\operatorname{dist}(V, K_0) < \infty$. Inside $F^h$ we have $F'^h = N(U)(a) = N$, since $N(U)(a)$ is finite over the henselian field $N(U)$, hence henselian, and it is the smallest henselian field that contains $U(a)$. So $V \in N$ and $N = h(K_0(V))$. Then $t_2 \in N(U) \subseteq N = h(K_0(V))$.

(2) The element $t_2 \in h(K_0(V))$ is algebraic over $K_0(V)$. Both $V$ and $t_2$ are transcendental over $K_0$. So $V$ is algebraic over $U$, and $K_0(V)^{ac} = U^{ac}$.

(a) We have $t_1, V \in F^h$, so $F_V \subseteq F^h$. Inside the henselian field $F^h$, the henselization of a subfield is the smallest henselian subfield that contains it (Theorem 4.2.11, part 1). So it is monotone, and $t_2 \in h(K_0(V)) \subseteq h(F_V)$. So $F = K_0(t_1, t_2) \subseteq h(F_V)$, and $F^h \subseteq h(F_V) \subseteq F^h$. The valuation has rank one, so a henselization lies in the completion, and $\hat F_V = \hat F$. Remark 9.19.2 gives $\tau(F_V) = \tau(F) = 1$.

(b) Clauses 1 to 3 of Definition 9.1.1 hold for $F_V$, because $F_V \subseteq F^h$ carries the restricted valuation, and $x$, $t_1$ and $E$ do not change. The element $t_1$ is transcendental over $U^{ac} = K_0(V)^{ac}$, so $V$ is transcendental over $E$, and $F_V = E(V) = k(x, t_1, V)$. The extension $F_V/E$ is immediate, because it lies in $F^h$, which is immediate over $K_0$. This is clause 4. The number $\lambda_1$ depends only on $t_1$ and $K_0$, so it does not change, and it is finite by Theorem 9.10.16, part 3. For $\lambda_2(F_V)$: we have $F \subseteq h(E(V))$ by (a), and $F \not\subseteq \operatorname{cl}(E) = \operatorname{cl}(t_1)$ by hypothesis. Lemma 9.11.8, with $B = E$ and $\eta = V$, gives $\operatorname{dist}(V, E^{ac}) < \infty$. So $\lambda_2(F_V) = \sup\nu(V - E) \le \operatorname{dist}(V, E^{ac}) < \infty$.

(c) Since $K_0(V)^{ac} = U^{ac}$, we have $\operatorname{cl}(V) = \operatorname{cl}(t_2)$. The field $F^h$ is algebraic over $F \subseteq \operatorname{cl}(t_2)$, and $\operatorname{cl}(t_2)$ is algebraically closed (Lemma 9.8.2, part 1). So $F_V \subseteq F^h \subseteq \operatorname{cl}(t_2)$. Suppose that $F_V \subseteq \operatorname{cl}(t_1)$. Then $F^h = F_V^h \subseteq \operatorname{cl}(t_1)$, since $\operatorname{cl}(t_1)$ is algebraically closed, and $F \subseteq \operatorname{cl}(t_1)$. This is false.

(d) Suppose that M($F_V$) holds. Then $(E, V)$ is a datum of Theorem 9.4.6 for $F$: $k \subseteq E \subseteq F$, $V \in F^h$, $F \subseteq h(E(V))$, M($E(V)$) is M($F_V$), and $\operatorname{dist}(V, E^{ac}) < \infty$ by (b). This is against the definition of (O) for $F$ (Definition 9.10.15). So M($F_V$) fails. The element $V$ is transcendental over $E$, and $F_V/E$ is immediate, so $\nu(V - E)$ has no largest element (Lemma 9.2.2, part 1). Since $\lambda_2(F_V) < \infty$, $V$ is not dense over $E$. So its type over $E$ is transcendental or algebraic (Definition 3.58.2). If it were transcendental, Lemma 3.58.4 and Theorem 3.58.7, with M($E$) from Proposition 9.3.2, would give M($E(V)$) = M($F_V$), as in the proof of Proposition 9.19.3, part 4. So $V$ has the algebraic type over $E$. The paragraph of Section 9.1 on the algebraic type then gives Setting S in the main case for $(x, t_1, V)$, as in the proof of Proposition 9.19.3, part 4. By Proposition 9.20.5, part 4, $F_V$ lies in cell 3 or in cell 4. In cell 3 there is a good pair, and Corollary 3.59.11 would give M($F_V$). So $F_V$ lies in cell 4. Since M($F_V$) fails, Corollary 9.46.4, part 1, puts $F_V$ in (O). With $\tau(F_V) = 1$ and $F_V \subseteq \operatorname{cl}(V)$, the field $F_V$ lies in (O1) for the data $(x, t_1, V)$. $\square$

**Theorem 9.101.19 (change of base inside $A(U)$ on Q3).** Let $F$ lie in Q3, and let $N$ be a field with $N(U) \subseteq N \subseteq A(U)$ and $[N : N(U)] < \infty$. Let $V \in N$ be as in Lemma 9.101.18, part 1, and put $F_V = K_0(t_1, V)$. Then:

1. $F_V^h = F^h$, $\hat F_V = \hat F$, $\tau(F_V) = 1$, $(x, t_1, V)$ are data of T5-R, $F_V \subseteq \operatorname{cl}(V) = \operatorname{cl}(t_2)$, $F_V \not\subseteq \operatorname{cl}(t_1)$, M($F_V$) fails, and $F_V$ lies in cell 4 and in (O1) for the data $(x, t_1, V)$.
2. $L_V = L(V) = L \cdot N$.
3. The derivation $\partial_1$ of $F_V$ over $K_0(V)$ is not continuous.
4. If $t_1$ is not Krasner approximable over $L \cdot N$, then $F_V$ lies in Q3 for the data $(x, t_1, V)$. If it is, then $F_V$ is a field of (O1-K) for these data whose data are not bi-closed.

Status: a result of this project from the cp3 research notes, checked by the referee report on them. It cites the scope facts through Lemma 9.101.18, as the report asks.

This statement is not in Lean.

*Proof.* We have $V \in N \subseteq A(U) \subseteq F^h$, $V$ is transcendental over $K_0$, and $t_2 \in h(K_0(V))$ (Lemma 9.101.18, part 1). The field $F$ lies in (O) with $\tau(F) = 1$, $F \subseteq \operatorname{cl}(t_2)$ and $F \not\subseteq \operatorname{cl}(t_1)$.

(1) Lemma 9.101.18, part 2, gives all claims.

(2) The field $L_V$ is the closure of $K_0(V)$. It contains $h(K_0(V)) = N$ (Lemma 9.8.2, part 4). So it contains $t_2$, hence $L$, and it contains $V$. So $L(V) \subseteq L_V$. The element $V$ is algebraic over $U \subseteq L$, so $L(V)$ is finite over the complete field $L$, hence complete. It contains $K_0(V)$, so $L_V \subseteq L(V)$. Finally $L(V) \subseteq L \cdot N$ since $V \in N$, and $L \cdot N \subseteq L_V$ since $N \subseteq L_V$ and $L \subseteq L_V$. So $L_V = L(V) = L \cdot N$.

(3) By Lemma 9.11.11, part 1, for both data, it is enough to show $\hat F^p(x, V) = \hat F^p(x, t_2)$. The element $V$ lies in $A(U)$, so it is separable algebraic over $N(U)$ (Theorem 9.16.2, part 1). The field $N(U)$ is separable over $U$, so $V$ is separable algebraic over $U$. So $V \in U(V^p) \subseteq \hat F^p(x, t_2)$, because $U = k(x, t_2)$ and $k = k^p \subseteq \hat F^p$. The element $t_2 \in h(K_0(V))$ is separable algebraic over $K_0(V)$, since a henselization is a separable algebraic extension. So $t_2 \in K_0(V)(t_2^p) \subseteq \hat F^p(x, V)$. So the two fields are equal. The derivation $\partial_1$ of $F$ is not continuous, so neither is $\partial_1$ of $F_V$. This is the continuity paragraph of the proof of Theorem 9.55.5, part 5.

(4) By part 1, $F_V$ lies in (O) with $\tau(F_V) = 1$ and $F_V \subseteq \operatorname{cl}(V)$, for the data $(x, t_1, V)$. By Theorem 9.11.17, $F_V$ lies in (O1-K) or in (O1-W) for these data, according to whether $t_1$ is Krasner approximable over $L_V = L \cdot N$. In the first case, $F_V \not\subseteq \operatorname{cl}(t_1)$ says that the data are not bi-closed. In the second case, part 3 and $F_V \not\subseteq \operatorname{cl}(t_1)$ put $F_V$ in Q3. $\square$

**Corollary 9.101.20 (Q3 = Q3$^\infty$ under (N1-K)).** Assume (N1-K): no field of (O1-K), for any data of T5-R, has data that are not bi-closed. Then every field of Q3 lies in Q3$^\infty$. So Q3 is empty if and only if Q3$^\infty$ is empty.

Status: a result of this project from the cp3 research notes, checked by the referee report on them. Its hypothesis follows from CP2' (F7), so it holds.

This statement is not in Lean.

*Proof.* Let $F$ lie in Q3, and let $N$ be finite over $N(U)$ inside $A(U)$. If $t_1$ were Krasner approximable over $L \cdot N$, Theorem 9.101.19, part 4, would give a field of (O1-K) whose data are not bi-closed. $\square$

On Q3$^\infty$ the weak constants must grow along the tower. The proof needs only that $A(U)$ is dense. Each field of Q3$^\infty$ lies in Q3, where $\delta = 1$, so the density holds with no outside input.

**Proposition 9.101.21 (the weak constants along the tower).** Let $F$ lie in Q3$^\infty$. For each finite $N$ with $N(U) \subseteq N \subseteq A(U)$, let $c_N$ be the infimum of the weak constants of $t_1$ over $L \cdot N$. Then $\sup_N c_N = \infty$.

Status: a result of this project from the cp3 research notes, checked by the referee report on them. The cp3 notes proved it relative to [KT18, Lemma 2.4]. Since Q3$^\infty$ lies in Q3, where $\delta = 1$, it holds with no outside input (Corollary 9.103.16, part 2), so we remove that condition. As the report notes, it is nearly trivial: it holds for every field in which $A(U)$ is dense and $t_1$ is not Krasner approximable over any $L \cdot N$.

This statement is not in Lean.

*Proof.* The field $F$ lies in Q3 (Definition 9.101.1, part 3), so $\delta(F) = 1$ by (F4). By Corollary 9.101.7, part 2, $A(U)$ is dense in $\hat F$. Let $D$ be real, and take $a \in A(U)$ with $\nu(t_1 - a) > D$. Put $N = N(U)(a)$. It is finite over $N(U)$, since $a$ is separable algebraic over $N(U)$ (Theorem 9.16.2, part 1). Then $a \in L \cdot N$, so $\kappa_{L \cdot N}(a) = -\infty$. Let $c$ be a weak constant of $t_1$ over $L \cdot N$. Then $\nu(t_1 - a) \le c$. So $c_N \ge \nu(t_1 - a) > D$. $\square$

**Remark 9.101.22 (change of base on R_bi).** Let $F$ lie in R_bi, and let $N$ and $V$ be as in Lemma 9.101.18, part 1, which uses only the data of T5-R. Put $F_V = K_0(t_1, V)$. Then $F_V^h = F^h$, $\hat F_V = \hat F$, $F_V \subseteq \operatorname{cl}(t_2)$, $L_V = L \cdot N$, and $\partial_1$ of $F_V$ is not continuous. Indeed the proofs of (a) and (c) of Lemma 9.101.18, part 2, up to the inclusion $F_V \subseteq \operatorname{cl}(t_2)$, and of parts 2 and 3 of Theorem 9.101.19, do not use $F \not\subseteq \operatorname{cl}(t_1)$. Three steps fail.

- (D1) The proof of (b) uses $F \not\subseteq \operatorname{cl}(t_1)$ to get $\lambda_2(F_V) < \infty$ through Lemma 9.11.8. On R_bi, $V \in \operatorname{cl}(t_2) = \operatorname{cl}(t_1)$, so $\operatorname{dist}(V, E^{ac}) = \infty$ (Lemma 9.8.2, part 3), and that bound is lost. It is not known that $(x, t_1, V)$ are data of T5-R.
- (D1') The proof that $F_V$ lies in cell 4, in (d), uses (b).
- (D2) M($F_V$) gives M($F$) only through a descent from $F^h$. Such a descent is known for $\tau = 2$ (Corollary 9.60.9). It fails for finite extensions inside $F^h$ on kind (K2), if (K2) is not empty (Corollary 9.77.3, part 1).

Assume (D1), (D1') and (D2) for these fields $F_V$, and assume CP2'. Let $t_1$ be Krasner approximable over $L \cdot N$ for some finite $N$. If M($F_V$) failed, then $F_V$ would lie in (O) (Corollary 9.46.4, part 1), with $\tau(F_V) = 1$ by (F2), since $\hat F_V = \hat F$, and with $F_V \subseteq \operatorname{cl}(V)$. So it would lie in (O1-K), against CP2'. So M($F_V$) holds, and (D2) gives M($F$). So, under these three conditions, what is left of R_bi after a change of base is the class R_bi$^\infty$, defined like Q3$^\infty$.

Status: conditional on (D1), (D1') and (D2), none of which is proved. A remark of this project from the cp3 research notes, checked by the referee report on them.

This statement is not in Lean.

**Question 9.101.23 (the emptiness of Q3$^\infty$).** Is Q3$^\infty$ empty, for all data of T5-R? That is: is there a field $F$ of (O1-W, disc) with $F \not\subseteq \operatorname{cl}(t_1)$ such that $t_1$ is not Krasner approximable over $L \cdot N$ for every finite $N$ with $N(U) \subseteq N \subseteq A(U)$?

Status: answered yes. Section 9.105 proves Q3 $=$ Q3$^\infty = \emptyset$ for all data of T5-R (Corollary 9.105.51, part 2), and so (N1) (Corollary 9.105.51, part 4). The question was open when this section was written. A question of this project from the cp3 research notes, checked by the referee report on them. Since CP2' holds, Q3$^\infty$ = Q3 (Corollary 9.101.27), so this is the question whether Q3 is empty, which is (N1). The weak constants of a field of Q3$^\infty$ grow without bound along the tower (Proposition 9.101.21).

This statement is not in Lean.

### Part E. A new first coordinate

Theorem 9.101.13, part 3, shows that a new first coordinate inside $U$ does not help. A new first coordinate outside $U$ is a different matter. If the second coordinate becomes Krasner approximable over the closure of the first, the field moves into the Krasner class for the new data. The field itself does not change, so no descent is needed.

**Proposition 9.101.24 (a Krasner pair gives M).** Assume CP2'. Let $F$ be a field of the data of T5-R in cell 4. Let $u, v \in F$ with $F = K_0(u, v)$, such that $(x, v, u)$ are data of T5-R and $v$ is Krasner approximable over $L_u$. Then M($F$) holds.

Status: a result of this project from the cp3 research notes, checked by the referee report on them. The notes also assume $[\hat F : \hat F^p] \le p^{m+1}$. The report shows that this hypothesis is redundant, and we leave it out.

This statement is not in Lean.

*Proof.* Suppose that M($F$) fails. Cell 4 depends only on $(k, x, F)$ (Proposition 9.20.6), so $F$ lies in cell 4 for the data $(x, v, u)$. Corollary 9.46.4, part 1, for these data puts $F$ in (O). The Krasner approximants of $v$ over $L_u$ lie in $L_u^{ac}$, and $v$ is their limit. Now $L_u \subseteq \operatorname{cl}(u)$ (Lemma 9.8.2, part 4), and $\operatorname{cl}(u)$ is complete and algebraically closed (Lemma 9.8.2, part 1). So $v \in \operatorname{cl}(u)$, and $F = K_0(u, v) \subseteq \operatorname{cl}(u)$. By (F2), $\tau(F) = 1$. So, by Theorem 9.11.17 for the data $(x, v, u)$, $F$ lies in (O1-K) for these data. CP2' gives M($F$). This is a contradiction. $\square$

**Corollary 9.101.25 (Krasner pairs on Q3 and on R_bi).** Assume CP2'.

1. Let $F$ lie in Q3. Then for every pair $u, v \in F$ with $F = K_0(u, v)$ and $(x, v, u)$ data of T5-R, $v$ is not Krasner approximable over $L_u$.
2. Let $F$ lie in R_bi. If $F$ has a pair $(u, v)$ as in Proposition 9.101.24, then M($F$) holds. Each such pair has $u \notin U$ and $u \notin E$.

Status: a result of this project from the cp3 research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) The field $F$ lies in (O), hence in cell 4, and M($F$) fails (F3). Proposition 9.101.24 gives the claim.

(2) The first claim is Proposition 9.101.24. Let $(u, v)$ be such a pair. The field $F = K_0(u, v)$ has transcendence degree $2$ over $K_0$, so $u$ is transcendental over $K_0$. If $u \in U$, Theorem 9.101.13, part 3, says that $v$ is not Krasner approximable over $L_u$. If $u \in E$, the same part for the swapped data (Corollary 9.101.16, part 2) says the same. $\square$

So, under CP2', a field of Q3 is weak in every generating pair of $F$, and over every base $L \cdot N$ inside $A(U)$ (Corollary 9.101.20). For R_bi, a positive answer to the next question gives M.

**Question 9.101.26 (KR-MOVE).** Let $F$ lie in R_bi. Are there $u, v \in F$ with $F = K_0(u, v)$, such that $(x, v, u)$ are data of T5-R, $u \notin U \cup E$, and $v$ is Krasner approximable over $L_u$? The first test case is an elementary change $u = t_2 + h(t_1)$ with $h \in K_0[X]$ not constant, and $v = t_1$. There the first question is whether $F \subseteq \operatorname{cl}(u)$, that is, whether $t_2 \in \operatorname{cl}(u)$. The second question is whether $t_1$ is Krasner approximable over $L_u$.

Status: open. A question of this project from the cp3 research notes, checked by the referee report on them. By Corollary 9.101.25, part 2, a positive answer for each field of R_bi gives M on R_bi. A weaker form allows $u, v \in F^h$, and then it also needs a descent as in (D2) of Remark 9.101.22. A rational Krasner tower for $v$ over $K_0(u)$ would give the Krasner condition of the question, by Lemma 9.101.11. It would also need rationality and (R2).

This statement is not in Lean.

### Part F. The reduction of CP3'

We now remove the hypothesis CP2' from Parts A and E. By (F7) it holds for every $m \ge 2$.

**Corollary 9.101.27 (the reduction of CP3').** For all data of T5-R:

1. (N1-K) holds: no field of (O1-K) has data that are not bi-closed.
2. Q3 = Q3$^\infty$.
3. Q3 is empty if and only if (N1) holds.
4. CP3' holds if and only if Q3 is empty and M holds on R_bi. So CP3' holds if and only if (N1) holds and M holds on R_bi, and if and only if Q3$^\infty$ is empty and M holds on R_bi.
5. M holds on each field of (O) if and only if (O2) is empty, (N1) holds, and M holds on R_bi.
6. If Question 9.101.26 has a positive answer for each field of R_bi, then M holds on R_bi.

Status: a result of this project, written for this section from the referee report on the cp3 research notes, its addition to Proposition 2.1 of the notes. It uses CP2' for every $m \ge 2$, from the section on the Krasner class for every m (Section 9.100). No part is relative to [KT18].

This statement is not in Lean.

*Proof.* CP2' holds (F7).

(1) A field of (O1-K) whose data are not bi-closed lies in (O), so M fails on it (F3). CP2' says that M holds on it. So there is no such field.

(2) Corollary 9.101.20, with part 1.

(3) By (F6), (N1) holds if and only if no field of (O1-K) and no field of (O1-W, disc) has $F \not\subseteq \operatorname{cl}(t_1)$. On (O1), $F \not\subseteq \operatorname{cl}(t_1)$ says that the data are not bi-closed. By part 1 the condition on (O1-K) holds. The condition on (O1-W, disc) says that Q3 is empty.

(4) Proposition 9.101.2, part 1, gives the first claim. Parts 2 and 3 give the others.

(5) By Proposition 9.101.2, part 2, M on (O) holds if and only if (O2) is empty, CP2' holds, Q3 is empty and M holds on R_bi. CP2' holds, and part 3 replaces "Q3 is empty" by (N1).

(6) Corollary 9.101.25, part 2. $\square$

So the leaf CP3' of T5-R splits into two statements of different kinds. The first, (N1), equal to the emptiness of Q3$^\infty$, is an exchange property of the closure operator (Remark 9.55.4) on fields that are weak over every base inside $A(U)$. The second, M on R_bi, concerns bi-closed fields that are weak in both orders, and Question 9.101.26 is one route to it.

### Part G. Examples

**Example 9.101.28 (the conjugate distance of an Artin-Schreier root).** Let $c = x_1^{-1} \in K_0$, and let $a \in \mathbb{M}$ be a root of $Q = X^p - X - c$. The roots of $Q$ are $a + i$ for $i \in \mathbb{F}_p$, and $Q' = -1$, so $Q$ is separable. Since $\nu(c) < 0$, each root has $\nu(a) = \nu(c)/p = -\nu(x_1)/p$. This value is not in $\Gamma$, because $\nu(x_1)$ is part of a basis of $\Gamma$. So $Q$ has no root in $K_0$, and an Artin-Schreier polynomial with no root in the field is irreducible. So the $K_0$-conjugates of $a$ are the $a + i$, and $\kappa_{K_0}(a) = \max_{i \ne 0}\nu(i) = 0$. Over $B' = K_0(a)$ we get $\kappa_{B'}(a) = -\infty < 0$. This shows that the inequality of Lemma 9.101.11 can be strict. An element $y$ with $\nu(y - a) > 0$ is captured by $a$ over $K_0$ in the sense of Definition 9.98.3. An element with $0 \ge \nu(y - a) > -\nu(x_1)/p$ is not, although it is closer to $a$ than to $0$.

Status: an example written for this section, not yet refereed separately.

This statement is not in Lean.

**Example 9.101.29 (the inversion step in numbers).** In the proof of Lemma 9.101.12, take $\nu(t) = w = -1$ and an approximant $a$ with $\nu(t - a) = 5$ and $\kappa_B(a) = 3$. Then $\nu(a) = -1$. For $s = 1/t$ and $a' = 1/a$ we get $\nu(s - a') = 5 - 2w = 7$. A conjugate $a_i$ with $\nu(a_i) \ge -1$ has $\nu(a - a_i) \le 3$, and $\nu(a' - 1/a_i) = \nu(a - a_i) + 1 - \nu(a_i) \le 3 + 1 + 1 = 5 < 7$. A conjugate with $\nu(a_i) < -1$ has $\nu(a' - 1/a_i) = -w = 1 < 7$. So $\kappa_B(a') \le 5 < 7 = \nu(s - a')$, and $a'$ captures $s$. The margin shrinks from $5 - 3 = 2$ to at least $7 - 5 = 2$, so here it does not shrink at all. In general the bound depends on $w$ only through the shift $-2w$.

Status: an example written for this section, not yet refereed separately.

This statement is not in Lean.

**Example 9.101.30 (generators of $F$ over $U$).** The element $v = (t_2t_1 + x_1)/(t_1 - t_2)$ is a generator of $F$ over $U$: the determinant is $t_2 \cdot (-t_2) - x_1 \cdot 1 = -(t_2^2 + x_1) \ne 0$. So Theorem 9.101.13, part 2, applies to it. The element $t_1^2$ is not a generator: $t_1$ is a root of $X^2 - t_1^2$ over $U(t_1^2)$, and this polynomial is irreducible, because $t_1 \notin U(t_1^2)$ by degree. So $[F : U(t_1^2)] = 2$, and Theorem 9.101.13, part 2, says nothing about $t_1^2$. Lemma 9.101.12 also does not apply to the map $X \mapsto X^2$. The element $u = t_2 + x_1t_1$ is a generator of $F$ over $E$, but it does not lie in $U$ or in $E$. With $v = t_1$ it gives $F = K_0(u, v)$, and this pair is a case of the test of Question 9.101.26 with $h = x_1X$.

Status: an example written for this section, not yet refereed separately.

This statement is not in Lean.

**Example 9.101.31 (the four cases of a field of (O1-W, disc)).** Let $F$ lie in (O1-W, disc). The proofs of Parts A to F sort it as follows.

| Case | Condition | What we know | What is open |
|---|---|---|---|
| Q3 | $F \not\subseteq \operatorname{cl}(t_1)$ | M fails, $\delta = 1$, weak over every $L \cdot N$ and in every pair | whether such $F$ exists (Question 9.101.23) |
| swapped (O1-K) | bi-closed, $t_2$ Krasner approximable over $L_{t_1}$ | M holds by CP2' | nothing |
| R_bi, swapped disc | bi-closed, weak in both orders, $\partial_2$ not continuous | no window in either order | M (Question 9.101.26), and $\delta = 2$ (Question 9.101.10) |
| R_bi, swapped cont | bi-closed, weak in both orders, $\partial_2$ continuous | the swap returns to the first order | M (Question 9.101.26) |

In the last row $\partial_2$ is continuous, so $\delta = 1$ by Proposition 9.101.9, part 1.

Status note: Section 9.105 shows that the rows "Q3" and "R_bi, swapped cont" are empty (Corollary 9.105.51, part 2). So a field of (O1-W, disc) lies in the row "swapped (O1-K)" or in the row "R_bi, swapped disc", and the open part is M on R_bi (Corollary 9.105.53, part 1).

Status: an example written for this section, not yet refereed separately. It is a summary of the results of this section.

This statement is not in Lean.

### What stays open

1. Question 9.101.26 (KR-MOVE) on R_bi, first with the elementary changes $u = t_2 + h(t_1)$. Both of its questions are open for every such $h$.
2. Question 9.101.23: the emptiness of Q3$^\infty$. Since CP2' holds, this is the emptiness of Q3, which is (N1). Status note: this item is closed. Section 9.105 proves Q3 $=$ Q3$^\infty = \emptyset$ and (N1) (Corollary 9.105.51, parts 2 and 4).
3. Question 9.101.10: whether $\delta = 2$ occurs on (O1-bi, disc).
4. The conditions (D1), (D1') and (D2) of Remark 9.101.22, for a change of base on R_bi.
5. Whether one captured root at bounded depth gives M through Theorem 9.95.18 (Remark 9.101.15).
6. Corollary 9.101.7, part 2, at $\delta = 2$, that is, the density of $A(U)$ on the fields of (O1-W, disc) with $\delta = 2$, if there are any (Question 9.101.10). At $\delta = 1$ it holds (Corollary 9.103.16, part 1), and Proposition 9.101.21 holds (Corollary 9.103.16, part 2).
7. The Lean form of this section.

### Exercises

1. Let $a$ be separable algebraic over a subfield $B$ of $\mathbb{M}$, and let $\alpha, \beta \in B$ with $\alpha \ne 0$. Show that $\kappa_B(\alpha a + \beta) = \nu(\alpha) + \kappa_B(a)$. *Hint:* the $B$-conjugates of $\alpha a + \beta$ are the elements $\alpha a_i + \beta$.
2. Let $U$ be a field and $t$ transcendental over $U$. Let $v = f(t)/g(t)$ with $f, g \in U[X]$ coprime and $n = \max(\deg f, \deg g) \ge 1$. Show that $[U(t) : U(v)] = n$. Deduce that $U(v) = U(t)$ if and only if $v$ is a Möbius image of $t$ over $U$. *Hint:* $t$ is a root of $f(X) - vg(X)$, which is irreducible over $U(v)$ by Gauss's lemma, since it has degree one in $v$.
3. In the setting of Lemma 9.101.11, show directly that a weak constant of $y$ over $B'$ is a weak constant of $y$ over $B$. Give an example where $y$ has a weak constant over $B$ but none over $B'$. *Hint:* for the example take $y \in B'$ and $y \notin \hat B$; then CKA($B', y$) holds with $a = y$.
4. Let $G$ be a valued field of rank one, and let $D$ be a derivation of $G$ with $\nu(Dg) \ge \nu(g) - C$ for all $g$. Show that $D$ extends to a derivation of the completion $\hat G$, and that the extension vanishes on $\hat G^p$. *Hint:* $D$ is uniformly continuous; for $y = \lim g_n$ use $D(g_n^p) = pg_n^{p-1}Dg_n = 0$.
5. In the remark after Proposition 9.101.8, show that the compositum of two fields $N_1, N_2$ with $N(U) \subseteq N_i \subseteq A(U)$ and $[N_i : N(U)] < \infty$ is again such a field. Deduce that $S_L$ is the directed union of the fields $L \cdot N$. *Hint:* $[N_1N_2 : N(U)] \le [N_1 : N(U)][N_2 : N(U)]$, and $S_L = L \cdot A(U)$ by Theorem 9.16.2, part 2.
6. Let $h \in K_0[X]$ be not constant, and put $u = t_2 + h(t_1)$. Show that $F = K_0(u, t_1)$, that $u$ is transcendental over $K_0$, and that $u \notin U \cup E$. *Hint:* if $u \in U$, then $h(t_1) \in U$, so $t_1$ is algebraic over $U$; if $u \in E$, then $t_2 \in E$.
7. Show that the hypothesis $[\hat F : \hat F^p] \le p^{m+1}$ holds in the situation of Proposition 9.101.24. *Hint:* $F \subseteq \operatorname{cl}(u)$ gives $\tau(F) = 1$, and then use Theorem 9.93.2, part 3.
8. Let $F$ lie in (O1-W, disc). Show that $\delta(F) = 1$ if $\partial_2$ is continuous. *Hint:* if $\delta(F) = 2$, then $t_2 \in \hat F^p(x) \subseteq \hat F^p(x, t_1)$; use Lemma 9.11.11, part 1.
9. Let $Q = X^p - X - c$ with $c \in K_0$ and $\nu(c) \notin p\Gamma$. Show that $Q$ is irreducible over $K_0$ and that $\kappa_{K_0}(a) = 0$ for each root $a$. *Hint:* follow Example 9.101.28; a root of $Q$ in $K_0$ would have value $\nu(c)/p$ if $\nu(c) < 0$, and if $\nu(c) > 0$ then $\nu(c) \notin p\Gamma$ still rules out a root of value $\nu(c)$.

### What this section does not prove

1. It does not prove CP3' and it does not prove M on any field of (O1-W, disc). No positive case of M on (O1-W, disc) is known.
2. It does not prove that Q3 or Q3$^\infty$ is empty, so it does not prove (N1).
3. It does not decide whether $\delta = 2$ occurs on (O1-bi, disc).
4. It does not use the separable density theorem of Remark 9.101.6 or a related chart theorem of the same external note. A chart form of Corollary 9.101.14 from that note holds only above a constant, as in part 2 of that corollary, and we leave it out.
5. It does not prove Corollary 9.101.7, part 2, at $\delta = 2$. Remark 9.101.22 is conditional on (D1), (D1') and (D2).
6. It does not formalize any statement in Lean.

### The next step

The first target is Question 9.101.26 at $m = 2$, first without the condition (O). One would build explicit bi-closed data of T5-R in which $t_1$ is not Krasner approximable over $L_{t_2}$. No such explicit field is in the handbook: the bi-closed field of Theorem 9.58.7 lies in the Krasner class. Then one would test whether an elementary change $u = t_2 + h(t_1)$ makes $t_1$ Krasner approximable over $L_u$. A negative answer for all $h$ would show that KR-MOVE needs coordinates outside the elementary changes of $K_0[t_1, t_2]$. In Lean, the first targets are Lemmas 9.101.11 and 9.101.12, which need only valuations on a field and its algebraic closure.

### Status

- Definition 9.101.1, Proposition 9.101.2, Lemmas 9.101.3 and 9.101.4, Corollary 9.101.5, Propositions 9.101.8 and 9.101.9, Lemmas 9.101.11 and 9.101.12, Theorem 9.101.13, Corollaries 9.101.14 and 9.101.16, Remark 9.101.17, Theorem 9.101.19, Corollary 9.101.20, Proposition 9.101.24 and Corollary 9.101.25 are results of this project from the cp3 research notes, checked by the referee report on them.
- Lemma 9.101.18 restates as a lemma two scope facts from the proofs of Lemma 9.18.10 and Theorem 9.55.5, as the referee report asks.
- Corollary 9.101.27 is written for this section from the addition of the referee report to the swap reduction. It uses CP2' from Section 9.100.
- Corollary 9.101.7, part 2, holds at $\delta = 1$ and is open at $\delta = 2$. Proposition 9.101.21 holds with no outside input. Both used [KT18, Lemma 2.4] before Section 9.104 refuted the direction of it that they used. Part 1 of Corollary 9.101.7 replaces a step that used [Du22].
- Conditional: Remark 9.101.22, on (D1), (D1') and (D2).
- Open: Questions 9.101.10, 9.101.23 and 9.101.26, and the question of Remark 9.101.15.
- The repairs of the referee report that we apply. The swap reduction has its consequence under CP2' (Corollary 9.101.27), and "possible" becomes "not excluded". Corollary 9.101.5 has its three scope remarks (Remark 9.101.6) and does not rely on the external note. The density statement is stated with an elementary step for FIN in place of Theorem 9.16.8, and the claim that the route of Corollary 9.55.6 is closed is replaced by the statement that its hypothesis is (N1). The remark on the constants $C_N$ is added. The sentence after Theorem 9.101.13 says that the answer does not depend on the generator or the base, and part 4 records $F \cap L = U$. Corollary 9.101.14, part 1, covers all forms of tower, and part 2 uses (Cap) of Section 9.95, Part D. The remark on methods is marked heuristic (Remark 9.101.15). Remark 9.101.17 cites Lemma 9.24.15 and drops the wrong comparison. The scope facts form Lemma 9.101.18. Proposition 9.101.24 drops a redundant hypothesis. The T* comparison in Question 9.101.26 is an implication only.
- Left out: a chart form of Corollary 9.101.14 that rests on an external note that no referee report has checked, and that holds only at large scales. Also left out: a form of Corollary 9.101.7 and Proposition 9.101.21 that rests on the same external note, and the heuristic comparisons of the notes.
- Written for this section, not yet refereed separately: Examples 9.101.28 to 9.101.31.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has two ideas. The first is that on (O1-W) the Krasner property of a coordinate is rigid: it does not change under Möbius maps over the base, and it cannot appear when the base gets smaller. So in the original coordinates there is no window, and every method that starts from Krasner approximants stops there. The second is that the two ways out, a larger base inside $A(U)$ and a new first coordinate outside $U$, both lead back to the Krasner class, where CP2' now gives M. What they leave is exactly the class Q3$^\infty$, which (N1) asks to be empty, and the class R_bi.

- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495, arXiv 1506.00742. Named: Lemma 2.4. Earlier forms of Corollary 9.101.7, part 2, Remark 9.101.6 and Proposition 9.101.21 used it, through Proposition 9.55.7, part 2, and Theorem 9.15.17, part 5. The present forms do not use it. Section 9.104 shows that the forward direction of Lemma 2.4(b) fails in characteristic $p$ (the reverse direction is elementary and stays true).

Cross-references: Section 3.58 (Definition 3.58.2, Lemma 3.58.4, Theorem 3.58.7), Section 3.59 (Corollary 3.59.11), Section 4.1 (Theorem 4.1.2), Section 4.2 (Theorem 4.2.11), Section 9.1 (Definition 9.1.1), Section 9.2 (Lemma 9.2.2, Theorem 9.2.4), Section 9.3 (Proposition 9.3.2), Section 9.8 (Definition 9.8.1, Lemmas 9.8.2 and 9.8.19, Proposition 9.8.6), Section 9.10 (Definition 9.10.15, Theorem 9.10.16), Section 9.11 (Lemmas 9.11.8 and 9.11.11, Theorem 9.11.10, Proposition 9.11.14, Theorem 9.11.17), Section 9.12 (Corollary 9.12.3), Section 9.15 (Theorem 9.15.17), Section 9.16 (Theorems 9.16.2 and 9.16.8), Section 9.18 (Lemma 9.18.10), Section 9.19 (Remarks 9.19.1 and 9.19.2, Propositions 9.19.3 and 9.19.5), Section 9.20 (Propositions 9.20.5 and 9.20.6), Section 9.24 (Lemma 9.24.15, Definition 9.24.17), Section 9.46 (Corollary 9.46.4), Section 9.55 (Remark 9.55.4, Theorem 9.55.5, Corollary 9.55.6, Proposition 9.55.7), Section 9.58 (Theorems 9.58.2 and 9.58.7), Section 9.60 (Corollary 9.60.9), Section 9.69 (Definition 9.69.1, Proposition 9.69.2, Remark 9.69.11), Section 9.73 (Lemma 9.73.4), Section 9.77 (Corollary 9.77.3), Section 9.78 (Definition 9.78.1, Proposition 9.78.2), Section 9.93 (Theorems 9.93.2 and 9.93.5, Corollaries 9.93.9 and 9.93.10), Section 9.94 (Corollary 9.94.9), Section 9.95 (Part D, Theorem 9.95.18), Section 9.96 (Definition 9.96.1, Theorems 9.96.18 and 9.96.19), Section 9.98 (Definition 9.98.3), Section 9.100, Section 9.103 (Corollaries 9.103.11 and 9.103.16), Section 9.104.
