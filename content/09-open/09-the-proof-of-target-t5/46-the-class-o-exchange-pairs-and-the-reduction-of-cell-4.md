---
title: "The class (O), exchange pairs and the reduction of cell 4"
nodes: []
sources: [Ax70, KT18]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The class (O), exchange pairs and the reduction of cell 4

The open part of Target T5-R is cell 4, and two reductions of it exist side by side. The first one is the reduction of this handbook: M holds on each field of cell 4 outside the class (O) of Definition 9.10.15 (Theorem 9.10.16, part 1). The second one is the reduction of the Lean plan: T5-R follows from the statement (SLE$_w$) of Section 9.5, which asks for an exchange pair (Definition 9.4.19 and Corollary 9.5.26). This section compares the two reductions, and it states exactly what each of them leaves open.

We prove four main facts. First, an exchange pair gives condition (C) or a datum of Theorem 9.4.6 (Proposition 9.46.1). So no field of (O) has an exchange pair, and (SLE$_w$) implies that (O) is empty (Corollary 9.46.2). Second, a field of (O) with the property M lies in $\operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$ (Corollary 9.46.3). This is a short consequence of Corollary 9.11.9, and Remark 9.19.1 is its case $\tau(F) = 2$. So on the part of (O) outside $\operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$, M fails for each field, and the open question there is whether this part is empty (Corollary 9.46.4). Third, the case of algebraic type of T5-R is equivalent to three statements: (O2) is empty, each field of (O) with $\tau(F) = 1$ lies in $\operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$, and M holds on the fields of (O) in $\operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$ (Theorem 9.46.5). Fourth, on (O) no move tower of Section 9.5 ends at a marked state from which the present results read an exchange pair (Proposition 9.46.6 and Corollary 9.46.7).

Two smaller results complete the picture. The members of regime (A) of Theorem 9.44.6 satisfy (C) and M, and they lie in $\operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$, so they are not in (O) (Example 9.46.8). In the data of T5-R, $\lambda_1 = \infty$ forces the transcendental type of $t_2$ over $E$ (Proposition 9.46.9). This solves Exercise 1 of Section 9.3.

The section has four parts. Part A shows that an exchange pair excludes (O). Part B studies the property M on (O) and proves the reduction. Part C treats the move towers on (O). Part D treats the members of Theorem 9.44.6 and cell 1. The section refers to earlier sections only by number.

### Setting

We use the Setting of Sections 9.8, 9.10 and 9.11. We assume the data of Target T5 of Definition 9.1.1: $K_0 = k(x)$ with $x = (x_1, \dots, x_m)$, $E = K_0(t_1)$, $F = E(t_2) = k(x, t_1, t_2)$, $\lambda_1 = \sup\nu(t_1 - K_0)$ and $\lambda_2 = \sup\nu(t_2 - E)$. Closures and henselizations are taken in $\hat F$. A complete field of rank one is henselian (Theorem 4.2.11, part 1), so $F^h \subseteq \hat F$. The data of T5-R are the data of Target T5 with $\lambda_2 < \infty$ (Definition 9.1.4). We fix a big field $\mathbb{M}$ that contains $\hat F$, and we use the closures $\operatorname{cl}(S)$, the fields $L_u$ and the invariant $\tau(F)$ of Definition 9.8.1.

Good elements. Let $L$ be a subfield of $\mathbb{M}$, and let $y \in \mathbb{M}$ be transcendental over $L$. The element $y$ is *dense* over $L$ if it lies in the closure of $L$, that is, if $\operatorname{dist}(y, L) = \infty$. It is *good* over $L$ if it is dense or of transcendental type over $L$ (Section 9.4).

The cells. The cells 1 to 4 are those of Section 9.1. A field of cell 4 is in Setting S in the main case, and it has no good pair $(u, v)$ in $F$ with $F = k(x, u, v)$. Cell 4 needs $m \ge 2$ and $\lambda_1 < \infty$. If the type of $t_2$ over $E$ is algebraic, then $F$ lies in exactly one of the cells 3 and 4, or in cell 1 (Proposition 9.20.5, part 4).

Condition (C) and the data of Theorem 9.4.6. Condition (C) *holds at* $V$ if $V \in \hat F$, $K_0(V)/K_0$ is immediate and $F$ lies in the closure of $K_0(V)$. Then M($F$) holds (Theorem 3.57.5 and Corollary 3.57.6). A *datum of Theorem 9.4.6* is a pair $(B, \eta)$ with $k \subseteq B \subseteq F$, $\eta \in F^h$, $F \subseteq h(B(\eta))$, M($B(\eta)$) and $\operatorname{dist}(\eta, B^{ac}) < \infty$. Then M($F$) holds (Theorem 9.4.6). A field $F$ of the data of T5-R lies in the class (O) if it lies in cell 4, (C) fails at each $V$, and $F$ has no datum of Theorem 9.4.6 (Definition 9.10.15). The class (O2) is the set of the fields of (O) with $\tau(F) = 2$ (Theorem 9.11.17). The class (O1) is the set of the fields of (O) with $\tau(F) = 1$ and $F \subseteq \operatorname{cl}(t_2)$. It is the union of (O1-K) and (O1-W) (Theorem 9.11.17), and (O1-W) is the union of (O1-W, disc), where $\partial_1$ is not continuous, and (O1-W, cont) (Section 9.13).

Exchange pairs. An exchange pair is a pair $(u, v)$ with $u \in F$ and $v \in F^h$ that satisfies conditions 1 to 4 of Definition 9.4.19. The statement (SLE$_w$) *holds for* $F$ if the following is true: if $\lambda_1 < \infty$ and $t_2$ is of algebraic type over $E$, then $F$ has an exchange pair (Section 9.5, before Corollary 9.5.26).

We use these new words.

- The *case of algebraic type of T5-R* is the statement: M($F$) holds for each field of the data of T5-R in which $t_2$ is of algebraic type over $E$. In Lean it is `Singularity.PropertyMSecondLevelAlgebraic` (Remark 9.1.7).
- The data are *bi-closed* if $F \subseteq \operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$. By Lemma 9.8.2, part 1, this holds if and only if $\operatorname{cl}(t_1) = \operatorname{cl}(t_2)$ and $F \subseteq \operatorname{cl}(t_1)$ (Exercise 4). The condition does not change under the swap of $t_1$ and $t_2$ of Theorem 9.11.10. If the data are bi-closed, then $\tau(F) \le 1$ (Definition 9.8.1), so $\tau(F) = 1$ by Proposition 9.8.6.
- (O1-bi) is the set of the fields of (O) whose data are bi-closed. By the last item, it lies in the part of (O) with $\tau(F) = 1$.
- (N1) is the statement: the data of each field of (O) with $\tau(F) = 1$ are bi-closed.
- (N2) is the statement: M($F$) holds for each field $F$ of (O1-bi).
- (WSLE) is the statement: for each field of the data of T5-R with $\lambda_1 < \infty$ and $t_2$ of algebraic type over $E$, condition (C) holds at some $V$, or $F$ has a datum of Theorem 9.4.6. We say that (WSLE) *holds at* $F$ if this is true for $F$.

Marked states. We use the marked states, the moves and the move towers of Definition 9.5.61. We put $V_0 = k(x, t_2)$. A start is a marked state $(E, V_0; u_0, v_0)$ with $u_0 = t_1 - d_1$ and $v_0 = t_2 - d_2$ for some $d_1, d_2 \in K_0$.

We use these results of other sections by number: Lemma 3.58.4, Theorems 3.47.2 and 3.58.7, Lemma 9.2.2, Lemma 9.4.20, Corollaries 9.4.21 and 9.4.23, Lemma 9.6.1, Lemma 9.8.2, Proposition 9.8.6, Theorem 9.10.9, Theorem 9.10.16, Lemma 9.11.8, Corollary 9.11.9, Theorem 9.11.10, Remark 9.19.1 and Proposition 9.5.63.

