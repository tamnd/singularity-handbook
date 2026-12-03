# The proof of Target T5

This chapter starts the proof of Target T5, the closure of the second level, as one text for students. Let $k$ be an algebraically closed field of characteristic $p > 0$, and let $\nu$ be a valuation of rank one that is trivial on $k$. Let $x_1, \dots, x_m$ have values that are linearly independent over $\mathbb{Q}$, and put $K_0 = k(x)$. Let $t_1$ be transcendental and immediate over $K_0$, put $E = k(x, t_1)$, let $t_2$ be transcendental over $E$, and put $F = E(t_2) = k(x, t_1, t_2)$. Assume that $F$ is immediate over $E$. Then $F$ has the transcendence degree $m + 2$ over $k$, and its transcendence defect is $2$. Target T5 has two parts. Part T5-R asks for the property M of $F$ (Definition 3.45.3) when $t_2$ has a finite distance $\lambda_2$ to $E$. Part T5-HR asks that each finite immediate extension of the henselization of $F$ is again the henselization of a field $k(x, t'_1, t'_2)$.

The earlier chapters of this volume treat fields of transcendence defect one: the value group $\mathbb{Z}^{n-1}$ (Chapter 4, Target T1), the tame case of corank one (Chapter 5) and the wild case of corank one (Chapter 7, Target T3). The chapter on the complete case over the first level treats the case where the whole field lies in the closure of a field of transcendence defect one of the form $k(x, t_1)$ (Target T4, Theorem 3.57.5 and Corollary 3.57.6). Target T5 is the first target with two immediate transcendental steps on top of each other, and neither step need lie in the closure of the field below it. Chapter 3 has the main tools: the step of transcendental type (Section 3.58), the step of algebraic type (Section 3.59) and the closures of Section 3.57. This chapter puts them in one order, proves the cases that they reach, and states the cases that stay open.

### The four cells

Write $\lambda_1$ for the distance of $t_1$ to $K_0$ and $\lambda_2$ for the distance of $t_2$ to $E$. The proof of T5-R splits into four cells.

| Cell | Condition | Status in this chapter |
|---|---|---|
| 1 | $\lambda_1 = \infty$ | proved (Proposition 9.2.1), with no use of Target T4 |
| 2 | the approximation type of $t_2$ over $E$ is transcendental | proved (Theorem 9.3.3), for each $\lambda_1$ |
| 3 | the type is algebraic, and one pair of generators of $F$ over $K_0$ is good in the sense of Corollary 3.59.11 | proved in Section 3.59 (Corollary 3.59.11, Theorem 3.59.13); Section 9.5 extends it to a good pair $(u, v)$ in $F$ with $F \subseteq h(k(x, u, v))$, and to one element $v$ in $F^h$ (Theorem 9.5.10) |
| 4 | Setting S (Definition 3.59.1) with no good pair inside $F$ | open in general, and some cases are proved in Sections 9.5 and 9.7 (Theorem 9.5.22, Proposition 9.7.1, Theorem 9.7.2); it needs $m \ge 2$ |

The cells overlap. Cell 1 with $\lambda_2 < \infty$ lies in cell 2 (Exercise 1 of Section 9.3). For $m = 1$ the hypothesis $\lambda_2 < \infty$ of T5-R never holds, so T5-R is empty in this case (Theorem 9.2.4).

### What the chapter proves, and what it does not prove

The first five sections prove these results. Each one is a result of this project. The proofs in this chapter have not had an outside reading.

