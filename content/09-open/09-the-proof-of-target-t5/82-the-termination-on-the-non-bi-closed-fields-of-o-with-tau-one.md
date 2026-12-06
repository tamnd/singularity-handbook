---
title: "The termination on the non-bi-closed fields of (O) with tau = 1"
nodes: []
sources: [Kap42, KV14, Kuh-book, EP, Te]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The termination on the non-bi-closed fields of (O) with $\tau = 1$

Section 9.81 ends with Question 9.81.14, the question (TERM-nbc). Let $F$ lie in (O1), with data that are not bi-closed. Does $N_2$ have a henselian good pair? Section 9.81 gives one sufficient condition and one necessary condition. The sufficient condition is (AM$_E$): the relative algebraic closure $A(E)$ of $E$ in $N_2$ is $h(k(x, s_1))$ for some $s_1$, and it is algebraically maximal (Theorem 9.81.7). The necessary condition is FIN at $E$ (Proposition 9.81.8). This section closes the space between them. It does not answer the question. It gives the exact condition, and it shows where the difficulty sits.

We prove five things.

- In Setting NB, $N_2$ has a henselian good pair if and only if $A(E) = h(k(x, V))$ for some $V$, and $t_2$ has the transcendental type over $A(E)$. Then $(V, t_2)$ itself is a henselian good pair (Theorem 9.82.1). So the first level of every henselian good pair is $A(E)$, and the second coordinate can always be $t_2$. Every element of $N_2$ outside $A(E)$ is then good over $A(E)$ (Corollary 9.82.2).
- The condition on $t_2$ has an invariant form. Put $\Lambda = \operatorname{dist}(t_2, E^{ac})$. Then (TERM) holds if and only if $A(E)$ has the form above, $\operatorname{dist}(t_2, A(E)) = \Lambda$, and $\Lambda$ is not attained on $E^{ac}$ (Theorem 9.82.3). In cell 4 this forces the picture of Test 2: an element of $A(E) \setminus N_1$ approximates $t_2$ better than $N_1$ does (Corollary 9.82.4).
- Under FIN at $E$ the data can be presented again, with the same $x$ and the same $N_2$, so that the new first level is $A(E)$ (Proposition 9.82.5). Then (TERM) says that the new data lie in cell 2. So (TERM-nbc) is FIN at $E$ together with a converse of Theorem 9.4.10, part A4, on the presented data (Corollary 9.82.7). This is a new presentation of the same problem. It is not a reduction to an easier statement.
- Algebraic maximality of $A(E)$ is sufficient for (TERM), for all data of Target T5 (Remark 9.82.8). So the space between (TERM) and (S1) in Setting NB is exactly one question: does the transcendental type of $t_2$ over $A(E)$ force $A(E)$ to be algebraically maximal (Question 9.82.13)?
- Outside Setting NB the answer is no. Example 9.82.9 gives data of T5-R in cell 2 where $A(E) = N_1$ is not algebraically maximal and $(t_1, t_2)$ is a henselian good pair. So a proof of a positive answer must use a hypothesis of Setting NB that the example does not have, or the membership in (O). The same construction gives instances of Example 9.76.5 over large fields of constants (Remark 9.82.10).

### Setting

We use the Setting of Section 9.81, and in particular Setting NB: the data $(x, t_1, t_2)$ are data of T5-R, (C) fails, $F \subseteq \operatorname{cl}(t_2)$, and $t_2 \notin \operatorname{cl}(t_1)$. So $K_0 = k(x)$, $E = K_0(t_1)$, $F = E(t_2)$, $N_1 = h(E)$ and $N_2 = h(F)$, with $\lambda_1 = \operatorname{dist}(t_1, K_0)$ and $\lambda_2 = \operatorname{dist}(t_2, E)$. Henselizations and algebraic closures are taken in the algebraic closure $\tilde\Omega$ of $\hat F$, inside the big field $\mathbb{M}_0$ of Section 9.81. For a subfield $B$, $B^{ac}$ is its algebraic closure in $\tilde\Omega$. By Lemma 9.8.2, part 2, distances and closures of elements of $\hat F$ do not depend on the big field. For $V \in N_2$ transcendental over $K_0$ we write $E_V = h(k(x, V))$.