### Part A. Exchange pairs and the class (O)

Corollary 9.4.23 shows that an exchange pair gives M($F$). Its proof goes through the field $k(x, u, v)$, and this field need not lie in $F$. We ask a sharper question. Does an exchange pair give one of the two tools of Theorem 9.10.16, part 1, that is, condition (C) or a datum of Theorem 9.4.6? The answer is yes. The key is a step on one good element over a rational function field $K_0(w)$. We call it Step A, and Part C uses it again.

**Proposition 9.46.1 (an exchange pair excludes (O)).** Assume the data of Target T5.

1. (Step A.) Let $w \in F^h$ be transcendental over $K_0$, put $B = K_0(w)$, and let $y \in F^h$ with $F \subseteq h(B(y))$. Then $y$ is transcendental over $B$, and $B(y)/B$ is immediate. Assume that $y$ is good over $B$. If $y$ is dense over $B$, then (C) holds at $w$. If $y$ is not dense over $B$, then $\operatorname{dist}(y, B^{ac}) < \infty$ and M($B(y)$) holds. In the second case, if also $w \in F$, then $(B, y)$ is a datum of Theorem 9.4.6.
2. Let $(u, v)$ be an exchange pair. If $v \notin F$, then $(k(x, u), v)$ is a datum of Theorem 9.4.6. If $v \in F$ and the pair is of case (a), then (C) holds at $u$, or $(k(x, u), v)$ is a datum of Theorem 9.4.6. If $v \in F$ and the pair is of case (b), then (C) holds at $v$, or $(k(x, v), u - v)$ is a datum of Theorem 9.4.6.
3. No field of (O) has an exchange pair.

Status: a result of this project from the research notes on boxes G8 and A3, checked by the referee report on them. The proof of part 2 for $v \notin F$ is the short proof through Corollary 9.4.21 that the report recommends. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The extension $F^h/F$ is immediate (fact (a) of Section 3.45), and $F/K_0$ is immediate (Lemma 9.1.2, part 2). So each field between $K_0$ and $F^h$ is immediate over $K_0$, and $B(y)/B$ is immediate. The field $F$ has the transcendence degree $m + 2$ over $k$ (Lemma 9.1.2, part 3). The field $h(B(y))$ is algebraic over $B(y)$ and contains $F$, so $\operatorname{trdeg}_kB(y) = m + 2$. Since $w$ is transcendental over $K_0$, $\operatorname{trdeg}_kB = m + 1$, and $y$ is transcendental over $B$. In particular $y \notin B$, so the set $\nu(y - B)$ has no largest element (Lemma 9.2.2, part 1), and the approximation type of $y$ over $B$ is transcendental or algebraic (Definition 3.58.2).

Let $y$ be dense over $B$. Then $y$ lies in the closure of $B = K_0(w)$, which is $L_w$ (Definition 9.8.1). The field $L_w$ is complete of rank one, hence henselian (Theorem 4.2.11, part 1). It contains $B(y)$, so it contains $h(B(y)) \supseteq F$. We have $w \in F^h \subseteq \hat F$, and $K_0(w)/K_0$ is immediate. So (C) holds at $w$.

Let $y$ be good and not dense over $B$. Then $\lambda = \operatorname{dist}(y, B) < \infty$, and the approximation type of $y$ over $B$ is transcendental. Lemma 9.6.1, part 1, with $\Omega' = \mathbb{M}$ and $L = B$, gives $\nu(y - a) < \lambda$ for each $a \in \mathbb{M}$ algebraic over $B$. So $\operatorname{dist}(y, B^{ac}) \le \lambda < \infty$. The field $B$ is in Setting RF, as in Step 3 of the proof of Corollary 9.4.21: $w$ is transcendental over $K_0$, and $B/K_0$ is immediate. So M($B$) holds by Theorem 3.47.2, part 3. By Lemma 3.58.4, part 2, $y$ is a limit of a pCs in $B$ of transcendental type. The field $B(y)$ is a valued function field over $k$ of rank one, so Theorem 3.58.7, with $B(y)$ in the place of $F$ and $B$ in the place of $E$, gives M($B(y)$). If $w \in F$, then $k \subseteq B \subseteq F$, $y \in F^h$ and $F \subseteq h(B(y))$, so $(B, y)$ is a datum of Theorem 9.4.6.

(2) Put $K = k(x, u, v)$. By Lemma 9.4.20, parts 2 and 3, the elements $u$ and $v$ are transcendental over $K_0$, $u - v$ is transcendental over $k(x, v)$, and $K = k(x, u)(v) = k(x, v)(u - v)$. Let $v \notin F$. Corollary 9.4.21 gives M($K$), that is, M($k(x, u)(v)$). We have $k \subseteq k(x, u) \subseteq F$, because $u \in F$, and $v \in F^h$. Condition 2 of Definition 9.4.19 gives $F \subseteq h(k(x, u)(v))$, and condition 4 gives $\operatorname{dist}(v, k(x, u)^{ac}) < \infty$. So $(k(x, u), v)$ is a datum of Theorem 9.4.6. Let $v \in F$ and let the pair be of case (a). Then $v$ is good over $k(x, u) = K_0(u)$, and part 1 with $w = u \in F$ and $y = v$ gives the claim. Let $v \in F$ and let the pair be of case (b). Then $u - v \in F$ is good over $k(x, v) = K_0(v)$, and $F \subseteq h(K) = h(K_0(v)(u - v))$. Part 1 with $w = v \in F$ and $y = u - v$ gives the claim.

(3) Let $F$ lie in (O). Then (C) fails, and $F$ has no datum of Theorem 9.4.6 (conditions 2 and 3 of Definition 9.10.15). By part 2, $F$ has no exchange pair. $\square$

For $v \in F$ part 2 is case 4 of Theorem 9.7.2, and its proof is the argument for case 4 in the proof of Theorem 9.10.16, part 2. For $v \notin F$ part 1 is not needed, because Corollary 9.4.21 already gives M of the exchange field.

**Corollary 9.46.2 ((SLE$_w$) and the class (O)).**

1. Let $F$ be a field of the data of T5-R for which (SLE$_w$) holds. Then $F$ is not in (O). So if (SLE$_w$) holds for each field of the data of Target T5, then (O) is empty.
2. The class (O) is empty if and only if (WSLE) holds.
3. Let $F$ lie in cell 4 with $\tau(F) = 2$. Then the following are equivalent: (i) $F$ is not in (O); (ii) (WSLE) holds at $F$; (iii) M($F$) holds. An exchange pair for $F$ implies (i), (ii) and (iii). We do not know whether (iii), or equivalently (ii), implies that $F$ has an exchange pair.
4. Corollary 9.5.26 factors through the class (O): (SLE$_w$) for each field of the data of Target T5 gives that (O) is empty, and this gives T5-R.

Status: a result of this project from the research notes on boxes G8 and A3, checked by the referee report on them. Part 2 includes the line on cell 3 that the report adds, and part 3 names both unknown converse arrows, as the report asks. The class (O) has no definition in Lean, so part 1 is a statement on paper only. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Let $F$ lie in (O). Then $F$ lies in cell 4, so $\lambda_1 < \infty$ and $t_2$ is of algebraic type over $E$ (Section 9.1). Since (SLE$_w$) holds for $F$, the field $F$ has an exchange pair. This contradicts Proposition 9.46.1, part 3.

