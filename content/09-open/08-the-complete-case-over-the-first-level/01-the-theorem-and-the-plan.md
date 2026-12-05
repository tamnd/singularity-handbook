---
title: The theorem and the plan
nodes: []
sources: [KK09, Kap42, Kuh10, Kuh-book, Mat, Har]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The theorem and the plan

This section states the main theorem of the chapter, Theorem 8.1.2, which is Target T4 of the project. It fixes the setting and the notation of the chapter, it gives the plan of the proof in six steps, and it lists the input that the chapter uses. A reader who wants to see the theorem at work first can read Example 8.1.7 and then Example 8.9.5. It also places the theorem in the table of Section 2.7. Theorem 8.1.2 has the same content as Theorem 3.57.5 and Corollary 3.57.6. Section 3.57 is a research report. This chapter writes the proof again as one text, with each step in full. The section proves no new mathematics. Its only proofs are the short proofs of Corollary 8.1.3 and of the remarks.

### Setting and notation

We first fix the objects of the chapter. A *valued function field* over $k$ is a finitely generated field extension $F$ of $k$ with a valuation $\nu$ that is trivial on $k$ (Definition 8.3.1). We write $\Gamma_F = \nu(F^\times)$ for its value group, $\mathcal{O}_F$ for its valuation ring and $\kappa_F$ for its residue field.

**Definition 8.1.1 (the setting of Target T4).** Let $k$ be an algebraically closed field of characteristic $p > 0$, and let $m \ge 1$ and $s \ge 1$ be integers.

1. Let $(F, \nu)$ be a valued function field over $k$ of rank one, so that the values are real numbers and $\Gamma_F \ne 0$. Let $\hat F$ be its completion. For a subfield $A \subseteq \hat F$ we write $\bar A$ for the closure of $A$ in $\hat F$ and $h(A)$ for the henselization of $A$ inside $\hat F$ (Section 8.2). We put $F^h = h(F)$.
2. Let $x_1, \dots, x_m \in F$ have values $\nu(x_1), \dots, \nu(x_m)$ that are linearly independent over $\mathbb{Q}$. Let $K_0 = k(x) = k(x_1, \dots, x_m)$. For $n \in \mathbb{Z}^m$ let $x^n = x_1^{n_1} \cdots x_m^{n_m}$ and $w(n) = \sum_in_i\nu(x_i)$, and let $\Gamma = w(\mathbb{Z}^m)$.
3. For $y \in \hat F$ the *distance* of $y$ to $K_0$ is $\Lambda(y) = \sup_{a \in K_0}\nu(y - a)$, in $\mathbb{R} \cup \{\infty\}$. An extension $L/K$ of valued fields is *immediate* if $\Gamma_L = \Gamma_K$ and $\kappa_L = \kappa_K$. An element $y \in \hat F$ is *immediate over* $K_0$ if $K_0(y)/K_0$ is immediate.
4. Let $t_1 \in \hat F$ be immediate over $K_0$. Let $E_1 = K_0(t_1)$ and $\lambda = \Lambda(t_1)$.

The triple $(F, x, t_1)$ is *in the setting of Target T4* if $\operatorname{trdeg}_kF = m + s$ and $F \subseteq \bar E_1$.

