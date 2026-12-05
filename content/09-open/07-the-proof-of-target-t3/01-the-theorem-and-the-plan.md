---
title: The theorem and the plan
nodes: []
sources: [Tem13, KK05, CP19, CJS20, Kuh10, Ful93, Kuh-book, Mat, Har, Lan02, Gir83]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The theorem and the plan

This section states Target T3 and the main conditional theorem of the chapter, Theorem 7.1.3. It lists each input of the proof with its source and its status, and it gives the plan of the proof. The section proves no new mathematics. Its proofs put together results of Chapters 3, 5 and 6 and of Section 7.2. Section 7.14 removes the hypothesis (UP$_m$): Theorem 7.14.1 gives T3($m$) and (UP$_m$) for each $m \ge 1$, as a claim of this project that no outside expert has read.

### Why a conditional theorem

Chapters 4 and 5 prove local uniformization for two classes of fields of corank one. Both proofs need monomials $x_1, \dots, x_m$ in $F$ whose values generate a subgroup $\Gamma_0$ of $\Gamma_F$ such that each element of $\Gamma_F/\Gamma_0$ has an order prime to $p$. In the wild case no such monomials exist (Lemma 7.2.1). So the value group alone does not give a good base field, and Chapter 6 uses the completion $\hat F$ instead. The main invariant is the $p$-degree $[\hat F : \hat F^p] = p^d$.

When $d \le m$, the completion is "small", and Section 7.3 proves HR($F$) without any open hypothesis (Theorem 7.3.12). When $d = m + 1$, the completion is as large as it can be, and the proof needs one more statement, the step by a $p$-th root (UP). Section 7.4 proves that (UP) is not only sufficient but also necessary (Theorem 7.4.27, part 3). So (UP) is the exact point of Target T3 that the first form of the chapter left open, and this section states Target T3 in the form "(UP) gives Target T3". Section 7.12 proves (UP) when the value group is not finitely generated (Proposition 7.12.26), and Section 7.14 uses it to prove Target T3 (Theorem 7.14.1). Each proof of (UP) for $m \ge 3$ that the handbook gives is a claim of this project that no outside expert has read.

### Setting and notation

**Definition 7.1.1 (the Setting, HR, M and the invariants).** Let $k$ be an algebraically closed field of characteristic $p > 0$, and let $m \ge 1$. A valued field $(F, \nu)$ is *in the Setting* (Section 3.50) if $F$ is a function field over $k$ with $\operatorname{trdeg}_kF = m + 1$, the valuation $\nu$ is trivial on $k$ and has rank one, so that its values are real numbers, the value group $\Gamma_F$ has the rational rank $m$, and the residue field is $k$. For such a field we use this notation.

1. $\hat F$ is the completion of $F$, and $F^h$ is a henselization of $F$. We take $F^h$ inside $\hat F$, which is possible because $\hat F$ is henselian (Section 3.45, fact (b)).
2. $s = \dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F$. The field is *tame* if $s = m$ and *wild* if $s < m$.
3. $d$ is the integer with $[\hat F : \hat F^p] = p^d$. Lemma 7.2.3 shows that $d$ exists and that $s \le d \le m + 1$. We write $d(F)$ when we need to name the field.
4. HR($F$) is statement 3 of Proposition 3.50.7: there are $x_1, \dots, x_m, t \in F$ such that $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$ and $k(x, t) \subseteq F \subseteq k(x, t)^h$. The second inclusion means that there is an embedding of $F$ in $k(x, t)^h$ over $k(x, t)$ that respects the valuations.
5. M($F$) is the property of Definition 3.45.3: from each state of $F$ we can reach, by the moves of Section 3.45, a state in which a given finite set of elements is totally ordered by divisibility.