(2) Let (WSLE) hold, and let $F$ lie in (O). Then $\lambda_1 < \infty$ and $t_2$ is of algebraic type over $E$, so (WSLE) gives (C) or a datum of Theorem 9.4.6. This contradicts conditions 2 and 3 of Definition 9.10.15. So (O) is empty. Conversely, let (O) be empty, and let $F$ be a field of the data of T5-R with $\lambda_1 < \infty$ and $t_2$ of algebraic type over $E$. By Proposition 9.20.5, part 4, $F$ lies in cell 3 or in cell 4. Let $F$ lie in cell 4. Then condition 1 of Definition 9.10.15 holds and $F$ is not in (O), so (C) holds or $F$ has a datum of Theorem 9.4.6. Let $F$ lie in cell 3, with a good pair $(u, v)$ in $F$ and $F = k(x, u, v)$. Then $(u, v)$ is an exchange pair of case (a): $u \in F$ and $v \in F \subseteq F^h$, $v$ is transcendental and good over $k(x, u)$ (Section 9.1), $F \subseteq h(k(x, u, v))$, and condition 4 is empty because $v \in F$. Proposition 9.46.1, part 2, gives (C) or a datum of Theorem 9.4.6.

(3) The field $F$ lies in cell 4, so condition 1 of Definition 9.10.15 holds. So (i) holds if and only if (C) holds or $F$ has a datum of Theorem 9.4.6. Since $\lambda_1 < \infty$ and the type is algebraic, this is (ii). By Theorem 9.10.16, part 1, (i) gives (iii). By Remark 9.19.1, (iii) gives (i). An exchange pair gives (C) or a datum by Proposition 9.46.1, part 2, so it gives (ii). For $\tau(F) = 2$ condition (C) always fails (Proposition 9.8.8, part 2), so (ii) says that $F$ has a datum of Theorem 9.4.6.

(4) By part 1, (O) is empty. Cells 1, 2 and 3 have M by Theorem 9.7.2, cases 1 to 3. Cell 4 has M by Theorem 9.10.16, part 1, because (O) is empty. So T5-R holds. $\square$

In words: (SLE$_w$) implies that (O) is empty. Part 2 shows that the emptiness of (O) is the weaker statement (WSLE), which asks for (C) or a datum of Theorem 9.4.6 in place of an exchange pair. We do not know whether (WSLE) implies (SLE$_w$). The Lean statement of the plan is stronger than what the reduction of this handbook needs.

### Part B. The property M on the class (O)

Remark 9.19.1 shows that on cell 4 with $\tau(F) = 2$ the class (O) is exactly the set of the fields where M fails. Its proof uses $\tau(F) = 2$ only to get $F \not\subseteq \operatorname{cl}(t_1)$. Corollary 9.11.9 contains the general form of this argument, and it gives the next corollary at once. The corollary is the case $\tau(F) = 1$ of Remark 9.19.1.

**Corollary 9.46.3 (M on (O) forces the data to be bi-closed).** Let $F$ lie in (O), and let M($F$) hold. Let $s, \eta \in F$ with $F = k(x, s, \eta)$. Then $F \subseteq \operatorname{cl}(s) \cap \operatorname{cl}(\eta)$ and $\operatorname{cl}(s) = \operatorname{cl}(\eta) = \operatorname{cl}(F)$. In particular the data are bi-closed, and $\tau(F) = 1$.

Status: a result of this project from the research notes on box A3, checked by the referee report on them. As the report asks, it is stated as a corollary of Corollary 9.11.9. Remark 9.19.1 is its case $\tau(F) = 2$. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* Put $B = k(x, s)$. Then $k \subseteq B \subseteq F$, $\eta \in F \subseteq F^h$, $F = B(\eta) \subseteq h(B(\eta))$, and M($B(\eta)$) is M($F$). Corollary 9.11.9, part 1, gives $F \subseteq \operatorname{cl}(B)$. The field $K_0(B)$ is $K_0(s)$, so $\operatorname{cl}(B) = \operatorname{cl}(s)$, and $F \subseteq \operatorname{cl}(s)$. The same argument with $B = k(x, \eta)$ and $F = B(s)$ gives $F \subseteq \operatorname{cl}(\eta)$. Since $s \in F$ and $F \subseteq \operatorname{cl}(s)$, Lemma 9.8.2, part 1, gives $\operatorname{cl}(F) = \operatorname{cl}(\{s\} \cup F) = \operatorname{cl}(s)$. In the same way $\operatorname{cl}(F) = \operatorname{cl}(\eta)$. With $(s, \eta) = (t_1, t_2)$ the data are bi-closed. Then $\tau(F) \le 1$ by Definition 9.8.1, and $\tau(F) \ge 1$ by Theorem 9.10.16, part 3. $\square$

For $\tau(F) = 2$ the corollary says that no field of (O) has M. This is Remark 9.19.1. Corollary 9.11.9, part 2, with $B = E$ gives it also directly: there $\operatorname{trdeg}(K_0(E)/K_0) = 1$, and part 2 asks the value $2$.

**Corollary 9.46.4 (where M fails in cell 4).** Let $F$ lie in cell 4.

1. If M($F$) fails, then $F$ lies in (O).
2. If $F$ lies in (O) and the data are not bi-closed, then M($F$) fails. This holds for each field of (O2) and for each field of (O1) with $F \not\subseteq \operatorname{cl}(t_1)$.
3. Let $F$ lie in exactly one of the fields $\operatorname{cl}(t_1)$ and $\operatorname{cl}(t_2)$. Then $\tau(F) = 1$, and $F$ lies in (O) if and only if M($F$) fails.

Status: a result of this project from the research notes on box A3, checked by the referee report on them. Part 3 omits the hypothesis $\tau(F) = 1$ of the notes, which the report shows to be redundant. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) This is the contrapositive of Theorem 9.10.16, part 1.

(2) The first claim is the contrapositive of Corollary 9.46.3. A field of (O2) has $\tau(F) = 2$, and bi-closed data have $\tau(F) = 1$, so its data are not bi-closed. A field of (O1) with $F \not\subseteq \operatorname{cl}(t_1)$ is not bi-closed by definition.

(3) The field $F$ lies in some $\operatorname{cl}(t_i)$, so $\tau(F) \le 1$ (Definition 9.8.1), and $\tau(F) \ge 1$ by Proposition 9.8.6. The data are not bi-closed. So part 2 gives that M fails on (O), and part 1 gives the converse. $\square$

So on the part of (O) whose data are not bi-closed, the question "does M hold?" has the answer no for each field. There the real question is whether this part is empty. The argument of Remark 9.19.1 is available on this part with no use of $\tau(F) = 2$. Let $F \not\subseteq \operatorname{cl}(t_1)$, and let M($F$) hold. Lemma 9.11.8 with $B = E$ and $\eta = t_2$ gives $\operatorname{dist}(t_2, E^{ac}) < \infty$, so $(E, t_2)$ is a datum of Theorem 9.4.6, and $F$ is not in (O). If $F \not\subseteq \operatorname{cl}(t_2)$, the same holds with $B = k(x, t_2)$ and $\eta = t_1$.

On (O1-bi) the finiteness FIN of Question 9.7.4 has a form on both sides. Let $F$ lie in (O1-bi). Then $t_1 \in \operatorname{cl}(t_2)$ and $t_2 \in \operatorname{cl}(t_1)$. So Theorem 9.17.16, part 3, applies at $U = k(x, t_2)$, and after the swap of Theorem 9.11.10, which keeps the data of T5-R and the class (O), it applies at $k(x, t_1)$ too. These two statements hold relative to [Ax70, p. 417], as Theorem 9.17.16 does.

We now collect the reduction. The case of algebraic type of T5-R is the open half of T5-R, because Theorem 9.3.3 proves the case of transcendental type.

**Theorem 9.46.5 (the reduction of the case of algebraic type of T5-R).**

