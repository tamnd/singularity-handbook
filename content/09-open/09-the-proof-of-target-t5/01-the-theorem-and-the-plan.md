---
title: The theorem and the plan
nodes: []
sources: [KK09, Kap42, Kuh10, Kuh-book, CP19, CJS20]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The theorem and the plan

This section states Target T5 in exact form and explains the plan of the chapter. We fix the data of the target (Definition 9.1.1) and prove the first facts about them: the field $F$ is a valued function field of rank one with the transcendence degree $m + 2$ and the transcendence defect $2$ (Lemma 9.1.2), and the data force $m \ge 1$ (Lemma 9.1.3). Then we state the two parts T5-R and T5-HR (Definitions 9.1.4 and 9.1.5) and compare T5-R with its form in Lean (Remark 9.1.7). We split T5-R into four cells by the distance of $t_1$ to $K_0$ and by the approximation type of $t_2$ over $E$. Two examples fix the ideas: Test 2 of Section 3.58 is a case with $m = 2$ and two finite distances (Example 9.1.8), and a field of Laurent series gives a case with $m = 1$ (Example 9.1.9).

### Setting and notation

In this chapter $k$ is an algebraically closed field of characteristic $p > 0$. Valuations are trivial on $k$, and their values are real numbers. We write $\nu(0) = \infty$. We use the notions of Section 3.45: valued function field (Definition 3.45.1), state, monomial and later state (Definition 3.45.2), the property M (Definition 3.45.3) and dense subfield (Definition 3.45.4). We use the rules (U), (C) and (D) of Section 3.45. An extension of valued fields is *immediate* if it keeps the value group and the residue field. For a subfield $L$ of a valued field and an element $t$ we write $\nu(t - L) = \{\nu(t - c) : c \in L\}$, and we call $\operatorname{dist}(t, L) = \sup \nu(t - L) \in \mathbb{R} \cup \{\infty\}$ the *distance* of $t$ to $L$. Sections 9.6 and 9.7 use the same notation. Pseudo Cauchy sequences, their limits, Hasse derivatives and approximation types are those of Definitions 3.58.1 and 3.58.2.

Let $(\Omega, \nu)$ be a complete valued field with real values. For a subfield $A \subseteq \Omega$ we write $\bar A$ for the closure of $A$ in $\Omega$ and $h(A)$ for the henselization of $A$ inside $\Omega$, as in Section 3.57. We use Lemma 3.57.1 many times: $\bar A$ is a complete henselian subfield of $\Omega$, so $h(A) \subseteq \bar A$, and $A \subseteq B \subseteq \bar A$ gives $\bar B = \bar A$. An element $y \in \Omega$ lies in $\bar A$ if and only if its distance to $A$ is $\infty$. If $A \subseteq B \subseteq \bar A$, then $A$ is dense in $B$ in the sense of Definition 3.45.4.

### The data

**Definition 9.1.1 (the data of Target T5).** The *data of Target T5* are the following.

1. $F$ is a field that contains $k$, with a valuation $\nu$ of rank one that is trivial on $k$.
2. $m \ge 0$, and $x = (x_1, \dots, x_m) \in F^m$ has values $\nu(x_1), \dots, \nu(x_m)$ that are linearly independent over $\mathbb{Q}$. We put $K_0 = k(x)$ and $\Gamma = \bigoplus_i \mathbb{Z}\nu(x_i)$.
3. $t_1 \in F$ is transcendental over $K_0$, and $E = K_0(t_1)$ is immediate over $K_0$.
4. $t_2 \in F$ is transcendental over $E$, $F = E(t_2) = k(x, t_1, t_2)$, and $F$ is immediate over $E$.

We put $\lambda_1 = \sup \nu(t_1 - K_0)$ and $\lambda_2 = \sup \nu(t_2 - E)$, in $\mathbb{R} \cup \{\infty\}$. We put $\Omega = \hat F$, the completion of $F$, and we take closures and henselizations in $\hat F$. We put $N_1 = h(E)$ and $N_2 = h(F)$.

Status: a definition of this project. It writes the data of issue #416 with all hypotheses.

