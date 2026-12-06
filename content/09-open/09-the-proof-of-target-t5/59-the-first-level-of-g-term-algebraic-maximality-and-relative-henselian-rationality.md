---
title: "The first level of G-TERM': algebraic maximality and relative henselian rationality"
nodes: []
sources: [ER2, Kap42, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The first level of G-TERM': algebraic maximality and relative henselian rationality

Question 9.48.12 asks for a pair of generators $(s_1, s_2)$ of $N_2$ whose first level $N' = h(k(x, s_1))$ satisfies two conditions: (i) $N'$ is separable-algebraically maximal, and (ii) $N_2 = h(N'(s))$ for some $s \in N_2$. We call this statement G-TERM'. A positive answer gives a henselian good pair, and so the termination (TERM) of Definition 9.24.17 (Proposition 9.48.9). This section studies the two conditions one at a time. Condition (i) is about the first coordinate $s_1$ alone. Condition (ii) is a relative form of henselian rationality over $N'$.

Section 9.60 shows that no field of (O2) has a henselian good pair (Corollary 9.60.7, part 3). So Question 9.48.12 has a negative answer on each field of (O2). Relative to Lemma 2.6.11, it also has a negative answer at the field $F_{ex}$ of Section 9.71, which has $\tau = 1$ (Proposition 9.79.13, part 6). Theorem 9.81.13, part 3, removes this relativity: no first coordinate of $F_{ex}$ satisfies (i), so the answer at $F_{ex}$ is negative without Lemma 2.6.11. This fixes the scope of the present section. We study condition (i) alone, on every cell. We study G-TERM' as a route to (TERM) when $\tau(F) = 1$, which includes (O1), and when $\tau(F) = 2$ outside (O2). On (O2) we draw the contrapositive: each sufficient condition for (ii) that we prove must fail there (Corollary 9.59.23). Whether (O2) is empty is open.

The first main result is about condition (i). Let $s_1 \in N_2$ have a finite distance to $K_0$. Then $N'$ is separable-algebraically maximal if and only if it is algebraically maximal (Corollary 9.59.5). When $\tau(F) = 2$, every first coordinate has a finite distance (Theorem 9.59.4). So for these first levels the separable case of Proposition 9.48.8 needs no input from Lemma 2.6.11, and the same holds for Proposition 9.48.9 and for the sufficiency in Question 9.48.12. The proof uses Kaplansky's theorem, the Artin-Schreier defect of Theorem 9.44.2, and the $p$-degree of the completion (Corollary 9.24.8).

The second group of results says which first coordinates can satisfy (i). On cell 4, the first member of a generating pair of $F$ never does (Proposition 9.59.8). In Setting H of Section 3.60, a $p$-th power never does (Proposition 9.59.10). On the other hand, a henselian good pair can have a first level that is not separable-algebraically maximal (Remark 9.59.11). So G-TERM' is narrower than (TERM).

The third group is about condition (ii). Condition (ii) is equivalent to henselian rationality over $N'$ of a function field of transcendence degree 1 (Proposition 9.59.14). Kuhlmann's descent along tame extensions (Theorem 2.6.8) applies to it. Over an algebraically maximal first level, defect steps of degree $p$ form with a point keep the first level and the frame (Proposition 9.59.20). From this we get a criterion for (ii) under two named hypotheses, (AM-tame) and (DEG-p) (Theorem 9.59.22). (AM-tame) always holds (Theorem 9.70.3). (DEG-p) is open.

Section 9.6 lists obstructions (O0) to (O4) in Question 9.6.18. They are not the classes (O1) and (O2) of cell 4. To avoid the clash, in this section we call the obstructions of Question 9.6.18 (Ob0) to (Ob4). So (Ob$j$) is the item (O$j$) of Question 9.6.18, for $j = 0, \dots, 4$. The names (O), (O1) and (O2) always mean the classes of cell 4.

### Setting

The field $k$ is algebraically closed of characteristic $p > 0$. Let $(F, \nu, x, t_1, t_2)$ be data of Target T5 (Definition 9.1.1) with $m \ge 1$. We put $K_0 = k(x)$, $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$, $E = K_0(t_1)$, $\lambda_1 = \operatorname{dist}(t_1, K_0)$ and $\lambda_2 = \operatorname{dist}(t_2, E)$.

Fields. $\tilde\Omega$ is an algebraic closure of $\hat F$, with the unique extension of $\nu$. Its completion $\mathbb{M}_0$ is complete and algebraically closed, so it is a big field in the sense of Section 9.8. For a subfield $B$ of $\tilde\Omega$ we write $h(B)$ for its henselization inside $\tilde\Omega$. A henselization is a separable algebraic and immediate extension (fact (a) of Section 3.45). We put $N_1 = h(K_0(t_1))$ and $N_2 = h(F)$. For a subfield $B$ of $\mathbb{M}_0$ we write $\hat B$ for its closure in $\mathbb{M}_0$. This is a copy of the completion of $B$.

Immediacy. $N_2$ is immediate over $K_0$ (Lemma 9.1.2, part 2). So each field between $K_0$ and $N_2$ has the value group $\Gamma$ and the residue field $k$. We use this fact all the time without a new reference.

First levels. For $z \in \tilde\Omega$ we put $E_z = h(k(x, z))$. A *pair of generators* of $N_2$ is a pair $(s_1, s_2)$ of elements of $N_2$ with $N_2 = h(k(x, s_1, s_2))$, and $N' = E_{s_1}$ is its *first level* (Section 9.48). Then $(x, s_1, s_2)$ are data of Target T5 for $k(x, s_1, s_2)$ (Lemma 9.6.5, part 1). For any $s_1 \in N_2$ that is transcendental over $K_0$ we also call $E_{s_1}$ the first level of $s_1$.

Maximality. A valued field $N$ is *algebraically maximal* if it has no proper immediate algebraic extension. It is *separable-algebraically maximal* if it has no proper immediate separable algebraic extension (Definition 2.6.1). It is *p.i.-maximal* if it has no proper immediate purely inseparable extension (Section 9.48).

Distances and types. For $y$ and a subfield $B$ of $\mathbb{M}_0$ we put $\operatorname{dist}(y, B) = \sup\nu(y - B)$. The approximation type and pseudo Cauchy sequences are as in Definition 3.58.2 and Lemma 3.58.4. An element $y$ is *good* over $B$ if $\operatorname{dist}(y, B) = \infty$ (then $y$ is *dense* over $B$) or the approximation type of $y$ over $B$ is transcendental. Goodness and the distance are the same over $B$ and over $h(B)$ (Lemma 9.24.15). T-elements and t-coordinates are as in Definition 9.26.2, and frames are as in Definition 9.32.1. A *henselian good pair* for $N_2$ and the statement (TERM) are as in Definition 9.24.17.

Defect steps and partners. Let $L \subseteq \tilde\Omega$ be a henselian field, and let $\wp(X) = X^p - X$. A *defect step* over $L$ is an equation $\wp(\theta) = g$ with $g \in L$ such that $[L(\theta) : L] = p$ and $L(\theta)/L$ is immediate. Its *class* is $[g]_L = g + \wp(L)$. Let $L$ be immediate over $K_0$. An element $z \in L$ is a *partner* of the step if there is $\theta'$ with $\theta' - \theta \in L$ and $L(\theta) = h(k(x, z, \theta'))$. For $L = N_2$ this is the partner of Section 9.43, and over $k(y)$ it is the partner of Definition 9.49.1, part 6. The $E$-points of a representative are as in Lemma 9.45.2, and the unattained obstruction is as in Definition 9.35.1, part 2.

Cells and classes. The cells are those of Section 9.1. A field in cell 4 has $\lambda_1 < \infty$, and it has no good pair $(u, v)$ in $F$ with $F = k(x, u, v)$, where good means that $v$ is good over $k(x, u)$. The invariant $\tau(F)$ is that of Definition 9.8.1. The class (O) is that of Definition 9.10.15. Its part (O2) consists of the fields of (O) with $\tau(F) = 2$ (Theorem 9.11.17), and its part (O1) consists of the fields of (O) with $\tau(F) = 1$ (Section 9.13).

G-TERM'. Let $s_1 \in N_2$ be transcendental over $K_0$, and put $N' = E_{s_1}$. We consider two conditions on $s_1$.

- (i) $N'$ is separable-algebraically maximal.
- (ii) $N_2 = h(N'(s))$ for some $s \in N_2$.

Question 9.48.12 asks for a pair of generators whose first member satisfies (i) and (ii). Proposition 9.59.6 shows that this is the same as an element $s_1 \in N_2$ with (i) and (ii).

Finite distances. Several results need finite distances. We say that $s_1$ satisfies (FD) if the following hold.

- $\lambda_1 < \infty$.
- $\operatorname{dist}(s_1, K_0) < \infty$.
- $\operatorname{dist}(t, k(x, s_1)) < \infty$ for each $t \in \{t_1, t_2\}$ that is transcendental over $k(x, s_1)$.

If $\tau(F) = 2$, then every $s_1 \in N_2$ that is transcendental over $K_0$ satisfies (FD). This is Theorem 9.59.4, part 2, applied to $s_1$ and to $t_1$. More generally (FD) holds for every such $s_1$ wherever (C) fails, with any $\tau$ (Theorem 9.81.3).

We use the fact (HA) of the Setting of Section 9.24: if $A$ is a subfield of $\tilde\Omega$ and $\beta$ is algebraic over $A$, then $h(A)(\beta) = h(A(\beta))$.

### Part A. Immediate algebraic elements and Kaplansky's argument

The first two lemmas show that, over a separable-algebraically maximal first level, an immediate algebraic element can only be a dense purely inseparable element. The third lemma is Kaplansky's argument, in the form of the proof of Proposition 9.48.8, part (a).

**Lemma 9.59.1 ($p$-th roots in a field where a $p$-basis stays $p$-independent).** Let $L$ be a field of characteristic $p$ with a finite $p$-basis $B$. Let $\hat L$ be a field that contains $L$, and assume that $B$ is $p$-independent in $\hat L$. Then $\hat L \cap L^{1/p^e} = L$ for each $e \ge 1$. In words: if $b \in \hat L$ and $b^{p^e} \in L$, then $b \in L$.

Status: a result of this project from the G-TERM research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Let $e = 1$, and let $b \in \hat L$ with $b^p \in L$. Let $\mu$ run over the monomials in the elements of $B$ with exponents in $\{0, \dots, p - 1\}$. Since $B$ is a $p$-basis of $L$, we have $L = L^p(B)$, and the $\mu$ form a basis of $L$ over $L^p$. So
$$b^p = \sum_\mu c_\mu^p\mu$$
with $c_\mu \in L$. In $\hat L$ the same element is $b^p \cdot 1$, with the coefficient $b^p \in \hat L^p$ at the monomial $1$. The monomials $\mu$ are linearly independent over $\hat L^p$, because $B$ is $p$-independent in $\hat L$. The coefficients $c_\mu^p$ lie in $L^p \subseteq \hat L^p$. So the two representations are equal. Hence $c_1^p = b^p$, and $b = c_1 \in L$, because the Frobenius map is injective. For $e \ge 2$ we use induction on $e$. Let $b \in \hat L$ with $b^{p^e} \in L$. Then $b^{p^{e - 1}} \in \hat L$ and $(b^{p^{e - 1}})^p \in L$, so $b^{p^{e - 1}} \in L$ by the case $e = 1$. The induction hypothesis gives $b \in L$. $\square$

**Lemma 9.59.2 (immediate algebraic elements over a separable-algebraically maximal field).** Let $N'$ be a henselian subfield of $\tilde\Omega$ with $K_0 \subseteq N'$, the value group $\Gamma$ and the residue field $k$. Assume that $N'$ is separable-algebraically maximal. Let $a \in \tilde\Omega$ be algebraic over $N'$, with $N'(a)/N'$ immediate. Then:

1. $a$ is purely inseparable over $N'$;
2. $\operatorname{dist}(a, N') = \infty$, so $a$ lies in the closure $\hat N'$ of $N'$ in $\mathbb{M}_0$.

Status: a result of this project from the G-TERM research notes, checked by the referee report on them. It completes a sketch in the referee report on the H8 research notes.

This statement is not in Lean.

*Proof.* (1) Let $S$ be the separable closure of $N'$ in $N'(a)$. The extension $S/N'$ is separable, and it is immediate because $N'(a)/N'$ is immediate. Since $N'$ is separable-algebraically maximal, $S = N'$. So $a$ is purely inseparable over $N'$. Let $e \ge 0$ be the least integer with $a^{p^e} \in N'$.

(2) If $e = 0$, then $a \in N'$, and the distance is $\infty$. Let $e \ge 1$, and assume that $\operatorname{dist}(a, N') < \infty$. Let $j$ be the largest index in $\{0, \dots, e - 1\}$ with $\operatorname{dist}(a^{p^j}, N') < \infty$. The index $0$ qualifies, so $j$ exists. Put $\eta = a^{p^j}$. Then $\operatorname{dist}(\eta^p, N') = \infty$. Indeed, if $j + 1 = e$, then $\eta^p = a^{p^e} \in N'$, and if $j + 1 < e$, this is the choice of $j$. So $\eta^p \in \hat N'$.

Put $N'' = N'(\eta^p)$. This field lies in $\hat N'$, so each of its nonzero elements has the value and the residue of an element of $N'$. So $N''/N'$ is immediate. It is purely inseparable, and $N''$ is henselian, because it is algebraic over the henselian field $N'$. The element $\eta$ is not in $N''$, because $\eta \notin \hat N'$.

Lemma 9.44.1 applies in the big field $\mathbb{M}_0$ with the fields $N' \subseteq N'' \subseteq \hat N'$ and $y = \eta$. It gives $\nu(\eta - N'') = \nu(\eta - N')$. So $D = \operatorname{dist}(\eta, N'')$ equals $\operatorname{dist}(\eta, N')$, which is finite. The extension $N'(\eta)/N'$ is immediate, because $N'(\eta) \subseteq N'(a)$, and $\eta \notin N'$. By Lemma 9.2.2, part 1, the set $\nu(\eta - N')$ has no largest element. So $D$ is not attained over $N''$.

Now Theorem 9.44.2 applies to the henselian field $L = N''$ and to $\eta$: we have $\eta^p \in N''$, and $D$ is finite and not attained. An element $t$ with $(p - 1)\nu(t) \le \nu(\eta) - pD$ exists in $N''$, because $K_0 \subseteq N''$. Part 4 of the theorem gives an immediate Artin-Schreier extension $N''(\theta)/N''$ of degree $p$.

The extension $N''(\theta)/N'$ is immediate, as a tower of two immediate extensions. Its separable degree is $[N''(\theta) : N'']_s[N'' : N']_s = p \cdot 1 = p$. So the separable closure of $N'$ in $N''(\theta)$ is an immediate separable extension of $N'$ of degree $p$. This contradicts the hypothesis on $N'$. So $\operatorname{dist}(a, N') = \infty$. $\square$

**Lemma 9.59.3 (Kaplansky's argument).** Let $N \subseteq \tilde\Omega$ be an algebraically maximal field, and let $s \in \tilde\Omega$ be transcendental over $N$ with $N(s)/N$ immediate. Then $s$ is good over $N$. If moreover $\operatorname{dist}(s, N) < \infty$, then $s$ is a t-element over $N$.

Status: known in substance [Kap42, Theorem 3]. This is the argument of the proof of Proposition 9.48.8, part (a), stated for any algebraically maximal field.

This statement is not in Lean.

*Proof.* If $\operatorname{dist}(s, N) = \infty$, then $s$ is dense, so it is good. Let $\lambda = \operatorname{dist}(s, N) < \infty$. Since $s \notin N$ and $N(s)/N$ is immediate, the set $\nu(s - N)$ has no largest element (Lemma 9.2.2, part 1). Choose $c_n \in N$ such that $\gamma_n = \nu(s - c_n)$ increases strictly to $\lambda$. Then $\nu(c_{n + 1} - c_n) = \gamma_n$, so $(c_n)$ is a pseudo Cauchy sequence with the limit $s$. It has no limit in $N$. Indeed, if $b \in N$ were a limit, then $\nu(s - b) \ge \gamma_n$ for each $n$, so $\nu(s - b) \ge \lambda$, and $\lambda$ would be attained. If $(c_n)$ were of algebraic type, then $N$ would have a proper immediate algebraic extension, by fact (K4) of the Setting of Section 9.37. This is excluded. So $(c_n)$ is of transcendental type, and the approximation type of $s$ over $N$ is transcendental by Lemma 3.58.4, part 1. With $\lambda < \infty$ this says that $s$ is a t-element over $N$ (Definition 9.26.2, part 1). $\square$

### Part B. First levels with a finite distance

We now show that, for a first coordinate with a finite distance, conditions (i) and algebraic maximality agree. The key is that a finite distance makes the $p$-degree of the completion of the first level as small as possible.

**Theorem 9.59.4 (a first coordinate gives new data, and its distance is finite when $\tau = 2$).** Let the data be data of Target T5, and let $s_1 \in N_2$ be transcendental over $K_0$.

1. At least one of $t_1, t_2$ is transcendental over $k(x, s_1)$. For each $t \in \{t_1, t_2\}$ that is transcendental over $k(x, s_1)$, the elements $(x, s_1, t)$ are data of Target T5 for the field $F' = k(x, s_1, t)$, and $N_2$ is algebraic over $F'$.
2. Let $\tau(F) = 2$. Then $\operatorname{dist}(s_1, K_0) < \infty$, and $\operatorname{dist}(t, k(x, s_1)) < \infty$ for each $t$ as in part 1.

Status: a result of this project from the G-TERM research notes, checked by the referee report on them, with the repair R1 of the report: part 2 holds for each $t$ that is transcendental over $k(x, s_1)$. Part 2 is relative to Lemma 9.24.16, whose proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) We have $\operatorname{trdeg}_kN_2 = m + 2$ (Lemma 9.1.2, part 3), and $N_2$ is algebraic over $k(x, s_1, t_1, t_2)$. The field $k(x, s_1)$ has transcendence degree $m + 1$. So $t_1$ or $t_2$ is transcendental over $k(x, s_1)$. Let $t$ be such an element, and put $E' = K_0(s_1)$. We check Definition 9.1.1. The valuation of $F'$ has rank one and is trivial on $k$. The values $\nu(x_i)$ are linearly independent over $\mathbb{Q}$. The element $s_1$ is transcendental over $K_0$, and $t$ is transcendental over $E'$, with $F' = E'(t)$. The fields $E'$ and $F'$ lie in $N_2$, so they have the value group $\Gamma$ and the residue field $k$. So $E'/K_0$ and $F'/E'$ are immediate. Finally $F'$ has transcendence degree $m + 2$ over $k$, so $N_2$ is algebraic over $F'$.

(2) By part 1, $F$ is algebraic over $F'$. Lemma 9.24.16 applies to the data $(x, s_1, t)$ for $F'$. It gives $\operatorname{dist}(s_1, K_0) < \infty$ and $\operatorname{dist}(t, k(x, s_1)) < \infty$. $\square$

The real reason for part 2 is the failure of (C). Theorem 9.81.3 proves (FD) for every first coordinate on each field of T5-R where (C) fails, with any $\tau$. Example 9.81.4 shows that (FD) can fail at $\tau = 1$ where (C) holds.

**Corollary 9.59.5 (condition (i) is algebraic maximality when the distance is finite).** Let the data be data of Target T5. Let $s_1 \in N_2$ be transcendental over $K_0$ with $\operatorname{dist}(s_1, K_0) < \infty$, and put $N' = E_{s_1}$. By Theorem 9.59.4, part 2, this holds for every such $s_1$ when $\tau(F) = 2$.

1. $(x, s_1)$ is a $p$-basis of $\hat N'$ and of $N'$.
2. $N'$ is separable-algebraically maximal if and only if $N'$ is algebraically maximal.
3. If $N'$ is separable-algebraically maximal, then $N'$ is relatively algebraically closed in each immediate extension of $N'$ inside $\mathbb{M}_0$. In particular it is relatively algebraically closed in $N_2$.

Status: a result of this project from the G-TERM research notes, checked by the referee report on them, with the repair R1 of the report. It is relative to Corollary 9.24.8, whose proof has not had an outside reading, and for $\tau(F) = 2$ also to Lemma 9.24.16.

This statement is not in Lean.

*Proof.* (1) By Theorem 9.59.4, part 1, there is $t \in \{t_1, t_2\}$ such that $(x, s_1, t)$ are data of Target T5. For these data the first level is $N'$, and the number $\lambda_1$ is $\operatorname{dist}(s_1, K_0) < \infty$. So condition (b) of Corollary 9.24.8 holds, and condition (e) gives $[\hat N' : \hat N'^p] = p^{m + 1}$. The proof of Corollary 9.24.8 shows that $\hat N' = \hat N'^p(x, s_1)$. A field generated over $\hat N'^p$ by $m + 1$ elements has degree at most $p^{m + 1}$ over $\hat N'^p$, with equality only if the elements are $p$-independent. So $(x, s_1)$ is a $p$-basis of $\hat N'$. Next, $(x, s_1)$ generates $N'$ over $N'^p$: by Lemma 3.55.5, part 1, $(x, s_1)$ is a $p$-basis of $k(x, s_1)$, and $N'/k(x, s_1)$ is separable algebraic, so Lemma 3.60.3, part 3, applies. The family $(x, s_1)$ is $p$-independent in $N'$, because it is $p$-independent in the larger field $\hat N'$. So it is a $p$-basis of $N'$.

(2) The direction "if" is clear. Conversely, let $N'$ be separable-algebraically maximal. Let $a \in \mathbb{M}_0$ be algebraic over $N'$ with $N'(a)/N'$ immediate. Then $a \in \tilde\Omega$, because $\tilde\Omega$ is algebraically closed. By Lemma 9.59.2, $a^{p^e} \in N'$ for some $e \ge 0$, and $a \in \hat N'$. By part 1, Lemma 9.59.1 applies with $L = N'$, $B = (x, s_1)$ and $\hat L = \hat N'$. It gives $a \in N'$. So $N'$ has no proper immediate algebraic extension.

(3) Let $M \subseteq \mathbb{M}_0$ be an immediate extension of $N'$, and let $a \in M$ be algebraic over $N'$. Then $N'(a) \subseteq M$, so $N'(a)/N'$ is immediate, and $a \in N'$ by part 2. The field $N_2$ is an immediate extension of $N'$. $\square$

The first coordinate of a pair of generators has a property that does not need a finite distance. By Proposition 9.48.1, part 1, each element of $N_2$ that is algebraic over $N'$ is separable over $N'$. Corollary 9.59.5 adds two things when the distance is finite: it needs no second generator, and it gives the relative closedness in each immediate extension of $N'$, not only in $N_2$. Theorem 9.59.22 uses the second.

**Proposition 9.59.6 (what G-TERM' says).** Let the data be data of Target T5, let $s_1 \in N_2$ be transcendental over $K_0$, and put $N' = E_{s_1}$.

1. Condition (ii) for $s_1$ is equivalent to each of these:
   - (ii-a) there is $s \in N_2$ with $N_2 = h(k(x, s_1, s))$;
   - (ii-c) some field $F''$ with $N' \subseteq F'' \subseteq N_2$, finitely generated over $N'$, with $h(F'') = N_2$, is henselian rational over $N'$ (Definition 2.6.2).
2. In (ii-a), $s$ is transcendental over $N'$, and $(s_1, s)$ is a pair of generators of $N_2$ with the first level $N'$.
3. Consider (ii-b): there is a henselian good pair $(s_1, s)$ for $N_2$. Then (ii-b) implies (ii-a). If $N'$ is algebraically maximal, then (ii-a) implies (ii-b). This holds under (i) when $\operatorname{dist}(s_1, K_0) < \infty$, by Corollary 9.59.5, and under (i) alone relative to Lemma 2.6.11, by Proposition 9.48.8, part (b).
4. Question 9.48.12 has a positive answer for $F$ if and only if some $s_1 \in N_2$ satisfies (i) and (ii). If $\tau(F) = 2$ and $s_1$ satisfies (i) and (ii), then $N_2$ has a henselian good pair $(s_1, s)$, and $(x, s_1, s)$ are data of T5-R in cell 2 with $h(k(x, s_1, s)) = N_2$.

Status: a result of this project from the G-TERM research notes, checked by the referee report on them, with the repairs R7 and R12 of the report. Part 4 must be read with Corollary 9.60.7, part 3: when $\tau(F) = 2$ and $F$ lies in (O2), no $s_1$ satisfies (i) and (ii).

This statement is not in Lean.

*Proof.* (1) Let (ii) hold, with $N_2 = h(N'(s))$. The field $h(k(x, s_1, s))$ is henselian and contains $k(x, s_1)$, so it contains $N'$, and it contains $s$. So it contains $h(N'(s))$. Conversely $h(N'(s))$ is henselian and contains $x$, $s_1$ and $s$. So $h(k(x, s_1, s)) = h(N'(s))$, and (ii) is (ii-a). If (ii-a) holds, put $F'' = N'(s)$. Then $F''$ lies in the henselization of $N'(s)$, and $h(F'') = N_2$, so (ii-c) holds with the transcendence basis $\{s\}$. Conversely, let $F''$ be as in (ii-c). The field $N_2$ is algebraic over $F''$, and $\operatorname{trdeg}_kN_2 = m + 2$, $\operatorname{trdeg}_kN' = m + 1$. So $F''/N'$ has transcendence degree 1. By Definition 2.6.2 there is $s \in F''$, transcendental over $N'$, with $F'' \subseteq h(N'(s))$. Then $N_2 = h(F'') \subseteq h(N'(s)) \subseteq N_2$, and (ii) holds.

(2) $N_2$ is algebraic over $N'(s)$, and $N_2$ has transcendence degree 1 over $N'$. So $s$ is transcendental over $N'$. The pair $(s_1, s)$ is a pair of generators by (ii-a).

(3) A henselian good pair $(s_1, s)$ has $N_2 = h(k(x, s_1, s))$ by Definition 9.24.17, part 1. Conversely, let (ii-a) hold, and let $N'$ be algebraically maximal. By part 2, $(s_1, s)$ is a pair of generators with the first level $N'$, and $s$ is transcendental over $N'$. Proposition 9.48.8, part (a), shows that $s$ is good over $k(x, s_1)$. So $(s_1, s)$ is a henselian good pair. Under (i) with a finite distance, $N'$ is algebraically maximal by Corollary 9.59.5. Under (i) alone, Proposition 9.48.8, part (b), gives the same conclusion relative to Lemma 2.6.11.

(4) If $(s_1, s_2)$ is a pair of generators as in Question 9.48.12, then $s_1$ satisfies (i) and (ii). Conversely, if $s_1$ satisfies (i) and (ii), then part 2 gives a pair of generators $(s_1, s)$ with the first level $N'$, and it satisfies (i) and (ii). Let $\tau(F) = 2$. Then $\operatorname{dist}(s_1, K_0) < \infty$ (Theorem 9.59.4, part 2), so part 3 gives the henselian good pair $(s_1, s)$. The proof of Proposition 9.24.23, from (i) to (ii), shows that the data $(x, s_1, s)$ of this pair are data of T5-R in cell 2. $\square$

So G-TERM' is (TERM) restricted to henselian good pairs whose first level is separable-algebraically maximal. A positive answer to Question 9.48.12 gives (TERM) by Proposition 9.48.9, part 2, and Proposition 9.24.18, part 3.

**Remark 9.59.7 (Lemma 2.6.11 is not needed when the distance is finite).** Section 9.48 states the separable case of Proposition 9.48.8, part (b), Proposition 9.48.9 and the sufficiency in Question 9.48.12 relative to Lemma 2.6.11. Let $(s_1, s_2)$ be a pair of generators with $\operatorname{dist}(s_1, K_0) < \infty$. This holds for every pair when $\tau(F) = 2$ (Theorem 9.59.4, part 2). If the first level $N'$ is separable-algebraically maximal, then it is algebraically maximal (Corollary 9.59.5), and part (a) of Proposition 9.48.8 applies. So for these first levels the three statements hold with no input from Lemma 2.6.11. This settles item 6 of "What stays open" in Section 9.48 for the first levels with a finite distance.

The same remark applies to the negative answer on (O2). Let $F$ lie in (O2), and assume that a pair of generators satisfies (i) and (ii). Then $\tau(F) = 2$, the first level is algebraically maximal by Corollary 9.59.5, and Proposition 9.48.9, part 2, gives a henselian good pair. This contradicts Corollary 9.60.7, part 3. So Question 9.48.12 has a negative answer on (O2) with no input from Lemma 2.6.11. On (O2), the sufficiency in Question 9.48.12 has a hypothesis that is never satisfied. The same applies to Corollary 9.63.10: on (O2), no pair of generators has a separable-algebraically maximal first level, and Corollary 9.59.5 removes Lemma 2.6.11 from this statement as well.

Status: a remark of this project from the G-TERM research notes, checked by the referee report on them, with the repair R7 of the report.

This statement is not in Lean.

### Part C. Which first coordinates can satisfy (i)

The results of Part B make (i) concrete. We now test (i) on the coordinates that the handbook can write down. The answer is negative for each of them on cell 4.

**Proposition 9.59.8 (generating coordinates of a field of cell 4 fail (i)).** Let the data be data of T5-R in cell 4. Let $u, v \in F$ with $F = k(x, u, v)$. Then $E_u$ is not algebraically maximal. If $\operatorname{dist}(u, K_0) < \infty$, then $E_u$ is not separable-algebraically maximal. Relative to Lemma 2.6.11, $E_u$ is not separable-algebraically maximal in all cases. In particular this holds for $N_1 = E_{t_1}$ and for $E_{t_2}$.

Status: a result of this project from the G-TERM research notes, checked by the referee report on them. The case $\tau(F) = 2$ needs no input from Lemma 2.6.11, by Theorem 9.59.4, part 2.

This statement is not in Lean.

*Proof.* The field $F = k(x, u, v)$ has transcendence degree $m + 2$, so $x, u, v$ are algebraically independent over $k$. In particular $u$ is transcendental over $K_0$, and $v$ is transcendental over $E_u$. Also $N_2 = h(k(x, u, v))$, so $(u, v)$ is a pair of generators with the first level $E_u$. Suppose that $E_u$ is algebraically maximal. Then $v$ is good over $k(x, u)$ by Proposition 9.48.8, part (a). So $(u, v)$ is a good pair in $F$ with $F = k(x, u, v)$, and this contradicts cell 4. Next suppose that $E_u$ is separable-algebraically maximal. If $\operatorname{dist}(u, K_0) < \infty$, then $E_u$ is algebraically maximal by Corollary 9.59.5, and the first case applies. In general, Proposition 9.48.8, part (b), gives the same contradiction relative to Lemma 2.6.11. For $N_1$ take $(u, v) = (t_1, t_2)$, and for $E_{t_2}$ take $(u, v) = (t_2, t_1)$. $\square$

Proposition 9.23.12 and the remark after Proposition 9.48.8 say that $N_1$ is not algebraically maximal on cells 3 and 4. Proposition 9.59.8 is the separable form, and it covers every generating pair $(u, v)$ of $F$.

**Proposition 9.59.9 (on (O), no henselian good pair has its first coordinate in $F$).** Let $F$ lie in (O). Then no henselian good pair $(t'_1, t'_2)$ for $N_2$ has $t'_1 \in F$.

Status: a result of this project from the G-TERM research notes, checked by the referee report on them, with the repairs R7 and R11 of the report. On (O2) it is a special case of Corollary 9.60.7, part 3, so it has new content only on (O1).

This statement is not in Lean.

*Proof.* Let $(t'_1, t'_2)$ be a henselian good pair with $t'_1 \in F$. By Definition 9.24.17, part 1, $t'_2$ is transcendental over $k(x, t'_1)$ and $N_2 = h(k(x, t'_1, t'_2))$. Since $\operatorname{trdeg}_kN_2 = m + 2$, the element $t'_1$ is transcendental over $K_0$. Put $w = t'_1$, $B = K_0(w)$ and $y = t'_2$. Then $F \subseteq N_2 = h(B(y))$, and $y$ is good over $B$ (Lemma 9.24.15). Step A of Proposition 9.46.1, part 1, applies. If $y$ is dense over $B$, then (C) holds at $w$. Otherwise $(B, y)$ is a datum of Theorem 9.4.6, because $w \in F$. Both outcomes contradict Definition 9.10.15, items 2 and 3. $\square$

So on (O), no $s_1 \in F$ satisfies (i) and (ii) together. Indeed, a positive answer for $s_1$ gives a henselian good pair $(s_1, s)$ by Proposition 9.59.6, part 3, with Corollary 9.59.5 when the distance is finite, and relative to Lemma 2.6.11 in general. On (O2), no $s_1 \in N_2$ at all satisfies (i) and (ii) together, by Corollary 9.60.7, part 3, with Proposition 9.59.6, part 4. Corollary 9.24.22, part 3, gives a different statement on (O2): no henselian good pair has a first level $E_u$ with $u \in F$.

**Proposition 9.59.10 (Setting H excludes $p$-th powers).** Let the data come from Setting H of Section 3.60, so that $t_1, t_2 \in H$. Let $s_1 \in N_2 \cap H^p$ be transcendental over $K_0$, and put $N' = E_{s_1}$.

1. $N'$ is not p.i.-maximal. The element $s_1^{1/p}$ lies in $H \setminus N'$, and $N'(s_1^{1/p})/N'$ is an immediate purely inseparable extension of degree $p$.
2. If $\operatorname{dist}(s_1, K_0) < \infty$, then $N'$ is not separable-algebraically maximal, so $s_1$ fails (i).

Status: a result of this project from the G-TERM research notes, checked by the referee report on them, with the repair R5 of the report.

This statement is not in Lean.

*Proof.* (1) The field $H$ of Hahn series is henselian, so $N_2 = h(F) \subseteq H$, and $N' \subseteq H$. Each field between $K_0$ and $H$ has the value group $\Gamma$ and the residue field $k$ (Section 3.60). Put $b = s_1^{1/p}$. It lies in $H$ by hypothesis. The family $(x, s_1)$ is a $p$-basis of $N'$: it is a $p$-basis of $k(x, s_1)$ by Lemma 3.55.5, part 1, and $N'/k(x, s_1)$ is separable algebraic, so Lemma 3.60.3, part 3, applies. So $s_1 \notin N'^p$, and $b \notin N'$. The extension $N'(b)/N'$ is purely inseparable of degree $p$. It lies in $H$, so it is immediate.

(2) If $N'$ were separable-algebraically maximal, it would be algebraically maximal by Corollary 9.59.5, and so p.i.-maximal. This contradicts part 1. $\square$

Proposition 9.59.10 is the implication behind Corollary 9.48.3, part 3, in contrapositive form. That implication says: if $N' \subseteq H$ is p.i.-maximal, then $N' \cap H^p = N'^p$. Part 1 holds for every first level $E_{s_1} \subseteq H$, with no hypothesis (H0) or (H2) and with no condition on $\lambda_1$. It has the explicit witness $s_1 \in (E_{s_1} \cap H^p) \setminus E_{s_1}^p$. The converse implication, from $N' \cap H^p = N'^p$ to p.i.-maximal, is not proved. In Example 9.6.19, $t_1 = B \in H^p \setminus \hat K_0$ and $\lambda_1 < \infty$. So $N_1$ is not separable-algebraically maximal there.

**Remark 9.59.11 (first levels that are not maximal, and first levels that are).** In the data of Theorem 9.28.23, the element $t_2$ is a t-element over $N_1$ (Lemma 9.28.22). So $(t_1, t_2)$ is a henselian good pair for $N_2$, and the data lie in cell 2. By Lemma 9.28.14, the class $[t_1]_{N_1}$ is a defect class. So $N_1(\theta_1)$ with $\wp(\theta_1) = t_1$ is an immediate separable extension of $N_1$ of degree $p$, and $N_1$ is not separable-algebraically maximal. Hence (TERM) can hold through a pair that G-TERM' does not see. The example lies in cell 2, so it says nothing directly about cell 4. Other known data behave in the same way.

- The one-class bases are not separable-algebraically maximal (Corollary 9.44.3). Their first coordinates fail (i).
- The Hahn bases with (H1'), (H2) and the (SEP) of Section 9.33 are algebraically maximal (Corollary 9.41.5, part 3). For their generalized Hahn data, $F^\flat$ lies in cell 3, and neither $F^\flat$ nor $F^\sharp$ lies in (O2) (Corollary 9.41.5, part 5). Example 9.48.11, part 1, shows that the pair $(Y, z)$ of E5 is a henselian good pair, so (i) and (ii) hold for it.

So on the known data, (i) holds only where cell 4 does not occur.

Status: a remark of this project from the G-TERM research notes, checked by the referee report on them. It is proved by citation.

This statement is not in Lean.

**Proposition 9.59.12 (a weaker condition that gives goodness).** Let $s_1 \in N_2$ be transcendental over $K_0$, and put $N' = E_{s_1}$. Assume:

- (i$_w$) every pseudo Cauchy sequence in $N'$ that has a limit in $N_2$ and no limit in $N'$ is of transcendental type.

Then every $s \in N_2$ that is transcendental over $N'$ is good over $N'$ and over $k(x, s_1)$. So (i$_w$) together with (ii) gives a henselian good pair $(s_1, s)$.

Status: a result of this project from the G-TERM research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Let $s \in N_2$ be transcendental over $N'$. If $\operatorname{dist}(s, N') = \infty$, then $s$ is good. Otherwise, as in the proof of Lemma 9.59.3, there are $c_n \in N'$ such that $(c_n)$ is a pseudo Cauchy sequence with the limit $s$ and no limit in $N'$. Here we use that $N'(s)/N'$ is immediate, because it lies in $N_2$. By (i$_w$) the sequence is of transcendental type. By Lemma 3.58.4, part 1, the approximation type of $s$ over $N'$ is transcendental. Lemma 9.24.15 gives the same over $k(x, s_1)$. Under (ii), the element $s$ of Proposition 9.59.6, part 1, is transcendental over $N'$ by part 2 of that proposition, so $(s_1, s)$ is a henselian good pair. $\square$

Algebraic maximality implies (i$_w$), by fact (K4) of the Setting of Section 9.37. But (i$_w$) only concerns sequences with a limit in $N_2$. Proposition 9.59.8 holds with (i$_w$) in place of algebraic maximality, with the same proof. So (i$_w$) does not help the first coordinates of $F$ on cell 4 either.

We sum up what is known about the coordinates for G-TERM'. On cell 4, the first member of each generating pair of $F$ fails (i) (Proposition 9.59.8). On (O), no $s_1 \in F$ satisfies (i) and (ii) together (Proposition 9.59.9). On (O2), no $s_1 \in N_2$ satisfies (i) and (ii) together (Corollary 9.60.7, part 3, and Proposition 9.59.6), and an $s_1$ with (i) lies in no pair of generators (Corollary 9.63.10, with Corollary 9.59.5). In Setting H, no $s_1 \in H^p$ with a finite distance satisfies (i) (Proposition 9.59.10). Whether some $s_1 \in N_2 \setminus F$ satisfies (i) on cell 4 is open (Question 9.59.28). The constructions of first coordinates in the handbook all produce elements of $F$, or first levels $E_u$ with $u \in F$.

### Part D. Condition (ii) when the distances are finite

In this part, $s_1 \in N_2$ is transcendental over $K_0$, satisfies (i) and (FD), and $N' = E_{s_1}$. By Corollary 9.59.5, $N'$ is algebraically maximal, and $(x, s_1)$ is a $p$-basis of $N'$ and of $\hat N'$. When $\tau(F) = 2$, (FD) holds for every $s_1$, and more generally wherever (C) fails (Theorem 9.81.3).

**Proposition 9.59.13 (necessary conditions for (ii)).** Let $s_1$ satisfy (FD) and (i), and assume (ii).

1. $N_2/N'$ is separable. Equivalently, $(x, s_1)$ is $p$-independent in $N_2$. Equivalently, $s_1 \notin N_2^p(x)$.
2. $N'$ is relatively algebraically closed in $N_2$. This holds without (ii), by Corollary 9.59.5.
3. $N'$ is existentially closed in $N_2$ in the language of valued fields. For example, let $a, b \in N'$. If the equation $\wp(X_0) = a - bX_1^p$ has a solution in $N_2$, then it has a solution in $N'$.

Status: a result of this project from the G-TERM research notes, checked by the referee report on them, with the repair R13 of the report. Part 3 rests on [Kap42] and on Kuhlmann's lemma, through Proposition 2.6.24.

This statement is not in Lean.

*Proof.* (1) Let $N_2 = h(N'(s))$. By Proposition 9.59.6, part 2, $s$ is transcendental over $N'$. So $N'(s)/N'$ is purely transcendental, hence separable. The extension $h(N'(s))/N'(s)$ is separable algebraic. So $N_2/N'$ is separable. For the equivalent forms we use Mac Lane's criterion, as in the proof of Lemma 3.60.3, part 4. That proof works for any extension of a field with a finite $p$-basis: an extension $N_2/N'$ is separable if and only if a $p$-basis of $N'$ stays $p$-independent in $N_2$. The family $(x, s_1)$ is a $p$-basis of $N'$ (Corollary 9.59.5, part 1). The family $x$ is $p$-independent in $N_2$, because it is part of the $p$-basis $(x, t_1, t_2)$ of $N_2$ (Lemma 9.6.6, part 3). By Lemma 3.60.3, part 0, $(x, s_1)$ is $p$-independent in $N_2$ if and only if $s_1 \notin N_2^p(x)$.

(2) This is Corollary 9.59.5, part 3.

(3) The field $N'$ is henselian and algebraically maximal, and $s$ is transcendental over $N'$ with $N'(s)/N'$ immediate. The proof of Proposition 2.6.24 shows that $N'$ is then existentially closed in $h(N'(s)) = N_2$. The equation in the example is an existential sentence with parameters in $N'$. $\square$

In part 3 only the case $b \notin N'^p$ matters. Indeed, let $b = \beta^p$ with $\beta \in N'^\times$. Then $(X_0, X_1) = (-a, a/\beta)$ is a solution in $N'$, because $\wp(-a) = a - a^p = a - \beta^p(a/\beta)^p$. For $b = 0$ the claim is part 2. The text after Proposition 2.6.24 knows no reference that decides whether $K_0^h$ is existentially closed in each immediate function field of transcendence degree 1 over it. For $N'$ the question is open as well (Question 9.59.27). The example of Theorem 2.6.22, where henselian rationality fails, has a base of rank 2 or a base with an imperfect residue field. Neither occurs here.

**Proposition 9.59.14 (condition (ii) as henselian rationality of a function field).** Let $s_1$ satisfy (FD) and (i), and let $N_2/N'$ be separable.

1. There is $t \in \{t_1, t_2\}$ such that $(x, s_1, t)$ is a $p$-basis of $N_2$. Each such $t$ is transcendental over $N'$, and it is a t-element over $N'$ and over $k(x, s_1)$, with $\operatorname{dist}(t, N') = \operatorname{dist}(t, k(x, s_1)) < \infty$.
2. Put $N'' = h(k(x, s_1, t)) = h(N'(t))$. Then $N_2/k(x, s_1, t)$ is separable algebraic. There is $w \in F(s_1)$ with $F(s_1) = k(x, s_1, t, w)$. The field $F' = N'(t, w)$ is a separable immediate function field of transcendence degree 1 over $N'$ with $h(F') = N_2$. Also $N_2 = N''(w)$, and $N_2/N''$ is finite, separable and immediate.
3. No field $F_1$ with $F' \subseteq F_1 \subseteq N_2$ has a valuation preserving embedding over $N'$ in the completion of $N'$. So, for $F_1$ finitely generated over $N'$, $F_1/N'$ is henselian rational if and only if $F_1.L/L$ is henselian rational for some tame extension $L/N'$.
4. Condition (ii) holds if and only if some field $F_1$ with $F' \subseteq F_1 \subseteq N_2$, finitely generated over $N'$, is henselian rational over $N'$. In particular (ii) follows from the statement
   - HR$_{\mathrm{sep}}(N')$: every separable immediate function field of transcendence degree 1 over $N'$ is henselian rational.

Status: a result of this project from the G-TERM research notes, checked by the referee report on them, with the repairs R1 and R13 of the report. Part 3 is relative to [ER2] through Theorem 2.6.8. Proposition 9.48.9, part 1, gives a $t$ that is good over $N'$ with $N_2/N''$ finite and immediate. The choice of $t$ by the $p$-basis, the finite distance, the separability and parts 3 and 4 are new.

This statement is not in Lean.

*Proof.* (1) By Lemma 9.6.6, part 3, $(x, t_1, t_2)$ is a $p$-basis of $N_2$, so $[N_2 : N_2^p] = p^{m + 2}$. By Mac Lane's criterion, as in the proof of Proposition 9.59.13, part 1, the $p$-basis $(x, s_1)$ of $N'$ stays $p$-independent in $N_2$. Suppose that $t_1, t_2 \in N_2^p(x, s_1)$. Then $N_2 = N_2^p(x, t_1, t_2) \subseteq N_2^p(x, s_1)$, and $[N_2 : N_2^p] \le p^{m + 1}$. This is false. So some $t \in \{t_1, t_2\}$ is not in $N_2^p(x, s_1)$. By Lemma 3.60.3, part 0, $(x, s_1, t)$ is $p$-independent. It has $m + 2$ elements, so it is a $p$-basis of $N_2$.

Let $t$ be such an element. If $t$ were algebraic over $N'$, then $t \in N'$ by Corollary 9.59.5, part 3. Then $t \in N' = N'^p(x, s_1) \subseteq N_2^p(x, s_1)$, against the $p$-independence. So $t$ is transcendental over $N'$, and over $k(x, s_1)$. The extension $N'(t)/N'$ is immediate, because it lies in $N_2$. By Lemma 9.59.3, $t$ is good over $N'$. By Lemma 9.24.15, $\operatorname{dist}(t, N') = \operatorname{dist}(t, k(x, s_1))$, and this is finite by (FD). So $t$ is a t-element over $N'$, and over $k(x, s_1)$ by Lemma 9.24.15.

(2) The field $K_1 = k(x, s_1, t)$ is purely transcendental over the perfect field $k$, and $(x, s_1, t)$ is a $p$-basis of $K_1$ (Lemma 3.55.5, part 1). This $p$-basis stays $p$-independent in $N_2$. By Mac Lane's criterion, $N_2/K_1$ is separable. It is algebraic, because both fields have transcendence degree $m + 2$ over $k$. Let $t'$ be the other element of $\{t_1, t_2\}$. Then $F(s_1) = K_1(t')$ is finitely generated, separable and algebraic over $K_1$, so it is finite and separable. By the primitive element theorem, $F(s_1) = K_1(w)$ for some $w$. The field $h(F')$ is the henselization inside $N_2$ of $N'(t, w)$. It is henselian and contains $F \subseteq F(s_1) = K_1(w) \subseteq F'$, so $h(F') \supseteq h(F) = N_2$. Hence $h(F') = N_2$. The extension $F'/N'$ is immediate, because $F' \subseteq N_2$, and separable, because $N_2/N'$ is separable. It is finitely generated, and of transcendence degree 1, because $t$ is transcendental over $N'$ and $w$ is algebraic over $K_1$. Next, $N_2 = h(K_1(w)) = h(K_1)(w) = N''(w)$ by fact (HA). So $N_2/N''$ is finite, and separable because $w$ is separable over $K_1$. It is immediate, because both fields lie between $K_0$ and $N_2$. Finally $h(N'(t)) = N''$, because both are the henselization of a field between $K_1$ and $N'(t)$, and $N' \subseteq h(K_1)$.

(3) Let $\iota \colon F_1 \to N'^c$ be a valuation preserving embedding over $N'$ into the completion $N'^c$ of $N'$. For $c \in N'$ we have $\nu(\iota(t) - c) = \nu(t - c)$. So the set $\nu(\iota(t) - N')$ equals $\nu(t - N')$. By part 1, its supremum is finite. But each element of $N'^c$ has the distance $\infty$ to $N'$. This is a contradiction. Now let $F_1$ be finitely generated over $N'$. Then $F_1/N'$ is a separable immediate function field of transcendence degree 1, because $F_1 \subseteq N_2$ and $F' \subseteq F_1$. The field $N'$ is separable-algebraically maximal of rank 1. So Theorem 2.6.8 applies: if $F_1.L/L$ is henselian rational for a tame extension $L/N'$, then $F_1/N'$ is henselian rational. The converse holds with $L = N'$.

(4) Let (ii) hold, with $N_2 = h(N'(s))$. Put $F_1 = F'(s)$. Then $F_1 \subseteq h(N'(s))$ with $s \in F_1$ transcendental over $N'$, so $F_1/N'$ is henselian rational. Conversely, let $F_1$ be henselian rational over $N'$, with $F_1 \subseteq h(N'(s))$ for some $s \in F_1$. Then $N_2 = h(F_1) \subseteq h(N'(s)) \subseteq N_2$, so (ii) holds. If HR$_{\mathrm{sep}}(N')$ holds, then $F'$ itself is henselian rational over $N'$ by part 2, and (ii) follows. $\square$

**Remark 9.59.15 (condition (ii) fixes the first level).** The status of Question 9.48.12 compares (ii) with the cell 2 case of (SEP) of Definition 9.24.17 for the data $(x, s_1, \cdot)$. Proposition 9.59.14 makes the comparison precise. The extension $N_2/N''$ is finite, separable and immediate, and $N_2$ already has the henselian generation $N_2 = h(k(x, t_1, t_2))$ by a pair. So the content of (ii) is not the existence of some generating pair. It is the existence of a generating pair whose first member is the given $s_1$. In short, (ii) is a form of (SEP) with the first level fixed, and (SEP) does not imply it. Theorem 9.76.3 gives the same criterion for every finite, separable, immediate extension of $N_2$.

Status: a remark of this project from the G-TERM research notes, checked by the referee report on them.

This statement is not in Lean.

**Remark 9.59.16 (Kuhlmann's proof over the first level).** Kuhlmann proves Theorem 2.6.6 in steps. The table lists the steps as Section 2.6 reads them, the hypothesis on the base $K$ that each step uses, and what holds over $N'$ and over a tame extension $B$ of $N'$.

| Step | Content | Hypothesis on the base | Over $N'$ and $B$ |
|---|---|---|---|
| K1 | $K[x]$ is dense in $K(x)^h$, so each Galois step of degree $p$ is $\wp(\vartheta) = f(x)$ with $f \in K[X]$ ([ER2, Lemma 4.1]; Lemma 9.6.9 at the second level) | rank 1, $K(x)/K$ immediate | holds |
| K2 | the approximation type of $x$ over $K$ is transcendental (Lemma 2.6.11) | separable-algebraically maximal | over $N'$: holds by (i), with no Lemma 2.6.11 (Lemma 9.59.3 and Corollary 9.59.5); over $B$: holds, by (i) alone (Theorem 9.70.3) |
| K3 | the normal form with $K' = K$ (Lemma 2.6.10) | $K$ perfect, or $K$ dense in its perfect hull | fails over $N'$ (see below); replaced for representatives of degree $p$ form with a point (Proposition 9.59.20); open in higher degree |
| K4 | a unique coefficient of least value at an index prime to $p$ gives $K(z)^h = K(f(z))^h$ (Lemma 2.6.12) | transcendental type only | holds |
| K5 | a finite separable extension is a tower of Galois steps of degree $p$ ([ER2, Lemma 5.1]) | divisible value group, algebraically closed residue field | fails as stated; replaced by the tame reduction of Theorem 9.59.22, part 1 |
| K6 | the descent along a tame extension (Theorem 2.6.8) | separable-algebraically maximal, rank 1, no embedding in $K^c$ | holds (Proposition 9.59.14, part 3) |
| K7 | $K^{\mathrm{sep}}/K$ is tame | $K$ separably tame | fails (see below, and Remark 9.54.10, (K0)); not needed once K5 is replaced |

Row K3. The field $N'$ is not dense in its perfect hull. Indeed, $(x, s_1)$ is a $p$-basis of $\hat N'$ (Corollary 9.59.5, part 1), so $x_1 \notin \hat N'^p$, and $x_1^{1/p} \notin \hat N'$. So $\operatorname{dist}(x_1^{1/p}, N') < \infty$. Compare Example 2.6.14, part 1.

Row K7. The argument of Example 2.6.14, part 2, with $N'$ in place of $K$ shows that $N'$ is not separably tame, as the third point after Question 9.48.12 says. Remark 9.54.10, (K0), says the same for each field between $K_0$ and $L_s$.

The properties (B1) to (B8) of Remark 4.6.9 behave as follows for $N'$. Compare Remark 9.6.8 for $N_1(y)$.

- (B1) fails: $N'$ is the henselization of $k(x, s_1)$, and $s_1$ is not a monomial.
- (B2) holds: $N'$ is algebraically maximal (Corollary 9.59.5), so each pseudo Cauchy sequence in $N'$ with no limit in $N'$ is of transcendental type, by fact (K4) of the Setting of Section 9.37.
- (B3) holds: $\nu$ has rank one, so $k(x, s_1)$ is dense in $N'$.
- (B4) is open: no field of Hahn series with supports over $N'$ is known.
- (B5) and (B6) hold: the value group is $\Gamma$, and the residue field is $k$.
- (B7) holds: $m \ge 2$ by Lemma 3.57.3, part 2, since $\operatorname{dist}(s_1, K_0) < \infty$.
- (B8) holds: the extensions are immediate.

So, compared with Remark 9.6.8, the base $N'$ recovers (B2). It still loses (B1), and (B4) is open. One step of Kuhlmann's proof is missing. K2 at the tame extension, that is (AM-tame), holds (Theorem 9.70.3). The missing step is K3, which we replace only for representatives of degree $p$ form with a point. The dominant index theorem, Theorem 4.4.4, is where K3 uses (B1) and (B4) over $K_0^h$.

Status: a remark of this project from the G-TERM research notes, checked by the referee report on them, with the repair R6 of the report.

This statement is not in Lean.

### Part E. Defect steps over an algebraically maximal first level

Kuhlmann's proof fails at K3 because the base is not dense in its perfect hull. In this part we show that, in degree $p$, algebraic maximality of the base is a replacement. The tools are the frames of Section 9.32 and the twisted generators of Section 9.45.

**Proposition 9.59.17 (a class never meets a maximal first level).** Let $N' \subseteq \tilde\Omega$ be a separable-algebraically maximal field. Let $M \supseteq N'$ be a henselian field that is immediate over $N'$, and let $\wp(\theta) = g$ be a defect step over $M$. Then the class $[g]_M$ does not meet $N'$: $g \notin N' + \wp(M)$.

Status: a result of this project from the G-TERM research notes, checked by the referee report on them. The notes assume that $N'$ is algebraically maximal. The proof uses only the separable case.

This statement is not in Lean.

*Proof.* Suppose that $g - \wp(c) = b \in N'$ with $c \in M$. Put $\theta' = \theta - c$, so that $\wp(\theta') = b$. The field $N'(\theta')$ lies in $M(\theta)$, and $M(\theta)/N'$ is immediate, as a tower of two immediate extensions. So $N'(\theta')/N'$ is immediate. It is separable, because $\theta'$ is a root of the separable polynomial $X^p - X - b$. Hence $\theta' \in N' \subseteq M$, and $\theta = \theta' + c \in M$. This contradicts $[M(\theta) : M] = p$. $\square$

**Remark 9.59.18 (the obstructions (Ob0) to (Ob4) over a maximal first level).** Recall that (Ob$j$) is the obstruction (O$j$) of Question 9.6.18.

- (Ob0) is the bound $\mu' \le 0$, which is (H1). Corollary 9.26.20 resolves it: for each index $r$, either (H1) holds or the step is of the first kind, that is, $g - \wp(c'') = b^q$ with $c'' \in N_2$ and $b^q \in N_1$. Let $(s_1, s_2)$ be a pair of generators whose first level $N'$ is separable-algebraically maximal, and let the data $(x, s_1, s_2)$ satisfy the hypotheses of Definition 9.6.16. Apply Corollary 9.26.20 to these data, with $N'$ in the place of $N_1$. The first kind would give $g - \wp(c'') \in N'$, so the class $[g]_{N_2}$ would meet $N'$. This contradicts Proposition 9.59.17 with $M = N_2$. So (H1) holds at every index.
- (Ob1) has a negative answer (Theorem 9.47.7). The conclusion that (Ob2) to (Ob4) aim at is false in general (Corollary 9.47.9). Both results concern the data of Theorem 9.28.23, whose first level $N_1$ is not separable-algebraically maximal (Remark 9.59.11). Whether they persist over a separable-algebraically maximal first level is open. The descent that remains is Question 9.47.11.

Status: a remark of this project from the G-TERM research notes, checked by the referee report on them.

This statement is not in Lean.

The next lemma shows that the property "no immediate purely inseparable extension of degree $p$" survives the tame base change of Section 9.6. Here $n_0 \ge 1$ is prime to $p$, $y = (y_1, \dots, y_m)$ with $y_i^{n_0} = x_i$, $A = \{0, \dots, n_0 - 1\}^m$ and $\Gamma' = \frac{1}{n_0}\Gamma$, as in Lemma 4.5.4.

**Lemma 9.59.19 (the purely inseparable half survives the tame base change).** Let $B_1 \subseteq \tilde\Omega$ be a henselian field with $h(K_0) \subseteq B_1$, the value group $\Gamma$ and the residue field $k$. Assume that $B_1$ has no proper immediate purely inseparable extension of degree $p$. Then $B_1(y)$ has no proper immediate purely inseparable extension of degree $p$.

Status: a result of this project from the G-TERM research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* By Lemma 4.5.4, $(y^a)_{a \in A}$ is a basis of $B_1(y)$ over $B_1$, and $B_1(y)$ has the value group $\Gamma'$. A proper purely inseparable extension of $B_1(y)$ of degree $p$ has the form $B_1(y)(\vartheta)$ with $\vartheta^p = u \in B_1(y) \setminus B_1(y)^p$. Fix such $u$ and $\vartheta$.

The decomposition. Choose $p' \ge 1$ with $pp' \equiv 1 \pmod{n_0}$. For $a \in A$ let $a^* \in A$ be the reduction of $p'a$ modulo $n_0$, coordinate by coordinate. The map $a \mapsto a^*$ is a bijection of $A$, because $p'$ is invertible modulo $n_0$. Also $a - pa^* \equiv 0 \pmod{n_0}$, so $y^a = (y^{a^*})^px^{c_a}$ with $c_a = (a - pa^*)/n_0 \in \mathbb{Z}^m$. Write $u = \sum_ay^au_a$ with $u_a \in B_1$. Then
$$u = \sum_{a \in A}(y^{a^*})^pw_a, \qquad w_a = x^{c_a}u_a \in B_1,$$
and $\vartheta = \sum_ay^{a^*}\omega_a$ with $\omega_a = w_a^{1/p} \in B_1^{1/p}$.

The value of a difference. Since $a \mapsto a^*$ is a bijection, each $c \in B_1(y)$ has the form $c = \sum_ay^{a^*}c_a$ with $c_a \in B_1$. Then $\vartheta - c = \sum_ay^{a^*}(\omega_a - c_a)$. The element $\omega_a - c_a$ lies in $B_1^{1/p}$, whose value group is $\frac1p\Gamma$. The value $\nu(y^{a^*})$ lies in $\frac{1}{n_0}\Gamma$. Since $\gcd(n_0, p) = 1$ and $\Gamma$ is free with the basis $\nu(x_i)$, we have $\frac{1}{n_0}\Gamma \cap \frac1p\Gamma = \Gamma$. So the cosets $\nu(y^{a^*}) + \frac1p\Gamma$ are distinct for distinct $a^*$. Hence the nonzero terms have distinct values, and
$$\nu(\vartheta - c) = \min_{a \in A}\big(\nu(y^{a^*}) + \nu(\omega_a - c_a)\big).$$
The $c_a$ can be chosen independently. So
$$D = \operatorname{dist}(\vartheta, B_1(y)) = \min_{a \in A}\big(\nu(y^{a^*}) + \operatorname{dist}(\omega_a, B_1)\big).$$

The conclusion. Suppose that $B_1(y)(\vartheta)/B_1(y)$ is immediate. It has degree $p$, so $\nu(\vartheta - B_1(y))$ has no largest element by Lemma 9.33.20, and $D$ is not attained.

1. Let $D = \infty$. Then $\operatorname{dist}(\omega_a, B_1) = \infty$ for each $a$. Suppose that some $\omega_a \notin B_1$. Then $B_1(\omega_a)/B_1$ is purely inseparable of degree $p$, since $\omega_a^p \in B_1$. The set $\nu(\omega_a - B_1)$ is unbounded, so it has no largest element, and $B_1(\omega_a)/B_1$ is immediate by Lemma 9.33.20. This contradicts the hypothesis. So each $\omega_a \in B_1$. Then $\vartheta \in B_1(y)$ and $u \in B_1(y)^p$, a contradiction.
2. Let $D < \infty$. Suppose that each $a$ that realizes the minimum has $\operatorname{dist}(\omega_a, B_1)$ attained. Choose $c_a$ that attains it for these $a$, and choose $c_a$ with $\nu(y^{a^*}) + \nu(\omega_a - c_a) > D$ for the other $a$. Then $\nu(\vartheta - c) = D$, and $D$ is attained, a contradiction. So some $a$ realizes the minimum with $\operatorname{dist}(\omega_a, B_1)$ finite and not attained. Then $\omega_a \notin B_1$, and $B_1(\omega_a)/B_1$ is purely inseparable of degree $p$. By Lemma 9.33.20 it is immediate. This contradicts the hypothesis. $\square$

**Proposition 9.59.20 (steps of degree $p$ form keep the first level).** Let $L \subseteq \tilde\Omega$ be a henselian field that is immediate over $K_0$. Let $z \in L$, and let $(E_z, L, W)$ be a frame. Let $\wp(\theta) = g$ be a defect step over $L$. Assume that $[g]_L$ has a representative $a_0 + a_1W + uW^p$ of degree $p$ form with $a_0, a_1, u \in E_z$, and that this representative has an $E_z$-point $(b, c)$ in the sense of Lemma 9.45.2, for instance $(0, 0)$ when $a_0 = 0$. Replace $W$ by $W - b$ as in Lemma 9.45.2, part 1.

1. Assume that $E_z$ has no proper immediate purely inseparable extension of degree $p$, for instance that $E_z$ is p.i.-maximal. Then $z$ is a partner of the step.
2. Assume that $E_z$ is algebraically maximal. Then the class $[g]_L$ does not meet $E_z$, and it contains a t-coordinate $V$ of $L$ over $E_z$. Let $\theta'$ satisfy $\theta' - \theta \in L$ and $\wp(\theta') = V$. Then $L(\theta) = h(k(x, z, \theta')) = E_z(\theta')^h$, the element $\theta'$ is a t-element over $E_z$ with $\operatorname{dist}(\theta', E_z) \le 0$, and $(E_z, L(\theta), \theta')$ is a frame with the same first level. Moreover $\operatorname{dist}(V, E_z) = p\operatorname{dist}(\theta', E_z)$.
3. Parts 1 and 2 hold with $x$ replaced by $y$, $K_0$ by $k(y)$ and $\Gamma$ by $\Gamma'$: for $L$ henselian and immediate over $k(y)$, $E_z = h(k(y, z))$, and frames over $k(y)$.

Status: a result of this project from the G-TERM research notes, checked by the referee report on them, with the repairs R2, R3 and R10 of the report. It is relative to Proposition 9.45.5, read for a henselian field $L$ that is immediate over $K_0$, as explained in the proof. The claim of part 2 that the class contains a t-coordinate needs the algebraic maximality of $E_z$.

This statement is not in Lean.

*Proof.* (1) Proposition 9.45.5 is stated for $N_2$. Its proof uses only that the field is henselian, immediate over $K_0$, and has a frame over $E_z$: it goes through Theorem 9.35.4, Theorem 9.32.19, Proposition 9.32.3, Lemma 9.45.2 and Lemma 9.43.1, and Lemma 9.43.1 itself works in the frame over $E_z$. So Proposition 9.45.5 holds for $L$. The proof of Theorem 9.49.6, part 1, makes the same observation for the fields of the chain over $k(y)$. Case 3 of Proposition 9.45.5 is the unattained obstruction: the number $\delta = \operatorname{dist}(\vartheta, E_z)$ with $\vartheta = u^{1/p}$ is finite and not attained. Then $\vartheta \notin E_z$, so $E_z(\vartheta)/E_z$ is purely inseparable of degree $p$, and it is immediate by Lemma 9.33.20. This is the argument of Remark 9.48.5, and it contradicts the hypothesis. So case 1 or case 2 of Proposition 9.45.5 holds, and in both cases $z$ is a partner.

(2) An algebraically maximal field is p.i.-maximal, so part 1 applies. The field $L$ is henselian and immediate over $E_z$. By Proposition 9.59.17 with $N' = E_z$ and $M = L$, the class $[g]_L$ does not meet $E_z$. So case 2 of Proposition 9.45.5 is excluded, and case 1 holds: the class contains a t-coordinate $V$ of $L$ over $E_z$. Let $\theta'$ be as in the statement.

The field. We have $L = E_z(V)^h$, and $L(\theta) = L(\theta')$. The field $h(k(x, z, \theta'))$ is henselian, and it contains $E_z$ and $V = \wp(\theta')$. So it contains $h(E_z(V)) = L$, and it contains $\theta'$. So it contains $L(\theta')$. Conversely, $L(\theta)$ is henselian, because it is finite over $L$, and it contains $x$, $z$ and $\theta'$. So $L(\theta) = h(k(x, z, \theta'))$. Since $E_z \subseteq h(k(x, z, \theta'))$, this field is also $E_z(\theta')^h$.

The type. The element $V$ is a t-element over $E_z$, so it is transcendental over $E_z$ (Lemma 3.58.4, part 3). Hence $\theta'$ is transcendental over $E_z$. Apply Proposition 9.26.8, part 0, with $B = E_z$, with the henselian field $L$ in the place of $B_2$, $w = V \in L$ and $\theta_0 = \theta' \notin L$. It gives $\operatorname{dist}(\theta', E_z) \le 0$. The extension $E_z(\theta')/E_z$ is immediate, because it lies in $L(\theta)$, which is immediate over $K_0$. By Lemma 9.59.3, $\theta'$ is a t-element over $E_z$. No input from [ER2] is used.

The frame. The field $E_z$ is henselian with $h(K_0) \subseteq E_z$, the value group $\Gamma$ and the residue field $k$. The field $L(\theta)$ is henselian and immediate over $E_z$. The element $\theta'$ is a t-coordinate of $L(\theta)$ over $E_z$, because it is a t-element and $L(\theta) = E_z(\theta')^h$. So $(E_z, L(\theta), \theta')$ is a frame. Finally, $V$ is a t-element over $E_z$, $\wp(\theta') = V$ and $\operatorname{dist}(\theta', E_z) \le 0$. Proposition 9.26.8, part 2, gives $p\operatorname{dist}(\theta', E_z) = \operatorname{dist}(V, E_z)$, because $\theta'$ is a t-element.

(3) The proof is the same. Proposition 9.45.5 and Lemma 9.43.1 hold over $k(y)$ in tier (a) of Theorem 9.49.6, with the partner of Definition 9.49.1, part 6. Proposition 9.59.17, Lemma 9.59.3, Lemma 9.33.20 and Proposition 9.26.8 do not depend on the base field $K_0$. $\square$

Over an algebraically maximal $E_z$, the hypothesis that the representative has an $E_z$-point can be weakened to the hypothesis that it does not satisfy (BAL) (Theorem 9.70.7 and Corollary 9.70.8).

**Remark 9.59.21 (what algebraic maximality of the base does to Sections 9.45 and 9.49).** Let $(E_z, L, W)$ be a frame over $k(x)$ or over $k(y)$ with $E_z$ algebraically maximal.

1. No representative $a_0 + a_1W + uW^p$ with $a_0, a_1, u \in E_z$ of a class over $L$ is in the unattained obstruction, by the argument of Remark 9.48.5. The obstruction depends only on $\delta$, $\chi$ and $\xi$, which do not involve $a_0$. So the hypothesis of Theorem 9.49.15 never holds for such a frame, and case 3 of Proposition 9.45.5 never occurs.
2. Let the frame be over $k(y)$ with $L = L_i$, and let $z$, $V$ and $\theta'$ be as in Theorem 9.49.13. By Proposition 9.59.20, part 3, the element $\theta'$ is a t-element over $E_z$, and $\mu = \operatorname{dist}(V, E_z)$ equals $p\delta$ with $\delta = \operatorname{dist}(\theta', E_z)$. Assume that $\operatorname{dist}(\theta', K') = s_g/p$. The inequalities $(*)$ in the proof of Theorem 9.49.13 give $\operatorname{dist}(\theta', K') \le \delta \le s_g/p$, so $\delta = s_g/p$, and then $\mu = p\delta = s_g$. So condition (ii) of Theorem 9.49.13 reduces to $\operatorname{dist}(\theta', K') = s_g/p$.
3. No class of a defect step over $L$ meets $E_z$ (Proposition 9.59.17).
4. Let the data lie in cell 2 with $N_1$ algebraically maximal, as for the Hahn bases of Corollary 9.41.5, part 3, and let $(N_1, N_2, t_2)$ be a frame. Then each defect step over $N_2$ whose class has a representative of degree $p$ form in this frame, with coefficients in $N_1$ and an $N_1$-point, has the partner $t_1$. This is Proposition 9.59.20, part 1, with $z = t_1$ and $E_z = N_1$. By part 2 of that proposition, the frame over $N_1$ persists after the step.

Status: a remark of this project from the G-TERM research notes, checked by the referee report on them, with the repair R9 of the report.

This statement is not in Lean.

### Part F. A criterion for condition (ii)

We now put the pieces together. The tame reduction of Section 9.6 turns $N_2$, over a tame extension of the first level, into a tower of Artin-Schreier defect steps. Proposition 9.59.20 carries the frame along the tower when each step is of degree $p$ form with a point. Kuhlmann's descent then brings the result back to $N'$.

**Theorem 9.59.22 (a criterion for (ii)).** Let $s_1 \in N_2$ satisfy (FD) and (i), and let $N_2/N'$ be separable. Take $t$ and $N'' = h(k(x, s_1, t))$ as in Proposition 9.59.14.

1. (Tame reduction.) There is $n_0 \ge 1$ prime to $p$ such that $N_2(y)$ is the top of a tower
$$N''(y) = L_0 \subseteq L_1 \subseteq \dots \subseteq L_n = N_2(y)$$
of defect steps $L_{i + 1} = L_i(\theta_i)$ with $\wp(\theta_i) = g_i \in L_i$. All the $L_i$ have the value group $\Gamma'$ and the residue field $k$. Moreover $N''(y) = h(k(y, s_1, t))$, $E_{s_1}(y) = h(k(y, s_1))$, and $t$ is a t-element over $E_{s_1}(y)$.
2. Fix such a tower, and put $B = E_{s_1}(y)$. Assume the following.
   - (AM-tame) $B$ is separable-algebraically maximal. This always holds under (i) (Theorem 9.70.3), and it is trivial if $n_0 = 1$.
   - (DEG-p) For each $i$, if $L_i$ has a t-coordinate over $B$, then for some t-coordinate $W$ of $L_i$ over $B$ the class $[g_i]_{L_i}$ has a representative $a_0 + a_1W + uW^p$ with $a_0, a_1, u \in B$ and a $B$-point.

   Then (ii) holds for $s_1$: $N_2 = h(k(x, s_1, s))$ for some $s \in N_2$.

Status: a result of this project from the G-TERM research notes, checked by the referee report on them, with the repairs R2, R3, R4 and R13 of the report. Part 2 is a conditional result. It is relative to Theorem 2.6.8 [ER2] and to Proposition 9.59.20. The hypothesis (AM-tame) always holds (Theorem 9.70.3). The hypothesis (DEG-p) is open (Question 9.59.26 and Section 9.70). On (O2) its conclusion is false, so (DEG-p) fails there (Corollaries 9.59.23 and 9.70.13). (DEG-p) at step $i$ is (C-step) at step $i$ (Theorem 9.75.2); see Theorem 9.75.18 for the route on the fields of (O) with $\tau = 1$. Theorem 9.76.3 extends part 2 to every finite, separable, immediate $L \supseteq N_2$.

This statement is not in Lean.

*Proof.* (1) We use the proof of Proposition 9.6.7, part 1, with the pair $(N_2, L_s)$ replaced by $(N'', N_2)$. That proof uses three facts about the lower field: it is henselian with the residue field $k$; each of its nonzero elements is $c_0x^e$ times a $1$-unit, because it is immediate over $K_0$; and its $1$-units have $n_0$-th roots in it. The field $N''$ has these three properties. It also uses that the upper field is a finite separable immediate extension of the lower field. This holds for $N_2/N''$ by Proposition 9.59.14, part 2. So we get $n_0$ and the tower. Lemma 4.5.4 for $B_1 = N''$ and for $B_1 = N_2$ gives the value group $\Gamma'$ and the residue field $k$ at both ends, so each step is immediate. The equalities of fields are the argument of Proposition 9.6.7, part 2. By Proposition 9.59.14, part 1, $t$ is a t-element over $E_{s_1}$. By Lemma 9.6.1, part 3, it stays a t-element over the algebraic extension $E_{s_1}(y)$, with the same distance.

(2) The base. The field $E_{s_1}$ is algebraically maximal by Corollary 9.59.5. So it has no proper immediate purely inseparable extension of degree $p$, and by Lemma 9.59.19 neither has $B$. We show that $B$ is algebraically maximal. Let $B'/B$ be a proper immediate algebraic extension. By (AM-tame), which holds by Theorem 9.70.3, the separable closure of $B$ in $B'$ is $B$, so $B'/B$ is purely inseparable. Take $a \in B' \setminus B$, and let $e$ be the least integer with $a^{p^e} \in B$. Then $e \ge 1$, and $b = a^{p^{e - 1}}$ satisfies $b \notin B$ and $b^p \in B$. The extension $B(b)/B$ is purely inseparable of degree $p$, and it is immediate as a subextension of $B'/B$. This contradicts Lemma 9.59.19. If $n_0 = 1$, then $B = E_{s_1}$, and (AM-tame) is (i).

The induction. Put $W_0 = t$. The field $L_0 = h(k(y, s_1, t))$ equals $B(t)^h$, and $L_0/B$ is immediate. So $(B, L_0, W_0)$ is a frame over $k(y)$ by part 1. Let $(B, L_i, W_i)$ be a frame. Then $L_i$ has a t-coordinate over $B$, and (DEG-p) gives a t-coordinate $W$ of $L_i$ over $B$ and a representative of degree $p$ form with a $B$-point. The triple $(B, L_i, W)$ is a frame. Proposition 9.59.20, parts 2 and 3, with $z = s_1$, gives $\theta'_i$ with $\theta'_i - \theta_i \in L_i$ such that $(B, L_{i + 1}, \theta'_i)$ is a frame. Put $W_{i + 1} = \theta'_i$. At the end $N_2(y) = L_n = B(W_n)^h$.

The descent to $N'$. Since $y$ is algebraic over $N_2$, Lemma 4.5.4 for $B_1 = N_2$ gives $W_n = \sum_{a \in A}y^as_a$ with $s_a \in N_2$. Let $F'$ be as in Proposition 9.59.14, part 2, and put $F_1 = F'(s_a : a \in A) \subseteq N_2$. Then $F_1$ is finitely generated over $N'$, and $h(F_1) = N_2$. The compositum $F_1.B = F_1(y)$ contains $W_n$, and $B(W_n) \subseteq F_1(y) \subseteq N_2(y) = B(W_n)^h$. So $F_1.B/B$ is henselian rational, with the transcendence basis $\{W_n\}$. The extension $B/N'$ is tame. Indeed, it has the degree $n_0^m$ by Lemma 4.5.4, the index $(\Gamma' : \Gamma) = n_0^m$ prime to $p$, and the residue degree 1, so it is defectless. For a subextension $E''/N'$ the index divides $n_0^m$, the residue field is $k$, and the defect is 1, because the defect is multiplicative in towers. So Definition 2.6.1 holds. Proposition 9.59.14, part 3, shows that $F_1/N'$ is henselian rational, and part 4 gives (ii). $\square$

On the fields with $\tau(F) = 1$, Theorem 9.59.22 is a sufficient condition for (TERM), through Proposition 9.48.9, part 2. On the fields with $\tau(F) = 2$ it is a sufficient condition for (TERM) as well, and so for the statement that the field is not in (O2). This gives the following corollary.

**Corollary 9.59.23 (the criterion on (O2)).** Let $F$ lie in (O2). Let $s_1 \in N_2$ satisfy (i), and let $N_2/N'$ be separable.

1. Condition (ii) fails for $s_1$.
2. For each tower as in Theorem 9.59.22, part 1, (DEG-p) fails.
3. HR$_{\mathrm{sep}}(N')$ fails.
4. Assume that every field of T5-R in cell 4 with $\tau(F) = 2$ has an element $s_1$ with (i) and $N_2/E_{s_1}$ separable. Assume moreover that Question 9.59.26 has a positive answer. Then (TERM) holds for all data of T5-R in cell 4 with $\tau(F) = 2$, and (O2) is empty.

Status: a result of this project from the referee report on the G-TERM research notes, which asks for it in its repair R8.

This statement is not in Lean.

*Proof.* A field of (O2) is a field of cell 4 with $\tau(F) = 2$. So $s_1$ satisfies (FD) (Theorem 9.59.4, part 2, applied to $s_1$ and to $t_1$). (1) If (ii) held, Proposition 9.59.6, part 3, with Corollary 9.59.5, would give a henselian good pair $(s_1, s)$. This contradicts Corollary 9.60.7, part 3. Part 1 is also Corollary 9.63.10, part 1, with Corollary 9.59.5 in place of Lemma 2.6.11. (2) By part 1, Theorem 9.59.22 and Theorem 9.70.3. (3) By part 1 and Proposition 9.59.14, part 4. (4) Let $F$ be such a field, and let $s_1$ be as assumed. Theorem 9.70.3 gives (AM-tame) for each tower, and Corollary 9.70.4 shows that $B$ is algebraically maximal. A positive answer to Question 9.59.26 then gives (DEG-p) for each tower. So Theorem 9.59.22 gives (ii), and Proposition 9.59.6, part 3, gives a henselian good pair. So (TERM) holds for $F$. If some field of (O2) existed, this would contradict part 1. $\square$

**Remark 9.59.24 (on the hypotheses of Theorem 9.59.22).**

(AM-tame). It is automatic if $n_0 = 1$ (compare Proposition 9.49.16). Lemma 9.59.19 is its purely inseparable half. There is also a partial result for the separable half. Let $\alpha$ lie in an immediate separable algebraic extension of $B = E_{s_1}(y)$, with $\alpha \notin B$. Assume that $E_{s_1}(\alpha)$ has the value group $\Gamma$. Then $E_{s_1}(\alpha)/E_{s_1}$ has the residue field $k$ and the value group $\Gamma$, so it is immediate. It is separable, because $B/E_{s_1}$ is Galois (Lemma 4.5.4). So $\alpha \in E_{s_1}$ by (i), against $\alpha \notin B$. Hence a counterexample to (AM-tame) needs an $\alpha$ for which $E_{s_1}(\alpha)/E_{s_1}$ is ramified. Theorem 9.70.3 shows that no counterexample exists. Its proof does not adjoin $\alpha$ to $E_{s_1}$. It passes to a finite level of the tame tower where the defect becomes an immediate Artin-Schreier extension of distance 0, and descends the $p$-part of its Galois closure to $E_{s_1}$ by a Schur-Zassenhaus complement.

(DEG-p). Over $K_0^h$ the analogue is the dominant index theorem, Theorem 4.4.4, which uses (B1) and (B4). At the second level the dominant index question has a negative answer (Theorem 9.28.23), but there the base $N_1$ is not separable-algebraically maximal (Remark 9.59.11). Algebraic maximality of the base does not by itself exclude the configuration (D-aa) of Section 9.40, in which both frames have an attained obstruction (Proposition 9.40.12). We do not know whether its classes have representatives of degree $p$ form with a point. When the base of the frame is algebraically maximal, they have none (Corollary 9.70.8, part 4).

The point. Let $a_0 \in E_z$ with $E_z$ algebraically maximal. By Proposition 9.59.17 with $M = E_z$, the equation $\wp(X) = a_0$ is not a defect step over $E_z$. So either it has a root $c \in E_z$, and then $(0, c)$ is an $E_z$-point of each representative with this $a_0$, or $E_z(X)/E_z$ is of degree $p$ and not immediate. In the second case it is ramified, because the residue field $k$ is algebraically closed. A point also exists when $\nu(a_0 + a_1b + ub^p) \ge 0$ for some $b \in E_z$ (Lemma 9.45.2, part 2). Theorem 9.70.7 describes the representatives with no point: over an algebraically maximal $E_z$, a representative of degree $p$ form gives a t-coordinate, or it is balanced, and then it has no point.

So the step K3 of Remark 9.59.16 splits in two. In degree $p$, the density in the perfect hull is replaced by the absence of an immediate purely inseparable extension of degree $p$, which every algebraically maximal base has. For representatives of degree $p$ form with a point this is proved (Proposition 9.59.20). In higher degree the question is open. It is the dominant index question over $E_{s_1}$.

Status: a remark of this project from the G-TERM research notes, checked by the referee report on them, with the repairs R2, R3 and R4 of the report.

This statement is not in Lean.

**Question 9.59.25 ((AM-tame)).** Let the data be data of Target T5, let $s_1 \in N_2$ be transcendental over $K_0$ with $\operatorname{dist}(s_1, K_0) < \infty$, and let $E_{s_1}$ be algebraically maximal. Let $n_0 \ge 1$ be prime to $p$, and let $y$ be as in Lemma 9.59.19. Is $E_{s_1}(y)$ separable-algebraically maximal?

Status: answered. The answer is yes, for every $n_0$ prime to $p$, without the hypothesis $\operatorname{dist}(s_1, K_0) < \infty$, and with $E_{s_1}$ only separable-algebraically maximal (Theorem 9.70.3). A question of this project from the G-TERM research notes, checked by the referee report on them.

This statement is not in Lean.

**Question 9.59.26 ((DEG-p$\forall$)).** Let $B = h(k(y, z))$ be algebraically maximal, let $(B, L, W)$ be a frame over $k(y)$, and let $\wp(\theta) = g$ be a defect step over $L$. Does $[g]_L$ have a representative $a_0 + a_1W' + uW'^p$ with $a_0, a_1, u \in B$ and a $B$-point, in some frame $(B, L, W')$?

Status: open. A question of this project from the referee report on the G-TERM research notes, which states it in its repair R4. A positive answer gives (DEG-p) of Theorem 9.59.22 for every tower whose base is algebraically maximal. It is equivalent to (PART$\forall$) (Proposition 9.70.9). At each defect step it is the condition (C-step), which does not depend on the coordinate (Theorem 9.75.2). Its failures are of three kinds (Theorem 9.75.8). For each class it is equivalent to positive answers to Questions 9.70.11 and 9.70.12. With Corollary 9.70.4, a positive answer gives (DEG-p) for every tower of Theorem 9.59.22. Where (S1) of Section 9.76 holds, a positive answer gives (SEP) (Corollary 9.76.6).

This statement is not in Lean.

**Question 9.59.27 (existential closedness of the first level).** Let $s_1 \in N_2$ satisfy (FD) and (i). Is $E_{s_1}$ existentially closed in $N_2$, in the language of valued fields? Is it existentially closed in each immediate function field of transcendence degree 1 over it?

Status: open. A question of this project from the G-TERM research notes, checked by the referee report on them. By Proposition 9.59.13, part 3, a positive answer to the first question is necessary for (ii). The second question is the question after Proposition 2.6.24 with $E_{s_1}$ as the base.

This statement is not in Lean.

**Question 9.59.28 (a first coordinate with (i) on cell 4).** Let the data be data of T5-R in cell 4. Is there $s_1 \in N_2$, transcendental over $K_0$, such that $E_{s_1}$ is separable-algebraically maximal and $N_2/E_{s_1}$ is separable?

Status: open. A question of this project from the G-TERM research notes, checked by the referee report on them. By Proposition 9.59.8, $s_1$ cannot be the first member of a generating pair of $F$. The question is meaningful on (O2) as well. There a positive answer for all fields, with a positive answer to Question 9.59.26, would make (O2) empty (Corollary 9.59.23, part 4, and Theorem 9.70.3). Section 9.81 settles part of the question. At the field $F_{ex}$ of Section 9.71 the answer is negative (Theorem 9.81.13, part 4). On the fields of cell 4 in Setting NB of Section 9.81 a positive answer is the statement (AM$_E$) (Theorem 9.81.7). On (O1-bi) the question becomes Question 9.81.15. In Setting NB a positive answer is (TERM) at $F$ together with the algebraic maximality of $A(E)$ (Corollary 9.81.9, part 2), and Theorem 9.82.1 gives the exact form of (TERM) there.

This statement is not in Lean.

### Part G. The known data

**Example 9.59.29 (the results on the worked examples).**

1. The Hahn bases with (H1'), (H2) and the (SEP) of Section 9.33, such as the series E5 of Example 9.33.38. The field $h(K_0(Y))$ is algebraically maximal (Corollary 9.41.5, part 3), and $(Y, z)$ is a henselian good pair, so (ii) holds for $Y$ (Example 9.48.11, part 1). Here $\operatorname{dist}(Y, K_0) = 0$ (Theorem 9.37.2, part 3), so Corollary 9.59.5 applies, and it agrees. The field $F^\flat$ lies in cell 3, and neither $F^\flat$ nor $F^\sharp$ lies in (O2) (Corollary 9.41.5, part 5). This agrees with Proposition 9.59.8: a generating pair of a field of cell 4 cannot have an algebraically maximal first level.
2. The one-class bases. The base is not separable-algebraically maximal (Corollary 9.44.3), so the coordinate $Y$ fails (i).
3. Setting H and Example 9.6.19. The first level $N_1 = h(k(x, B))$ with $B \in H^p$ fails (i) by Proposition 9.59.10. The field $L = h(k(x, \theta, t_2))$ of Example 9.6.19, part 3, has the first coordinate $\theta$. Whether $E_\theta$ is separable-algebraically maximal is open.
4. Theorem 9.28.23. The first level $N_1$ fails (i) (Remark 9.59.11). In the frame $(N_1, N_2, t_2)$ the step $g = t_1 + \kappa_0t_2^p$ has the representative $a_0 + uW^p$ with $a_0 = t_1$, $a_1 = 0$, $u = \kappa_0$ and $W = t_2$. This representative has no $N_1$-point. Indeed, let $b, c \in N_1$ with $\wp(c) = t_1 + \kappa_0b^p$. Then $b \ne 0$, because $t_1 \notin \wp(N_1)$ (Lemma 9.28.14). So $\nu(t_1 - \wp(c)) = \nu(\kappa_0) + p\nu(b)$, which lies in $\nu(\kappa_0) + p\Gamma$. But $\nu(\kappa_0) \notin p\Gamma$, and the proof of Theorem 9.28.23, part 1, shows that $t_1 - \wp(c)$ has a value in $p\Gamma$ for each $c \in N_1$. Over an algebraically maximal base a class never meets the base (Proposition 9.59.17), so this mechanism is not available there.
5. Example 9.28.40. The element $t'_2 = t_1 + t_2$ has $\operatorname{dist}(t'_2, h(K_0)) = -p < \infty$. So Corollary 9.59.5 applies to $s_1 = t'_2$: the first level $E_{t'_2}$ satisfies (i) if and only if it is algebraically maximal. This is open.

Status: a remark of this project from the G-TERM research notes, checked by the referee report on them. It is proved by citation, except for the computation in item 4.

This statement is not in Lean.

### What stays open

- Question 9.59.28: whether some $s_1 \in N_2 \setminus F$ satisfies (i) on cell 4, with $N_2/E_{s_1}$ separable. The answer is negative at $F_{ex}$, and on the part of (O1) that is not bi-closed the question is (AM$_E$) (Section 9.81). On (O1-bi) it is Question 9.81.15.
- Condition (ii) itself over an algebraically maximal first level.
- (DEG-p) and the existence of points, Question 9.59.26, and its form along a tower, Question 9.75.19.
- Existential closedness of the first level, Question 9.59.27.
- Whether Theorem 9.47.7 and Corollary 9.47.9 persist over a separable-algebraically maximal first level (Remark 9.59.18).
- Whether (O2) is empty.

### Exercises

1. Prove Lemma 9.59.1 for $e = 2$ directly, without induction. *Hint:* apply the case $e = 1$ to $b^p$, and then to $b$.
2. Let $K$ have a finite $p$-basis $y$, and let $K'/K$ be separable algebraic. Show that $K' = K'^p(y)$. *Hint:* an element $\alpha \in K'$ is separable and purely inseparable over $K(\alpha^p)$.
3. In Proposition 9.59.13, part 3, let $b = \beta^p$ with $\beta \in N'^\times$. Check directly that $\wp(X_0) = a - bX_1^p$ has a solution in $N'$. *Hint:* $\wp(-a) = a - a^p$ in every characteristic $p$.
4. Let $\Gamma = \bigoplus_i\mathbb{Z}\gamma_i$ be free, and let $n_0$ be prime to $p$. Show that $\frac{1}{n_0}\Gamma \cap \frac1p\Gamma = \Gamma$. *Hint:* compare the coefficients at each $\gamma_i$, and use $\frac{1}{n_0}\mathbb{Z} \cap \frac1p\mathbb{Z} = \mathbb{Z}$.
5. Let $(E, N, W)$ be a frame, and let $[g]_N$ contain $a_0 + a_1W + uW^p$ with $a_0 = 0$. Show that $(0, 0)$ is an $E$-point, and that the twist of Lemma 9.45.2, part 1, does nothing. *Hint:* $\wp(0) = 0$.
6. Prove the deduction of Remark 9.59.21, part 2: if $\theta'$ is a t-element over $E_z$ and $\operatorname{dist}(\theta', K') = s_g/p$, then $\operatorname{dist}(V, E_z) = s_g$. *Hint:* use $(*)$ in the proof of Theorem 9.49.13 and Proposition 9.26.8, part 2.
7. Let $N'$ be henselian with the value group $\Gamma$ and the residue field $k$, and let $n_0$ be prime to $p$. Show that $N'(y)/N'$ is tame of degree $n_0^m$. *Hint:* Lemma 4.5.4 and the multiplicativity of the defect.
8. In the proof of Lemma 9.59.2, show that $N'' = N'(\eta^p)$ is immediate over $N'$ and that $\eta \notin N''$. *Hint:* $N'' \subseteq \hat N'$, while $\operatorname{dist}(\eta, N') < \infty$.

### What this section does not prove

- It does not prove (TERM) on any field of cell 4, and it does not decide Question 9.48.12 off (O2).
- It does not prove condition (ii) for any first level of a field of cell 4. Theorem 9.59.22 is conditional on (DEG-p). Its other hypothesis, (AM-tame), is Theorem 9.70.3.
- It does not find a first coordinate with (i) on cell 4.
- It does not prove that (O2) is empty. Corollary 9.59.23, part 4, is conditional.
- It does not remove Lemma 2.6.11 from Proposition 9.48.8, part (b), for first levels with an infinite distance.
- It does not prove that the obstructions (Ob1) to (Ob4) disappear over a maximal first level.

### The next step

The criterion of Theorem 9.59.22 rests on one open statement about an algebraically maximal first level: (DEG-p), and its universal form (DEG-p$\forall$). Section 9.70 proves (AM-tame) and reduces (DEG-p) to Questions 9.70.11 and 9.70.12. Section 9.75 reduces it to the condition (C-step) at each step. A first test is the Hahn bases of Corollary 9.41.5, part 3, and of Corollary 9.57.5, part 1, which are algebraically maximal and whose first levels can be written down. There one can try to compute the points of Question 9.59.26. The other open input is Question 9.59.28, the existence of a first coordinate with (i) on cell 4. On (O2) it would already be decisive together with Question 9.59.26 (Corollary 9.59.23, part 4).

### Status

- Lemmas 9.59.1, 9.59.2 and 9.59.19, Theorem 9.59.4, Corollary 9.59.5, Propositions 9.59.6, 9.59.8, 9.59.9, 9.59.10, 9.59.12, 9.59.13, 9.59.14, 9.59.17 and 9.59.20, and Theorem 9.59.22 are results of this project from the G-TERM research notes. The referee report on those notes checked them, found no wrong result, and we apply its repairs R1 to R13.
- Remarks 9.59.7, 9.59.11, 9.59.15, 9.59.16, 9.59.18, 9.59.21 and 9.59.24, Example 9.59.29 and Questions 9.59.25, 9.59.27 and 9.59.28 come from the G-TERM research notes, checked by the referee report on them.
- Corollary 9.59.23 and Question 9.59.26 come from the referee report on the G-TERM research notes (repairs R8 and R4).
- Lemma 9.59.3 is known in substance [Kap42, Theorem 3].
- Theorem 9.59.4, part 2, and Corollary 9.59.5 are relative to Lemma 9.24.16 and Corollary 9.24.8, whose proofs have not had an outside reading.
- Proposition 9.59.14, part 3, and Theorem 9.59.22 are relative to Theorem 2.6.8 [ER2]. Proposition 9.59.13, part 3, uses Proposition 2.6.24. Proposition 9.59.20 is relative to Proposition 9.45.5, read for a henselian field immediate over $K_0$.
- (AM-tame) is proved in Section 9.70 (Theorem 9.70.3), which answers Question 9.59.25. Section 9.70 also shows that (DEG-p) fails on (O2) (Corollary 9.70.13).
- None of the statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section separates the two conditions of Question 9.48.12. Condition (i) becomes algebraic maximality as soon as the first coordinate has a finite distance, and the proof uses Kaplansky's theory of pseudo Cauchy sequences [Kap42] and the $p$-degree of the completion [Kuh-book]. Condition (ii) is a relative form of Kuhlmann's henselian rationality [ER2], over a base that is algebraically maximal but neither perfect nor separably tame. Kuhlmann's own method enlarges the base until it becomes separably tame. Theorem 9.59.22 replaces that enlargement by the tame reduction of Section 9.6 and the frames of Sections 9.32 and 9.45, and reduces (ii) to two concrete statements. The existential closedness of Proposition 9.59.13 comes from Kuhlmann's work on existential closedness through Proposition 2.6.24.

- [ER2] F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508. Used: Theorem 2.6.8 in Proposition 9.59.14 and Theorem 9.59.22; Lemma 2.6.11 for comparison in Propositions 9.59.6 and 9.59.8; the steps of the proof of Theorem 2.6.6 in Remark 9.59.16.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, through fact (K4) of the Setting of Section 9.37, in Lemma 9.59.3, Proposition 9.59.12 and Remark 9.59.16, and through Proposition 2.6.24 in Proposition 9.59.13.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: through fact (a) of Section 3.45 and through Corollary 9.24.8, part (e), in Corollary 9.59.5.