The relative closure. $A(E)$ is the set of the elements of $N_2$ that are algebraic over $E$. It is a henselian field, and $A(E') = A(E)$ for each field $E'$ that is algebraic over $E$ (Lemma 9.7.3, part 1). It contains $N_1$, and it is relatively algebraically closed in $N_2$: an element of $N_2$ that is algebraic over $A(E)$ is algebraic over $E$. Each field between $K_0$ and $N_2$ is immediate over $K_0$, so $A(E)/N_1$ is immediate. FIN holds at $E$ if $[A(E) : N_1] < \infty$.

Finite first distance. In Setting NB, $\lambda_1 < \infty$ (Corollary 9.81.9, part 1). This rests on Theorem 9.81.3, which is relative to Proposition 9.8.6. Every result below that uses $\lambda_1 < \infty$ has this relativity, and we do not repeat it.

(TERM) and henselian good pairs. A henselian good pair for $N_2$ is as in Definition 9.24.17, part 1. We write (HGP) for the statement that $N_2$ has a henselian good pair. For data of T5-R with $\lambda_1 < \infty$, (TERM) at $F$ is the same as (HGP) (Corollary 9.81.9, part 1, with Proposition 9.24.18, parts 1 and 2). The statement (HGP) depends only on $(k, x, N_2)$ (Proposition 9.24.18, part 4). It depends on $x$, because Definition 9.24.17, part 1, asks for $N_2 = h(k(x, t'_1, t'_2))$ with the given $x$. We use this in Corollary 9.82.7.

The invariant $\Lambda$. Put
$$\Lambda = \operatorname{dist}(t_2, E^{ac}) = \sup\{\nu(t_2 - a) : a \in E^{ac}\}.$$
The closure $\operatorname{cl}(t_1)$ is the closure of $K_0(t_1)^{ac} = E^{ac}$ (Definition 9.8.1). If $\Lambda = \infty$, then $t_2$ is a limit of elements of $E^{ac}$, so $t_2 \in \operatorname{cl}(t_1)$. In Setting NB this is excluded. So $\Lambda < \infty$. Since $E \subseteq A(E) \subseteq E^{ac}$, we have
$$\lambda_2 \le \operatorname{dist}(t_2, A(E)) \le \Lambda < \infty.$$
In particular $t_2$ is never dense over $A(E)$ in Setting NB.

Approximation types. Good elements, t-elements and t-coordinates are as in the Setting of Section 9.81. We use Lemma 9.6.1 with $\Omega' = \tilde\Omega$, which is algebraically closed with a valuation of rank one. Since $A(E)$ is algebraic over $E$, an element of $\tilde\Omega$ is algebraic over $A(E)$ if and only if it lies in $E^{ac}$.

### Part A. The exact form of (TERM)

Proposition 9.81.8 says that a henselian good pair $(t'_1, t'_2)$ in Setting NB has the first level $A(E)$. The next theorem adds that the second coordinate can be replaced by $t_2$. This turns (HGP), a statement about all pairs in $N_2$, into a statement about one field and one element.

**Theorem 9.82.1 (the exact form of (TERM) in Setting NB).** Let the data be in Setting NB. The following are equivalent:

1. $N_2$ has a henselian good pair, that is, (TERM) holds at $F$;
2. there is $V \in N_2$ with $A(E) = h(k(x, V))$, and $t_2$ has the transcendental type over $A(E)$;
3. there is $V \in N_2$ with $A(E) = h(k(x, V))$, and $(V, t_2)$ is a henselian good pair for $N_2$.

Moreover:

- (a) If $A(E) = h(k(x, V))$ for some $V \in N_2$, then $V$ is transcendental over $K_0$ and algebraic over $E$, and FIN holds at $E$. Conversely, if FIN holds at $E$, then there is $V \in A(E)$ with $A(E) = h(k(x, V))$ and $\operatorname{dist}(V, K_0) < \infty$.
- (b) In 2 and 3, $t_2$ is a t-element over $A(E)$, it is not dense over $A(E)$, and it is a t-coordinate of $N_2$ over $A(E)$.

Status: a result of this project from the tnbc research notes, checked by the referee report on them, with the repair R6 of the report. The implications $2 \Rightarrow 3 \Rightarrow 1$, the first half of part (a) and part (b) use no outside input. The implication $1 \Rightarrow 2$ is relative to Theorem 9.4.10: to part A4 through Proposition 9.81.8, and to part A3 directly. It also has the relativities that the Status of Proposition 9.81.8 lists. The converse half of part (a) is relative to Theorem 4.1.2, through Proposition 9.24.26, part 2.

This statement is not in Lean.

*Proof.* (a) Let $A(E) = h(k(x, V))$. Then $V \in A(E)$, so $V$ is algebraic over $E$. The field $A(E)$ is algebraic over $E$, so it has transcendence degree $m + 1$ over $k$. It is also algebraic over $k(x, V)$. So $k(x, V)$ has transcendence degree $m + 1$, and $V$ is transcendental over $K_0$. The field $N_1(V)$ is a finite extension of the henselian field $N_1$, so it is henselian. It lies in $N_2$ and contains $k(x, V)$. So it contains $h(k(x, V)) = A(E)$, and $[A(E) : N_1] \le [N_1(V) : N_1] < \infty$.

Conversely, let FIN hold at $E$. Then $A(E)/N_1$ is finite and immediate. The element $t_1$ is transcendental over $K_0$, $K_0(t_1)/K_0$ is immediate, and $\lambda_1 < \infty$. Condition (C1) holds by the Setting of Section 9.24. Proposition 9.24.26, part 2, with $s_0 = t_1$, $N' = N_1$ and $L' = A(E)$, gives $V \in A(E)$, transcendental over $K_0$, with $A(E) = h(k(x, V))$ and $\operatorname{dist}(V, K_0) < \infty$. This is the argument of Corollary 9.81.10.

($1 \Rightarrow 2$) Let $(t'_1, t'_2)$ be a henselian good pair for $N_2$, and put $B = k(x, t'_1)$. By Proposition 9.81.8, parts 1 and 3, $t'_1$ is transcendental over $K_0$, $t'_2$ is of transcendental type over $B$ and not dense over $B$, and $A(E) = h(B)$. Put $V = t'_1$. Apply Theorem 9.4.10 with $H = N_2$, the subfield $B$ and $\eta = t'_2$. The field $N_2$ is henselian of rank one, and $t'_2$ is transcendental over $B$, of transcendental type over $B$ and not dense over $B$. The henselization of $B$ inside $N_2$ is $h(B) = A(E)$, and that of $B(t'_2)$ is $h(k(x, t'_1, t'_2)) = N_2$. The element $t_2$ lies in $N_2$. It is transcendental over $E$, and $A(E)$ is algebraic over $E$, so $t_2 \notin A(E)$. Part A3 of Theorem 9.4.10 says that $t_2$ is transcendental over $B$ and of transcendental type over $B$. By Lemma 9.24.15, $t_2$ has the transcendental type over $h(B) = A(E)$. This is 2.

($2 \Rightarrow 3$) Let $R = h(k(x, V, t_2))$. Since $N_2$ is henselian and contains $k(x, V, t_2)$, we have $R \subseteq N_2$. The field $R$ is henselian and contains $k(x, V)$, so it contains $h(k(x, V)) = A(E)$, and $t_1 \in E \subseteq A(E)$. It also contains $x$ and $t_2$. So $F \subseteq R$, and $N_2 = h(F) \subseteq R$. Hence $N_2 = h(k(x, V, t_2))$. The element $t_2$ is transcendental over $E$, so it is transcendental over the algebraic extension $A(E)$ of $E$, and in particular over $k(x, V)$. It has the transcendental type over $A(E) = h(k(x, V))$, so it is good over $h(k(x, V))$. So $(V, t_2)$ satisfies Definition 9.24.17, part 1.

($3 \Rightarrow 1$) A henselian good pair gives (HGP). By Corollary 9.81.9, part 1, this is (TERM) at $F$.

(b) In Setting NB, $\operatorname{dist}(t_2, A(E)) \le \Lambda < \infty$, by the Setting. So $t_2$ is not dense over $A(E)$. In 2 and 3 it has the transcendental type over $A(E)$, by 2 or by Lemma 9.24.15 from 3. So it is a t-element over $A(E)$. By the step $2 \Rightarrow 3$, $N_2 = h(k(x, V, t_2)) = h(A(E)(t_2))$, and $N_2/A(E)$ is immediate. So $t_2$ is a t-coordinate of $N_2$ over $A(E)$ (Definition 9.26.2). $\square$

The background is Corollary 9.24.27. It says that, relative to Theorem 4.1.2, each finite immediate extension $L'$ of $N_1$ with $N_2L'$ immediate gives $N_2L' = h(k(x, V, t_2))$. Proposition 9.48.8 ends with the remark that on cells 3 and 4 a first level as in that proposition must come from a pair of generators other than $(t_1, t_2)$. Theorem 9.82.1 makes this exact in Setting NB: the first level must be $A(E)$, and the second coordinate can stay $t_2$. Lemma 9.74.3, part 3, is a statement of the reverse kind on $(\mathrm O)_G$: a henselian presentation in cell 2 or in cell 3 gives a henselian good pair. Proposition 9.82.5 below shows which presentation to test in Setting NB.

The theorem also shows how much of $N_2$ a henselian good pair controls.

**Corollary 9.82.2 (every element outside $A(E)$ is good).** Let the data be in Setting NB, let (TERM) hold at $F$, and let $V$ be as in Theorem 9.82.1.

1. Each $w \in N_2 \setminus A(E)$ is transcendental over $A(E)$, has $\operatorname{dist}(w, A(E)) < \infty$, and is of transcendental type over $A(E)$. It is not dense over $A(E)$.
2. Each pair $(t'_1, t'_2)$ of elements of $N_2$ with $h(k(x, t'_1)) = A(E)$ and $N_2 = h(k(x, t'_1, t'_2))$ is a henselian good pair for $N_2$.
3. So if some $w \in N_2 \setminus A(E)$ is of algebraic type over $A(E)$, or dense over $A(E)$, then (TERM) fails at $F$.

Status: a result of this project from the tnbc research notes, checked by the referee report on them. It is relative to Theorem 9.4.10: to part A3 directly, and to the theorem through Theorem 9.82.1.

This statement is not in Lean.

*Proof.* (1) By Theorem 9.82.1, $(V, t_2)$ is a henselian good pair, and $t_2$ is of transcendental type over $A(E)$ and not dense over $A(E)$. Put $B = k(x, V)$. By Lemma 9.24.15, $t_2$ is of transcendental type over $B$, and $\operatorname{dist}(t_2, B) = \operatorname{dist}(t_2, A(E)) < \infty$, so $t_2$ is not dense over $B$. Apply Theorem 9.4.10 with $H = N_2$, the subfield $B$ and $\eta = t_2$. Here the henselization of $B$ in $N_2$ is $A(E)$, and that of $B(t_2)$ is $N_2$. Part A3 says that each $w \in N_2 \setminus A(E)$ is transcendental over $B$, has $\operatorname{dist}(w, B) < \infty$, and is of transcendental type over $B$ and not dense. Since $A(E)$ is algebraic over $B$, $w$ is transcendental over $A(E)$. Lemma 9.24.15 moves the distance and the type from $B$ to $h(B) = A(E)$.

(2) The field $N_2$ is algebraic over $k(x, t'_1, t'_2)$, so this field has transcendence degree $m + 2$ over $k$. If $t'_2 \in A(E)$, then $k(x, t'_1, t'_2) \subseteq A(E)$, which has transcendence degree $m + 1$. So $t'_2 \notin A(E)$. By part 1, $t'_2$ is transcendental over $A(E)$, and so over $k(x, t'_1)$, and it is of transcendental type over $A(E) = h(k(x, t'_1))$. So it is good over $h(k(x, t'_1))$, and Definition 9.24.17, part 1, holds.

(3) This is the contrapositive of part 1. $\square$

### Part B. The invariant form

Theorem 9.82.1 asks for the transcendental type of $t_2$ over $A(E)$. Lemma 9.6.1 turns a type into a statement about distances to algebraic elements. Here the algebraic elements over $A(E)$ are the elements of $E^{ac}$, so the condition can be read off from $\Lambda$.

**Theorem 9.82.3 (the invariant form).** Let the data be in Setting NB. The following are equivalent:

1. (TERM) holds at $F$;
2. $A(E) = h(k(x, V))$ for some $V \in N_2$, and for each $a \in E^{ac}$ there is $b \in A(E)$ with $\nu(t_2 - b) > \nu(t_2 - a)$;
3. $A(E) = h(k(x, V))$ for some $V \in N_2$, $\operatorname{dist}(t_2, A(E)) = \Lambda$, and $\Lambda$ is not attained on $E^{ac}$, that is, $\nu(t_2 - a) < \Lambda$ for each $a \in E^{ac}$.

Status: a result of this project from the tnbc research notes, checked by the referee report on them, with the repair R6 of the report. The equivalence $2 \Leftrightarrow 3$ and the implication $3 \Rightarrow 1$ use no outside input. The implication $1 \Rightarrow 3$ is relative to Theorem 9.4.10, through Theorem 9.82.1, in each form. The words "FIN at $E$" in place of "$A(E) = h(k(x, V))$" are relative to Theorem 4.1.2, through Theorem 9.82.1, part (a).

This statement is not in Lean.

*Proof.* Put $d = \operatorname{dist}(t_2, A(E))$. By the Setting, $d \le \Lambda < \infty$.

($2 \Leftrightarrow 3$) Let $a \in E^{ac}$. Some $b \in A(E)$ has $\nu(t_2 - b) > \nu(t_2 - a)$ if and only if $\nu(t_2 - a) < d$. Indeed, if $\nu(t_2 - a) < d$, such $b$ exists because $d$ is a supremum. If such $b$ exists, then $\nu(t_2 - a) < \nu(t_2 - b) \le d$. So condition 2 says: $\nu(t_2 - a) < d$ for each $a \in E^{ac}$. If this holds, then $\Lambda \le d \le \Lambda$, so $d = \Lambda$, and $\Lambda$ is not attained. Conversely, if $d = \Lambda$ and $\Lambda$ is not attained, then $\nu(t_2 - a) < \Lambda = d$ for each $a \in E^{ac}$.

($1 \Rightarrow 2$) By Theorem 9.82.1, $A(E) = h(k(x, V))$ for some $V$, and $t_2$ has the transcendental type over $A(E)$, with $d < \infty$. Lemma 9.6.1, part 1, with $L = A(E)$ and $y = t_2$, gives $\nu(t_2 - a) < d$ for each $a \in \tilde\Omega$ algebraic over $A(E)$, that is, for each $a \in E^{ac}$. This is condition 2, in the form above.

($3 \Rightarrow 1$) By 3, $\nu(t_2 - a) < \Lambda = d$ for each $a$ algebraic over $A(E)$, and $d < \infty$. Lemma 9.6.1, part 2, gives the transcendental type of $t_2$ over $A(E)$. Theorem 9.82.1, the step $2 \Rightarrow 1$, gives (TERM). $\square$

In words: (TERM) holds exactly when $A(E)$ has the form $h(k(x, V))$, and the elements of $N_2$ that are algebraic over $E$ approximate $t_2$ strictly better than each single element of $E^{ac}$ does.

Condition 3 can fail in two independent ways, under the hypothesis $A(E) = h(k(x, V))$. First, $d < \Lambda$: then some element of $E^{ac}$ approximates $t_2$ better than all of $A(E)$. Second, $d = \Lambda$ and $\Lambda$ is attained at some $a \in E^{ac}$: then $\nu(t_2 - a) = d$, and Lemma 9.6.1, part 1, shows that the type of $t_2$ over $A(E)$ is algebraic. We do not know whether $\Lambda$ is ever attained in Setting NB. If it is never attained, then (TERM) in Setting NB is the statement "$A(E) = h(k(x, V))$ for some $V$, and $\operatorname{dist}(t_2, A(E)) = \Lambda$".

On cell 4 the theorem forces a definite picture.

**Corollary 9.82.4 (what (TERM) means in cell 4).** Let the data be in Setting NB and in cell 4, and let (TERM) hold at $F$.

1. There is $a \in E^{ac}$ with $\nu(t_2 - a) \ge \lambda_2$. So $\Lambda > \lambda_2$.
2. There is $b \in A(E) \setminus N_1$ with $\nu(t_2 - b) > \lambda_2$. So $A(E) \ne N_1$, and $[A(E) : N_1]$ is a positive power of $p$.
3. Let $c_r \in N_1$ with $\nu(t_2 - c_r)$ strictly increasing to $\lambda_2$. Then $(c_r)$ is a pCs in $N_1$, and each $b$ as in part 2 is a limit of $(c_r)$.

Status: a result of this project from the tnbc research notes, checked by the referee report on them, with the repair R6 of the report. It is relative to Theorem 9.4.10, through Theorem 9.82.3, the step $1 \Rightarrow 3$. Part 2 uses Ostrowski's defect formula [Kuh-book], as in the Setting of Section 9.21.

This statement is not in Lean.

*Proof.* (1) In cell 4, $t_2$ has the algebraic type over $E$, and $\lambda_2 < \infty$. If $\nu(t_2 - a) < \lambda_2$ for each $a \in E^{ac}$, then Lemma 9.6.1, part 2, with $L = E$, makes the type transcendental. So some $a \in E^{ac}$ has $\nu(t_2 - a) \ge \lambda_2$. By Theorem 9.82.3, condition 3, $\Lambda$ is not attained, so $\Lambda > \nu(t_2 - a) \ge \lambda_2$.

(2) Theorem 9.82.3, condition 2, applied to this $a$, gives $b \in A(E)$ with $\nu(t_2 - b) > \nu(t_2 - a) \ge \lambda_2$. By Lemma 9.24.15, $\operatorname{dist}(t_2, N_1) = \lambda_2$. The extension $N_1(t_2)/N_1$ is immediate, and $t_2 \notin N_1$, so the set $\nu(t_2 - N_1)$ has no largest element (Lemma 9.2.2, part 1). So $\nu(t_2 - c) < \lambda_2$ for each $c \in N_1$, and $b \notin N_1$. By Theorem 9.82.1, part (a), $A(E)/N_1$ is finite. It is immediate, and proper. For a finite extension of the henselian field $N_1$ with ramification index $e$ and residue degree $f$, the degree is $d\,e\,f$, where the defect $d$ is a power of $p$ [Kuh-book]. Here $e = f = 1$, so $[A(E) : N_1]$ is a power of $p$, and it is not $1$.

(3) The value $\lambda_2$ is a supremum that is not attained on $N_1$, so such $c_r$ exist. For $r < r'$ we have $\nu(c_{r'} - c_r) = \nu(t_2 - c_r)$, so $(c_r)$ is a pCs with the limit $t_2$. Since $\nu(t_2 - b) > \lambda_2 > \nu(t_2 - c_r)$, we get $\nu(b - c_r) = \nu(t_2 - c_r)$ for every $r$. So $b$ is a limit of $(c_r)$. $\square$

This is the picture of Test 2 (Example 9.4.18). There $\vartheta \in h(E(t_2)) \setminus h(E)$ is algebraic over $E$, so $h(E)$ is not relatively algebraically closed in $h(E(t_2))$. Corollary 9.82.4 says that on cell 4 of Setting NB, (TERM) holds only if this picture holds. Theorem 9.82.3 says what more it needs: the algebraic approximations of $t_2$ inside $N_2$ must beat every algebraic approximation over $E$.

### Part C. A new presentation of the data

Under FIN at $E$, Theorem 9.82.1 points to one presentation of $N_2$: the pair $(V, t_2)$ with $h(k(x, V)) = A(E)$. We now show that this presentation is again in Setting NB, and that (TERM) becomes a statement about its cell.

**Proposition 9.82.5 (the presentation by the relative closure).** Let the data be in Setting NB, and let FIN hold at $E$. Let $V$ be as in Theorem 9.82.1, part (a), so $A(E) = h(k(x, V))$ and $\operatorname{dist}(V, K_0) < \infty$. Put $E' = k(x, V)$, $F' = k(x, V, t_2)$ and $N'_1 = h(E')$.

1. $(x, V, t_2)$ are data of T5-R for $F'$, with $\lambda'_1 = \operatorname{dist}(V, K_0) < \infty$ and $\lambda'_2 = \operatorname{dist}(t_2, E') = \operatorname{dist}(t_2, A(E)) \le \Lambda$.
2. $h(F') = N_2$, and $F'$ has the same completion $\hat F$ as $F$.
3. (C) fails for $F'$, $F' \subseteq \operatorname{cl}(t_2)$, and $t_2 \notin \operatorname{cl}(V) = \operatorname{cl}(t_1)$. So the data $(x, V, t_2)$ are in Setting NB.
4. $N'_1 = A(E) = A(E')$. So the first level of $F'$ is relatively algebraically closed in $N_2$.
5. (TERM) holds at $F$ if and only if $F'$ lies in cell 2. If (TERM) fails at $F$, then $F'$ lies in cell 4.