Lean: the Setting is `Singularity.T2Assembly.IsT2Data r k K V` with $r = m$ (on `main`). The condition $s < m$ is the condition that no family of $m$ elements of the value group is independent modulo $p$ (`Singularity.IsIndependentModP`, on `main`). M($F$) is `Singularity.HasPropertyM k V` (on `main`). HR($F$) is `Singularity.T3Assembly.HasRationalHenselianSubfield r k K V W`, and the condition $d = m + 1$ is `Singularity.T3Assembly.IsAnalyticCompletion p r V` (on `main`, tamnd/singularity-lean#720). Definition 7.3.20 gives this condition in the text, and Proposition 7.3.21 shows that it holds if and only if $d = m + 1$. The numbers $s$ and $d$ are not defined in Lean.

The letters HR stand for "henselian rational": the henselization of $F$ is the henselization of a rational function field $k(x, t)$ whose first $m$ generators carry the full rational rank. The property M is the form of local uniformization that Chapter 3 uses. By Lemma 3.45.6, M($F$) gives local uniformization of $\nu$ on $F$.

The tame case is Theorem 5.1.1. The wild case is the case of this chapter. The invariant $d$ does not depend on choices, because the completion is unique up to a unique isomorphism of valued fields over $F$.

**Definition 7.1.2 (Target T3 and the step by a $p$-th root).** Let $m \ge 1$.

1. *Target T3 for $m$*, written T3($m$), is this statement: for each $(F, \nu)$ in the Setting with the rational rank $m$ and $s < m$, M($F$) holds, and $\nu$ has local uniformization on $F$. Problem 6.1.2 is T3($m$) for $m \ge 3$.
2. A *rational complete field of rational rank $m$* (Definition 6.11.7) is a complete valued field $(\mathbb{F}, \nu)$ that contains $k$, with a valuation of rank one that is trivial on $k$, with the residue field $k$ and a value group of rational rank $m$, such that there are $T, X_1, \dots, X_m \in \mathbb{F}$, algebraically independent over $k$, with $\nu(X_1), \dots, \nu(X_m)$ linearly independent over $\mathbb{Q}$ and $k(T, X)$ dense in $\mathbb{F}$. It is *of the analytic regime* if $[\mathbb{F} : \mathbb{F}^p] = p^{m+1}$.
3. *The step by a $p$-th root for $m$*, written (UP$_m$), is this statement: for each rational complete field $\mathbb{F}$ of rational rank $m$ of the analytic regime and each $c \in \mathbb{F}$ with $c \notin \mathbb{F}^p$, the field $\mathbb{F}(c^{1/p})$ is a rational complete field of rational rank $m$.

Lean: part 1 is `Singularity.LocalUniformizationWildCorankOne p r` for local uniformization (on `main`) and `Singularity.PropertyMWildCorankOne p r` for M (on `main`, tamnd/singularity-lean#720), with $r = m$. Lean proves part 1 for each $p$ and $r$ with no named hypothesis (`Singularity.T3Main.localUniformizationWildCorankOne_holds` and `Singularity.T3Main.propertyMWildCorankOne_holds`, tamnd/singularity-lean#1065, Section 7.14). Part 2 is `Singularity.IsRationalCompleteField k v m`, and the analytic regime is `Singularity.IsAnalyticRegime F p m` (on `main`). Part 3 is `Singularity.StepByPthRootProblem p m` (on `main`). Lean proves it for each $m$ with no named hypothesis (`Singularity.T3StepByPthRootProof.stepByPthRootProblem_holds`, tamnd/singularity-lean#1035, Section 7.12). It uses the field $\mathbb{F}^p(c)$ in place of $\mathbb{F}(c^{1/p})$, and `Singularity.T3StepCriterion.stepByPthRootStatement_iff` (tamnd/singularity-lean#690, on `main`) proves that the two forms agree.

Section 6.11 writes (UP) for (UP$_m$), and it uses the letter $s$ for the element $c$. Here $s$ is the invariant of the value group, so we write $c$.

We explain (UP$_m$) in words. A rational complete field is the completion of a rational function field $k(T, X)$ with a valuation of the Setting. The step asks that a purely inseparable extension of degree $p$ of such a completion is again such a completion. The field $\mathbb{F}(c^{1/p})$ is complete, and its valuation, value group and residue field behave well (Lemma 7.4.1). The hard part is to find new coordinates $T', X'$ in $\mathbb{F}(c^{1/p})$ that generate a dense subfield. The old field $\mathbb{F}$ is closed in $\mathbb{F}(c^{1/p})$ and not dense in it, so the old coordinates do not help.

### The theorem

**Theorem 7.1.3 (Target T3 from the step by a $p$-th root).** Let $m \ge 1$, and let $(F, \nu)$ be in the Setting with the rational rank $m$.

1. If $d \le m$, then HR($F$) holds.
2. Assume (UP$_m$). Then HR($F$) holds.
3. If HR($F$) holds, then M($F$) holds, and $\nu$ has local uniformization on $F$.
4. If HR($L$) holds for each $(L, \nu)$ in the Setting with the rational rank $m$, then (UP$_m$) holds.

In particular, (UP$_m$) gives T3($m$). Theorem 7.14.1 proves T3($m$) and (UP$_m$) for each $m \ge 1$, with a route that does not pass through part 2.

Status: an assembly of results of this project. It adds no new step. Part 1 is Theorem 7.3.12 (Theorem 6.8.3), a claim with a written proof. Part 2 is Theorem 7.4.27, part 4 (Theorem 6.11.10, part 4), a claim with a written proof, and it depends on Theorem 7.4.19 (Theorem 6.9.9), which quotes [Tem13, Theorem 3.2.6] and [KK05, Theorem 3.4] in its first proof. Corollary 7.4.48 gives a second proof of the step that part 2 needs, with no quoted input. It uses Theorem 7.13.36, the field form of [Tem13, Theorem 3.2.3], which Section 7.13 proves for a base with an algebraically closed residue field, and the base that Section 7.4 uses has the residue field $k$ (Theorem 7.4.47). So part 2 has no quoted input. Part 3 is Proposition 3.50.7 with Lemma 3.45.6, a result of this project with cited input (Theorem 3.47.2, with [Kuh10, Theorem 1.1], [Nar21], [NN, Section 7], [Ful93, Section 2.6] and [Har, Chapter I, Theorem 1.8A]); when $\Gamma_F$ is not finitely generated, case (a) of Theorem 3.47.2 has no literature support known to the project. Part 4 is Theorem 7.4.27, part 3 (Theorem 6.11.10, part 3). No outside expert has read these proofs. The hypothesis (UP$_m$) has a written proof in Theorem 7.14.1, part 2, a claim of this project that no outside expert has read. So by the policy of Theorem 13.9.7 this text does not count T3($m$) as proved for $m \ge 3$. The Lean form of (UP$_m$) is proved in Lean for each $m$ with no named hypothesis (tamnd/singularity-lean#1035), and the Lean form of Target T3 is proved in Lean with no named hypothesis (tamnd/singularity-lean#1065, Remark 7.1.6).

Lean: in the form with named hypotheses (on `main`, tamnd/singularity-lean#720). Part 1, for the wild fields, is the named hypothesis `Singularity.T3Assembly.HRSmall p r`. Theorem 7.3.22 is part 1 in the form of this hypothesis. Its proof in Lean is box B6d of tamnd/singularity-lean#673. `Singularity.T3HRSmall.hrSmall` (tamnd/singularity-lean#945) proves `HRSmall` from the named hypothesis `Singularity.T3HRSmall.CompletionIsAlgClosed` (Proposition 7.3.18), and `Singularity.T3CompletionAlgClosed.hrSmall_holds` (tamnd/singularity-lean#997) proves `HRSmall` with no named hypothesis. Part 2, for the wild fields with $d = m + 1$, is the named hypothesis `Singularity.T3Assembly.HRLargeOfStep p r`, with (UP$_m$) as its premise. Part 3, when $\Gamma_F$ is not finitely generated, is `Singularity.T3Assembly.hasPropertyM_of_hasRationalHenselianSubfield` and `Singularity.T3Assembly.hasLocalUniformization_of_hasRationalHenselianSubfield`, proved from the named hypothesis `Singularity.T3Assembly.RationalM p r`, which `Singularity.T3RankOneDefectless.rationalM_holds` (tamnd/singularity-lean#1013) proves. Part 2 is proved from the named hypothesis `Singularity.T3QuotedInputs.TemkinSplitDiscOver p` by `Singularity.T3RankOneDefectless.hrLargeOfStep_of_temkinOver_holds` (tamnd/singularity-lean#1013), and `Singularity.T3Main.temkinSplitDiscOver_holds` (tamnd/singularity-lean#1065) proves this hypothesis. `Singularity.T3Main.t3Hypotheses_holds` (tamnd/singularity-lean#1065) proves all four named hypotheses of `T3Hypotheses p r`. Part 4 is not in Lean. The last claim is `Singularity.T3Assembly.localUniformizationWildCorankOne_of_hypotheses` and `Singularity.T3Assembly.propertyMWildCorankOne_of_hypotheses` (Section 7.9).

The idea. HR($F$) is the central property. It says that the henselization of $F$ is the henselization of a rational function field. Part 3 turns HR into M by the results of Chapter 3. So it is enough to prove HR($F$). The proof splits by $d$. If $d \le m$, Chapter 6 proves HR directly. If $d = m + 1$, we go down from $F$ to a subfield $L_0$ for which HR is known, and then up again from $L_0$ to $F$ by steps of degree $p$. Each step up needs (UP$_m$).

*Proof.* (1) This is Theorem 7.3.12. It gives $x \in F^m$ with values that are linearly independent over $\mathbb{Q}$ and $t' \in F$ such that $F$ embeds in $k(x, t')^h$ over $k(x, t')$, respecting the valuations. This is HR($F$).

(2) This is Theorem 7.4.27, part 4. Its proof uses Theorem 7.4.19 only through its statement, and it uses part 1 when $d \le m$. We recall the three steps when $d = m + 1$. Step 1: By Proposition 7.4.23, part 2, $F$ has an admissible family $x$: the values of $x_1, \dots, x_m$ are linearly independent over $\mathbb{Q}$, and $(x, t)$ is a $p$-basis of $F$ for some $t \in F$. Then $F | k(x)$ is separable. Step 2: Theorem 7.4.19 gives $n_0 \ge 0$ such that HR($E_{n_0}$) holds for the subfield $E_{n_0} = F^{p^{n_0}}(x)$ that $x$ and $F^{p^{n_0}}$ generate. Step 3: Put $E_j = F^{p^j}(x)$. By Lemma 7.4.21, part 2, $E_{j-1} = E_j(t^{p^{j-1}})$ with $t^{p^{j-1}} \notin E_j$ and $(t^{p^{j-1}})^p \in E_j$, so each link of the tower $E_{n_0} \subseteq \dots \subseteq E_0 = F$ has the degree $p$. Each $E_j$ is in the Setting with $d(E_j) = m + 1$ (Lemma 7.4.12, part 1). Theorem 7.4.27, part 2, which uses (UP$_m$), moves HR from $E_j$ to $E_{j-1}$. In the Frobenius form it gives HR($E_j^p(t^{p^j})$), and $E_j^p(t^{p^j}) = E_{j-1}^p$. Lemma 7.4.12, part 4, then gives HR($E_{j-1}$). After $n_0$ links we get HR($F$).

(3) HR($F$) is statement 3 of Proposition 3.50.7. That proposition gives statement 1, which is M($F$). Lemma 3.45.6 gives local uniformization. Section 7.5 writes this proof again in full (Theorem 7.5.36), and it checks each step.

(4) This is Theorem 7.4.27, part 3. The idea: by Theorem 7.4.27, part 1, (UP$_m$) is equivalent to the same statement for rational function fields $R = k(y, T)$ with $d(R) = m + 1$, and that statement asks HR for the fields $R(c^{1/p})$, which are in the Setting.

The last claim: let $(F, \nu)$ be in the Setting with $s < m$. Part 2 gives HR($F$), and part 3 gives M($F$) and local uniformization. $\square$

Part 1 is the only part without a hypothesis or a converse. It covers the fields with $d \le m$, among them all fields with $F \subseteq C_z$ for some $z \in F^m$ (Corollary 7.2.18). Theorem 7.3.12 does not ask $s < m$, so part 1 holds in the tame case too.

**Remark 7.1.4 (the known cases of (UP$_m$)).**

1. Let $m \le 2$. Then $\operatorname{trdeg}_kF \le 3$, and Theorem 3.48.7 gives M($F$) for each field of the Setting. Proposition 3.50.7 gives HR($F$), and Theorem 7.1.3, part 4, gives (UP$_m$). So T3($m$) and (UP$_m$) hold for $m = 1$ and $m = 2$, with the status of Theorem 3.48.7: a result of this project that depends on [CP19, Theorem 1.1] and [CJS20, Corollary 0.4].
2. For $m = 1$ there is a second route. Section 6.13 proves (UP$_1$) by a derivation and the normal form of Giraud (Corollary 6.13.10). That proof uses the readings (G1) to (G4) of [Gir83] that Section 6.13 states.
3. For $m \ge 3$, (UP$_m$) and T3($m$) have a written proof in Theorem 7.14.1, a claim of this project that no outside expert has read. By the policy of Theorem 13.9.7 this text does not count them as proved, and Problem 6.11.13 keeps its name. The Lean forms of (UP$_m$) and T3($m$) are proved in Lean with no named hypothesis (tamnd/singularity-lean#1035, tamnd/singularity-lean#1065). Sections 6.11 to 6.32 prove (UP$_m$) for many special elements $c$ and give equivalent forms of it. They do not prove it in general.
4. By Theorem 7.1.3, part 1, and Theorem 5.1.1, before Section 7.14, HR($F$) was open only for the fields with $s < m$ and $d = m + 1$ (Remark 6.11.14, part 1). Theorem 7.14.1 gives HR($F$) for these fields. Such fields exist for each $m$: Corollary 6.10.17 gives a field with $s = m - 1$ and $d = m + 1$. That field is a rational function field, so HR holds for it trivially. Chapter 6 gives no field with $s < m$ and $d = m + 1$ for which HR fails.

Status: a consequence of the results it names, with their status. Part 4, last sentence, reports what the project knows, and it is not a theorem.

This statement is not in Lean.

**Corollary 7.1.5 (Target T3 is equivalent to the step by a $p$-th root).** Let $m \ge 1$. Then T3($m$) holds if and only if (UP$_m$) holds.

Status: a claim with a written proof, from Theorem 7.1.3, Theorem 5.1.1 and Proposition 3.50.7, with their status. The direction from (UP$_m$) to T3($m$) depends on Theorem 7.4.19, or, through Corollary 7.4.48, on Theorem 7.13.36, with no quoted input. The other direction depends on Theorem 5.1.1, the tame case, which is a claim of the project that no outside expert has read. For $m \ge 3$ both sides have a written proof in Theorem 7.14.1, a claim of this project that no outside expert has read.

Lean: only the direction from (UP$_m$) to T3($m$), and only together with the other three named hypotheses of `Singularity.T3Assembly.T3Hypotheses p r` (on `main`, tamnd/singularity-lean#720). Lean proves all three with no named hypothesis (`Singularity.T3Main.t3Hypotheses_holds`, tamnd/singularity-lean#1065, and Section 7.14, "The four fields of the assembly"), and it proves (UP$_m$) too, so it proves T3($m$). The converse is not in Lean.

*Proof.* If (UP$_m$) holds, then Theorem 7.1.3 gives T3($m$).

Conversely, assume T3($m$). Let $(L, \nu)$ be in the Setting with the rational rank $m$. If $L$ is wild, then T3($m$) gives M($L$). If $L$ is tame, then Theorem 5.1.1 gives M($L$). In both cases Proposition 3.50.7 gives HR($L$). Here we use only the steps from statement 1 to statement 2 and from statement 2 to statement 3 of that proposition (Lemma 3.50.6 and Proposition 3.50.5), and not Theorem 3.47.2. So HR($L$) holds for each field of the Setting with the rational rank $m$, and Theorem 7.1.3, part 4, gives (UP$_m$). $\square$

So the step by a $p$-th root is not a technical device of one proof. Each proof of Target T3 for a given $m$ gives (UP$_m$).

**Remark 7.1.6 (the form in Lean).** In tamnd/singularity-lean the statement T3 is the proposition `Singularity.LocalUniformizationWildCorankOne`, and (UP) is the proposition `Singularity.StepByPthRootProblem`. Both are stated. `Singularity.T3Proof.localUniformizationWildCorankOne_of_typeFour` (tamnd/singularity-lean#1042) proves `LocalUniformizationWildCorankOne` from the one named hypothesis `TemkinTypeFourSplit p` (Theorem 7.13.36). `Singularity.T3Main.temkinTypeFourSplit_holds` proves this hypothesis, and `Singularity.T3Main.localUniformizationWildCorankOne_holds` and `Singularity.T3Main.propertyMWildCorankOne_holds` prove Target T3 with no named hypothesis (tamnd/singularity-lean#1065, Section 7.14). `StepByPthRootProblem` is proved with no named hypothesis (tamnd/singularity-lean#1035, Section 7.12). The Lean form of Theorem 7.1.3, with the inputs of the table below as named hypotheses, is on `main` since tamnd/singularity-lean#720 (issue tamnd/singularity-lean#673). It proves the conclusion from the named hypotheses only. The module `T3Main` proves the hypotheses.

Status: a report on the Lean project at the time of writing.

This statement is not in Lean.

### The inputs and their status

The table lists each input of Theorem 7.1.3 and of Section 7.2. The column "status" has three values. "Proved in this volume" means a written proof in this volume, which is a claim of the project and has had no outside reader unless the statement says otherwise. "Quoted" means a result of the literature that we cite and do not prove; the source is given. "Open" means that no proof is known.

| Input | Where | Used in | Status |
|---|---|---|---|
| M gives local uniformization | Lemma 3.45.6 | Theorem 7.1.3, part 3 | proved in this volume |
| M, good ring and HR are equivalent | Proposition 3.50.7 | Theorem 7.1.3, part 3; Corollary 7.1.5 | proved in this volume, with cited input through Theorem 3.47.2 (below) |
| M for the rational subfield $k(x, t)$ | Theorem 3.47.2, part 3; in case (a) Theorem 7.5.30 | Proposition 3.50.7, step from 3 to 1 | proved in this volume, with cited input [Kuh10, Theorem 1.1], [Nar21], [NN, Section 7], [Ful93, Section 2.6], [Har, Chapter I, Theorem 1.8A]; in case (a) Theorem 7.5.30 needs only [Har], with Corollary 5.12.4 and Lemma 7.5.45 in place of [Kuh10], [Nar21] and [NN]; case (a) has no literature support known to the project; Theorem 7.14.1 uses only Theorem 7.5.30 |
| M goes up inside the henselization | Lemma 3.45.8 | Proposition 3.50.7, step from 3 to 1 | proved in this volume |
| Henselizations inside a henselian field | Lemma 3.52.1 | Section 7.2 | proved in this volume (known) |
| Perturbation of generators | Theorem 3.52.6, Lemmas 3.52.9 and 3.52.10 | Section 7.2 | proved in this volume |
| The case $d \le m$ | Theorem 7.3.12, with Lemma 7.3.10, Proposition 7.3.7 and Theorem 7.3.4 (Theorem 6.8.3, Lemma 6.8.2, Proposition 6.6.5 and Theorem 6.6.3) | Theorem 7.1.3, part 1 | proved in this chapter |
| Bounds $s \le d \le m + 1$ | Lemma 7.2.3 (Lemma 6.1.3) | the whole chapter | proved in this chapter |
| The analytic bound and $d$ | Theorem 7.2.15 (Theorem 6.8.12) | Corollaries 7.2.16 and 7.2.18 | proved in this chapter |
| The closure bounds $d$ | Theorem 7.2.12, Corollary 7.2.13 (Theorem 6.8.9, Corollary 6.8.10) | Theorem 7.2.15, Corollary 7.2.18 | proved in this chapter |
| HR after a purely inseparable extension of the base | Theorem 7.4.19 (Theorem 6.9.9) | Theorem 7.1.3, part 2 | proved in this chapter. The first proof quotes [Tem13, Theorem 3.2.6] and [KK05, Theorem 3.4] (Theorems 7.4.13 and 7.4.14) and uses the standard facts (A1) to (A6) of Section 7.4. The second proof (Theorem 7.4.47 and Corollary 7.4.48) has no quoted input: it uses Theorem 7.13.36. Theorem 7.14.1 uses the second proof |
| The completion decides HR | Theorem 7.4.9 (Theorem 6.11.8) | Theorem 7.4.27 | proved in this chapter |
| (UP) and HR | Theorem 7.4.27, parts 1 to 4 (Theorem 6.11.10) | Theorem 7.1.3, parts 2 and 4 | proved in this chapter; part 4 depends on Theorem 7.4.19 |
| The tame case | Theorem 5.1.1 | Corollary 7.1.5; Remark 7.1.4 | proved in this volume |
| Monomialization in transcendence degree at most 3 | Theorem 3.48.7 | Remark 7.1.4, part 1 | proved in this volume, with quoted input [CP19, Theorem 1.1] and [CJS20, Corollary 0.4] |
| (UP$_1$) by the normal form of Giraud | Corollary 6.13.10 | Remark 7.1.4, part 2 | proved in this volume, under the readings (G1) to (G4) of [Gir83] |
| (UP$_m$) for $m \ge 3$ | Problem 6.11.13; Theorem 7.14.1, part 2 | Theorem 7.1.3, part 2 | a written proof in Theorem 7.14.1, a claim of this project that no outside expert has read |
| Completions, henselizations, the fundamental inequality, algebraic closures | facts (F1) to (F6) of Section 7.2 | Section 7.2 | quoted [Kuh-book]; the last claim of (F6) is proved in Proposition 7.3.18 |
| $p$-bases of function fields | Lemma 3.55.5 | Section 7.2 | proved in this volume, from [Mat, Section 26] and [Har, Chapter II, Theorem 8.6A] |
| The criterion of MacLane | [Mat, Section 26] | Corollary 7.2.18 | quoted |
| Equivalence of norms over a complete field | Bourbaki, Topological Vector Spaces, Chapter I, Section 2, Theorem 2 | Lemma 7.2.7 | quoted |
| The trace, the restriction of Galois groups, linear disjointness | [Lan02, Chapters VI and VIII] | Lemma 7.2.10, Proposition 7.2.11, Corollary 7.2.18 | quoted |

### The plan

The proof of Target T3 that this chapter writes has three layers.

1. From HR to local uniformization. HR($F$) gives M($F$) by Proposition 3.50.7, and M($F$) gives local uniformization by Lemma 3.45.6. This layer is in Chapter 3. Section 7.5 writes it again with complete proofs (Theorem 7.5.36). When $\Gamma_F$ is not finitely generated, for instance when $F$ is wild, all steps are in Section 7.5, up to quoted results of the literature. Section 7.5 also gives a direct route from HR($F$) to local uniformization that does not use M (Corollary 7.5.39).
2. The completion. The invariant $d$ splits the fields of the Setting into two classes. Section 7.2 proves $s \le d \le m + 1$, and it gives five equivalent forms of $d \le m$: for instance, $d \le m$ exactly when $\hat F$ is not separable over $F$, and exactly when $F$ lies in the closure of the algebraic closure of a subfield $k(z)$ with $m$ generators. When $d = m + 1$ it gives a tool: each transcendence basis of $F^h$ over $k$ is analytically bounded, so it can be moved a little without a change of the henselization (Theorem 7.2.15 and Corollary 7.2.16).
3. The two cases. When $d \le m$, Theorem 7.3.12 proves HR($F$). When $d = m + 1$, Theorem 7.4.19 proves HR for the subfield $E_{n_0} = F^{p^{n_0}}(x)$, and the tower $E_{n_0} \subseteq E_{n_0 - 1} \subseteq \dots \subseteq E_0 = F$ with $E_j = F^{p^j}(x)$ carries HR up to $F$. Each link has the degree $p$, and $E_{j-1} = E_j(t^{p^{j-1}})$. Each link uses Theorem 7.4.9: when $d = m + 1$, HR($E$) holds exactly when $\hat E$ is a rational complete field. So the link from $E_j$ to $E_{j-1}$ is exactly an instance of (UP$_m$) for $\mathbb{F} = \hat E_j$ (Proposition 7.4.30). This was the open point of the first form of the chapter, and Proposition 7.12.26 decides it, because $\Gamma_{\hat E_j}$ is not finitely generated. Section 7.6 states what is known on this point. Only the elements whose $p$-th root gives an immediate extension can fail (Proposition 7.6.2). Section 7.6 proves sufficient conditions for these elements, and it states the open problems that remain for $m \ge 3$ (Problems 7.6.32 to 7.6.37).
4. The small cases. Section 7.7 proves T3(1) and (UP$_1$) by the normal form of Giraud (Theorem 7.7.15, Corollary 7.7.16), and T3(2) and (UP$_2$) from Theorem 3.48.7 (Corollary 7.7.21).
5. The examples. Section 7.8 computes $s$, $d$, HR, M and the step by a $p$-th root by hand on explicit fields.
6. The formal proof. Section 7.9 gives the Lean statement of Target T3 and its named hypotheses (on `main`, tamnd/singularity-lean#720), with the status of each statement of Sections 7.1 to 7.5.
7. The proof. Sections 7.10 to 7.12 prove (UP$_m$) when the value group is not finitely generated, and Section 7.13 proves the theorem of Temkin that Corollary 7.4.48 needs. Section 7.14 puts these results together into Theorem 7.14.1, which gives T3($m$) and (UP$_m$) for each $m \ge 1$.

The dependence is this. Section 7.2 uses only Chapter 3 and the quoted facts. Layer 3 is Sections 7.3 and 7.4. It uses Section 7.2 and the quoted Theorems 7.4.13 and 7.4.14. The second proofs of Theorem 7.4.47 and Corollary 7.4.48 replace these quoted theorems by Theorem 7.13.36 of Section 7.13. Section 7.14 uses Sections 7.2 to 7.5, 7.12 and 7.13.

### What this section does not prove

- It does not prove (UP$_m$) for any $m \ge 3$. Theorem 7.14.1, part 2, gives a written proof, a claim of this project that no outside expert has read. Its Lean form is proved in Lean (tamnd/singularity-lean#1035).
- It does not prove Target T3 for any $m \ge 3$. Theorem 7.1.3 and Corollary 7.1.5 are conditional on (UP$_m$). Theorem 7.14.1, part 1, gives a written proof, with the same status. Its Lean form is proved in Lean (tamnd/singularity-lean#1065).
- It does not prove local uniformization in characteristic $p$ in dimension 4 or more, and it does not prove $\mathrm{Res}(p, 4)$. A proof of T3($3$) would cover only the wild part of the cell $(3, 1)$ of the table of Section 2.7. The kernel K3 (Conjecture 2.7.12) and the patching statement of Section 2.9 would stay open.
- It does not remove the cited input of Proposition 3.50.7. M($F$) in Theorem 7.1.3, part 3, depends on Theorem 3.47.2, and in case (a) that theorem has no literature support known to the project. Section 7.5 checks the proof of case (a) again (Remark 7.5.42), and this check had no second reader. Theorem 7.14.1 uses Theorem 7.5.36 in place of part 3.
- It does not prove Theorem 7.4.19. Section 7.4 proves it, and it does not check the quoted input of that proof. Theorem 7.14.1 does not use Theorem 7.4.19.

### Status

- Theorem 7.1.3 and Corollary 7.1.5 are assemblies of results of this project. They add no new step. Remark 7.1.4 is a consequence of the results it names. Remark 7.1.6 is a report.
- These statements are new in this text and had no check by a second person. No outside expert has read them.
- The Lean lines give the Lean names of Definitions 7.1.1 and 7.1.2. The Lean form of Theorem 7.1.3 with named hypotheses is on `main` (tamnd/singularity-lean#720). Lean proves the four fields `rationalM`, `hrSmall`, `hrLarge` and `stepByPthRoot` of its hypotheses with no named hypothesis, and so it proves Target T3 (tamnd/singularity-lean#1065). Sections 7.9 and 7.14 describe it. The Lean proof does not change the status on paper.

### Notes and references

Theorem 7.1.3 collects Theorem 7.3.12, Theorem 7.4.27 and Proposition 3.50.7. The idea to reduce henselian rationality to a statement on completions, and to treat purely inseparable steps one at a time, is close to the work of Kuhlmann on henselian rationality and of Temkin on inseparable local uniformization. We did not compare the reduction with their proofs line by line.

- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65-119. Used: Theorem 3.2.6, through Theorem 7.4.13 in the first proof of Theorem 7.4.19, and Theorem 3.2.3, through Theorem 7.13.36 in Theorem 7.4.47.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833-846. Used: Theorem 3.4, through Theorem 7.4.14 in Theorem 7.4.19.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. Used: Theorem 1.1, through Theorem 3.48.7 in Remark 7.1.4.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Math. 2270, Springer, 2020. Used: Corollary 0.4, through Theorem 3.48.7 in Remark 7.1.4.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, through Theorem 3.47.2 and Proposition 3.50.7.
- [Ful93] W. Fulton, Introduction to toric varieties, Annals of Mathematics Studies 131, Princeton University Press, 1993. Used: Section 2.6, through Theorem 3.47.2.
- [Har] R. Hartshorne, Algebraic Geometry, Springer, 1977. Used: Chapter I, Theorem 1.8A, through Theorem 3.47.2, and Chapter II, Theorem 8.6A, through Lemma 3.55.5.
- [Gir83] J. Giraud, Forme normale d'une fonction sur une surface de caractéristique positive, Bull. Soc. Math. France 111 (1983), 109 to 124. Used: through the readings (G1) to (G4) of Section 6.13, in Remark 7.1.4, part 2.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the facts (F1) to (F6).
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 26 ($p$-bases and the criterion of MacLane).
- [Lan02] S. Lang, Algebra, revised third edition, Springer, 2002. Used: Chapter VI (Galois theory and the trace) and Chapter VIII (linear disjointness).
- The papers [Nar21] and [NN] are cited through Theorem 3.47.2, as Section 3.47 cites them. In case (a), Theorem 7.5.30 does not use them or [Kuh10] (Lemma 7.5.45 and Corollary 5.12.4).
