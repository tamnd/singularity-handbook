---
title: The Lean proof
nodes: []
sources: [Kap42, KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The Lean proof

This section describes the Lean proof of Corollary 8.1.3 in the project tamnd/singularity-lean (tracking issue tamnd/singularity-lean#676). The formal proof of Corollary 8.1.3 is complete. Lean states Target T4 in the form of Corollary 8.1.3, with $t_1 \in F$. For each prime $p$ it proves the three conclusions, M($F$), local uniformization and the henselian rationality of $F$, with no hypothesis other than the hypotheses of Corollary 8.1.3 (#PRNUM). It also proves the case of transcendence degree 4. Two things remain. First, the completion form of Theorem 8.1.2, with $t_1$ in the completion $\hat F$, is not proved in Lean (box A4 of #676). Work on it exists, but it is not merged. Second, some statements of Sections 8.1 to 8.9 have the status "not in Lean" in the table. The Lean proof takes a different route at these places, and it does not need them. Definition 8.10.1 lists the named statements. Theorem 8.10.2 is the Lean assembly, and Theorem 8.10.3 is the Lean completion principle. Theorem 8.10.4 is Target T4 in Lean with no hypothesis, and Corollary 8.10.5 is its case in dimension four. Proposition 8.10.6 checks that the rational field $k(x, z)$ is in the setting of Target T1. Remarks 8.10.7 to 8.10.11 explain the design of the proof and say what is open. The table at the end gives, for each statement of Sections 8.1 to 8.9, the Lean name, the module and the status. The section is for a reader who wants to find the Lean proof of a statement of this chapter, or who wants to check what is proved and what is open.

### Conventions

Lean writes valuations multiplicatively, and a smaller value means a nearer point. We translate each Lean statement into the additive valuation $\nu$ of this chapter. So the Lean inequality $v(a) < v(b)$ is $\nu(a) > \nu(b)$ here. Each module is the file `Singularity/Valuation/<Module>.lean` of tamnd/singularity-lean, except `Statements/LocalUniformization`, which is the file `Singularity/Statements/LocalUniformization.lean`. We write a Lean name without the prefix `Singularity.`. A number like #700 is a pull request of tamnd/singularity-lean. "On main" means the branch main after #PRNUM. In Lean the function field is called $F$ or $K$, the valuation ring is $V$, and $K_0 = k(x)$ is written `IntermediateField.adjoin k (Set.range x)`.

The status column of the table uses these words.

- *proved*: a Lean theorem on main proves the statement, and no named statement is a hypothesis of that theorem.
- *proved from named statements*: a Lean theorem on main proves the statement, and its hypotheses include named statements. We name them. On main each named statement of Definition 8.10.1 is proved (Theorems 8.10.3 and 8.10.4). So a statement with this status is also proved, by the combination of the two theorems.
- *in progress, issue #676*: the statement is not proved on main. Work on it exists, but it is not merged. We do not claim that it is proved.
- *definition*: a Lean definition, not a statement.
- *not in Lean*: no Lean statement has this form, and the Lean proof does not need it.

An older text of this section also used the word *open*, for a named statement with no proof in the project. On main no named statement of Definition 8.10.1 is open, so the table does not use this word.

### The named statements and the assembly

**Definition 8.10.1 (the named statements of Target T4).** The module `T4Assembly` (#689) defines the following propositions. Items 1 to 4 and item 6 are Lean definitions of type `Prop`, and item 5 is a structure of type `Prop`. Each has the characteristic $p$ as a parameter. We write them in the notation of this chapter.

1. `T4Assembly.CompletionPrinciple p` is Theorem 8.4.9. Let $(K, \nu)$ be a valued function field over an algebraically closed field $k$ of characteristic $p$, of rank one and with residue field $k$. Let $E$ be a dense subfield of $K$ that contains $k$, let $Y \subseteq K$ be algebraically independent over $E$, and let $K$ be finite and separable over $k(E \cup Y)$. If M($E$) holds, then M($K$) holds.
2. `T4Assembly.PurelyTranscendentalStep p` is Proposition 8.4.7 for a set $Y$. With $K$, $E$ and $Y$ as in item 1, if M($E$) holds, then M($k(E \cup Y)$) holds.
3. `T4Assembly.PerturbationInClosure p` is the density part of Theorem 8.7.3. Let $p$ be prime, let $F$ be a function field over $k$ with a valuation $\nu$ of rank one that is nonnegative on $k$, and let $x \in F^m$ and $t_1 \in F$ satisfy `IsCompleteOverFirstLevel` (see below). The statement has no hypothesis on the transcendence degree. Let $y_0 \in F^\times$ with $\nu(t_1 - c) \le \nu(y_0)$ for each $c \in K_0$, and let $z \in F$ with $\nu(z - t_1) > \nu(y_0)$. Then $t_1$ is a limit of elements of $k(x, z)$: for each $y \in F^\times$ there is $c \in k(x, z)$ with $\nu(t_1 - c) > \nu(y)$.
4. `T4Assembly.RationalFieldM p` is Theorem 8.8.2. Let $p$ be prime, let $(F, \nu)$ have rank one over $k$, let $m \ge 1$, let the values of $x_1, \dots, x_m$ be linearly independent over $\mathbb{Q}$, let $z \in F$ be transcendental over $K_0$, and let $k(x, z)$ be immediate over $K_0$. Then M($k(x, z)$) holds.
5. `T4Assembly.T4Hypotheses p` is the structure with the three fields `completion`, `perturbation` and `rational`, which are the statements of items 1, 3 and 4.
6. `T4Assembly.HenselianRationalCompleteFirstLevel p` is part 3 of Corollary 8.1.3, in the form of Lemma 8.9.1. Let $\Omega$ be an algebraically closed field that contains $F$, with a valuation that extends $\nu$. Then $F$ has a $p$-basis $B$ such that $F$ lies in the henselization of $k(B)$ in $\Omega$.

The two statements of Target T4 are in the module `TranscendenceDefectTwo` (#438). `PropertyMCompleteFirstLevel p` says that M($F$) holds in the setting of Corollary 8.1.3, and `LocalUniformizationCompleteFirstLevel p` says that $\nu$ has local uniformization on $F$. The hypothesis of Corollary 8.1.3 on $x$ and $t_1$ is `IsCompleteOverFirstLevel`. It says three things: the values of $x$ are linearly independent over $\mathbb{Q}$ (`IsValueIndependent`), $k(x, t_1)$ is immediate over $K_0$ (`IsImmediateOver`), and $k(x, t_1)$ is dense in $F$ (`DenseSubfield`, Definition 8.2.1).

**Theorem 8.10.2 (the Lean assembly).** For each $p$, `T4Hypotheses p` implies `PropertyMCompleteFirstLevel p` and `LocalUniformizationCompleteFirstLevel p`.

Status: proved on main (#689). This is the Lean form of Theorem 8.9.2, parts 2 and 3, for the conclusions M and local uniformization. It is not the henselian rationality.

Lean: `T4Assembly.propertyMCompleteFirstLevel_of_hypotheses` and `T4Assembly.localUniformizationCompleteFirstLevel_of_hypotheses` in the module `T4Assembly`.

*Proof.* Let $(F, x, t_1)$ satisfy the hypotheses of Corollary 8.1.3. The Lean proof has five steps.

1. The residue field of $F$ is $k$, and $F$ is immediate over $K_0$ (`T4PBasis.algebraMap_residueField_surjective` and `T4PBasis.isImmediateOver`). This is Theorem 8.5.3, parts 2 and 3.
2. There is $z \in F$ with $z \notin F^p(x)$ such that $k(x, z)$ is dense in $F$ (`T4PBasis.exists_dense_not_mem_adjoin`). This is Proposition 8.5.4 with Corollary 8.7.5. The Lean theorem takes the statement `PerturbationInClosure` for $(F, x, t_1)$ as a hypothesis.
3. The family $(x, z)$ is a part of a $p$-basis $B$ of $F$. So $z$ is transcendental over $K_0$, the set $Y = B \setminus \{x_1, \dots, x_m, z\}$ is algebraically independent over $k(x, z)$, and $F$ is finite and separable over $k(B)$ (`T4PBasis.exists_completion_data`). This is Lemma 8.5.2 and Proposition 8.5.4, part 2.
4. The field $k(x, z)$ lies between $K_0$ and $F$, and $F$ is immediate over $K_0$. So $k(x, z)$ is immediate over $K_0$, and `RationalFieldM` gives M($k(x, z)$). Then `CompletionPrinciple` with $E = k(x, z)$ and the set $Y$ of step 3 gives M($F$).
5. Lemma 8.3.6 (`hasLocalUniformization_of_hasPropertyM`) gives local uniformization from M($F$). $\square$

**Theorem 8.10.3 (the completion principle in Lean).** For each $p$, `PurelyTranscendentalStep p` and `CompletionPrinciple p` hold.

Status: proved on main (#700). It is the Lean form of Proposition 8.4.7 and Theorem 8.4.9.

Lean: `T4CompletionPrinciple.purelyTranscendentalStep_holds` and `T4CompletionPrinciple.completionPrinciple_holds` in the module `T4CompletionPrinciple`, with `T4Assembly.completionPrinciple_of_purelyTranscendentalStep`.

*Proof.* The field $K$ is a function field over $k$, so $K$ has finite transcendence degree over $E$, and the set $Y$ is finite. The theorem `hasPropertyM_adjoin_of_algebraicIndependent` of the module `CompletionPrinciple` adds the elements of $Y$ one at a time. For one element it is `CompletionPrinciple.hasPropertyM_of_transcendental`, the Lean form of Proposition 8.4.7 for one variable. Its proof uses the states of the polynomial extension (`PolynomialState.exists_isState_polynomial`, Lemma 8.4.4) and a Taylor center (`CompletionPrinciple.exists_taylor_center`, Lemma 8.4.6 for one variable). This gives `PurelyTranscendentalStep`. Next, $k(E \cup Y)$ contains $E$, so it is dense in $K$ (`DenseSubfield.of_le`). The field $K$ is finite and separable over $k(E \cup Y)$. The transfer of M along a dense finite separable extension, Theorem 5.10.3, gives M($K$). In Lean this is `T2Transfer.transfer_holds`, which uses an étale generator (`T1EtaleLift.exists_isEtaleGenerator`). $\square$

The Lean proof of Theorem 8.10.3 does not use that $k$ is algebraically closed, the characteristic, the rank of $\nu$ or the residue field. These hypotheses are in the statement only because the other named statements have them.

### Target T4 in Lean

**Theorem 8.10.4 (Target T4 in Lean, with no hypothesis).** For each $p$ the following hold.

1. `PerturbationInClosure p` and `RationalFieldM p`. With Theorem 8.10.3, they give `T4Hypotheses p`.
2. `PropertyMCompleteFirstLevel p` and `LocalUniformizationCompleteFirstLevel p`.
3. `HenselianRationalCompleteFirstLevel p`.

So Corollary 8.1.3 is proved in Lean for each prime $p$, with its three conclusions: $F$ is henselian rational over $k$ in the form of Definition 8.10.1, item 6, M($F$) holds, and $\nu$ has local uniformization on $F$.

Status: proved on main (#PRNUM). The types of these theorems contain no named statement. The pull request reports that `#print axioms` lists only `propext`, `Classical.choice` and `Quot.sound` for them (Remark 8.10.10). It closes boxes A1, A2 and A3 of #676 and Level 7 of its plan, in the form with $t_1 \in F$.

Lean: `T4Final.rationalFieldM_holds`, `T4Final.hypotheses_holds`, `T4Final.propertyMCompleteFirstLevel_holds`, `T4Final.localUniformizationCompleteFirstLevel_holds` and `T4Final.henselianRationalCompleteFirstLevel_holds` in the module `T4Final` (#PRNUM). They use `T4Perturbation.perturbationInClosure_holds` in the module `T4Perturbation` (#724) and `T4HenselianRational.henselianRationalCompleteFirstLevel_of_perturbation` in the module `T4HenselianRational` (#714).

*Proof.* Fix $p$. The proof joins three named statements and the two conditional theorems.

1. `CompletionPrinciple p` is Theorem 8.10.3 (#700).
2. `PerturbationInClosure p` is `T4Perturbation.perturbationInClosure_holds` (#724). It is the theorem `T4Perturbation.exists_valuation_sub_lt_of_near` with $e = y_0$. That theorem is the density part of Theorem 8.7.3 for $\Omega = F$ and $t = t_1$, with $\nu(e)$ in the place of $\lambda$. Its proof follows Sections 8.6 and 8.7: the Taylor bound `T4TaylorBound.taylorBound` (Theorem 8.6.7, part 1), the estimate for a substitution (Lemma 8.7.1), and a Newton iteration in the closure of $k(x, z)$ in $F$ (Lemma 8.7.2). Remark 8.10.8 gives the details.
3. `RationalFieldM p` is `T4Final.rationalFieldM_holds`. The reduction `T4RationalField.rationalFieldM_of_propertyM` (#696, Proposition 8.10.6) takes as a hypothesis the M form of Target T1 for each $r$, for $p$ prime. For $p$ prime this hypothesis is `T1PropertyM.propertyMDefectOneFinitelyGenerated_holds p r` (#712, Theorem 4.8.24). The Lean term gives the primality of $p$ to this theorem as an instance (`Fact.mk`).
4. `T4Final.hypotheses_holds p` puts steps 1, 2 and 3 into the structure `T4Hypotheses p`. Theorem 8.10.2 applied to it gives `propertyMCompleteFirstLevel_holds` and `localUniformizationCompleteFirstLevel_holds`.
5. `T4HenselianRational.henselianRationalCompleteFirstLevel_of_perturbation` (#714) takes `PerturbationInClosure p` as its only hypothesis, so step 2 gives `henselianRationalCompleteFirstLevel_holds`. Its proof is the Lean form of Lemma 8.9.1 for $t_1 \in F$. There is $z \notin F^p(x)$ such that $k(x, z)$ is dense in $F$ (`T4PBasis.exists_dense_not_mem_adjoin`), and $(x, z)$ is a part of a $p$-basis $B$ of $F$ (`T4HenselianRational.exists_isPBasis_insert`). The field $k(B)$ contains $k(x, z)$, so it is dense in $F$, and $F$ is separable over $k(B)$. So each $a \in F$ is separable over $k(B)$ and a limit of elements of $k(B)$. The element form of Lemma 8.4.8, `mem_henselization_of_isSeparable` (#714), puts $a$ in the henselization of $k(B)$ in $\Omega$. $\square$

The proof does not separate the cases $\lambda < \infty$ and $\lambda = \infty$ at the top. The case split is inside `T4PBasis.exists_dense_not_mem_adjoin`, and only the case $\lambda < \infty$ uses `PerturbationInClosure`.

**Corollary 8.10.5 (Target T4 in dimension four).** Let $p$ be prime, let $k$ be algebraically closed of characteristic $p$, and let $(F, \nu)$ be a valued function field over $k$ of rank one with $\operatorname{trdeg}_kF = 4$. Let $m \ge 1$ and $s \ge 1$ be integers with $m + s = 4$, and let $x \in F^m$ and $t_1 \in F$ satisfy `IsCompleteOverFirstLevel`. Then M($F$) holds, $\nu$ has local uniformization on $F$, and $F$ is henselian rational over $k$ in the form of Definition 8.10.1, item 6. The pairs $(m, s)$ of the statement are exactly $(1, 3)$, $(2, 2)$ and $(3, 1)$.

Status: proved on main (#PRNUM) for M and local uniformization. This is box A5 of #676. The text of box A5 names only the case $m = s = 2$. The Lean theorems cover each pair with $m + s = 4$. The henselian rationality has no Lean name of its own in dimension four. It is Theorem 8.10.4, part 3, for these fields.

Lean: `T4Final.propertyM_dimFour` and `T4Final.localUniformization_dimFour` in the module `T4Final`. Their hypotheses are: $p$ is prime, $k$ is algebraically closed with `CharP k p`, $F$ is a function field over $k$, the valuation ring $V$ contains $k$ and has Krull dimension $1$, $0 < m$, $1 \le s$, $m + s = 4$, $\operatorname{trdeg}_kF = 4$, and `IsCompleteOverFirstLevel`. The conclusions are `HasPropertyM` and `HasLocalUniformization`.

*Proof.* From $m + s = 4$ and $\operatorname{trdeg}_kF = 4$ we get $\operatorname{trdeg}_kF = m + s$. So $(F, x, t_1)$ satisfies the hypotheses of Corollary 8.1.3, and Theorem 8.10.4 gives the three claims. In Lean the proof rewrites the hypothesis $\operatorname{trdeg}_kF = 4$ with $m + s = 4$, and then it applies `propertyMCompleteFirstLevel_holds` or `localUniformizationCompleteFirstLevel_holds`.

For the pairs: $s = 4 - m$, and the conditions $m \ge 1$ and $s \ge 1$ give $1 \le m \le 3$. So $m \in \{1, 2, 3\}$, and $(m, s)$ is $(1, 3)$, $(2, 2)$ or $(3, 1)$. $\square$

The last claim says only that no other pair satisfies the hypotheses. The integer $m$ is the rational rank of the value group of $F$, because $\Gamma_F = \Gamma \cong \mathbb{Z}^m$ (Theorem 8.5.3, part 2). The residue field of $F$ is $k$. So $s = \operatorname{trdeg}_kF - m$ is the transcendence defect of $\nu$ on $F$, and $s \ge 1$ says that $\nu$ is not an Abhyankar valuation on $F$. The three pairs have different meanings.

1. The pair $(1, 3)$. Here $m = 1$, so the value group $\mathbb{Z}\nu(x_1)$ is discrete, and $\lambda = \infty$ (Lemma 8.6.3, part 2, and Exercise 4 of Section 8.1). So $K_0 = k(x_1)$ is dense in $F$, and $(F, \nu)$ is in the complete case of Section 2.7. Local uniformization in this case is known in substance by [KK09, Theorem 1.5] (Remark 8.1.5, part 2).
2. The pair $(3, 1)$. Here $s = 1$, and Theorem 4.1.3 (Target T1) gives M($F$) and local uniformization (Remark 8.1.5, part 1).
3. The pair $(2, 2)$. This is the row $(2, 2)$ of the table of Section 2.7 (Remark 8.1.6). If $\lambda = \infty$, it is the complete case again. If $\lambda < \infty$, it is the new case of Target T4 in dimension four (Remark 8.1.5). Example 8.1.7 is a field of this case with $\lambda = 1$. The example itself is not in Lean.

The Lean proof treats the three pairs with one proof. It does not use [KK09] for the pair $(1, 3)$, and it does not use Theorem 4.1.3 directly for the pair $(3, 1)$. Corollary 8.10.5 is not $\mathrm{Res}(p, 4)$. It gives local uniformization only for the fields of the setting of Target T4, and it says nothing on the other valuations of a function field of transcendence degree 4. For the pair $(2, 2)$ with $\lambda < \infty$ we do not know if the field lies outside the complete case for some other subfield (Remark 8.1.6). So the corollary does not claim a case of kernel K3.

### The rational field and Target T1

**Proposition 8.10.6 (the rational field is in the setting of Target T1).** Let $k$ be algebraically closed, let $(F, \nu)$ have rank one over $k$, let $m \ge 1$, let the values of $x_1, \dots, x_m$ be linearly independent over $\mathbb{Q}$, let $z \in F$ be transcendental over $K_0$, and let $E' = k(x, z)$ be immediate over $K_0$. Then the following hold.

1. $E'$ is a function field over $k$, and $\operatorname{trdeg}_kE' = m + 1$.
2. The valuation ring $V \cap E'$ has Krull dimension $1$, and its residue field is $k$.
3. The value group of $E'$ is isomorphic to $\mathbb{Z}^m$. So it is finitely generated, and its rational rank is $m$.

So the M form of Target T1 (Theorem 4.1.3 with this $m$) applies to $E'$, and it gives `RationalFieldM p`.

Status: proved on main (#696). This is the Lean form of Proposition 8.8.1 for the six hypotheses of Target T1. The last sentence is a reduction. The M form of Target T1 is on main as `PropertyMDefectOneFinitelyGenerated p r`, and `T1PropertyM.propertyMDefectOneFinitelyGenerated_holds` (#712, Theorem 4.8.24) proves it for each prime $p$. The theorem `T4Final.rationalFieldM_holds` (#PRNUM) joins it with the reduction, so `RationalFieldM p` is proved on main (Theorem 8.10.4, step 3).

Lean: `T4RationalField.hypotheses_of_rationalField` in the module `T4RationalField`, with the parts `T4RationalField.isFunctionField`, `T4RationalField.trdeg_eq`, `T4RationalField.ringKrullDim_comap_eq_one`, `T4RationalField.algebraMap_residueField_surjective` and `T4RationalField.valueEquiv`. The reduction is `T4RationalField.rationalFieldM_of_propertyM`. It takes the M form of Target T1 for each $r$ as a hypothesis, written out in full. For $p$ prime, this hypothesis is the statement that `T1PropertyM.propertyMDefectOneFinitelyGenerated_holds` proves (#712), and `T4Final.rationalFieldM_holds` applies the reduction to it (#PRNUM).

*Proof.* Proposition 8.8.1 gives each claim. In Lean the six claims are the six hypotheses of Target T1 in the order of the statement of Theorem 4.8.1. The value group is $\mathbb{Z}^m$, because each value of $E'$ is a value of $K_0$, and each value of $K_0$ is the value of exactly one Laurent monomial in $x$ (`T4PBasis.exists_value_eq_of_mem_adjoin`). $\square$

### The design of the proof

**Remark 8.10.7 (named statements, not axioms).** Each step of the proof that was open when #689 was merged is a Lean `def` of type `Prop`, not an `axiom`. An axiom is a fact that Lean accepts with no proof. If the project declared the step as an axiom, then each theorem that uses it would be accepted with no condition, and only the axiom list would show the gap. A named statement works in another way. A theorem that needs the step takes it as a hypothesis, so the step appears in the type of the theorem. For example, the type of `T4Assembly.propertyMCompleteFirstLevel_of_hypotheses` is `T4Hypotheses p → PropertyMCompleteFirstLevel p`. A reader sees from the type alone that the theorem is conditional. When a later pull request proves a named statement, it adds a theorem such as `T4CompletionPrinciple.completionPrinciple_holds : T4Assembly.CompletionPrinciple p`. Then the conditional theorem and the new proof combine into one term, as in Theorem 8.10.4, and no earlier file changes. This is what happened: #700, #724 and #PRNUM proved the named statements, and the theorems of the module `T4Final` have no named statement in their types. The docstrings of the modules `TranscendenceDefectTwo` and `T4Assembly` say that the statements are not axioms. Before #PRNUM they also said that the statements are open or not in Lean. Pull request #PRNUM rewrites these docstrings and names the module `T4Final`.

**Remark 8.10.8 (the Newton route for Lemma 3.57.4).** Section 3.57 proves Lemma 3.57.4 with the maps of Section 3.52 (Remark 8.7.4). These maps extend the Hasse derivatives from $k(\zeta)$ to its henselization and to its completion, and they define the substitution $\sigma_w$ as a convergent series in $m + 1$ variables. A Lean proof on this route needs the completion of a valued field as a valued field, the extension of the derivatives by continuity, and convergent series in several variables. Most of this is not in the library. The Lean proof (#724) follows Sections 8.6 and 8.7 instead. That route uses only the following.

1. Polynomials over $K_0$ and their Hasse derivatives. The library of Lean has these (`Polynomial.hasseDeriv`).
2. The Taylor bound, Theorem 8.6.7, part 1, for $f \in K_0[X]$. In this chapter its proof uses pseudo Cauchy sequences in $K_0$ and the lemma of Kaplansky. The Lean proof `T4TaylorBound.taylorBound` uses the filter of the approximations of $t_1$ (`approxFilter`) in place of a sequence. It uses Lemmas 5 and 8 of Kaplansky (`exists_eventually_valuation_eval_eq` and `eventually_valuation_eval₂_eq_of_hasseDeriv`, module `KaplanskyAlgebraic`), the best approximation of an algebraic element (`exists_bestApprox_of_isAlgebraicallyMaximalIn`, module `KaplanskyAlgebraic`, #542), and the algebraic maximality of $h(K_0)$ (`isAlgebraicallyMaximalIn_henselization_of_hasFreeValues`, module `T1MonomialAlgMax`, #575). The Lean bound has an element $e \ne 0$ with $\nu(e) \ge \lambda$ in the place of $\lambda$. It does not need the sequence $(a_r)$ or the claim $m \ge 2$.
3. One substitution $f(t_1)/g(t_1) \mapsto f(y)/g(y)$ and its estimate (Lemma 8.7.1). In Lean these are `T4Perturbation.valuation_aeval_sub_aeval_mul_lt`, `T4Perturbation.valuation_div_sub_div_mul_lt` and `T4Perturbation.exists_mem_valuation_sub_mul_lt`. The map $\sigma_y$ is not a Lean definition. Lean uses only its values $r(y)/s(y)$.
4. The Newton step (Lemma 8.7.2), the density of $K_0(t_1)$ in $F$, and the archimedean property of the value group. In Lean the Newton step is a part of the proof of `T4Perturbation.exists_valuation_sub_lt_of_near`, and it has no name of its own.

The route moves only $t_1$, and only into a closure. It needs no completion as a Lean object. Lean works in $F$ itself, with the closure `valuationClosure` of $k(x, z)$ in $F$ (module `T1HenselizationDense`, #578), because $k(x, t_1)$ is dense in $F$. The statement `PerturbationInClosure` says that $t_1$ is a limit of elements of $k(x, z)$, and this is a statement about elements of $F$. That is why Lean takes the form of Corollary 8.1.3, with $t_1 \in F$. Remark 8.1.4 shows that this form loses nothing, if part 2 of Theorem 8.1.2 is given.

**Remark 8.10.9 (local uniformization comes from M).** The Lean proof carries the property M through each step, and it gets local uniformization only at the end, from Lemma 8.3.6. There are two reasons. First, the completion principle moves M, and not local uniformization, from $E$ to $E(Y)$. The proof of Proposition 8.4.7 uses states of $E$ and builds states of $E(Y)$ from them. We know no proof that moves local uniformization alone along a purely transcendental extension. Second, Lemma 8.3.6 holds for each valued function field. The Lean theorem has no hypothesis on the rank, the characteristic or the residue field. In Lean it is `hasLocalUniformization_of_hasPropertyM` (module `PropertyMLocalUniformization`, #683). So `localUniformizationCompleteFirstLevel_of_hypotheses` is one line: it applies this theorem to the result of `propertyMCompleteFirstLevel_of_hypotheses`. For $s = 1$ the field $F$ is finite and separable over $k(x, z)$, and a shorter route without M exists (Remark 8.9.4). The Lean proof does not use it, because it does not cover $s \ge 2$.

**Remark 8.10.10 (the axioms check).** The Lean command `#print axioms T` lists the axioms that the proof of the theorem `T` uses. For the main theorems of #683, #689, #696 and #700, and for the theorems of the module `T4Final` (#PRNUM), the pull requests report the three axioms `propext`, `Classical.choice` and `Quot.sound`. These are the standard axioms of Lean and its library: propositional extensionality, the axiom of choice, and the soundness of quotients. The list has no `sorryAx` and no axiom of the project. So no proof has a gap that Lean accepts without a check. The check alone does not show that a theorem is unconditional. A named statement is a hypothesis, not an axiom, so it never appears in the list. To see if a theorem is conditional, read its type. The types of the theorems of `T4Final` contain no named statement. With the axiom list, this shows that Corollary 8.1.3 is proved in Lean with no hypothesis other than its own. We did not run the check for this section. We report what the pull requests say.

**Remark 8.10.11 (what was done, and what is open).** Issue #676 divides the Lean proof into boxes. The work on them was merged in this order.

1. Level 1 of the plan, M gives local uniformization (Lemma 8.3.6): #683.
2. The statements of boxes A1 to A3, the assembly (Theorem 8.10.2), and the $p$-basis steps of boxes D1 to D4 and E6: #689.
3. Boxes C1 to C5, the completion principle (Theorem 8.10.3): #700.
4. Box F1, the hypotheses of Target T1 for $k(x, z)$ (Proposition 8.10.6): #696.
5. Box F2, M($k(x, z)$): the reduction of #696, the M form of Target T1 of #712, and the theorem `T4Final.rationalFieldM_holds` of #PRNUM that joins them.
6. Boxes E1 to E5, the closure, the distance $\lambda$, the Taylor bound and the perturbation: #724, with the closure of #578. This proves `PerturbationInClosure`. So box E6, which #689 proved from `PerturbationInClosure`, now has each of its hypotheses proved.
7. Box A3, the henselian rationality: #714 proves it from `PerturbationInClosure`, and #PRNUM joins it with #724.
8. Boxes A1 and A2, M and local uniformization (Theorem 8.10.4), and box A5, the case of dimension four (Corollary 8.10.5): #PRNUM.

Box A4 is open in Lean. It is the completion form of Target T4: Theorem 8.1.2 with $t_1$ in a valued extension of $F$, such as $\hat F$, and $F$ in the closure of $k(x, t_1)$. By Remark 8.1.4 the completion form follows from Corollary 8.1.3 and part 2 of Theorem 8.1.2. Part 2 in this form is not on main. Work on box A4 exists, but it is not merged. We do not give its names, because the names can change before the merge. Until it is merged, the table gives the completion form the status "in progress, issue #676".

### The table

The table follows the order of the chapter. A row with "none" in the column of the Lean name has no Lean statement. The column "Module" gives the module and the pull request of the Lean name.

| Handbook statement | Lean name | Module | Status |
|---|---|---|---|
| Definition 8.1.1 | `IsCompleteOverFirstLevel` (the form with $t_1 \in F$) | `TranscendenceDefectTwo` (#438) | definition |
| Theorem 8.1.2, the completion form, with $t_1 \in \hat F$ | none on main | | in progress, issue #676 (box A4) |
| Theorem 8.1.2, parts 3 and 4, for $t_1 \in F$ | the rows of Corollary 8.1.3 | `T4Final` (#PRNUM) | proved |
| Corollary 8.1.3, M($F$) | `PropertyMCompleteFirstLevel`, proved by `T4Final.propertyMCompleteFirstLevel_holds` (Theorem 8.10.4) | `TranscendenceDefectTwo` (#438), `T4Final` (#PRNUM) | proved (box A1) |
| Corollary 8.1.3, local uniformization | `LocalUniformizationCompleteFirstLevel`, proved by `T4Final.localUniformizationCompleteFirstLevel_holds` (Theorem 8.10.4) | `TranscendenceDefectTwo` (#438), `T4Final` (#PRNUM) | proved (box A2) |
| Corollary 8.1.3, HR | `T4Assembly.HenselianRationalCompleteFirstLevel`, proved by `T4Final.henselianRationalCompleteFirstLevel_holds` (Theorem 8.10.4) | `T4Assembly` (#689), `T4HenselianRational` (#714), `T4Final` (#PRNUM) | proved (box A3) |
| Corollary 8.1.3 for $\operatorname{trdeg}_kF = 4$, M and local uniformization | `T4Final.propertyM_dimFour`, `T4Final.localUniformization_dimFour` (Corollary 8.10.5) | `T4Final` (#PRNUM) | proved (box A5) |
| Definition 8.2.1 | `DenseSubfield` | `DenseSubfield` | definition |
| Lemma 8.2.2, parts 1 to 3 | `DenseSubfield.eq_top_of_valuation_eq_one`, `DenseSubfield.exists_valuation_sub_lt`, `DenseSubfield.image_eq_range`, `DenseSubfield.exists_valuation_sub_lt_one`, `DenseSubfield.comap_subtype`, `DenseSubfield.of_le` | `DenseSubfield` | proved |
| Lemma 8.2.3 | none; the minimality of the henselization in $\Omega$ is `henselizationOver_le` | `T1Henselization` | not in Lean in this form |
| Lemma 8.2.4 and Lemma 8.2.7 | none | | not in Lean |
| Lemma 8.2.5, part 1, without completeness | `valuationClosure`, `henselianLocalRing_valuationClosure` (for $\Omega$ algebraically closed with an archimedean value group), `henselizationOver_le_valuationClosure` | `T1HenselizationDense` (#578) | proved in this form (box E1); the completeness of the closure and parts 2 to 5 are not in Lean |
| Lemma 8.2.6 | `T1HenselizationDense.henselizationDense_holds` (the fields of Target T1) | `T1HenselizationDense` (#578) | proved for the fields of Target T1; the general form is not in Lean |
| Definitions 8.3.3 and 8.3.5 | `IsState`, `IsMonomial`, `IsLaterState`, `DividesIn`, `IsTotallyOrderedByDivisibility`, `HasPropertyM` | `PropertyM` | definition |
| Lemma 8.3.4, part 1 and the special case of part 2 | `IsState.isUnit_of_valuation_eq_one` (rule (U)), `IsState.mem_of_dividesIn` (rule (C) with $b = 1$), with `IsState.mem`, `IsState.inv_mem` and `IsState.subset_of_isTotallyOrderedByDivisibility` | `PropertyMLocalUniformization` (#683) | proved |
| Lemma 8.3.4, the general part 2 and part 3 | none | | not in Lean |
| Lemma 8.3.6 | `hasLocalUniformization_of_hasPropertyM`, with the conclusion `HasLocalUniformization` | `PropertyMLocalUniformization` (#683), `Statements/LocalUniformization` | proved |
| Lemmas 8.4.1, 8.4.2 and 8.4.3 | none; Theorem 5.10.3 replaces them | | not in Lean |
| Lemma 8.4.4 | `PolynomialState.exists_isState_polynomial` | `PolynomialState` (#700) | proved |
| Definition 8.4.5 | `Polynomial.hasseDeriv` | library of Lean | definition |
| Lemma 8.4.6 | `CompletionPrinciple.exists_taylor_center` (one variable) | `CompletionPrinciple` (#700) | proved |
| Proposition 8.4.7 | `CompletionPrinciple.hasPropertyM_of_transcendental`, `hasPropertyM_adjoin_of_algebraicIndependent`, `T4CompletionPrinciple.purelyTranscendentalStep_holds` | `CompletionPrinciple`, `T4CompletionPrinciple` (#700) | proved |
| Lemma 8.4.8 | none in this form; the element form is `mem_henselization_of_isSeparable`, with `mem_of_isSeparable_of_forall_valuation_sub_lt`; Krasner's lemma for an invariant valuation is `krasner_of_valuation_invariant` | `T4HenselianRational` (#714), `KrasnerValuation` | the element form is proved; the field form is not in Lean |
| Theorem 8.4.9 | `T4CompletionPrinciple.completionPrinciple_holds`, through `T4Assembly.completionPrinciple_of_purelyTranscendentalStep` and `T2Transfer.transfer_holds` | `T4CompletionPrinciple` (#700), `T4Assembly` (#689), `T2Transfer` | proved |
| Lemma 8.5.1 | `linearIndependent_prod_pow_frobenius_of_valuation`, `T1PBasisExists.isPIndependent_image` | `MonomialPBasisValues`, `T1PBasisExists` | proved |
| Lemma 8.5.2 | `T4PBasis.exists_not_mem_adjoin`, `T4PBasis.algebraicIndependent_of_isPBasis`, `T4PBasis.exists_completion_data`, `T4HenselianRational.exists_isPBasis_insert` | `T4PBasis` (#689), `T4HenselianRational` (#714) | proved in the cases that Theorems 8.10.2 and 8.10.4 use |
| Theorem 8.5.3, part 1 ($\hat F = \bar E_1$) | none | | not in Lean |
| Theorem 8.5.3, parts 2 and 3 | `T4PBasis.exists_value_eq`, `T4PBasis.exists_sub_algebraMap_lt_one`, `T4PBasis.isImmediateOver`, `T4PBasis.algebraMap_residueField_surjective`, `T1PBasisExists.isPIndependent_image` | `T4PBasis` (#689), `T1PBasisExists` | proved (boxes D1 and D2) |
| Proposition 8.5.4, the small element $w$ | `T4PBasis.exists_small_not_mem_adjoin` | `T4PBasis` (#689) | proved |
| Proposition 8.5.4 with Corollary 8.7.5 | `T4PBasis.exists_dense_not_mem_adjoin`, with `T4Perturbation.perturbationInClosure_holds` | `T4PBasis` (#689), `T4Perturbation` (#724) | proved from the named statement `PerturbationInClosure`, which is proved (box E6) |
| Definition 8.6.1 | `IsPseudoCauchySeq`, `IsPseudoLimit`, `IsTranscendentalType` | `PropertyM` | definition |
| Lemmas 8.6.2 and 8.6.4 | none in this form; the dominant index of `T9Kaplansky.exists_dominant_index` is a related statement | `T9Kaplansky` (#694) | not in Lean in this form |
| Lemma 8.6.3, part 2, first claim (the supremum is not attained) | `T4TaylorBound.exists_valuation_sub_lt_of_isImmediateOver` | `T4TaylorBound` (#724) | proved (box E2) |
| Lemma 8.6.3, the other claims | none in this form; Lean uses an element $e$ with $\nu(e) \ge \lambda$ and the filter `approxFilter` | | not in Lean |
| Lemma 8.6.5 | none in this form; the algebraic maximality of $h(K_0)$ is `isAlgebraicallyMaximalIn_henselization_of_hasFreeValues`, and the constant values near $t_1$ come from `exists_eventually_valuation_eval_eq` | `T1MonomialAlgMax` (#575), `KaplanskyAlgebraic` | not in Lean in this form; Lean uses filters in place of sequences |
| Lemma 8.6.6 | `T9Kaplansky.exists_valuation_eval_eq_aeval`, `T9Kaplansky.exists_valuation_aeval_hasseDeriv_mul_lt` (for a sequence of transcendental type over any field $E$) | `T9Kaplansky` (#694) | proved in a general form |
| Theorem 8.6.7, part 1 | `T4TaylorBound.taylorBound` (for $f \in K_0[X]$, with $\nu(e) \ge \lambda$ in the place of $\lambda$), with the abstract form `T4TaylorBound.taylor_of_isAlgebraicallyMaximalIn` | `T4TaylorBound` (#724) | proved in this form (box E4) |
| Theorem 8.6.7, part 2 | `T4Perturbation.valuation_aeval_sub_aeval_mul_lt` (for $y \in F$, with $\nu(e)$ in the place of $\lambda$) | `T4Perturbation` (#724) | proved in this form |
| Corollary 8.6.8 | `T4TaylorBound.exists_valuation_le_of_aeval_eq_zero` (an abstract form: a root of a nonzero polynomial over $K$ is not nearer to $t$ than each element of $K$) | `T4TaylorBound` (#724) | proved in an abstract form (box E3) |
| Lemma 8.7.1 | `T4Perturbation.exists_mem_valuation_sub_mul_lt`, with `T4Perturbation.valuation_aeval_sub_aeval_mul_lt` and `T4Perturbation.valuation_div_sub_div_mul_lt` (the estimate for $\sigma_y(c) = r(y)/s(y)$; $\sigma_y$ is not a Lean definition) | `T4Perturbation` (#724) | proved in this form |
| Lemma 8.7.2 | none; the Newton step is a part of the proof of `T4Perturbation.exists_valuation_sub_lt_of_near` | `T4Perturbation` (#724) | not in Lean as a separate statement |
| Theorem 8.7.3, the density part, for $\Omega = F$ and $t = t_1 \in F$ | `T4Perturbation.exists_valuation_sub_lt_of_near`, `T4Perturbation.denseSubfield_adjoin_of_near`, `T4Perturbation.perturbationInClosure_holds` (the named statement `T4Assembly.PerturbationInClosure`) | `T4Perturbation` (#724), `T4Assembly` (#689) | proved (box E5) |
| Theorem 8.7.3, the transcendence of $z$, and the general $\Omega$ | none | | not in Lean |
| Corollary 8.7.5 | `T4PBasis.exists_dense_not_mem_adjoin`, with `T4Perturbation.perturbationInClosure_holds` | `T4PBasis` (#689), `T4Perturbation` (#724) | proved from the named statement `PerturbationInClosure`, which is proved (box E6); part 2 is not in Lean |
| Proposition 8.7.6 | `T4Perturbation.denseSubfield_monomial_of_infinite_distance` ($K_0$ is dense in $F$), and the case $\lambda = \infty$ of `T4PBasis.exists_dense_not_mem_adjoin` | `T4Perturbation` (#724), `T4PBasis` (#689) | proved in this form for $t_1 \in F$ |
| Proposition 8.7.9 | none | | not in Lean |
| Proposition 8.8.1 | `T4RationalField.hypotheses_of_rationalField` | `T4RationalField` (#696) | proved (box F1) |
| Theorem 8.8.2 | `T4Assembly.RationalFieldM`, proved by `T4Final.rationalFieldM_holds` through `T4RationalField.rationalFieldM_of_propertyM` and `T1PropertyM.propertyMDefectOneFinitelyGenerated_holds` | `T4Assembly` (#689), `T4RationalField` (#696), `T1PropertyM` (#712), `T4Final` (#PRNUM) | proved for $k(x, z)$ immediate over $K_0$ (box F2) |
| Proposition 8.8.4 | none | | not in Lean |
| Theorem 8.8.5 | none; the chart step for local uniformization is `T1RationalChart.hasLocalUniformization` | `T1RationalChart` | not in Lean |
| Lemma 8.9.1 | `T4HenselianRational.henselianRationalCompleteFirstLevel_of_perturbation` (the consequence $F \subseteq h(k(B))$ for $t_1 \in F$), with `mem_henselization_of_isSeparable` | `T4HenselianRational` (#714) | the consequence for $F$ is proved; the equality $F^h = h(k(y))$ is not in Lean in this form |
| Theorem 8.9.2, M and local uniformization | `T4Assembly.propertyMCompleteFirstLevel_of_hypotheses`, `T4Assembly.localUniformizationCompleteFirstLevel_of_hypotheses`, with `T4Final.hypotheses_holds` | `T4Assembly` (#689), `T4Final` (#PRNUM) | proved from named statements: `T4Hypotheses` (Theorem 8.10.2), which is proved (Theorem 8.10.4) |
| Theorem 8.9.2, HR | `T4Final.henselianRationalCompleteFirstLevel_holds` | `T4HenselianRational` (#714), `T4Final` (#PRNUM) | proved for $t_1 \in F$ (box A3) |

The remarks and the examples of Sections 8.1 to 8.9 are not in Lean, and the table omits them.

### Exercises

1. Read the Lean statement `T4Assembly.PerturbationInClosure` and write it in words with the additive valuation $\nu$. Let $\lambda$ be the distance of $t_1$ to $K_0$. (a) Show that the hypothesis on $y_0$ and $z$ gives $\nu(z - t_1) > \lambda$. (b) Conversely, let $\lambda < \infty$ and let $z \in F$ with $\nu(z - t_1) > \lambda$. Show that some $y_0$ satisfies the hypothesis of the Lean statement. So the Lean form loses nothing. Hint: the Lean inequality `V.valuation y₀ ≤ V.valuation (t₁ - c)` is $\nu(t_1 - c) \le \nu(y_0)$, so $\lambda \le \nu(y_0)$. For (b), Lemma 8.6.3, part 2, gives $m \ge 2$. So the group $\Gamma = \nu(K_0^\times)$ is dense in $\mathbb{R}$, and a Laurent monomial $y_0$ in $x$ has $\lambda < \nu(y_0) < \nu(z - t_1)$.
2. Proposition 8.10.6 lists the hypotheses of Target T1 that the rational field $E' = k(x, z)$ satisfies. For each of the six hypotheses of Theorem 4.8.1 with $r = m$, find the hypotheses of `RationalFieldM` that give it. Which hypothesis of Target T1 needs no hypothesis of `RationalFieldM` at all? Hint: $E'$ is generated over $k$ by $m + 1$ elements, so it is a function field with no hypothesis. The linear independence of the values gives that $x$ is algebraically independent over $k$, and with the transcendence of $z$ this gives the transcendence degree $m + 1$. The rank one of $F$ and $m \ge 1$ give the Krull dimension $1$. The immediacy of $E'$ over $K_0$ gives the residue field $k$, and with the linear independence it gives the value group $\mathbb{Z}^m$, which is finitely generated of rational rank $m$.
3. A file declares `axiom pert (p : ℕ) : T4Assembly.PerturbationInClosure p` and uses it to prove `PropertyMCompleteFirstLevel p` from `RationalFieldM p`. What does `#print axioms` show for the new theorem? What does the type of the theorem show? Compare with `T4Final.propertyMCompleteFirstLevel_holds` of Theorem 8.10.4. Hint: Remark 8.10.10. The axiom list shows `pert` next to the three standard axioms, and the type shows only `RationalFieldM`. For `T4Final.propertyMCompleteFirstLevel_holds` the axiom list shows only the three standard axioms, and the type shows no named statement.

### What this section does not prove

- The completion form of Theorem 8.1.2, with $t_1 \in \hat F$, is not proved in Lean (box A4). Work on it exists, but it is not merged. Corollary 8.1.3, the form with $t_1 \in F$, is proved in Lean (Theorem 8.10.4).
- The statements of the table with the status "not in Lean" have no Lean form. The Lean proof does not need them, because it takes another route at these places: for example filters in place of pseudo Cauchy sequences in Section 8.6, and the closure in $F$ in place of the completion in Section 8.7.
- The Lean form of Theorem 8.8.2 covers only the case that the assembly needs: $k(x, z)$ immediate over $K_0$. The handbook proves Theorem 8.8.2 for the field $E'$ of Proposition 8.8.1 from Theorem 5.14.4. Lean uses the M form of Target T1 instead (Theorem 4.1.3, Theorem 4.8.24, #712). Theorem 5.14.4 is not in Lean.
- Target T4 is a result of this project with a written proof and no outside reading. Its Lean proof is a check of the form with $t_1 \in F$. It is not a review of the handbook text by an outside expert.
- Corollary 8.10.5 gives local uniformization in transcendence degree 4 only for the fields of the setting of Target T4. Local uniformization in characteristic $p$ in dimension 4 or more is open in general, and the resolution of singularities in characteristic $p$ in dimension 4 or more is open. The problem $\mathrm{Res}(p, 4)$ stays open. This section does not prove them, and it does not claim a case of kernel K3 (Conjecture 2.7.12).

### Status

- The Lean statements, names, modules and pull requests of this section were read from main of tamnd/singularity-lean after #683, #689, #696, #700, #712, #714 and #724, and from the branch of #PRNUM for the module `T4Final`. The Lean proofs were not run for this section. The axiom lists are those that the pull requests report.
- This text assumes that #PRNUM is merged. Before that merge, the module `T4Final` is not on main, and the rows that name it are proved only on the branch of that pull request.
- The work on box A4 of #676 is not merged. The section does not claim that it is proved, and it does not give its Lean names.
- The docstrings of the modules `T4Assembly` and `TranscendenceDefectTwo` on main before #PRNUM still say that the named statements and Target T4 are open or not in Lean. They were written before #700, #714 and #724. Pull request #PRNUM rewrites them.
- The Lean lines of Sections 8.1 to 8.9 were made to agree with the table of this section.
- The translation of each Lean statement into the language of this chapter is ours, and it had no independent check. No second reader has checked this section.

### Notes and references

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Lemmas 5 and 8 on the values of a polynomial near a limit, used in the Taylor bound, in the module `KaplanskyAlgebraic` and in the module `T9Kaplansky`.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). The method of the completion principle and of the Krasner step, and the complete case of Corollary 8.10.5 for the pair $(1, 3)$.
- The tracking issue of the Lean proof is tamnd/singularity-lean#676. Its boxes A1 to F2 and its levels 0 to 7 give the plan. The merged pull requests are #683 (Lemma 8.3.6), #689 (the assembly and the $p$-basis steps), #696 (the rational field), #700 (the completion principle), #712 (the M form of Target T1), #714 (the henselian rationality from the perturbation) and #724 (the Taylor bound and the perturbation). Pull request #PRNUM (module `T4Final`) joins them into Theorem 8.10.4 and Corollary 8.10.5.
