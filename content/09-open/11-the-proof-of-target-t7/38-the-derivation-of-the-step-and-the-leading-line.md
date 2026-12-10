---
title: The derivation of the step and the leading line
nodes: []
sources: [Tem13, Mat, Ful93, Abh56s]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The derivation of the step and the leading line

Problem 11.35.11 asks for a good ring of $E$ on which the saturated log form of a step does not vanish at the closed point. Part 1 is the obstructed step of case D with $m = 3$ (Problems 11.29.17, 11.33.12 and 11.9.9). Part 2 is the same question for $m = 2$. This section does not solve either part. It gives two new reformulations of the question, and it proves the answer for two natural classes of generators with any $m$. It ends with a smaller open statement for $m = 2$.

The first reformulation looks at the step from above. On a regular local ring $S$ of $E'$ the derivations of $E'$ over $E$ form a free module of rank one, with a generator $D_S$ (Definition 11.38.1). The Taylor formula for $D_S$ (Lemma 11.38.2) shows that $D_S$ does not vanish at the closed point if and only if $S$ has a regular system of parameters with all elements but one in $E$. Then $S \cap E$ is a regular local ring of $E$, and $S$ is free over it (Proposition 11.38.3). So a generator of type T exists if and only if some regular local ring of $E'$ has such parameters whose values span a space of dimension $m$ (Theorem 11.38.4). As a consequence, a good ring of $E'$ makes the step unobstructed if $m$ of its parameters lie in $E$, or if its derivation is logarithmic along the parameters $X$ with a unit coefficient at $T$ (Corollary 11.38.5). This answers a part of the comment after Problem 11.29.17.

The second reformulation looks at the Newton polygon of one generator. The log Jacobian ideal along all coordinates does not change under the chart of Lemma 11.35.2 (Lemma 11.38.6). So a monomial ideal, up to a nonzero factor, is enough, and it becomes principal after one chart. For an expansion $f = \sum_\alpha u_\alpha y^\alpha$ of an element of $E^p(a)$ in a regular system of parameters whose values span a space of dimension $m$, the terms of smallest value lie on one line (Definition 11.38.7). If this leading line is nondegenerate, then one chart gives a generator of type M or of type T (Theorem 11.38.8). If the expansion is a polynomial whose terms outside $p\mathbb{Z}^{m+1}$ all have the same value, the step is unobstructed in all cases. Conversely each unobstructed step has an expansion with a nondegenerate leading line (Corollary 11.38.9). So the obstruction is exactly the degeneracy of all leading lines. For polynomial generators the degenerate case gives a new polynomial generator after one chart, and this defines a Newton process (Definition 11.38.10). Example 11.38.11 follows this process for $m = 2$, and Problem 11.38.13 asks if it always stops.

Local uniformization is known for $m \le 2$ ([Abh56s] for $m = 1$, Volume 3, Theorem 4.1.5 for $m = 2$), and Theorem 11.8.8, part 2, gives good rings above each step with $m \le 2$. So the results for $m = 2$ are about the method of good rings. A full proof for $m = 2$ by this method would be a template for $m = 3$, and we do not have it.

### The setting

We use the Setting of Section 11.8 and the notation of Section 11.35. So $k$ is an algebraically closed field of characteristic $p > 0$, $(E, \nu)$ is in the Setting with $m \ge 1$, $a \in E \setminus E^p$, $E' = E(\theta)$ with $\theta^p = a$, and $\nu$ also denotes the unique extension to $E'$ (Lemma 11.3.1). The field $E'$ is a finite extension of $E$, so it is in the Setting too. We have $E'^p = E^p(a) \subseteq E$. A *regular local ring of $E$ along $\nu$* is as in Section 11.35, and the same words for $E'$ mean a regular local ring $S \subseteq E'$, essentially of finite type over $k$, with fraction field $E'$ and dominated by $\nu$. Such a ring has residue field $k$ and dimension $m + 1$, and it is a unique factorization domain [Mat, Theorem 20.3]. By Lemma 4.4.1 a regular system of parameters $y = (y_1, \dots, y_{m+1})$ of such a ring is a family of coordinates, so $\operatorname{Der}_k(S)$ is free with the dual basis $\partial_1, \dots, \partial_{m+1}$ of $dy_1, \dots, dy_{m+1}$. For $h$ in a local ring with residue field $k$ we write $h(0)$ for its residue. We say that a family of elements of $E$ or $E'$ is *spreading* if the values of its elements span a $\mathbb{Q}$-vector space of dimension $m$. Types M and T and unobstructed steps are as in Definition 11.29.2, and $\omega^{\log}_R = \sum_iv_i\,d\log x_i + v_t\,dt$ is the saturated log form of Definition 11.33.1.

### The derivation of the step

