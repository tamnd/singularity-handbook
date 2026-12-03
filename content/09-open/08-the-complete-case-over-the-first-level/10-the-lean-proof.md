---
title: The Lean proof
nodes: []
sources: [Kap42, KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The Lean proof

This section describes the Lean proof of Corollary 8.1.3 in the project tamnd/singularity-lean (tracking issue tamnd/singularity-lean#676). The formal proof is not complete. Lean states Target T4 in the form of Corollary 8.1.3, with $t_1 \in F$. Lean reduces it to named statements, and it proves some of them. Definition 8.10.1 lists the named statements. Theorem 8.10.2 is the Lean assembly, Theorem 8.10.3 is the Lean completion principle, and Proposition 8.10.4 says what remains on main. Proposition 8.10.5 checks that the rational field $k(x, z)$ is in the setting of Target T1. Remarks 8.10.6 to 8.10.10 explain the design of the proof. The table at the end gives, for each statement of Sections 8.1 to 8.9, the Lean name, the module and the status. The section is for a reader who wants to find the Lean proof of a statement of this chapter, or who wants to check what is proved and what is open.

### Conventions

Lean writes valuations multiplicatively, and a smaller value means a nearer point. We translate each Lean statement into the additive valuation $\nu$ of this chapter. So the Lean inequality $v(a) < v(b)$ is $\nu(a) > \nu(b)$ here. Each module is the file `Singularity/Valuation/<Module>.lean` of tamnd/singularity-lean, except `Statements/LocalUniformization`, which is the file `Singularity/Statements/LocalUniformization.lean`. We write a Lean name without the prefix `Singularity.`. A number like #700 is a pull request of tamnd/singularity-lean. "On main" means the commit 21693eb of the branch main, after #700. In Lean the function field is called $F$ or $K$, the valuation ring is $V$, and $K_0 = k(x)$ is written `IntermediateField.adjoin k (Set.range x)`.

The status column of the table uses these words.

- *proved*: a Lean theorem on main proves the statement, and no named statement is a hypothesis of that theorem.
- *proved from named statements*: a Lean theorem on main proves the statement, and its hypotheses include named statements that are not proved on main. We name them.
- *in progress, issue #676*: the statement is not proved on main. Work on it exists, but it is not merged. We do not claim that it is proved.
- *open*: the statement is a named statement on main, and no proof of it exists in the project.
- *definition*: a Lean definition, not a statement.
- *not in Lean*: no Lean statement has this form, and the Lean proof does not need it.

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

**Proposition 8.10.4 (what remains on main).** For each $p$, `PerturbationInClosure p` and `RationalFieldM p` imply `PropertyMCompleteFirstLevel p` and `LocalUniformizationCompleteFirstLevel p`.

Status: it follows in one line from Theorems 8.10.2 and 8.10.3, which are on main. Its hypotheses are the named statements `PerturbationInClosure` and `RationalFieldM`. There is no Lean name for this statement on main.

Lean: the proof is the term `T4Assembly.propertyMCompleteFirstLevel_of_hypotheses ⟨T4CompletionPrinciple.completionPrinciple_holds p, h₁, h₂⟩`, and the same term with `localUniformizationCompleteFirstLevel_of_hypotheses`. We did not compile this term for this section.

*Proof.* Theorem 8.10.3 gives the field `completion` of `T4Hypotheses p`. The hypotheses give the two other fields. Theorem 8.10.2 gives the claims. $\square$

**Proposition 8.10.5 (the rational field is in the setting of Target T1).** Let $k$ be algebraically closed, let $(F, \nu)$ have rank one over $k$, let $m \ge 1$, let the values of $x_1, \dots, x_m$ be linearly independent over $\mathbb{Q}$, let $z \in F$ be transcendental over $K_0$, and let $E' = k(x, z)$ be immediate over $K_0$. Then the following hold.

1. $E'$ is a function field over $k$, and $\operatorname{trdeg}_kE' = m + 1$.
2. The valuation ring $V \cap E'$ has Krull dimension $1$, and its residue field is $k$.
3. The value group of $E'$ is isomorphic to $\mathbb{Z}^m$. So it is finitely generated, and its rational rank is $m$.

So the M form of Target T1 (Theorem 4.1.3 with this $m$) applies to $E'$, and it gives `RationalFieldM p`.

Status: proved on main (#696). This is the Lean form of Proposition 8.8.1 for the six hypotheses of Target T1. The last sentence is a reduction. The M form of Target T1 is now on main as `Singularity.PropertyMDefectOneFinitelyGenerated p r`, and `Singularity.T1PropertyM.propertyMDefectOneFinitelyGenerated_holds` (#712, Theorem 4.8.24) proves it for each prime $p$. No theorem on main joins it with the reduction yet.

Lean: `T4RationalField.hypotheses_of_rationalField` in the module `T4RationalField`, with the parts `T4RationalField.isFunctionField`, `T4RationalField.trdeg_eq`, `T4RationalField.ringKrullDim_comap_eq_one`, `T4RationalField.algebraMap_residueField_surjective` and `T4RationalField.valueEquiv`. The reduction is `T4RationalField.rationalFieldM_of_propertyM`. It takes the M form of Target T1 for each $r$ as a hypothesis, written out in full. For $p$ prime, this hypothesis is the statement that `T1PropertyM.propertyMDefectOneFinitelyGenerated_holds` proves (#712).

*Proof.* Proposition 8.8.1 gives each claim. In Lean the six claims are the six hypotheses of Target T1 in the order of the statement of Theorem 4.8.1. The value group is $\mathbb{Z}^m$, because each value of $E'$ is a value of $K_0$, and each value of $K_0$ is the value of exactly one Laurent monomial in $x$ (`T4PBasis.exists_value_eq_of_mem_adjoin`). $\square$

### The design of the proof

**Remark 8.10.6 (named statements, not axioms).** Each open step of the proof is a Lean `def` of type `Prop`, not an `axiom`. An axiom is a fact that Lean accepts with no proof. If the project declared the step as an axiom, then each theorem that uses it would be accepted with no condition, and only the axiom list would show the gap. A named statement works in another way. A theorem that needs the step takes it as a hypothesis, so the step appears in the type of the theorem. For example, the type of `T4Assembly.propertyMCompleteFirstLevel_of_hypotheses` is `T4Hypotheses p → PropertyMCompleteFirstLevel p`. A reader sees from the type alone that the theorem is conditional. When a later pull request proves a named statement, it adds a theorem such as `T4CompletionPrinciple.completionPrinciple_holds : T4Assembly.CompletionPrinciple p`. Then the conditional theorem and the new proof combine into one term, as in Proposition 8.10.4, and no earlier file changes. The docstrings of the modules `TranscendenceDefectTwo` and `T4Assembly` say this: the statements are not axioms, and no theorem of the library assumes them.

**Remark 8.10.7 (the Newton route for Lemma 3.57.4).** Section 3.57 proves Lemma 3.57.4 with the maps of Section 3.52 (Remark 8.7.4). These maps extend the Hasse derivatives from $k(\zeta)$ to its henselization and to its completion, and they define the substitution $\sigma_w$ as a convergent series in $m + 1$ variables. A Lean proof on this route needs the completion of a valued field as a valued field, the extension of the derivatives by continuity, and convergent series in several variables. Most of this is not in the library. The Lean plan follows Sections 8.6 and 8.7 instead. That route uses only the following.

1. Polynomials over $K_0$ and their Hasse derivatives. The library of Lean has these (`Polynomial.hasseDeriv`).
2. The Taylor bound, Theorem 8.6.7. In this chapter its proof uses pseudo Cauchy sequences in $K_0$ and the lemma of Kaplansky. Lean has the lemma of Kaplansky in the Hasse form for Target T9 (module `T9Kaplansky`, #694).
3. One substitution $f(t_1)/g(t_1) \mapsto f(y)/g(y)$ and its estimate (Lemma 8.7.1).
4. The Newton step (Lemma 8.7.2), the density of $K_0(t_1)$ in $F$, and the archimedean property of the value group.

The route moves only $t_1$, and only into a closure. It needs no completion as a Lean object: the statement `PerturbationInClosure` says that $t_1$ is a limit of elements of $k(x, z)$, and this is a statement about elements of $F$. That is why Lean takes the form of Corollary 8.1.3, with $t_1 \in F$. Remark 8.1.4 shows that this form loses nothing.

**Remark 8.10.8 (local uniformization comes from M).** The Lean proof carries the property M through each step, and it gets local uniformization only at the end, from Lemma 8.3.6. There are two reasons. First, the completion principle moves M, and not local uniformization, from $E$ to $E(Y)$. The proof of Proposition 8.4.7 uses states of $E$ and builds states of $E(Y)$ from them. We know no proof that moves local uniformization alone along a purely transcendental extension. Second, Lemma 8.3.6 holds for each valued function field. The Lean theorem has no hypothesis on the rank, the characteristic or the residue field. In Lean it is `hasLocalUniformization_of_hasPropertyM` (module `PropertyMLocalUniformization`, #683). So `localUniformizationCompleteFirstLevel_of_hypotheses` is one line: it applies this theorem to the result of `propertyMCompleteFirstLevel_of_hypotheses`. For $s = 1$ the field $F$ is finite and separable over $k(x, z)$, and a shorter route without M exists (Remark 8.9.4). The Lean plan does not use it, because it does not cover $s \ge 2$.

**Remark 8.10.9 (the axioms check).** The Lean command `#print axioms T` lists the axioms that the proof of the theorem `T` uses. For the main theorems of #683, #689, #696 and #700 the pull requests report the three axioms `propext`, `Classical.choice` and `Quot.sound`. These are the standard axioms of Lean and its library: propositional extensionality, the axiom of choice, and the soundness of quotients. The list has no `sorryAx` and no axiom of the project. So no proof has a gap that Lean accepts without a check. The check does not show that a theorem is unconditional. A named statement is a hypothesis, not an axiom, so it never appears in the list. To see if a theorem is conditional, read its type. We did not run the check for this section. We report what the pull requests say.

**Remark 8.10.10 (work in progress).** The work on the open boxes of #676 is not merged. We give its plan, and not its new names, because the names can change before the merge. The names below are on main. The Taylor bound (boxes E3 and E4) follows Theorem 8.6.7 and Corollary 8.6.8. It uses filters of approximations in place of sequences, the algebraic maximality of $h(K_0)$ from `isAlgebraicallyMaximalIn_henselization_of_hasFreeValues` (module `T1MonomialAlgMax`, Lemma 8.6.5), and the best approximation of an algebraic element (`exists_bestApprox_of_isAlgebraicallyMaximalIn`, module `KaplanskyAlgebraic`). The perturbation (box E5) follows Lemmas 8.7.1 and 8.7.2 and Theorem 8.7.3, and it ends with a proof of `PerturbationInClosure`. Box F2 needs the M form of Target T1, Theorem 4.1.3, in Lean. Pull request #712 proves it for each prime $p$ (Theorem 4.8.24), with the descent of Target T1 (Section 4.8), Proposition 5.9.2 and the transfer of Theorem 5.10.3. Box F2 still needs a theorem that applies `T4RationalField.rationalFieldM_of_propertyM` to this proof. We know of no work on the henselian rationality (box A3, `HenselianRationalCompleteFirstLevel`). Until these parts are merged, the table gives them the status "in progress, issue #676" or "open".

### The table

The table follows the order of the chapter. A row with "none" in the column of the Lean name has no Lean statement. The column "Module" gives the module and the pull request of the Lean name.

| Handbook statement | Lean name | Module | Status |
|---|---|---|---|
| Definition 8.1.1 | `IsCompleteOverFirstLevel` (the form with $t_1 \in F$) | `TranscendenceDefectTwo` (#438) | definition |
| Theorem 8.1.2, parts 1, 2 and 4 (the completion form) | none; Lean uses Corollary 8.1.3 | | not in Lean |
| Theorem 8.1.2, part 3 (HR) | `T4Assembly.HenselianRationalCompleteFirstLevel` | `T4Assembly` (#689) | open (box A3) |
| Corollary 8.1.3, M($F$) | `PropertyMCompleteFirstLevel`, proved by Proposition 8.10.4 | `TranscendenceDefectTwo` (#438), `T4Assembly` (#689) | proved from named statements: `PerturbationInClosure`, `RationalFieldM` |
| Corollary 8.1.3, local uniformization | `LocalUniformizationCompleteFirstLevel`, proved by Proposition 8.10.4 | `TranscendenceDefectTwo` (#438), `T4Assembly` (#689) | proved from named statements: `PerturbationInClosure`, `RationalFieldM` |
| Corollary 8.1.3, HR | `T4Assembly.HenselianRationalCompleteFirstLevel` | `T4Assembly` (#689) | open (box A3) |
| Definition 8.2.1 | `DenseSubfield` | `DenseSubfield` | definition |
| Lemma 8.2.2, parts 1 to 3 | `DenseSubfield.eq_top_of_valuation_eq_one`, `DenseSubfield.exists_valuation_sub_lt`, `DenseSubfield.image_eq_range`, `DenseSubfield.exists_valuation_sub_lt_one`, `DenseSubfield.comap_subtype`, `DenseSubfield.of_le` | `DenseSubfield` | proved |
| Lemma 8.2.3 | none; the minimality of the henselization in $\Omega$ is `henselizationOver_le` | `T1Henselization` | not in Lean in this form |
| Lemmas 8.2.4, 8.2.5 and 8.2.7 | none | | not in Lean |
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
| Lemma 8.4.8 | none; Krasner's lemma for an invariant valuation is `krasner_of_valuation_invariant` | `KrasnerValuation` | not in Lean |
| Theorem 8.4.9 | `T4CompletionPrinciple.completionPrinciple_holds`, through `T4Assembly.completionPrinciple_of_purelyTranscendentalStep` and `T2Transfer.transfer_holds` | `T4CompletionPrinciple` (#700), `T4Assembly` (#689), `T2Transfer` | proved |
| Lemma 8.5.1 | `linearIndependent_prod_pow_frobenius_of_valuation`, `T1PBasisExists.isPIndependent_image` | `MonomialPBasisValues`, `T1PBasisExists` | proved |
| Lemma 8.5.2 | `T4PBasis.exists_not_mem_adjoin`, `T4PBasis.algebraicIndependent_of_isPBasis`, `T4PBasis.exists_completion_data` | `T4PBasis` (#689) | proved in the cases that Theorem 8.10.2 uses |
| Theorem 8.5.3, part 1 ($\hat F = \bar E_1$) | none | | not in Lean |
| Theorem 8.5.3, parts 2 and 3 | `T4PBasis.exists_value_eq`, `T4PBasis.exists_sub_algebraMap_lt_one`, `T4PBasis.isImmediateOver`, `T4PBasis.algebraMap_residueField_surjective`, `T1PBasisExists.isPIndependent_image` | `T4PBasis` (#689), `T1PBasisExists` | proved (boxes D1 and D2) |
| Proposition 8.5.4, the small element $w$ | `T4PBasis.exists_small_not_mem_adjoin` | `T4PBasis` (#689) | proved |
| Proposition 8.5.4 with Corollary 8.7.5 | `T4PBasis.exists_dense_not_mem_adjoin` | `T4PBasis` (#689) | proved from the named statement `PerturbationInClosure` (box E6) |
| Definition 8.6.1 | `IsPseudoCauchySeq`, `IsPseudoLimit`, `IsTranscendentalType` | `PropertyM` | definition |
| Lemmas 8.6.2 and 8.6.4 | none in this form; the dominant index of `T9Kaplansky.exists_dominant_index` is a related statement | `T9Kaplansky` (#694) | not in Lean in this form |
| Lemma 8.6.3 | none on main | | in progress, issue #676 |
| Lemma 8.6.5 | none on main; the algebraic maximality of $h(K_0)$ is `isAlgebraicallyMaximalIn_henselization_of_hasFreeValues` | `T1MonomialAlgMax` (#575) | in progress, issue #676 |
| Lemma 8.6.6 | `T9Kaplansky.exists_valuation_eval_eq_aeval`, `T9Kaplansky.exists_valuation_aeval_hasseDeriv_mul_lt` (for a sequence of transcendental type over any field $E$) | `T9Kaplansky` (#694) | proved in a general form |
| Theorem 8.6.7 | none on main | | in progress, issue #676 (box E3) |
| Corollary 8.6.8 | none on main | | in progress, issue #676 (box E4) |
| Lemmas 8.7.1 and 8.7.2 | none on main | | in progress, issue #676 |
| Theorem 8.7.3 | `T4Assembly.PerturbationInClosure` (the density part) | `T4Assembly` (#689) | in progress, issue #676 (box E5) |
| Corollary 8.7.5 | `T4PBasis.exists_dense_not_mem_adjoin` | `T4PBasis` (#689) | proved from the named statement `PerturbationInClosure` (box E6) |
| Proposition 8.7.6 | none on main | | in progress, issue #676 |
| Proposition 8.8.1 | `T4RationalField.hypotheses_of_rationalField` | `T4RationalField` (#696) | proved (box F1) |
| Theorem 8.8.2 | `T4Assembly.RationalFieldM`, reduced by `T4RationalField.rationalFieldM_of_propertyM` | `T4Assembly` (#689), `T4RationalField` (#696) | proved from the M form of Target T1, which is proved on main for each prime $p$ (`T1PropertyM.propertyMDefectOneFinitelyGenerated_holds`, #712); no theorem on main joins the two; in progress, issue #676 (box F2) |
| Proposition 8.8.4 | none | | not in Lean |
| Theorem 8.8.5 | none; the chart step for local uniformization is `T1RationalChart.hasLocalUniformization` | `T1RationalChart` | not in Lean |
| Lemma 8.9.1 | `T4Assembly.HenselianRationalCompleteFirstLevel` (its consequence for $F$) | `T4Assembly` (#689) | open (box A3) |
| Theorem 8.9.2, M and local uniformization | `T4Assembly.propertyMCompleteFirstLevel_of_hypotheses`, `T4Assembly.localUniformizationCompleteFirstLevel_of_hypotheses` | `T4Assembly` (#689) | proved from named statements: `T4Hypotheses` (Theorem 8.10.2) |
| Theorem 8.9.2, HR | `T4Assembly.HenselianRationalCompleteFirstLevel` | `T4Assembly` (#689) | open (box A3) |

The remarks and the examples of Sections 8.1 to 8.9 are not in Lean, and the table omits them.

### Exercises

1. Read the Lean statement `T4Assembly.PerturbationInClosure` and write it in words with the additive valuation $\nu$. Let $\lambda$ be the distance of $t_1$ to $K_0$. (a) Show that the hypothesis on $y_0$ and $z$ gives $\nu(z - t_1) > \lambda$. (b) Conversely, let $\lambda < \infty$ and let $z \in F$ with $\nu(z - t_1) > \lambda$. Show that some $y_0$ satisfies the hypothesis of the Lean statement. So the Lean form loses nothing. Hint: the Lean inequality `V.valuation y₀ ≤ V.valuation (t₁ - c)` is $\nu(t_1 - c) \le \nu(y_0)$, so $\lambda \le \nu(y_0)$. For (b), Lemma 8.6.3, part 2, gives $m \ge 2$. So the group $\Gamma = \nu(K_0^\times)$ is dense in $\mathbb{R}$, and a Laurent monomial $y_0$ in $x$ has $\lambda < \nu(y_0) < \nu(z - t_1)$.
2. Proposition 8.10.5 lists the hypotheses of Target T1 that the rational field $E' = k(x, z)$ satisfies. For each of the six hypotheses of Theorem 4.8.1 with $r = m$, find the hypotheses of `RationalFieldM` that give it. Which hypothesis of Target T1 needs no hypothesis of `RationalFieldM` at all? Hint: $E'$ is generated over $k$ by $m + 1$ elements, so it is a function field with no hypothesis. The linear independence of the values gives that $x$ is algebraically independent over $k$, and with the transcendence of $z$ this gives the transcendence degree $m + 1$. The rank one of $F$ and $m \ge 1$ give the Krull dimension $1$. The immediacy of $E'$ over $K_0$ gives the residue field $k$, and with the linear independence it gives the value group $\mathbb{Z}^m$, which is finitely generated of rational rank $m$.
3. A file declares `axiom pert (p : ℕ) : T4Assembly.PerturbationInClosure p` and uses it to prove `PropertyMCompleteFirstLevel p` from `RationalFieldM p`. What does `#print axioms` show for the new theorem? What does the type of the theorem show? Compare with Proposition 8.10.4. Hint: Remark 8.10.9. The axiom list shows `pert` next to the three standard axioms, and the type shows only `RationalFieldM`. In Proposition 8.10.4 the axiom list shows only the three standard axioms, and the type shows both named statements.

### What this section does not prove

- Corollary 8.1.3 is not proved in Lean. On main it is proved from the two named statements `PerturbationInClosure` and `RationalFieldM` (Proposition 8.10.4), and neither of them is proved on main.
- The henselian rationality of $F$ (Theorem 8.1.2, part 3, and Lemma 8.9.1) is open in Lean.
- The completion form of Theorem 8.1.2, with $t_1 \in \hat F$, is not in Lean.
- The Lean form of Theorem 8.8.2 covers only the case that the assembly needs: $k(x, z)$ immediate over $K_0$. The handbook proves Theorem 8.8.2 for the field $E'$ of Proposition 8.8.1 from Theorem 5.14.4. Lean plans to use the M form of Target T1 instead (Theorem 4.1.3). That form is proved in Lean for each prime $p$ (Theorem 4.8.24, #712), but `RationalFieldM` has no proof on main yet.
- Target T4 is a result of this project with a written proof and no outside reading. Its Lean proof is in progress (tamnd/singularity-lean#676).
- Local uniformization in characteristic $p$ in dimension 4 or more is open in general, and the resolution of singularities in characteristic $p$ in dimension 4 or more is open. This section does not prove them.

### Status

- The Lean statements, names, modules and pull requests of this section were read from main of tamnd/singularity-lean at commit 21693eb, after #683, #689, #696 and #700. The Lean proofs were not run for this section. The axiom lists are those that the pull requests report.
- The M form of Target T1 and its proof were read from main after #712 (release 0.5.3 of singularity-lean). An older text of this section said that it is not on main.
- The work on boxes E3, E4, E5 and F2 of #676 is not merged. The section does not claim that it is proved, and it does not give its Lean names.
- The docstrings of `CompletionPrinciple` and `PurelyTranscendentalStep` in the module `T4Assembly` still say that these statements are open in Lean. They were written before #700, which proves both.
- The Lean lines of Sections 8.1 and 8.3 to 8.9, and the Lean line of Theorem 5.10.3, were written before #689 and #700. A review of Part 8 made them agree with the table of this section.
- The translation of each Lean statement into the language of this chapter is ours, and it had no independent check. No second reader has checked this section.

### Notes and references

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. The lemma on the values of a polynomial along a pseudo Cauchy sequence, used in the Taylor bound and in the module `T9Kaplansky`.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). The method of the completion principle and of the Krasner step.
- The tracking issue of the Lean proof is tamnd/singularity-lean#676. Its boxes A1 to F2 and its levels L0 to L7 give the plan. The merged pull requests are #683 (Lemma 8.3.6), #689 (the assembly and the $p$-basis steps), #696 (the rational field) and #700 (the completion principle).
