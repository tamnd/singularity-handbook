---
title: "The Krasner class and M on (O1-K)"
nodes: []
sources: [Kap42]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The Krasner class and M on (O1-K)

Section 9.11 splits the open class (O) into the parts (O2), (O1-K) and (O1-W), and Question 9.11.19 asks whether (O1-K) is empty. Section 9.58 describes (O1-K) exactly. It is the class of the fields of cell 4 without a datum of Theorem 9.4.6 in which $t_1$ is Krasner approximable and transcendental over $L_{t_2}$ (Theorem 9.58.6). The proof tree of Target T5 does not need (O1-K) to be empty. It needs M on each field of (O) (Theorem 9.46.5, part 1). On (O1-K) this is M on each field of the class, a weaker statement than emptiness. This section studies that weaker statement.

We call the class of the fields of the data of T5-R with condition (i) of Theorem 9.58.6 the *Krasner class* $\mathcal K_i$ (Definition 9.69.1). M on (O1-K) is the same as M on all of $\mathcal K_i$, because each field of $\mathcal K_i$ outside (O1-K) has M by the case list of Theorem 9.46.5 (Proposition 9.69.2). M on (O1-K) splits into two statements. The first is (N1-K): the data of each field of (O1-K) are bi-closed. The second is (N2-K): M holds on the bi-closed fields of (O1-K). The second is a part of (N2-disc) of Section 9.62.

Section 9.71 gives the first explicit field of $\mathcal K_i$ whose data are not bi-closed, the field $F_{ex}$ of Theorem 9.71.8 (Theorem 9.71.10). It lies in (O) exactly when M fails for it, and then it lies in (O1-K) (Corollary 9.71.11). So (N1-K) is a real statement: it implies M($F_{ex}$). Each of CP2', (N1), (EX-O) and T5-R implies (N1-K), so an argument for any of them must decide M($F_{ex}$).

We then test the tools of the handbook on $\mathcal K_i$. Transfer from finite extensions of $L_{t_2}$ cannot work (Proposition 9.69.4). The henselian tower of a field of $\mathcal K_i$ stays in $\mathcal K_i$ (Proposition 9.69.5). On (O1-K) the tools of Section 9.60 reduce M to Question 3.59.15, and a field of (O1-K) that is not bi-closed and has a henselian presentation with M gives a negative answer to that question (Proposition 9.69.6). Three reductions follow: a rigidity criterion for cell 4 (Proposition 9.69.7), the Frobenius ladder on all of $\mathcal K_i$ (Theorem 9.69.8 and Corollary 9.69.9), and the control of henselian presentations on the fields of (O) of deficient $p$-degree (Proposition 9.69.10 and Remark 9.69.11). The last result shows that an immediate presentation $F = E'(y)$ of transcendence degree $m + 1$ leaves only the algebraic type of $y$ on (O) (Proposition 9.69.12).

The section has six parts. Part A defines $\mathcal K_i$ and the statements CP2', (N1-K) and (N2-K), and shows that CP2' is what the tree needs. Part B lists the examples, with $F_{ex}$. Part C treats FIN, the henselian tower and Section 9.60 on $\mathcal K_i$. Part D gives the rigidity criterion and the Frobenius ladder. Part E treats henselian presentations and the $p$-degree. Part F treats immediate presentations of transcendence degree $m + 1$.

### Setting

We keep the data of T5-R and the Setting of Section 9.58. So $k$ is algebraically closed of characteristic $p$, $K_0 = k(x)$ with $x = (x_1, \dots, x_m)$, $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$, $F = k(x, t_1, t_2)$ and $E = K_0(t_1)$ (Definition 9.1.1), and $\lambda_2 = \operatorname{dist}(t_2, E) < \infty$ (Definition 9.1.4). For a set $S$, $\operatorname{cl}(S)$ is the closure of $K_0(S)^{ac}$ in the big field $\mathbb{M}$, and for $u \in \mathbb{M}$, $L_u$ is the closure of $K_0(u)$ (Definition 9.8.1). Each $\operatorname{cl}(S)$ is complete and algebraically closed (Lemma 9.8.2, part 1). The invariant $\tau(F)$ is that of Definition 9.8.1.