The derivations of $E'$ that vanish on $E$ form the $E'$-vector space $\operatorname{Der}_E(E')$. It has dimension $1$, and it is spanned by the derivation $\partial_\theta$ with $\partial_\theta(\theta) = 1$, because $E' = E[X]/(X^p - a)$ and the derivative of $X^p - a$ is $0$ (Exercise 1). Its kernel is $E$, because $\partial_\theta(\sum_{i<p}e_i\theta^i) = \sum_{i<p}ie_i\theta^{i-1}$.

**Definition 11.38.1 (the derivation of the step).** Let $S$ be a regular local ring of $E'$ along $\nu$ with a regular system of parameters $y$.

1. The *derivation of the step* on $S$ is an element $D_S = \sum_jc_j\partial_j$ of $\operatorname{Der}_k(S)$ with $D_S \in E'^\times\partial_\theta$, whose coefficients $c_j = D_S(y_j)$ have no common prime factor in $S$.
2. $D_S$ is *regular at the closed point* if $D_S(\mathfrak{m}_S) \not\subseteq \mathfrak{m}_S$, that is, if $c_j(0) \ne 0$ for some $j$.
3. A regular system of parameters $(y_1, \dots, y_{m+1})$ of $S$ is *adapted to the step* if $y_2, \dots, y_{m+1} \in E$.

This statement is not in Lean.

Status: a definition of this project.

The derivation exists: write $\partial_\theta = \sum_j\alpha_j\partial_j$ with $\alpha_j = \partial_\theta(y_j) \in E'$, clear the denominators, and divide by the greatest common divisor. As in Lemma 11.33.2, part 1, we have $\operatorname{Der}_k(S) \cap E'\partial_\theta = S\,D_S$. So $D_S$ is unique up to a unit of $S$, and it does not depend on $y$ (Exercise 1). Condition 2 also does not depend on $y$. The derivation $D_S$ is the dual object of the saturated form $\omega_R$ of Definition 11.33.1: a form on $E$ with kernel the derivations that kill $a$, and a derivation on $E'$ that kills $E$.

**Lemma 11.38.2 (the Taylor projection).** Let $S$ be a regular local ring of $E'$ along $\nu$.

1. If $(y_1, \dots, y_{m+1})$ is adapted to the step, then $D_S = u\partial_1$ with $u \in S^\times$. So $D_S$ is regular at the closed point, and $D_S(y_1)$ is a unit.
2. Conversely, let $D_S$ be regular at the closed point, and let $y$ be a regular system of parameters with $D_S(y_1) \in S^\times$. Put $D = D_S/D_S(y_1)$. Then $D^p = 0$ on $S$. The map
$$\pi(s) = \sum_{i=0}^{p-1}\frac{(-y_1)^i}{i!}D^i(s)$$
maps $S$ into $S \cap E$, and $\pi(s) - s \in y_1S$ for each $s \in S$. So $(y_1, \pi(y_2), \dots, \pi(y_{m+1}))$ is a regular system of parameters of $S$ that is adapted to the step.
3. In both cases $y_1 \notin E$, $y_1^p \in E^p(a) \setminus E^p$ and $E' = E(y_1)$.

This statement is not in Lean. The Taylor formula for one derivation $\delta$ with $\delta^p = 0$ and $\delta(y) = 1$ is `Singularity.exists_taylor`, and the uniqueness of its coefficients is `Singularity.taylor_coeff_unique`.

Status: result of this project, not in a journal. No outside referee has read this proof. The proof is elementary. The map $\pi$ is the map $P$ of the Taylor lemma, Lemma 4.4.13, with $s = 1$, here for a derivation of a ring of $E'$ and not of $E$.

*Proof.* Part 1. For $j \ge 2$ we have $y_j \in E$, so $c_j = D_S(y_j) = 0$. The coefficients of $D_S$ have no common prime factor, and $c_1 \ne 0$ because $D_S \ne 0$. So $c_1$ has no prime factor, and it is a unit.

Part 2. The $p$-th power of a derivation of a ring of characteristic $p$ is a derivation, by the Leibniz formula for $D^p(st)$, whose binomial coefficients $\binom{p}{i}$ with $0 < i < p$ vanish. So $D^p$ is a derivation of $S$. It extends to $E'$ and it vanishes on $E$, so $D^p = \lambda D$ with $\lambda \in E'$. We have $D(y_1) = 1$ and $D^p(y_1) = D^{p-1}(1) = 0$. So $\lambda = 0$ and $D^p = 0$. The elements $i!$ with $i < p$ are units, so $\pi(S) \subseteq S$. We compute $D(\pi(s))$. The derivative of $(-y_1)^i$ is $-i(-y_1)^{i-1}$. So
$$D(\pi(s)) = -\sum_{i=1}^{p-1}\frac{(-y_1)^{i-1}}{(i-1)!}D^i(s) + \sum_{i=0}^{p-1}\frac{(-y_1)^i}{i!}D^{i+1}(s) = \frac{(-y_1)^{p-1}}{(p-1)!}D^p(s) = 0,$$
because the terms of the first sum cancel the terms of the second sum with $i \le p - 2$. The kernel of $D$ on $E'$ is the kernel of $\partial_\theta$, which is $E$. So $\pi(s) \in S \cap E$. The terms of $\pi(s)$ with $i \ge 1$ lie in $y_1S$, so $\pi(s) - s \in y_1S$. Then the ideal $(y_1, \pi(y_2), \dots, \pi(y_{m+1}))$ is $(y_1, y_2, \dots, y_{m+1}) = \mathfrak{m}_S$. It is generated by $m + 1 = \dim S$ elements, so these elements are a regular system of parameters, and it is adapted.

Part 3. In both cases $D(y_1) \ne 0$ for a nonzero multiple $D$ of $D_S$, so $y_1 \notin E$. We have $y_1^p \in E'^p = E^p(a)$. If $y_1^p = e^p$ with $e \in E$, then $y_1 = e$, because $p$-th roots are unique in characteristic $p$. So $y_1^p \notin E^p$. Finally $E \subsetneq E(y_1) \subseteq E'$ and $[E' : E] = p$ is prime, so $E(y_1) = E'$. $\square$

**Proposition 11.38.3 (the ring below).** Let $S$ be a regular local ring of $E'$ along $\nu$ with an adapted regular system of parameters $y$, and let $A = S \cap E$.

1. Each $s \in S$ has a unique expression $s = \sum_{i=0}^{p-1}y_1^ia_i$ with $a_i \in A$, namely $a_i = \pi(D^i(s))/i!$ with $D$ and $\pi$ as in Lemma 11.38.2. So $S = A[y_1]$ is a free $A$-module with the basis $1, y_1, \dots, y_1^{p-1}$.
2. $A$ is a regular local ring of $E$ along $\nu$, with $\mathfrak{m}_A = \mathfrak{m}_S \cap A$ and the regular system of parameters $(y_1^p, y_2, \dots, y_{m+1})$.

This statement is not in Lean. The basis of part 1 for one derivation is a case of `Singularity.taylorBasis`.

Status: result of this project, not in a journal. No outside referee has read this proof. The cited inputs are lying over, going up and incomparability for integral extensions [Mat, Theorems 9.3 and 9.4] and the theorem of Auslander and Buchsbaum [Mat, Theorem 20.3]. Part 1 is Lemma 4.4.13 with $s = 1$.

*Proof.* Part 1. Here $D = D_S/D_S(y_1)$ with $D(y_1) = 1$ and $D^p = 0$ by Lemma 11.38.2. The kernel of $D$ on $S$ is $A$. So part 1 is the case $s = 1$ of Lemma 4.4.13, and we give the short proof. We show $s = \sum_{i<p}y_1^i\pi(D^i(s))/i!$. Insert the definition of $\pi$. The coefficient of $y_1^nD^n(s)$ in the double sum is $\sum_{i+j=n}(-1)^j/(i!j!)$, with $i, j < p$. For $n \ge p$ the term vanishes because $D^n = 0$. For $1 \le n < p$ the sum is $(1 - 1)^n/n! = 0$, and for $n = 0$ it is $1$. So the double sum is $s$. Each $\pi(D^i(s))$ lies in $A$ by Lemma 11.38.2. For the uniqueness, note that $y_1 \notin E$ and $y_1^p \in E$, so $X^p - y_1^p$ is the minimal polynomial of $y_1$ over $E$, and $1, y_1, \dots, y_1^{p-1}$ are linearly independent over $E$.

Part 2. The ring $S = A[y_1]$ is integral over $A$, because $y_1^p \in A$. Each maximal ideal of $A$ is the contraction of a maximal ideal of $S$ [Mat, Theorem 9.3], and $S$ is local. So $A$ is local with $\mathfrak{m}_A = \mathfrak{m}_S \cap A$. Let $P_0 \colon S \to A$ be the map $s \mapsto a_0$ of part 1. It is $A$-linear, it is the identity on $A$, and $P_0(y_1s) = y_1^pa_{p-1}$ if $s = \sum_iy_1^ia_i$. For an ideal $I$ of $A$ we get $P_0(IS) = I$, so $IS \cap A = I$. So an ascending chain of ideals of $A$ stops because the chain of their extensions to $S$ stops, and $A$ is noetherian. The ring $S$ is integral over $A$, so lying over, going up and incomparability [Mat, Theorems 9.3 and 9.4] give $\dim A = \dim S = m + 1$.

Let $h \in \mathfrak{m}_A$. Then $h \in \mathfrak{m}_S$, so $h = y_1s_1 + \sum_{j\ge2}y_js_j$ with $s_j \in S$. Apply $P_0$. Since $y_j \in A$ for $j \ge 2$, we get $h = P_0(h) = y_1^pb + \sum_{j\ge2}y_jP_0(s_j)$ with $b \in A$. So $\mathfrak{m}_A = (y_1^p, y_2, \dots, y_{m+1})A$, which is generated by $m + 1 = \dim A$ elements. So $A$ is regular with this regular system of parameters.

The fraction field of $A$ is $E$: for $e \in E$ write $e = s/s'$ with $s, s' \in S$. Then $e = ss'^{p-1}/s'^p$, where $s'^p \in S \cap E'^p \subseteq A$ and $ss'^{p-1} = es'^p \in S \cap E = A$. The ring $A$ is dominated by $\nu$, because $S$ is. It remains to show that $A$ is essentially of finite type over $k$. Write $S = B_{\mathfrak{q}}$ with $B = k[b_1, \dots, b_n]$. The field $k$ is perfect, so $B^p = k[b_1^p, \dots, b_n^p]$, and $B$ is generated as a $B^p$-module by the monomials $b^\gamma$ with $\gamma_i < p$. Let $U = \{s^p : s \in B \setminus \mathfrak{q}\}$. Then $S^p = U^{-1}B^p$, and $S$ is generated as an $S^p$-module by the $b^\gamma$, because $b/s = bs^{p-1}/s^p$. The ring $S^p$ is noetherian, and $S^p \subseteq A \subseteq S$. So $A$ is a finite $S^p$-module, generated by some $a_1, \dots, a_r$. Let $C = B^p[a_1, \dots, a_r]$. Then $A = U^{-1}C$. The ring $A$ is local, so $A = C_{\mathfrak{P}}$ with $\mathfrak{P} = \mathfrak{m}_A \cap C$, because each element of $C \setminus \mathfrak{P}$ is a unit of $A$ and each element of $U$ lies outside $\mathfrak{P}$. $\square$

**Theorem 11.38.4 (type T from above).** Let $E$ be in the Setting, and let $a \in E \setminus E^p$. The following are equivalent.

1. There are a good ring $R$ of $E$ and an element $g \in E^p(a)$ of type T on $R$.
2. There is a regular local ring $S$ of $E'$ along $\nu$ with an adapted regular system of parameters that is spreading.
3. There is a regular local ring $S$ of $E'$ along $\nu$ such that $D_S$ is regular at the closed point and such that, for some regular system of parameters $y$ with $D_S(y_1) \in S^\times$, the family $(y_1, \pi(y_2), \dots, \pi(y_{m+1}))$ of Lemma 11.38.2 is spreading.

More exactly, from 1 we get 2 with $S = R[g^{1/p}]$, and from 2 we get 1 with $R = S \cap E$ and $g = y_1^p$. In these cases the step is unobstructed.

This statement is not in Lean. Good rings are `Singularity.IsGoodRing`.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemma 11.29.5, Lemma 11.38.2 and Proposition 11.38.3.

*Proof.* 1 gives 2. Let $(g, y_2, \dots, y_{m+1})$ be a regular system of parameters of $R$ that is spreading. By Lemma 11.29.5, part 1, $g \notin E^p$. So $E^p(g) = E^p(a) = E'^p$, and $g = \eta^p$ for an element $\eta \in E'$. Then $E(\eta)$ has degree $p$ over $E$, so $E(\eta) = E'$. By Lemma 11.29.5, part 2, the ring $S = R[\eta]$ is a regular local ring of $E'$ along $\nu$ with the regular system of parameters $(\eta, y_2, \dots, y_{m+1})$. It is adapted, because $y_j \in R \subseteq E$. Its values are $\nu(g)/p, \nu(y_2), \dots, \nu(y_{m+1})$, which span the same space as the values of $(g, y_2, \dots, y_{m+1})$.

2 gives 1. Let $y$ be adapted and spreading. By Proposition 11.38.3 the ring $R = S \cap E$ is a regular local ring of $E$ along $\nu$ with the regular system of parameters $(y_1^p, y_2, \dots, y_{m+1})$. Its values span the same space as the values of $y$, so it is spreading. Choose $m$ elements of this family with linearly independent values as the parameters $x$, and the last element as $t$. Then $R$ is a good ring (the remark after Definition 11.35.1). The element $g = y_1^p$ lies in $E^p(a) \setminus E^p$ by Lemma 11.38.2, part 3, and it is part of a regular system of parameters that is spreading. So $g$ is of type T on $R$.

2 and 3 are equivalent by Lemma 11.38.2: in 3 the family is adapted, and in 2 the derivation is regular with $D_S(y_1)$ a unit and $\pi(y_j) = y_j$ for $j \ge 2$. The last claim is Definition 11.29.2 and Theorem 11.29.6. $\square$

The theorem moves the question for type T from $E$ to $E'$. On $E$ we look for a generator in $\mathfrak{m}_R \setminus \mathfrak{m}_R^2$. On $E'$ we look for $m$ parameters in $E$. Lemma 11.38.2 always gives $m$ parameters $\pi(y_j)$ in $E$ when $D_S$ is regular at the closed point, but their values can drop: $\nu(\pi(y_j))$ can be larger than $\nu(y_j)$. The spread condition is again the hard point, as in Remark 11.35.10, part 2. In two cases the values do not change.

**Corollary 11.38.5 (good rings of $E'$ with parameters in $E$).** Let $S$ be a good ring of $E'$ with parameters $(X, T) = (X_1, \dots, X_m, T)$.

1. If $m$ of the $m + 1$ elements $X_1, \dots, X_m, T$ lie in $E$, then $E^p(a)$ has a generator of type T on the good ring $S \cap E$.
2. If $D_S(X_i) \in X_iS$ for each $i$ and $D_S(T) \in S^\times$, then $\pi(X_i) = X_iu_i$ with $u_i \in S^\times$, where $\pi$ is the map of Lemma 11.38.2 for $y_1 = T$. The family $(T, \pi(X_1), \dots, \pi(X_m))$ is an adapted regular system of parameters that is spreading, and $E^p(a)$ has the generator $T^p$ of type T on the good ring $S \cap E$.

In both cases the step is unobstructed.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemma 11.38.2 and Theorem 11.38.4.

*Proof.* Part 1. Order the $m + 1$ elements so that $m$ elements that lie in $E$ come last. This gives an adapted regular system of parameters. (By Lemma 11.38.2, part 3, the first element is then not in $E$.) Its values contain the linearly independent values $\nu(X_1), \dots, \nu(X_m)$, so it is spreading. Theorem 11.38.4 applies.

Part 2. Let $D = D_S/D_S(T)$. Then $D(X_iS) \subseteq X_iS$, because $D(X_is) = D(X_i)s + X_iD(s)$ and $D(X_i) \in X_iS$. So $D^j(X_i) \in X_iS$ for each $j$, and $\pi(X_i) = X_i + \sum_{j\ge1}(-T)^jD^j(X_i)/j! = X_i(1 + Th_i)$ with $h_i \in S$. The element $1 + Th_i$ is a unit. By Lemma 11.38.2, part 2, the family $(T, \pi(X_1), \dots, \pi(X_m))$ is an adapted regular system of parameters. Its values contain $\nu(\pi(X_i)) = \nu(X_i)$, so it is spreading. Theorem 11.38.4 applies with $g = T^p$. $\square$

The comment after Problem 11.29.17 says that we do not know if a good ring of $E'$ makes the step unobstructed. Corollary 11.38.5 gives two sufficient conditions. The condition of part 2 is the analogue on $E'$ of the condition $v_t(0) \ne 0$ of Corollary 11.35.4: the derivation is logarithmic along the parameters with independent values, and it has a unit coefficient at the last parameter. We do not know if every step with a good ring of $E'$ has a good ring of $E'$ that satisfies one of the two conditions.

### The log Jacobian ideal along all coordinates

Theorem 11.35.3 allows $D = z$, that is, all coordinates in the divisor. Then condition 2 of Definition 11.35.1 is empty, and only condition 1 remains. The ideal $J_z(f)$ is generated by $z_1\partial_1f, \dots, z_{m+1}\partial_{m+1}f$. The next lemma shows that this ideal does not change under the chart of a full monomial.

We call a *monomial chart* of a spreading regular system of parameters $y$ of $R_0$ the good ring $R'$ that Step 5 of the proof of Lemma 3.50.6 builds from vectors $\beta_1, \dots, \beta_m$ with the properties 1 to 3 of Lemma 3.50.2 for $w_1(c) = \sum_jc_j\nu(y_j)$ and for a finite set $\Sigma \subset \mathbb{Z}^{m+1}$ with $w_1 \ge 0$ on $\Sigma$ that contains the unit vectors $e_1, \dots, e_{m+1}$. Such vectors exist by Lemma 3.50.2, and we can also choose them by hand, as in Example 11.38.11. As in Lemma 11.35.2, $\ker w_1 = \mathbb{Z}r_0$, $\zeta = y^{r_0}$ has a residue $c_\zeta \in k^\times$, $(\beta, r_0)$ is a basis of $\mathbb{Z}^{m+1}$, the parameters of $R'$ are $x'_i = y^{\beta_i}$ and $t' = \zeta - c_\zeta$, and each $c \in \mathbb{Z}^{m+1}$ is $c = \sum_ib_i(c)\beta_i + c'(c)r_0$. Then $y^c = x'^{b(c)}\zeta^{c'(c)}$, and $b(c) \in \mathbb{N}^m$ for $c \in \Sigma$. The proof of Step 5 uses only these properties for the unit vectors in $\Sigma$, so the larger set $\Sigma$ changes nothing in it.

**Lemma 11.38.6 (the full log Jacobian ideal under a chart).** Let $R_0$ be a regular local ring of $E$ along $\nu$ with a spreading regular system of parameters $y$, and let $R'$ be a monomial chart of $y$ with parameters $(x', t')$.

1. For each $f \in R_0$ we have $J_y(f)R' = J_{x'}(f)$, where $J_y(f) = (y_1\partial_1f, \dots, y_{m+1}\partial_{m+1}f)R_0$ and $J_{x'}(f)$ is the log Jacobian ideal on $R'$ for the parameters $(x', t')$ and $D = \{x'_1, \dots, x'_m\}$.
2. Let $f \in E^p(a) \cap R_0 \setminus E^p$, and let $J_y(f) = \mu I$ with $\mu \in R_0 \setminus \{0\}$ and an ideal $I$ generated by elements $u_ly^{c_l}$ with $u_l \in R_0^\times$ and $c_l \in \mathbb{N}^{m+1}$, $1 \le l \le n$. Then there is a monomial chart $R'$ of $y$ on which $J_{x'}(f)$ is principal. So the step is unobstructed.

This statement is not in Lean. The log Jacobian ideal is `Singularity.derivationIdeal`.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemma 4.4.3, Lemma 3.50.2, with input from [Ful93, Section 2.6], and Corollary 11.35.4.

*Proof.* Part 1. Let $A_j = y_j\partial_jf$. In $\Omega_E$ we have $df = \sum_jA_j\,d\log y_j$. From $y_j = x'^{b(e_j)}\zeta^{c'(e_j)}$ and $d\zeta = dt'$ we get $d\log y_j = \sum_ib_i(e_j)\,d\log x'_i + c'(e_j)\zeta^{-1}\,dt'$. So
$$df = \sum_i\Big(\sum_jb_i(e_j)A_j\Big)d\log x'_i + \zeta^{-1}\Big(\sum_jc'(e_j)A_j\Big)dt'.$$
The forms $d\log x'_1, \dots, d\log x'_m, dt'$ are a basis of $\Omega_E$, and the coefficients of $df$ in this basis are $x'_i\partial'_if$ and $\partial_{t'}f$. By Lemma 4.4.3, part 4, these coefficients generate $J_{x'}(f)$. The matrix $M$ with the rows $(b(e_j), c'(e_j))$ is the matrix of the coordinates of the unit vectors in the basis $(\beta, r_0)$. It has an inverse with integer entries, and $\zeta$ is a unit of $R'$. So the two families generate the same ideal of $R'$.

