---
title: The step of transcendental type at the second level
nodes: []
sources: [Kap42, KK09, Kuh10, Kuh-book, Mat, Har, Ful93]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The step of transcendental type at the second level

This section proves Target T5-R in cell 2, the cell where $t_2$ has a transcendental approximation type over $E = K_0(t_1)$. The proof has two inputs. The first input is M($E$). It holds for each value of $\lambda_1$, because $E$ is in Setting RF in case (b) (Proposition 9.3.2). The second input is Theorem 3.58.7: M goes up along a step of transcendental type. Chapter 10 writes Theorem 3.58.7 and its proof in full for students (Theorem 10.1.1). Here we give the form of the proof for sequences indexed by $\mathbb{N}$, which is the form of the Lean statement, and the reader who knows Chapter 10 can go from Theorem 9.3.3 to the examples. We turn the approximation type into a pseudo Cauchy sequence indexed by $\mathbb{N}$ (Lemma 9.3.1), and Theorem 9.3.3 follows. Then we write the proof of Theorem 3.58.7 again for sequences indexed by $\mathbb{N}$, in the form of the Lean statement `Singularity.PropertyMPseudoLimitStep`. A student can read this proof without Section 3.58: it needs Kaplansky's lemma (Lemma 9.3.4), a Taylor bound (Lemma 9.3.5) and the polynomial extension of a state (Lemma 9.3.6). Test 1 of Section 3.58 gives a field of cell 2 with all the numbers (Example 9.3.8), and Test 2 shows where the method stops (Example 9.3.9).

### Setting

We keep the setting of Section 9.1 and the data of Target T5 (Definition 9.1.1), with $m \ge 1$. In this section a pseudo Cauchy sequence (pCs) is indexed by $\mathbb{N}_{\ge 1}$ unless we say otherwise. So a pCs in a valued field $L$ is a sequence $(c_n)_{n \ge 1}$ in $L$ with $\nu(c_{n'} - c_n) < \nu(c_{n''} - c_{n'})$ for $n < n' < n''$, and $\gamma_n = \nu(c_{n+1} - c_n)$. Definition 3.58.1 is the case $\Lambda = \mathbb{N}_{\ge 1}$. As there, $\gamma_n = \nu(c_{n'} - c_n)$ for each $n' > n$, the sequence $(\gamma_n)$ is strictly increasing, and an element $t$ is a *limit* if $\nu(t - c_n) = \gamma_n$ for each $n$.

### From the approximation type to a sequence

**Lemma 9.3.1 (a sequence of transcendental type).** Let $(L, \nu)$ be a valued field with real values, and let $t$ be an element of a valued field extension of $L$. Assume that $\nu(t - L)$ has no largest element and that the approximation type of $t$ over $L$ is not algebraic. Then:

1. The approximation type of $t$ over $L$ is transcendental.
2. There are $c_n \in L$ for $n \ge 1$ such that $\nu(t - c_n)$ is strictly increasing and tends to $\sup \nu(t - L) \in \mathbb{R} \cup \{\infty\}$.
3. Each such sequence $(c_n)$ is a pCs in $L$ with the limit $t$ and $\gamma_n = \nu(t - c_n)$, and it is of transcendental type.

In the data of Target T5 the set $\nu(t_2 - E)$ has no largest element (Lemma 9.2.2). So, in these data, `¬IsAlgebraicApproximationType` of the Lean statement gives a pCs in $E$ indexed by $\mathbb{N}$, of transcendental type, with the limit $t_2$.

Status: a result of this project; the proof in this section has not had an outside reading. It is the case of rank one of Lemma 3.58.4, part 2, and it is the bridge B2 of the plan of the target.

This statement is not in Lean.

*Proof.* (1) By Definition 3.58.2 the approximation type is transcendental or algebraic when $\nu(t - L)$ has no largest element. It is not algebraic.

(2) Let $\lambda = \sup \nu(t - L)$. The set $\nu(t - L)$ has no largest element, so $t \notin L$, its elements are real numbers, and $\lambda$ is not attained. If $\lambda < \infty$, choose $c_n \in L$ with $\nu(t - c_n) > \max(\nu(t - c_{n-1}), \lambda - 1/n)$. If $\lambda = \infty$, choose $c_n$ with $\nu(t - c_n) > \max(\nu(t - c_{n-1}), n)$. For $n = 1$ omit the term $\nu(t - c_0)$. Both choices are possible because $\lambda$ is the supremum and is not attained.