Status: a result of this project from the tnbc research notes, checked by the referee report on them, with the repair R7 of the report. It is relative to Theorem 4.1.2 throughout, through the choice of $V$ by Proposition 9.24.26, part 2. In part 5 the direction from (TERM) to cell 2 is also relative to Theorem 9.4.10, through Theorem 9.82.1. The direction from cell 2 to (TERM) uses no further input.

This statement is not in Lean.

*Proof.* (2) By the step $2 \Rightarrow 3$ of Theorem 9.82.1, $h(k(x, V, t_2)) = N_2$. That step uses only $A(E) = h(k(x, V))$ and $t_1 \in A(E)$. A henselization of a field with a valuation of rank one lies in its completion (Lemma 3.57.1, part 1). So $N_2$ lies in the closure of $F'$, and this closure contains $F$, hence $\hat F$. Since $F' \subseteq N_2 \subseteq \hat F$, the closure of $F'$ is $\hat F$.

(1) By part 2 and Lemma 9.6.5, part 1, with $L = N_2$, the elements $x, V, t_2$ are algebraically independent over $k$, and $(x, V, t_2)$ are data of Target T5 for $F'$. The distance $\lambda'_1 = \operatorname{dist}(V, K_0)$ is finite by the choice of $V$. By Lemma 9.24.15, $\lambda'_2 = \operatorname{dist}(t_2, k(x, V)) = \operatorname{dist}(t_2, A(E))$, and this is at most $\Lambda < \infty$ by the Setting. So the data are data of T5-R.