Part 2. Choose $l_0$ with $w_1(c_{l_0})$ minimal, and apply Lemma 3.50.2 to $\Sigma = \{e_1, \dots, e_{m+1}\} \cup \{c_l - c_{l_0} : 1 \le l \le n\}$. Then $b(c_l) = b(c_{l_0}) + b(c_l - c_{l_0})$ with $b(c_l - c_{l_0}) \in \mathbb{N}^m$. So each generator $u_ly^{c_l} = u_l\zeta^{c'(c_l)}x'^{b(c_l)}$ lies in $x'^{b(c_{l_0})}R'$, and the generator with $l = l_0$ is $x'^{b(c_{l_0})}$ times a unit. So $IR' = x'^{b(c_{l_0})}R'$, and by part 1, $J_{x'}(f) = J_y(f)R' = \mu x'^{b(c_{l_0})}R'$. This ideal is principal. The ring $R'$ is a good ring with the parameters $(x', t')$, and $f \in R'$. Corollary 11.35.4, from 3 to 1, gives the claim. $\square$

On a good ring $R$ with parameters $(x, t)$ and $y = (x, t)$, the proof of Corollary 11.35.4 gives $J_y(ah^p) = \mu(v_1, \dots, v_m, tv_t)R$ with $\mu \in R \setminus \{0\}$, because $t\partial_t(ah^p) = \mu tv_t$. So the ideal $L_R = (v_1, \dots, v_m, tv_t)$ of the saturated log form is the invariant that a monomial chart carries along, up to the factor $\mu$. Lemma 11.38.6, part 2, with $f = ah^p$ and $I = L_R$, says that the step is unobstructed if $L_R$ is generated by monomials in $(x, t)$ times units on some good ring. In Example 11.38.11, part 1, with $p = 3$, the ideal $L_R$ is $t(x_1x_2, x_1x_2 - t)R = (x_1x_2t, t^2)R$. It is monomial and not principal, and after the chart it is $x_1^2x_2^2R'$.

### The leading line of an expansion

**Definition 11.38.7 (expansions and the leading line).** Let $R_0$ be a regular local ring of $E$ along $\nu$ with a spreading regular system of parameters $y$, and let $w_1$, $r_0$, $\zeta$ and $c_\zeta$ be as above.

1. An *expansion* of $f \in R_0$ in $y$ is an equality $f = \sum_{\alpha\in F}u_\alpha y^\alpha$ with a finite nonempty set $F \subset \mathbb{N}^{m+1}$ and $u_\alpha \in R_0^\times$. It is a *polynomial expansion* if all $u_\alpha$ lie in $k^\times$.
2. Let $\gamma_0$ be the smallest value $w_1(\alpha)$ with $\alpha \in F$, and let $F_0 = \{\alpha \in F : w_1(\alpha) = \gamma_0\}$. Two elements of $F_0$ differ by an element of $\ker w_1 = \mathbb{Z}r_0$, so $F_0$ lies on one line. Choose $\alpha_0 \in F_0$ with $F_0 \subseteq \alpha_0 + \mathbb{N}r_0$, write $\alpha = \alpha_0 + k_\alpha r_0$ for $\alpha \in F_0$, and let $q(\zeta) = \sum_{\alpha\in F_0}u_\alpha(0)\zeta^{k_\alpha} \in k[\zeta]$. Then $q(0) = u_{\alpha_0}(0) \ne 0$. We call $F_0$ the *leading line* and $q$ its *polynomial*.
3. The leading line is of the *first kind* if $\alpha_0 \notin \mathbb{Z}r_0 + p\mathbb{Z}^{m+1}$. Then it is *nondegenerate* if $q(c_\zeta) \ne 0$.
4. The leading line is of the *second kind* if $\alpha_0 = sr_0 + p\gamma$ with $s \in \mathbb{Z}$ and $\gamma \in \mathbb{Z}^{m+1}$. Let $Q(\zeta) = \zeta^sq(\zeta)$. Then it is *nondegenerate* if $Q'(c_\zeta) \ne 0$, that is, if $sq(c_\zeta) + c_\zeta q'(c_\zeta) \ne 0$.

This statement is not in Lean.

Status: a definition of this project.

The conditions do not depend on the choices of $r_0$ and $s$ (Exercise 4). Each nonzero $f \in R_0$ has an expansion in $y$ (Exercise 5), but the leading line depends on the expansion. If $F_0 = \{\alpha_0\}$ is one point with $\alpha_0 \notin p\mathbb{Z}^{m+1}$, the leading line is nondegenerate: in the first kind $q = u_{\alpha_0}(0) \ne 0$, and in the second kind $p \nmid s$, so $Q'(c_\zeta) = su_{\alpha_0}(0)c_\zeta^{s-1} \ne 0$.

**Theorem 11.38.8 (a nondegenerate leading line).** Let $a \in E \setminus E^p$. Let $R_0$ be a regular local ring of $E$ along $\nu$ with a spreading regular system of parameters $y$, and let $f \in E^p(a) \cap R_0$ with an expansion $f = \sum_{\alpha\in F}u_\alpha y^\alpha$. Let $R'$ be the monomial chart of $y$ for $\Sigma = \{e_1, \dots, e_{m+1}\} \cup \{\alpha - \alpha_0 : \alpha \in F\}$, and let $e_0 = b(\alpha_0)$.

1. If the leading line is of the first kind and nondegenerate, then $e_0 \notin p\mathbb{Z}^m$ and $f = x'^{e_0}u$ with $u \in R'^\times$. So $f$ is of type M on $R'$.
2. If the leading line is of the second kind and nondegenerate, then $e_0 \in p\mathbb{Z}^m$, and $g = f/x'^{e_0} - Q(c_\zeta)$ lies in $E^p(a)$ and is of type T on $R'$, with the regular system of parameters $(x', g)$. Here $s = c'(\alpha_0)$.
3. Let the expansion be a polynomial expansion, let $F' = F \setminus p\mathbb{Z}^{m+1}$ be nonempty, and let $w_1$ be constant on $F'$. Then the step is unobstructed, also if the leading line of $f' = \sum_{\alpha\in F'}u_\alpha y^\alpha$ is degenerate.

In parts 1 and 2 the step is unobstructed, and $E'$ has a good ring that contains $R'$ (Theorem 11.29.6).

This statement is not in Lean. Good rings are `Singularity.IsGoodRing`, and the chart of type M is `Singularity.T7RamifiedStep.exists_isGoodRing_of_pow_eq`.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Lemma 3.50.2, with input from [Ful93, Section 2.6], Step 5 of the proof of Lemma 3.50.6, Lemma 11.35.2 and Exercise 1 of Section 11.35.

*Proof.* We first write $f$ on $R'$. For $\alpha \in F$ we have $y^\alpha = x'^{b(\alpha)}\zeta^{c'(\alpha)}$. For $\alpha \in F_0$ we have $\alpha - \alpha_0 = k_\alpha r_0$, so $b(\alpha) = e_0$ and $c'(\alpha) = c'(\alpha_0) + k_\alpha$. For $\alpha \notin F_0$ the vector $b(\alpha) - e_0 = b(\alpha - \alpha_0)$ lies in $\mathbb{N}^m$, because $\alpha - \alpha_0 \in \Sigma$, and it is not $0$, because $w(b(\alpha - \alpha_0)) = w_1(\alpha) - \gamma_0 > 0$, where $w(b) = \sum_ib_i\nu(x'_i)$. Let $s = c'(\alpha_0)$ and $Q(\zeta) = \zeta^sq(\zeta)$. Then
$$f = x'^{e_0}\big(Q(\zeta) + H\big), \qquad H = \sum_{\alpha\in F_0}(u_\alpha - u_\alpha(0))\zeta^{c'(\alpha)} + \sum_{\alpha\notin F_0}u_\alpha x'^{b(\alpha) - e_0}\zeta^{c'(\alpha)}.$$
Each $y_j$ lies in $x'R'$, because $b(e_j) \ne 0$. So $\mathfrak{m}_{R_0} \subseteq x'R'$, and $H \in x'R'$. Also $\alpha_0 = \sum_ie_{0,i}\beta_i + sr_0$, and $(\beta, r_0)$ is a basis of $\mathbb{Z}^{m+1}$. So $e_0 \in p\mathbb{Z}^m$ if and only if $\alpha_0 \in \mathbb{Z}r_0 + p\mathbb{Z}^{m+1}$, and in this case $\alpha_0 \equiv sr_0$ modulo $p\mathbb{Z}^{m+1}$.