We put $U = k(x, t_2)$, $L = L_{t_2}$ and $N(U) = h(U)$, and $A(U)$ is the set of elements of $F^h$ that are algebraic over $U$ (Lemma 9.7.3). FIN holds at $U$ if $[A(U) : N(U)] < \infty$. For a henselian field $K$ and an element $a$ that is separable algebraic over $K$, $\kappa_K(a)$ is the largest value $\nu(a - a')$ over the $K$-conjugates $a' \ne a$ of $a$, and $\kappa_K(a) = -\infty$ if $a \in K$. An element $y$ is *Krasner approximable over $K$* if there are $a_n$, separable algebraic over $K$, with $\nu(y - a_n) > \kappa_K(a_n)$ for each $n$ and $\nu(y - a_n) \to \infty$. The elements $a_n$ are *Krasner approximants* of $y$.

$\partial_1$ is the derivation of $F$ over $k(x, t_2)$ with $\partial_1t_1 = 1$, and $\partial_2$ is the derivation of $F$ over $k(x, t_1)$ with $\partial_2t_2 = 1$. By Lemma 9.11.11, part 1, $\partial_1$ is continuous if and only if $t_1 \notin \hat F^p(x, t_2)$. As in Section 9.72, $F$ has *full $p$-degree* if $[\hat F : \hat F^p] = p^{m+2}$ and *deficient $p$-degree* if $[\hat F : \hat F^p] \le p^{m+1}$. By Lemma 9.11.11, part 2, $F$ has full $p$-degree if and only if $\partial_1$ and $\partial_2$ are both continuous.

A *datum of Theorem 9.4.6* for $F$ is a pair $(B, \eta)$ with $k \subseteq B \subseteq F$, $\eta \in F^h$, $F \subseteq h(B(\eta))$, M($B(\eta)$) and $\operatorname{dist}(\eta, B^{ac}) < \infty$. Then M($F$) holds. Condition (C), cell 4 and the class (O) are those of Definition 9.10.15: (O) is the class of the fields of cell 4 without (C) and without a datum. The classes (O2), (O1-K) and (O1-W) are those of Theorem 9.11.17, with the normalisation $F \subseteq \operatorname{cl}(t_2)$ on the part with $\tau(F) = 1$. They are taken up to the swap of $t_1$ and $t_2$ (Theorem 9.11.10): a field can lie in two of them for the two orders. (O1-W, disc) and (O1-W, cont) are the parts of (O1-W) where $\partial_1$ is not continuous and where it is continuous (Section 9.13). The data are *bi-closed* if $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$. (O1-bi) is the set of the fields of (O) with bi-closed data, and (O1-bi, disc) and (O1-bi, cont) are its parts as in the Setting of Section 9.62. The statements (N1) and (N2) are those of Section 9.46, and (N2-disc) and (N2-cont) are those of Section 9.62.

The field $F_{ex}$ is the field of Setting 9.71.6 and Theorem 9.71.8. We use only the statements of Section 9.71 about it, and we do not repeat their proofs.

### Part A. The Krasner class and the statement CP2'

**Definition 9.69.1 (the Krasner class and the statements CP2', (N1-K) and (N2-K)).**

1. The *Krasner class* $\mathcal K_i$ is the class of the fields $F$ of the data of T5-R with condition (i) of Theorem 9.58.6: $t_1$ is Krasner approximable over $L = L_{t_2}$, and $t_1$ is transcendental over $L$. Membership in $\mathcal K_i$ depends on the order of $t_1$ and $t_2$.
2. CP2 is the statement that (O1-K) is empty (Question 9.11.19). By Theorem 9.58.6 and Remark 9.58.12, item 1, CP2 says that no field of $\mathcal K_i$ lies in cell 4 without a datum of Theorem 9.4.6.
3. CP2' is the statement that M($F$) holds for each field $F$ of (O1-K).
4. (N1-K) is the statement that the data of each field of (O1-K) are bi-closed. Since $F \subseteq \operatorname{cl}(t_2)$ on (O1-K), this says $F \subseteq \operatorname{cl}(t_1)$.
5. (N2-K) is the statement that M($F$) holds for each field $F$ of (O1-K) $\cap$ (O1-bi).

Status: a definition of this project from the o1k research notes, checked by the referee report on them. (N1-K) is item 4 of What stays open of Section 9.58. Remark 9.58.12, item 3, writes $\mathcal K$ for the fields of $\mathcal K_i$ in cell 4.

This statement is not in Lean.

By Theorem 9.58.6, under (i) alone: $F \subseteq \operatorname{cl}(t_2)$, $\tau(F) = 1$, (C) fails, $t_2$ is transcendental over $L_{t_1}$, FIN fails at $U$, $\partial_1$ is not continuous, and the separable closure $S_L$ of $L$ in $\hat F$ is dense in $\hat F$. We use these facts for every field of $\mathcal K_i$ without further comment. A field of $\mathcal K_i$ lies in (O1-K) if and only if it lies in cell 4 and has no datum of Theorem 9.4.6.

**Proposition 9.69.2 (CP2' suffices, and its split).**

1. CP2' holds if and only if M($F$) holds for each field $F$ of $\mathcal K_i$.
2. CP2' holds if and only if (N1-K) and (N2-K) hold.
3. (O1-K) $\cap$ (O1-bi) $\subseteq$ (O1-bi, disc). So (N2-K) is a part of (N2-disc), and (N2-disc) implies (N2-K) (Theorem 9.62.12, part 1).
4. M holds on each field of (O) if and only if (O2) is empty and (N1), (N2-cont) and (N2-disc) hold. On (O1-K) this asks for CP2', and not for CP2.
5. CP2 implies CP2'.

Status: a result of this project from the o1k research notes, checked by the referee report on them, with its repair R1: part 3 cites the Setting of Section 9.62, and the second sentence of part 5 of the notes is the remark after the proof.

This statement is not in Lean.

*Proof.* (1) If M holds on $\mathcal K_i$, then it holds on (O1-K), because (O1-K) $\subseteq \mathcal K_i$ (Theorem 9.58.6). Conversely, let CP2' hold, and let $F \in \mathcal K_i$. If $F$ lies in (O1-K), then M($F$) holds by CP2'. Otherwise, by Theorem 9.58.6, $F$ is not in cell 4 or $F$ has a datum of Theorem 9.4.6. We go through the case list of the proof of Theorem 9.46.5, part 1.

- If $F$ has a datum, then M($F$) holds by Theorem 9.4.6.
- If $\lambda_1 = \infty$, then M($F$) holds by Proposition 9.2.1, part 4.
- If the approximation type of $t_2$ over $E$ is transcendental, then M($F$) holds by Theorem 9.3.3.
- Otherwise $\lambda_1 < \infty$ and the type is algebraic. The type is never dense, because $\lambda_2 < \infty$. By Proposition 9.20.5, part 4, $F$ lies in exactly one of the cells 3 and 4. Since $F$ is not in cell 4, it lies in cell 3, and Corollary 3.59.11 gives M($F$), as in the proof of Theorem 9.46.5, part 1.

(2) Let (N1-K) and (N2-K) hold, and let $F$ lie in (O1-K). By (N1-K) the data of $F$ are bi-closed, so $F$ lies in (O1-bi), and (N2-K) gives M($F$). Conversely, let CP2' hold. Then (N2-K) holds, since it is a special case. Let $F$ lie in (O1-K). Then $F$ lies in (O) and M($F$) holds, so Corollary 9.46.3 with $(s, \eta) = (t_1, t_2)$ gives $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$. This is (N1-K).

(3) Let $F$ lie in (O1-K) $\cap$ (O1-bi). By Theorem 9.58.6, $\partial_1$ is not continuous. By the Setting of Section 9.62, (O1-bi, disc) is the part of (O1-bi) where $\partial_1$ or $\partial_2$ is not continuous. So $F$ lies in (O1-bi, disc). (N2-disc) is M on (O1-bi, disc), so it implies (N2-K).

(4) By Theorem 9.46.5, part 2, M holds on (O) if and only if (O2) is empty and (N1) and (N2) hold. By Theorem 9.62.12, part 1, (N2) holds if and only if (N2-disc) and (N2-cont) hold. By Theorem 9.11.17, each field of (O) lies, for at least one order of $t_1$ and $t_2$, in (O2), (O1-K), (O1-W, disc) or (O1-W, cont). M is a property of the field, so M on (O) is the conjunction of M on the four classes, whatever their overlap. On (O1-K) this is CP2' by definition. On (O2) the field never has M (Remark 9.19.1), so there M asks for emptiness. On (O1-K) it does not.

(5) If (O1-K) is empty, then CP2' holds, because it says nothing. $\square$

The converse of part 5 is not known. M fails on each field of (O2) (Remark 9.19.1), and on each field of (O) whose data are not bi-closed (Corollary 9.46.4, part 2). M is not known to fail on any field of (O1-K) whose data are bi-closed. So CP2' may hold while (O1-K) is not empty. This is a statement of what we know, not a theorem.

Note added later. Section 9.100 proves M on all of $\mathcal K_i$ for every $m \ge 2$, with input from the handbook only (Corollary 9.100.17, part 1). So CP2', (N1-K) and (N2-K) hold for every $m \ge 2$ (Corollary 9.100.17, parts 2 and 3), and by Proposition 9.69.2 the data of each field of (O1-K) are bi-closed. CP2, the emptiness of (O1-K), stays open.

### Part B. Examples

The first result removes some candidates for $\mathcal K_i$. They all satisfy (C), and (C) fails on each field of $\mathcal K_i$ and of (O).

**Proposition 9.69.3 (examples outside $\mathcal K_i$).** Assume the data of Target T5.

1. Let $u, v \in F$ with $F = k(x, u, v)$, and let $v$ lie in $L_u$. Then (C) holds. So $F$ is not in (O), and $F$ is not in $\mathcal K_i$ for any data of T5-R of $F$, in any order.
2. Let $(Y, z)$ be a generalized Hahn datum with $z = b + x'$, where $x' \in \hat K_0$ and $b \in \mathbb{M}_\Gamma$, and let $Y$ lie in the closure of $K_0(b)$, as in Theorem 9.61.3. Then (C) holds for the sharp field $F^\sharp = K_0(Y, z)$. So no such datum gives a field of (O) or of $\mathcal K_i$.
3. Let $F$ be the field of Example 9.34.7, which is the field of Example 9.55.1. Then (C) holds, and $F$ is not in $\mathcal K_i$, neither for the order $(t_1, t_2)$ nor for the order $(t_2, t_1)$.
4. Let the data $(x, z, Y)$ of Remark 9.58.11 be data of T5-R. Then $Y$ is not dense over $K_0(z)$. So Theorem 9.61.3 does not apply to them.

Status: a result of this project from the o1k research notes, checked by the referee report on them, with its repair R2: part 2 cites Theorem 9.61.3, part 1.

This statement is not in Lean.

*Proof.* (1) We have $K_0(u) \subseteq L_u$ and $v \in L_u$, so $F = K_0(u, v) \subseteq L_u$. Since $L_u$ is complete, $\hat F \subseteq L_u$. Since $u \in F$, $L_u \subseteq \hat F$. So $\hat F = L_u$. This is form (b) of Corollary 9.10.10, part 1, so (C) holds. Form (b) needs no hypothesis on $u$. Condition (C) depends only on $\hat F$ and $K_0$ (Corollary 9.10.10, part 1), so the choice and the order of the generators play no role. (C) fails on each field of (O) (Definition 9.10.15) and on each field of $\mathcal K_i$ (Theorem 9.58.6).

(2) By Theorem 9.61.3, part 1, $Y$ is dense over $K_0(z)$, that is, $Y \in L_z$. Apply part 1 with $(u, v) = (z, Y)$ to $F^\sharp = k(x, z, Y)$.

(3) By Example 9.34.7, $F$ is separable algebraic over $L_{t_2}$. So $t_1$ is algebraic over $L_{t_2}$, and Theorem 9.58.2, part 2, with $i = 1$ gives (C). In the order $(t_1, t_2)$, $t_1$ is algebraic over $L_{t_2}$, against the transcendence clause of (i). In the order $(t_2, t_1)$, $t_2$ is algebraic over $L_{t_1}$ (Example 9.55.1, part 2), against the same clause.

(4) If $Y$ were in $L_z$, part 1 would give (C) for these data. But (C) fails for them (Remark 9.58.11, by Theorem 9.58.2, part 3). $\square$

State of the examples. The explicit fields of $\mathcal K_i$ that we know are these.

- The field of Theorem 9.58.7, in both orders. Its data are bi-closed.
- The Krasner limit fields of Propositions 9.5.11 and 9.16.24 (Corollary 9.58.3), with $t_1$ the Krasner limit and $t_2$ the base element. These swapped data are data of T5-R, because the base element is transcendental over the closure of $K_0$ adjoined the limit (Corollary 9.58.3).
- The data of Remark 9.58.11, with $t_1 = z$ and $t_2 = Y$, if they are data of T5-R.
- The field $F_{ex}$ of Theorem 9.71.8. It lies in $\mathcal K_i$ by Theorem 9.71.10 and Theorem 9.71.9, part 4. Its data are not bi-closed (Theorem 9.71.8, part 7). It is the first explicit field of $\mathcal K_i$ whose data are not bi-closed.

For the first three, we know neither the cell nor whether a datum exists (Theorem 9.58.7, part 6, Question 9.11.21 and Remark 9.58.11). For $F_{ex}$, membership in (O), membership in (O1-K) and the failure of M are the same (Corollary 9.71.11, part 3), and M($F_{ex}$) is open. So no field is known to lie in (O1-K).

The additive towers of Theorem 9.5.48 give bi-closed fields. In $R_n(X) - t_2$ the linear term inverts, so $t_2 \in K_0(r_n)$, and each $s_j$ is recovered from $r_n$ (Theorem 9.58.7, part 2). One could think that a field of $\mathcal K_i$ that is not bi-closed needs a tower without this inversion. The field $F_{ex}$ shows that this is not so. There the inversion $t_2 = R_n(r_n) \in K_0(r_n)$ holds as well (Step 8 of the proof of Theorem 9.71.8). Bi-closedness is lost through the bounded radius $\rho < \infty$ (Theorem 9.71.8, parts 2 and 3), and not through a missing inversion. With the fixed degree $p$ of Theorem 9.58.7 the radius must tend to $\infty$ (Lemma 9.71.7), and this forces bi-closed data. If M fails for $F_{ex}$, then $F_{ex}$ is a field of (O1-K) whose data are not bi-closed (Corollary 9.71.11, part 3), and CP2' fails.

### Part C. FIN, the henselian tower and Section 9.60 on $\mathcal K_i$

One natural idea for M on (O1-K) is to move M or FIN from a finite separable extension of $L$ to $F$. The next result shows that this cannot work on $\mathcal K_i$.

**Proposition 9.69.4 (no transfer from finite extensions of $L$).** Let $F \in \mathcal K_i$, and let $(a_n)$ be Krasner approximants of $t_1$ over $L$.

1. FIN fails at $U$, and the degrees $[L(a_n) : L]$ are not bounded.
2. No field $L'$ with $N(U) \subseteq L' \subseteq U^{ac}$ and $[L' : N(U)] < \infty$ has $t_1 \in \hat{L'}$.
3. $\operatorname{dist}(t_1, U^{ac}) = \infty$. More generally, for every base $B$ with $K_0(t_2) \subseteq B \subseteq F$ we have $\operatorname{dist}(t_1, B^{ac}) = \infty$. So no datum of Theorem 9.4.6 for $F$ has $\eta = t_1$ and $B \supseteq K_0(t_2)$. This does not exclude data with other $\eta$.
4. The proof of Proposition 9.58.9, parts 1 to 4, applies to $F$, with clause (i) in place of Theorem 9.10.16, part 4. So the Galois bound of Theorem 9.53.2 with $K = U$ and $z = t_1$ cannot prove FIN at $U$.

Status: a result of this project from the o1k research notes, checked by the referee report on them, with its repair R3: part 3 is stated for all bases $B \supseteq K_0(t_2)$ and for $\eta = t_1$ only, and part 4 goes through the proof of Proposition 9.58.9.

This statement is not in Lean.

*Proof.* (1) FIN fails at $U$ by Proposition 9.58.5, part 1, since $t_1$ is transcendental over $L$. Suppose $[L(a_n) : L] \le d$ for all $n$. Fix $n$. Since $\nu(t_1 - a_{n'}) \to \infty$, there is $n' > n$ with $\nu(t_1 - a_{n'}) \ge \nu(t_1 - a_n)$. Then
$$\nu(a_{n'} - a_n) \ge \min(\nu(t_1 - a_{n'}), \nu(t_1 - a_n)) = \nu(t_1 - a_n) > \kappa_L(a_n).$$
The field $L$ is complete of rank one, so it is henselian, and $L(a_{n'})$ is henselian by Theorem 4.2.11, part 4. The conjugates of $a_n$ over $L(a_{n'})$ are among its conjugates over $L$. So Krasner's lemma (Theorem 4.2.9) over $L(a_{n'})$ gives $a_n \in L(a_{n'})$, that is, $L(a_n) \subseteq L(a_{n'})$. So there is a subsequence with $L(a_{n_1}) \subseteq L(a_{n_2}) \subseteq \cdots$ and $\nu(t_1 - a_{n_i}) \to \infty$. The degrees over $L$ do not decrease and are bounded by $d$, so the chain is constant from some $i$ on, equal to a field $L^*$ with $[L^* : L] \le d$. A finite extension of a complete field of rank one is complete. So $t_1 = \lim a_{n_i}$ lies in $L^*$, and $t_1$ is algebraic over $L$. This contradicts (i).

(2) This is Proposition 9.58.5, part 3, since $t_1$ is transcendental over $L$.

(3) By Theorem 9.58.6, $t_1 \in \operatorname{cl}(t_2)$, the closure of $K_0(t_2)^{ac} = U^{ac}$. So $\operatorname{dist}(t_1, U^{ac}) = \infty$ (Lemma 9.8.2, part 3). If $K_0(t_2) \subseteq B$, then $B^{ac} \supseteq U^{ac}$, so $\operatorname{dist}(t_1, B^{ac}) = \infty$. Theorem 9.4.6 assumes $\operatorname{dist}(\eta, B^{ac}) < \infty$.

(4) The proof of Proposition 9.58.9 uses two facts about $F$: $F \subseteq \operatorname{cl}(t_2)$, and $t_1$ is transcendental over $L_{t_2}$. On (O1) the second fact comes from Theorem 9.10.16, part 4. On $\mathcal K_i$ the first fact is Theorem 9.58.6 and the second is clause (i). Part 4 of Proposition 9.58.9 uses Proposition 9.58.5, parts 1 and 2, which need only (i). $\square$

Parts 1 to 3 hold on all of $\mathcal K_i$, and not only on (O1-K). No fixed finite extension of $L$ or of $N(U)$ controls $t_1$. FIN at $k(x, t_1)$ on (O1-K) is open in general. It fails on the field of Theorem 9.58.7 (part 5 there) and on $F_{ex}$ (Theorem 9.71.8, part 5).

What does move along finite extensions is M, upwards inside $F^h$. The next result shows that a field of $\mathcal K_i$ has many finite extensions inside $F^h$ that lie again in $\mathcal K_i$.

**Proposition 9.69.5 (henselian self-similarity of $\mathcal K_i$).** Let $F \in \mathcal K_i$. Let $r \in F^h$ be algebraic over $U$, with $t_2 \in K_0(r)$. Put $F_r = F(r) = k(x, t_1, r)$.

1. $(x, t_1, r)$ are data of T5-R for $F_r$, and $F_r$ lies in $\mathcal K_i$ for these data, with $L_r = L(r)$ in place of $L$.
2. $F_r \subseteq F^h$, $F_r/F$ is finite, $F_r^h = F^h$ and $\hat F_r = \hat F$.
3. The data of $F_r$ are bi-closed if and only if the data of $F$ are bi-closed.
4. M($F$) implies M($F_r$). M($F_r$) and a positive answer to Question 3.59.15 for $F \subseteq F_r$ imply M($F$).

On the field of Theorem 9.58.7, $r = r_n$ of part 1 there qualifies. On $F_{ex}$, $r = r_n$ with $n \ge 1$ qualifies: $r_n \in A(U)$ and $t_2 = R_n(r_n)$ (Step 8 of the proof of Theorem 9.71.8), and $F(r_n) = K_0(t_1, r_n)$ is the field of Remark 9.71.17, item 3.

Status: a result of this project from the o1k research notes, checked by the referee report on them. The application to $F_{ex}$ is from the referee report on the fex research notes. The second claim of part 4 holds by the definition of Question 3.59.15.

This statement is not in Lean.

*Proof.* (2) We have $F \subseteq F_r \subseteq F^h$, so $F_r^h = F^h$, and $\hat F_r = \hat F$ since $F^h \subseteq \hat F$. Also $F_r = F(r)$ with $r$ algebraic over $U \subseteq F$, so $F_r/F$ is finite.

(1) The element $r$ is algebraic over $K_0(t_2)$, and $t_2$ is algebraic over $K_0(r)$, so $r$ is transcendental over $K_0$. The element $t_1$ is transcendental over $L$, and $K_0(r)$ is algebraic over $K_0(t_2) \subseteq L$. So $t_1$ is transcendental over $K_0(r)$, and $t_1$ and $r$ are algebraically independent over $K_0$. The field $F_r$ lies in $F^h$, and $F^h/F$ and $F/K_0$ are immediate, so $F_r$ is immediate over $K_0$ and over $E = K_0(t_1)$, which does not change. So $(x, t_1, r)$ are data of Target T5. If $\operatorname{dist}(r, E) = \infty$, then $r \in L_{t_1}$, and $t_2 \in K_0(r) \subseteq L_{t_1}$. This contradicts Theorem 9.58.6, by which $t_2$ is transcendental over $L_{t_1}$. So $\lambda_2(F_r) < \infty$, and the data are data of T5-R.

The field $L(r)$ is finite over the complete field $L$, so it is complete. It contains $K_0(r) = K_0(t_2, r)$, and $K_0(t_2)$ is dense in $L$, so $K_0(r)$ is dense in $L(r)$. Hence $L_r = L(r)$. The approximants $a_n$ of $t_1$ over $L$ are separable over $L$, so they are separable over $L(r)$. Their $L(r)$-conjugates are among their $L$-conjugates, so $\kappa_{L(r)}(a_n) \le \kappa_L(a_n) < \nu(t_1 - a_n)$. So $t_1$ is Krasner approximable over $L_r$. It is transcendental over $L(r)$, since $L(r)$ is algebraic over $L$. So $F_r$ lies in $\mathcal K_i$.

(3) We have $K_0(r)^{ac} = K_0(t_2)^{ac}$, so $\operatorname{cl}(r) = \operatorname{cl}(t_2)$. By Lemma 9.60.1, applied to $F \subseteq F_r$, we have $F \subseteq \operatorname{cl}(t_1)$ if and only if $F_r \subseteq \operatorname{cl}(t_1)$. The other half of bi-closedness, $F \subseteq \operatorname{cl}(t_2)$ and $F_r \subseteq \operatorname{cl}(r)$, holds on $\mathcal K_i$ (Theorem 9.58.6).

(4) The first claim is Lemma 3.45.8 with $K = F$. For the second, $F_r$ is finite over $F$ and lies in $F^h$, and $F$ is a valued function field of rank one with residue field $k$, as Question 3.59.15 asks. $\square$

We do not know whether $F \in$ (O) gives $F_r \in$ (O). The cell and the existence of a datum can change along $F \subseteq F_r$. So Proposition 9.69.5 does not move the class (O1-K) along the tower.

Heuristic. Proposition 9.69.5 can be repeated along $r_1, r_2, \dots$, with $F_{r_n} \subseteq F_{r_{n+1}}$ when $K_0(r_n) \subseteq K_0(r_{n+1})$. This gives a tower inside $F^h$ whose members all lie in $\mathcal K_i$. Each member is again a field of the same shape, so we see no member that is closer to a field where M is known. This is a heuristic, not a proof. We have not shown that an induction along this tower cannot give M($F$).

Section 9.60 treats $\tau = 1$ through henselian presentations. On (O1-K) its first case never occurs, and the rest is Question 3.59.15.

**Proposition 9.69.6 (Section 9.60 on (O1-K)).** Let $F$ lie in (O1-K).

1. $F$ is algebraic over $L_u$ for no $u \in \hat F$. In particular Proposition 9.60.10 and Theorem 9.66.1, part 2, do not apply to $F$.
2. Let $t'_1, t'_2 \in F^h$ with $F^h = h(K_0(t'_1, t'_2))$ and M($K_0(t'_1, t'_2)$). Then case (i) of Proposition 9.60.13, part 1, does not occur, and its case (ii) is the case where $t'_2$ is transcendental over $L_s$. The same holds for Proposition 9.60.13, part 2, with $t'_1$ and $t'_2$ exchanged. So exactly one of the following holds.
   - (a) $t'_1 \notin \operatorname{cl}(t'_2)$. Then M($F(t'_2)$) holds, and M($F$) holds if and only if Question 3.59.15 has a positive answer for $F \subseteq F(t'_2)$.
   - (b) $t'_2 \notin \operatorname{cl}(t'_1)$. Then M($F(t'_1)$) holds, and M($F$) holds if and only if Question 3.59.15 has a positive answer for $F \subseteq F(t'_1)$.
   - (c) $t'_1 \in \operatorname{cl}(t'_2)$ and $t'_2 \in \operatorname{cl}(t'_1)$. Then M($F(t'_1, t'_2)$) holds, and M($F$) holds if and only if Question 3.59.15 has a positive answer for $F \subseteq F(t'_1, t'_2)$.
3. Let the data of $F$ be not bi-closed, and let $(t'_1, t'_2)$ be as in part 2. Then Question 3.59.15 has a negative answer for the extension of part 2 that belongs to the case: $F \subseteq F(t'_2)$, $F \subseteq F(t'_1)$ or $F \subseteq F(t'_1, t'_2)$. So a positive answer to Question 3.59.15 at $\tau = 1$ gives (N1-K) for each field of (O1-K) that has a henselian presentation with M.

Status: a result of this project from the o1k research notes, checked by the referee report on them, with its repair R4: part 1 for all $u \in \hat F$, part 2 with the mirror case and the form of case (ii) of Section 9.66, and part 3 in the form of the mechanism of Corollary 9.66.15.

This statement is not in Lean.

*Proof.* (1) Let $u \in \hat F$, and let $F$ be algebraic over $L_u$. If $u \notin \operatorname{cl}(\emptyset)$, this is form (d) of Corollary 9.10.10, part 1, so (C) holds. But (C) fails on (O1-K). If $u \in \operatorname{cl}(\emptyset)$, then $L_u \subseteq \operatorname{cl}(\emptyset)$, and $\operatorname{cl}(\emptyset)$ is algebraically closed (Lemma 9.8.2, part 1). So $F \subseteq \operatorname{cl}(\emptyset)$ and $\tau(F) = 0$. But $\tau(F) = 1$ on (O1-K) (Theorem 9.58.6). Proposition 9.60.10 and Theorem 9.66.1, part 2, assume that $F$ is algebraic over $L_u$ for some $u \in F^h \subseteq \hat F$, with $u \notin \operatorname{cl}(\emptyset)$ in the second.

(2) The data of T5-R with $\tau(F) = 1$ are in Setting G with $\tau_x(F) = 1$ (Lemma 9.60.1, part 2), so Proposition 9.60.13 applies. By its first claim, $t'_1 \in \operatorname{cl}(t'_2)$ or $t'_2 \in \operatorname{cl}(t'_1)$, so exactly one of (a), (b) and (c) holds. In case (a), Proposition 9.60.13, part 1, gives $s \in F$. Its case (i) says that $F$ is algebraic over $L_s$, and part 1 excludes this. So case (ii) holds: $t'_2$ is transcendental over $L_s$, M($F(t'_2)$) holds, and M($F$) holds if and only if Question 3.59.15 has a positive answer for $F \subseteq F(t'_2)$. Case (b) is the same with Proposition 9.60.13, part 2. Case (c) is Proposition 9.60.13, part 3.

(3) The field $F$ lies in (O), so in cell 4, and its data are not bi-closed. So M($F$) fails (Corollary 9.46.4, part 2). In each case of part 2, M holds for the larger field. So Question 3.59.15 has a negative answer for that extension. If Question 3.59.15 has a positive answer for each field of the data of T5-R with $\tau = 1$ and each finite extension inside its henselization, then no field of (O1-K) with such a presentation fails to be bi-closed. $\square$

Part 3 is the form on (O1-K) of the converse half of Corollary 9.66.15, which gives a negative answer for $F \subseteq F(t'_1, t'_2)$ on (O1). In the cases (a) and (b), part 3 names the smaller extension $F \subseteq F(t'_2)$ or $F \subseteq F(t'_1)$. So on (O1-K) the tools of Sections 9.58 and 9.60 reduce M($F$) to one of three routes: a datum, which does not exist on (O1-K) by definition; the descent Question 3.59.15; and the dense purely inseparable Question 3.45.16 (Theorem 9.69.8).

### Part D. Rigidity and the Frobenius ladder

(N1-K) asks that $F \subseteq \operatorname{cl}(t_1)$ for the two given generators. The strong form asks this for every element of $F$ outside $K_0$. It gives cell 4 at once, and it restricts the possible data of Theorem 9.4.6.

**Proposition 9.69.7 (the cl-rigidity criterion).** Call $F$ *cl-rigid* if $F \subseteq \operatorname{cl}(b)$ for each $b \in F \setminus K_0$. Assume the data of Target T5.

1. If (C) fails and $F$ is cl-rigid, then $F$ lies in cell 4.
2. Let $F$ be cl-rigid. Then each datum $(B, \eta)$ of Theorem 9.4.6 for $F$ is *oblique*: $K_0 \not\subseteq B^{ac}$, $\operatorname{trdeg}_kB = m + 1$, and $\eta$ is transcendental over $B$.
3. A cl-rigid field $F \in \mathcal K_i$ lies in (O1-K) if and only if it has no oblique datum.
4. A cl-rigid field $F$ has bi-closed data, and each pair $u, v$ with $F = k(x, u, v)$ has $\operatorname{cl}(u) = \operatorname{cl}(v) = \operatorname{cl}(F)$.
5. If $F \in \mathcal K_i$ is cl-rigid, then $F \cap \operatorname{cl}(\emptyset) = K_0$. In particular $F \cap \hat K_0 = K_0$.

Status: a result of this project from the o1k research notes, checked by the referee report on them. Part 5 is the repair R5(1) of the report.

This statement is not in Lean.

*Proof.* First, $F \cap K_0^{ac} = K_0$, because $F = K_0(t_1, t_2)$ is purely transcendental over $K_0$ (Exercise 5).

(1) By Proposition 9.20.6, $F$ lies in cell 4 if and only if no good pair generates $F$. Let $(u, v)$ be a good pair in $F$ with $F = k(x, u, v)$. So $v$ is transcendental over $K_0(u)$, and $v$ is dense or of transcendental type over $K_0(u)$.

- $u \notin K_0$. Otherwise $K_0(u, v) = K_0(v)$ has transcendence degree $m + 1$ over $k$, but $\operatorname{trdeg}_kF = m + 2$ (Lemma 9.1.2, part 3).
- If $v$ is dense over $K_0(u)$, then (C) holds (Proposition 9.69.3, part 1). This is excluded.
- So $v$ has transcendental type over $K_0(u)$, and $\lambda := \operatorname{dist}(v, K_0(u)) < \infty$. By Lemma 9.6.1, part 1, $\nu(v - a) < \lambda$ for each $a$ algebraic over $K_0(u)$. So $\operatorname{dist}(v, K_0(u)^{ac}) \le \lambda < \infty$, and $v \notin \operatorname{cl}(u)$ (Lemma 9.8.2, part 3).

Hence $F \not\subseteq \operatorname{cl}(u)$ with $u \in F \setminus K_0$, against rigidity.

(2) Let $(B, \eta)$ be a datum. If $B \subseteq K_0^{ac}$, then $B \subseteq F \cap K_0^{ac} = K_0$, and $\operatorname{trdeg}_kB(\eta) \le m + 1$. But $F \subseteq h(B(\eta))$ is algebraic over $B(\eta)$, and $\operatorname{trdeg}_kF = m + 2$. This is a contradiction. So $B$ contains some $b \notin K_0$, and $F \subseteq \operatorname{cl}(b) \subseteq \operatorname{cl}(B)$ by rigidity. Suppose $K_0 \subseteq B^{ac}$. Then $B^{ac} = K_0(B)^{ac}$, so $\operatorname{cl}(B)$ is the closure of $B^{ac}$. Also $\eta \in F^h \subseteq \hat F \subseteq \operatorname{cl}(B)$, since $\operatorname{cl}(B)$ is complete. So $\operatorname{dist}(\eta, B^{ac}) = \infty$, against the datum. Hence $K_0 \not\subseteq B^{ac}$. Since $F$ is algebraic over $B(\eta)$, $\operatorname{trdeg}_kB \ge m + 1$. If $\operatorname{trdeg}_kB = m + 2$, then $F$ and $F^h$ are algebraic over $B$, so $\eta \in B^{ac}$ and $\operatorname{dist}(\eta, B^{ac}) = \infty$. Hence $\operatorname{trdeg}_kB = m + 1$, and $\eta$ is transcendental over $B$.

(3) On $\mathcal K_i$, (C) fails (Theorem 9.58.6), so part 1 puts $F$ in cell 4. By Theorem 9.58.6, $F$ lies in (O1-K) if and only if it has no datum of Theorem 9.4.6, and by part 2 every datum is oblique.

(4) We have $t_1, t_2 \in F \setminus K_0$, so $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$. For a pair $u, v$ with $F = k(x, u, v)$, the degree count of part 1 gives $u, v \notin K_0$, so $F \subseteq \operatorname{cl}(u) \cap \operatorname{cl}(v)$. By Lemma 9.8.2, part 1, $\operatorname{cl}(u) = \operatorname{cl}(u, v) = \operatorname{cl}(F)$, and in the same way $\operatorname{cl}(v) = \operatorname{cl}(F)$, as in the proof of Corollary 9.46.3.

(5) Let $b \in (F \cap \operatorname{cl}(\emptyset)) \setminus K_0$. Then $\operatorname{cl}(b) = \operatorname{cl}(\emptyset)$ (Lemma 9.8.2, part 1), and rigidity gives $F \subseteq \operatorname{cl}(\emptyset)$. So $\tau(F) = 0$. But $\tau(F) = 1$ on $\mathcal K_i$ (Theorem 9.58.6). Finally $\hat K_0 \subseteq \operatorname{cl}(\emptyset)$. $\square$

Remarks on rigidity.

- Rigidity is the strong form of (N1) for one field. It asks $F \subseteq \operatorname{cl}(b)$ for all $b \in F \setminus K_0$, and not only for $b \in \{t_1, t_2\}$.
- The field of Theorem 9.58.7 is the test case. Its data are bi-closed, which is rigidity for $b \in \{t_1, t_2\}$. Whether it is cl-rigid is open. A proof would put it in cell 4 by part 1, since (C) fails for it (Theorem 9.58.7, part 4). Then it would lie in (O) exactly when it has no oblique datum, and then in (O1-K) for both orders and in (O1-bi) (Theorem 9.58.7, part 6). Part 5 gives a first test: $F \cap \hat K_0 = K_0$.
- The field $F_{ex}$ is not cl-rigid, since its data are not bi-closed (Theorem 9.71.8, part 7, and part 4 above).
- The field $F_\pi$ of Setting 9.80.11 is a second test case, and it is one-sided. Its data are always bi-closed (Proposition 9.80.12). For $p \ge 3$ it lies in $\mathcal K_i$ for the order $(t_1, t_2)$ and never for the order $(t_2, t_1)$, once its data are data of T5-R with $t_1$ transcendental over $L_{t_2}$ (Corollary 9.80.16). If it is cl-rigid, part 1 puts it in cell 4, and part 3 applies to it.

The second reduction uses the dense purely inseparable step of Proposition 9.62.11. On $\mathcal K_i$ it can be repeated, and each repetition stays in $\mathcal K_i$.

**Theorem 9.69.8 (the Frobenius ladder on $\mathcal K_i$).** Let $F \in \mathcal K_i$. For $j \ge 0$ put
$$P^{(j)} = K_0(t_1^{p^j}, t_2).$$
So $P^{(0)} = F$, $P^{(1)}$ is the field $P_1$ of Proposition 9.62.11, and $P^{(j)}$ is the ladder field $P_{1, j}$ of Section 9.72.

1. $(x, t_1^{p^j}, t_2)$ are data of T5-R for $P^{(j)}$, and $P^{(j)}$ lies in $\mathcal K_i$ for these data. More exactly, if $a$ is separable algebraic over $L$, then $L(a^p) = L(a)$ and $\kappa_L(a^p) = p\kappa_L(a)$, and $t_1^{p^j}$ is Krasner approximable over the same field $L$.
2. $P^{(j+1)}$ is dense in $P^{(j)}$, and so in $F$. We have $P^{(j)} = P^{(j+1)}(t_1^{p^j})$, with $(t_1^{p^j})^p \in P^{(j+1)}$ and $t_1^{p^j} \notin P^{(j+1)}$. Also $\hat P^{(j)} = \hat F$.
3. $\tau(P^{(j)}) = 1$, and the data of $P^{(j)}$ are bi-closed if and only if the data of $F$ are bi-closed.
4. $P^{(j)}$ lies in (O) if and only if it lies in (O1-K), for the data of part 1.
5. If $P^{(j)}$ is not in (O), then M($P^{(j)}$) holds. If also Question 3.45.16 has a positive answer for the $j$ pairs $(P^{(i)}, t_1^{p^{i-1}})$ with $1 \le i \le j$, then M($F$) holds.

Status: a result of this project from the o1k research notes, checked by the referee report on them, with its repair R6 in the proof of part 2. Proposition 9.72.13 proves parts 1 (data of T5-R), 2 and 5 for the fields of (O) with $\partial_1$ not continuous. The new content here is the whole class $\mathcal K_i$, the Krasner approximability of $t_1^{p^j}$, so that each rung stays in $\mathcal K_i$, and part 4.

This statement is not in Lean.

*Proof.* (1) The element $t_1^{p^j}$ is transcendental over $K_0$. The fields $E_j = K_0(t_1^{p^j})$ and $P^{(j)}$ lie between $K_0$ and $F$, so they are immediate over $K_0$ (Lemma 9.1.2, part 4), and $P^{(j)}$ is immediate over $E_j$. The element $t_2$ is transcendental over $E_j \subseteq E$, and $P^{(j)} = E_j(t_2)$. So these are data of Target T5. If $\operatorname{dist}(t_2, E_j) = \infty$, then $t_2 \in L_{t_1^{p^j}} \subseteq L_{t_1}$, against Theorem 9.58.6. So $\lambda_2(P^{(j)}) < \infty$.

Let $a$ be separable algebraic over $L$. Then $L(a^p) \subseteq L(a)$. The extension $L(a)/L(a^p)$ is separable, as a part of $L(a)/L$, and purely inseparable, since $a^p \in L(a^p)$. So $L(a^p) = L(a)$, and $a^p$ is separable over $L$. The $L$-conjugates of $a^p$ are the elements $(\sigma a)^p$, where $\sigma a$ runs through the $L$-conjugates of $a$. Since $x \mapsto x^p$ is injective, $(\sigma a)^p \ne a^p$ if and only if $\sigma a \ne a$. Also $\nu((\sigma a)^p - a^p) = \nu((\sigma a - a)^p) = p\nu(\sigma a - a)$. So $\kappa_L(a^p) = p\kappa_L(a)$. Now let $(a_n)$ be Krasner approximants of $t_1$ over $L$. Then
$$\nu(t_1^p - a_n^p) = p\nu(t_1 - a_n) > p\kappa_L(a_n) = \kappa_L(a_n^p),$$
and $\nu(t_1^p - a_n^p) \to \infty$. So $t_1^p$ is Krasner approximable over $L$, and by induction so is $t_1^{p^j}$. It is transcendental over $L$, since $t_1$ is. The second generator $t_2$, and so $L$, is the same for $P^{(j)}$ as for $F$. So $P^{(j)}$ lies in $\mathcal K_i$.

(2) By part 1 and Theorem 9.58.6 for $P^{(j)}$, the derivation of $P^{(j)}$ over $k(x, t_2)$ with $t_1^{p^j} \mapsto 1$ is not continuous. Proposition 9.62.11, in its clause for $\partial_1$, applied to $P^{(j)}$, shows that $P^{(j+1)} = K_0((t_1^{p^j})^p, t_2)$ is dense in $P^{(j)}$, and that $P^{(j)} = P^{(j+1)}(t_1^{p^j})$ with $t_1^{p^j} \notin P^{(j+1)}$. Density is transitive, so $P^{(j)}$ is dense in $F$, and $\hat P^{(j)} = \hat F$. Remark 9.62.2, part 2, in the mirror form through Lemma 9.11.11, part 1, gives the density of each $P^{(j)}$ in $F$ directly, since $\partial_1$ is not continuous on $F$.

(3) $\tau(P^{(j)}) = 1$ by Theorem 9.58.6 for $P^{(j)}$. Since $K_0(t_1^{p^j})^{ac} = K_0(t_1)^{ac}$, we have $\operatorname{cl}(t_1^{p^j}) = \operatorname{cl}(t_1)$. This field is closed, and $\hat P^{(j)} = \hat F$. So $P^{(j)} \subseteq \operatorname{cl}(t_1)$ if and only if $\hat F \subseteq \operatorname{cl}(t_1)$, if and only if $F \subseteq \operatorname{cl}(t_1)$. The inclusions $F \subseteq \operatorname{cl}(t_2)$ and $P^{(j)} \subseteq \operatorname{cl}(t_2)$ hold by Theorem 9.58.6.

(4) By Theorem 9.58.6, (C) fails for $P^{(j)}$. So $P^{(j)}$ lies in (O) if and only if it lies in cell 4 and has no datum of Theorem 9.4.6, and by Theorem 9.58.6 again this is (O1-K) for $P^{(j)}$.

(5) If $P^{(j)}$ is not in (O), then it is not in (O1-K), and Proposition 9.69.2, part 1, its case list, gives M($P^{(j)}$), since $P^{(j)} \in \mathcal K_i$. For $i = j, j - 1, \dots, 1$ we apply the positive answer to Question 3.45.16 to the valued function field $P^{(i-1)}$ of rank one, its dense subfield $P^{(i)}$ with M($P^{(i)}$), and $z = t_1^{p^{i-1}}$. By part 2, $z^p \in P^{(i)}$, $z \notin P^{(i)}$ and $P^{(i-1)} = P^{(i)}(z)$. This gives M($P^{(i-1)}$), and for $i = 1$ it gives M($F$). $\square$

We claim no monotonicity of the cell or of the datum along the ladder, and none is known.

**Corollary 9.69.9 (the ladder on (O1-K)).** Let $F$ lie in (O1-K).

1. Either some rung $P^{(j)}$ with $j \ge 1$ lies outside (O), and then M($P^{(j)}$) holds and M($F$) follows from positive answers to Question 3.45.16 for $j$ pairs, or every rung lies in (O1-K).
2. Let the data of $F$ be not bi-closed. If some $P^{(j)}$ is not in (O), then Question 3.45.16 has a negative answer for one of the pairs $(P^{(i)}, t_1^{p^{i-1}})$ with $1 \le i \le j$. Equivalently: under a positive answer to Question 3.45.16, every rung of the ladder of a field of (O1-K) whose data are not bi-closed lies in (O1-K), and its data are not bi-closed.
3. Under a positive answer to Question 3.45.16, (N2-K) reduces to the fields $F \in$ (O1-K) $\cap$ (O1-bi) whose whole ladder lies in (O1-K) $\cap$ (O1-bi).

Status: a result of this project from the o1k research notes, checked by the referee report on them. Corollary 9.72.14 proves the form of part 2 on all fields of (O) of deficient $p$-degree whose data are not bi-closed, with rungs in (O1-K) or (O1-W, disc). On (O1-K), part 2 keeps every rung in (O1-K).

This statement is not in Lean.

*Proof.* (1) This is Theorem 9.69.8, parts 4 and 5.

(2) The field $F$ lies in (O), and its data are not bi-closed, so M($F$) fails (Corollary 9.46.4, part 2). If $P^{(j)}$ were not in (O) and all $j$ instances of Question 3.45.16 were positive, then Theorem 9.69.8, part 5, would give M($F$). The equivalent form follows with Theorem 9.69.8, parts 3 and 4.

(3) Let $F \in$ (O1-K) $\cap$ (O1-bi). If some rung leaves (O), part 1 gives M($F$). Otherwise every rung lies in (O1-K), and its data are bi-closed by Theorem 9.69.8, part 3, so it lies in (O1-bi). $\square$

On $F_{ex}$ only the ladder of $\partial_1$ exists, since $\partial_2$ is continuous (Theorem 9.71.9, part 5). Its rungs are the fields $K_0(t_1^{p^j}, t_2)$, and they lie in $\mathcal K_i$ by Theorem 9.69.8, part 1. If M($F_{ex}$) fails, then $F_{ex}$ lies in (O1-K) and its data are not bi-closed, so under a positive answer to Question 3.45.16 each rung lies in (O1-K) and fails M.

### Part E. Henselian presentations and the $p$-degree

(N1-K) is a statement about the given generators $t_1$ and $t_2$. The next result shows how it controls other presentations of the henselization.

**Proposition 9.69.10 (henselian presentations and (N1)).** Let $F$ lie in (O) with $\tau(F) = 1$. Let $b, c \in F$ with $F \subseteq h(K_0(b, c))$, and put $G = K_0(b, c)$.

1. $(x, b, c)$ are data of T5-R for $G$, with $\lambda_1(G) < \infty$. The field $G$ lies in (O), $\hat G = \hat F$ and $\tau(G) = 1$.
2. Let $c \notin \operatorname{cl}(b)$. Then $b \in \operatorname{cl}(c)$ and $G \subseteq \operatorname{cl}(c)$. The data $(x, b, c)$ of $G$ are not bi-closed, $G$ lies in (O1) with $c$ as the second generator, and M($G$) fails.
3. (N1) holds if and only if the following statement (N1$^h$) holds: for every $F \in$ (O) with $\tau(F) = 1$ and all $b, c \in F$ with $F \subseteq h(K_0(b, c))$, we have $b \in \operatorname{cl}(c)$ and $c \in \operatorname{cl}(b)$.
4. Let, in addition, $F$ have deficient $p$-degree, and let the data $(x, b, c)$ of $G$ be not bi-closed, named so that $c \notin \operatorname{cl}(b)$. Let $\partial_b$ be the derivation of $G$ over $k(x, c)$ with $\partial_bb = 1$, and $\partial_c$ the derivation of $G$ over $k(x, b)$ with $\partial_cc = 1$. Then $\partial_c$ is continuous, $\partial_b$ is not continuous, $\tau(G) = 1$, $G \subseteq \operatorname{cl}(c)$, and $G$ lies in (O1-K) or in (O1-W, disc) for the order $(b, c)$. M($G$) fails. If (O1-W, disc) is empty, then $G$ lies in (O1-K).

Status: a result of this project from the o1k research notes, checked by the referee report on them, with its repair R7(2): part 4 holds for each field of (O) of deficient $p$-degree, and not only for $c = t_2$ on (O1-K). The continuity of $\partial_c$ is read off from the proof of the report, as in Corollary 9.72.14, part 1.

This statement is not in Lean.

*Proof.* (1) By Proposition 9.62.5, parts 1 to 3, $G^h = F^h$, $\hat G = \hat F$, $F/G$ is finite, $(x, b, c)$ are data of T5-R for $G$ with $\lambda_1(G) < \infty$, and $G$ lies in (O). Since $F/G$ is algebraic, $\tau(G) = \tau(F) = 1$ (Lemma 9.60.1).

(2) Since $\tau(G) = 1$, there is $u$ with $G \subseteq \operatorname{cl}(u)$, so $b, c \in \operatorname{cl}(u)$. If also $b \notin \operatorname{cl}(c)$, this contradicts Theorem 9.8.4. So $b \in \operatorname{cl}(c)$. The field $\operatorname{cl}(c)$ is algebraically closed and contains $K_0(c)$ and $b$, so $G \subseteq \operatorname{cl}(c)$. Since $c \in G$ and $c \notin \operatorname{cl}(b)$, $G \not\subseteq \operatorname{cl}(b)$, and the data are not bi-closed. With $\tau(G) = 1$ and $G \in$ (O), $G$ lies in (O1) in the normalisation $G \subseteq \operatorname{cl}(c)$. Since $G$ lies in cell 4, M($G$) fails by Corollary 9.46.4, part 2.

(3) If (N1$^h$) holds, take $b = t_1$, $c = t_2$ and $G = F$. This gives (N1). Conversely, let (N1) hold. By part 1, $G$ lies in (O) and $\tau(G) = 1$. So (N1) for $G$ gives $G \subseteq \operatorname{cl}(b) \cap \operatorname{cl}(c)$, that is, $c \in \operatorname{cl}(b)$ and $b \in \operatorname{cl}(c)$.

(4) Since $\hat G = \hat F$, $G$ has deficient $p$-degree. By Lemma 9.11.11, part 2, for the data $(x, b, c)$, $\partial_b$ or $\partial_c$ is not continuous. Suppose $\partial_c$ is not continuous. The field $G$ lies in (O), so in cell 4. By Theorem 9.11.10, parts 1 and 3, the swapped data $(x, c, b)$ are data of T5-R, and $G$ lies in (O) for them. For the swapped data, $\partial_c$ is the derivation of the first generator. So Corollary 9.13.11, part 1, for the swapped data gives $G \subseteq \operatorname{cl}(b)$, and then $c \in \operatorname{cl}(b)$. This is false. So $\partial_c$ is continuous, and $\partial_b$ is not continuous. Corollary 9.13.11, part 1, for the data $(x, b, c)$ gives $\tau(G) = 1$, $G \subseteq \operatorname{cl}(c)$, and $G \in$ (O1-K) $\cup$ (O1-W, disc), with no swap. M($G$) fails by part 2. If (O1-W, disc) is empty, then $G$ lies in (O1-K). $\square$

So (N1-K), together with the emptiness of (O1-W, disc), controls every henselian presentation of a field of (O) of deficient $p$-degree. Without that emptiness we do not know whether a presentation $G$ as in part 4 lies in (O1-K). This would need that $b$ is Krasner approximable over $L_c$.

The field $F_{ex}$ has the $p$-degree $p^{m+1}$ (Theorem 9.71.9, part 6). So if M($F_{ex}$) fails, then $F_{ex}$ lies in (O) with $\tau = 1$, and part 4 applies to it: each henselian presentation $K_0(b, c)$ of $F_{ex}$ whose data are not bi-closed, named so that $c \notin \operatorname{cl}(b)$, lies in (O1-K) or in (O1-W, disc) for the order $(b, c)$, and fails M.

**Remark 9.69.11 (the deficient part of (O)).**

1. A field of (O) has deficient $p$-degree if and only if, for one of the two orders of its generators, it lies in (O1-K) or in (O1-W, disc). This is Corollary 9.72.5, part 2, in a shorter form.
2. Let CP3' be the statement that M holds on each field of (O1-W, disc). Then CP2' and CP3' together are the statement that M holds on each field of (O) of deficient $p$-degree.
3. The data of each field of (O1-K) $\cup$ (O1-W, disc) are bi-closed if and only if every henselian presentation $K_0(b, c)$ of every field of (O) of deficient $p$-degree has bi-closed data. For (N1-K) alone only the direction "if" is proved: a presentation of a field of (O1-K) whose data are not bi-closed may lie in (O1-W, disc), where (N1-K) says nothing.
4. A field of (O) has full $p$-degree if and only if, for both orders of its generators, it lies in (O2) or in (O1-W, cont). Indeed, by Corollary 9.12.3, parts 1 and 4, the fields of (O) of full $p$-degree are the fields of (O2) and the fields of (O1-W) with both derivations continuous. A field of (O1-W, cont) whose $\partial_2$ is not continuous has deficient $p$-degree. Its data are bi-closed (Theorem 9.12.2, part 3), and after the swap it lies in (O1-K) or in (O1-W, disc). So M on (O) is CP2' and CP3' together with M on the fields of (O) of full $p$-degree.

Status: a remark of this project from the referee report on the o1k research notes, its repairs R7(1) and R7(3). Item 4 states the last claim of R7(3) for both orders: in one fixed order a field of (O1-W, cont) can have deficient $p$-degree.

This statement is not in Lean.

*Proof.* (1) Let $F$ lie in (O) with deficient $p$-degree. By Lemma 9.11.11, part 2, some $\partial_i$ is not continuous. The class (O) does not depend on the order of $t_1$ and $t_2$ (Theorem 9.11.10, part 3). So after a swap, $\partial_1$ is not continuous, and Corollary 9.13.11, part 1, puts $F$ in (O1-K) or in (O1-W, disc). Conversely, $\partial_1$ is not continuous on (O1-K) (Theorem 9.58.6) and on (O1-W, disc) (by definition), so these fields have deficient $p$-degree by Lemma 9.11.11, part 2.

(2) This follows from item 1, since M is a property of the field.

(3) Let the data of each field of (O1-K) $\cup$ (O1-W, disc) be bi-closed. Let $F$ lie in (O) with deficient $p$-degree, so $\tau(F) = 1$ (Corollary 9.12.3, part 4). Let $b, c \in F$ with $F \subseteq h(K_0(b, c))$, and suppose the data $(x, b, c)$ of $G = K_0(b, c)$ are not bi-closed. By Proposition 9.69.10, part 4, $G$ lies in (O1-K) or in (O1-W, disc), with data that are not bi-closed. This is a contradiction. Conversely, a field of (O1-K) $\cup$ (O1-W, disc) has deficient $p$-degree by item 1, and it is a henselian presentation of itself.

(4) If $\partial_2$ is not continuous on a field of (O1-W, cont), then $F \subseteq \operatorname{cl}(t_1)$ by Theorem 9.12.2, part 3, and $F \subseteq \operatorname{cl}(t_2)$ on (O1). Item 1 for the swapped order places it in (O1-K) or in (O1-W, disc). The rest follows from item 1 and Corollary 9.12.3, parts 1 and 4. $\square$

### Part F. Immediate presentations of transcendence degree $m + 1$

The last result looks at $F$ from a base of smaller transcendence degree that does not contain $K_0$. Item 6 of What stays open in Section 9.62 asks about the base $E' = k(x_2, \dots, x_m, t_1, t_2)$ of the field of Theorem 9.58.7.

**Proposition 9.69.12 (immediate presentations of transcendence degree $m + 1$).** Let $m \ge 2$. Assume the data of T5-R, and let (C) fail. Let $E' \subseteq F$ be a field with $k \subseteq E'$ and $\operatorname{trdeg}_kE' = m + 1$, with $F = E'(y)$ and $F/E'$ immediate. For $E' = k(x_2, \dots, x_m, t_1, t_2)$ and $y = x_1$, the extension $F/E'$ is immediate if and only if $\nu(x_1) \in \nu(E'^\times)$.