(3) Let $W \in \hat F$ with $K_0(W)/K_0$ immediate. The field $L_W$ is complete with a valuation of rank one, so it is henselian. A henselian subfield of the big field that contains $F$ contains the henselization $h(F)$ taken in the big field. Indeed, $h(F)$ embeds over $F$ into the henselian field $L_W$, and the embedding into the big field over $F$ is unique, because the big field is henselian too ((H) of Section 9.37, [EP]). So $F \subseteq L_W$ gives $N_2 \subseteq L_W$, and $N_2 \subseteq L_W$ gives $F \subseteq L_W$. By part 2 the same holds for $F'$. So
$$F \subseteq L_W \iff N_2 \subseteq L_W \iff F' \subseteq L_W.$$
Since $\hat F' = \hat F$, condition (C) at $W$ holds for $F$ if and only if it holds for $F'$. So (C) fails for $F'$. The field $\operatorname{cl}(t_2)$ is closed and algebraically closed, and it contains $F$, so it contains $N_2 \supseteq F'$. The element $V$ lies in $A(E)$, so it is algebraic over $E$. The element $t_1$ lies in $A(E) = h(k(x, V))$, so it is algebraic over $k(x, V)$. So $K_0(V)^{ac} = E^{ac}$, and $\operatorname{cl}(V) = \operatorname{cl}(t_1)$. Since $t_2 \notin \operatorname{cl}(t_1)$, also $t_2 \notin \operatorname{cl}(V)$.

(4) The fields $E$ and $E'$ have the same algebraic closure. So an element of $N_2$ is algebraic over $E'$ if and only if it is algebraic over $E$, and $A(E') = A(E) = h(k(x, V)) = N'_1$. By part 2, $A(E')$ is computed in the same field $N_2 = h(F')$.

(5) Both $F$ and $F'$ have a finite first distance. So for both, (TERM) is (HGP), and (HGP) depends only on $(k, x, N_2)$, which is the same for both. Let (TERM) hold at $F$. Then it holds at $F'$. By Theorem 9.82.1 for $F'$, the element $t_2$ has the transcendental type over $A(E') = N'_1$, so over $E'$ by Lemma 9.24.15. With $\lambda'_1 < \infty$ this is cell 2 for $F'$. Conversely, let $F'$ lie in cell 2. Then $t_2$ is transcendental over $E'$ and of transcendental type over $E'$, so it is good over $E'$, and $N_2 = h(k(x, V, t_2))$. So $(V, t_2)$ is a henselian good pair, and (TERM) holds at $F$. Now let (TERM) fail at $F$. Then $F'$ is not in cell 1, since $\lambda'_1 < \infty$. It is not in cell 2, by what we just proved. It is not in cell 3, since there (HGP) holds by Proposition 9.24.18, part 2. So $F'$ lies in cell 4. $\square$

The proposition is consistent with Lemma 9.74.3, part 3. There a henselian presentation of a field of $(\mathrm O)_G$ in cell 2 or 3 gives a henselian good pair. Here, in Setting NB, there is one presentation to test, and its cell decides (TERM).

After the new presentation, the first level is relatively algebraically closed in $N_2$. Theorem 9.4.10, part A4, says that the transcendental type of $t_2$ over $E$ forces this. The question is whether the converse holds.

**Definition 9.82.6 ((Q-rac), (Q-rac)$_{(\mathrm O)}$ and FIN-nbc).**

1. (Q-rac) is the statement: for all data in Setting NB with $A(E) = N_1$, the element $t_2$ has the transcendental type over $E$.
2. A *field of the non-bi-closed part* is a field $F$ of (O1) whose data $(x, t_1, t_2)$ are not bi-closed. Its data lie in Setting NB (the Setting of Section 9.81). The swap of Theorem 9.11.10, part 5, keeps $x$, so every field of (O) with $\tau = 1$ whose data are not bi-closed is of this kind after the swap, with the same $x$.
3. (Q-rac)$_{(\mathrm O)}$ is the statement: let $F$ be a field of the non-bi-closed part, with the data $(x, t_1, t_2)$, and let $(x, V', t'_2)$ be data in Setting NB with the same $x$, with $h(k(x, V', t'_2)) = F^h$ and $A(k(x, V')) = h(k(x, V'))$. Then $t'_2$ has the transcendental type over $k(x, V')$.
4. FIN-nbc is the statement: FIN holds at $E$ for each field of the non-bi-closed part.
5. (TERM-nbc) is the statement: (TERM) holds at each field of the non-bi-closed part, that is, Question 9.81.14 has a positive answer.

Status: a definition of this project from the tnbc research notes, checked by the referee report on them, with the repair R1 of the report: the data in (Q-rac)$_{(\mathrm O)}$ keep the same $x$.

This statement is not in Lean.

For data in Setting NB with $A(E) = N_1$, (Q-rac) can fail only in cell 3 or cell 4, since $\lambda_1 < \infty$. In cell 3, (HGP) holds (Proposition 9.24.18, part 2), so Theorem 9.82.1 gives the transcendental type of $t_2$ over $A(E)$. If $A(E) = N_1$, this is the transcendental type over $E$ (Lemma 9.24.15), against cell 3. So no data in Setting NB and in cell 3 have $A(E) = N_1$. So, relative to Theorem 9.4.10, (Q-rac) says: no data in Setting NB and in cell 4 have $A(E) = N_1$. Example 9.4.18 shows that a field of cell 4 can have $A(E) \ne N_1$. (Q-rac) asks whether this must happen in cell 4 of Setting NB.

The same $x$ matters in part 3. (HGP) is a statement about $(k, x, N_2)$. If the presented data had another $x'$, then (HGP) for $(k, x, N_2)$ would say nothing about $(k, x', N_2)$.

**Corollary 9.82.7 (the exact form of (TERM-nbc)).** (TERM-nbc) holds if and only if FIN-nbc and (Q-rac)$_{(\mathrm O)}$ both hold.

Status: a result of this project from the tnbc research notes, checked by the referee report on them, with the repair R1 of the report. It is relative to Theorem 4.1.2 and to Theorem 9.4.10. It gives the exact form of Question 9.81.14.

This statement is not in Lean.