Part 1. Here $e_0 \notin p\mathbb{Z}^m$. The element $Q(\zeta) + H$ has the residue $c_\zeta^sq(c_\zeta) \ne 0$, so it is a unit $u$. So $f = x'^{e_0}u$. Choose $c$ with $p \nmid e_{0,c}$. The element $x'_c$ is a prime of the regular local ring $R'$, and the order of $f$ along $x'_c$ is $e_{0,c}$. The order of a $p$-th power of an element of $E$ along $x'_c$ is divisible by $p$. So $f \notin E^p$, and $f$ is of type M on $R'$ with the exponent $e_0$.

Part 2. Here $e_0 \in p\mathbb{Z}^m$, so $x'^{e_0} \in E^p$. Also $Q(c_\zeta) \in k = k^p$. So $g \in E^p(a)$. We have $g = (Q(\zeta) - Q(c_\zeta)) + H$. The Laurent polynomial $Q$ is a $k$-linear combination of powers $\zeta^n$ with $n \in \mathbb{Z}$, so Exercise 1 of Section 11.35 gives $Q(\zeta) - Q(c_\zeta) \equiv Q'(c_\zeta)t'$ modulo $t'^2R'$. So $g \in \mathfrak{m}_{R'}$, and in $\mathfrak{m}_{R'}/\mathfrak{m}_{R'}^2$ the class of $g$ is $Q'(c_\zeta)\bar t'$ plus a combination of the classes of the $x'_i$. Since $Q'(c_\zeta) \ne 0$, the family $(x', g)$ is a regular system of parameters. The values of $x'$ are linearly independent, so this family is spreading, and $g \notin E^p$ by Lemma 11.29.5, part 1. So $g$ is of type T on $R'$.

Part 3. First, $f' \in E^p(a) \setminus E^p$. The difference $f - f' = \sum_{\alpha\in F\setminus F'}u_\alpha y^\alpha$ is the $p$-th power of $\sum u_\alpha^{1/p}y^{\alpha/p}$, so $f' \in E^p(a)$. The elements $y_j$ are a separating transcendence basis of $E/k$, because $dy_1, \dots, dy_{m+1}$ is a basis of $\Omega_E$ (Lemma 4.4.1). So the monomials $y^\rho$ with $0 \le \rho_j < p$ are a basis of $E$ over $E^p$. Group the terms of $f'$ by $\alpha$ modulo $p$. Some class $\rho \ne 0$ occurs, and its coefficient is the $p$-th power of a nonzero polynomial in $y$. So $f' \notin E^p$.

Now $F'$ is its own leading line, and we use the monomial chart for $f'$. The set $\{\alpha - \alpha_0\}$ lies in $\mathbb{N}r_0$, so the chart of Lemma 11.35.2 is enough, and $H = 0$: $f' = x'^{e_0}\zeta^sq(\zeta)$.

If $e_0 \notin p\mathbb{Z}^m$ and $q(c_\zeta) \ne 0$, part 1 applies. If $e_0 \notin p\mathbb{Z}^m$ and $q(c_\zeta) = 0$, write $q(\zeta) = (\zeta - c_\zeta)^\mu q_1(\zeta)$ with $\mu \ge 1$ and $q_1(c_\zeta) \ne 0$. Then $f' = x'^{e_0}t'^\mu u$ with the unit $u = \zeta^sq_1(\zeta)$ of $R'$, and the exponent $(e_0, \mu)$ is not in $p\mathbb{Z}^{m+1}$. The family $(x', t')$ is a spreading regular system of parameters of $R'$. So Lemma 11.35.2 applies to $R'$, to $(x', t')$ and to $g = f'$.

If $e_0 \in p\mathbb{Z}^m$, then $f'/x'^{e_0} = Q(\zeta)$ lies in $E^p(a) \setminus E^p$. The element $\zeta$ is a Laurent monomial in the algebraically independent $y_j$ with $r_0 \ne 0$, so it is transcendental over $k$, and $[k(\zeta) : k(\zeta^p)] = p$. We have $Q(\zeta) \in k(\zeta)$ and $Q(\zeta) \notin k(\zeta^p)$, because $k(\zeta^p) \subseteq E^p$. So $k(\zeta) = k(\zeta^p)(Q(\zeta)) \subseteq E^p(Q(\zeta)) = E^p(a)$. So $t' = \zeta - c_\zeta \in E^p(a)$, and $t'$ is of type T on $R'$ with the regular system of parameters $(x', t')$. $\square$

**Corollary 11.38.9 (the obstruction is a degenerate leading line).** Let $E$ be in the Setting with a good ring, and let $a \in E \setminus E^p$. The step $E(a^{1/p})/E$ is unobstructed if and only if there are a regular local ring $R_0$ of $E$ along $\nu$, a spreading regular system of parameters $y$ of $R_0$, and an element $f \in E^p(a) \cap R_0$ with an expansion in $y$ whose leading line is nondegenerate. In this case we can choose $R_0$ to be a good ring and the expansion to have one term. So the step is obstructed if and only if each expansion of each element of $E^p(a)$ in each spreading regular system of parameters of each regular local ring of $E$ along $\nu$ has a degenerate leading line.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It uses Theorem 11.38.8 and Definition 11.29.2.

*Proof.* If the leading line is nondegenerate, Theorem 11.38.8 gives a generator of type M or of type T. Conversely, let the step be unobstructed. If $g = x^bu$ is of type M on a good ring $R$ with parameters $(x, t)$, then $y = (x, t)$ is spreading. The vector $b \in \mathbb{Z}^m$ can have negative entries, so choose $c \in \mathbb{N}^m$ with $b + pc \in \mathbb{N}^m$. The element $f = x^{pc}g$ lies in $E^p(a) \cap R$, because $x^{pc} \in E^p$, and $f = uy^{(b + pc, 0)}$ is an expansion with one term. Its exponent is not in $p\mathbb{Z}^{m+1}$, because $b \notin p\mathbb{Z}^m$. If $g$ is of type T on $R$ with a spreading regular system of parameters $y = (g, y_2, \dots, y_{m+1})$, then $g = y^{e_1}$ is an expansion with one term. In both cases the leading line is one point outside $p\mathbb{Z}^{m+1}$, and it is nondegenerate by the remark after Definition 11.38.7. $\square$

The corollary is a reformulation, and it has the same strength as Problem 11.35.11. Its use is that it says what to look for: an expansion whose leading line is not degenerate. For polynomial expansions the degenerate case gives a new polynomial expansion on the chart, so we can repeat.

**Definition 11.38.10 (the Newton process).** Let $R_0$, $y$ and $a$ be as in Theorem 11.38.8, and let $f \in E^p(a) \cap k[y] \setminus E^p$, with its polynomial expansion. Let $F'$ and $f'$ be as in Theorem 11.38.8, part 3. The pair $(y, f)$ *stops* if the leading line of $f'$ is nondegenerate or if $w_1$ is constant on $F'$. If it does not stop, a *Newton step* is a choice of the monomial chart $R'$ of $y$ for $\Sigma = \{e_1, \dots, e_{m+1}\} \cup \{\alpha - \alpha_0 : \alpha \in F'\}$ and of $N \in \mathbb{N}$ with $pN + c'(\alpha) \ge 0$ for each $\alpha \in F'$, and the new pair $((x', t'), f_1)$ with $f_1 = \zeta^{pN}f'$, written as a polynomial in $(x', t')$ by $\zeta = c_\zeta + t'$. The *Newton process* is a finite or infinite sequence of Newton steps. It *stops* if one of its pairs stops.

This statement is not in Lean.

Status: a definition of this project.

The new pair satisfies the hypotheses again. The family $(x', t')$ is a spreading regular system of parameters of the regular local ring $R'$ of $E$ along $\nu$. The element $\zeta^{pN}$ is a $p$-th power and a unit of $R'$, so $f_1 \in E^p(a) \setminus E^p$. Each $y^\alpha$ with $\alpha \in F'$ is $x'^{b(\alpha)}\zeta^{c'(\alpha)}$ with $b(\alpha) \in \mathbb{N}^m$, so $f_1 \in k[x', \zeta] = k[x', t']$. By Theorem 11.38.8 a Newton process that stops gives an unobstructed step. The process depends on the choices of the charts. A process that does not stop proves nothing: other generators, expansions and rings can still give a nondegenerate leading line.

### A worked example with $m = 2$

**Example 11.38.11 (three generators with $m = 2$).** Let $k((s^\Gamma))$ be the field of Hahn series with exponents in $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$. Let $\varphi \in k[[s]]$ be transcendental over $k(s)$, with $\varphi(0) = c_0 \ne 0$, as in Example 11.35.5. Let $E = k(x_1, x_2, t)$, embedded over $k$ by $x_1 \mapsto s$, $x_2 \mapsto s^{\sqrt2}$ and $t \mapsto s^{1+\sqrt2}\varphi(s)$, and let $\nu$ be the restriction of the order of Hahn series. The element $s^{\sqrt2}$ is transcendental over $k((s))$, because the values of the elements of $k((s))^{\mathrm{alg}}$ are rational. So the three images are algebraically independent, $\nu$ is a valuation of $E/k$ of rank one with $\Gamma_E = \Gamma$ and residue field $k$, and $E$ is in the Setting with $m = 2$. This field is not wild. The example shows only how the method works. Let $R = k[x_1, x_2, t]_{(x_1, x_2, t)}$, a good ring with parameters $(x_1, x_2; t)$ and values $1$, $\sqrt2$ and $1 + \sqrt2$. Let $y = (x_1, x_2, t)$ and $p = 3$.

Here $\ker w_1 = \mathbb{Z}r_0$ with $r_0 = (1, 1, -1)$, so $\zeta = x_1x_2/t$, and the residue of $\zeta$ is $c_\zeta = 1/c_0$. The vectors $\beta_1 = e_1$ and $\beta_2 = e_2$ give a basis $(\beta, r_0)$ of $\mathbb{Z}^3$ with $e_3 = \beta_1 + \beta_2 - r_0$. So $x'_i = x_i$, $t = x_1x_2\zeta^{-1}$, and the chart is $R' = k[x_1, x_2, \zeta]_{(x_1, x_2, \zeta - c_\zeta)}$ with the parameters $(x_1, x_2; t')$, $t' = \zeta - c_\zeta$. In the three parts below the vectors $\alpha - \alpha_0$ already have $b(\alpha - \alpha_0) \in \mathbb{N}^2$, so this chart is a monomial chart for each $\Sigma$ that we need.

1. Let $a = f = t^2 + x_1x_2t$. Both terms have the value $2 + 2\sqrt2$, so $F_0 = F = \{(0, 0, 2), (1, 1, 1)\}$ with $\alpha_0 = (0, 0, 2)$ and $q(\zeta) = 1 + \zeta$. On $R'$ we get $f = x_1^2x_2^2\zeta^{-2}(1 + \zeta)$, so $e_0 = (2, 2) \notin 3\mathbb{Z}^2$, and the leading line is of the first kind. It is nondegenerate if and only if $c_0 \ne -1$, and then $f$ is of type M on $R'$. If $c_0 = -1$, then $f = x_1^2x_2^2\zeta^{-2}t'$, which is part 3 of Theorem 11.38.8 with $\mu = 1$. On $R$ itself the log form vanishes at the closed point for each of the three choices of the parameter $t$ among $x_1$, $x_2$ and $t$. For the parameters $(x_1, x_2; t)$ the coefficients in the log basis are $x_1x_2t$, $x_1x_2t$ and $x_1x_2 - t$, which have no common factor and vanish at $0$.
2. Let $a = f = x_1x_2t^2 + x_1^2x_2^2t$. Both terms have the value $3 + 3\sqrt2$, with $\alpha_0 = (1, 1, 2)$ and $q(\zeta) = 1 + \zeta$. In the basis $(\beta, r_0)$ we have $\alpha_0 = 3\beta_1 + 3\beta_2 - 2r_0$, so $e_0 = (3, 3)$, $s = -2$, the line is of the second kind, and $f = x_1^3x_2^3Q(\zeta)$ with $Q(\zeta) = \zeta^{-2} + \zeta^{-1}$. Here $Q'(\zeta) = -\zeta^{-3}(2 + \zeta)$, so the line is nondegenerate if and only if $c_\zeta \ne 1$, that is, $c_0 \ne 1$. Then $Q(\zeta) - Q(c_\zeta)$ is of type T on $R'$. If $c_0 = 1$, then $Q(\zeta) - Q(1) = ((\zeta - 1)/\zeta)^2$ in characteristic $3$, so $E^3(a) = E^3(\zeta)$ and $t' = \zeta - 1$ is of type T. This is part 3 of Theorem 11.38.8 again.
3. Let $a = f = t^2 + x_1x_2t + x_1^4x_2^2$ and $c_0 = -1$, so $c_\zeta = -1$. The new term has the value $4 + 2\sqrt2 > 2 + 2\sqrt2$, and $(4, 2, 0) - \alpha_0 = 2\beta_1 + 2r_0$. So $f = x_1^2x_2^2(\zeta^{-2}(1 + \zeta) + x_1^2)$, the leading line is that of part 1, and it is degenerate. The terms are not on one line, so the pair does not stop. A Newton step with $N = 1$ gives
$$f_1 = \zeta^3f = x_1^2x_2^2\big(t'^2 - t' + x_1^2t'^3 - x_1^2\big)$$
in characteristic $3$, because $\zeta(1 + \zeta) = t'^2 - t'$ and $\zeta^3 = t'^3 - 1$. No exponent of $f_1$ lies in $3\mathbb{Z}^3$. The value of $t'$ is $d = \nu(\zeta + 1)$, the order of $1 + \varphi$ at $s = 0$, a positive integer. The four terms have the values $2 + 2\sqrt2$ plus $2d$, $d$, $2 + 3d$ and $2$. If $d = 1$, the leading line is the point $(2, 2, 1)$, and if $d \ge 3$, it is the point $(4, 2, 0)$. Both are outside $3\mathbb{Z}^3$, so the process stops, and with $\beta = (e_1, e_2)$ and $r_0 = (d, 0, -1)$ we get $e_0 = (3, 2)$ or $(4, 2)$ and a generator of type M. If $d = 2$, the leading line is $\{(2, 2, 1), (4, 2, 0)\}$ with $r_0 = (2, 0, -1)$, $\zeta_1 = x_1^2/t'$ and $q(\zeta_1) = -1 - \zeta_1$. Write $1 + \varphi = c_1s^2 + \dots$ with $c_1 \ne 0$. Then the image of $t'$ is $(1 + \varphi)/\varphi = -c_1s^2 + \dots$, so $c_{\zeta_1} = -1/c_1$, and $q(c_{\zeta_1}) = 0$ if and only if $c_1 = 1$. Here $e_0 = (4, 2) \notin 3\mathbb{Z}^2$. So for $c_1 \ne 1$ the process stops with a generator of type M, and for $c_1 = 1$ it needs a third step.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. The computations are checked by hand and by the script (see the notes).

Part 3 shows how the process follows the coefficients of $\varphi$. Each degenerate step uses one more condition on the expansion of the image of $t$. In this example $m = 2$, so local uniformization is known, and the example proves nothing new about the step. The point of the example is the mechanism.

### Where the argument stops

**Remark 11.38.12 (what is missing for $m = 2$).** We do not prove that each step with $m = 2$ is unobstructed. Three things are missing.

1. The termination of the Newton process. A degenerate step replaces $f$ by $f_1$, and we know no invariant of $(y, f)$ that drops at each degenerate step. For $m = 1$ and a curve singularity the Newton polygon process stops by a degree count. Here the valuation is not the valuation of a curve, and the values of the new parameters $t'$ are not bounded in terms of $f$. In Example 11.38.11, part 3, the number of steps depends on $\varphi$. We do not prove that the process stops even for $m = 1$. For $m = 1$ each step is unobstructed by Theorem 11.35.6, which uses the monomial Jacobian statement in dimension two (Theorem 11.11.9), and not the Newton process.
2. Polynomial generators. A Newton process needs $f \in k[y]$ for one spreading regular system of parameters $y$ of one ring. The field $E$ is a finite separable extension of $k(y)$, and $E^p(a)$ need not contain such an element. Expansions with unit coefficients always exist (Exercise 5), but their degenerate leading lines do not give a new expansion on the chart in a canonical way, because the units $u_\alpha$ are not functions of $\zeta$ alone.
3. The spread condition. Theorem 11.38.4 and Corollary 11.38.5 reduce type T to $m$ parameters in $E$ on a regular local ring of $E'$, and Lemma 11.38.2 gives $m$ such parameters whenever $D_S$ is regular at the closed point. But their values can drop, and then the family is not spreading. This is the condition of Remark 11.35.10, part 2, seen from $E'$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

### The open problem

**Problem 11.38.13 (the Newton process and adapted parameters).** Let $(E, \nu)$ be in the Setting with a good ring, and let $a \in E \setminus E^p$.

1. Let $m = 2$. Let $R_0$ be a regular local ring of $E$ along $\nu$ with a spreading regular system of parameters $y$, and let $f \in E^p(a) \cap k[y] \setminus E^p$. Is there a Newton process for $(y, f)$ (Definition 11.38.10) that stops?
2. Let $m = 2$. Is there a regular local ring $S$ of $E'$ along $\nu$ with an adapted regular system of parameters that is spreading, or, if not, a regular local ring $R_0$ of $E$ along $\nu$ with a spreading regular system of parameters and an element of $E^p(a)$ with an expansion whose leading line is nondegenerate?
3. The same questions for $m = 3$, with $E$ wild and the step in case D with $d(E') = 4$, as in Problem 11.29.17.

Status: open. This statement is not in Lean.

A positive answer to part 1 proves that each step with $m = 2$ that has a polynomial generator in some spreading regular system of parameters is unobstructed. This is the smallest open statement of this section: it is a statement about one explicit process for one element. The second question of part 2 is equivalent to Problem 11.35.11, part 2, by Corollaries 11.35.4 and 11.38.9. The first question of part 2 asks for a generator of type T, and it is equivalent to its existence by Theorem 11.38.4. So it is stronger. Part 3 contains Problem 11.35.11, part 1. For $m = 2$ local uniformization and good rings above each step are known (Theorem 11.8.8, part 2), so parts 1 and 2 are questions about the method only.

### Exercises

1. Show that $\operatorname{Der}_E(E')$ has dimension $1$ over $E'$ and that its elements other than $0$ have the kernel $E$. Show that $\operatorname{Der}_k(S) \cap E'\partial_\theta = S\,D_S$, that $D_S$ does not depend on the choice of $y$ up to a unit, and that condition 2 of Definition 11.38.1 does not depend on $y$.
2. Let $S$, $y$, $D$ and $\pi$ be as in Lemma 11.38.2, part 2, and let $A = S \cap E$. Show that $\pi$ is $A$-linear, that $\pi(s) = s$ if and only if $s \in A$, and that $\pi(y_1^is) = 0$ for $1 \le i \le p - 1$ and $s \in A$. Show that $\pi$ is the map $P_0$ of the proof of Proposition 11.38.3.
3. Let $R$ be a good ring with parameters $(x, t)$, and let $a = t$. Find a regular local ring $S$ of $E'$ along $\nu$, its derivation $D_S$ and an adapted regular system of parameters that is spreading. Check that $S \cap E = R$.
4. Show that the conditions of Definition 11.38.7, parts 3 and 4, do not depend on the choice of the sign of $r_0$, and that the condition of part 4 does not depend on the choice of $s$. Hint: $r_0$ is primitive, because $\mathbb{Z}^{m+1}/\mathbb{Z}r_0$ is torsion free.
5. Let $R_0$ be a regular local ring of $E$ along $\nu$ with a regular system of parameters $y$, and let $f \in R_0$, $f \ne 0$. Show that $f$ has an expansion in $y$ whose exponents are the minimal elements of the support of $f$ in $\widehat{R_0} = k[[y]]$ for the order $\alpha \le \alpha'$ of the coordinates. Hint: use $I\widehat{R_0} \cap R_0 = I$ for the ideal $I$ of these monomials, and compare the coefficients of $y^{\alpha_l}$.
6. In Example 11.38.11, part 3, with $d = 1$, write the four exponents of $f_1$ in the basis $(e_1, e_2, r_0)$ with $r_0 = (1, 0, -1)$, and check that $b(\alpha - \alpha_0) \in \mathbb{N}^2$ for each of them. Show that $f_1$ is of type M on the next chart, with the exponent $e_0 = (3, 2)$.

### What this section does not prove

- It does not solve Problem 11.35.11, Problem 11.33.12 or Problem 11.29.17. The first two stay open. Problem 11.29.17 is solved by Theorem 7.14.1, part 1, with Theorem 5.1.1 for the tame fields (see Problem 11.29.17). Problem 11.9.9 is solved by Theorem 7.14.1, part 1 (see Problem 11.9.9). It does not prove that obstructed steps exist, and it does not prove that they do not exist. Corollary 11.38.9 and the second question of Problem 11.38.13, part 2, have the same logical strength as Problem 11.35.11, part 2.
- It does not prove that each step with $m = 2$ is unobstructed. It proves this only for the steps with a generator that has an expansion with a nondegenerate leading line, or a polynomial expansion whose terms outside $p\mathbb{Z}^{m+1}$ all have the same value, or a generator whose full log Jacobian ideal is a nonzero element times a monomial ideal on some ring, or a good ring of $E'$ as in Corollary 11.38.5.
- It does not prove that the Newton process stops, for any $m$.
- It does not prove that a good ring of $E'$ makes the step unobstructed in general.
- It does not prove $\mathrm{MJ}(E, \nu)$ for any new pair.
- It gives no new case of local uniformization or of the property M. For $m \le 2$ local uniformization is known ([Abh56s] for $m = 1$, Volume 3, Theorem 4.1.5 for $m = 2$), and Theorem 11.8.8, part 2, gives good rings above each step. The results here are about the method of good rings.

### Status

Definitions 11.38.1, 11.38.7 and 11.38.10 are definitions of this project. Lemma 11.38.2, Proposition 11.38.3, Theorem 11.38.4, Corollary 11.38.5, Lemma 11.38.6, Theorem 11.38.8, Corollary 11.38.9, Example 11.38.11 and Remark 11.38.12 are results of this project, not in a journal. No outside referee has read these proofs. Lemma 11.38.6 and Theorem 11.38.8 use Lemma 3.50.2, with input from [Ful93, Section 2.6]. Lemma 11.38.6 uses Corollary 11.35.4, which uses Theorem 4.4.16, Temkin's [Tem13]. Problem 11.38.13 is open. None of these statements is in Lean. The Taylor formula behind Lemma 11.38.2 and Proposition 11.38.3 is Lemma 4.4.13, in Lean as `Singularity.exists_taylor` and `Singularity.taylorBasis`. Types M and T and unobstructed steps are in Lean as `Singularity.T7UnobstructedStep.IsTypeM`, `Singularity.T7UnobstructedStep.IsTypeT` and `Singularity.T7UnobstructedStep.IsUnobstructedStep`.

### Notes and references

The map $\pi$ is the Taylor operator $1 - yD + y^2D^2/2! - \dots$ of Lemma 4.4.13, which the proof of Theorem 4.4.16 [Tem13] uses for derivations of $E$. Here it is used for the derivation of $E'$ over $E$. The charts are Step 5 of the proof of Lemma 3.50.6, with the cone lemma from [Ful93, Section 2.6]. The rings are unique factorization domains by the theorem of Auslander and Buchsbaum [Mat, Theorem 20.3], integral extensions are treated in [Mat, Section 9], and the completion of a regular local ring that contains its residue field $k$ is $k[[y]]$ by the Cohen structure theorem (Volume 1, Theorem 4.4.7). Local uniformization for $m = 1$ is Abhyankar's theorem [Abh56s]. The leading line is the edge of the Newton polygon that the valuation sees. Theorem 11.38.8 is a version of Newton nondegeneracy for this edge, with the extra condition of the second kind that comes from the $p$-th powers.

The script `scratch/derivation-and-leading-line_check.py` of the project checks: the Taylor projection of Lemma 11.38.2 and the Taylor formula and the map $P_0$ of Proposition 11.38.3 for $p \in \{3, 5, 7\}$, with explicit derivations $D$ of $\mathbb{F}_p[y_1, y_2, y_3]$ with $D(y_1) = 1$ and $D^p = 0$ and random polynomials; the kernel vector, the basis and the chart identities of Example 11.38.11; the log forms of part 1 for the three choices of parameters; the polynomial $Q$, its derivative and the identity $Q(\zeta) - Q(1) = ((\zeta - 1)/\zeta)^2$ in characteristic $3$ of part 2; the polynomial $f_1$, the leading lines for $d \le 5$, the vectors $e_0$ and the condition $b(\alpha - \alpha_0) \in \mathbb{N}^2$ of part 3; the Taylor expansion of Laurent polynomials used in Theorem 11.38.8, part 2; the identities of Exercises 2, 4 and 6; and the transformation of the log coefficients by the matrix $M$ in Lemma 11.38.6, part 1, for random polynomials.