1. T5-R holds if and only if the case of algebraic type of T5-R holds, and this holds if and only if M holds on each field of (O).
2. M holds on each field of (O) if and only if (O2) is empty, (N1) holds and (N2) holds.
3. If (SLE$_w$) holds for each field of the data of Target T5, then (O) is empty. The class (O) is empty if and only if (WSLE) holds. If (O) is empty, then the case of algebraic type of T5-R holds. If the case of algebraic type of T5-R holds, then (O) is equal to (O1-bi), and M holds on each of its fields.
4. Assume that FIN holds at $k(x, t_2)$ for each data of T5-R whose field lies in (O1). Then (O1-K) is empty, and no field of (O1-W, disc) has $\delta(F) = 1$, where $\delta(F)$ is the deficit of Definition 9.78.1. So under this hypothesis (N1) is equivalent to the statement (N1'): no field of (O1-W, cont) has $F \not\subseteq \operatorname{cl}(t_1)$. Whether (O1-W, disc) is empty under this hypothesis is open. Its fields with $\delta(F) = 2$ have bi-closed data (Proposition 9.101.9, part 1).

Status: a result of this project from the research notes on boxes G8 and A3, checked by the referee report on them, in the combined form of that report. The proof has not had an outside reading. Part 4 needs no outside input. Its old form also said that (O1-W, disc) is empty under the hypothesis, relative to [KT18, Lemma 2.4], and it gave the equivalence relative to [KT18, Lemma 2.4] too. The emptiness holds on the fields of (O1-W, disc) with $\delta = 1$, so on the class Q3 of Section 9.101 (Corollary 9.103.16, part 1). On the bi-closed part with $\delta = 2$ it is open, because Section 9.104 refutes the direction of [KT18, Lemma 2.4(b)] that the old proof used. Corollary 9.55.6 shows that the equivalence of part 4 needs FIN at $k(x, t_2)$ only on the fields of (O1) whose data are not bi-closed. Section 9.93 proves (N1') with no hypothesis (Corollary 9.93.9, part 5). So under the hypothesis of part 4, (N1) holds (Corollary 9.93.11, part 3).

This statement is not in Lean.

*Proof.* (1) Theorem 9.3.3 gives M($F$) for each field of the data of T5-R in which the type of $t_2$ over $E$ is transcendental. So T5-R is equivalent to its case of algebraic type. Let $F$ be a field of the data of T5-R with $t_2$ of algebraic type over $E$. If $\lambda_1 = \infty$, then M($F$) holds by Proposition 9.2.1, part 4. By Proposition 9.46.9 below this case does not occur. If $\lambda_1 < \infty$, then $F$ lies in cell 3 or in cell 4 (Proposition 9.20.5, part 4). In cell 3 M($F$) holds by Corollary 3.59.11. In cell 4 outside (O) it holds by Theorem 9.10.16, part 1. Each field of (O) lies in cell 4, where the type is algebraic. So the case of algebraic type holds if and only if M holds on (O).

(2) Let M hold on (O), and let $F$ lie in (O). By Corollary 9.46.3 the data of $F$ are bi-closed and $\tau(F) = 1$. So no field of (O) has $\tau(F) = 2$, and (O2) is empty. Each field of (O) with $\tau(F) = 1$ has bi-closed data, which is (N1). (N2) is a special case of the hypothesis. Conversely, let (O2) be empty and let (N1) and (N2) hold. Let $F$ lie in (O). By Theorem 9.10.16, part 3, $\tau(F) \in \{1, 2\}$. Since (O2) is empty, $\tau(F) = 1$. By (N1) the field $F$ lies in (O1-bi), and by (N2) M($F$) holds.

(3) The first two claims are Corollary 9.46.2, parts 1 and 2. If (O) is empty, then M holds on (O), and part 1 gives the case of algebraic type. If the case of algebraic type holds, then M holds on (O) by part 1, and Corollary 9.46.3 puts each field of (O) in (O1-bi).

(4) Corollary 9.16.4, part 1, shows that FIN fails at $k(x, t_2)$ on (O1-K), with no outside input. So under the hypothesis (O1-K) is empty. Corollary 9.103.16, part 1, shows that FIN fails at $k(x, t_2)$ on each field of (O1-W, disc) with $\delta(F) = 1$, with no outside input. So under the hypothesis no field of (O1-W, disc) has $\delta(F) = 1$. Now let $F$ lie in (O) with $\tau(F) = 1$ and data that are not bi-closed. By Theorem 9.11.10, parts 3 and 5, after a swap if needed, the data are data of a field of (O) with $F \subseteq \operatorname{cl}(t_2)$, and they are still not bi-closed. So $F$ lies in (O1) with $F \not\subseteq \operatorname{cl}(t_1)$, and $\delta(F) = 1$ by Remark 9.103.12. Under the hypothesis $F$ is not in (O1-K) and not in (O1-W, disc), so $F$ lies in (O1-W, cont). So (N1) fails if and only if (N1') fails. $\square$

The chain of part 3 reads
$$(\mathrm{SLE}_w) \implies \text{(O) is empty} \iff (\mathrm{WSLE}) \implies \text{the case of algebraic type of T5-R}.$$
The gap between the last two statements is exactly the possible fields of (O1-bi) with M. We know no such field. Section 9.79 gives a field of cell 4, the field $F_{ex}$ of Section 9.71 (Corollary 9.79.3), but we do not know whether it lies in (O). On (O1-bi) neither (C) at the coordinates $x$ nor Theorem 9.4.6 can give M, because a field of (O) has neither of them by definition, and Theorem 9.10.9 does not apply, because it gives (C) at the coordinates $x$. An exchange pair does not exist there either (Proposition 9.46.1, part 3). On the part of (O1-bi) where both derivations are continuous, no finite chain of the tools of Proposition 9.62.6 gives M (Theorem 9.62.12), and this stays true with a positive answer to Question 3.45.16 as an extra tool (Section 9.72). Where a derivation is not continuous, M($P_i$) and a positive answer to Question 3.45.16 give M($F$) (Proposition 9.62.11), so there the question is a live route. The other two routes there are empty: a field of (O) has no dense subfield of transcendence degree at most $m + 1$, so the completion principle of Theorem 9.62.10 has no base, and (C) fails for all coordinates (Corollary 9.65.7 and Theorem 9.65.3). Both claims rest on Theorem 4.1.2, part 1, and on Section 9.10. So on (O1-bi, disc) only Question 3.45.16 remains, and (N2) is not shown to need a new method.

### Part C. Move towers on the class (O)

Section 9.5 describes block (a) of box G8 through the move towers of Definition 9.5.61. A good marked state gives an exchange pair only after one move, and only under the conditions of Proposition 9.5.63, part 3. By Proposition 9.46.1 no field of (O) has an exchange pair. So on (O) these conditions can never all hold. This part states the consequences.

**Proposition 9.46.6 (marked states on (O)).** Let $F$ lie in (O), and put $V_0 = k(x, t_2)$.

1. A marked state $(U, V; u, v)$ with $U = E$ is not good on side 1. A marked state with $V = V_0$ is not good on side 2.
2. In a move tower, a marked state that is good on side 1 comes after at least one move on side 1. A marked state that is good on side 2 comes after at least one move on side 2.
3. Let the first move of a move tower be on side 1, and let it end at $(U_1, V_0; \eta, v_0)$, with $U_1 = E(\eta)$. Then this state is not good on side 2. If $t_1 \in K_0(\eta)$ and $\operatorname{dist}(\eta, V_0^{ac}) < \infty$, then this state is not good on side 1.
4. In part 3 let $\tau(F) = 2$. Then $\operatorname{dist}(\eta, V_0^{ac}) < \infty$, and M($k(x, t_2, \eta)$) fails. So on (O2) a first move on side 1 with $t_1 \in K_0(\eta)$ never ends at a good marked state.

The same holds with the two sides exchanged: a first move on side 2 with the created generator $\theta$, the condition $t_2 \in K_0(\theta)$, the distance $\operatorname{dist}(\theta, E^{ac})$ and the field $k(x, t_1, \theta)$.

Status: a result of this project from the research notes on box G8, checked by the referee report on them. Part 4 is the one-line consequence of Theorem 9.10.16, part 5, that the report asks for. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Let $U = E$, and let the state be good on side 1. The generator $v$ lies in $V \subseteq F^h$, and the marked state gives $h(E(v)) = F^h \supseteq F$. Apply Proposition 9.46.1, part 1, with $w = t_1 \in F$, $B = K_0(t_1) = E$ and $y = v$. Then (C) holds at $t_1$, or $(E, v)$ is a datum of Theorem 9.4.6. Both contradict $F \in$ (O). The case $V = V_0$ is the same, with $w = t_2$, $B = V_0$, $y = u$ and $h(V_0(u)) = F^h$.

(2) By Proposition 9.5.63, part 1, the base on side 1 is $E$ until the first move on side 1. Part 1 gives the claim. The same holds on side 2.

(3) The move is on side 1, so the base on side 2 is still $V_0$, and part 1 shows that the state is not good on side 2. Since $U_1 = E(\eta) = K_0(t_1, \eta)$, the condition $t_1 \in K_0(\eta)$ is the same as $U_1 = K_0(\eta)$ (Exercise 3). If the state were good on side 1, Proposition 9.5.63, part 3, would make $(t_2, \eta)$ an exchange pair of case (b). This contradicts Proposition 9.46.1, part 3.

(4) Apply Theorem 9.10.16, part 5, with $B = V_0$. Then $k \subseteq V_0 \subseteq F$ and $\operatorname{trdeg}(K_0(V_0)/K_0) = 1$. The element $\eta$ lies in $F^h$ by condition (ii) of Definition 9.5.61, part 2. By condition (iii) the quadruple $(U_1, V_0; \eta, v_0)$ is a marked state, so $F \subseteq F^h = h(V_0(\eta))$. So $\operatorname{dist}(\eta, V_0^{ac}) < \infty$, and M($V_0(\eta)$) = M($k(x, t_2, \eta)$) fails. The last claim follows from part 3. The proof with the sides exchanged is the same. $\square$

The two conditions of part 3 have a different status. For a polynomial of the main case, $g = P(X) - t_1$ with $P \in K_0[X]$, the first condition holds, because $t_1 = P(\eta) \in K_0(\eta)$. The second condition, $\operatorname{dist}(\eta, V_0^{ac}) < \infty$, is block (b) of box G8, the gap. It is open in general (Remark 9.5.66, point 4). Part 4 proves it on (O2) for the first move, and on (O1) it stays open.

Proposition 9.5.63, part 3, treats only the first move. A move tower need not alternate (Definition 9.5.61, part 4), so a tower can make several moves on side 1 before any move on side 2. The proof of Proposition 9.5.63, part 3, works for such towers too, and this is part 1 of the next corollary.

**Corollary 9.46.7 (move towers on (O)).**

1. Assume the data of Target T5. Take a move tower from a start $(E, V_0; u_0, v_0)$ whose first $n \ge 1$ moves are all on side 1, with the created generators $\eta_1, \dots, \eta_n$. Then the marked state after the move $n$ is $(U_n, V_0; \eta_n, v_0)$ with $U_n = E(\eta_1, \dots, \eta_n)$. If this state is good on side 1, $U_n = K_0(\eta_n)$ and $\operatorname{dist}(\eta_n, V_0^{ac}) < \infty$, then $(t_2, \eta_n)$ is an exchange pair of case (b). The same holds with the two sides exchanged.
2. Let $F$ lie in (O). Then no move tower ends at a marked state with the hypotheses of part 1, and no move tower ends after its first move at a good marked state with the hypotheses of Proposition 9.5.63, part 3. So if the second alternative of Remark 9.5.66, point 5, holds for each field of cell 4, then (O) is empty.
3. Let $F$ lie in (O). Each good marked state of a move tower is of one of these kinds. (α) It comes after moves on both sides; then no base and no generator of the state lies in $F$ (Proposition 9.5.63, part 2). (β) It comes after $n \ge 1$ moves, all on side 1; then it is good on side 1, not good on side 2, and $U_n \ne K_0(\eta_n)$ or $\operatorname{dist}(\eta_n, V_0^{ac}) = \infty$. If $\tau(F) = 2$, then the distance is finite, so $U_n \ne K_0(\eta_n)$. (γ) The mirror of (β), after moves on side 2 only.
4. Let $F$ lie in (O). The first alternative of Remark 9.5.66, point 5, asks for (GOOD') together with a passage from the good marked state to an exchange pair. No such passage exists on (O). A passage from a good marked state to M($F$) that uses no exchange pair can exist only on (O1-bi) (Corollary 9.46.3). On (O2) no field has M (Remark 9.19.1), so a passage to M that works on all fields of cell 4 with $\tau(F) = 2$ proves that (O2) is empty.

Status: a result of this project from the research notes on box G8, checked by the referee report on them, after two repairs, which we apply: part 1 covers towers that do not alternate, with the condition $U_n = K_0(\eta_n)$, and part 2 says "implies (O) is empty" and does not claim a converse. The converse is not known, because the emptiness of (O) does not produce towers. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) A move on side 1 from $(U, V; u, v)$ goes to $(U(\eta), V; \eta, v)$ (Definition 9.5.61, part 2). So the moves on side 1 keep $V_0$ and $v_0$, and by induction the state after the move $n$ is $(U_n, V_0; \eta_n, v_0)$. Put $u = t_2 \in F$ and $v = \eta_n$. Then $v \in F^h$ by condition (ii) of the move $n$. The state is a marked state, so $h(k(x, t_2, \eta_n)) = h(V_0(\eta_n)) = F^h \supseteq F$, which is condition 2 of Definition 9.4.19. Lemma 9.4.20, parts 2 and 3, gives condition 1, and it shows that $t_2 - \eta_n$ is transcendental over $k(x, \eta_n)$. Condition 4 is the hypothesis on the distance. The state is good on side 1 and $U_n = K_0(\eta_n) = k(x, \eta_n)$, so $v_0$ is good over $k(x, \eta_n)$. We have $v_0 = t_2 - d_2$ with $d_2 \in K_0$, so $t_2 - \eta_n = v_0 - b$ with $b = \eta_n - d_2 \in k(x, \eta_n)$. The map $c \mapsto c + b$ is a bijection of $k(x, \eta_n)$, and $\nu((v_0 - b) - c) = \nu(v_0 - (c + b))$. So $t_2 - \eta_n$ has the same distances to $k(x, \eta_n)$ as $v_0$, and a shift by an element of the base does not change the type (as in the proof of Proposition 9.5.63, part 3). So $t_2 - \eta_n$ is good over $k(x, \eta_n)$, and this is case (b) of condition 3. The proof with the sides exchanged is the same.

(2) In both cases we would get an exchange pair: by part 1, or by Proposition 9.5.63, part 3. This contradicts Proposition 9.46.1, part 3. The second alternative of Remark 9.5.66, point 5, asks that some tower ends after its first move at a good marked state with the conditions of Proposition 9.5.63, part 3. If this holds for a field of cell 4, the field is not in (O). If it holds for each field of cell 4, then (O) is empty.

(3) A start has the bases $E$ and $V_0$, so by Proposition 9.46.6, part 1, it is not good on either side. So a good marked state comes after at least one move. If there are moves on both sides, the state is of kind (α), and Proposition 9.5.63, part 2, gives the claim on $F$. Let all moves be on side 1. Then the base on side 2 is $V_0$, and the state is not good on side 2 (Proposition 9.46.6, part 1). So it is good on side 1. Part 2 excludes $U_n = K_0(\eta_n)$ together with $\operatorname{dist}(\eta_n, V_0^{ac}) < \infty$. If $\tau(F) = 2$, Theorem 9.10.16, part 5, with $B = V_0$ and $\eta = \eta_n$ gives $\operatorname{dist}(\eta_n, V_0^{ac}) < \infty$: here $\eta_n \in F^h$ and $F \subseteq h(V_0(\eta_n))$, as in part 1. The case of moves on side 2 only is the mirror case.

(4) The first claim is Proposition 9.46.1, part 3. If a passage gives M($F$) for a field $F$ of (O), then $F$ lies in (O1-bi) by Corollary 9.46.3. On (O2) M fails for each field by Remark 9.19.1. So a passage to M on all fields of cell 4 with $\tau(F) = 2$ shows that no such field lies in (O). $\square$

So on (O) the route of Remark 9.5.66 through an exchange pair is closed, both after one move and after several moves on one side. What is left on (O) is a passage from a state of kind (α), (β) or (γ) to M($F$) with no exchange pair. Such a passage needs M of a base outside $F$ and a descent from a field outside $F$ (Remark 9.5.66, point 4). On (O2) it is the same as a proof that (O2) is empty.

### Part D. The members of Theorem 9.44.6 and cell 1

Section 9.44 builds the first members of regime (A) with centers in $F^h$, and it leaves their property M open (What stays open of Section 9.44, item 8). The tools of this section and of Section 9.10 settle it. In Theorem 9.44.6 the letter $x$ is the Hahn tail. Here $x$ is the tuple of generators of $K_0$, so we rename the tail $x'$.

**Example 9.46.8 (the members of Theorem 9.44.6 are not in (O)).** Take a one-class setting and the elements $Y$, $t$, $\theta$, $\mu$ and $z$ of Theorem 9.44.6, and write $x'$ for the element that Theorem 9.44.6 calls $x$, so that $z = \mu\theta + x'$ with $x' \in u^{N\gamma'}k[[u^{\gamma'}]]$. Put $x = (u^{g_1}, \dots, u^{g_r})$, so that $K_0 = k(x)$, and put $B = K_0(Y)$. Read $F^\sharp = K_0(Y, z)$ with the data $(x, t_1, t_2) = (x, Y, z)$ (Definition 9.37.1).

1. These are data of T5-R, and $z$ is of algebraic type over $E = B$.
2. The element $\theta$ lies in $\hat F^\sharp \setminus \operatorname{cl}(\emptyset)$, $Y$ is algebraic over $K_0(\theta)$, and $F^\sharp$ is algebraic over $L_\theta$.
3. Condition (C) holds, and M($F^\sharp$) holds. So $F^\sharp$ is not in (O).
4. $\operatorname{cl}(Y) = \operatorname{cl}(z) = \operatorname{cl}(\theta)$, and this field contains $F^\sharp$. So the data are bi-closed, and $\tau(F^\sharp) = 1$.
5. $\lambda_1 < \infty$, and $F^\sharp$ lies in cell 3 or in cell 4.

Status: a result of this project from the research notes on box A3, checked by the referee report on them, after a repair, which we apply: the Hahn tail is renamed $x'$, and the hypothesis $\lambda_2 < \infty$ of T5-R is Theorem 9.44.6, part 2. This section does not decide which of the cells 3 and 4 contains $F^\sharp$; Corollary 9.61.4 shows that it is cell 3. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The valuation of $\mathbb{M}_\Gamma$ has rank one and is trivial on $k$. The values $g_1, \dots, g_r$ of $x$ form a basis of the free group $\Gamma$, so they are linearly independent over $\mathbb{Q}$. By Theorem 9.44.6, part 1, $(Y, z)$ is a generalized Hahn datum in regime (A). By Definition 9.37.1, part 3, $Y$ and $z$ are algebraically independent over $K_0$, and $F^\sharp$ is immediate over $K_0$. So $Y$ is transcendental over $K_0$, $z$ is transcendental over $B$, and $B/K_0$ and $F^\sharp/B$ are immediate (Exercise 1 of Section 9.1). These are the data of Target T5. By Theorem 9.44.6, part 2, $\lambda_2 = \operatorname{dist}(z, B) < \infty$. A member of regime (A) is of algebraic type over $B$ (Definition 9.37.1).

(2) By Theorem 9.44.6, part 3, $\mu\theta \in F^h \subseteq \hat F^\sharp$, and $\mu \in K_0^\times$, so $\theta \in \hat F^\sharp$. By step (a) of the proof of Theorem 9.44.6, $x' \in \hat K_0 \subseteq \operatorname{cl}(\emptyset)$. The element $z \in F^\sharp$ is transcendental over $K_0$, and $\operatorname{dist}(z, K_0) \le \operatorname{dist}(z, B) < \infty$. So Proposition 9.8.6 gives $z \notin \operatorname{cl}(\emptyset)$. The set $\operatorname{cl}(\emptyset)$ is a field (Lemma 9.8.2, part 1), and $\theta = (z - x')/\mu$, so $\theta \notin \operatorname{cl}(\emptyset)$. In particular $\theta$ is transcendental over $K_0$. By Theorem 9.44.6, part 3, $\theta \in A(B)$, so $\theta$ is algebraic over $K_0(Y)$. Then $\operatorname{trdeg}(K_0(Y, \theta)/K_0) = 1$, and $\theta$ is transcendental over $K_0$, so $Y$ is algebraic over $K_0(\theta)$. The field $L_\theta$ is the closure of $K_0(\theta)$, so it contains $\hat K_0$ and $\theta$, and it contains $z = \mu\theta + x'$. Also $Y$ is algebraic over $K_0(\theta) \subseteq L_\theta$. So $F^\sharp = K_0(Y, z)$ is algebraic over $L_\theta$.

(3) Theorem 9.10.9 with $u = \theta$ gives (C) and M($F^\sharp$). Condition 2 of Definition 9.10.15 fails, so $F^\sharp$ is not in (O).

(4) Theorem 9.44.6, part 4, gives $F^\sharp \subseteq \operatorname{cl}(Y)$. The field $L_\theta$ lies in $\operatorname{cl}(\theta)$ (Lemma 9.8.2, part 4), and $\operatorname{cl}(\theta)$ is algebraically closed, so $F^\sharp \subseteq \operatorname{cl}(\theta)$. The elements $x'$ and $\mu$ lie in $\operatorname{cl}(\emptyset)$, so $z \in \operatorname{cl}(\theta)$ and $\theta \in \operatorname{cl}(z)$. Lemma 9.8.2, part 1, gives $\operatorname{cl}(\theta) = \operatorname{cl}(\theta, z) = \operatorname{cl}(z)$. So $F^\sharp \subseteq \operatorname{cl}(Y) \cap \operatorname{cl}(z)$, the data are bi-closed, and $\operatorname{cl}(Y) = \operatorname{cl}(z)$ (Exercise 4). Then $\tau(F^\sharp) = 1$, as in the Setting.

(5) The type of $z$ over $E$ is algebraic by part 1. By Proposition 9.46.9, $\lambda_1 < \infty$. Proposition 9.20.5, part 4, gives the cell. $\square$

Section 9.37 proves cell 3 only for the sharp fields of Proposition 9.37.13, which need (P3) of Theorem 9.37.12. The members of Theorem 9.44.6 have an Artin-Schreier center $\mu\theta$, and Proposition 9.37.13 does not cover them. So Section 9.37 leaves their cell open. In either cell they have M, by part 3. Corollary 9.61.4 decides the cell: $F^\sharp$ and $F^\flat$ lie in cell 3, because $Y \in K_0(\theta)$ and the tail $x'$ lies in $\hat K_0$.

The last result solves Exercise 1 of Section 9.3 in the case that the reduction uses. Section 9.1 cites the exercise for the fact that cell 1 with $\lambda_2 < \infty$ lies in cell 2.

**Proposition 9.46.9 (cell 1 under the algebraic type).** Assume the data of Target T5 with $\lambda_1 = \infty$. Then the approximation type of $t_2$ over $E$ is transcendental. In particular, no field of the data of T5-R with $t_2$ of algebraic type over $E$ has $\lambda_1 = \infty$.

Status: a result of this project from the research notes on box A3, checked by the referee report on them. It is a written solution of Exercise 1 of Section 9.3. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* If $\lambda_2 = \infty$, then $t_2$ has the distance $\infty$ to $E$, and Proposition 9.2.3 gives the claim. Let $\lambda_2 < \infty$.

Step 0: facts on cell 1. By Proposition 9.2.1, part 1, $t_1$ lies in the closure of $K_0$. This closure is a field, so it contains $E$, and $K_0$ is dense in $E$. By Proposition 9.2.1, part 2, $\nu(t_2 - K_0) = \nu(t_2 - E)$. This set has no largest element (Lemma 9.2.2, part 1, since $F/E$ is immediate).

Step 1: the type over $K_0$. The field $K_0(t_2)$ is in Setting RF (Proposition 9.2.1, part 3), and $K_0(t_2)/K_0$ is immediate, because $F/K_0$ is immediate (Lemma 9.1.2, part 2). By Remark 3.58.10, (i) gives (iii): $t_2$ is a limit of a pCs $(c_\rho)$ in $K_0$ of transcendental type. By Lemma 3.58.4, part 1, the values $\gamma_\rho = \nu(t_2 - c_\rho)$ are cofinal in $\nu(t_2 - K_0)$, and for each nonzero $f \in K_0[X]$ there is an index $\rho_f$ with $\nu(f(c)) = \nu(f(t_2))$ for each $c \in K_0$ with $\nu(t_2 - c) \ge \gamma_{\rho_f}$.

Step 2: a polynomial over $K_0$. Let $G = \sum_{j \le n}a_jX^j \in E[X]$ be nonzero. Since $t_2$ is transcendental over $E$, $\beta = \nu(G(t_2))$ is a real number. Fix $\gamma_0 \in \nu(t_2 - K_0)$, and put $\kappa = \min(\nu(t_2), \gamma_0)$. Each $c$ with $\nu(t_2 - c) \ge \gamma_0$ has $\nu(c) \ge \kappa$. Since $K_0$ is dense in $E$, there are $a'_j \in K_0$ with $\nu(a_j - a'_j) > \beta + n\max(0, -\kappa)$. Put $G' = \sum_ja'_jX^j \in K_0[X]$. For each $c$ with $\nu(c) \ge \kappa$ and each $j \le n$ we have $j\kappa \ge -n\max(0, -\kappa)$, so
$$\nu(G(c) - G'(c)) \ge \min_j\big(\nu(a_j - a'_j) + j\kappa\big) > \beta.$$
With $c = t_2$ this gives $\nu(G'(t_2)) = \beta$. So $G' \ne 0$.

Step 3: the value of $G$ is fixed on a ball. Let $\gamma$ be the larger of $\gamma_0$ and $\gamma_{\rho_{G'}}$. It lies in $\nu(t_2 - K_0) = \nu(t_2 - E)$. Put $C = \min_j\nu(a_j) + (n - 1)\min(0, \kappa)$, where the minimum is over the $j$ with $a_j \ne 0$. For $c, c'$ with $\nu(c), \nu(c') \ge \kappa$ we have $c^j - c'^j = (c - c')\sum_{i < j}c^ic'^{j-1-i}$, and each term of the sum has a value at least $(j - 1)\kappa \ge (n - 1)\min(0, \kappa)$. So
$$\nu(G(c) - G(c')) \ge \nu(c - c') + C.$$
Now let $c \in E$ with $\nu(t_2 - c) \ge \gamma$. Since $K_0$ is dense in $E$, choose $c' \in K_0$ with $\nu(c - c') \ge \nu(t_2 - c)$ and $\nu(c - c') > \beta - C$. Then $\nu(t_2 - c') \ge \gamma$, so $\nu(c) \ge \kappa$ and $\nu(c') \ge \kappa$, and $\nu(G(c) - G(c')) > \beta$. By Step 1 for $G'$, $\nu(G'(c')) = \nu(G'(t_2)) = \beta$. By Step 2, $\nu(G(c') - G'(c')) > \beta$, so $\nu(G(c')) = \beta$. Hence $\nu(G(c)) = \beta$. So the approximation type of $t_2$ over $E$ fixes the value of $G$ on the ball of $\gamma$. The polynomial $G$ was arbitrary, and $\nu(t_2 - E)$ has no largest element, so the type is transcendental (Definition 3.58.2). $\square$

The constant $C$ is a Lipschitz constant for $G$ on the set of the elements of value at least $\kappa$. It carries the fixed value of $G'$ along the pCs in $K_0$ to the elements of $E$ near $t_2$. In the reduction of Theorem 9.46.5 the proposition is not needed for a proof, because Proposition 9.2.1 gives M on cell 1 anyway. It shows that the branch $\lambda_1 = \infty$ of the case of algebraic type is empty.

### What stays open

1. Whether (O2) is empty (Question 9.11.18).
2. (N1): whether the data of each field of (O) with $\tau(F) = 1$ are bi-closed. Under FIN at $k(x, t_2)$ on (O1), this is (N1'): whether some field of (O1-W, cont) has $F \not\subseteq \operatorname{cl}(t_1)$ (Theorem 9.46.5, part 4). (N1') now holds (Corollary 9.93.9, part 5), so (N1) holds under this hypothesis (Corollary 9.93.11, part 3). Without it, (N1) is the statement that no field of (O1-K) and no field of (O1-W, disc) has $F \not\subseteq \operatorname{cl}(t_1)$ (Corollary 9.93.9, part 7). (N1) is the exchange property at $(t_1, t_2)$ on (O1) (Remark 9.55.4). It follows from the exchange property (EX-O) on the fields of (O) with $\tau = 1$ (Corollary 9.66.14), and a henselian good pair on (O1) breaks the exchange property at $(t'_1, t_2)$ (Section 9.66). The exchange property for all data of T5-R with $\tau = 1$ is false (Theorem 9.71.8). The field of Theorem 9.71.8 lies in (O) exactly when M fails for it, and then it lies in (O1-K) and is not bi-closed (Corollary 9.71.11). So (N1), and even its restriction to (O1-K), implies M for that field. A field of kind (K4b) of $(\mathrm O)_G$ gives a field of (O) with $\tau = 1$ on which M fails, so a failure of (N1) or (N2) (Theorem 9.74.10, part 3). (N1') and (CT$_{bi}$) together are equivalent to (CT$_h$), and (EX-O) implies (CT$_h$) (Theorem 9.73.11). Status note: Section 9.105 proves (N1) (Corollary 9.105.51, part 4).
3. (N2): whether M holds on (O1-bi). It splits into (N2-disc), on the part (O1-bi, disc) where $\partial_1$ or $\partial_2$ is not continuous, and (N2-cont), on the rest (Theorem 9.62.12). On (O1-bi, cont) the tools listed in Proposition 9.62.6 give no M, also with a positive answer to Question 3.45.16 as an extra tool (Section 9.72). On (O1-bi, disc) Question 3.45.16 is a live route (Proposition 9.62.11). For $m = 2$, (D3) holds if and only if (O1-bi, disc) is empty, because a field of (O) has no dense subfield of transcendence degree $m + 1$ (Corollary 9.65.7, relative to Theorem 4.1.2 and Section 9.10). Under FIN at both bases, no field of (O1-bi, disc) has $\delta(F) = 1$, because Corollary 9.15.18, parts 1 and 2, hold at $\delta = 1$ with no outside input (Corollary 9.103.11 with Corollary 9.101.7, part 1). Whether (O1-bi, disc) is empty under FIN at both bases is open at $\delta = 2$, because Section 9.104 refutes the direction of [KT18, Lemma 2.4(b)] that the old proof through Corollary 9.15.18, part 3, used. (TERM) on (O1-bi) is a failure of the exchange property (Section 9.66). A field of kind (K4b) of $(\mathrm O)_G$ gives a field of (O) with $\tau = 1$ on which M fails, so a failure of (N1) or (N2) (Theorem 9.74.10, part 3). (N2-cont) splits as in Remark 9.73.12. For (N2-disc) see Section 9.78: condition (T) of Theorem 9.72.10 at the top step gives it, and the Frobenius ladder reduces it to the questions of Question 9.78.13.
4. Whether a field of (O) with bi-closed data exists.
5. On cell 4 with $\tau(F) = 2$: whether M($F$), or equivalently a datum of Theorem 9.4.6, gives an exchange pair. More generally, whether (WSLE) implies (SLE$_w$).
6. The cell of the members of Theorem 9.44.6: cell 3 or cell 4.
7. (GOOD') on (O2), and a passage from a good marked state of kind (α), (β) or (γ) to M($F$) with no exchange pair.
8. Block (b), the distance condition $\operatorname{dist}(\eta, V_0^{ac}) < \infty$, on (O1). For henselian good pairs, the failing distance condition is configuration (R) of Section 9.66.
9. (D3): for $m = 2$, whether each field of (O1-bi, disc) has a dense subfield of transcendence degree 3 that separably generates it (Section 9.62). No field of (O) has such a subfield (Corollary 9.65.7), so (D3) is equivalent to the emptiness of (O1-bi, disc) for $m = 2$.

### Exercises

1. In Example 9.11.5, show that $(t_2, t_1)$ is an exchange pair of case (a), and that Proposition 9.46.1, part 2, gives (C) at $t_2$. Check that the data are bi-closed, that M holds, and that this agrees with Corollary 9.46.3, which does not apply because $F$ is not in (O). *Hint:* $t_1 \in L_{t_2}$ by part 1 of the example, so $t_1$ is dense over $k(x, t_2)$; use Step A with $w = t_2$.
2. The field $F_*$ of Example 9.11.16 has $\tau(F_*) = 2$, and it lies in cell 3. Show with Corollary 9.46.3 alone, and with no use of the datum $(k(x, t_2), \vartheta')$, that $F_*$ is not in (O). *Hint:* cell 3 gives M($F_*$) by Corollary 3.59.11, and $\tau(F_*) = 2$ excludes bi-closed data.
3. In Proposition 9.46.6, part 3, show that $U_1 = K_0(\eta)$ if and only if $t_1 \in K_0(\eta)$. *Hint:* $U_1 = E(\eta) = K_0(t_1, \eta)$.
4. Show that the data are bi-closed if and only if $\operatorname{cl}(t_1) = \operatorname{cl}(t_2)$ and $F \subseteq \operatorname{cl}(t_1)$. *Hint:* if $t_2 \in \operatorname{cl}(t_1)$, then $\operatorname{cl}(t_1) = \operatorname{cl}(t_1, t_2)$ by Lemma 9.8.2, part 1.
5. Let $\kappa \in \mathbb{R}$, and let $c, c'$ have values at least $\kappa$. Show that $\nu(c^j - c'^j) \ge \nu(c - c') + (j - 1)\min(0, \kappa)$ for each $j \ge 1$. *Hint:* factor $c^j - c'^j$ as in Step 3 of the proof of Proposition 9.46.9.
6. In Step A, show without Lemma 9.2.2 that $\nu(y - B)$ has no largest element. *Hint:* if $\nu(y - b)$ were the largest value, pick $b' \in B$ with $\nu(b') = \nu(y - b)$ and the same residue of $(y - b)/b'$, which exists because $B(y)/B$ is immediate, and compare $\nu(y - b - b')$.

### What this section does not prove

1. It does not prove that (O) is empty, and it does not prove M on (O). Target T5 stays open.
2. It does not prove (SLE$_w$) or (WSLE), and it does not show that (WSLE) implies (SLE$_w$).
3. It does not prove (N1), (N1') or (N2), and it does not decide whether (O1-bi) is empty. Section 9.93 proves (N1').
4. It does not prove (TERM') or (GOOD'), and it does not give a passage from a good marked state to M($F$).
5. It does not decide the cell of the members of Theorem 9.44.6.
6. It gives no Lean proof. The class (O) has no Lean definition.

### The next step

The reduction now has a clean form: the case of algebraic type of T5-R is equivalent to (O2) $= \emptyset$, (N1) and (N2). The first two are statements of emptiness, and on the fields they concern M fails. The third is a statement of M on a class where no known tool works. Two steps are in order. First, on (O1-W, cont), study the fields with $F \subseteq \operatorname{cl}(t_2)$ and $F \not\subseteq \operatorname{cl}(t_1)$: by Corollary 9.46.4, part 3, each of them fails M, and the argument after Corollary 9.46.4 gives a datum $(E, t_2)$ as soon as M holds. Second, on (O1-bi), use the form of FIN on both sides through Theorem 9.17.16, relative to [Ax70], to test whether bi-closed fields of (O) can exist.

For (N1), Section 9.71 gives an explicit test field: a datum of T5-R with $\tau = 1$, $F \subseteq \operatorname{cl}(t_2)$ and $F \not\subseteq \operatorname{cl}(t_1)$, on which (C) fails and FIN fails at both bases (Theorems 9.71.8 and 9.71.9). It lies in (O) exactly when M fails for it, and then it lies in (O1-K) (Corollary 9.71.11). So it refutes (N1) and T5-R if M fails for it.

### Status

- Propositions 9.46.1, 9.46.6 and 9.46.9, Corollaries 9.46.2, 9.46.3, 9.46.4 and 9.46.7, Theorem 9.46.5 and Example 9.46.8 are results of this project from the research notes on boxes G8 and A3. The referee report on those notes checked them.
- The section applies every repair of the report: the short proof of Proposition 9.46.1, part 2, through Corollary 9.4.21; the line on cell 3 in Corollary 9.46.2, part 2; both unknown converse arrows in Corollary 9.46.2, part 3; the reduction in the form (O2) $= \emptyset$, (N1) and (N2); the status of the distance condition after Proposition 9.46.6; part 4 of Proposition 9.46.6 as a consequence of Theorem 9.10.16, part 5; the wording "implies (O) is empty" and the towers that do not alternate in Corollary 9.46.7; the mark "relative to [Ax70]" and the citation of Theorem 9.11.10 after Corollary 9.46.4; the paper form of the statement on (SLE$_w$) and (O); the new name $x'$ of the Hahn tail in Example 9.46.8; and the added clause in Corollary 9.7.12.
- Left out, as the report asks: a sketch of a Lean proof of cell 3 and a Lean plan, which were not compiled; a design note on a Lean form of (WSLE); a heuristic remark on block (c) of box G8; an attempted direct proof of (SLE$_w$); the attempts on (N1') and (N2), with a heuristic remark on exchange in the sense of matroids; and the tables of examples, except Example 9.46.8.
- In Lean, the step from (SLE$_w$) to the case of algebraic type is `Singularity.T5Descent.propertyMSecondLevelAlgebraic_of_secondLevelExchange` (Corollary 9.5.26), with (SLE$_w$) as `Singularity.T5Assembly.SecondLevelExchange`. (SLE$_w$) is false (Corollary 9.79.6), and Lean refutes it under one named hypothesis, Theorem 9.4.10, part A4 (`Singularity.T5Unconditional.ExchangeFailure.not_secondLevelExchange`). None of the statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has one idea. The handbook reduces cell 4 to the class (O), where (C) and every datum of Theorem 9.4.6 fail, and the Lean plan reduces it to an exchange pair. An exchange pair always gives (C) or a datum, so the reduction of the handbook is the finer one. The class (O) then splits by the closures: off $\operatorname{cl}(t_1) \cap \operatorname{cl}(t_2)$ a field of (O) never has M, and inside it no known tool gives M.

- [Ax70] J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417-428. Used: the Theorem on p. 417, through Theorem 9.17.16, in the remark on (O1-bi) after Corollary 9.46.4 and in The next step.
- [KT18] K. S. Kedlaya and M. Temkin, Endomorphisms of power series fields and residue fields of Fargues-Fontaine curves, Proc. Amer. Math. Soc. 146 (2018), 489-495, arXiv 1506.00742. Not used. Earlier versions used Lemma 2.4, through Corollaries 9.15.18 and 9.16.4, in Theorem 9.46.5, part 4. That part now needs no outside input, and its old claim that (O1-W, disc) is empty under FIN holds on Q3 and is open on the bi-closed part with $\delta = 2$. Section 9.104 shows that the forward direction of Lemma 2.4(b) fails in characteristic $p$ (the reverse direction is elementary and stays true).