*Proof.* ($\Rightarrow$) Let (TERM-nbc) hold, and let $F$ be a field of the non-bi-closed part. Then $N_2 = F^h$ has a henselian good pair, and Proposition 9.81.8, part 4, gives FIN at $E$. So FIN-nbc holds. Now let $(x, V', t'_2)$ be data as in Definition 9.82.6, part 3, and put $F' = k(x, V', t'_2)$. Then $h(F') = N_2$ with the same $x$, so (HGP) holds for $F'$, that is, (TERM) holds at $F'$. By Theorem 9.82.1 for $F'$, the element $t'_2$ has the transcendental type over $A(k(x, V')) = h(k(x, V'))$, so over $k(x, V')$ by Lemma 9.24.15. So (Q-rac)$_{(\mathrm O)}$ holds.

($\Leftarrow$) Let FIN-nbc and (Q-rac)$_{(\mathrm O)}$ hold, and let $F$ be a field of the non-bi-closed part. Its data are in Setting NB, and FIN holds at $E$. Proposition 9.82.5 gives $V$ such that the data $(x, V, t_2)$ are in Setting NB, with the same $x$, with $h(k(x, V, t_2)) = F^h$ and $A(k(x, V)) = h(k(x, V))$. By (Q-rac)$_{(\mathrm O)}$, $t_2$ has the transcendental type over $k(x, V)$, so $F' = k(x, V, t_2)$ lies in cell 2. Proposition 9.82.5, part 5, gives (TERM) at $F$. $\square$

The corollary is a new presentation of (TERM-nbc), not a reduction to an easier statement. Under FIN-nbc, (Q-rac)$_{(\mathrm O)}$ is (TERM-nbc) for the presented data. Its value is that it locates the problem. After the new presentation the first level is the right one, $A(E)$, and only the type of $t_2$ over it is in question. Neither FIN-nbc nor (Q-rac)$_{(\mathrm O)}$ mentions algebraic maximality.

### Part D. Algebraic maximality and the gap to (S1)

Section 9.81 shows that in Setting NB, (S1)$_F$ is (TERM) together with the algebraic maximality of $A(E)$ (Corollary 9.81.9, part 2). Algebraic maximality is sufficient for (TERM) by a known argument, and it does not need Setting NB.

**Remark 9.82.8 (a maximal relative closure gives (TERM)).** Let the data be data of Target T5, and let $A(E) = h(k(x, V))$ for some $V \in N_2$. Assume that $A(E)$ is algebraically maximal. Then each $w \in N_2 \setminus A(E)$ is good over $A(E)$, and $(V, t_2)$ is a henselian good pair for $N_2$. So (HGP) holds.

Status: a remark of this project from the tnbc research notes, checked by the referee report on them, with the repair R8 of the report: it is Proposition 9.48.8, part (a), for the pair $(V, t_2)$, and it does not need Setting NB. It uses no outside input beyond [Kap42].

This statement is not in Lean.

Indeed, the step $2 \Rightarrow 3$ of Theorem 9.82.1 uses no hypothesis of Setting NB. So $N_2 = h(k(x, V, t_2))$, and $(V, t_2)$ is a pair of generators of $N_2$ with the first level $A(E)$ (Section 9.48). Each $w \in N_2 \setminus A(E)$ is transcendental over $A(E)$, because $A(E)$ is relatively algebraically closed in $N_2$. Proposition 9.48.8, part (a), with $(s_1, s_2) = (V, t_2)$ and $s = w$, gives the claim. The proof of Proposition 9.48.8, part (a), is the fact (K4) of Section 9.37 [Kap42]: a pCs of algebraic type without a limit gives a proper immediate algebraic extension.

Now put the results together, in Setting NB:

- (TERM) holds if and only if $A(E) = h(k(x, V))$ for some $V$ and $t_2$ has the transcendental type over $A(E)$ (Theorem 9.82.1);
- (S1)$_F$ holds if and only if FIN holds at $E$ and $A(E)$ is algebraically maximal (Corollary 9.81.10), if and only if (TERM) holds and $A(E)$ is algebraically maximal (Corollary 9.81.9, part 2);
- if $A(E) = h(k(x, V))$ is algebraically maximal, then $t_2$ has the transcendental type over $A(E)$ (Remark 9.82.8 and the Setting, since $t_2$ is not dense over $A(E)$).

So (TERM) and (S1)$_F$ agree on all data of Setting NB if and only if the following holds there: whenever $A(E) = h(k(x, V))$ and $t_2$ has the transcendental type over $A(E)$, the field $A(E)$ is algebraically maximal. Question 9.82.13 asks this.

Here is why it is hard. Assume that $A(E)$ is not algebraically maximal, and let $A(E)(\theta)/A(E)$ be a proper immediate algebraic extension, inside $\tilde\Omega$. One would like to find an element of $N_2$ of algebraic type over $A(E)$, against Corollary 9.82.2, part 3. But $\theta$ is algebraic over $E$, and Lemma 9.6.1, part 3, says that $t_2$ keeps its distance and its transcendental type over $A(E)(\theta)$. By Corollary 9.82.2, part 1, every element of $N_2 \setminus A(E)$ behaves like $t_2$. So no element of $N_2$ sees $\theta$ through its approximation. This is a heuristic, not a proof. The only further input of Setting NB is the pair of closure conditions $F \subseteq \operatorname{cl}(t_2)$ and $t_2 \notin \operatorname{cl}(t_1)$, with the failure of (C). We know no way to tie them to the immediate algebraic extensions of $A(E)$ that do not lie in $N_2$.

Two sufficient conditions of the same kind are already in the chapter. Corollary 9.76.6, part 4, gets (TERM)$_{(\mathrm O),\tau=1}$ from a positive answer to Question 9.59.26 and (S1)$_F$ on every field of (O) with $\tau = 1$. On the non-bi-closed part, (S1)$_F$ alone gives (TERM) (Theorem 9.81.7, part 5), with no use of Question 9.59.26, and Theorem 9.82.1 gives the exact condition there. Theorem 9.75.18 gets (TERM) in cell 4 from (FIRST) and (TOWER). In Setting NB the tower has length $0$ (Theorem 9.81.7, part 4), so its hypothesis there is (AM$_E$), which is again sufficient and not known to be necessary.

### Part E. An example outside Setting NB

Is the algebraic maximality of $A(E)$ forced by (TERM) for all data of T5-R? The next example says no. It uses the device of Example 9.9.6, a second coordinate with generic coefficients, over the base of Example 9.31.12, which is not algebraically maximal.

We use the Setting of Section 9.9 with $k = k_*$. So $p = 2$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $G = \mathbb{Q}\Gamma_0$, $H = k((u^{\Gamma_0}))$, the big field is $\mathbb{M} = k((u^G))$, $u_1 = u^1$, $u_2 = u^{\sqrt2}$, $K_0 = k(u_1, u_2)$, $x = (u_1, u_2)$ and $m = 2$. Also $\lambda = \sqrt2 - 1$, $\tau_n = u_1u^{-v_n}$ with $\nu(\tau_n) = s_n = 1 - \lambda^n$, and the $r_n$ are algebraically independent over $\mathbb{F}_2$. The Settings of Sections 9.21, 9.22 and 9.31 allow any algebraically closed $k$ of characteristic $2$, so Proposition 9.22.5 and Example 9.31.12 hold over $k_*$.

**Example 9.82.9 ((TERM) without a maximal relative closure).** Put
$$t_1 = Y' = \sum_{n \ge 1}u^{-\lambda^{2n}}, \qquad t_2 = y = \sum_{n \ge 1}r_n\tau_n, \qquad y_N = \sum_{n \le N}r_n\tau_n \in K_0,$$
$E = K_0(Y')$ and $F = K_0(Y', y)$. Then:

1. $Y'$ is transcendental over $K_0$, and $\lambda_1 = \operatorname{dist}(Y', K_0) = 0$. The field $N_1 = h(E) = L'$ is not algebraically maximal.
2. $\nu(y - a) < 1$ for each $a \in E^a$, $y$ is transcendental over $E$, and $y \notin \operatorname{cl}(Y')$. Also $\nu(y - y_N) = s_{N+1}$, and $\lambda_2 = \operatorname{dist}(y, E) = 1$.
3. $y$ has the transcendental type over $E$, and it is not dense over $E$.
4. $(x, Y', y)$ are data of T5-R in cell 2, and $t_2 \notin \operatorname{cl}(t_1)$.
5. $A(E) = N_1$. So FIN holds at $E$, and $A(E)$ is not algebraically maximal.
6. $(Y', y)$ is a henselian good pair for $N_2$, so (TERM) holds at $F$.
7. $(Y', y)$ is a generalized Hahn datum (Definition 9.37.1), with $\Gamma = \Gamma_0$ and $\mathbb{M}_\Gamma = \mathbb{M}$, and $F$ is its sharp field $F^\sharp$. The datum is not in regime (A).

Status: an example of this project from the tnbc research notes, checked by the referee report on them, with the repair R2 of the report: the big field is $k((u^G))$, and Lemma 9.9.1 replaces a direct proof of part 2. It is relative to Example 9.31.12 and Proposition 9.22.5, which have had no outside reading, to Lemma 9.9.1, whose part 1 cites [Kap42], and, in part 5, to Theorem 9.4.10. We do not decide $\tau(F)$. Example 9.94.5, part 2, decides the open questions: (C) fails, $\tau(F) = 2$, and so $F \not\subseteq \operatorname{cl}(t_2)$.

This statement is not in Lean.

*Proof.* (1) By Example 9.31.12, part 1, the numbers $\lambda^{2n}$ lie in $\Gamma_0$ and decrease strictly to $0$, and $Y'$ is transcendental over $K_0$. Proposition 9.22.5 with $\delta_n = \lambda^{2n}$ gives $\operatorname{dist}(Y', K_0) = 0$. Example 9.31.12, part 3, says that $L' = h(K_0(Y'))$ is not algebraically maximal. Note that $\nu(Y') = -\lambda^2 < 0 = \lambda_1$, as the Setting of Section 9.24 requires.

(2) The coefficients of $Y'$ are $1$, so $k_S = \overline{\mathbb{F}}_2$ for $S = \{Y'\}$. The series $y$ has the support $\{s_n\}$, with the coefficient $r_n$ at $s_n$, and the $s_n$ lie in $\Gamma_0 \subseteq G$ and increase strictly to $1$. The $r_n$ are algebraically independent over $\mathbb{F}_2$, so also over its algebraic closure $\overline{\mathbb{F}}_2$. Lemma 9.9.1, part 3, with $S = \{Y'\}$, $\theta = y$, $e_n = s_n$ and the limit $1$, gives $\nu(y - a) < 1$ for each $a \in K_0(Y')^a$, the transcendence of $y$ over $K_0(Y') = E$, and $y \notin \operatorname{cl}(Y')$. The tail $y - y_N$ has the first term $r_{N+1}\tau_{N+1}$, so $\nu(y - y_N) = s_{N+1}$. These values increase to $1$, so $\operatorname{dist}(y, K_0) \ge 1$, and $\operatorname{dist}(y, E) \ge 1$. With the bound on $E \subseteq E^a$, $\operatorname{dist}(y, E) = 1$.

(3) By part 2, $\operatorname{dist}(y, E) = 1 < \infty$, so $y$ is not dense over $E$, and $\nu(y - a) < 1$ for each $a \in \mathbb{M}$ algebraic over $E$. Lemma 9.6.1, part 2, with $\Omega' = \mathbb{M}$, gives the transcendental type of $y$ over $E$.

(4) The field $F$ lies in $H$, which has the value group $\Gamma_0$ and the residue field $k$. So $F/K_0$ is immediate. The values $\nu(u_1) = 1$ and $\nu(u_2) = \sqrt2$ are linearly independent over $\mathbb{Q}$, and $u_1, u_2, Y', y$ are algebraically independent over $k$ by parts 1 and 2. So $(x, Y', y)$ are data of Target T5 with $m = 2$, as in Example 9.9.6, part 1. By part 2, $\lambda_2 = 1 < \infty$, so these are data of T5-R. By parts 1 and 3, $\lambda_1 < \infty$ and $t_2$ has the transcendental type over $E$, so $F$ lies in cell 2. Part 2 gives $t_2 \notin \operatorname{cl}(t_1)$.