Lean: `Singularity.T5Data` (tamnd/singularity-lean#966). The Lean form takes the field inside an algebraically closed field $\Omega$ with a valuation ring $W$. It states rank one as a real weight on the value group (`Singularity.T5Data.IsRealValued`), and it asks that some element of $F$ has a nonzero value. The distances $\lambda_1, \lambda_2$ and the fields $\hat F$, $N_1$ and $N_2$ are not part of the structure.

The integer $m$ may be $0$ in the definition. Lemma 9.1.3 shows that this case does not occur. We allow it because the Lean form of the target allows it (Remark 9.1.7).

**Lemma 9.1.2 (the field $F$).** Assume the data of Target T5 with $m \ge 1$.

1. The elements $x_1, \dots, x_m$ are algebraically independent over $k$. The restriction of $\nu$ to $K_0$ is the monomial valuation: the value of a nonzero polynomial $\sum_a c_ax^a$ is the least value $\sum_i a_i\nu(x_i)$ of a term with $c_a \ne 0$. The value group of $K_0$ is $\Gamma$, and its residue field is $k$.
2. $F$ is immediate over $K_0$. So $\nu(F^\times) = \Gamma$, which is free of rank $m$, and the residue field of $F$ is $k$.
3. $(F, \nu)$ is a valued function field over $k$ of rank one with $\operatorname{trdeg}_kF = m + 2$. Its transcendence defect $\operatorname{trdeg}_kF - \operatorname{rr}\Gamma - \operatorname{trdeg}_k\kappa_F$ is $2$.
4. Each field $L$ with $K_0 \subseteq L \subseteq F$ is immediate over $K_0$, and $(L, \nu)$ is a valued function field over $k$ of rank one.

Status: a result of this project; the proof in this section has not had an outside reading. Part 1 is the argument of Lemma 3.46.2. The rest is elementary.

Lean: parts 1 and 2 are in tamnd/singularity-lean#966. Part 1 is `Singularity.T5Data.algebraicIndependent`, `Singularity.T5Data.eq_of_valuation_eq`, `Singularity.T5Data.exists_valuation_aeval_eq` and `Singularity.T5Data.exists_valuation_eq_of_mem_baseField`. Part 2 is `Singularity.T5Data.isImmediateOver_secondField`, `Singularity.T5Data.existsUnique_valuation_eq_of_isImmediateOver`, `Singularity.T5Data.valueEquiv` and `Singularity.T5Data.rationalRank_eq`. The Lean form also proves that $F^h$ is immediate over $K_0$ (`Singularity.T5Data.isImmediateOver_henselization`). Parts 3 and 4 are not in Lean.

*Proof.* (1) Let $a \ne b$ in $\mathbb{Z}^m$. Then $\sum_i(a_i - b_i)\nu(x_i) \ne 0$, because the values are linearly independent over $\mathbb{Q}$. So distinct monomials $x^a$ have distinct values. Let $P = \sum_a c_ax^a$ be a polynomial with finitely many nonzero coefficients $c_a \in k$. The terms with $c_a \ne 0$ have pairwise distinct values, because $\nu(c_a) = 0$. By the strict triangle inequality, $\nu(P)$ is the least of these values. It is finite if $P \ne 0$, so $P(x) \ne 0$. This proves the algebraic independence and the formula. The value group of $K_0$ is generated by the values of the monomials, so it is $\Gamma$. Let $P/Q \in K_0$ have the value $0$. Let $c\,x^a$ and $d\,x^b$ be the terms of least value of $P$ and $Q$. Then $a = b$, because $\nu(P) = \nu(Q)$, and $P/Q - c/d = (dP - cQ)/(dQ)$. The term $x^a$ cancels in $dP - cQ$, so $\nu(dP - cQ) > \nu(x^a) = \nu(dQ)$. So the residue of $P/Q$ is $c/d \in k$, and the residue field of $K_0$ is $k$.

(2) The extensions $E/K_0$ and $F/E$ are immediate. So $\nu(F^\times) = \nu(E^\times) = \nu(K_0^\times) = \Gamma$, and the residue fields agree in the same way. The group $\Gamma$ is free of rank $m$, with the basis $\nu(x_1), \dots, \nu(x_m)$.

(3) The field $F$ is generated over $k$ by the $m + 2$ elements $x, t_1, t_2$, and $\nu$ is trivial on $k$. So $(F, \nu)$ is a valued function field. Its value group $\Gamma$ is not $0$, because $m \ge 1$ and $\nu(x_1) \ne 0$, and it is a subgroup of $\mathbb{R}$, so it is archimedean. So $F$ has rank one. The elements $x$ are algebraically independent by part 1, $t_1$ is transcendental over $K_0$ and $t_2$ is transcendental over $E$. So $\operatorname{trdeg}_kF = m + 2$. The rational rank of $\Gamma$ is $m$, and the residue field $k$ has the transcendence degree $0$ over $k$. So the defect is $m + 2 - m - 0 = 2$.

(4) The value group of $L$ lies between $\Gamma$ and $\Gamma$, and its residue field lies between $k$ and $k$. By Definition 3.45.1, part 3, $(L, \nu)$ is a valued function field over $k$. Its value group is $\Gamma \ne 0$, so it has rank one. $\square$

**Lemma 9.1.3 (the case $m = 0$ does not occur).** In the data of Target T5 we have $m \ge 1$.

Status: a result of this project; the proof in this section has not had an outside reading. It is elementary.

Lean: `Singularity.T5Data.pos` (tamnd/singularity-lean#966).

*Proof.* Let $m = 0$. Then $K_0 = k$, and $\nu$ is trivial on $K_0$, so the value group of $K_0$ is $0$. The extensions $E/K_0$ and $F/E$ are immediate, so the value group of $F$ is $0$. Then $\nu$ is trivial on $F$, and it does not have rank one. This contradicts part 1 of Definition 9.1.1. $\square$

From now on we assume $m \ge 1$ without comment.

### The two parts of Target T5

Issue #416 states Target T5, the closure of the second level, in two parts. The words of the issue are: "M holds for the rational field $k(x, t_1, t_2)$ when $t_2$ is immediate over $k(x, t_1)$ with a finite distance", and "each finite immediate extension of $k(x, t_1, t_2)^h$ is of the form $k(x, t'_1, t'_2)^h$". We write both parts with all hypotheses.

**Definition 9.1.4 (Target T5-R).** *Target T5-R* is the statement: for all data of Target T5 with $\lambda_2 < \infty$, the property M($F$) holds.

Status: a target of this project. It is open: this chapter proves it in cells 1 and 2, Section 3.59 proves it in cell 3, Section 9.7 proves some cases of cell 4, and the rest of cell 4 is open (see below).

Lean: `Singularity.PropertyMSecondLevel` (statement only; it has no proof in Lean). The Lean statement quantifies over the prime $p$, the field $F$, the valuation ring $V$ of Krull dimension $1$ and the data `IsRationalSecondLevel`. Remark 9.1.7 compares it with this definition.

The value $\lambda_1$ is not restricted in T5-R. It can be $\infty$, that is, $t_1$ can lie in the closure of $K_0$. The hypothesis $\lambda_2 < \infty$ excludes the case where $t_2$ lies in the closure of $E$. In that case $F \subseteq \bar E$, and M($F$) follows from M($E$) (Proposition 9.3.2) and Proposition 3.45.10. It also follows from Target T4 with $t_1$ as the first level (Corollary 3.57.6). So the hypothesis $\lambda_2 < \infty$ only removes a case that is already known.

**Definition 9.1.5 (Target T5-HR).** Let the data of Target T5 be given, and let $\tilde\Omega$ be an algebraic closure of $\hat F$, with the unique extension of $\nu$. *Target T5-HR* is the statement: for each field $L$ with $N_2 \subseteq L \subseteq \tilde\Omega$, $[L : N_2] < \infty$ and $L/N_2$ immediate, there are $t'_1, t'_2 \in L$ such that $L$ is the henselization of $k(x, t'_1, t'_2)$ inside $L$.

Status: a target of this project. It is open in general. Section 3.60 proves a statement of this kind for a subfamily (Proposition 3.60.27).

This statement is not in Lean.

The field $\hat F$ is complete of rank one, so it is henselian, and $\nu$ has exactly one extension to $\tilde\Omega$. A finite extension $L$ of the henselian field $N_2$ is henselian, so the henselization of a subfield inside $L$ makes sense, and it is unique by fact (a) of Section 3.45. Target T5-HR keeps the elements $x$. A weaker form lets $x$ change too. The elements $t'_1$ and $t'_2$ lie in $L$, and they need not lie in a finite extension of $F$ chosen in advance. So T5-HR does not give M for the fields between $F$ and $L$ by itself. Lemma 9.6.5 comes back to this: M of the new field $k(x, t'_1, t'_2)$ does not give M($F$).

**Remark 9.1.6 (dimensions 3 and 4).** The field $F$ has the transcendence degree $m + 2$.

1. Let $m = 1$, so $\operatorname{trdeg}_kF = 3$. Then $\Gamma \cong \mathbb{Z}$ is discrete, and both distances are infinite (Theorem 9.2.4). So the hypothesis $\lambda_2 < \infty$ of T5-R is never met, and T5-R in dimension 3 has no content. M($F$) holds all the same, by an elementary argument (Theorem 9.2.4).
2. Let $m = 2$, so $\operatorname{trdeg}_kF = 4$. Then $\Gamma \cong \mathbb{Z}^2$ is dense in $\mathbb{R}$. Both distances can be finite (Example 9.1.8), and Setting S of Definition 3.59.1 occurs (Example 3.59.18). The open cell 4 of T5-R lives here, and Question 3.59.23 is a case of it with $p = 2$.

Status: a result of this project; the proof in this section has not had an outside reading. Part 1 is proved in Section 9.2. Part 2 collects Example 9.1.8 and Example 3.59.18.

This statement is not in Lean.

**Remark 9.1.7 (the form in Lean).** The file `Singularity/Valuation/TranscendenceDefectTwo.lean` of tamnd/singularity-lean states T5-R as the proposition `Singularity.PropertyMSecondLevel`. Its data `IsRationalSecondLevel` say: the values of $x$ are independent (`IsValueIndependent`), $k(x, t_1)$ is immediate over $k(x)$, $t_1$ is transcendental over $k(x)$, the whole field is immediate over $k(x, t_1)$, $t_2$ is transcendental over $k(x, t_1)$, the distance of $t_2$ to $k(x, t_1)$ is finite (`HasFiniteDistance`), and $k(x, t_1, t_2)$ is the whole field. Rank one is the condition that the valuation ring has Krull dimension $1$. We compare this with Definition 9.1.4.

1. The Lean statement has no hypothesis that $F$ is finitely generated over $k$. None is needed, because $F = k(x, t_1, t_2)$. Lemma 9.1.2, part 3, is the bridge (B1 in the plan of the target).
2. The Lean statement has no hypothesis $0 < m$. For $m = 0$ the data contradict rank one (Lemma 9.1.3, the bridge B3).
3. For $m = 1$ the data contradict `HasFiniteDistance` (Theorem 9.2.4, part 1). This is stronger than the bridge B4 of the plan, which only excludes the algebraic type for $m = 1$.
4. `HasFiniteDistance` asks for $y \ne 0$ with $\nu(t_2 - c) \le \nu(y)$ for each $c \in E$. This is the condition $\lambda_2 < \infty$, because the value group is a nonzero subgroup of $\mathbb{R}$, so it is not bounded above (Exercise 4).
5. The two cases of T5-R are `Singularity.PropertyMSecondLevelAlgebraic` and `Singularity.PropertyMSecondLevelTranscendental`. The first one adds the hypothesis `IsAlgebraicApproximationType`, which is the algebraic type of Definition 3.58.2. The second one adds its negation. In the data of Target T5 the set $\nu(t_2 - E)$ has no largest element (Lemma 9.2.2), so the negation is the transcendental type of Definition 3.58.2. The theorem `Singularity.propertyMSecondLevel_iff_cases` proves that T5-R is the conjunction of the two cases.
6. Lemma 9.3.1 (the bridge B2) turns the transcendental type into a pseudo Cauchy sequence indexed by $\mathbb{N}$, which is the form of `Singularity.PropertyMPseudoLimitStep`.

Status: a comparison of two statements. The comparison is ours; it has not had an outside reading.

Lean: `Singularity.PropertyMSecondLevel` and `Singularity.PropertyMSecondLevelAlgebraic` are stated, with no proof. `Singularity.PropertyMSecondLevelTranscendental` is proved for each $p$ by `Singularity.T5Transcendental.propertyMSecondLevelTranscendental_holds` (tamnd/singularity-lean#678, Theorem 9.3.3 and Corollary 3.59.11). `Singularity.propertyMSecondLevel_iff_cases` is proved. So in Lean, T5-R is equivalent to its case of algebraic type. The case of algebraic type follows in Lean from one statement, the second level exchange `Singularity.T5Assembly.SecondLevelExchange` (SLE, box G8): `Singularity.T5Descent.propertyMSecondLevelAlgebraic_of_secondLevelExchange` and `Singularity.T5Descent.propertyMSecondLevel_of_secondLevelExchange` derive the case of algebraic type and T5-R from SLE alone (tamnd/singularity-lean#823, Corollary 9.5.26). The other hypotheses of this derivation, box C1 (Lemma 9.2.8, tamnd/singularity-lean#819) and Corollaries P' and P'' of the plan (Corollaries 9.4.21 and 9.4.22), are proved. Box G7, the weak form `Singularity.T5Assembly.SecondLevelExchangeOneStep` of SLE for the class where the first exchange of a root stops, is proved with no hypothesis (`Singularity.T5OneStep.secondLevelExchangeOneStep_holds`, tamnd/singularity-lean#865, Theorem 9.5.28), with Krasner's lemma over a henselian field as box G3 (Lemma 9.5.27). The Krasner steps G1 to G6 below SLE are proved too (tamnd/singularity-lean#886, #898 and #921). Box G4 is Theorem 3.59.14, part 4, the property M of $k(x, \eta)$ in the main case of Setting S (`Singularity.T5SettingSMain.hasPropertyM_adjoin_root_secondLevel`). So of the boxes G1 to G8 only box G8, SLE itself, is not proved. SLE is false: Section 9.79 refutes it on paper at the field $F_{ex}$ of Theorem 9.71.8 (Corollary 9.79.6), and Lean refutes it under one named hypothesis, `Singularity.T5ExchangeFailure.HenselizationRelAlgClosed`, which is Theorem 9.4.10, part A4 (`Singularity.T5Unconditional.ExchangeFailure.not_secondLevelExchange`). So this route does not prove T5-R, and T5-R is not proved in Lean. The bridges B1 to B4 are not in Lean.

### Why two steps are harder than one

Chapters 4 to 7 treat fields of transcendence defect one. There one immediate transcendental element $t$ sits over a field $K_0$ with a good monomial structure, and Theorem 3.47.2 gives M($K_0(t)$) in all cases. The proof of Theorem 3.47.2 uses the explicit structure of $K_0$: the monomials in $x$ and the key polynomials over $K_0$.

In Target T5 the second element $t_2$ sits over the field $E = K_0(t_1)$. This field has M (Proposition 9.3.2), but it has no monomial structure of the same kind, because $t_1$ is not a monomial. So the tools of Theorem 3.47.2 do not apply over $E$. What remains is the property M of $E$ itself, and the question is whether M goes up from $E$ to $E(t_2)$. Section 3.58 answers this question when $t_2$ has a transcendental approximation type over $E$: then M goes up (Theorem 3.58.7). Section 3.59 shows that the answer is not known in general when the type is algebraic. Test 2 (Proposition 3.58.12) shows that the algebraic type occurs even when $t_2$ has a transcendental type over the smaller field $K_0$. So the order of the two steps matters, and the problem is real.

### The four cells

The proof of T5-R splits by two questions. Is $\lambda_1$ infinite? What is the approximation type of $t_2$ over $E$? The set $\nu(t_2 - E)$ has no largest element (Lemma 9.2.2), so the type is either transcendental or algebraic in the sense of Definition 3.58.2.

| Cell | Condition | Status | Where |
|---|---|---|---|
| 1 | $\lambda_1 = \infty$ | proved, with no use of Target T4 | Proposition 9.2.1 |
| 2 | the type of $t_2$ over $E$ is transcendental | proved, for each $\lambda_1$ | Theorem 9.3.3 |
| 3 | the type is algebraic, and $F = k(x, u, v)$ for a good pair $(u, v)$ in $F$ | proved | Corollary 3.59.11, Theorem 3.59.13 |
| 4 | Setting S with no good pair $(u, v)$ in $F$ with $F = k(x, u, v)$ | open in general; some cases are proved | Proposition 9.7.1, Theorem 9.7.2 |

A pair $(u, v)$ of elements of $F$ is *good* if $v$ is transcendental over $k(x, u)$, and $v$ lies in the closure of $k(x, u)$ or is a limit of a pseudo Cauchy sequence in $k(x, u)$ of transcendental type. Section 9.7 uses the same word for elements of $h(F)$, and it says "dense or of transcendental type over $k(x, u)$". The two forms agree. The set $\nu(v - k(x, u))$ has no largest element by Lemma 9.2.2, part 1, because $k(x, u)(v)$ is immediate over $k(x, u)$ (Lemma 9.1.2, part 4). So Lemma 3.58.4, parts 1 and 2, turns a pseudo Cauchy sequence of transcendental type with the limit $v$ into the transcendental approximation type of $v$, and back. A dense element also has the transcendental approximation type (Proposition 9.2.3), but Section 9.7 lists it as a separate case. If $F = k(x, u, v)$ for a good pair $(u, v)$, then Corollary 3.59.11 gives M($F$), because $x, u, v$ are then algebraically independent (Lemma 9.1.2, part 3). The pair $(t_1, t_2)$ is good exactly in cell 2, by Lemma 3.58.4, part 1, Proposition 9.2.3 and Lemma 9.3.1. The pair $(t_2, t_1)$ is good in cell 1 (proof of Proposition 9.2.1). Cell 3 asks for some other good pair. Theorem 3.59.13 (condition H1) gives one in a family of cases.

In cell 4, "no good pair" means: no good pair $(u, v)$ in $F$ with $F = k(x, u, v)$. Cell 3 asks for such a pair, so each field with the algebraic type lies in cell 3 or in cell 4, and in exactly one of them (Proposition 9.20.5, part 4). Whether $F$ lies in cell 4 depends only on $(k, x, F)$, and not on the choice of $t_1$ and $t_2$ (Proposition 9.20.6).

Cells 3 and 4 have the algebraic type, and then the data are in Setting S of Definition 3.59.1, in its main case. Indeed, choose $c_n \in E$ such that $\nu(t_2 - c_n)$ is strictly increasing and tends to $\lambda_2$, as in the proof of Lemma 9.3.1, part 2. As in the proof of Lemma 9.3.1, part 3, $(c_n)$ is a pseudo Cauchy sequence with the limit $t_2$, and its values are cofinal in $\nu(t_2 - E)$. It has no limit in $E$: a limit $b \in E$ would have $\nu(t_2 - b) \ge \nu(t_2 - c_n)$ for each $n$, so $\nu(t_2 - b) \ge \lambda_2$, but the supremum $\lambda_2$ is not attained. It is of algebraic type, because a sequence of transcendental type would make the approximation type of $t_2$ transcendental (Lemma 3.58.4, part 1). M($E$) holds by Proposition 9.3.2.

The cells overlap. Cell 1 with $\lambda_2 < \infty$ lies in cell 2 (Exercise 1 of Section 9.3). For $m = 1$ only cell 1 occurs, and the hypothesis $\lambda_2 < \infty$ of T5-R fails. Cell 4 needs $m \ge 2$ and $\lambda_1 < \infty$.

### Two examples

**Example 9.1.8 (Test 2 as data of Target T5).** Let $p = 2$, and keep the data of Test 2 in Section 3.58: $k = \overline{\mathbb{F}}_2$, $H = k((u^{\Gamma_0}))$ with $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $K_0 = k(u_1, u_2)$ with $\nu(u_1) = 1$ and $\nu(u_2) = \sqrt2$, $w = \sum_n\tau_n$, $\vartheta = u_1^{-2}w$, $t_1 = \vartheta^2 + \vartheta$, $E = K_0(t_1)$, $z \in H$ transcendental over $K_0(\vartheta)$ with $\nu(z) > 0$, and $t_2 = \vartheta + z$. Put $x = (u_1, u_2)$ and $F = E(t_2)$, with the valuation of $H$. Then:

1. These are data of Target T5 with $m = 2$.
2. $\lambda_1 = -2$ and $\lambda_2 = -1$.
3. The approximation type of $t_2$ over $E$ is algebraic. So the field $F$ is not in cell 1 and not in cell 2.

Status: a result of this project; the proof in this section has not had an outside reading. It rests on Propositions 3.58.9 and 3.58.12, with their cited input.

This statement is not in Lean.

*Proof.* (1) The values $1$ and $\sqrt2$ are linearly independent over $\mathbb{Q}$. Each field between $K_0$ and $H$ is immediate over $K_0$, because $H$ has the value group $\Gamma_0$ and the residue field $k$. So $E/K_0$ and $F/E$ are immediate. The element $\vartheta$ is transcendental over $K_0$ (Proposition 3.58.9, part 3), so $t_1$ is transcendental over $K_0$. The element $t_2$ is transcendental over $E$ by Proposition 3.58.12, part 2. The valuation of $H$ has rank one.

(2) By Proposition 3.58.12, part 1, $t_1$ is a limit of the pseudo Cauchy sequence $(d_N) = (c_N'^2 + c'_N)$ in $K_0$ of transcendental type, and its proof gives $\nu(t_1 - d_N) = 2(s_{N+1} - 2)$. By Lemma 3.58.4, part 1, these values are cofinal in $\nu(t_1 - K_0)$. They tend to $-2$, so $\lambda_1 = -2$. By the proof of Proposition 3.58.12, part 4, $\nu(t_2 - c) = \nu(\vartheta - c) < -1$ for each $c \in E$. By part 2 of that proposition, $\nu(t_2 - c'_N) = s_{N+1} - 2$, which tends to $-1$. So $\lambda_2 = -1$.

(3) This is Proposition 3.58.12, part 4. The value $\nu(g(c)) = 2\nu(t_2 - c)$ of $g = X^2 + X + t_1$ is not fixed on any ball. $\square$

Whether this field lies in cell 3 depends on $z$. Example 9.3.9 lists the cases that are known.

**Example 9.1.9 (data with $m = 1$).** Let $p = 3$, $k = \overline{\mathbb{F}}_3$ and $H = k((x_1))$, the field of formal Laurent series with the $x_1$-adic valuation, $\nu(x_1) = 1$. Put $K_0 = k(x_1)$. The field $K_0$ is countable, so the algebraic closure of $K_0(t)$ in $H$ is countable for each $t \in H$. The set $x_1 + x_1^2k[[x_1]]$ is uncountable. So we can choose $t_1 \in x_1 + x_1^2k[[x_1]]$ transcendental over $K_0$, and then $t_2 \in x_1 + x_1^2k[[x_1]]$ transcendental over $K_0(t_1)$. Put $E = K_0(t_1)$ and $F = E(t_2)$, with the valuation of $H$. These are data of Target T5 with $m = 1$, and $\nu(t_1) = \nu(t_2) = 1$.

Status: a result of this project; the proof in this section has not had an outside reading. It is elementary.

This statement is not in Lean.

Each field between $K_0$ and $H$ has the value group $\mathbb{Z}$ and the residue field $k$, so it is immediate over $K_0$. This gives the immediate extensions. The distances are infinite, because $K_0$ is dense in $H$: the truncations of a Laurent series lie in $k[x_1, x_1^{-1}]$. Example 9.2.6 computes one polynomial for these data.

### The plan of the chapter

Section 9.2 treats cell 1 and the case $m = 1$. The key fact for cell 1 is that $\lambda_1 = \infty$ makes $K_0(t_2)$ dense in $F$. Then $F$ is a dense extension of a field in Setting RF, and Proposition 3.45.10 applies. Target T4 gives a second proof. For $m = 1$ a discrete value group forces both distances to be $\infty$.

Section 9.3 treats cell 2. It proves M($E$) for each $\lambda_1$, by Theorem 3.47.2 in case (b). Then Theorem 3.58.7 gives M($F$). The section writes the proof of Theorem 3.58.7 again for sequences indexed by $\mathbb{N}$, in the form that the Lean statement uses.

Section 9.4 treats a descent by perturbation of one coordinate, which answers Question 3.59.15 when the perturbed element has a finite distance to the algebraic closure of the base (Theorem 9.4.6). Section 9.5 extends cell 3 (Theorem 9.5.10), studies the exchange of a root and the relative degrees, and proves M($F$) in a list of cases of cell 4 (Theorem 9.5.22) and in the class where the first exchange of a root stops (Corollary 9.5.29). Section 9.6 studies T5-HR: it shows which parts of the proof of Chapter 4 go through over the base $N_1$, and where each part stops. Section 9.7 collects what the chapter proves on cell 4 (Proposition 9.7.1 and Theorem 9.7.2), and it states the open parts as questions.

### Exercises

1. Show that $F/K_0$ is immediate if and only if $E/K_0$ and $F/E$ are immediate. Hint: the value groups and the residue fields form chains $\nu(K_0^\times) \subseteq \nu(E^\times) \subseteq \nu(F^\times)$ and $k \subseteq \kappa_E \subseteq \kappa_F$.
2. Show that $F$ is not an Abhyankar field, that is, that the inequality of Abhyankar $\operatorname{rr}\Gamma + \operatorname{trdeg}_k\kappa_F \le \operatorname{trdeg}_kF$ is strict. Show that each subfield $k(x, y)$ of $F$ with $y \notin K_0$ has the transcendence defect $1$. Hint: Lemma 9.1.2, parts 2 and 4, and the fact that $K_0$ is algebraically closed in the rational function field $F = K_0(t_1, t_2)$.
3. In Example 9.1.8, compute $\nu(t_1 - d_N)$ for $N = 1, 2, 3$ as numbers. Hint: $2(s_{N+1} - 2) = -2 - 2\lambda^{N+1}$ with $\lambda = \sqrt2 - 1$; the values are about $-2.3431$, $-2.1421$ and $-2.0589$.
4. In the data of Target T5, show that $\lambda_2 < \infty$ holds if and only if there is $y \in F^\times$ with $\nu(t_2 - c) \le \nu(y)$ for each $c \in E$. This is the condition `HasFiniteDistance` of the Lean statement. Hint: the value group $\Gamma$ is not bounded above.
5. Let $L$ be a finite extension of $N_2$ inside $\tilde\Omega$. Show that $L$ is henselian, and that $\nu$ has exactly one extension from $N_2$ to $L$. Hint: $N_2$ is henselian, because it is a henselization; then use fact (b) of Section 3.45.

### What this section does not prove

- It does not prove Target T5-R or Target T5-HR in any case. Sections 9.2 and 9.3 prove T5-R in cells 1 and 2.
- It does not prove that cell 4 is not empty. Section 9.79 proves it: the field $F_{ex}$ of Section 9.71 lies in cell 4 (Corollary 9.79.3).
- It does not prove the claims on Test 2 again. It uses Propositions 3.58.9 and 3.58.12.
- It does not prove local uniformization in characteristic $p$ in dimension 4 or more, and it does not prove $\mathrm{Res}(p, 4)$.

### Status

- Definition 9.1.1 and Definitions 9.1.4 and 9.1.5 are definitions of this project. Targets T5-R and T5-HR are open.
- Lemmas 9.1.2 and 9.1.3, Remark 9.1.6 and Examples 9.1.8 and 9.1.9 are results of this project. Their proofs in this section have not had an outside reading.
- Remark 9.1.7 is a comparison with the Lean statements on `main` of tamnd/singularity-lean. In Lean, T5-R and its case of algebraic type are stated and not proved, its case of transcendental type is proved (`Singularity.T5Transcendental.propertyMSecondLevelTranscendental_holds`, tamnd/singularity-lean#678), and the case split `Singularity.propertyMSecondLevel_iff_cases` is proved. T5-R follows in Lean from the second level exchange alone (`Singularity.T5Descent.propertyMSecondLevel_of_secondLevelExchange`, tamnd/singularity-lean#823), and the second level exchange is false (Corollary 9.79.6). Its weak form for the class where the first exchange stops (box G7) is proved (`Singularity.T5OneStep.secondLevelExchangeOneStep_holds`, tamnd/singularity-lean#865), and so are the Krasner steps G1 to G6, with box G4 as `Singularity.T5SettingSMain.hasPropertyM_adjoin_root_secondLevel` (tamnd/singularity-lean#921). Only box G8, the second level exchange itself, is not proved, and it is false.
- No outside expert has read this section.

### Notes and references

Target T5 is the second level of a tower of immediate transcendental steps over a field with a monomial valuation. The first level is the case of transcendence defect one, which Chapters 4 to 7 treat. Knaf and Kuhlmann prove local uniformization in a finite extension of the function field [KK09], and their methods treat steps of transcendence defect one. The approximation types go back to Kaplansky [Kap42]. We use them in the form of Kuhlmann and Vlahu (F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014)). The test bed of issue #416 is the threefolds of Cossart and Piltant [CP19] with rational rank 1 and transcendence defect 2, that is, the case $m = 1$. In transcendence degree 3 the property M holds by Theorem 3.48.7, which rests on [CP19] and [CJS20], and Section 9.2 gives an elementary proof in the case of Target T5.

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: the notion of a transcendence defect and the context of Target T5. Not used in the proofs.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: approximation types, through Section 3.58.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: through Proposition 3.58.9, in Example 9.1.8.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, henselizations and immediate extensions.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. Used: through Theorem 3.48.7, in Remark 9.1.6 and the notes.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Math. 2270, Springer, 2020. Used: through Theorem 3.48.7.