1. The data of Target T5 force $m \ge 1$ (Lemma 9.1.3), and $F$ is a valued function field of rank one over $k$ with the transcendence degree $m + 2$ (Lemma 9.1.2).
2. For $m = 1$ both distances are infinite, $F$ lies in the closure of $k(x_1)$, and M($F$) and local uniformization hold (Theorem 9.2.4). The proof uses only Proposition 3.45.10 and an elementary argument for $k(x_1)$. It does not use Target T4, Target T9 or Theorem 3.47.2. So T5-R in dimension 3 is not an open problem: its hypothesis is never met.
3. In cell 1, M($F$) holds (Proposition 9.2.1). The proof uses Theorem 3.47.2, part 3, and Proposition 3.45.10. Target T4 gives a second proof.
4. M($E$) holds for each value of $\lambda_1$ (Proposition 9.3.2).
5. In cell 2, M($F$) holds (Theorem 9.3.3). The proof uses Theorem 3.58.7, which Section 9.3 writes again for sequences indexed by $\mathbb{N}$ (Theorem 9.3.7).
6. M goes down from a field $B(\eta)$ to $F$ when $F \subseteq h(B(\eta))$ and $\eta$ has a finite distance to the algebraic closure of $B$ (Theorem 9.4.6). The henselization keeps the type of an element (Theorem 9.4.10), and an element of $F^h$ of transcendental type over $B$ can be replaced by one in $F$ (Proposition 9.4.14). The analogue of Theorem 9.4.10 for the algebraic type is false (Example 9.4.18).
7. In cell 4, Section 9.5 proves M($F$) in a list of cases (Theorem 9.5.22): a good pair in $F$ with $F \subseteq h(k(x, u, v))$ (Theorem 9.5.10), a family of descents from the field of condition H2 (Propositions 9.5.8 and 9.5.9), two new cases of Question 3.59.23 (Propositions 9.5.6 and 9.5.7), and an intrinsic test for the harmless form of the gap (Theorem 9.5.16). It shows that the Krasner condition (K) is used only to put a root into $F^h$ (Lemma 9.5.3), and that the relative degree $[A(E) : N(E)]$ is infinite if $h(E)$ has an infinite chain of immediate extensions (Proposition 9.5.11, which is conditional).

The chapter does not prove T5-R in cell 4 in general, and it does not prove T5-HR in any case with $\lambda_2 < \infty$. The step of algebraic type over a base with M is open in general (Section 3.59). The descent inside the henselization is open (Question 3.59.15), and so is the smallest open case of Test 2 (Question 3.59.23). The dimension 4 case of T5-R, that is $m = 2$, is open exactly in cell 4. The chapter does not prove local uniformization in characteristic $p$ in dimension 4 or more, and it does not prove the open problem $\mathrm{Res}(p, 4)$ of this volume.