(5) Apply Theorem 9.4.10 with $H = N_2$, the subfield $E$ and $\eta = y$. By parts 2 and 3, $y$ is transcendental over $E$, of transcendental type over $E$, and not dense over $E$. Part A4 says that $N_1 = h(E)$ is relatively algebraically closed in $h(E(y)) = N_2$. So $A(E) = N_1$, and $[A(E) : N_1] = 1$. By part 1, $A(E)$ is not algebraically maximal.

(6) The element $y$ is transcendental over $E = k(x, Y')$ and good over $E$ by part 3, and $N_2 = h(k(x, Y', y))$. So Definition 9.24.17, part 1, holds. (HGP) gives (TERM).

(7) We check Definition 9.37.1. Part 1: $Y' = \sum_nu^{-\lambda^{2n}}$ has the coefficients $1 \in k^\times$, and its exponents $-\lambda^{2n}$ lie in $\Gamma_0$ and increase strictly to $0 \le 0$. Part 2: $\nu(y) = s_1 = 2 - \sqrt2 > 0$. Part 3: $Y'$ and $y$ are algebraically independent over $K_0$ by parts 1 and 2, and $K_0(Y', y) = F$ is immediate over $K_0$ by part 4. The sharp field is $K_0(Y', y) = F$, with the data $(x, Y', y)$. By part 3, $y$ is of transcendental type over $B = K_0(Y')$, so the datum is not in regime (A). $\square$

The example shows that, for data of T5-R in general, FIN at $E$ and (HGP) do not imply that $A(E)$ is algebraically maximal. The defect of $N_1$ here is purely inseparable: $P'^2 = u_1Y'$ in Example 9.31.12, part 2. No Artin-Schreier extension is needed. So the sufficient condition of Remark 9.82.8 is not necessary for (HGP) in general.

The example is not known to lie in Setting NB. It has $t_2 \notin \operatorname{cl}(t_1)$. We do not decide whether $F \subseteq \operatorname{cl}(t_2)$, that is, whether $t_1 \in \operatorname{cl}(t_2)$, or whether (C) fails. It lies in cell 2, not in cell 4. So a proof that (TERM) forces $A(E)$ to be algebraically maximal in Setting NB must use $F \subseteq \operatorname{cl}(t_2)$, the failure of (C), or the membership in (O). One expects $\tau(F) = 2$, since nothing ties the coefficients of $Y'$ to the generic coefficients of $y$. This is a heuristic. If $\tau(F) = 2$, the example agrees with Theorem 9.37.7, part 3, which puts the sharp field of a datum not in regime (A) in cell 2.

The same device answers a point that Example 9.76.5 leaves open. That example assumes that the second element $z$ of a generalized Hahn datum over an algebraically maximal base has a finite distance to $K_0(Y)$, and it does not show that such $z$ exists.

**Remark 9.82.10 (instances of Example 9.76.5).** Use the Setting of Section 9.37. Let $Y$ be as in case (a) or case (b) of Example 9.76.5. So $h(K_0(Y))$ is algebraically maximal. Let $k_Y$ be the algebraic closure in $k$ of the field generated over $\mathbb{F}_p$ by the coefficients of $Y$. Assume that $k$ has infinite transcendence degree over $k_Y$. Choose $\alpha_1, \alpha_2, \ldots \in k$ algebraically independent over $k_Y$, and choose $\mu_n \in \Gamma$ with $0 < \mu_1 < \mu_2 < \cdots$ and a finite limit $\Lambda_0$. Put
$$z = \sum_{n \ge 1}\alpha_nu^{\mu_n} \in H.$$
Then $(Y, z)$ is a generalized Hahn datum, $\operatorname{dist}(z, K_0(Y)) = \Lambda_0 < \infty$, and the datum is not in regime (A). So the hypotheses of Example 9.76.5 hold, and its conclusions hold for $(Y, z)$. Both cases (a) and (b) have such instances, for each algebraically closed $k$ of infinite transcendence degree over $k_Y$.

Status: a result of this project. It comes from the referee report on the tnbc research notes, which proposes it and asks for a check against Definition 9.37.1. This section gives that check. It is relative to Lemma 9.9.1, whose part 1 cites [Kap42], in the form of Remark 9.53.17.

This statement is not in Lean.

*Proof.* The elements $\mu_n$ exist. By Definition 9.37.1, part 1, the exponents of $Y$ form a strictly increasing sequence in $\Gamma$ with a finite limit. So $\Gamma$ is not discrete, and a subgroup of $\mathbb{R}$ that is not discrete is dense in $\mathbb{R}$. The support of $z$ is well ordered, so $z \in H = k((u^\Gamma))$.

We check Definition 9.37.1. Part 1 holds for $Y$ by the hypothesis of Example 9.76.5. Part 2: $\nu(z) = \mu_1 > 0$. Part 3: $Y$ is transcendental over $K_0$. In case (a) this is in Corollary 9.41.5, part 3. In case (b) the coefficients of $Y$ are algebraically independent over $\mathbb{F}_p$ (Definition 9.57.1), so Lemma 9.9.1, part 3, in the form of Remark 9.53.17, with $S = \emptyset$, gives it. Now apply Lemma 9.9.1, part 3, in the form of Remark 9.53.17, with $S = \{Y\}$, so $k_S = k_Y$, with $\theta = z$, $e_n = \mu_n \in \Gamma \subseteq \mathbb{Q}\Gamma$ and the limit $\Lambda_0$. The coefficients $\alpha_n$ are algebraically independent over $k_Y$. So $\nu(z - a) < \Lambda_0$ for each $a \in K_0(Y)^{ac}$, and $z$ is transcendental over $K_0(Y)$. So $Y$ and $z$ are algebraically independent over $K_0$. The field $K_0(Y, z)$ lies in $H$, which has the value group $\Gamma$ and the residue field $k$, so it is immediate over $K_0$. So $(Y, z)$ is a generalized Hahn datum.