Lean: `Singularity.T4ClosureForm.IsCompleteOverFirstLevelIn` (tamnd/singularity-lean#768), for $t_1$ in a valued field $\Omega$ over $F$ in the place of $\hat F$, with the condition that $t_1$ lies in the closure of $F$. For $\Omega = \hat F$ this condition always holds. The transcendence degree and the rank are separate hypotheses of the Lean statements. The form with $t_1 \in F$ is `Singularity.IsCompleteOverFirstLevel` (Corollary 8.1.3).

The monomials $x^n$ have pairwise distinct values, because the values $\nu(x_i)$ are linearly independent over $\mathbb{Q}$. So the $x_i$ are algebraically independent over $k$, and the valuation of $K_0$ is the monomial valuation, with the value group $\Gamma \cong \mathbb{Z}^m$ and the residue field $k$ (Section 3.55, Setting, and Volume 5, Section 4.5). The condition $F \subseteq \bar E_1$ says that each element of $F$ is a limit of elements of $k(x, t_1)$. In the language of Knaf and Kuhlmann [KK09], $(F, \nu)$ lies in the completion of $(E_1, \nu)$.

We use three properties of a valued function field. HR($F$) means that $F$ is *henselian rational* over $k$ (Definition 2.6.2): there is a transcendence basis $T \subset F$ of $F/k$ such that $F$ lies in the henselization of $k(T)$. M($F$) is the property of monomialization of Definition 8.3.5. Local uniformization is the property of Volume 3, Definition 4.1.1, in the affine form of Volume 3, Proposition 4.1.6 (Lemma 8.3.6).

### The theorem

**Theorem 8.1.2 (Target T4, the completion form).** Let $(F, x, t_1)$ be in the setting of Target T4 (Definition 8.1.1). Then the following hold.

1. $\hat F = \bar E_1$, $\Gamma_F = \Gamma$, and the residue field of $F$ is $k$. The family $x_1, \dots, x_m$ is $p$-independent in $F$, and it is a part of a $p$-basis of $F$.
2. There are $z \in F$ and $s_2, \dots, s_s \in F$ such that $y = (x, z, s_2, \dots, s_s)$ is a $p$-basis of $F$, the field $k(x, z)$ is dense in $F$, and $F^h = h(k(y))$. The family $y$ is a separating transcendence basis of $F/k$. If $\lambda = \infty$, then each $p$-basis $(x, b_1, \dots, b_s)$ of $F$ gives such a family, with $z = b_1$. If $\lambda < \infty$, then each $z \in F$ with $\nu(z - t_1) > \lambda$ and $z \notin F^p(x)$, with each completion of $(x, z)$ to a $p$-basis, gives such a family, and such elements $z$ exist. If $t_1 \in F$ and $t_1 \notin F^p(x)$, then $z = t_1$ is allowed.
3. $F$ is henselian rational over $k$, with the transcendence basis $T = y$ of part 2.
4. M($F$) holds, and $\nu$ has local uniformization on $F$.

Status: a result of this project. It is Theorem 3.57.5 and Corollary 3.57.6 in one statement. The proof has a written form in Section 3.57 and in this chapter, with a line by line check inside the project and no outside reading. It is not in a journal. We did not search the literature for this statement, and we do not claim that it is new. In the case $\lambda = \infty$ the local uniformization is known in substance, by [KK09, Theorem 1.5] (Remark 8.1.5).

Lean: parts 3 and 4 are proved in Lean in the closure form, with $t_1$ in a valued field $\Omega$ over $F$ such that $F$ lies in the closure of $k(x, t_1)$ and $t_1$ lies in the closure of $F$. The case $\Omega = \hat F$ is this theorem. The data are `Singularity.T4ClosureForm.IsCompleteOverFirstLevelIn`, the statements are `Singularity.T4ClosureForm.PropertyMCompleteFirstLevelClosure`, `Singularity.T4ClosureForm.LocalUniformizationCompleteFirstLevelClosure` and `Singularity.T4ClosureForm.HenselianRationalCompleteFirstLevelClosure` (tamnd/singularity-lean#768, box A4 of tamnd/singularity-lean#676), and `Singularity.T4Final.propertyMCompleteFirstLevelClosure_holds`, `Singularity.T4Final.localUniformizationCompleteFirstLevelClosure_holds` and `Singularity.T4Final.henselianRationalCompleteFirstLevelClosure_holds` prove them for each prime $p$ with no hypothesis (Theorem 8.10.4, tamnd/singularity-lean#777). Part 3 is in the form of Definition 8.10.1, item 6: some $p$-basis $B$ of $F$ has $F$ in the henselization of $k(B)$. Parts 1 and 2 are not in Lean in this form, and the Lean proof does not need them. The form of the theorem with $t_1 \in F$ is Corollary 8.1.3, which is proved in Lean too.

*Proof.* The proof takes the whole chapter. Section 8.9, "The proof of Theorem 8.1.2", puts the steps together. Part 1 is Theorem 8.5.3. In part 2 with $\lambda < \infty$, Proposition 8.5.4 with $B = \lambda$ gives the element $z$ and the $p$-basis $y$, and Corollary 8.7.5 gives the density of $k(x, z)$ in $F$. Corollary 8.7.5 rests on the perturbation theorem, Theorem 8.7.3, which rests on the Taylor bound, Theorem 8.6.7. In part 2 with $\lambda = \infty$, Proposition 8.7.6 gives the claims. In both cases the equality $F^h = h(k(y))$ is the Krasner step for a $p$-basis, Lemma 8.9.1, which rests on Lemma 8.4.8. Parts 3 and 4 are Theorem 8.9.2, parts 2 and 3. There Theorem 8.8.2 gives M($k(x, z)$), the completion principle (Theorem 8.4.9) carries M up to $F$, and Lemma 8.3.6 gives local uniformization. $\square$

**Corollary 8.1.3 (Target T4, the form with $t_1 \in F$).** Let $k$, $m$, $s$, $(F, \nu)$ and $x$ be as in Definition 8.1.1, with $\operatorname{trdeg}_kF = m + s$. Let $t_1 \in F$ be such that $k(x, t_1)$ is immediate over $K_0$ and dense in $F$. Then $F$ is henselian rational over $k$, M($F$) holds, and $\nu$ has local uniformization on $F$.

Status: a result of this project, with the same status as Theorem 8.1.2. It is proved in Lean for each prime $p$, with no hypothesis other than its own (Theorem 8.10.4, tamnd/singularity-lean#777).

Lean: `Singularity.PropertyMCompleteFirstLevel` (the conclusion M) and `Singularity.LocalUniformizationCompleteFirstLevel` (the conclusion local uniformization), with the hypotheses in `Singularity.IsCompleteOverFirstLevel`. On main they are proved by `Singularity.T4Final.propertyMCompleteFirstLevel_holds` and `Singularity.T4Final.localUniformizationCompleteFirstLevel_holds` (Theorem 8.10.4, tamnd/singularity-lean#777). The henselian rationality is the statement `Singularity.T4Assembly.HenselianRationalCompleteFirstLevel`, and `Singularity.T4Final.henselianRationalCompleteFirstLevel_holds` proves it. The case $\operatorname{trdeg}_kF = 4$ is `Singularity.T4Final.propertyM_dimFour` and `Singularity.T4Final.localUniformization_dimFour` (Corollary 8.10.5).

*Proof.* The element $t_1$ lies in $F \subseteq \hat F$, and it is immediate over $K_0$. The field $E_1 = k(x, t_1)$ is dense in $F$. So for each $a \in F$ and each real number $\gamma$ there is $c \in E_1$ with $\nu(a - c) > \gamma$ (Lemma 8.2.2, part 4). So $a$ is a limit of elements of $E_1$, and $F \subseteq \bar E_1$. Thus $(F, x, t_1)$ is in the setting of Target T4, and parts 3 and 4 of Theorem 8.1.2 give the claims. $\square$

The Lean statements have the hypotheses of Corollary 8.1.3: $p$ is prime, $k$ is algebraically closed of characteristic $p$, $F$ is a function field over $k$, the valuation ring contains $k$ and has Krull dimension $1$, $0 < m$, $1 \le s$, $\operatorname{trdeg}_kF = m + s$, and `Singularity.IsCompleteOverFirstLevel` holds. The last condition says three things: the values of $x$ are linearly independent over $\mathbb{Q}$, $k(x, t_1)$ is immediate over $k(x)$, and $k(x, t_1)$ is dense in $F$ (Definition 8.2.1, Lean `Singularity.DenseSubfield`).

**Remark 8.1.4 (the two forms are equivalent).** Corollary 8.1.3 is a special case of Theorem 8.1.2. Conversely, Theorem 8.1.2 follows from Corollary 8.1.3 and part 2 of Theorem 8.1.2. Indeed, let $(F, x, t_1)$ be in the setting of Target T4, and let $z$ be as in part 2. Then $k(x, z)$ is dense in $F$. By part 1, $F/K_0$ is immediate, and $K_0 \subseteq k(x, z) \subseteq F$. So $\Gamma \subseteq \Gamma_{k(x, z)} \subseteq \Gamma_F = \Gamma$, and in the same way the residue field of $k(x, z)$ is $k$. So $k(x, z)$ is immediate over $K_0$, and Corollary 8.1.3 applies with $z$ in place of $t_1$. Part 2 uses Corollary 8.7.5, which rests on the perturbation theorem, Theorem 8.7.3. So the Lean form, with $t_1 \in F$, loses nothing, but the step from one form to the other is not trivial.

Lean: `Singularity.T4ClosureForm.exists_isCompleteOverFirstLevel` (tamnd/singularity-lean#768). It gives an element $a \in F$ such that $k(x, a)$ is immediate over $K_0$ and dense in $F$, with $t_1$ in a valued field $\Omega$ over $F$. The element $a$ takes the place of $z$, and Lean does not ask $a \notin F^p(x)$. The equivalence of the two forms is `Singularity.T4ClosureForm.propertyMCompleteFirstLevelClosure_iff`, `Singularity.T4ClosureForm.localUniformizationCompleteFirstLevelClosure_iff` and `Singularity.T4ClosureForm.henselianRationalCompleteFirstLevelClosure_iff`. Section 8.10, after the proof of Theorem 8.10.4, explains the Lean proof.

**Remark 8.1.5 (the cases that were known before).** Let $(F, x, t_1)$ be in the setting of Target T4.

1. Let $s = 1$. Then $\operatorname{trdeg}_kF = m + 1$, $\Gamma_F = \Gamma \cong \mathbb{Z}^m$ is finitely generated of rational rank $m$, and the residue field is $k$ (Theorem 8.1.2, part 1). So Theorem 4.1.3 gives M($F$) and local uniformization. For $s = 1$, Theorem 8.1.2 adds parts 2 and 3 only.
2. Let $\lambda = \infty$. Then $F \subseteq \bar K_0$ (Proposition 8.7.6), and $\nu$ is an Abhyankar valuation on $K_0$. So $(F, \nu)$ is in the complete case of Section 2.7, and [KK09, Theorem 1.5] (Theorem 2.7.7) gives local uniformization.
3. Let $m + s \le 3$. Then M($F$) is Theorem 3.48.7.
4. Let $\lambda < \infty$. Then $m \ge 2$ (Lemma 8.6.3, part 2, which is Lemma 3.57.3, part 2).

So the theorem adds to the handbook exactly the fields with $s \ge 2$, $m \ge 2$ and $\lambda < \infty$. They have $\operatorname{trdeg}_kF \ge 4$. In transcendence degree 4 the only case is $m = s = 2$. Corollary 8.10.5 states the fields of Target T4 of transcendence degree 4 in Lean, for the three pairs $(1, 3)$, $(2, 2)$ and $(3, 1)$.

This statement is not in Lean.

**Remark 8.1.6 (the place of Target T4 in the table of Section 2.7).** Let $m = s = 2$. Then $\operatorname{trdeg}_kF = 4$, the rational rank is $2$, the residue field is $k$, and the value group is $\Gamma \cong \mathbb{Z}^2$. So $(F, \nu)$ lies in the row $(2, 2)$ of the table of Section 2.7. That row has two lines. The line "$\mathbb{Z}^2$, complete case" is known by Theorem 2.7.7. The line "$\mathbb{Z}^2$ with a finite distance, or not finitely generated" is kernel K3 (Conjecture 2.7.12), and it is open. If $\lambda < \infty$, then $F$ does not lie in the completion of $K_0$, because $t_1 \notin \bar K_0$ (Lemma 8.2.7, part 3). The field $E_1$ has transcendence degree $m + 1$ and a value group of rational rank $m$, so $\nu$ is not an Abhyankar valuation on $E_1$. We do not know if $F$ lies in the completion of some other subfield on which $\nu$ is an Abhyankar valuation. Proposition 2.7.9, part 2, shows that a field outside the complete case has an element with a finite distance. It does not show the converse. So if a field of Theorem 8.1.2 with $m = s = 2$ and $\lambda < \infty$ is not in the complete case, then it is a field of kernel K3, and Theorem 8.1.2 gives local uniformization for it. We do not know if such a field exists. So we do not claim a new case of kernel K3, and the status of Conjecture 2.7.12 in Section 2.7 does not change.

This statement is not in Lean.

**Example 8.1.7 (a field of the theorem with a finite distance).** Let $p$ be a prime, let $k = \bar{\mathbb{F}}_p$, let $m = 2$, and let $E_2 = k(x_1, x_2, t_1, t_2)$ be the field of Example 3.57.12, inside the field $H$ of Hahn series with exponents in $\mathbb{Z} + \mathbb{Z}\sqrt2$. There $\nu(x_1) = 1$, $\nu(x_2) = \sqrt2$, the element $t_1$ is immediate over $K_0$ with $\lambda = 1$, and $t_2 \in \bar E_1$. Then $E_2 \subseteq \bar E_1$, because $\bar E_1$ is a field that contains $x$, $t_1$ and $t_2$ (Lemma 8.2.5, part 1). So $(E_2, x, t_1)$ is in the setting of Target T4 with $s = 2$, and $\operatorname{trdeg}_kE_2 = 4$. The family $(x_1, x_2, t_1, t_2)$ is a transcendence basis of the rational function field $E_2$, so it is a $p$-basis, and $t_1 \notin E_2^p(x)$. So $z = t_1$ is allowed in part 2. Theorem 8.1.2 gives M($E_2$) and local uniformization. Part 3 is clear here, with $T = (x, t_1, t_2)$. Example 3.57.13 gives a field $F = E_2(w)$ of degree $p$ over $E_2$, defined by an Artin and Schreier equation, for which part 3 is not clear from the definition. Example 8.9.5 is an example in dimension 4 with all the computations.

This statement is not in Lean.

### The plan

The proof has six steps. The table after the list gives the section of each step.

1. The value group and a $p$-basis. The field $E_1$ is dense in $\hat F$, so $F/K_0$ is immediate. The values of $x$ are a basis of $\Gamma_F = \Gamma$, so $x$ is $p$-independent in $F$ and extends to a $p$-basis.
2. The choice of $z$. Let $\lambda < \infty$. Choose $z \in F$ with $\nu(z - t_1) > \lambda$ and $z \notin F^p(x)$. Then $(x, z)$ extends to a $p$-basis $y$ of $F$, and $y$ is a separating transcendence basis (Proposition 8.5.4). The distance $\lambda$ is not attained in $K_0$ and $m \ge 2$ (Lemma 8.6.3).
3. The density of $k(x, z)$. Let $\lambda < \infty$. The Taylor bound (Theorem 8.6.7) bounds the Hasse derivatives in $t_1$ of the polynomials over $h(K_0)$. With it, a Newton iteration in the closure of $k(x, z)$ shows that $t_1$ lies in this closure (Theorem 8.7.3). So $k(x, z)$ is dense in $F$ (Corollary 8.7.5). If $\lambda = \infty$, then $K_0$ is already dense in $F$, and each $p$-basis $(x, b_1, \dots, b_s)$ gives $z = b_1$ (Proposition 8.7.6).
4. The property M for $k(x, z)$. The field $k(x, z)$ has transcendence degree $m + 1$, a value group $\Gamma \cong \mathbb{Z}^m$ and the residue field $k$ (Proposition 8.8.1). Theorem 5.14.4, part 2, gives M($k(x, z)$) (Theorem 8.8.2). Theorem 4.1.3 (Target T1) and Theorem 3.47.2, part 3, give it too (Remark 8.8.3).
5. The completion principle. The base $E = k(x, z)$ is dense in $F$, the elements $s_2, \dots, s_s$ are algebraically independent over $E$, and $F$ is a finite separable extension of $E(s_2, \dots, s_s)$. Theorem 8.4.9 carries M from $E$ to $F$ (Theorem 8.9.2, part 3).
6. M gives local uniformization (Lemma 8.3.6).

The property HR($F$) needs one more step, the Krasner step for a $p$-basis (Lemma 8.9.1). The field $N = h(k(y))$ is dense in $F^h$, and $F^h/N$ is finite and separable. Lemma 8.4.8 puts $F^h$ inside the henselization of the henselian field $N$, so $F^h = N$.

| Step | Statements | Section |
|---|---|---|
| 1. Value group and $p$-basis | Theorem 8.5.3 (Theorem 3.57.5, part 1) | 8.5 |
| 2. The choice of $z$ | Proposition 8.5.4 (Lemma 3.57.2), Lemma 8.6.3 (Lemma 3.57.3, parts 1 and 2) | 8.5, 8.6 |
| 3. Density of $k(x, z)$ | Theorem 8.6.7, Theorem 8.7.3 (Lemma 3.57.4), Corollary 8.7.5, Proposition 8.7.6 | 8.6, 8.7 |
| 4. M($k(x, z)$) | Theorem 8.8.2 (Theorem 5.14.4, part 2) | 8.8 |
| 5. The completion principle | Theorem 8.4.9 (Theorem 3.45.12), Theorem 8.9.2 | 8.4, 8.9 |
| 6. M gives local uniformization | Lemma 8.3.6 (Lemma 3.45.6) | 8.3 |
| HR by Krasner | Lemma 8.9.1, through Lemma 8.4.8 (Lemma 3.45.11) | 8.4, 8.9 |

The chapter has eleven sections.

- Section 8.1, "The theorem and the plan", is this section.
- Section 8.2, "Dense subfields, closures and henselizations", proves the facts on dense subfields and on closures in $\hat F$ that each later section uses.
- Section 8.3, "States and the property M", defines states and the property M, and it proves that M gives local uniformization.
- Section 8.4, "The completion principle", proves that M goes up from a dense subfield $E$ to $F$ when $F$ is separably generated over $E$.
- Section 8.5, "$p$-bases and the value group", proves part 1 of Theorem 8.1.2 and gives the choice of $z$.
- Section 8.6, "The first level and the Taylor bound", studies the distance $\lambda$, the pseudo Cauchy sequences of transcendental type over $h(K_0)$, and the Taylor bound (Lemma 3.57.3, parts 1 and 2, and Theorem 8.6.7).
- Section 8.7, "Perturbation inside the completion", proves the density of $k(x, z)$ by a Newton iteration in the closure of $K_0(z)$ (Theorem 8.7.3, Corollary 8.7.5), and it treats the case $\lambda = \infty$ (Proposition 8.7.6). Remark 8.7.4 gives the route of Section 3.52.
- Section 8.8, "The property M for the rational field", proves M($k(x, z)$) from Part 5 (Theorem 8.8.2).
- Section 8.9, "The main theorem and an example", proves the Krasner step for a $p$-basis (Lemma 8.9.1) and the assembly (Theorem 8.9.2), and it puts the steps together into the proof of Theorem 8.1.2. It ends with an example in dimension 4.
- Section 8.10, "The Lean proof", states Target T4 in Lean with no hypothesis, in the form with $t_1 \in F$ and in the closure form (Theorem 8.10.4), and its case in dimension four (Corollary 8.10.5). It explains how Lean reduces the closure form to the form with $t_1 \in F$. It gives the map from the statements of Part 8 to the Lean names, with the status of each statement on main, and it explains the design of the Lean proof.
- Section 8.11, "Hints and solutions", gives a full solution of each exercise of Sections 8.1 to 8.9, with a hint first for the hard ones.

### The dependence of the parts

Section 8.2 uses only the quoted facts on completions and henselizations. Section 8.3 uses no other section of the chapter. Section 8.4 uses Sections 8.2 and 8.3. Section 8.5 uses Section 8.2 and the facts on $p$-bases of Volume 1, Section 6.2, and of Section 7.2. Section 8.6 uses Section 8.2 and Lemma 5.11.1. Section 8.7 uses Sections 8.2, 8.5 and 8.6. Section 8.8 uses Sections 8.3, 8.5, 8.6 and 8.7, Theorem 5.14.4 of Part 5, and, for the second proof (Theorem 8.8.5), Section 4.6 of Part 4. Section 8.9 uses all of these. Section 3.52 appears only in Remark 8.7.4, and no proof of the chapter uses it.

### The quoted input of the chapter

The table lists the input that this chapter does not prove again. "Proved in this volume" means a written proof in this volume. Such a proof is a claim of the project, and it has had no outside reader unless the statement says otherwise. "Quoted" means a result of the literature that we cite and do not prove.

| Input | Where | Used in | Status |
|---|---|---|---|
| Henselizations: universal property, separable algebraic and immediate; a complete field of rank one is henselian; a finite extension of a henselian field is henselian | Section 3.45, facts (a) and (b); fact (F2) of Section 7.2 | Sections 8.2, 8.4 | proved in Section 8.2 from Volume 3, Section 3.4 (known) |
| The fundamental inequality; the algebraic closure of a field of rank one | facts (F4) and (F6) of Section 7.2 | Sections 8.2, 8.5 | quoted [Kuh-book] |
| Henselizations inside a henselian field | Lemma 3.52.1 | Sections 8.2, 8.9 | proved as Lemma 8.2.5, part 3 (known) |
| Krasner's lemma | Volume 5, Lemma 4.10.1 | Section 8.4 | proved in Volume 5 (known) |
| Henselization of local rings, colimits, the valuation ring of $K^h$ | Section 3.45, facts (d) to (f); facts (Q1) to (Q3) of Section 8.4 | Section 8.4 | quoted [Stacks], [EGA4], [Kuh-book] |
| Faithfully flat maps; Krull's bound; dimension of a flat local extension; regular rings are factorial; finiteness of the integral closure; étale algebras over a field (fact (Q4) of Section 8.4) | [Mat, Theorems 7.5, 13.4, 15.1 and 20.3], [Eis95, Corollary 13.13] | Section 8.4 | quoted |
| $p$-bases of function fields | Lemma 3.55.5, fact (F3) of Section 7.2; Volume 1, Section 6.2 | Section 8.5 | proved in this volume, from [Mat, Section 26] and [Har, Chapter II, Theorem 8.6A] |
| Complete fields and $p$-th powers | Lemma 7.2.2 | Section 8.5 | proved in this volume (elementary) |
| The first level: the algebraic maximality of $h(K_0)$ | Lemma 5.11.1, part 2 | Section 8.6 | proved in Part 5, with no use of [Kuh10, Theorem 1.1]; the second proof of Lemma 8.6.5 uses Theorem 4.2.6 [Kap42] or Lemma 6.23.3 |
| Perturbation of generators | Section 3.52 | Remark 8.7.4 only | proved in this volume |
| M for the rational field $k(x, z)$ | Theorem 5.14.4, part 2; also Theorem 4.1.3 (Target T1) and Theorem 3.47.2, part 3 (Remark 8.8.3) | Section 8.8 | proved in Part 5; the cited input of the alternatives is listed in Sections 4.1 and 3.47 |
| The complete case | [KK09, Theorem 1.5] (Theorem 2.7.7) | Remark 8.1.5 only | quoted |

### Exercises

1. Let $(F, x, t_1)$ be in the setting of Target T4. Show that $\nu(x_1) \ne 0$, so that $\Gamma_F \ne 0$. Hint: a value $0$ is linearly dependent over $\mathbb{Q}$.
2. Let $t \in \hat F$. Show that $\Lambda(t) = \infty$ if and only if $t \in \bar K_0$. Hint: $t \in \bar K_0$ means that for each real $\gamma$ there is $a \in K_0$ with $\nu(t - a) > \gamma$. This is Lemma 8.2.7, part 3.
3. In Example 8.1.7, show that $(x_1, x_2, t_1^p + x_1, t_2)$ is not a $p$-basis of $E_2$. Hint: $t_1^p + x_1 \in E_2^p(x)$.
4. Let $m = 1$. Show that $\lambda = \infty$ in each triple of the setting of Target T4. Hint: Lemma 8.6.3, part 2. The value group $\mathbb{Z}\nu(x_1)$ is discrete, so a strictly increasing bounded sequence of values in it is eventually constant.

### What this section does not prove

- It does not prove local uniformization or resolution of singularities in characteristic $p$ in dimension 4 or more. The open problem $\mathrm{Res}(p, 4)$ of this volume stays open. Theorem 8.1.2 gives local uniformization only for the fields of the setting of Target T4, and it says nothing on the patching statement of Section 2.9.
- It does not prove that a field of kernel K3 exists among the fields of Theorem 8.1.2. Conjecture 2.7.12 stays open.
- It does not treat two levels. Theorem 3.57.8, part 3, uses Hypothesis 3.57.7, which holds by Theorem 4.1.2, part 1 (Section 3.57), and this chapter does not treat it.
- Its proofs of Theorem 8.1.2 and Corollary 8.1.3 are only pointers to the rest of the chapter.

### Status

- Theorem 8.1.2 and Corollary 8.1.3 are a result of this project, with a written proof in Section 3.57 and in this chapter. Section 3.57 had a line by line check inside the project. No outside expert has read the proof, and it is not in a journal.
- Corollary 8.1.3 is stated in Lean as `Singularity.PropertyMCompleteFirstLevel` and `Singularity.LocalUniformizationCompleteFirstLevel`. On main they are proved for each prime $p$ with no hypothesis, and so is the henselian rationality (Theorem 8.10.4, tamnd/singularity-lean#777). Theorem 8.1.2, parts 3 and 4, is proved in Lean in the closure form, which contains the completion form (tamnd/singularity-lean#768 and tamnd/singularity-lean#777, box A4 of tamnd/singularity-lean#676). So Target T4 is proved in Lean in both forms. Section 8.10 gives the state of each statement of the chapter.
- Remarks 8.1.4 to 8.1.6 are consequences of the results they name. Example 8.1.7 uses the computations of Example 3.57.12.
- A reading of Part 8 inside the project (research notes, full-reading-1-chapter8) checked that the plan of this section matches Sections 8.2 to 8.9, and that each hypothesis of Theorem 8.1.2 is used in the proof of Section 8.9 (Remark 8.9.3). It changed the plan, the table and the list of sections to name the statements that the proof uses. No outside expert has read the chapter.

### Notes and references

The method is the method of Knaf and Kuhlmann [KK09]: a field in the completion of a subfield with M, and separably generated over it, has M. Their Theorem 1.5 asks that the subfield carries an Abhyankar valuation. Here the subfield $k(x, z)$ carries a valuation that is not an Abhyankar valuation, and its property M comes from Target T1.

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Theorem 1.5, through Theorem 2.7.7, in Remark 8.1.5.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942). Used: through Lemma 3.52.12 in Section 8.6.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010). Used: through Volume 5, Corollary 4.5.6, and Lemma 3.52.12 in Section 8.6.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions and henselizations, through facts (a), (b), (f) of Section 3.45 and (F1) to (F6) of Section 7.2.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Theorems 7.5, 13.4, 15.1 and 20.3 in Section 8.4, and Section 26 through Lemma 3.55.5.
- [Har] R. Hartshorne, Algebraic Geometry, Springer, 1977. Used: Chapter II, Theorem 8.6A, through Lemma 3.55.5.