(3) Let $n < n'$. Then $\nu(t - c_{n'}) > \nu(t - c_n)$, so $\nu(c_{n'} - c_n) = \nu(t - c_n)$. For $n < n' < n''$ this gives $\nu(c_{n'} - c_n) = \nu(t - c_n) < \nu(t - c_{n'}) = \nu(c_{n''} - c_{n'})$. So $(c_n)$ is a pCs, with $\gamma_n = \nu(t - c_n)$, and $t$ is a limit. The family $(\gamma_n)$ tends to $\lambda$, so it is cofinal in $\nu(t - L)$. Let $f \in L[X]$. By part 1 the value of $f$ is fixed on the ball of some $\gamma \in \nu(t - L)$. For large $n$ we have $\gamma_n \ge \gamma$, so $c_n$ lies in this ball, and $\nu(f(c_n))$ is constant for large $n$. So the pCs is of transcendental type. $\square$

The hypothesis that $\nu(t - L)$ has no largest element is needed (Exercise 4).

### The property M for the first level

**Proposition 9.3.2 (M for $E$).** Assume the data of Target T5. Then $E = K_0(t_1)$ is in Setting RF with $u = x$ and $y = t_1$, in case (b), and M($E$) holds. This holds for each value of $\lambda_1$, finite or infinite.

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Theorem 3.47.2, part 3.

Lean: the field $E$ is immediate over $K_0$, so this is the named statement `Singularity.T4Assembly.RationalFieldM` with $z = t_1$, and `Singularity.T4Final.rationalFieldM_holds` (tamnd/singularity-lean#777) proves it for each prime $p$. The identification with case (b) of Setting RF is not in Lean.

*Proof.* The field $k$ is algebraically closed of characteristic $p$, and $m \ge 1$ by Lemma 9.1.3. The element $t_1$ is transcendental over $K_0$. The valuation of $E$ is trivial on $k$. By Lemma 9.1.2, part 4, $E$ has the value group $\Gamma \ne 0$ and the residue field $k$, so it has rank one. The values of $x$ are linearly independent over $\mathbb{Q}$. So $E$ is in Setting RF. Its value group $\Gamma$ is free of rank $m$, which is case (b). Theorem 3.47.2, part 3, gives M($E$). $\square$

A second proof follows the steps of the tower. By Remark 3.58.10, the immediate element $t_1$ is a limit of a pCs in $K_0$ of transcendental type. The base $K_0$ has M: for $m \ge 2$ by Theorem 3.47.2 in case V, and for $m = 1$ by the elementary argument in the proof of Theorem 9.2.4, part 4. Then Theorem 3.58.7 gives M($E$). This route also uses the cited input of Section 3.46, through Remark 3.58.10.

The plan of the target asks for M($E$) only when $\lambda_1 < \infty$, and it lists Target T4 as an input in this case. Neither restriction is needed. Theorem 3.47.2, part 3, covers every field in Setting RF, so it covers both $\lambda_1 = \infty$ and $\lambda_1 < \infty$.

### Cell 2

**Theorem 9.3.3 (cell 2).** Assume the data of Target T5, and assume that the approximation type of $t_2$ over $E$ is transcendental. Then M($F$) holds, and $\nu$ has local uniformization on $F$. This holds for each value of $\lambda_1$ and of $\lambda_2$.

Status: a result of this project; the proof in this section has not had an outside reading. It has the cited input of Theorem 3.47.2, part 3, through Proposition 9.3.2. It uses Theorem 3.58.7, whose proof had a line by line check inside the project.

Lean: `Singularity.PropertyMSecondLevelTranscendental`, proved for each $p$ by `Singularity.T5Transcendental.propertyMSecondLevelTranscendental_holds` (tamnd/singularity-lean#678, box A2 of the plan). The Lean statement is the case $\lambda_2 < \infty$ of the theorem, with the hypothesis `¬IsAlgebraicApproximationType` (Remark 9.1.7, part 5).

*Proof.* By Lemma 9.2.2, part 1, the set $\nu(t_2 - E)$ has no largest element. By Lemma 9.3.1 there is a pCs $(c_n)$ in $E$ with the limit $t_2$ and of transcendental type. By Proposition 9.3.2, M($E$) holds. The field $F$ is a valued function field over $k$ of rank one, and $k \subseteq E \subseteq F$ (Lemma 9.1.2, part 3). Theorem 9.3.7 below, or Theorem 3.58.7, gives M($E(t_2)$) = M($F$). Lemma 3.45.6 gives local uniformization. $\square$

By Proposition 9.2.3 the case $\lambda_2 = \infty$ always lies in cell 2. So Theorem 9.3.3 contains the case of the data that Target T5-R excludes. Cell 1 also lies in cell 2 (Exercise 1).

### A proof of Theorem 3.58.7 for students

In this subsection we prove Theorem 3.58.7 again, for a pCs indexed by $\mathbb{N}$. The proof is the proof of Section 3.58 with the indices made concrete. We use the notions of Definitions 3.45.2 and 3.45.3 and the rules (U), (C) and (D) of Section 3.45. Recall them. (U): an element of a state ring $A$ with the value $0$ is a unit of $A$. (C): if $a, b$ are comparable for divisibility in $A$ and $\nu(a) \le \nu(b)$, then $b/a \in A$. (D): a unit of $A$ is a unit of each ring of a later state. Let $(L, \nu)$ be a valued field with real values.

**Lemma 9.3.4 (Kaplansky's lemma for sequences).** Let $(c_n)$ be a pCs in $L$ of transcendental type with a limit $t$, and let $f \in L[X]$ be nonzero of degree $d$. For $0 \le i \le d$ let $\beta_i$ be the value of $\nu(f^{[i]}(c_n))$ for large $n$, and put $\beta_i = \infty$ if $f^{[i]} = 0$.

1. Each $\beta_i$ with $f^{[i]} \ne 0$ is a real number.
2. $f(t) \ne 0$ and $\nu(f(t)) = \beta_0$. In particular $t$ is transcendental over $L$.
3. There is $n_0$ such that for each $n \ge n_0$: $\nu(f^{[i]}(c_n)) = \beta_i$ for each $i$, and $\beta_0 < \beta_i + i\gamma_n$ for each $i \ge 1$.

Status: known ([Kap42]). It is Lemma 3.58.3 for $\Lambda = \mathbb{N}_{\ge 1}$. We give the proof, and we do not claim it as a result of the project.

This statement is not in Lean.

*Proof.* (1) The $c_n$ are pairwise distinct, because $\nu(c_{n'} - c_n) = \gamma_n < \infty$ for $n < n'$. A nonzero polynomial has finitely many roots. So $f^{[i]}(c_n) \ne 0$ for large $n$, and its eventual value is finite.

(2) and (3). If $d = 0$, then $f$ is a nonzero constant, $f^{[i]} = 0$ for $i \ge 1$, and both claims hold with $n_0 = 1$. We use this choice $n_0(f) = 1$ for constants in Lemma 9.3.5 and in Theorem 9.3.7. Let $d \ge 1$, and let $I$ be the set of the $i \in \{1, \dots, d\}$ with $f^{[i]} \ne 0$. It contains $d$. Take $N_1$ such that $\nu(f^{[i]}(c_n)) = \beta_i$ for each $n \ge N_1$ and each $i \in \{0\} \cup I$. For $i \in I$ put $\ell_i(\gamma) = \beta_i + i\gamma$. For $i \ne j$ in $I$ the difference $\ell_i - \ell_j$ is a strictly monotone function of $\gamma$. So along the strictly increasing sequence $(\gamma_n)$ it is $0$ for at most one $n$, and it changes its sign at most once. There are finitely many pairs. So there is $N_2 \ge N_1$ such that for $n \ge N_2$ the numbers $\ell_i(\gamma_n)$, $i \in I$, are pairwise distinct, and their order does not depend on $n$. Let $h \in I$ be the index of the smallest one, and put $m_n = \ell_h(\gamma_n)$. The sequence $(m_n)$ is strictly increasing, because $h \ge 1$. The Taylor formula at $c_n$ is
$$f(t) - f(c_n) = \sum_{i \in I} f^{[i]}(c_n)\,(t - c_n)^i,$$
and for $n \ge N_2$ the term of index $i$ has the value $\ell_i(\gamma_n)$, with the strict minimum at $i = h$. So $\nu(f(t) - f(c_n)) = m_n$ for $n \ge N_2$. Assume $\nu(f(t)) \ne \beta_0$. Then $\nu(f(t) - f(c_n)) = \min(\nu(f(t)), \beta_0)$ for $n \ge N_2$. This is a constant, and $(m_n)$ is strictly increasing. This is a contradiction. So $\nu(f(t)) = \beta_0$, which is finite by part 1, and $f(t) \ne 0$. This holds for each nonzero $f$, so $t$ is transcendental over $L$. Next, $m_n = \nu(f(t) - f(c_n)) \ge \min(\nu(f(t)), \nu(f(c_n))) = \beta_0$ for $n \ge N_2$. Since $(m_n)$ is strictly increasing, equality holds for at most one $n$. So there is $n_0 \ge N_2$ with $m_n > \beta_0$ for each $n \ge n_0$. For such $n$ and $i \in I$ we get $\beta_i + i\gamma_n \ge m_n > \beta_0$. For $i \ge 1$ with $i \notin I$ the right side is $\infty$. $\square$

**Lemma 9.3.5 (the Taylor bound for sequences).** Let $(c_n)$ be a pCs in $L$ of transcendental type with a limit $t$, and let $Z \subseteq L[X] \setminus \{0\}$ be finite. Let $n_0$ be the largest of the numbers $n_0(g)$ of Lemma 9.3.4, part 3, for $g \in Z$. Let $n_0 \le n < n'$, put $c = c_{n'}$ and $\mu = c_{n'} - c_n$, and put $t' = (t - c)/\mu$. Then:

1. $\nu(\mu) = \gamma_n$ and $\nu(t') = \gamma_{n'} - \gamma_n > 0$;
2. $g(t) = \sum_{i \ge 0} g^{[i]}(c)\,\mu^i\,t'^i$ for each $g \in Z$;
3. for each $g \in Z$: $g(c) \ne 0$, $\nu(g(c)) = \nu(g(t))$, and $\nu(g^{[i]}(c)\mu^i) > \nu(g(c))$ for each $i \ge 1$ with $g^{[i]} \ne 0$.

The element $t'$ is transcendental over $L$, and $L(t') = L(t)$.

Status: a result of this project, as the case $\Lambda = \mathbb{N}_{\ge 1}$ of Lemma 3.58.6; the proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) $\nu(\mu) = \gamma_n$ by the definition of a pCs, and $\nu(t - c) = \gamma_{n'}$, because $t$ is a limit. The sequence $(\gamma_n)$ is strictly increasing.

(2) This is the Taylor formula at $c$, with $t - c = \mu t'$.

(3) Let $g \in Z$ and $\beta_i = \beta_i(g)$. Since $n' > n \ge n_0(g)$, Lemma 9.3.4, part 3, gives $\nu(g^{[i]}(c)) = \beta_i$ for each $i$. In particular $\nu(g(c)) = \beta_0$, which is $\nu(g(t))$ by Lemma 9.3.4, part 2, and is finite. Since $n \ge n_0(g)$, Lemma 9.3.4, part 3, gives $\nu(g^{[i]}(c)\mu^i) = \beta_i + i\gamma_n > \beta_0$ for $i \ge 1$ with $g^{[i]} \ne 0$.

The element $t$ is transcendental over $L$ by Lemma 9.3.4, part 2, and $t' = (t - c)/\mu$ is an affine change of the variable over $L$. $\square$

The center is $c_{n'}$, and the scale is the distance $\gamma_n$ at the earlier index. With the center $c_n$ and the scale $\gamma_n$ we would get $\nu(t') = 0$, and $t'$ would not lie in the maximal ideal of the new ring.

**Lemma 9.3.6 (the polynomial extension of a state).** Let $(F, \nu)$ be a valued function field over $k$, let $E$ be a field with $k \subseteq E \subseteq F$, and let $(R_E, D_E)$ be a state of $E$ with the maximal ideal $\mathfrak{m}$. Let $t' \in F$ be transcendental over $E$ with $\nu(t') > 0$, and put $R' = R_E[t']_{(\mathfrak{m}, t')}$. Then $(R', D_E)$ is a state of $E(t')$, and $\dim R' = \dim R_E + 1$. A regular system of parameters of $R_E$ together with $t'$ is a regular system of parameters of $R'$. If $a$ divides $b$ in $R_E$, then $a$ divides $b$ in $R'$, and $R_E^\times \subseteq R'^\times$.

Status: elementary. It is Lemma 3.45.17 for $s = 1$. We give the proof, and we do not claim it as a result of the project.

This statement is not in Lean.

*Proof.* The ring $R_E[t']$ is a polynomial ring in one variable over $R_E$, because $t'$ is transcendental over $E$. The ideal $(\mathfrak{m}, t')$ is maximal, with the quotient $\kappa = R_E/\mathfrak{m}$. Let $d = \dim R_E$, and let $r_1, \dots, r_d$ be a regular system of parameters of $R_E$ that contains $D_E$. The maximal ideal of $R'$ is generated by the $d + 1$ elements $r_1, \dots, r_d, t'$. So $\dim R' \le d + 1$ by Krull's height theorem [Mat, Theorem 13.5]. A chain of primes $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_d = \mathfrak{m}$ of $R_E$ gives the chain
$$\mathfrak{p}_0R_E[t'] \subsetneq \dots \subsetneq \mathfrak{p}_dR_E[t'] = \mathfrak{m}R_E[t'] \subsetneq (\mathfrak{m}, t')$$
of primes of $R_E[t']$, because the quotients $(R_E/\mathfrak{p}_i)[t']$ and $\kappa$ are domains. So $\dim R' \ge d + 1$. Thus $\dim R' = d + 1$, and the maximal ideal is generated by $d + 1$ elements. So $R'$ is regular, and $r_1, \dots, r_d, t'$ is a regular system of parameters. So $D_E$ is a part of a regular system of parameters of $R'$. Write $R_E = C_{\mathfrak{q}}$ with $C$ a finitely generated $k$-algebra. Then $R'$ is a localization of $C[t']$ at a prime ideal, so it is essentially of finite type over $k$. Its fraction field is $E(t')$. On $R_E[t']$ we have $\nu \ge 0$, because $R_E \subseteq \mathcal{O}_E$ and $\nu(t') > 0$. On $(\mathfrak{m}, t')$ we have $\nu > 0$. So $(\mathfrak{m}, t')$ lies in the ideal of the elements of $R_E[t']$ of positive value, and the two ideals are equal, because $(\mathfrak{m}, t')$ is maximal and $1$ has the value $0$. So the elements of $R_E[t'] \setminus (\mathfrak{m}, t')$ have the value $0$, $R'$ lies in the valuation ring, and the elements of positive value in $R'$ form its maximal ideal. So $\nu$ dominates $R'$, and $(R', D_E)$ is a state of $E(t')$. Finally $R_E \subseteq R'$. If $b/a \in R_E$, then $b/a \in R'$. A unit of $R_E$ has its inverse in $R_E \subseteq R'$. $\square$

**Theorem 9.3.7 (Theorem 3.58.7 for sequences).** Let $(F, \nu)$ be a valued function field over $k$ of rank one, let $E$ be a field with $k \subseteq E \subseteq F$, and let $t \in F$ be a limit of a pCs $(c_n)_{n \ge 1}$ in $E$ of transcendental type. If M($E$) holds, then M($E(t)$) holds.

Status: a result of this project; the proof in this section has not had an outside reading. It is Theorem 3.58.7, whose proof had a line by line check inside the project and no outside reading.

Lean: `Singularity.PropertyMPseudoLimitStep`, proved with no hypothesis as `Singularity.T9Assembly.propertyMPseudoLimitStep_holds` (tamnd/singularity-lean#717). The Lean statement has $F = E(t)$, a valuation ring of Krull dimension $1$, a pCs indexed by $\mathbb{N}$ of transcendental type with the limit $t$, and M of $E$ as hypotheses. The form for a pCs indexed by any totally ordered set with no largest element is `Singularity.PropertyMPseudoLimitStepFamily`, proved as `Singularity.T9Family.propertyMPseudoLimitStepFamily_holds` (tamnd/singularity-lean#770).

*Proof.* The valuation is not trivial on $E$, because the values $\gamma_n$ of elements of $E^\times$ are pairwise distinct. By Definition 3.45.1, part 3, $E$ and $E(t)$ are valued function fields over $k$, and they have rank one. By Lemma 9.3.4, part 2, $t$ is transcendental over $E$.

Step 1: the ring $R'$. Let $Z \subseteq E[X] \setminus \{0\}$ be finite. Take $n_0$ for $Z$ as in Lemma 9.3.5, and put $n = n_0$, $n' = n_0 + 1$, $c = c_{n'}$, $\mu = c_{n'} - c_n$ and $t' = (t - c)/\mu$. Let $\Sigma_E$ be the finite set of $\mu$ and of the nonzero elements $g^{[i]}(c)\mu^i$ with $g \in Z$ and $i \ge 0$. By M($E$) there is a state of $E$, and there is a later state $(R_E, D_E)$ in which the elements of $\Sigma_E$ are monomials and $\Sigma_E$ is totally ordered by divisibility. Let $\mathfrak{m}$ be the maximal ideal of $R_E$, and put
$$R' = R_E[t']_{(\mathfrak{m}, t')}, \qquad D' = D_E.$$

Step 2: $(R', D')$ is a state of $E(t)$. The element $t'$ lies in $E(t) \subseteq F$, it is transcendental over $E$, $\nu(t') > 0$, and $E(t') = E(t)$ (Lemma 9.3.5). So Lemma 9.3.6 applies.

Step 3: each $g(t)$ is a monomial. Let $g \in Z$, put $a = g(c)$, and put $b_i = g^{[i]}(c)\mu^i$ for each $i \ge 1$ with $g^{[i]} \ne 0$. By Lemma 9.3.5, part 3, $a \ne 0$ and $\nu(b_i) > \nu(a)$. Both $a$ and $b_i$ lie in $\Sigma_E$, so they are comparable for divisibility in $R_E$, and rule (C) gives $b_i/a \in R_E$. By Lemma 9.3.5, part 2,
$$g(t) = a\Big(1 + \sum_{i \ge 1}\frac{b_i}{a}\,t'^i\Big).$$
The factor in the brackets lies in $1 + t'R'$, which consists of units of the local ring $R'$, because $t'$ lies in its maximal ideal. The element $a$ is a monomial of $(R_E, D_E)$, and $R_E^\times \subseteq R'^\times$ (Lemma 9.3.6). So $g(t)$ is a monomial of $(R', D')$, and $g(t)/g(c) \in R'^\times$.

Step 4: comparison. Let $g, g' \in Z$. The elements $g(c)$ and $g'(c)$ lie in $\Sigma_E$, so one divides the other in $R_E$, and so in $R'$ (Lemma 9.3.6). By Step 3, $g(t)$ and $g'(t)$ are comparable for divisibility in $R'$.

Step 5: M($E(t)$). Let $(A_0, D_0)$ be a state of $E(t)$, and let $\Sigma \subseteq E(t)^\times$ be finite. Write $A_0 = B_{\mathfrak{q}}$ with $B = k[g_1, \dots, g_r] \subseteq A_0$, and omit the $g_i$ that are $0$. Since $\nu$ dominates $A_0$, the ideal $\mathfrak{q}$ is the set of the elements of $B$ with positive value. Write each element of $\{g_i\} \cup D_0 \cup \Sigma$ as $a(t)/b(t)$ with $a, b \in E[X] \setminus \{0\}$. This is possible because $t$ is transcendental over $E$. Let $Z$ be the set of these polynomials $a$ and $b$ and of the products $ab'$ and $a'b$ for each two elements $a(t)/b(t)$ and $a'(t)/b'(t)$ of $\Sigma$. Take the state $(R', D')$ of Steps 1 and 2 for this $Z$.

First, the monomials. By Step 3, each element $a(t)/b(t)$ is $a(c)/b(c)$ times a unit of $R'$, and $a(c)$ and $b(c)$ are monomials of $(R_E, D_E)$. A quotient of two monomials is a monomial, because the exponents can be negative. So each element of $D_0$ and of $\Sigma$ is a monomial of $(R', D')$.

Second, the state is later. Let $g_i = a(t)/b(t)$. Then $\nu(g_i) \ge 0$, because $g_i \in A_0$. By Lemma 9.3.5, part 3, $\nu(a(c)) - \nu(b(c)) = \nu(a(t)) - \nu(b(t)) = \nu(g_i) \ge 0$. The elements $a(c)$ and $b(c)$ lie in $\Sigma_E$, so rule (C) gives $a(c)/b(c) \in R_E$. So $g_i \in R'$, and $B \subseteq R'$. The elements of $B \setminus \mathfrak{q}$ have the value $0$, so they are units of $R'$ by rule (U), and $A_0 = B_{\mathfrak{q}} \subseteq R'$. Each element of $D_0$ is a monomial of $(R', D')$. So $(R', D')$ is later than $(A_0, D_0)$.

Third, the order. Let $\sigma_1 = a(t)/b(t)$ and $\sigma_2 = a'(t)/b'(t)$ be in $\Sigma$ with $\nu(\sigma_1) \ge \nu(\sigma_2)$. The polynomials $ab'$ and $a'b$ lie in $Z$. By Lemma 9.3.5, part 3,
$$\nu(a(c)b'(c)) = \nu(a(t)b'(t)) \ge \nu(a'(t)b(t)) = \nu(a'(c)b(c)).$$
Both products lie in $\Sigma_E$, so rule (C) gives $a(c)b'(c)/(a'(c)b(c)) \in R_E$. By Step 3, $\sigma_1/\sigma_2$ is this element times a unit of $R'$. So $\sigma_2$ divides $\sigma_1$ in $R'$, and $\Sigma$ is totally ordered by divisibility.

The existence of a state of $E(t)$ is the case $Z = \{1\}$ of Steps 1 and 2. $\square$

Where the hypotheses enter. M($E$) is used once, in Step 1. The transcendental type is used only through Lemma 9.3.4. Rank one is used to say that the values are real numbers, so that the lines $\ell_i$ in the proof of Lemma 9.3.4 make sense. The proof does not use that $k$ is algebraically closed, or that $p > 0$. Step 3 needs only the weak inequality $\nu(b_i) \ge \nu(a)$, and Step 5 then still works (Exercise 5). What Lemma 9.3.4 really gives is one common center $c$ at which this inequality holds for every $g \in Z$ at the same time.

### Examples

**Example 9.3.8 (Test 1 at the second level).** Keep the field of Example 9.2.7: $p = 2$, $K_0 = k(u_1, u_2) = k(x_1, x_2)$, $z \in u_1k[[u_1]]$ transcendental over $K_0(w)$, $E = K_0(z)$, $t_2 = w$ and $F = E(w)$. Let $f = X^2 + \tau_1X + \tau_1\tau_2$ be the polynomial of Test 1.

1. The pCs $(c_N)$ of Test 1 is a pCs in $E$ with the limit $w$, and it is of transcendental type over $E$. So $F$ lies in cell 2, and Theorem 9.3.3 gives M($F$) a second time.
2. For $Z = \{f\}$ the least index $n_0$ that Lemma 9.3.4, part 3, allows is $n_0 = 3$. With $n = 3$, $n' = 4$, $c = c_4$, $\mu = \tau_4$ and $t' = (w - c_4)/\tau_4$, the set $\Sigma_E$ is
$$\Sigma_E = \{x^{(28, 12)},\ x^{(44, 18)} \cdot \text{unit},\ x^{(45, 19)},\ x^{(56, 24)}\}.$$
3. The ring $R_E = k[x_1, x_2, z]_{(x_1, x_2, z)}$ with $D_E = \{x_1, x_2\}$ is a state of $E$ in which $\Sigma_E$ consists of monomials and is totally ordered by divisibility. The ring of Step 1 is $R' = k[x_1, x_2, z, t']_{(x_1, x_2, z, t')}$, a regular local ring of dimension 4 with the fraction field $F$, and in it
$$f(w) = x_1^{44}x_2^{18}\Big(1 + x_1x_2(1 + t') + x_1^4x_2^2 + x_1^{10}x_2^4 + x_1^{12}x_2^6(1 + t'^2)\Big),$$
where the factor in the brackets is a unit of $R'$.

Status: a result of this project; the proof in this section has not had an outside reading. It rests on Proposition 3.58.9 and its cited input. The numbers are a direct computation.

This statement is not in Lean.

*Proof.* (1) The sequence $(c_N)$ lies in $K_0 \subseteq E$. It is a pCs with the limit $w$, because these conditions concern only values (Proposition 3.58.9, part 1). Let $G \in E[X]$ be nonzero. Multiply $G$ by a nonzero element of $K_0[z]$, so that $G = \sum_{j \le d} a_jX^j$ with $a_j \in K_0[z]$. This does not change the question whether $\nu(G(c_N))$ is eventually constant. The element $w$ is transcendental over $E$, so $G(w) \ne 0$. The field $K_0$ is dense in $E$, because $z \in \bar K_0$. So there are $a'_j \in K_0$ with $\nu(a_j - a'_j) > \nu(G(w))$. Put $G' = \sum_j a'_jX^j \in K_0[X]$. We have $\nu(w) = \nu(c_N) = s_1 > 0$. So $\nu((G - G')(y)) \ge \min_j \nu(a_j - a'_j) > \nu(G(w))$ for $y = w$ and for $y = c_N$. So $\nu(G'(w)) = \nu(G(w))$, and $G' \ne 0$. The pCs $(c_N)$ is of transcendental type over $K_0$ (Proposition 3.58.9, part 2). By Lemma 9.3.4, part 2, over $K_0$, $\nu(G'(c_N)) = \nu(G'(w)) = \nu(G(w))$ for large $N$. Then $\nu(G(c_N)) = \nu(G(w))$ for large $N$, because $\nu((G - G')(c_N)) > \nu(G(w))$. So $(c_N)$ is of transcendental type over $E$, and the approximation type of $w$ over $E$ is transcendental by Lemma 3.58.4, part 1.

(2) The polynomial $f$ lies in $K_0[X]$. The values $\nu(f^{[i]}(c_N))$ do not depend on the base field. So the index is the index $\rho_0 = 3$ of Proposition 3.58.9, part 5: there $\beta_0 = 10 - 6\sqrt2 = s_1 + s_3$, $\beta_1 = s_1$, $\beta_2 = 0$, and $\beta_1 + \gamma_N = s_1 + s_{N+1} > \beta_0$ holds exactly for $N \ge 3$. The set $\Sigma_E$ is the set of Proposition 3.58.9, part 6: $\mu = \tau_4 = x^{(28, 12)}$, $f(c_4) = x^{(44, 18)}$ times a unit of $k[x_1, x_2]_{(x_1, x_2)}$, $f^{[1]}(c_4)\mu = \tau_1\tau_4 = x^{(45, 19)}$ and $f^{[2]}(c_4)\mu^2 = \tau_4^2 = x^{(56, 24)}$.

(3) The ring $A = k[x_1, x_2]_{(x_1, x_2)}$ with $\{x_1, x_2\}$ is a state of $K_0$, because $\nu(x_1), \nu(x_2) > 0$ (Proposition 3.58.9, part 6). The element $z$ is transcendental over $K_0$, and $\nu(z) \ge 1 > 0$. So Lemma 9.3.6 with the base $K_0$ and $t' = z$ shows that $R_E = A[z]_{(x_1, x_2, z)}$ with $D_E = \{x_1, x_2\}$ is a state of $K_0(z) = E$. The elements of $\Sigma_E$ are monomials of $A$, and their exponents increase in each coordinate, so they are totally ordered by divisibility in $A$. By Lemma 9.3.6 they stay monomials, and stay totally ordered, in $R_E$. Lemma 9.3.6 again, with the base $E$ and $t'$, gives the ring $R'$ of dimension $4$. The formula for $f(w)$ is the formula of Proposition 3.58.9, part 6. The factor in the brackets lies in $1 + (x_1, x_2, t')$, so it is a unit of $R'$. $\square$

The variable $z$ does not enter the formula for $f(w)$, because $f \in K_0[X]$. A polynomial with coefficients in $K_0[z]$ gives a formula in which $z$ enters through $\Sigma_E$, and then the state $R_E$ above may not be enough: one needs the later state of M($E$) that Proposition 9.3.2 gives.

**Example 9.3.9 (Test 2: the method stops).** Keep the field of Example 9.1.8: $p = 2$, $\vartheta = u_1^{-2}w$, $t_1 = \vartheta^2 + \vartheta$, $E = K_0(t_1)$, $z \in H$ transcendental over $K_0(\vartheta)$ with $\nu(z) > 0$, $t_2 = \vartheta + z$ and $F = E(t_2)$. The approximation type of $t_2$ over $E$ is algebraic (Example 9.1.8, part 3), and $\lambda_1 = -2 < \infty$. So $F$ is not in cell 1 or in cell 2, and Theorem 9.3.3 does not apply. What is known depends on $z$.

1. If $z \in u_1k[[u_1]]$, then $t_1$ is a limit of a pCs in $K_0(t_2)$ of transcendental type, and M($F$) holds (Proposition 3.58.13). The pair $(t_2, t_1)$ is good, so $F$ lies in cell 3.
2. If $z = \sum_i\varepsilon_iy^i$ with $y = u_1^3\vartheta$ as in Proposition 3.59.20, then $z$ is not in the closure of $K_0$, but $t_1$ lies in the closure of $K_0(t_2)$, and M($F$) holds (Proposition 3.59.20). The pair $(t_2, t_1)$ is good, so $F$ lies in cell 3.
3. If $z$ is not in the closure of $K_0(\vartheta)$, then M($F$) is Question 3.59.23, which is open. Proposition 3.59.22 answers it when $\vartheta$ lies in the closure of $K_0(z)$ or has a transcendental approximation type over $K_0(z)$. In these cases the pair $(\zeta, t_2)$ with $\zeta = z^2 + z$ is good, because $F = K_0(\zeta, t_2)$ (proof of Proposition 3.59.22), so $F$ lies in cell 3. In the other cases we do not know if $F$ lies in cell 3 or in cell 4.

Status: a summary of results of Sections 3.58 and 3.59, with their status. The summary is ours; it has not had an outside reading.

This statement is not in Lean.

In cases 1 and 2 the obstruction is to the method and not to the property M: M($F$) holds, but Theorem 9.3.7 over $E$ does not prove it. In case 3, outside the cases of Proposition 3.59.22, we do not know if M($F$) holds. Over $E$ the polynomial $g = X^2 + X + t_1$ has the value $2\nu(t_2 - c)$ at $c \in E$, which is not fixed on any ball, while $\nu(g(t_2)) = \nu(z) > 0$. So no center $c \in E$ gives $g(t_2)$ as $g(c)$ times a unit, and Step 3 of Theorem 9.3.7 fails (Section 3.58, after Proposition 3.58.12). Sections 9.4 and 9.5 treat this case. They prove M($F$) in several subcases (Propositions 9.5.6 and 9.5.7, Theorem 9.5.20), and Section 9.7 states what stays open in case 3 (Questions 9.7.7 and 9.7.8).

### Exercises

1. Show that cell 1 lies in cell 2: if $\lambda_1 = \infty$, then the approximation type of $t_2$ over $E$ is transcendental. Hint: if $\lambda_2 = \infty$, use Proposition 9.2.3. If $\lambda_2 < \infty$, then by Remark 3.58.10 for $K_0(t_2)$, which is in Setting RF by Proposition 9.2.1, part 3, the element $t_2$ is a limit of a pCs $(c_n)$ in $K_0$ of transcendental type over $K_0$. Show that it is of transcendental type over $E$ as in the proof of Example 9.3.8, part 1: for $G = \sum_ja_jX^j$ with $a_j \in K_0[t_1]$ choose $a'_j \in K_0$, which exist because $K_0$ is dense in $E$, with $\nu(a_j - a'_j) > \nu(G(t_2)) + j\max(0, -\kappa)$, where $\kappa = \min(\nu(t_2), \gamma_1)$, and use $\nu(c_n) \ge \kappa$.
2. In Test 1 let $h = X + \tau_1 + \tau_2$. Show that $h(c_1) = \tau_2$, $h(c_2) = 0$, and $h(c_N) = \sum_{3 \le n \le N}\tau_n$ for $N \ge 3$. Show that $n_0 = 3$ for $Z = \{h\}$ in Lemma 9.3.5, and that $h(w) = x_1^{27}x_2^{11}\big(1 + x_1x_2(1 + t')\big)$ with $t' = (w - c_4)/\tau_4$. Hint: in characteristic 2, $\tau_1 + \tau_1 = 0$; compare Example 3.58.11.
3. In Test 1 take the index $n = 2$, which Lemma 9.3.5 does not allow for $f$, with $n' = 3$, $c = c_3$, $\mu = \tau_3$ and $t' = (w - c_3)/\tau_3$. Show that $f(c_3) = \tau_1\tau_3 + \tau_2^2 + \tau_3^2$, that $\nu(f^{[1]}(c_3)\mu) = \nu(f(c_3))$, and that $f(w) = x_1^{44}x_2^{18}\big(1 + t' + x_1^4x_2^2 + x_1^{10}x_2^4(1 + t'^2)\big)$. Hint: $\tau_1\tau_3 = x^{(44, 18)}$, $\tau_2^2 = x^{(48, 20)}$ and $\tau_3^2 = x^{(54, 22)}$.
4. Show that the hypothesis "no largest element" in Lemma 9.3.1 is needed. Let $L = k(u)$ with the $u$-adic valuation, and let $t = u^{1/2}$ in the field $k((u^{\mathbb{Q}}))$ of Hahn series. Show that $\nu(t - L)$ has the largest element $1/2$, so that the approximation type is neither transcendental nor algebraic, and the negation of `IsAlgebraicApproximationType` holds. Show that no pCs in $L$ has the limit $t$. Hint: $\nu(t - c) = \min(1/2, \nu(c))$ for $c \in L$, and a strictly increasing sequence in $\mathbb{Z} \cup \{1/2\}$ that is bounded by $1/2$ is finite.
5. Show that Step 3 of Theorem 9.3.7 works with the weak inequality $\nu(b_i) \ge \nu(a)$ in place of the strict one. Show that then $\nu(g(t)) = \nu(g(c))$ for each $g \in Z$, so that Step 5 also works. Exercise 3 gives an example with equality. Hint: the bracket lies in $1 + t'R'$ in both cases, and a unit of $R'$ has the value $0$.

### What this section does not prove

- It does not prove T5-R in cell 3 or cell 4. In the cases of algebraic type, Theorem 9.3.7 does not apply, and Example 9.3.9 shows the line where it stops.
- It does not prove T5-HR in cell 2. The property M of $F$ does not give the form of the finite immediate extensions of $N_2$.
- It does not prove that M goes up along a step of transcendental type over a field of rank greater than one. Theorem 9.3.7 uses real values.
- It does not prove Theorem 3.47.2 again. Proposition 9.3.2 uses it, with its cited input.
- It does not prove local uniformization in characteristic $p$ in dimension 4 or more.

### Status

- Lemma 9.3.1, Proposition 9.3.2, Theorem 9.3.3, Lemma 9.3.5, Theorem 9.3.7 and Examples 9.3.8 and 9.3.9 are results of this project or summaries of them. Their proofs in this section have not had an outside reading. Proposition 9.3.2 and Theorem 9.3.3 have the cited input of Theorem 3.47.2.
- Lemma 9.3.4 is known [Kap42], and Lemma 9.3.6 is elementary.
- Theorem 9.3.7 is Theorem 3.58.7 for sequences indexed by $\mathbb{N}$. The proof of Theorem 3.58.7 had a line by line check inside the project and no outside reading.
- In Lean, `Singularity.PropertyMSecondLevelTranscendental` and `Singularity.PropertyMPseudoLimitStep` are stated. `Singularity.PropertyMPseudoLimitStep` is proved with no hypothesis (`Singularity.T9Assembly.propertyMPseudoLimitStep_holds`, tamnd/singularity-lean#717). `Singularity.PropertyMSecondLevelTranscendental` is proved for each $p$ (`Singularity.T5Transcendental.propertyMSecondLevelTranscendental_holds`, tamnd/singularity-lean#678), from `Singularity.T4Final.rationalFieldM_holds` and Target T9. The bridge B2 (Lemma 9.3.1) is not in Lean.
- No outside expert has read this section.

### Notes and references

Pseudo Cauchy sequences and their two types are due to Kaplansky [Kap42]. Lemma 9.3.1 shows that in rank one a pCs indexed by $\mathbb{N}$ is enough, and this is the form of the Lean statement of Target T9. Section 3.58 compares its step with the work of Knaf and Kuhlmann: [KK09, Lemma 3.9] treats immediate transcendental steps of transcendental type in the language of smooth uniformization, and Lemma 3.58.6, so also Lemma 9.3.5, is a form of [KK09, Lemma 2.18]. Theorem 9.3.7 is the form of this step for the property M. The ring $R'$ is the polynomial extension of Lemma 3.45.17. It uses Krull's height theorem and the definition of a regular local ring [Mat]. The cited input of Theorem 3.47.2 includes the stability theorem of Kuhlmann [Kuh10], the theory of MacLane-Vaquié chains in the form of Nart (E. Nart, MacLane-Vaquié chains of valuations on a polynomial ring, Pacific J. Math. 311 (2021)), the defect formula of Nart and Novacoski (E. Nart and J. Novacoski, The defect formula, arXiv 2207.11119), toric geometry [Ful93] and the dimension formula [Har].

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Lemma 9.3.4, in the form of Lemma 3.58.3.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: for comparison only, Lemmas 2.18 and 3.9, as Section 3.58 cites them.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: through Theorem 3.47.2 and Proposition 3.58.9.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Hahn series and henselizations, through Section 3.58.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Krull's height theorem (Theorem 13.5) and regular local rings, in Lemma 9.3.6.
- [Har] R. Hartshorne, Algebraic Geometry, Springer, 1977. Used: through Theorem 3.47.2 (Chapter I, Theorem 1.8A).
- [Ful93] W. Fulton, Introduction to Toric Varieties, Princeton University Press, 1993. Used: through Theorem 3.47.2 (the subdivision of a cone).