1. $y$ is not dense over $E'$, that is, $y$ does not lie in the closure of $E'$.
2. If $y$ is a limit of a pseudo Cauchy sequence in $E'$ of transcendental type, then M($F$) holds, and $F$ is not in (O).
3. If $F$ lies in (O), then $y$ is a limit of a pseudo Cauchy sequence in $E'$ of algebraic type that has no limit in $E'$.

Status: a result of this project from the o1k research notes, checked by the referee report on them, with its repair R8: the notes prove the case $m = 2$, and the report extends it to all $m \ge 2$ through Theorem 4.1.3. Part 1 rests on Corollary 9.65.7, so on Theorem 4.1.2, part 1, and on Section 9.10. Part 2 rests on Theorem 4.1.3, a result of this project with a Lean proof of M and without an outside reading; for $m = 2$ Theorem 3.48.7 suffices.

This statement is not in Lean.

*Proof.* The criterion. The field $F$ has the value group $\Gamma$ and the residue field $k$ (Lemma 9.1.2, part 2). The field $E' \supseteq k$ has the residue field $k$. So $F/E'$ is immediate if and only if $\nu(E'^\times) = \Gamma$. For $E' = k(x_2, \dots, x_m, t_1, t_2)$ we have $\nu(x_i) \in \nu(E'^\times)$ for $i \ge 2$, so this holds if and only if $\nu(x_1) \in \nu(E'^\times)$. Also $\operatorname{trdeg}_kE' = m + 1$ and $F = E'(x_1)$.

The trichotomy. Since $\operatorname{trdeg}_kF = m + 2 = \operatorname{trdeg}_kE' + 1$, $y \notin E'$. Since $F/E'$ is immediate, the set $\nu(y - E')$ has no largest element (Lemma 9.2.2, part 1, [Kap42]). So $y$ is a limit of a pseudo Cauchy sequence in $E'$ without a limit in $E'$. Either $y$ lies in the closure of $E'$, or this sequence has transcendental type, or it has algebraic type.

