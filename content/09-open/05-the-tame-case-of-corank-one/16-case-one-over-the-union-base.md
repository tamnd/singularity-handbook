---
title: Case 1 of the dominant index theorem over the union base
nodes: []
sources: [Kap42, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Case 1 of the dominant index theorem over the union base

This section proves Case 1 of the dominant index theorem (Theorem 5.3.8) over the union base $K'$ of route (c) of Section 5.15, when the distance $\delta$ is off the values. This is the statement `T2DefectStep.CaseOneDichotomy` of Proposition 5.15.9. With Theorems 5.15.12 and 5.15.15 it gives Proposition 5.4.9 over $K'$, and this is the input B6 of the formal proof of Theorem 5.1.1 (Remark 5.15.1). The proof follows the Lean proof of tamnd/singularity-lean#672 and the pull requests that it uses. It has three parts that Section 5.15 does not have. A tame root change replaces $K'$ by a union base $K''$ that has $\delta$ as a value (Proposition 5.16.2). Over $K''$ the tie theorem of Section 5.15 applies, and an argument with Bezout coefficients brings its conclusion back to $K'$ (Theorem 5.16.4). A value grading of the field of roots replaces the Hahn field in the distance bound for the components of the Frobenius reduction (Lemma 5.16.5). The statements of this section are results of this project. They are not in a journal, and no reader outside the project has checked them.

### The setting

We use the setting and the conventions of route (c) of Section 5.15. So $\Omega$ is algebraically closed of characteristic $p$, with the value group $\mathbb{Q}G$, $G' = n_0^{-1}G$ with $n_0$ prime to $p$, $K' = K_{G'}^h$ is the union base, $\theta_0$ is a coordinate of $L$ over $K'$, $\delta = \operatorname{dist}(\theta_0, K')$, and $L(\theta) | L$ is a defect step. Then $p$ is a prime, $L$ is henselian with the value group $G'$ and the residue field $k$, and $\nu(\theta_0 - b) < \delta$ for each $b \in K'$. "In main" means the commit 8b96021 of the branch main (after #672). In this section we assume that $\delta \notin G'$ (off the values).

A statement on points $b \in K'$ holds *for $b$ near $\theta_0$* if there is $b_\circ \in K'$ such that it holds for each $b \in K'$ with $\nu(\theta_0 - b) \ge \nu(\theta_0 - b_\circ)$. Finitely many such statements hold together for $b$ near $\theta_0$, and the values $\nu(\theta_0 - b)$ for $b$ near $\theta_0$ have the supremum $\delta$. Let $P$ be a polynomial whose coefficients are algebraic over $K'$. We put $\beta_j(P) = \nu(P^{[j]}(\theta_0))$, with the Hasse derivatives $P^{[j]}$, and $\mu_j(P) = \beta_j(P) + j\delta$, the *weight* of the index $j$. Since $\theta_0$ is transcendental over $K'$, $\beta_j(P) = \infty$ only if $P^{[j]} = 0$. We write $M(P) = \{1\}$ if $P^{[1]} \ne 0$ and $\mu_j(P) > \mu_1(P)$ for each $j \ge 2$. A *representative* is a pair $(f, c)$ with $f \in K'[X]$, $c \in L$ and $f(\theta_0) = \wp(\theta - c)$, and we write $\beta_j = \beta_j(f)$. In characteristic $p$ the Hasse derivatives of a $p$-th power satisfy $(Q^p)^{[j]} = (Q^{[j/p]})^p$ if $p \mid j$, and $(Q^p)^{[j]} = 0$ if not.

Lean writes valuations multiplicatively. It cannot use $\delta$ as an element unless $\delta$ is in the value group of $\Omega$. So Lean splits the proof into a rational case ($\delta \in \mathbb{Q}G$) and an irrational case ($\delta \notin \mathbb{Q}G$), and it states the irrational case in the cut form of Section 4.4. On paper $\delta$ is a real number, and one proof covers both cases. Remark 5.16.11 compares the two forms.

### The tame root change

**Lemma 5.16.1 (the term of the trivial coset).** Let $d \ge 1$ and $G'' = d^{-1}G' \subseteq \mathbb{Q}G$. Fix a homomorphism $g'' \mapsto x^{g''}$ from $G''$ to $\Omega^\times$ that extends the map $g' \mapsto x^{g'}$ on $G'$. Let $F_1 \subseteq \Omega$ be a field with $x^{g'} \in F_1$ for each $g' \in G'$ and $\nu(F_1^\times) \subseteq G'$. Fix a representative $u_Q \in G''$ of each class $Q \in G''/G'$, with $u_Q = 0$ for $Q = G'$.

1. $\nu(x^{g''}) = g''$ for $g'' \in G''$. Each $z \in F_1(x^{G''})$ is a finite sum $z = \sum_Qe_Qx^{u_Q}$ with $e_Q \in F_1$. The family $(e_Q)$ is unique, and $\nu(z) = \min_Q\nu(e_Qx^{u_Q})$. So each nonzero value of $F_1(x^{G''})$ is in $G''$.
2. Put $c = e_{G'} \in F_1$. Then $z = c$ or $\nu(z - c) \notin G'$.
3. If $\nu(z) = 0$, then $\nu(c) = 0$ and $\nu(z - c) > 0$.

Status: elementary. We give the proof, and we do not claim that it is new. It does not use that $d$ is prime to $p$, and it does not use that $G''/G'$ is finite.

*Proof.* The homomorphism exists, because $\Omega^\times$ is a divisible abelian group and so an injective $\mathbb{Z}$-module.

(1) For $g'' \in G''$ we have $dg'' \in G'$, so $d\nu(x^{g''}) = \nu(x^{dg''}) = dg''$ by Lemma 5.15.10, part 1. The value group of $\Omega$ is torsion free, so $\nu(x^{g''}) = g''$. Let $Q$ be the class of $g''$. Then $x^{g''} = x^{u_Q}x^{g''- u_Q}$, and $x^{g'' - u_Q} \in F_1$. Each $x^{g''}$ is algebraic over $F_1$, because $(x^{g''})^d \in F_1$. So $F_1(x^{G''})$ is the ring $F_1[x^{G''}]$, and it is the $F_1$-span of the elements $x^{u_Q}$. A nonzero term $e_Qx^{u_Q}$ has the value $\nu(e_Q) + u_Q$, and this value is in the class $Q$. So nonzero terms with different $Q$ have different values, and the value of the sum is the least value of a nonzero term. In particular a sum with a nonzero term is not $0$, and this gives the uniqueness.

(2) We have $z - c = \sum_{Q \ne G'}e_Qx^{u_Q}$. If $z \ne c$, then by part 1 its value is the value of a term with $Q \ne G'$, and this value is in $Q$. So it is not in $G'$.

(3) By part 1, $0 = \nu(z)$ is the value of one nonzero term, and this value is in the class of the term. Since $0 \in G'$, this term is $c$, so $\nu(c) = 0$. The other nonzero terms have values that are at least $0$ and different from $0$. So $\nu(z - c) > 0$ by part 1. $\square$

*Lean.* `T2TameRootChange.exists_valuation_sub_ne` (part 2), `T2TameRootChange.exists_valuation_eq_root` (the values of part 1) and `T2TameRootChange.exists_valuation_sub_lt_one` (part 3) (#662), with `T2ChainExists.exists_sum_of_mem_sup` and `T2ChainExists.exists_max` for the sums. The homomorphism is `T2TieRational.exists_root_hom` (#654). The Lean statement `exists_valuation_sub_ne` has no hypothesis that $d$ is prime to $p$, and its proof needs none, as for Lemma 4.3.1 (1) and Lemma 4.3.4.

**Proposition 5.16.2 (the tame root change).** Let $d$, $G''$ and the map $g'' \mapsto x^{g''}$ be as in Lemma 5.16.1. Put $K'' = h(k(x^{G''}))$ and $L' = K''(\theta_0)^h$.

1. $K' \subseteq K'' \subseteq K'(x^{G''})$ and $L \subseteq L' \subseteq L(x^{G''})$.
2. For each $b'' \in K''$ there is $b \in K'$ with $\nu(\theta_0 - b'') \le \nu(\theta_0 - b)$. So $\operatorname{dist}(\theta_0, K'') = \delta$, and no $b'' \in K''$ has $\nu(\theta_0 - b'') = \delta$.
3. $\theta_0$ is a coordinate of $L'$ over $K''$.
4. $L'(\theta) | L'$ is a defect step.

Status: a result of this project, with the cited input Lemma 5.15.10. It had no check by a reader of the project who did not write it.

*Proof.* (1) The field $K''$ is henselian, and it contains $k$ and each $x^{g'}$ with $g' \in G'$. So it contains $K_{G'}$ and its henselization $K'$. The field $K'(x^{G''})$ is algebraic over the henselian field $K'$, so it is henselian. It contains $k(x^{G''})$, so it contains $K''$. In the same way $L'$ is henselian and contains $K'$ and $\theta_0$, so it contains $K'(\theta_0)^h = L$. The field $L(x^{G''})$ is henselian and contains $K''$ and $\theta_0$, so it contains $L'$.

(2) Let $b'' \in K''$. By part 1, $b'' \in K'(x^{G''})$. Lemma 5.16.1 with $F_1 = K'$ gives $b \in K'$ with $b'' = b$ or $\nu(b'' - b) \notin G'$. In the first case the claim is clear. In the second case, $\theta_0 - b$ is a nonzero element of $L$, so $\nu(\theta_0 - b) \in G'$. The two values $\nu(\theta_0 - b)$ and $\nu(b'' - b)$ are different, so $\nu(\theta_0 - b'') = \min(\nu(\theta_0 - b), \nu(b'' - b)) \le \nu(\theta_0 - b)$. So $\operatorname{dist}(\theta_0, K'') \le \delta$, and the reverse inequality holds because $K' \subseteq K''$. If some $b''$ had $\nu(\theta_0 - b'') = \delta$, the element $b$ for $b''$ would have $\nu(\theta_0 - b) \ge \delta$, and this is false.

(3) The field $K''$ is algebraic over $K'$, so $\theta_0$ is transcendental over $K''$. By definition $L' = K''(\theta_0)^h$. The element $y$ that bounds the distances over $K'$ also bounds them over $K''$, by part 2. By Lemma 5.16.1, part 1, with $F_1 = K'$, the value group of $K''$ is $G''$, because $\nu(x^{g''}) = g''$. By part 1 and Lemma 5.16.1, part 1, with $F_1 = L$, each nonzero value of $L'$ is in $G''$. Let $u \in L'$ with $\nu(u) = 0$. Lemma 5.16.1, part 3, with $F_1 = L$ gives $c \in L$ with $\nu(c) = 0$ and $\nu(u - c) > 0$. The residue of $c$ is in $k$, because $L$ has the residue field $k$. So each residue of $L'$ is in $k$, and so it is a residue of $K''$.

(4) We have $\wp(\theta) \in L \subseteq L'$. Assume that $\theta \in L'$. Then $\theta \in L(x^{G''})$ by part 1, and Lemma 5.16.1, part 2, with $F_1 = L$ gives $c \in L$ with $\theta = c$ or $\nu(\theta - c) \notin G'$. The first case is false because $\theta \notin L$. In the second case $\theta - c$ is a nonzero element of $L(\theta)$, and its value is in $G'$ because $L(\theta) | L$ is immediate. This is false. So $\theta \notin L'$, and $[L'(\theta) : L'] = p$. The field $L(\theta)$ contains each $x^{g'}$, it has the value group $G'$ and the residue field $k$, and $L'(\theta) \subseteq L(\theta)(x^{G''})$. So Lemma 5.16.1 with $F_1 = L(\theta)$ shows, as in part 3, that each value of $L'(\theta)$ is in $G''$ and each residue is in $k$. These are values and residues of $L'$. So $L'(\theta) | L'$ is immediate. $\square$

*Lean.* `T2TameRootChange.unionTameRootChange_holds` (#662) proves the statement `T2TieRational.UnionTameRootChange` (#654). The parts are `T2TameRootChange.le_valuation_sub` (part 2), `T2TameRootChange.isGLB_of_le_sup` (the distance), `T2TameRootChange.transcendental_of_le_sup` and `T2TameRootChange.tameRootChange_core` (parts 3 and 4).

**Remark 5.16.3 (the hypothesis on $d$).** The statement `UnionTameRootChange` asks that $d$ is prime to $p$. Lemma 5.16.1 and Proposition 5.16.2 do not use this, and neither do `exists_valuation_sub_ne` and `tameRootChange_core`. The same holds for Lemma 4.3.1 (1) and Lemma 4.3.4. The proofs also use no count of degrees such as $[F^h(x^{\varpi}) : F^h] = d$. They use only the values of the monomials. The hypothesis on $d$ matters in Theorem 5.16.4, where it keeps $K''$ in the setting of route (c) and gives the Bezout coefficients.

**Theorem 5.16.4 (the tie off the values).** Let $(f, c)$ be a representative with $\beta_1 + \delta < 0$ and $\beta_j + j\delta \ge \beta_1 + \delta$ for each $j \ge 1$. Assume that some $j \ge 2$ has $\beta_j + j\delta = \beta_1 + \delta$, and let $J$ be the largest such index. Then $\beta_J \in pG'$.

Status: a result of this project, with the cited inputs Lemma 4.2.27 (read over $K'$ by Proposition 5.3.3) and the tie values input of Theorem 5.15.12, used over $K''$. It had no check by a reader of the project who did not write it.

*Proof.* Step 1. The set of the indices of least weight contains $1$ and $J$. By Lemma 4.2.27, read over $K'$ by Proposition 5.3.3 as in the proof of Theorem 5.15.15, an index of least weight is a power of $p$. So $J = p^e$ with $e \ge 1$.

Step 2. Put $d = J - 1 = p^e - 1$. Then $d \ge 1$ and $d$ is prime to $p$. The elements $f^{[1]}(\theta_0)$ and $f^{[J]}(\theta_0)$ are nonzero elements of $L$, so $\beta_1, \beta_J \in G'$. So $d\delta = \beta_1 - \beta_J \in G'$, and $\delta \in G'' = d^{-1}G'$.

Step 3. Fix the map $g'' \mapsto x^{g''}$ of Lemma 5.16.1, and let $K''$ and $L'$ be as in Proposition 5.16.2. Since $G'' = (n_0d)^{-1}G$ and $n_0d$ is prime to $p$, the map $u \mapsto x^{u/(n_0d)}$ on $G$ satisfies $(x^{u/(n_0d)})^{n_0d} = x^u$. So $K''$ is the union base of route (c) for $n_0d$ in the place of $n_0$. By Proposition 5.16.2, $\theta_0$ is a coordinate of $L'$ over $K''$, $L'(\theta) | L'$ is a defect step, and $\operatorname{dist}(\theta_0, K'') = \delta$. By Step 2, $\delta = \nu(y_0)$ for some $y_0 = x^\delta \in K''$. So we are at a value over $K''$.

Step 4. The pair $(f, c)$ is a representative over $K''$, because $f \in K'[X] \subseteq K''[X]$ and $c \in L \subseteq L'$. The numbers $\beta_j$ and $\delta$ do not change. So the indices of least weight are the same, $1$ is one of them, and $J$ is the largest. The tie values input of the proof of Theorem 5.15.12, over $K''$, gives $\beta_J \in pG''$. So $\beta_J = p\gamma$ with $\gamma \in G''$.

Step 5. Since $d$ is prime to $p$, there are integers $a, b$ with $ap + bd = 1$. Then $\gamma = a(p\gamma) + b(d\gamma)$. Here $p\gamma = \beta_J \in G'$ and $d\gamma \in dG'' = G'$. So $\gamma \in G'$, and $\beta_J \in pG'$. $\square$

The hypothesis that $d$ is prime to $p$ is used only in Steps 3 and 5. Step 0 of Theorem 5.3.7 enlarges the base in the same way, by the group $G_\lambda$. Here we enlarge the base only by the roots of order $d$.

*Lean.* `T2TieRational.unionTieRational_of_unionTameRootChange` (#654), with `T2TieRational.exists_pow_of_tie` (Step 1), `T2TieRational.coprime_pow_sub_one` (Step 2), `T2DefectStep.exists_valuation_root_eq`, and `T2TieRational.eq_zpow_mul_zpow` and `T2TieRational.exists_eq_pow_of_coprime` (Step 5). The tie values input over $K''$ is `T2DominanceAtValue.exists_valuation_eq_pow_of_tie` with `T2DominanceAtValue.not_root_of_oddPart` and `T2DominanceAtValue.oddPart_rootBase` (#641). With Proposition 5.16.2, `T2TameRootChange.unionTieRational_holds` (#662) proves the statement `T2CaseOneRational.UnionTieRational`. In Lean the theorem is stated for $\delta \in \mathbb{Q}G$ only, because for $\delta \notin \mathbb{Q}G$ no tie occurs.

### The field of roots and the components

A *value grading* of a field $F_1 \subseteq \Omega$ is a family $(V_s)$ of additive subgroups of $F_1$, with $V_0V_s \subseteq V_s$, such that nonzero elements of different $V_s$ have different values. If $u = \sum_su_s$ is a finite sum with $u_s \in V_s$, then the nonzero $u_s$ have pairwise different values, so $\nu(u) = \min_s\nu(u_s)$. In Lean this is `IsValueGrading`. A *graded $p$-basis* of a field $E_1$ is a family $y_1, \dots, y_m$ in $E_1$ as in Lemma 5.15.10, part 3: each element of $E_1$ is $\sum_ab_a^py^a$ for exactly one family $(b_a)$ in $E_1$, with $a \in \{0, \dots, p - 1\}^m$, and two nonzero terms $b^py^a$ and $b'^py^{a'}$ with the same value have $a = a'$.

**Lemma 5.16.5 (the component distance over a value grading).** Let $E_1 \subseteq F_1 \subseteq \Omega$ be fields. Assume that (a) $E_1$ has a graded $p$-basis $(y_i)$, (b) $E_1$ and $F_1$ have the same value group, and (c) $F_1$ has a value grading $(V_s)$ such that each element of $E_1$ is a finite sum $\sum_se_s$ with $e_s \in E_1 \cap V_s$.

1. (the Frobenius cut) Let $v \in F_1$, $c' \in E_1$ and $\sigma \in \mathbb{R}$ with $\nu(v^p - c') > p\sigma$. Then some $b \in E_1$ has $\nu(v - b) > \sigma$.
2. (the Artin-Schreier endpoint) Let $u \in F_1$ with $\wp(u) = g$, and let $\rho < 0$ and $c \in E_1$ with $\nu(g - c) > p\rho$. Then some $e \in E_1$ has $\nu(u - e) > \rho$. So if $\operatorname{dist}(g, E_1) \le 0$, then $\operatorname{dist}(u, E_1) \ge \operatorname{dist}(g, E_1)/p$.
3. (the components) Let $u = \sum_su_s$ be a finite sum with $u_s \in V_s$. Then $\operatorname{dist}(u_s, E_1) \ge \operatorname{dist}(u, E_1)$ for each $s$.

Status: a result of this project. It uses no Hahn field. The research notes call parts 2 and 3 Lemmas A3.15 and A3.16. It had no check by a reader of the project who did not write it.

*Proof.* (1) Write $c' = \sum_ab_a^py^a$. Then $v^p - c' = (v - b_0)^p - \sum_{a \ne 0}b_a^py^a$. If $v \ne b_0$, the first term has the value $p\nu(v - b_0)$. By (b), some $b' \in E_1$ has $\nu(b') = \nu(v - b_0)$. So $p\nu(v - b_0)$ is the value of the term $b'^py^0$ with $a = 0$, and it differs from the value of each nonzero term with $a \ne 0$. The nonzero terms with $a \ne 0$ also have pairwise different values. So $\nu(v^p - c')$ is the least of the values of the nonzero terms, and $p\nu(v - b_0) \ge \nu(v^p - c') > p\sigma$. If $v = b_0$, then $\nu(v - b_0) = \infty$. So $b = b_0$ works.

(2) If $u \in E_1$, the claim is clear. Otherwise put $\epsilon = \sup_{e \in E_1}\nu(u - e)$, and assume that $\epsilon \le \rho$. Then $\epsilon$ is a real number. Let $e \in E_1$. Since $u^p = g + u$, we have $u^p - (c + e) = (g - c) + (u - e)$, and $c + e \in E_1$. Put $m_e = \min(\nu(g - c), \nu(u - e))$. For each $\sigma$ with $p\sigma < m_e$, part 1 gives $b \in E_1$ with $\nu(u - b) > \sigma$. So $\epsilon \ge m_e/p$ for each $e$. If $\nu(g - c) \le \nu(u - e)$ for some $e$, then $\epsilon \ge \nu(g - c)/p > \rho$. Otherwise $\epsilon \ge \nu(u - e)/p$ for each $e$, so $\epsilon \ge \epsilon/p$, and $\epsilon \ge 0 > \rho$. Both cases contradict $\epsilon \le \rho$. For the last claim, let $\rho < \operatorname{dist}(g, E_1)/p$. Then $\rho < 0$, and some $c \in E_1$ has $\nu(g - c) > p\rho$. So some $e$ has $\nu(u - e) > \rho$.

(3) Let $e \in E_1$, and write $e = \sum_se_s$ as in (c). Then $u - e = \sum_s(u_s - e_s)$ with $u_s - e_s \in V_s$. So $\nu(u_s - e_s) \ge \nu(u - e)$ for each $s$, and $e_s \in E_1$. $\square$

*Lean.* Part 1 is `artinSchreier_cut_iff` of `GradedPBasis` (#514). Part 2 is `exists_valuation_component_sub_lt_of_artinSchreier` of `T1ComponentDistance`, and part 3 is `IsValueGrading.exists_valuation_sub_lt_of_sum` (#535). For the radical base, `T2RadicalBase.exists_aeval_component_sub_lt_of_radical` (#656) combines them.

**Lemma 5.16.6 (the field of roots as a graded field).** Let $n \ge 0$, $q = p^n$, and let $K'_q$ and $z_i = x^{g_i/(n_0q)}$ be as in Lemma 5.15.11. Put $A_q = \{0, \dots, q - 1\}^m$.

1. $K'_q = K'(z) = \bigoplus_{a \in A_q}z^aK'$. The map $u \mapsto u^q$ is a bijection from $K'_q$ onto $K'$. In particular $b^{1/p^i} \in K'_q$ for each $b \in K'$ and $i \le n$.
2. Let $F_0 \supseteq K'$ be a subfield of $\Omega$ with the value group $G'$ and the residue field $k$. Then $F_0(z) = \bigoplus_{a \in A_q}z^aF_0$. Nonzero terms with different $a$ have different values. The field $F_0(z)$ has the value group $q^{-1}G'$ and the residue field $k$, and $[F_0(z) : F_0] = q^m$. The groups $V_a = z^aF_0$ form a value grading of $F_0(z)$, and each element of $K'_q$ is a sum $\sum_ae_a$ with $e_a \in K'_q \cap V_a$.
3. Let $F_1 = L(\theta)(z)$. Then $E_1 = K'_q$ and $F_1$ satisfy the hypotheses (a), (b) and (c) of Lemma 5.16.5, with the grading $V_a = z^aL(\theta)$.

Status: elementary, with the cited inputs Lemmas 5.15.10 and 5.15.11. We give the proof, and we do not claim that it is new.

*Proof.* (1) By Lemma 5.15.11, part 1, $K' \subseteq K'_q \subseteq K'(z)$, and $z_i \in K'_q$. So $K'_q = K'(z)$. Since $z_i^q = y_i \in K'$, the field $K'(z)$ is the $K'$-span of the $z^a$ with $a \in A_q$. Part 2 with $F_0 = K'$ shows that this sum is direct. The map $\Phi(u) = u^q$ is an automorphism of $\Omega$ with $\nu(\Phi(u)) = q\nu(u)$. So it maps the henselization of a subfield onto the henselization of its image. It maps $k$ onto $k$ and $x^{g'/q}$ to $x^{g'}$. So $\Phi(K'_q) = h(k(x^{G'})) = K'$.

(2) The field $F_0(z)$ is algebraic over $F_0$, and $z_i^q \in F_0$. So it is the $F_0$-span of the $z^a$ with $a \in A_q$. Let $e, e' \in F_0^\times$ with $\nu(ez^a) = \nu(e'z^b)$. The proof of Lemma 5.15.11, part 3, uses only $\nu(e), \nu(e') \in G'$, so it gives $a = b$. So nonzero terms with different $a$ have different values, the sum is direct, and $[F_0(z) : F_0] = q^m$. The values are in $\bigcup_a(G' + \sum_ia_ig_i/(n_0q)) = q^{-1}G'$, by the proof of Lemma 5.15.11, part 1. They fill this group, because $\nu(z_i) = g_i/(n_0q)$. Let $u = \sum_ae_az^a$ with $\nu(u) = 0$. The term of value $0$ has a value in $G'$, so it is the term with $a = 0$, and the other terms have positive values. So the residue of $u$ is the residue of $e_0 \in F_0$, and it is in $k$. Since $z^az^b \in z^{a + b}F_0$ when we reduce $a + b$ modulo $q$, we have $V_0V_a \subseteq V_a$. With part 1, each element of $K'_q$ is $\sum_az^ab_a$ with $b_a \in K'$, and $z^ab_a \in K'_q \cap V_a$.

(3) By Lemma 5.15.11, part 2, $(z_i)$ is a graded $p$-basis of $K'_q$. The field $L(\theta)$ contains $K'$, and it has the value group $G'$ and the residue field $k$, because $L(\theta) | L$ and $L | K'$ are immediate. Part 2 with $F_0 = L(\theta)$ and with $F_0 = K'$ shows that $F_1$ and $K'_q$ both have the value group $q^{-1}G'$, and it gives the value grading. Also $K'_q = K'(z) \subseteq F_1$. $\square$

*Lean.* `T2CaseOneIrrational.unionBase_eq_sup` (#672) for part 1, `T2DominanceAtValue.valuation_mul_prod_ne` and `T2DominanceAtValue.isValueGrading_radicalGrading_of_ne` (#641) for part 2, and `T2RadicalBase.isValueGrading_map` (#656), `T2Dominance.gradedPBasis_unionBase` and `T2DefectStep.isAlgebraicallyMaximalIn_unionBase_of_eq_one` for part 3.

**Lemma 5.16.7 (values near $\theta_0$ and the Taylor bound).**

1. Let $P \ne 0$ be a polynomial whose coefficients are algebraic over $K'$. Then $\nu(P(b)) = \nu(P(\theta_0)) < \infty$ for $b$ near $\theta_0$.
2. Let $Q \in K'_q[X]$, $e \in K'_q$, and $i \ge 1$ with $Q^{[i]} \ne 0$. Then $\beta_i(Q) + i\delta > \nu(Q(\theta_0) - e)$. So $\mu_i(Q) \ge \operatorname{dist}(Q(\theta_0), K'_q)$.
3. Let $h \in K'_q[X]$ with $M(h) = \{1\}$. Then $\nu(h(\theta_0) - h(b)) \ge \beta_1(h) + \nu(\theta_0 - b)$ for $b$ near $\theta_0$. So $\operatorname{dist}(h(\theta_0), K'_q) = \mu_1(h)$.

Status: a result of this project, with the cited input [Kap42, Theorem 3] (Theorem 4.2.6). It had no check by a reader of the project who did not write it.

*Proof.* (1) Write $P = c_P\prod_i(X - \alpha_i)$ with $c_P \ne 0$. Each $\alpha_i$ is algebraic over $K'$. We claim that $\nu(\theta_0 - \alpha) < \delta$ for each $\alpha \in \Omega$ that is algebraic over $K'$. Assume that $\nu(\theta_0 - \alpha) \ge \delta$. For $b \in K'$ we have $\nu(\theta_0 - b) < \delta$, so $\nu(\alpha - b) = \nu(\theta_0 - b)$. Choose $b_r \in K'$ such that $\gamma_r = \nu(\alpha - b_r)$ increases strictly to $\delta$. Then $(b_r)$ is a pseudo Cauchy sequence in $K'$. It has no limit in $K'$: a limit $b$ would have $\nu(\theta_0 - b) = \nu(\alpha - b) \ge \gamma_r$ for each $r$, so $\nu(\theta_0 - b) \ge \delta$. Let $Q_\alpha \in K'[X]$ be the minimal polynomial of $\alpha$. For a root $\alpha'$ of $Q_\alpha$, $\nu(b_r - \alpha')$ is $\gamma_r$ if $\gamma_r < \nu(\alpha - \alpha')$, and $\nu(\alpha - \alpha')$ if $\gamma_r > \nu(\alpha - \alpha')$. So each term $\nu(b_r - \alpha')$ is eventually increasing or constant, and the term for $\alpha' = \alpha$ increases strictly. So $\nu(Q_\alpha(b_r))$ is not eventually constant. Theorem 4.2.6 then gives a proper immediate algebraic extension of $K'$. This contradicts Lemma 5.15.10, part 2. So the claim holds, and $\epsilon_i = \nu(\theta_0 - \alpha_i) < \delta$ for each $i$. For $b \in K'$ with $\nu(\theta_0 - b) > \max_i\epsilon_i$ we get $\nu(b - \alpha_i) = \epsilon_i$, so $\nu(P(b)) = \nu(c_P) + \sum_i\epsilon_i = \nu(P(\theta_0))$. This value is finite, because $\theta_0$ is transcendental over $K'$.

(2) Put $P = Q - e$. It is not constant, so $P(\theta_0) \ne 0$. For the indices $j \ge 1$ with $Q^{[j]} \ne 0$, put $\tau_j(b) = \beta_j(Q) + j\nu(\theta_0 - b)$. Two of these functions are affine in $\nu(\theta_0 - b)$ with different slopes, so they agree at one value of $\nu(\theta_0 - b)$ at most. By part 1, for $b$ near $\theta_0$, $\nu(P(b)) = \nu(P(\theta_0))$ and the numbers $\tau_j(b)$ are pairwise different. Assume that $\beta_i(Q) + i\delta \le \nu(P(\theta_0))$, and take such a $b$. Since $\nu(\theta_0 - b) < \delta$, we get $\min_j\tau_j(b) \le \tau_i(b) < \beta_i(Q) + i\delta \le \nu(P(\theta_0))$. The Taylor formula gives $P(b) = P(\theta_0) + \sum_{j \ge 1}Q^{[j]}(\theta_0)(b - \theta_0)^j$. The terms of the sum have the pairwise different values $\tau_j(b)$, so the sum has the value $\min_j\tau_j(b) < \nu(P(\theta_0))$. So $\nu(P(b)) < \nu(P(\theta_0))$. This is false.

(3) The weights $\mu_j(h)$ with $j \ge 2$ are larger than $\mu_1(h)$, and only finitely many are finite. So for $b$ near $\theta_0$ we have $\beta_j(h) + j\nu(\theta_0 - b) > \beta_1(h) + \nu(\theta_0 - b)$ for each $j \ge 2$. The Taylor formula $h(b) - h(\theta_0) = \sum_{j \ge 1}h^{[j]}(\theta_0)(b - \theta_0)^j$ then gives the inequality. Since $h(b) \in K'_q$ and $\nu(\theta_0 - b)$ comes near $\delta$, $\operatorname{dist}(h(\theta_0), K'_q) \ge \mu_1(h)$. Part 2 with $i = 1$ gives the reverse inequality. $\square$

The proof of part 1 uses the algebraic maximality of $K'$ and Theorem 4.2.6. It uses no best approximation, so it does not need that $K'$ is defectless. The Lean route is different.

*Lean.* Part 1 for $P \in K'[X]$, in the cut form, is `T2CaseOneIrrational.unionCutValueConstant_holds`, and part 2 is `T2CaseOneIrrational.unionCutTaylorBound_holds` (#672). Both follow `T1CutTranscendental` (#653), which uses Kaplansky's lemmas on the values of a polynomial along a pseudo Cauchy sequence in the place of the factorization above. Lean gets part 1 for polynomials over $K'_q$ from the polynomial $\sum_jc_j^qX^{jq}$ over $K'$, by Lemma 5.16.6, part 1. Part 3 is `exists_valuation_sub_lt_of_isLinearlyDominant` of `T1ComponentDistance` (#535).

### The Frobenius reduction and Case 1

**Proposition 5.16.8 (the Frobenius reduction at a good centre).** There is a representative $(g_0, s_0)$ with $D = \deg g_0 \ge 1$. Choose $n \ge 1$ with $D < p^{n + 1}$, put $q = p^n$, and use $K'_q$ and $z$ of Lemma 5.16.6. Let $w \in K'$. Definition 4.3.8 and Lemma 4.3.9, with $g_0$, the centre $w$ in the place of $a_r$, $n$ in the place of $E$ and $K'_q$ in the place of $K_E^h$, give $c_w \in K'_q[X]$ and $b_{j'} \in K'_q$ with
$$F = g_0 - \wp(c_w) = d_0 + \sum_{p \nmid j'}b_{j'}(X - w)^{j'}, \qquad d_0 = g_0(w),$$
and $b_{j'}^q = G_{j'}(w)$ with $G_{j'} \in K'[X]$. We call $w$ a *good centre* if the nonzero terms $b_{j'}(\theta_0 - w)^{j'}$ have pairwise different values. Put $h = F - d_0$, $L_q = L(z)$, $F_1 = L(\theta)(z)$ and $T = \theta - s_0 - c_w(\theta_0)$. Let $w$ be a good centre.

1. Each $w$ near $\theta_0$ is a good centre. Also $\wp(T) = F(\theta_0)$, and $L_q(\theta) = F_1$ is a defect step over the henselian field $L_q$.
2. Some $b_{j'}$ is not $0$.
3. $M(h) = \{1\}$. Put $\mu' = \mu_1(h)$. Then $\operatorname{dist}(F(\theta_0), K'_q) = \mu'$.
4. $\mu' \le 0$.
5. Write $c_w = \sum_{a \in A_q}c^a$ with $c^a \in z^aK'[X]$. Put $f = g_0 - \wp(c^0)$ and $c = s_0 + c^0(\theta_0)$. Then $(f, c)$ is a representative, $f = F + \sum_{a \ne 0}\wp(c^a)$, and $\operatorname{dist}(c^a(\theta_0), K'_q) \ge \mu'/p$ for each $a \ne 0$.

Status: a result of this project, with the cited inputs of the polynomial representative in the proof of Theorem 5.15.12 (Lemmas 4.5.1, 4.2.29 and 4.2.19). The computation is the one of Corollary 4.3.11 at a centre in the base, as in the block on the irrational case in the cut form of Section 4.4. It had no check by a reader of the project who did not write it.

*Proof.* The representative $(g_0, s_0)$ with $g_0 \in K'[X]$ is the one of the proof of Theorem 5.15.12. That part of the proof does not use $\delta \in G'$. If $g_0$ were a constant, then $\wp(\theta - s_0) \in K'$, and $\theta - s_0 \notin L$. So $K'(\theta - s_0)$ would be an extension of $K'$ of degree $p$ inside $L(\theta)$, and so immediate. This contradicts Lemma 5.15.10, part 2. So $D \ge 1$. For $1 \le j \le D$ write $j = j'p^{e(j)}$ with $p \nmid j'$. Then $p^{e(j)} \le D < p^{n + 1}$, so $e(j) \le n$, and the roots $d_j^{1/p^i}$ with $i \le e(j)$ are in $K'_q$ by Lemma 5.16.6, part 1. So Definition 4.3.8 applies. Lemma 4.3.9 consists of identities of polynomials, so it holds here.

(1) If $G_{j'} \ne 0$, Lemma 5.16.7, part 1, gives $\nu(G_{j'}(w)) = \nu(G_{j'}(\theta_0))$ for $w$ near $\theta_0$. If $G_{j'} = 0$, then $b_{j'} = 0$. So for $w$ near $\theta_0$ the value $\nu(b_{j'}) = \nu(G_{j'}(\theta_0))/q$ does not depend on $w$. Two of the affine functions $\nu(b_{j'}) + j'\gamma$ agree at one value of $\gamma$ at most. So each $w$ near $\theta_0$ is a good centre. Since $\wp$ is additive and $g_0(\theta_0) = \wp(\theta - s_0)$, we get $\wp(T) = F(\theta_0)$. By Lemma 5.16.6, part 2, $[L_q : L] = q^m$ and $[F_1 : L(\theta)] = q^m$. So $[F_1 : L_q] = p$, $\theta \notin L_q$ and $F_1 = L_q(\theta)$. Both fields have the value group $q^{-1}G'$ and the residue field $k$. The field $L_q$ is algebraic over $L$, so it is henselian.

(2) Assume that each $b_{j'}$ is $0$. Then $\wp(T) = d_0 \in K' \subseteq K'_q$. Also $T \notin L_q$, because $\theta \notin L_q$ and $s_0 + c_w(\theta_0) \in L_q$. So no root of $X^p - X - d_0$ is in $K'_q$, and $K'_q(T)$ is an extension of $K'_q$ of degree $p$ inside $F_1$. By part 1 and Lemma 5.16.6, it is immediate. This contradicts Lemma 5.15.11, part 2.

(3) Put $\gamma_w = \nu(\theta_0 - w) < \delta$ and $v_{j'} = \nu(b_{j'}) + j'\gamma_w$ for $b_{j'} \ne 0$. Let $j_*$ be the index of the least $v_{j'}$. The Taylor formula at $\theta_0$ gives $h^{[j]}(\theta_0) = \sum_{j' \ge j}\binom{j'}{j}b_{j'}(\theta_0 - w)^{j' - j}$. For $j = 1$ the coefficients $\binom{j'}{1} = j'$ are nonzero in $k$, and the terms have the pairwise different values $v_{j'} - \gamma_w$. So $\beta_1(h) = v_{j_*} - \gamma_w$. For $j \ge 2$ each term has a value at least $v_{j_*} - j\gamma_w$. So $\mu_j(h) \ge v_{j_*} + j(\delta - \gamma_w) > v_{j_*} + (\delta - \gamma_w) = \mu_1(h)$. So $M(h) = \{1\}$. Since $d_0 \in K'_q$, Lemma 5.16.7, part 3, gives $\operatorname{dist}(F(\theta_0), K'_q) = \operatorname{dist}(h(\theta_0), K'_q) = \mu'$.

(4) Assume that $\mu' > 0$. By Lemma 5.16.7, part 3, there is $b \in K'$ with $\nu(F(\theta_0) - F(b)) = \nu(h(\theta_0) - h(b)) > 0$. By Lemma 4.2.19 for the henselian field $L_q$ with the residue field $k$, there is $u \in L_q$ with $\wp(u) = F(\theta_0) - F(b)$. Then $\wp(T - u) = F(b) \in K'_q$, and $T - u \notin L_q$. As in part 2, $K'_q(T - u)$ is a proper immediate algebraic extension of $K'_q$. This is false. The research notes call this argument Lemma A3.6.

(5) Since $K'_q = \bigoplus_az^aK'$, the decomposition of $c_w$ exists, coefficient by coefficient. Since $c^0 \in K'[X]$, $f \in K'[X]$ and $c \in L$. Also $f(\theta_0) = \wp(\theta - s_0) - \wp(c^0(\theta_0)) = \wp(\theta - c)$, and $f - F = \wp(c_w) - \wp(c^0) = \sum_{a \ne 0}\wp(c^a)$. By part 3 and part 4, $\operatorname{dist}(\wp(T), K'_q) = \mu' \le 0$. Lemma 5.16.5, part 2, with $E_1 = K'_q$ and $F_1$ (Lemma 5.16.6, part 3) gives $\operatorname{dist}(T, K'_q) \ge \mu'/p$. Now $T = (\theta - c) - \sum_{a \ne 0}c^a(\theta_0)$, with $\theta - c \in L(\theta) = V_0$ and $c^a(\theta_0) \in z^aL(\theta) = V_a$. Lemma 5.16.5, part 3, gives $\operatorname{dist}(c^a(\theta_0), K'_q) \ge \operatorname{dist}(T, K'_q) \ge \mu'/p$. $\square$

*Lean.* In the irrational case, `T2CaseOneIrrational.exists_isCutLinearlyDominant_of_roots` (#672), with `T1CaseOneOddDominant.exists_isCutGoodCentre_of_cut` and `T1CaseOneOddDominant.one_lt_endpointWeight_of_cut` (#644), `exists_frobeniusReduction_isCutLinearlyDominant` of `T1CutKernels` (#638), and the bound `T2CaseOneIrrational.unionRadicalComponentDistance_holds` (#672) with `forall_endpointWeight_pow_le_of_componentDistance` of `T2GoodCentreCut` (#640). In the rational case, `T2RadicalBase.exists_isFrobeniusDescent_of_radical`, `T2RadicalBase.exists_isFrobeniusDescent_of_root` and `T2RadicalBase.unionFrobeniusDescentRational_holds` (#656), with `endpointWeight_pow_le_of_artinSchreierCut` and `isLinearlyDominant_of_le` of `T1ComponentDistance` (#535). The data of the result is `T2CaseOneRational.IsFrobeniusDescent` (#636). In the rational case Lean does not take a good centre. It takes the Frobenius reduction along a pseudo Cauchy sequence of $K'$ with the limit $\theta_0$ (kernel 10). So the paper proof and the Lean proof differ in this case.

**Remark 5.16.9 (why the constant descent can fail).** A shorter route seems possible. Keep the dominant index $J = p^\ell$ of a representative, assume that $\beta_J \in pG'$ (Lemma X of Section 4.4 gives this over the monomial base), and subtract $\wp(y(X - a)^{J/p})$ with $y, a \in K'$ to raise the weight of $J$, as in the proof of Theorem 5.15.15. This descent need not stop. The warning after the block on the irrational case in the cut form of Section 4.4 gives an example with $p \ge 3$ and $G = f_0 + \wp(\pi(S - z_0)^2)$. There $M(G) = \{p\}$, and each step only replaces the centre $z_0$ by a new centre $z_1$ in the base. Since no centre in the base has the distance $\delta$ to $\theta_0$, the index $p$ stays the only index of least weight after each step. The weights of $p$ increase, but they can stay below the weight of the index $2p$. The example uses only values, and the same computation applies over $K'$. The Frobenius reduction removes all the indices divisible by $p$ at the same time: by Lemma 4.3.9 (1), $F$ has only indices prime to $p$. So Proposition 5.16.8 uses it. The research notes give the example. Lean does not use the constant descent.

**Theorem 5.16.10 (Case 1 off the values).** There is a representative $(f, c)$ with $M(f) = \{1\}$ or with $\beta_j + j\delta \ge 0$ for each $j \ge 1$. In particular `CaseOneDichotomy` holds in the following point form. There is a representative $(f, c)$ such that (I) $f^{[1]}(\theta_0) \ne 0$ and some $a \in K'$ has $\beta_j + (j - 1)\nu(\theta_0 - a) > \beta_1$ for $2 \le j \le \deg f$, or (II) for each $\epsilon > 0$ some $a \in K'$ has $\beta_j + j\nu(\theta_0 - a) > -\epsilon$ for $1 \le j \le \deg f$.

Status: a result of this project, with the cited inputs of Proposition 5.16.8 and Theorem 5.16.4. It had no check by a reader of the project who did not write it.

*Proof.* Take a good centre $w$ (Proposition 5.16.8, part 1), and let $h$, $\mu'$ and $(f, c)$ be as in Proposition 5.16.8. For $j \ge 1$, $f^{[j]} = h^{[j]} + \sum_{a \ne 0}\big(((c^a)^{[j/p]})^p - (c^a)^{[j]}\big)$, where the term $((c^a)^{[j/p]})^p$ occurs only if $p \mid j$. Let $a \ne 0$ and $i \ge 1$ with $(c^a)^{[i]} \ne 0$. Lemma 5.16.7, part 2, and Proposition 5.16.8, part 5, give $\mu_i(c^a) \ge \operatorname{dist}(c^a(\theta_0), K'_q) \ge \mu'/p$. So the term $(c^a)^{[i]}(\theta_0)$ has a weight at least $\mu'/p \ge \mu'$, and the term $((c^a)^{[j/p]}(\theta_0))^p$ has the weight $p\mu_{j/p}(c^a) \ge \mu'$. Here we use $\mu' \le 0$ (Proposition 5.16.8, part 4).

The case $\mu' = 0$. Then each term of $f^{[j]}(\theta_0)$ has a weight at least $0$, by Proposition 5.16.8, part 3, and the bounds above. So $\beta_j + j\delta \ge 0$ for each $j \ge 1$.

The case $\mu' < 0$. Then $\mu'/p > \mu'$. For $j = 1$ there is no $p$-th power term, because $p \nmid 1$. The term $h^{[1]}(\theta_0)$ has the weight $\mu'$, and the terms $(c^a)^{[1]}(\theta_0)$ have weights at least $\mu'/p > \mu'$. So $\mu_1(f) = \mu'$. For $j \ge 2$ each term has a weight at least $\mu'$, since $\mu_j(h) > \mu'$. So $\mu_j(f) \ge \mu'$ for each $j$. Assume that some $j \ge 2$ has $\mu_j(f) = \mu'$, and let $J$ be the largest such $j$. Theorem 5.16.4 applies, because $\beta_1 + \delta = \mu' < 0$. So $J$ is a power of $p$ and $\beta_J = p\nu(y)$ with $y \in K'^\times$. We use the value grading $V_a = z^aL$ of $L_q$ (Lemma 5.16.6, part 2, with $F_0 = L$), and the projection $\pi_0 \colon L_q \to L$ to the component of degree $0$. It is $L$-linear, and $\nu(\pi_0(u)) \ge \nu(u)$. We apply $\pi_0$ to the formula for $f^{[J]}(\theta_0) \in L$. The element $(c^a)^{[J]}(\theta_0)$ lies in $V_a$, so $\pi_0$ maps it to $0$ for $a \ne 0$. Put $w_a = (c^a)^{[J/p]}(\theta_0) \in V_a$. Then $w_a^p$ lies in $V_0$ if $pa \equiv 0$ modulo $q$, and in $V_{a'}$ with $a' \equiv pa \ne 0$ if not. So
$$f^{[J]}(\theta_0) = \pi_0(h^{[J]}(\theta_0)) + P, \qquad P = \sum_{a \ne 0,\ pa \equiv 0}w_a^p.$$
Here $\nu(\pi_0(h^{[J]}(\theta_0))) \ge \beta_J(h) > \mu' - J\delta = \beta_J$. So $\nu(P) = \beta_J$. If $w_a, w_b$ are nonzero with $p\nu(w_a) = p\nu(w_b)$, then $\nu(w_a) = \nu(w_b)$, and $a = b$ by the value grading. So the nonzero terms of $P$ have pairwise different values, and $\beta_J = \nu(P) = p\nu(w_{a_0})$ for some $a_0 \ne 0$. So $\nu(w_{a_0}) = \nu(y)$ with $w_{a_0} \in V_{a_0}$, $y \in V_0$ and $a_0 \ne 0$. This contradicts the value grading. So $\mu_j(f) > \mu'$ for each $j \ge 2$, and $M(f) = \{1\}$.

The point form. If $M(f) = \{1\}$, then $\beta_j + (j - 1)\delta > \beta_1$ for each $j \ge 2$ with $f^{[j]} \ne 0$, and there are finitely many such $j$. So each $a \in K'$ with $\nu(\theta_0 - a)$ near enough to $\delta$ gives (I). If $\beta_j + j\delta \ge 0$ for each $j$, then for $\epsilon > 0$ each $a \in K'$ with $\deg f \cdot (\delta - \nu(\theta_0 - a)) < \epsilon$ gives (II). $\square$

By Theorem 5.15.15 the second alternative does not occur. So there is a representative with $M(f) = \{1\}$.

*Lean.* `T2CaseOneIrrational.caseOneDichotomy_holds` (#672) is `T2CaseOneRational.caseOneDichotomy_of_unionCases` applied to `T2CaseOneIrrational.unionCaseOneIrrational_holds` (#672) and to `T2RadicalBase.unionCaseOneRational_of_tie` (#656) with `T2TameRootChange.unionTieRational_holds` (#662). In the rational case the core is kernel 11, `T2CaseOneRational.caseOne_of_isFrobeniusDescent`, with `T2CaseOneRational.isLinearlyDominant_or_le_one_of_descent` and, for the tie, `T2CaseOneRational.false_of_tie_of_negativeDescent` (#636).

**Remark 5.16.11 (the two Lean cases).** For $\delta \notin \mathbb{Q}G$ the proof above is simpler. The numbers $\beta_j(Q)$ lie in $q^{-1}G' \subseteq \mathbb{Q}G$. So two weights with different indices are different, as in (F1) of Section 4.4, and no tie occurs. For the same reason $\mu' \ne 0$, as in (F2) of Section 4.4, so $\mu' < 0$. So Theorem 5.16.4 is not needed. Lean states this case in the cut form, with `IsCutLinearlyDominant` and the tie-free cut `IsTieFreeCut`, and its kernel 11 is `isCutLinearlyDominant_of_negativeDescent_of_componentDistance` of `T2GoodCentreCut` (#640). For $\delta \in \mathbb{Q}G$ and $\delta \notin G'$ Lean uses Theorem 5.16.4, and the case $\mu' = 0$ gives the second alternative of `CaseOneDichotomy`.

**Theorem 5.16.12 (Proposition 5.4.9 over $K'$, the input B6).** In the setting of route (c) there is $c \in L$ such that $\theta - c$ is a coordinate of $L(\theta)$ over $K'$.

Status: a result of this project. It had no check by a reader of the project who did not write it.

*Proof.* Proposition 5.15.9 gives the claim from three statements. Theorem 5.15.12 gives (i), Theorem 5.16.10 gives (ii), and Theorem 5.15.15 gives (iii). $\square$

*Lean.* `T2CaseOneIrrational.defectStep_holds` (#672), which is `T2DominanceAtValue.defectStep_of_caseOne` applied to `T2CaseOneIrrational.caseOneDichotomy_holds`. It proves the statement `T2Assembly.DefectStep p r`, that is B6.

### What this section does not prove

- This section does not give a complete formal proof of Theorem 5.1.1. At commit 8b96021, B12 was reduced to `MonomialTransform`, the Lean form of Lemma 5.13.7 with a valuation as in part 2. Section 5.17 proves that statement (#675), Remark 5.17.9 gives the consequence, and Section 5.18 gives the complete formal proof for a prime $p$ (#698).
- Several Lean theorems of this section assume that $p$ is prime. A defect step makes $p$ prime, so B6 holds for each $p$. B13 in the characteristic $0$ is still open.
- Lean does not prove that the union base is defectless, and this section does not use it.
- Theorem 5.16.4 cites Lemma 4.2.27 over $K'$ and the tie values input of Theorem 5.15.12 over $K''$. That input rests on Theorem 5.7.15, part 1, over a union base. This section does not prove these inputs again.
- In the rational case the paper proof of Proposition 5.16.8 uses a good centre, and the Lean proof uses a pseudo Cauchy sequence. The proof of Lemma 5.16.7, part 1, also differs from the Lean proof. The written proofs do not use the Lean proofs, and they cover each real $\delta$. A review of this project checked them step by step. No reader has compared the two routes line by line.
- For a prime $p$ the Lean statements of Target T2 are proved in Lean as a result of this project (Section 5.18, #698). The characteristic $0$ is open, and Target T2 as a whole is not solved. No outside expert has read this section, and its results are not in a journal.

### Status

This section reports the state of the Lean project in main at commit 8b96021. The statements of this section are results of this project, with the cited inputs named in each statement. They had no check by a reader of the project who did not write them. They follow the Lean proofs, and the Lean proofs check the formal statements named in the final remark of each proof. The translation of each Lean statement into the language of this section is ours, and it had no independent check.

### Notes and references

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Theorem 3 gives the immediate algebraic extension for a pseudo Cauchy sequence of algebraic type without a limit (Theorem 4.2.6).
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Henselizations, immediate extensions and Artin-Schreier extensions.
- The formal proof: tamnd/singularity-lean, issue #580, with the pull requests #514 and #535 (graded $p$-bases and value gradings), #636 (the rational Case 1), #638, #640 and #644 (the cut form), #641 (the dominance at a value), #653 (values near the cut), #654 (the tie theorem from the tame root change), #656 (the radical base), #662 (the tame root change) and #672 (Case 1 off the values and B6).