The monomial $u^{\mu}$ with $\mu \in \Gamma$ is a Laurent monomial in $x$ under the monomial embedding, so the partial sums $z_N = \sum_{n \le N}\alpha_nu^{\mu_n}$ lie in $K_0$. Also $\nu(z - z_N) = \mu_{N+1}$, which increases to $\Lambda_0$. So $\operatorname{dist}(z, K_0(Y)) \ge \Lambda_0$. The bound above gives $\operatorname{dist}(z, K_0(Y)) \le \Lambda_0$. So $\operatorname{dist}(z, K_0(Y)) = \Lambda_0 < \infty$. Lemma 9.6.1, part 2, with $\Omega' = \mathbb{M}_\Gamma$, gives the transcendental type of $z$ over $K_0(Y)$, so the datum is not in regime (A).

The base keeps its property over the larger $k$. Corollary 9.41.5, part 3, holds for every algebraically closed $k$ and all coefficients $c_n \in k^\times$. Condition (GEN) is a condition on the $c_n$ over $\mathbb{F}_p$, and Corollary 9.57.5, part 1, holds for every algebraically closed $k$ on which (GEN) can hold. So $h(K_0(Y))$ is algebraically maximal in both cases. $\square$

The caveat matters. Over a small field of constants the device gives nothing. For example, for the series E5 of Example 9.33.38 over $k = \overline{\mathbb{F}}_3$, all coefficients lie in $\overline{\mathbb{F}}_3$, and Lemma 9.9.1 gives no bound. So for a given $Y$ and a given $k$, the existence of $z$ with $\operatorname{dist}(z, K_0(Y)) < \infty$ stays open. Remark 9.82.10 changes no open statement of the chapter. It removes the doubt that Example 9.76.5 has instances at all. We do not decide $\tau(F^\sharp)$ for these instances.

### Part F. Where a counterexample would have to come from

A counterexample to (TERM-nbc) is a field of the non-bi-closed part where (HGP) fails. By Corollary 9.82.7, it either fails FIN at $E$, or, after the new presentation of Proposition 9.82.5, it is a field of cell 4 in Setting NB with $A(E) = N_1$, a counterexample to (Q-rac)$_{(\mathrm O)}$. We collect what the chapter knows about both cases.

The failure of FIN at $E$ does occur in Setting NB. The field $F_{ex}$ lies in Setting NB with no swap (Theorem 9.81.13), and FIN fails at its $E$ (Theorem 9.71.8, part 5). So $F_{ex}^h$ has no henselian good pair. This is Theorem 9.79.2: its hypotheses (i) to (iii) are Setting NB, and its hypothesis (iv) is the failure of FIN at $E$. Proposition 9.81.8 is the lemma that packages the same route.

The field $F_{ex}$ lies in (O) if and only if M($F_{ex}$) fails (Corollary 9.71.11, part 3). If it lies in (O), it is a field of the non-bi-closed part: it has $\tau = 1$, $F_{ex} \subseteq \operatorname{cl}(t_2)$, and its data are not bi-closed. So FIN-nbc implies M($F_{ex}$), and so does (TERM-nbc). The second implication is Corollary 9.79.5, part 3, and both are in Theorem 9.81.13, part 6.

The algebraically maximal bases of the chapter sit on the positive side. The bases $h(K_0(Y))$ of Corollary 9.41.5, part 3, and of Corollary 9.57.5, part 1, are algebraically maximal. For a generalized Hahn datum over them, $F^\flat$ lies in cell 3, so it is not in (O). M holds for $F^\flat$ and for $F^\sharp$, and neither lies in (O2) (Corollary 9.41.5, part 5, and Corollary 9.57.5, part 2). For the sharp data the first level $h(K_0(Y))$ plays the role of $A(E)$ in Remark 9.82.8, and $(Y, z)$ is a henselian good pair (Example 9.76.5, part 3).

The bases that are not algebraically maximal are those of Example 9.31.12, of Proposition 9.33.30 with $|R| = 1$, and of Theorem 9.61.13, part 1, the bases with an Artin-Schreier root. They give candidates for $A(E)$ that are not algebraically maximal. Example 9.82.9 shows that over the first of them (HGP) can still hold, in cell 2.

What a counterexample would need is out of reach with the present tools. This paragraph is a heuristic. Membership in (O) asks for the absence of every datum of Theorem 9.4.6, and we know no criterion for it short of M. Setting NB asks for an exchange failure, $t_1 \in \operatorname{cl}(t_2)$ with $t_2 \notin \operatorname{cl}(t_1)$, and the only known one is $F_{ex}$ (Theorem 9.71.8), where FIN already fails. A counterexample to (Q-rac) would need a field of cell 4 in Setting NB with $A(E) = N_1$. We know no field of cell 4 with $A(E) = N_1$, in Setting NB or outside it, and Test 2 (Example 9.4.18) shows the opposite picture.

**Remark 9.82.11 ((NAM) and Section 9.5).** The statement (NAM) is Question 9.7.4, part 2. It asks whether $h(k(x, V))$ always has a proper finite separable immediate extension. It has the answer no: the fields $h(k(u_1, u_2, w))$ of Corollary 9.31.7 and $h(K_0(Y))$ of Corollary 9.41.5, part 3, and of Corollary 9.57.5, part 1, are algebraically maximal, while their generators are transcendental over $K_0$, immediate and of finite distance. Section 9.81 records this, and so does the Status of Question 9.7.4. Proposition 9.5.13 assumes (NAM) to get (IT') for $N_1$. So it is conditional on a statement that is false in general, and for these base fields its hypothesis fails. Section 9.5 still calls (NAM) open, in the Status of Proposition 9.5.13 and in its closing list. That text was written before the answer was known. We leave Section 9.5 as it is, and the Status of Question 9.7.4 is the current record.

Status: a remark of this project from the tnbc research notes, checked by the referee report on them, with the repair R4 of the report: the finding goes into this remark and into the Status of Question 9.7.4, and Section 9.5 is not edited.

This statement is not in Lean.

### Part G. The questions

Two questions isolate what is left on the non-bi-closed part, after FIN at $E$.

**Question 9.82.12 ((Q-rac)$_{(\mathrm O)}$).** Does (Q-rac)$_{(\mathrm O)}$ of Definition 9.82.6 hold? That is: let $F$ be a field of the non-bi-closed part, and let $(x, V', t'_2)$ be data in Setting NB, with the same $x$, with $h(k(x, V', t'_2)) = F^h$ and $A(k(x, V')) = h(k(x, V'))$. Does $t'_2$ have the transcendental type over $k(x, V')$? More generally, does (Q-rac) hold on all of Setting NB?

Status: open. A question of this project from the tnbc research notes, checked by the referee report on them, with the repair R1 of the report.

This statement is not in Lean.

Under FIN-nbc, a positive answer is the same as (TERM-nbc) (Corollary 9.82.7). So the question is not easier than (TERM-nbc). It asks for the converse of Theorem 9.4.10, part A4, in Setting NB. A positive answer together with FIN-nbc implies M($F_{ex}$).

**Question 9.82.13 ((TERM) and algebraic maximality).** Let the data be in Setting NB, and let (TERM) hold at $F$. Is $A(E)$ algebraically maximal? Equivalently, do (TERM) and (S1)$_F$ agree on all data of Setting NB?

Status: open. A question of this project from the tnbc research notes, checked by the referee report on them.

This statement is not in Lean.

The equivalence of the two forms is Corollary 9.81.9, part 2. The question makes explicit the finer question after Question 9.81.14, which asks whether (TERM) forces $A(E)$ to be separable-algebraically maximal. The two are the same. Under (TERM), $A(E) = E_V$ for some $V$ (Theorem 9.82.1). If $E_V$ is separable-algebraically maximal, then $V$ satisfies (i), and Theorem 9.81.7, the step (b) $\Rightarrow$ (c), makes $A(E)$ algebraically maximal. Example 9.82.9 shows that the answer is no for data of T5-R in general. So a positive answer must use $F \subseteq \operatorname{cl}(t_2)$, the failure of (C), or the membership in (O). On the non-bi-closed part, a positive answer together with (TERM-nbc) gives (S1)$_F$ there, and (TERM-nbc) alone implies M($F_{ex}$).