In tamnd/singularity-lean the statement T5-R is the proposition `Singularity.PropertyMSecondLevel`. Its two cases are `Singularity.PropertyMSecondLevelAlgebraic` and `Singularity.PropertyMSecondLevelTranscendental`, and `Singularity.propertyMSecondLevel_iff_cases` proves that T5-R is the conjunction of the two cases. The step of transcendental type (Target T9) is the proposition `Singularity.PropertyMPseudoLimitStep`, and Target T4 is the proposition `Singularity.PropertyMCompleteFirstLevel`. These propositions are stated in Lean. The step of transcendental type has a proof there with no hypothesis, `Singularity.T9Assembly.propertyMPseudoLimitStep_holds` (tamnd/singularity-lean#717). The other propositions have no proof there. The Lean work for this chapter is tamnd/singularity-lean#678. The milestone is tamnd/singularity-handbook#724.

### The sections

| Section | Title | Content | Lean |
|---|---|---|---|
| 9.1 | The theorem and the plan | the data of Target T5, T5-R and T5-HR in exact form, the four cells, the plan | `Singularity.PropertyMSecondLevel` and its two cases |
| 9.2 | The case split and dimension three | cell 1, the discrete value group, the case $m = 1$ | `Singularity.PropertyMCompleteFirstLevel` (a second proof of cell 1) |
| 9.3 | The step of transcendental type at the second level | M($E$), cell 2, a proof of Theorem 3.58.7 for students | `Singularity.PropertyMSecondLevelTranscendental`, `Singularity.PropertyMPseudoLimitStep` |
| 9.4 | The descent by perturbation of one coordinate | the property M goes down from $B(\eta)$ to $F$ at a finite distance to $B^{ac}$ (Theorem 9.4.6), the henselization keeps the type, the dehenselization, and a counterexample for the algebraic type | none |
| 9.5 | The step of algebraic type and the exchange | the generator and (K), a root in $F^h$, descents in Test 2 and a family, SLE equivalent to SLE$_F$, the relative degrees, the gap and criterion (F), the proved part in cell 4 (Theorem 9.5.22) | none |
| 9.6 | Henselian rationality at the second level | T5-HR: which parts of the proof of Chapter 4 go through over the base $N_1$, the repair by Hasse derivatives, and the obstructions | none |
| 9.7 | The cases that stay open | the proved part of T5-R, the open questions of cell 4 and of T5-HR, and their relations | none |
| 9.8 | The topological transcendence degree and the field $F_*$ | the invariant $\tau(F)$, the theorem of two against one, the reach of criteria with one element, the descent when $\tau = 2$, the field $F_*$ and the inseparable case | none |
| 9.9 | Worked examples at the second level | Test 1 and Test 2 in full, one field for each decided cell, the field $F_*$, the test bed of Cossart and Piltant | none |
| 9.10 | The étale exchange in a completion and the reduction of cell 4 | the derivation of a completion, the étale exchange, finite extensions of a completion, M($F$) when $F$ is algebraic over one $L_u$, the class (O) and the reduction of cell 4 to it | none |
| 9.11 | The Type I case and the open class of cell 4 | the criterion for (C) on the generators, the types of Dutta, the swap symmetry of cell 4, derivations and the $p$-degree, Krasner absorption, the three open classes | none |
| 9.12 | The $p$-degree sorting of the class (O) and the obstruction to towers | discontinuity and closure, $\tau = 2$ forces the $p$-degree $p^{m+2}$, the sorting of the three open classes by $p$-degree, the obstruction to towers, a tower in a Hahn field, the next target | none |

Section 9.8 defines the topological transcendence degree $\tau(F) \in \{0, 1, 2\}$ of $F$ over $K_0$ and shows that $\tau(F) \ne 0$ in T5-R. If $\tau(F) = 2$, the criteria (C), (D) and (F) of Theorem 9.5.22 fail, but the distance hypothesis of Theorem 9.4.6 holds with no further work, so the descents of Proposition 9.5.8 apply. The part (Q-a) of Question 3.59.23 forces $\tau(F) = 1$. An explicit field $F_*$ with $m = 2$, $p = 2$ and $\tau(F_*) = 2$ satisfies M. Whether $F_*$ lies in cell 4 is open.

Section 9.9 takes explicit fields through the case split. It computes every value and every pseudo Cauchy sequence that the arguments use, and it gives one field for each of the cells 1, 2 and 3. Its field in cell 2 is not in cell 1. The field $F_*$ of Section 9.8 lies in Setting S and has M by Theorem 9.4.6, and whether it lies in cell 4 is open.

Section 9.10 puts a continuous derivation $\partial$ on the closure $L_V$ of $K_0(V)$ and proves the étale exchange: if $\partial\ell \ne 0$, then $L_V$ is finite and separable over $L_\ell$ (Theorem 9.10.3). It follows that every finite extension of $L_u$ inside $\hat F$ is again of the form $L_{V'}$, and that M($F$) holds whenever $F$ is algebraic over one $L_u$, separable or not (Theorem 9.10.9). This closes the inseparable case of the gap. The section then defines a class (O) inside cell 4 and proves that cell 4 is closed if and only if M holds on (O) (Theorem 9.10.16). Whether (O) is empty is open (Question 9.10.17).

Section 9.11 describes the class (O) more closely. Condition (C) holds if and only if $t_2$ is algebraic over $L_{t_1}$ or $t_1$ is algebraic over $L_{t_2}$ (Theorem 9.11.3), and its failure is the Type I case of Dutta at both $k(x, t_1)$ and $k(x, t_2)$ (Corollary 9.11.6). Cell 4 and (O) are symmetric in $t_1$ and $t_2$ (Theorem 9.11.10). Derivations test the $p$-degree, and a Krasner argument links the case $\tau(F) = 1$ to Question 9.7.4. Theorem 9.11.17 states what stays open as three classes, and Questions 9.11.18 to 9.11.21 ask about them. The section does not prove M on (O).

Section 9.12 sorts the class (O) by the $p$-degree of $\hat F$. A derivation $\partial_i$ that is not continuous forces $F \subseteq \operatorname{cl}(t_{3-i})$ (Proposition 9.12.1). So $\tau(F) = 2$ forces the $p$-degree $p^{m+2}$, and a smaller $p$-degree forces $\tau(F) = 1$ (Theorem 9.12.2). Every field of (O2) has the $p$-degree $p^{m+2}$, and every field of (O1-K) has a smaller one (Corollary 9.12.3). The section then shows that $t_1 \in \hat F^p$ forces $K_0^p(t_1)/K_0^p$ to be immediate, and that a tower of additive equations cannot lie in $\hat F$ except in a degenerate case (Theorem 9.12.7). A tower in a field of Hahn series shows the obstruction at work: the field it gives is not immediate over $K_0$ (Example 9.12.8). Question 9.12.10 states the next target, a field of (O) with $t_1 \in \hat F^p(x, t_2) \setminus \hat F^p$. The section does not prove M on (O).