(1) If $y$ lies in the closure of $E'$, then $E'$ is dense in $F = E'(y)$, with $\operatorname{trdeg}_kE' = m + 1$. This contradicts Corollary 9.65.7, part 1, since (C) fails.

(2) The field $E'$ is finitely generated over $k$, as a subfield of the finitely generated field $F$. It has $\operatorname{trdeg}_kE' = m + 1$, the valuation is of rank one, the value group is $\nu(E'^\times) = \Gamma \cong \mathbb{Z}^m$, which is finitely generated of rational rank $m$, and the residue field is $k$. So Theorem 4.1.3 gives M($E'$). For $m = 2$, Theorem 3.48.7 also gives it. By Theorem 3.58.7, M($E'(y)$) = M($F$) holds. If $F$ were in (O), then $(B, \eta) = (E', y)$ would contradict Proposition 9.62.7: $k \subseteq E' \subseteq F$, M($E'$), $y \in F \subseteq F^h$, $F = E'(y) \subseteq h(E'(y))$, and $y$ has transcendental type over $E'$ and is not dense over it.

(3) Fields of (O) satisfy T5-R, and (C) fails for them. So parts 1 and 2 leave only the algebraic type. $\square$

On the field of Theorem 9.58.7, built with (M1) to (M4), $x_1$ is not in the closure of $E' = k(x_2, \dots, x_m, t_1, t_2)$ (Proposition 9.65.9, part 3). More generally, by Corollary 9.65.7, part 1, no field of transcendence degree $m + 1$ is dense in a field of the data of T5-R where (C) fails. So the hypothesis of Proposition 9.62.13, part 3, does not hold where (C) fails. What is left of item 6 of What stays open in Section 9.62 is whether $\nu(x_1) \in \nu(E'^\times)$, and in that case the type of $x_1$ over $E'$. On (O) only the algebraic type remains. The case $\nu(x_1) \notin \nu(E'^\times)$ is open: then $F/E'$ is not immediate, and the trichotomy does not apply.