### What stays open

1. (TERM-nbc), Question 9.81.14, in the exact form of Corollary 9.82.7: FIN-nbc together with (Q-rac)$_{(\mathrm O)}$.
2. FIN-nbc. It is necessary for (TERM-nbc) (Proposition 9.81.8), and it implies M($F_{ex}$).
3. (Q-rac) and (Q-rac)$_{(\mathrm O)}$, Question 9.82.12. We know no field of cell 4 with $A(E) = N_1$.
4. Question 9.82.13: does (TERM) force $A(E)$ to be algebraically maximal in Setting NB?
5. Whether $\Lambda = \operatorname{dist}(t_2, E^{ac})$ can be attained on $E^{ac}$ in Setting NB. If it never is, condition 3 of Theorem 9.82.3 becomes "$A(E) = h(k(x, V))$ and $\operatorname{dist}(t_2, A(E)) = \Lambda$".
6. Whether Example 9.82.9 can be moved into cell 4 or into Setting NB, with FIN at $E$ and a relative closure $A(E)$ that is not algebraically maximal.

### Exercises

1. Let the data be in Setting NB. Show that $\lambda_2 \le \operatorname{dist}(t_2, A(E)) \le \Lambda < \infty$. *Hint:* $E \subseteq A(E) \subseteq E^{ac}$, and $\operatorname{cl}(t_1)$ is the closure of $E^{ac}$ (Definition 9.8.1).
2. Show that the step $2 \Rightarrow 3$ of Theorem 9.82.1 holds for all data of Target T5, with no hypothesis of Setting NB. *Hint:* the proof uses only $t_1 \in A(E)$ and that $A(E)$ is algebraic over $E$. Compare with Corollary 9.24.27.
3. Let the data be in Setting NB and in cell 3. Show directly that (TERM) holds and that $t_2$ has the transcendental type over $A(E)$, relative to Theorem 9.4.10. Conclude that $A(E) \ne N_1$ in cell 3 of Setting NB. *Hint:* Proposition 9.24.18, part 2, Theorem 9.82.1, and Lemma 9.24.15 for the type over $E$.
4. In Corollary 9.82.4, show that $\nu(c_{r'} - c_r) = \nu(t_2 - c_r)$ for $r < r'$. *Hint:* $\nu(t_2 - c_{r'}) > \nu(t_2 - c_r)$.
5. In Example 9.82.9, compute $\nu(y)$, $\nu(y - y_1)$ and $\nu(y - y_2)$. *Hint:* $\lambda^2 = 3 - 2\sqrt2$ and $\lambda^3 = 5\sqrt2 - 7$. The answers are $2 - \sqrt2$, $2\sqrt2 - 2$ and $8 - 5\sqrt2$.
6. In Example 9.82.9, let $P'$ be as in Example 9.31.12, part 2. Show that $P' \notin N_2$. So the proper immediate extension $N_1(P')$ of $N_1$ does not lie in $N_2$. *Hint:* $P'$ is algebraic over $E$, and $A(E) = N_1$ by part 5 of the example.
7. In Remark 9.82.10, show that the monomial $u^\mu$ with $\mu \in \Gamma$ lies in $K_0$. *Hint:* $\Gamma = \bigoplus_i\mathbb{Z}\gamma_i$, and the monomial embedding sends $x_i$ to $u^{\gamma_i}$.
8. Let the data be in Setting NB with FIN at $E$, and let $V$ and $F'$ be as in Proposition 9.82.5. Show that $\operatorname{cl}(V) = \operatorname{cl}(t_1)$ directly from Lemma 9.8.2. *Hint:* $K_0(V)^{ac} = K_0(t_1)^{ac}$.

### What this section does not prove

1. It does not decide (TERM-nbc), FIN-nbc, (Q-rac) or Question 9.82.13 on any field of (O).
2. It does not decide M($F_{ex}$).
3. It does not decide whether $\Lambda$ can be attained in Setting NB.
4. It does not put Example 9.82.9 into Setting NB or into cell 4, and it does not decide $\tau$ for that example or for the instances of Remark 9.82.10.
5. It does not decide, for a given $Y$ and a given small field of constants, whether Example 9.76.5 has an instance.
6. It does not formalize any of its statements in Lean.

### The next step

The non-bi-closed part of (O1) now has two leaves after the new presentation: FIN at $E$, and the type of $t_2$ over a relatively algebraically closed first level. FIN at $E$ on this part implies M($F_{ex}$). So a proof of it must prove M($F_{ex}$) on the way, and Sections 9.83 to 9.85 take the direct route to M($F_{ex}$): the Jacobian criterion for bases of the exchange field (Section 9.83), M along value-transcendental adjunctions and the padding of $F_{ex}$ (Section 9.84), and the $p$-degree against flags and M along towers at $F_{ex}$ (Section 9.85). For (Q-rac), a first test case would be any field of cell 4 with $A(E) = N_1$, in Setting NB or outside it. None is known. A search for one should start from the bases that are not algebraically maximal, as in Example 9.82.9, and look for a second coordinate of algebraic type whose approximations stay outside $N_2$.

### Status

- Theorems 9.82.1 and 9.82.3, Corollaries 9.82.2, 9.82.4 and 9.82.7, Proposition 9.82.5, Definition 9.82.6, Remarks 9.82.8 and 9.82.11, Example 9.82.9 and Questions 9.82.12 and 9.82.13 are results of this project from the tnbc research notes, checked by the referee report on them. We apply its repairs R1 (Definition 9.82.6 and Corollary 9.82.7), R2 (Example 9.82.9), R3 (Part F), R4 (Remark 9.82.11), R5 (the numbering), R6 (the Status lines of Theorems 9.82.1 and 9.82.3 and Corollary 9.82.4), R7 (Proposition 9.82.5, part 3), R8 (Remark 9.82.8), R9 (Part F) and R10 (Part D).
- Remark 9.82.10 comes from the referee report on the tnbc research notes. The report proposed it without a full check against Definition 9.37.1. This section gives that check.
- Left out: a second proof of Corollary 9.79.5, part 1, that the notes give as new. By R3 it is the route of Theorem 9.79.2. Also left out: a remark of the notes on a classification of defect extensions of degree $p$, which the heuristic of Part D does not need (R10).
- Relativity: Theorem 9.4.10 enters through Proposition 9.81.8 and through part A3, in the step $1 \Rightarrow 2$ of Theorem 9.82.1, in Corollary 9.82.2, in the step $1 \Rightarrow 3$ of Theorem 9.82.3, in Corollary 9.82.4, in part 5 of Proposition 9.82.5, in Corollary 9.82.7, and in part 5 of Example 9.82.9. Theorem 4.1.2 enters through Proposition 9.24.26, part 2, in the converse half of Theorem 9.82.1, part (a), in Proposition 9.82.5 and in Corollary 9.82.7. Proposition 9.8.6 enters through Theorem 9.81.3, wherever $\lambda_1 < \infty$ is used. Lemma 9.9.1, whose part 1 cites [Kap42], enters in Example 9.82.9 and Remark 9.82.10.
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section rests on one observation. In Setting NB every henselian good pair has the first level $A(E)$ (Proposition 9.81.8), and part A3 of Theorem 9.4.10 then makes every element of $N_2$ outside $A(E)$ behave like the second coordinate. So the choice of the second coordinate does not matter, and $t_2$ will do. What is left is a statement about one field, $A(E)$, and one element, $t_2$. The example of Part E shows that this statement does not force algebraic maximality without the closure conditions of Setting NB.

- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: henselizations are immediate and minimal, they embed uniquely into henselian extensions, and a finite extension of a henselian field is henselian, in Theorem 9.82.1 and Proposition 9.82.5.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: a pCs of algebraic type without a limit gives a proper immediate algebraic extension, through Proposition 9.48.8, in Remark 9.82.8; Hahn fields over algebraically closed fields with divisible value groups are algebraically closed, through Lemma 9.9.1, in Example 9.82.9 and Remark 9.82.10.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Ostrowski's defect formula, in Corollary 9.82.4.
- [KV14] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: through Theorem 9.4.10, in Theorem 9.82.1, Corollary 9.82.2 and Example 9.82.9.
- [Te] M. Temkin, Topological transcendence degree, arXiv 1610.09162. Used: the language of topological closures, through Lemma 9.8.2, throughout.