On $F_{ex}$, (C) fails (Theorem 9.71.9, part 4), and this base gives the oblique step of Remark 9.71.17, item 3. If $\nu(x_1) \in \nu(E'^\times)$ and $x_1$ has transcendental type over $E'$, then M($F_{ex}$) holds. If $F_{ex}$ lies in (O), only the algebraic type remains. Whether $\nu(x_1) \in \nu(E'^\times)$ holds on $F_{ex}$ is open.

### What stays open

1. (N1-K): are the data of each field of (O1-K) bi-closed? This is the weakest of the statements (N1-K), CP2', (N1), (EX-O) and T5-R. CP2' implies (N1-K) (Proposition 9.69.2, part 2). (N1) implies (N1-K), by the definition of (N1) and Theorem 9.58.6, since $\tau = 1$ on (O1-K). (EX-O) implies (N1) (Corollary 9.66.14, part 1). T5-R implies M on (O) (Theorem 9.46.5, part 1), so CP2'. Each of them implies M($F_{ex}$) (Corollary 9.71.11, part 4). So an argument for (N1-K) must prove M($F_{ex}$). It cannot use Krasner approximability, $\tau = 1$, the failure of (C) or of FIN, the density of $A(U)$, the $p$-degree, or the discontinuity of $\partial_1$, because $F_{ex}$ has all of these properties (Remark 9.71.18). (N1) on (O1-K) $\cup$ (O1-W, disc) holds if and only if every henselian presentation of every field of (O) of deficient $p$-degree has bi-closed data (Remark 9.69.11, item 3). For (N1-K) alone only the direction "if" is proved. Supports: a positive answer to Question 3.59.15 at $\tau = 1$ gives (N1-K) on the fields with a henselian presentation with M (Proposition 9.69.6, part 3), and a positive answer to Question 3.45.16 keeps the whole ladder of a field of (O1-K) whose data are not bi-closed inside (O1-K) (Corollary 9.69.9, part 2). For $m = 2$, CP2' and so (N1-K) hold relative to Theorems CP and CJS of Section 9.98 (Corollary 9.98.12, parts 2 and 3). This item is now closed for every $m \ge 2$: Section 9.100 proves CP2', and so (N1-K), with input from the handbook only (Corollary 9.100.17, parts 2 and 3).
2. M for the field $F_{ex}$ of Theorem 9.71.8. This is (N1-K) for $F_{ex}$: since its data are not bi-closed, (N1-K) for it says that it is not in (O1-K), and this is M($F_{ex}$) (Corollary 9.71.11, part 3). The routes are those of Remark 9.71.17: the oblique step at $x_1$ (Proposition 9.69.12), which is closed for every choice (Theorem 9.83.10), with the transverse bases that are not closed (Theorem 9.83.19), the Frobenius ladder and Question 3.45.16 (Theorem 9.69.8), and the tower $F(r_n)$ and Question 3.59.15 (Proposition 9.69.5). This item is now closed: M($F_{ex}$) holds for every $m \ge 2$ (Corollary 9.96.22), so $F_{ex}$ is not in (O1-K). For $m = 2$, Corollary 9.98.12, part 4, gives another proof, relative to Theorems CP and CJS of Section 9.98.
3. (N2-K), which is a part of (N2-disc): M on (O1-K) $\cap$ (O1-bi). Its routes are Question 3.59.15 for a henselian presentation with M (Proposition 9.69.6) and Question 3.45.16 along the Frobenius ladder (Theorem 9.69.8 and Corollary 9.69.9). The route through dense subfields of transcendence degree at most $m + 1$ is empty (Corollary 9.65.7). A presentation $F = E'(y)$ as in Proposition 9.69.12 with $y$ of transcendental type shows that $F$ is not in (O); on a field of $\mathcal K_i$ this gives M($F$), in accordance with Proposition 9.69.2, part 1. It is a way to show that a given field of $\mathcal K_i$ is not in (O1-K), not a route to (N2-K). Section 9.96 gives M on each field of $\mathcal K_i$ with a rational Krasner tower (Theorem 9.96.14 and Proposition 9.96.24), and Remark 9.96.25 reduces CP2' to the existence of such towers, in a relative form. The field of Theorem 9.58.7 has one (Theorem 9.97.2). For $m = 2$, (N2-K) holds relative to Theorems CP and CJS (Corollary 9.98.12, part 3). This item is now closed for every $m \ge 2$: Section 9.100 proves (N2-K) with input from the handbook only (Corollary 9.100.17, part 3).
4. FIN at $k(x, t_1)$ on (O1-K) in general.
5. Whether the field $G$ of Proposition 9.69.10, part 4, lies in (O1-K) without the emptiness of (O1-W, disc).
6. For the field of Theorem 9.58.7, for which M holds (Theorem 9.97.2): whether $F \cap \hat K_0 = K_0$; whether it is cl-rigid; its cell; its oblique data; whether a rung of its ladder leaves (O); whether $\nu(x_1) \in \nu(E'^\times)$ for $E' = k(x_2, \dots, x_m, t_1, t_2)$, and the type of $x_1$ over $E'$.
7. The case $\nu(x_1) \notin \nu(E'^\times)$ in Proposition 9.69.12.
8. CP2 itself (Question 9.11.19). The tree does not need it. For $m = 2$, Section 9.98 gives M on (O1-K) relative to Theorems CP and CJS, but not the emptiness of (O1-K). Section 9.100 gives M on (O1-K) for every $m \ge 2$ (Corollary 9.100.17), and again not the emptiness of (O1-K).

### Exercises

1. Let $L$ be a henselian field of characteristic $p$, and let $a$ be separable algebraic over $L$. Show that $L(a^p) = L(a)$ and $\kappa_L(a^p) = p\kappa_L(a)$. *Hint:* the extension $L(a)/L(a^p)$ is separable and purely inseparable; for the second claim use $\nu(b^p - c^p) = p\nu(b - c)$ and the injectivity of $x \mapsto x^p$.
2. Let $L$ be a complete field with a valuation of rank one, and let $t$ be transcendental over $L$ and Krasner approximable over $L$ by elements $a_n$. Show that the degrees $[L(a_n) : L]$ are not bounded. *Hint:* for $\nu(t - a_{n'}) \ge \nu(t - a_n)$ apply Theorem 4.2.9 over the henselian field $L(a_{n'})$; a bounded increasing chain of finite extensions becomes constant, and a finite extension of $L$ is complete.
3. Let $r$ be algebraic over $K_0(t_2)$ with $t_2 \in K_0(r)$. Show that $\operatorname{cl}(r) = \operatorname{cl}(t_2)$, and that $L_r = L_{t_2}(r)$. *Hint:* $K_0(r)^{ac} = K_0(t_2)^{ac}$; a finite extension of a complete field of rank one is complete.
4. Do the swap step in the proof of Proposition 9.69.10, part 4, in detail. Let $G \in$ (O) with $c \notin \operatorname{cl}(b)$, and suppose $\partial_c$ is not continuous. Derive $c \in \operatorname{cl}(b)$. *Hint:* Theorem 9.11.10, parts 1 and 3, and Corollary 9.13.11, part 1, for the data $(x, c, b)$.
5. Let $K$ be a field, and let $t_1, t_2$ be algebraically independent over $K$. Show that $K$ is algebraically closed in $K(t_1, t_2)$. Deduce $F \cap K_0^{ac} = K_0$ for the data of Target T5. *Hint:* first do one variable, where an element of $K(t) \setminus K$ is transcendental over $K$ by the degree of its numerator and denominator.
6. Let $F \in \mathcal K_i$ and $j \ge 1$. Show directly that $\operatorname{cl}(t_1^{p^j}) = \operatorname{cl}(t_1)$, and use it to show that the data of $P^{(j)}$ are bi-closed if and only if those of $F$ are. *Hint:* Theorem 9.69.8, part 2, gives $\hat P^{(j)} = \hat F$, and $\operatorname{cl}(t_1)$ is closed.

### What this section does not prove

1. It does not prove CP2, CP2', (N1-K) or (N2-K). Section 9.98 proves CP2', (N1-K) and (N2-K) for $m = 2$, relative to Theorems CP and CJS. Section 9.100 proves CP2', (N1-K) and (N2-K) for every $m \ge 2$, with input from the handbook only.
2. It gives no field of (O1-K). In particular it does not decide M for $F_{ex}$.
3. It gives no field of $\mathcal K_i$ in cell 4. Section 9.79 gives one: $F_{ex}$ lies in $\mathcal K_i$ (Theorem 9.71.10 and Theorem 9.71.9, part 4) and in cell 4 (Corollary 9.79.3).
4. It does not prove that the induction along the tower $F(r_n)$ is a dead route. The remark after Proposition 9.69.5 is a heuristic.
5. No statement of this section is in Lean.

### The next step

The proved part is this. The tree of Target T5 needs on (O1-K) only CP2', which is M on the whole Krasner class $\mathcal K_i$ (Proposition 9.69.2). CP2' splits into (N1-K) and (N2-K), and (N2-K) is a part of (N2-disc). On the fields of (O) of deficient $p$-degree, which are the fields of (O1-K) and (O1-W, disc) up to the order, (N1) controls every henselian presentation (Proposition 9.69.10 and Remark 9.69.11). The Frobenius ladder stays in $\mathcal K_i$ (Theorem 9.69.8), and the routes to M on (O1-K) are Questions 3.45.16 and 3.59.15.

So the next step is (N1-K), and its first test is M($F_{ex}$). The most concrete open checks are the value $\nu(x_1)$ over $k(x_2, \dots, x_m, t_1, t_2)$ on $F_{ex}$ and the type of $x_1$ over this field (Proposition 9.69.12). For (N2-K) the test field is the field of Theorem 9.58.7, and its first test is $F \cap \hat K_0 = K_0$ (Proposition 9.69.7, part 5). For $m = 2$, CP2', (N1-K) and (N2-K) now hold relative to Theorems CP and CJS (Section 9.98), so for $m = 2$ the open questions here are a proof without these theorems, and CP2. Section 9.100 now proves CP2', (N1-K) and (N2-K) for every $m \ge 2$ without these theorems (Corollary 9.100.17), so the open question of this section on (O1-K) is CP2.

### Status

- Definition 9.69.1, Propositions 9.69.2 to 9.69.7 and 9.69.10, Theorem 9.69.8, Corollary 9.69.9 and Proposition 9.69.12 come from the o1k research notes. A referee report checked the notes. It found Propositions 9.69.2, 9.69.3, 9.69.5 and 9.69.7, Theorem 9.69.8 and Corollary 9.69.9 correct, and Propositions 9.69.4, 9.69.6, 9.69.10 and 9.69.12 correct with repairs. Remark 9.69.11 comes from the report.
- The section uses the repairs R1 to R8 of the report. R1: the citation of the Setting of Section 9.62, and the remark after Proposition 9.69.2. R2: Theorem 9.61.3, part 1, and the order of the generators in the Krasner limit fields. R3: Proposition 9.69.4, parts 3 and 4, and the sentence after it. R4: Proposition 9.69.6. R5(1): Proposition 9.69.7, part 5. R6: the citation of Remark 9.62.2 in Theorem 9.69.8. R7: Proposition 9.69.10, part 4, Remark 9.69.11, and item 1 of What stays open. R8: Proposition 9.69.12 for all $m \ge 2$, the text after it, and item 3 of What stays open. The repair R10(1) marks the tower $F(r_n)$ as a heuristic. The repair R9 and the rest of R10 concern notes outside the handbook.
- The section uses the referee report on the fex research notes for the field $F_{ex}$: its place among the examples of $\mathcal K_i$, the replacement of the heuristic on a Krasner limit field that is not bi-closed, and items 1 and 2 of What stays open.
- Left out, with the reason. The claim of the notes that the transfer of M or FIN from finite extensions of $L_{t_2}$ "fails on all of $\mathcal K_i$" is replaced by the statement of Proposition 9.69.4 (repair R3(c)). The sentence of the notes that the case of general $m$ fails at part 2 of Proposition 9.69.12 is wrong, and it is left out (repair R8(2)). The remark of the notes that oblique data are the only data left unexcluded by the remark after Theorem 9.62.10 is loose, and it is left out (repair R5(2)). The claim of the notes that (N1-K) is equivalent to its henselian form is not proved, and Remark 9.69.11, item 3, replaces it (repair R7(1)). The heuristic of the notes on a Krasner limit field that is not bi-closed is replaced by the field $F_{ex}$. The bound $\partial_c$ "continuous or not" of the report is sharpened to "continuous" in Proposition 9.69.10, part 4, as in Corollary 9.72.14, part 1. The last claim of the repair R7(3) is stated for both orders in Remark 9.69.11, item 4. The list of errors of the notes and their changes to the proof tree concern notes outside the handbook.
- Section 9.72 has the ladder on (O) (Proposition 9.72.13) and the test for a negative answer on all deficient fields of (O) that are not bi-closed (Corollary 9.72.14). Section 9.66 has the mechanism of Proposition 9.69.6, part 3, on (O1) (Corollary 9.66.15). This section adds the forms on $\mathcal K_i$ and on (O1-K).
- Pointers added to earlier sections: the Status of Question 9.11.19; What stays open, items 1 and 4, of Section 9.58; What stays open, item 6, of Section 9.62.
- Pointer added later: Section 9.98 proves M on $\mathcal K_i$ and on its mirror class for $m = 2$, relative to Theorems CP and CJS (Theorem 9.98.11 and Corollary 9.98.12). This gives CP2', (N1-K) and (N2-K) for $m = 2$, and items 1, 2, 3 and 8 of What stays open have notes on it.
- Pointer added later: Section 9.100 proves M on $\mathcal K_i$ and CP2', (N1-K) and (N2-K) for every $m \ge 2$, with input from the handbook only (Corollary 9.100.17). The note at the end of Part A, items 1, 3 and 8 of What stays open, item 1 of What this section does not prove, and The next step point to it.
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea. The tree of Target T5 asks for M on (O1-K), not for its emptiness, and M on (O1-K) is M on all fields of the data of T5-R with a Krasner approximable and transcendental first generator. The class of these fields is closed under the operations that the handbook can do without leaving the henselization: finite extensions inside $F^h$ that keep the shape of the second generator, and Frobenius powers of the first generator. M splits into bi-closedness and M on the bi-closed fields. The field $F_{ex}$ of Section 9.71 shows that bi-closedness is a real condition on this class.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: through Lemma 9.2.2, part 1, and the types of pseudo Cauchy sequences, in Proposition 9.69.12.
