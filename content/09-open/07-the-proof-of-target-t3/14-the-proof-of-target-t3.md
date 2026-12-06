---
title: The proof of Target T3
nodes: []
sources: [Tem13, KK05, Kuh10, Kuh-book, Har, Mat, Eis95, Lan02, EGA4, Stacks, CP19, CJS20, Gir83, Kap42]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The proof of Target T3

Theorem 7.1.3 reduces Target T3 to the step by a $p$-th root (UP$_m$). Its part 2 needs (UP$_m$), and the proof of part 2 also needs HR for a subfield $E_{n_0}$ of $F$ (Theorem 7.4.19), which first quoted [Tem13] and [KK05]. Two later sections remove these two inputs. Section 7.12 proves the descent of a rational field by a $p$-th root when the value group is not finitely generated (Proposition 7.12.26), from the groups H1, H2, H3 and H5 of results of this handbook. Section 7.13 proves the field form of the theorem of Temkin that Section 7.4 needs (Theorem 7.13.36), and Corollary 7.4.48 uses it to give HR($E_{n_0}$) with no quoted input.

This section puts these results together. Theorem 7.14.1 gives T3($m$) and (UP$_m$) for each $m \ge 1$. Its proof is short, because each step is a numbered result of Sections 7.2 to 7.5, 7.12 and 7.13. The section then lists the inputs of the proof with their status, it names the results of the literature that the proof no longer quotes, and it names the facts that stay quoted. It ends with the Lean proof, which is on `main` of tamnd/singularity-lean.

We state the status of the result plainly. Theorem 7.14.1 is a result of this project with a complete written proof in this handbook. Each step of the proof is a numbered result of this handbook with a written proof, and the proof quotes only standard facts of valuation theory and of commutative algebra. The proof is new, it is not yet in a journal, and no outside expert has read it. Some steps had checks inside the project, and some had no check by a second person. Lean proves the Lean form of the theorem with no named hypothesis. So this text uses Theorem 7.14.1 as a theorem, in the same way as it uses Theorem 4.1.1 (Target T1) and Theorem 5.1.1 (Target T2). Target T3 is one part of the open problem, and the open case of resolution of singularities stays open (Remark 7.14.4).

### Setting and notation

We use the Setting and the notation of Section 7.1. So $k$ is an algebraically closed field of characteristic $p > 0$, $m \ge 1$, and $(F, \nu)$ is a valued function field over $k$ of transcendence degree $m + 1$, with a valuation of rank one that is trivial on $k$, with the residue field $k$ and a value group $\Gamma_F$ of rational rank $m$. The invariants $s$ and $d$, the properties HR($F$) and M($F$), the statement T3($m$) and the statement (UP$_m$) are those of Definitions 7.1.1 and 7.1.2. A *rational field* is a rational complete field of rational rank $m$ of the analytic regime, as in Section 7.12, and $\mathcal{G}(\mathbb{F})$ is the set of good elements of a rational field $\mathbb{F}$. So (UP$_m$) says that $\mathcal{G}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$ for each rational field $\mathbb{F}$ of rational rank $m$.

For a family $x \in F^m$ and $n \ge 0$ we put $u = x^{1/p^n}$, $K_n = k(u)$, $F_n = F(u)$ and $E_n = F^{p^n}(x)$, as in Section 7.4. Here $u$ lies in the field $\Omega$ of Section 7.4, the completion of an algebraic closure of $\hat F$. So $E_0 = F_0 = F$. A family $x$ is *admissible* for $F$ with $t$ if the values $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$ and $(x, t)$ is a $p$-basis of $F$ (Section 7.4, before Lemma 7.4.21).

### The theorem

**Theorem 7.14.1 (Target T3 and the step by a $p$-th root).** Let $k$ be an algebraically closed field of characteristic $p > 0$, and let $m \ge 1$.

1. Let $(F, \nu)$ be in the Setting with the rational rank $m$ and $s < m$. Then HR($F$) and M($F$) hold, and $\nu$ has local uniformization on $F$. So T3($m$) holds.
2. (UP$_m$) holds.

Status: a result of this project with a complete written proof in this handbook. The proof is new, it is not yet in a journal, and no outside expert has read it. Each step of part 1 is a result of this handbook with a written proof, and the table of the subsection "The inputs of the proof" gives the checks of each one inside the project. Several links had no check by a second person, and that subsection names them as the places where a referee should start. For part 2, the written proof on paper is the second proof, through Corollary 7.1.5 and Theorem 5.1.1. The first proof needs Proposition 7.12.27, whose proof is in Lean, or on paper under H3 and H6 (see the paragraph after the proof). Part 1 uses no result of [Tem13], [KK05], [Kuh10], [Nar21] or [NN], and it uses no result of [CP19] or [CJS20]. The facts that the proof still quotes are standard facts of valuation theory and of commutative algebra, listed in the subsection "The facts that stay quoted". Lean proves the Lean form of the theorem with no named hypothesis (the Lean line below). Theorem 7.14.1 solves Problem 6.1.2 and Problem 6.11.13 for each $m \ge 3$, as a result of this project. Until an outside reading, the reader must treat Theorem 7.14.1 as a result with a written proof and not as an accepted theorem. New in this text in this form. It had no check by a second person.

Lean: proved in Lean with no named hypothesis. Part 1 is `Singularity.T3Main.localUniformizationWildCorankOne_holds` and `Singularity.T3Main.propertyMWildCorankOne_holds` (tamnd/singularity-lean#1065), for each $p$ and each rational rank. Part 2 is `Singularity.T3StepByPthRootProof.stepByPthRootProblem_holds` (tamnd/singularity-lean#1035). The pull requests report that `#print axioms` shows only `propext`, `Classical.choice` and `Quot.sound`. We did not run Lean for this section. The subsection "The proof in Lean" gives the details.

The idea. By Theorem 7.5.36 it is enough to prove HR($F$). If $d \le m$, Theorem 7.3.12 gives it. If $d = m + 1$, we choose an admissible family $x$. Corollary 7.4.48 gives HR for a field $E_{n_0}$ low in the tower $E_n = F^{p^n}(x)$. Each link $E_j \subseteq E_{j-1}$ of the tower has the degree $p$, and Proposition 7.4.30 turns it into one instance of (UP$_m$) for the rational field $\hat E_j$. The value group of $\hat E_j$ is not finitely generated, because $F$ is wild. So Proposition 7.12.26 decides this instance, and HR climbs from $E_{n_0}$ to $E_0 = F$.

*Proof.* (1) Let $(F, \nu)$ be in the Setting with the rational rank $m$ and $s < m$.

Step 0, the value group. By Lemma 7.2.1, part 1, the group $\Gamma_F$ is not finitely generated. (Corollary 7.5.23, part 1, is the same statement.)

Step 1, the case $d \le m$. Theorem 7.3.12 gives HR($F$). Go to Step 4.

Step 2, the start of the tower when $d = m + 1$. By Proposition 7.4.23, part 2, $F$ has an admissible family $x$, with some $t \in F$. Put $K = k(x)$. Then $(x, t)$ is a separating transcendence basis of $F$, so $F | K$ is separable (the paragraph before Lemma 7.4.21). So Corollary 7.4.48 applies to $F$ and $x$. It gives $n_0 \ge 0$ and $Y \in F_{n_0}$ such that HR($E_{n_0}$) holds with $(x, Y^{p^{n_0}})$. If $n_0 = 0$, then HR($F$) holds, and we go to Step 4.

Step 3, the climb. Let $n_0 \ge 1$. We show by descending induction on $j = n_0, n_0 - 1, \dots, 0$ that HR($E_j$) holds. For $j = n_0$ this is Step 2. Let $1 \le j \le n_0$, and assume HR($E_j$).

1. By Lemma 7.4.12, part 1, the field $E_j$ is in the Setting, and $d(E_j) = d = m + 1$.
2. Put $w = t^{p^{j-1}}$ and $g = w^p = t^{p^j}$. By Lemma 7.4.21, part 2, $w \notin E_j$ and $E_{j-1} = E_j(w)$. Also $g \in F^{p^j} \subseteq E_j$.
3. The value group. Since $F^{p^j} \subseteq E_j \subseteq F$, we have $p^j\Gamma_F \subseteq \Gamma_{E_j} \subseteq \Gamma_F$. If $\Gamma_{E_j}$ were finitely generated, then its subgroup $p^j\Gamma_F$ would be finitely generated, because a subgroup of a finitely generated abelian group is finitely generated. Multiplication by $p^j$ is an isomorphism $\Gamma_F \to p^j\Gamma_F$, since $\Gamma_F \subseteq \mathbb{R}$ has no torsion. So $\Gamma_F$ would be finitely generated, against Step 0. So $\Gamma_{E_j}$ is not finitely generated. This is the argument of the proof of Proposition 7.12.26.
4. The completion $\hat E_j$ has the value group $\Gamma_{E_j}$, because $E_j$ is dense in $\hat E_j$ (fact (F4) of Section 7.2, and Lemma 3.45.5, part 2). So $\Gamma_{\hat E_j}$ is not finitely generated.
5. Proposition 7.4.30, part 1, with $L = E_j$, $w$ and $g$ as in item 2, and $L' = E_j(w) = E_{j-1}$, gives: $g \notin \hat E_j^p$, the field $\hat E_j$ is a rational complete field of rational rank $m$ of the analytic regime, that is a rational field, and HR($E_{j-1}$) holds if and only if $g \in \mathcal{G}(\hat E_j)$.
6. Proposition 7.12.26, with $\mathbb{F} = \hat E_j$ and $s = g$, gives $g \in \mathcal{G}(\hat E_j)$, because $\Gamma_{\hat E_j}$ is not finitely generated (item 4). Proposition 7.12.26 assumes H1, H2, H3 and H5. These are lists of results of this handbook with written proofs and named quoted inputs (Section 7.12, "The hypotheses"), and we use them as such. Among the results that H1 lists, only Lemma 7.5.14, part 1, Lemma 7.5.21, part 2, and Proposition 7.5.22 quote [Kuh10] or [Nar21], and none of them now uses [NN] (Hypothesis 7.12.1). The route of Proposition 7.12.26 uses Proposition 7.5.22 only from part 1 to part 2, and this step needs only Lemma 7.5.21, part 1. Corollary 5.12.4, part 1, proves Lemma 7.5.14, part 1, without [Kuh10]. So this item uses no result of [Kuh10], [Nar21] or [NN] (Section 7.12, "The whole proof in one place", Steps 5 and 6 and the paragraph after Step 8).
7. So HR($E_{j-1}$) holds. Items 5 and 6 are the first claim of Proposition 7.4.30, part 2, for this $j$. We do not use its second claim, whose $n_0$ is that of Theorem 7.4.19.

For $j = 0$ we get HR($E_0$), that is HR($F$).

Step 4, from HR to M. By Step 0, $\Gamma_F$ is not finitely generated. Theorem 7.5.36, the step from statement 3 to statement 1, gives M($F$) and local uniformization of $\nu$ on $F$. Its proof uses Corollary 7.5.23, Theorem 7.5.30 for the base field $k(x, t)$ of HR($F$), and Lemma 7.5.5. For this value group the status of Theorem 7.5.36 says that each step is written in Section 7.5, with Corollary 5.12.4, part 1, and that Theorems 7.5.11, 7.5.12 and 7.5.13 do not enter. The proof of Theorem 7.5.30 also uses Proposition 7.5.22, from part 1 to part 2, and Lemma 7.5.45 (the status of Theorem 7.5.30). The last step from M to local uniformization is Lemma 7.5.3.

So T3($m$) holds.

(2) Let $\mathbb{F}$ be a rational field of rational rank $m$, and let $c \in \mathbb{F} \setminus \mathbb{F}^p$. We give two proofs that $c \in \mathcal{G}(\mathbb{F})$.

First proof, by Theorem 7.12.7, part 2. If $\Gamma_{\mathbb{F}}$ is not finitely generated, Proposition 7.12.26 gives $c \in \mathcal{G}(\mathbb{F})$. If $\Gamma_{\mathbb{F}}$ is finitely generated, Proposition 7.12.27 gives $c \in \mathcal{G}(\mathbb{F})$.

Second proof, by Corollary 7.1.5. Part 1 gives T3($m$). Corollary 7.1.5 gives (UP$_m$) from T3($m$). Its proof uses Theorem 5.1.1 for the tame fields, the steps from statement 1 to statement 3 of Proposition 3.50.7 (Lemma 3.50.6 and Proposition 3.50.5), and Theorem 7.1.3, part 4, which is Theorem 7.4.27, part 3. $\square$

The two proofs of part 2 have different inputs. The first proof needs Proposition 7.12.27 for a finitely generated value group. Its first proof is in Lean only (tamnd/singularity-lean#834), and it uses Target T1 in Lean. Its second proof is on paper, under H3 and H6, and H6 rests on the core of Chapter 4 (Theorem 4.4.4 and Propositions 4.5.12, 4.5.14 and 4.6.2), which has no second reading (Hypothesis 7.12.6). The second proof of part 2 needs Theorem 5.1.1, the tame case of corank one, which is a result of this project, not yet in a journal, that no outside expert has read. Part 1 needs neither of them.

### The four fields of the assembly

The Lean form of Theorem 7.1.3 is the structure `T3Hypotheses p r` of Definition 7.9.6. It has four fields. We give for each field its proof on paper in Theorem 7.14.1 and its state in Lean on `main`. On paper the proof of part 1 does not pass through the fields `stepByPthRoot` and `hrLarge` in the order of Theorem 7.1.3. It uses Proposition 7.12.26 inside each link of the tower, and only for value groups that are not finitely generated. The fields are a way to read the proof against the Lean assembly.

#### The field `rationalM`

The field `rationalM` is M($E$) for a rational subfield $E = k(x, t)$ of a field of the Setting whose value group is not finitely generated (Definition 7.9.5, part 1). On paper it is Theorem 7.5.30, with Proposition 7.5.44. Step 4 of the proof of Theorem 7.14.1 uses it through Theorem 7.5.36. Theorem 7.5.30 uses Proposition 7.5.22 from part 1 to part 2, and so Lemma 7.5.21, part 1, Lemma 7.5.45 and Corollary 5.12.4, part 1. It quotes [Har, Chapter I, Theorem 1.8A]. It does not use Theorems 7.5.11, 7.5.12 and 7.5.13, so it does not quote [Kuh10], [Nar21] or [NN].

In Lean the field is `Singularity.T3RankOneDefectless.rationalM_holds` (tamnd/singularity-lean#1013), with no named hypothesis. It joins `Singularity.T3RationalMProof.rationalM_of_limitStepFactsRF` (tamnd/singularity-lean#950) with `Singularity.T3RankOneDefectless.limitStepFactsRF_holds`, which is part 4 of Lemma 7.5.45 for Setting RF, with Corollary 5.12.4, part 1, in rank one.

#### The field `hrSmall`

The field `hrSmall` is HR($F$) for a wild field with $d \le m$ (Definition 7.9.5, part 2). On paper it is Theorem 7.3.12, in the form of Theorem 7.3.22. Step 1 of the proof of Theorem 7.14.1 uses it. Theorem 7.3.12 does not depend on Theorem 3.47.2.

In Lean the field is `Singularity.T3CompletionAlgClosed.hrSmall_holds` (tamnd/singularity-lean#997), with no named hypothesis. It joins `Singularity.T3HRSmall.hrSmall` (tamnd/singularity-lean#945) with `Singularity.T3CompletionAlgClosed.completionIsAlgClosed_holds` (tamnd/singularity-lean#997), which proves the algebraic closedness of the completion (Proposition 7.3.18).

#### The field `hrLarge`

The field `hrLarge` is the statement `HRLargeOfStep p r`: (UP$_m$) gives HR($F$) for each wild field with $d = m + 1$ (Definition 7.9.5, part 4). On paper it is Theorem 7.4.27, part 4. Its proof needs HR($E_{n_0}$) for some $n_0$. The first proof of this step is Theorem 7.4.19, which quotes Theorems 7.4.13 and 7.4.14. The second proof is Corollary 7.4.48, which has no quoted input. Steps 2 and 3 of the proof of Theorem 7.14.1 prove the conclusion HR($F$) directly. They use Corollary 7.4.48 for HR($E_{n_0}$), and Propositions 7.4.30 and 7.12.26 in place of (UP$_m$) and Theorem 7.4.27, part 2.

In Lean the field is `Singularity.T3RankOneDefectless.hrLargeOfStep_of_temkinOver_holds` (tamnd/singularity-lean#1013), with the one named hypothesis `Singularity.T3QuotedInputs.TemkinSplitDiscOver p`. This Lean proof follows Theorem 7.4.27, part 4, with the first proof of Theorem 7.4.19: Proposition 7.4.15 with `TemkinSplitDiscOver`, and Proposition 7.4.18 with the theorem of Knaf and Kuhlmann in rank one, `Singularity.T3RankOneDefectless.knafKuhlmannTrivialBaseRankOne_holds` (tamnd/singularity-lean#1013). `Singularity.T3SplitDiscOfTypeFour.temkinSplitDiscOver_of_typeFour` (tamnd/singularity-lean#1038) proves `TemkinSplitDiscOver p` from `Singularity.T3QuotedInputs.TemkinTypeFourSplit p`, by Theorem 7.4.47, part 2, and Remark 7.4.49. So in Lean the field `hrLarge` rests on `TemkinTypeFourSplit p`, which is Theorem 7.13.36. `Singularity.T3Main.temkinSplitDiscOver_holds` (tamnd/singularity-lean#1065) proves `TemkinSplitDiscOver p` with no named hypothesis, and `Singularity.T3Main.t3Hypotheses_holds` gives the four fields together.

#### The field `stepByPthRoot`

The field `stepByPthRoot` is (UP$_m$) (Definition 7.9.5 and Definition 7.9.6). On paper it is part 2 of Theorem 7.14.1. For a value group that is not finitely generated it is Proposition 7.12.26, under H1, H2, H3 and H5. For a finitely generated value group it is Proposition 7.12.27.

In Lean the field is `Singularity.T3StepByPthRootProof.stepByPthRootProblem_holds` (tamnd/singularity-lean#1035), with no named hypothesis. It joins `Singularity.T3NonFGAssembly.stepByPthRootProblem_holds` (tamnd/singularity-lean#1025) with `Singularity.T3RankOneDefectless.limitStepFactsRF_holds` (tamnd/singularity-lean#1013). The case of a finitely generated value group is `Singularity.T3StepFiniteGeneration.stepByPthRootProblemFinite_holds` (tamnd/singularity-lean#834).

### The inputs of the proof

The table lists each step of the proof of part 1 of Theorem 7.14.1, the results that it uses, the results of the literature that these results quote, and the checks inside the project. "No second check" means that the status line of the result says that it had no check by a second person. The names VA10b to VA10g and VA11a in the last column are referee reports inside the project, which the introduction of Section 7.12 names. No result of the table had an outside reading.

| Step | Results | Quoted input | Checks inside the project |
|---|---|---|---|
| 0, $\Gamma_F$ not finitely generated | Lemma 7.2.1, part 1 | none | elementary |
| 1, the case $d \le m$ | Theorem 7.3.12 | the facts (F1) to (F6) of Section 7.2 and textbook facts | one line by line check of Theorem 6.8.3; no second check of the text here |
| 2, an admissible family | Proposition 7.4.23, part 2 | none | no second check |
| 2, HR($E_{n_0}$) | Corollary 7.4.48, with Corollary 7.2.13, Theorem 7.4.47, part 2, and Theorem 7.13.36 | none | no second check |
| 2, the field form of Temkin's theorem | Theorem 7.13.36, with Theorems 7.13.29 and 7.13.35, Theorem 7.4.41 for a Kummer field and Proposition 7.13.5 | none; Theorem 7.13.29 is a known result [Tem3, Theorem 6.3.1(i)] with a proof here | no second check |
| 3, the links of the tower | Lemma 7.4.12, part 1, and Lemma 7.4.21, part 2 | none | part 2 of Lemma 7.4.21 is new, no second check |
| 3, one link is one instance of (UP$_m$) | Proposition 7.4.30, part 1 | none | no second check |
| 3, the value group of $\hat E_j$ | fact (F4) and Lemma 3.45.5, part 2 | [Kuh-book] for (F4) | Lemma 3.45.5 is part of H5 |
| 3, the descent | Proposition 7.12.26, with Proposition 7.12.24, Theorem 7.12.17 and Lemma 7.12.25 | the facts (Hen1) and (Hen4) to (Hen6) of Section 7.5 (in H1), the facts (a) and (b) of Section 3.45 (in H2), the facts of [Kuh-book] in (Hen1), (Hen2) and (Hen5), and textbook facts; no result of [Kuh10], [Nar21] or [NN], since the route uses Proposition 7.5.22 only from part 1 to part 2 and Corollary 5.12.4, part 1, in place of [Kuh10] (Step 3, item 6) | VA10b, VA10f and VA10g; Lemma 7.12.14 by VA11a and VA10g |
| 3, the hypotheses of the descent | H1, H2, H3 and H5 (Hypotheses 7.12.1, 7.12.2, 7.12.3 and 7.12.5) | as in the row above | VA10b to VA10g, as the status of each hypothesis says |
| 4, from HR to M | Theorem 7.5.36, through Corollary 7.5.23, Theorem 7.5.30 (with Proposition 7.5.22, Lemma 7.5.45 and Corollary 5.12.4, part 1) and Lemma 7.5.5 | (Hen1) to (Hen6), [Har, Chapter I, Theorem 1.8A], [Mat] and [Eis95] | Lemma 7.5.45, Proposition 7.5.22 and Corollary 7.5.23: no second check; Lemma 7.5.5: one line by line reading of its proof in Section 3.45, no second check of the text here |
| 4, from M to local uniformization | Lemma 7.5.3, and Volume 3, Proposition 4.1.6 | none | elementary; Lemma 7.5.3 has a complete Lean proof |

The route of Proposition 7.12.26 also uses these statements of Sections 7.10 and 7.11, which are proved there and were checked inside the project: Propositions 7.10.33, 7.11.3 and 7.11.102, Proposition 7.11.4, parts 1 and 2, Theorem 7.11.5, Theorem 7.11.103, parts 1 and 2, and Lemma 7.11.97 (Section 7.12, "The hypotheses"). The route does not use H4, Lemma 7.11.93, Theorem 7.10.35, Theorem 3.47.2 or Proposition 3.50.7 (Section 7.12, "The whole proof in one place").

These links of the proof had no check by a second person: Section 7.13, Theorems 7.4.41 and 7.4.47, Corollary 7.4.48, Remark 7.4.49, Proposition 7.4.30, Lemma 7.4.21, part 2, Proposition 7.4.23, Lemma 7.4.12, part 2, Lemma 7.5.45, Proposition 7.5.44, Proposition 7.5.22, Corollary 7.5.23, and the text of Lemma 7.5.5 in Section 7.5. Lemma 7.12.14, which the introduction of Section 7.12 names as the only new mathematics of its source, had two readers inside the project and no third reading. These are the places where a referee should start. A later referee reading inside the project (the record `reviews/g4-1-theorem-7-14-1.md` of the repository, tamnd/singularity-handbook#1255) read Section 7.13, Theorem 7.4.47, Corollary 7.4.48, Proposition 7.4.30, Theorem 7.12.17 and Lemma 7.12.14 line by line, and checked that each other link of this list says what the proof uses. It found no false step. It did not read Remark 7.4.49, Proposition 7.5.44, Lemma 7.5.45 or the proof of Lemma 7.5.5. It is not an outside reading.

### The former quoted inputs

The first form of Theorem 7.1.3 quoted five papers in its main line: [Kuh10], [Nar21] and [NN] through Theorem 3.47.2 in part 3, and [Tem13] and [KK05] through Theorem 7.4.19 in part 2. The proof of Theorem 7.14.1 quotes none of them. We say for each one what replaces it.

1. [Kuh10] with [Nar21] and [NN]. Theorem 3.47.2 quotes the generalized stability theorem [Kuh10, Theorem 1.1] (Theorem 7.5.11), items of [Nar21] (Theorem 7.5.12) and a lemma of [NN] (Theorem 7.5.13). For a field whose value group is not finitely generated, Theorem 7.5.30 proves case (a) of Theorem 3.47.2 again. It uses Lemma 7.5.45 and Corollary 5.12.4, part 1, in place of these three papers. Corollary 5.12.4, part 1, uses neither [Kuh10, Theorem 1.1] nor Theorem 2.3 of Kuhlmann's paper "The defect". Proposition 7.5.22, from part 1 to part 2, uses only Lemma 7.5.21, part 1, and not items 2 to 7 of Theorem 7.5.12. Each wild field has a value group that is not finitely generated (Lemma 7.2.1, part 1), so Step 4 needs only this case.
2. [KK05]. Theorem 7.4.14 quotes [KK05, Theorem 3.4]. The first proof of Theorem 7.4.19 uses it in Lemma 7.4.17. Corollary 7.4.48 does not use Theorem 7.4.14 or Lemma 7.4.17.
3. [Tem13]. Theorem 7.4.13 quotes [Tem13, Theorem 3.2.6], and the first proof of Theorem 7.4.19 uses it in Proposition 7.4.15. Corollary 7.4.48 uses Theorem 7.4.47, part 2, in its place. That proof uses Theorem 7.13.36, the field form of [Tem13, Theorem 3.2.3] for a base with an algebraically closed residue field, which Section 7.13 proves. Theorem 7.13.36 uses Theorem 7.13.29, which is the type 4 case of [Tem3, Theorem 6.3.1(i)] with a proof here, and Theorem 7.13.35, which uses Theorem 7.4.41. Theorem 7.4.41 quotes the fact that the group $G$ is abelian (Lemma 7.4.39, part 4). In the proof of Theorem 7.13.35 the field $l$ is a Kummer field, and there $G$ is abelian by Lemma 7.13.31, part 2. So this use has no quoted input. Theorem 7.4.37, which quotes [Tem13, Proposition 3.1.7], is proved as Proposition 7.13.5.

Theorem 7.4.47 has no quoted input. It asks that the residue field of the base is algebraically closed. Here the base is $\hat P$, the closure of the perfect hull of $K = k(x)$, and its residue field is $k$ (Theorem 7.4.47, part 1). Remark 7.4.50 recalls why the hypothesis $k \subseteq K$ is needed: the first Lean statement `TemkinSplitDisc` (tamnd/singularity-lean#849) did not ask it, and it is false. Its correction `TemkinSplitDiscOver` (tamnd/singularity-lean#1005) asks $k \subseteq K$, and with it the residue field of $\hat P$ is $k$.

### Why rank one is enough

The literature results that the first proofs quoted hold for valuations of each rank. The proof of Theorem 7.14.1 needs them only for valuations of rank one, and for these the handbook has its own proofs.

- The Setting has rank one and the residue field $k$ (Definition 7.1.1). So $\hat P$ in Theorem 7.4.47 is a complete field of rank one with the residue field $k$, and Theorem 7.13.36 applies to it.
- Lemma 7.5.45 goes from the completion $\hat K$ to the henselization. This step uses that $\hat K$ is henselian, and fact (Hen2) gives this only in rank one (the status of Lemma 7.5.45).
- Corollary 5.12.4, part 1, is the defectless property of a field $k(w_1, \dots, w_m)$ with real values. It replaces [Kuh10, Theorem 1.1] and Theorem 2.3 of "The defect" in Setting RF.
- In Lean, `Singularity.T3RankOneDefectless.abhyankarDefectlessRankOne_holds` and `Singularity.T3RankOneDefectless.knafKuhlmannTrivialBaseRankOne_holds` (tamnd/singularity-lean#1013) prove the rank one forms of Corollary 5.12.4, part 1, and of Theorem 7.4.14 with no named hypothesis. The module documentation of `T3RankOneDefectless` lists each use of these statements on the path to Target T3, and at each use the value group is archimedean. The named hypothesis `AbhyankarDefectlessHigherRank`, a case of [Kuh10, Theorem 1.1] in higher rank, is not used on this path.

### The facts that stay quoted

The proof of Theorem 7.14.1 still quotes these facts. Each is a standard fact of valuation theory, of commutative algebra or of algebra.

- The facts (F1) to (F6) of Section 7.2 on completions, henselizations and the fundamental inequality, from [Kuh-book]. The last claim of (F6) is proved in Proposition 7.3.18.
- The facts (Hen1) to (Hen6) of Section 7.5 on henselizations and étale maps, and the facts (a) and (b) of Section 3.45.
- [Har, Chapter I, Theorem 1.8A], and the results of [Mat] and [Eis95] that Section 7.5 cites.
- [Lan02] for Galois theory, the trace and linear disjointness, and the equivalence of norms over a complete field (Bourbaki, Topological Vector Spaces, Chapter I, Section 2, Theorem 2).
- The lemma of Krasner, Kummer theory and the theorems of Sylow, in Sections 7.3, 7.4 and 7.13.
- The standard textbook facts that the proofs of H1 and H2 quote from [Mat], [Har], [EGA4] and [Stacks], which Section 7.12 does not list one by one.

### The proof in Lean

Lean proves Target T3 with no named hypothesis. The statement T3($m$) is `Singularity.LocalUniformizationWildCorankOne p m` with `Singularity.PropertyMWildCorankOne p m` (Section 7.9). We describe `main` of tamnd/singularity-lean at commit 6fe8ca8, after release 0.9.21 (commit e9da7fa). The last pull requests on Target T3 in it are tamnd/singularity-lean#1059, tamnd/singularity-lean#1060, tamnd/singularity-lean#1062, tamnd/singularity-lean#1063 and tamnd/singularity-lean#1065.

The module `Singularity.T3Proof` (tamnd/singularity-lean#1039, tamnd/singularity-lean#1042) is the final assembly. It fills the four fields of `T3Hypotheses p r` as in the subsection "The four fields of the assembly". `Singularity.T3Proof.t3Hypotheses_of_typeFour` gives `T3Hypotheses p r` from `TemkinTypeFourSplit p` alone. `Singularity.T3Proof.localUniformizationWildCorankOne_of_typeFour` and `Singularity.T3Proof.propertyMWildCorankOne_of_typeFour` give the two statements of Target T3 from `TemkinTypeFourSplit p` alone. `Singularity.T3Proof.localUniformization_rankOne_of_typeFour` and `Singularity.T3Proof.propertyM_rankOne_of_typeFour` give the cell $(r, 1)$ with Target T2. `Singularity.T3Proof.localUniformization_of_pDegree_le_holds` gives the case $d \le m$ with no named hypothesis. This module keeps the named hypothesis `TemkinTypeFourSplit p`, and the module `T3Main` removes it. Since tamnd/singularity-lean#1067, which changed only documentation, the module documentation of `T3Proof` says so.

The named hypothesis `TemkinTypeFourSplit p` is Theorem 7.13.36. The module `Singularity.T3TypeFourSplit` (tamnd/singularity-lean#1043) splits it into five statements in the namespace `Singularity.T3TypeFourSplit`, and `Singularity.T3TypeFourSplit.temkinTypeFourSplit_of_parts` proves it from them. The table gives the state of each statement on `main`.

| Lean statement | Handbook | Lean proof |
|---|---|---|
| `KummerRegularStatement p` | Lemma 7.13.33, part 1 | `Singularity.T3TameKummer.kummerRegularStatement_holds` (tamnd/singularity-lean#1050) |
| `TameClosedStatement p` | Lemma 7.13.32, part 1 | `Singularity.T3TameClosureType.tameClosedStatement_holds` (tamnd/singularity-lean#1048) |
| `TameTypeFourStatement p` | Lemma 7.13.33, part 3 | `Singularity.T3TameClosureType.tameTypeFourStatement_holds` (tamnd/singularity-lean#1048) |
| `TameKummerDescentStatement p` | Theorem 7.4.41, the Kummer case | `Singularity.T3TameKummer.tameKummerDescentStatement_holds` (tamnd/singularity-lean#1050) |
| `TypeFourGeneratorStatement p` | Theorem 7.13.29 (Theorem A) | `Singularity.T3TypeFourGenerator.typeFourGeneratorStatement_holds` (tamnd/singularity-lean#1063, with tamnd/singularity-lean#1060) |

`Singularity.T3TameKummer.temkinTypeFourSplit_of_generator` (tamnd/singularity-lean#1050) proves `TemkinTypeFourSplit p` from `TypeFourGeneratorStatement p` alone. `Singularity.T3TypeFourTower.typeFourGeneratorStatement_of_step` (tamnd/singularity-lean#1060) proves `TypeFourGeneratorStatement p` from `Singularity.T3TypeFourTower.GeneratorStepStatement p Ω` for each complete algebraically closed field $\Omega$ of characteristic $p$. This statement is the claim (*) of the proof of Theorem 7.13.29: a field of type 4 of degree $p$ over the closure of $k(t)$ is the closure of $k(T)$ for some $T$. Steps 2 to 6 of that proof prove it on paper. A chain of Lean modules proves these steps. Its modules for Proposition 7.13.21 and Lemma 7.13.22 (tamnd/singularity-lean#1059) and for Lemma 7.13.24 and Proposition 7.13.25 (tamnd/singularity-lean#1062) are on `main`. `Singularity.T3TypeFourGenerator.generatorStepStatement_holds` (tamnd/singularity-lean#1063) proves the claim (*), and `Singularity.T3TypeFourGenerator.typeFourGeneratorStatement_holds` joins it with `typeFourGeneratorStatement_of_step`. So Theorem 7.13.29 is proved in Lean with no named hypothesis.

The module `Singularity.T3Main` (tamnd/singularity-lean#1065) puts these together. `Singularity.T3Main.temkinTypeFourSplit_holds` is `temkinTypeFourSplit_of_generator` with `typeFourGeneratorStatement_holds`, so it proves Theorem 7.13.36 in Lean. `Singularity.T3Main.temkinSplitDiscOver_holds` proves `TemkinSplitDiscOver p` in the same way. `Singularity.T3Main.t3Hypotheses_holds` gives `T3Hypotheses p r`. `Singularity.T3Main.localUniformizationWildCorankOne_holds` and `Singularity.T3Main.propertyMWildCorankOne_holds` give the two statements of Target T3 for each $p$ and $r$, with no named hypothesis. `Singularity.T3Main.localUniformization_rankOne_holds` and `Singularity.T3Main.propertyM_rankOne_holds` give the cell $(r, 1)$ for a prime $p$, with Target T2 and with no condition on $\Gamma/p\Gamma$. The definitions `TemkinTypeFourSplit` and `TemkinSplitDiscOver` keep their place in the module `T3QuotedInputs`. Since tamnd/singularity-lean#1067 their documentation says that `T3Main` proves them.

The pull request tamnd/singularity-lean#1065 reports that `#print axioms` of each theorem of `T3Main` shows only `propext`, `Classical.choice` and `Quot.sound`, with no sorry and no new axiom. We read the names and the proof terms on `main` at commit 6fe8ca8. We did not run Lean for this section.

The Lean proof is a check of the Lean statements. It follows the written route: the Lean proof of (UP$_m$) follows Section 7.12, the Lean proof of Theorem 7.13.29 follows Section 7.13, and the assembly follows Theorem 7.1.3. It does not change the status on paper, which is this: Theorem 7.14.1 is proved in this text, as a result of this project that no outside expert has read. No outside expert has read the Lean statements against Definitions 7.1.1 and 7.1.2, and the Lean proof is not an outside reading of the written proof.

Part 2 of Theorem 7.14.1 is proved in Lean with no named hypothesis (`Singularity.T3StepByPthRootProof.stepByPthRootProblem_holds`, tamnd/singularity-lean#1035). Its pull request reports the same three axioms.

The Lean proof and the paper proof differ in one place. In Lean the field `hrLarge` follows the first proof of Theorem 7.4.19 with the quoted theorems proved (`TemkinSplitDiscOver` and the theorem of Knaf and Kuhlmann in rank one), and then Theorem 7.4.27, part 4, with (UP$_m$). On paper, part 1 of Theorem 7.14.1 uses Corollary 7.4.48 and applies Proposition 7.12.26 inside each link of the tower. Both rest on Theorem 7.13.36.

### Examples and remarks

**Remark 7.14.2 (the small cases).** For $m = 1$ and $m = 2$, Corollary 7.7.21 gets T3($m$) and (UP$_m$) from Theorem 3.48.7 (Theorem 7.7.18), which rests on [CP19, Theorem 1.1] and [CJS20, Corollary 0.4]. For $m = 1$, Corollary 7.7.16 also gets T3($1$) from the normal form of Giraud [Gir83], under (G1) to (G4). Theorem 7.14.1 gives one more proof for these $m$, with the inputs named after the proof of Theorem 7.14.1. It quotes neither [CP19], [CJS20] nor [Gir83]. For $m = 2$, part 2 still needs Proposition 7.12.27 (in Lean, or on paper under H3 and H6) or Theorem 5.1.1, which quotes [Kap42, Theorem 3]. For $m = 1$, a finitely generated value group is cyclic, and a rational field of rational rank $1$ with a cyclic value group is not of the analytic regime (Lemma 3.55.6, part 4, and Lemma 6.10.3, as in Section 7.12, "The finitely generated case in Lean"). So for $m = 1$ part 2 needs only Proposition 7.12.26.

Status: a consequence of Theorem 7.14.1 and of the results it names, with their status.

This statement is not in Lean.

**Remark 7.14.3 (what the climb does not need).** Step 3 of the proof does not need (UP$_m$) for all rational fields. It needs the good elements $g = t^{p^j}$ of the fields $\hat E_j$ only, and these fields have a value group that is not finitely generated. So part 1 of Theorem 7.14.1 does not use Proposition 7.12.27, Hypothesis 7.12.6, Target T1 or the core of Chapter 4. It does not use Theorem 7.4.27, parts 2 and 3, or Theorem 7.4.19. It does not use Theorem 5.1.1.

Status: a description of the proof above.

This statement is not in Lean.

**Remark 7.14.4 (the scope).** Theorem 7.14.1 is about corank one: valuations of rank one with the residue field $k$ on a function field of transcendence degree $m + 1$. For $m = 3$ it is the wild part of the cell $(3, 1)$ of the table of Section 2.7 (Theorem 13.9.8). With Theorem 13.9.7 for the tame part and Proposition 13.9.9, it gives a written proof of kernel K2 (Conjecture 13.9.6, that is Conjecture 2.7.11) as a result of this project. Theorem 7.14.1 and Theorem 13.9.7 are results of this project that no outside expert has read. Under the policy of Theorem 13.9.7 such results do not close a row of the ledger of $\mathrm{Res}(p, 4)$ (Section 14.8), so Conjecture 13.9.6 stays open there. This section does not touch kernel K3 (Conjecture 2.7.12), the step $\mathrm{G}(p)$ from algebraically closed fields to each field, or the patching statement $\mathrm{P}(p)$ (Conjecture 2.7.13), which Theorem 14.1.3 also needs for $\mathrm{Res}(p, 4)$. The open case (resolution in characteristic $p$ and dimension 4 or more) is not proved, and no text of this milestone says that it is.

Status: a statement of scope.

This statement is not in Lean.

### What this section does not prove

- It does not prove local uniformization in characteristic $p$ in dimension 4 or more, and it does not prove $\mathrm{Res}(p, 4)$.
- It does not give an outside check of Theorem 7.14.1. The proof has links with no check by a second person, listed in the subsection "The inputs of the proof".
- It does not prove the quoted facts of the subsection "The facts that stay quoted".
- It does not prove Theorem 7.13.36 for a base whose residue field is not algebraically closed, and it does not need it.
- It does not give an outside check of the Lean statements. Lean proves Target T3 with no named hypothesis (tamnd/singularity-lean#1065), and this text does not count the Lean proof as an outside reading of Theorem 7.14.1.
- It adds no new step of proof. Each step of Theorem 7.14.1 is a numbered result of this handbook.

### Status

- Theorem 7.14.1 is a result of this project with a complete written proof in this handbook, assembled from results of Sections 7.2 to 7.5, 7.12 and 7.13 and of Chapter 3. It adds no new step. The proof is new, it is not yet in a journal, and no outside expert has read it. Its inputs had checks inside the project as the table says, and several links had no check by a second person. It solves Problem 6.1.2 and Problem 6.11.13. Under the policy of Theorem 13.9.7 it does not yet close the row K2 of the ledger of Section 14.8.
- Remarks 7.14.2 to 7.14.4 are consequences and descriptions.
- Theorem 7.14.1 is proved in Lean with no named hypothesis (tamnd/singularity-lean#1035, tamnd/singularity-lean#1065). The Lean names were read from `main` of tamnd/singularity-lean at commit 6fe8ca8 and from the pull requests tamnd/singularity-lean#1043, tamnd/singularity-lean#1048, tamnd/singularity-lean#1050, tamnd/singularity-lean#1060, tamnd/singularity-lean#1063 and tamnd/singularity-lean#1065, and the documentation from tamnd/singularity-lean#1067. No Lean was run for this section.
- This section had no check by a second person before the referee reading inside the project of tamnd/singularity-handbook#1255 (the record `reviews/g4-1-theorem-7-14-1.md`). That reading found no false step and gave the verdict "sign-off with minor fixes". The minor fixes are in Sections 7.4, 7.12, 7.13 and 7.14. It is not an outside reading, so the status of Theorem 7.14.1 does not change.

### Notes and references

The plan of this proof is the plan of Section 7.1, with the two missing inputs supplied: Section 7.12 for the step by a $p$-th root when the value group is not finitely generated, and Section 7.13 for the theorem of Temkin. The wild case needs only the first kind of value group, and this is why the finitely generated case of (UP$_m$) does not enter part 1.

- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65-119. Theorem 3.2.3 is proved in field form as Theorem 7.13.36. Theorem 3.2.6 (Theorem 7.4.13) is not used.
- [Tem3] M. Temkin, Stable modification of relative curves, J. Algebraic Geom. 19 (2010), 603-677, arXiv 0707.3953. Theorem 6.3.1(i), type 4, is proved as Theorem 7.13.29.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833-846. Theorem 3.4 (Theorem 7.4.14) is not used.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Theorem 1.1 is not used. Corollary 5.12.4, part 1, takes its place in rank one.
- [Nar21] E. Nart, MacLane-Vaquié chains of valuations on a polynomial ring, Pacific J. Math. 311 (2021), 165-195, arXiv 1911.01714. Section 7.5 cites it through Theorem 7.5.12. It is not used.
- [NN] E. Nart and J. Novacoski, The defect formula, arXiv 2207.11119. Section 7.5 cites it through Theorem 7.5.13. It is not used.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Theorem 3 is an input of Theorem 5.1.1, which the second proof of Theorem 7.14.1, part 2, uses.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the facts (F1) to (F6) and the facts of Section 7.5 that H1 names.
- [Har] R. Hartshorne, Algebraic Geometry, Springer, 1977. Used: Chapter I, Theorem 1.8A, in Theorem 7.5.30.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986, and [Eis95] D. Eisenbud, Commutative Algebra with a View Toward Algebraic Geometry, Springer, 1995. Used: the facts that Section 7.5 cites.
- [Lan02] S. Lang, Algebra, revised third edition, Springer, 2002. Used: Galois theory, the trace and linear disjointness.
- N. Bourbaki, Topological Vector Spaces, Chapters 1-5, Springer, 1987, Chapter I, Section 2, Theorem 2. Used: the equivalence of norms over a complete field, in Lemma 7.2.7.
- This section is item C20 of the plan tamnd/singularity-handbook#715. Its Lean form is the final assembly of the plan tamnd/singularity-lean#673, which that plan calls box A4′. In that plan, box K4 is the split of Theorem 7.13.36 into five statements (tamnd/singularity-lean#1043), and box K3, chain A, is the Lean proof of Steps 2 to 6 of the proof of Theorem 7.13.29 (tamnd/singularity-lean#1059, tamnd/singularity-lean#1062 and tamnd/singularity-lean#1063).
- The Lean work is the milestone tamnd/singularity-lean#673. The final assembly is tamnd/singularity-lean#1039 and tamnd/singularity-lean#1042. The fields are tamnd/singularity-lean#997, tamnd/singularity-lean#1013 and tamnd/singularity-lean#1035, the step from the theorem of type 4 is tamnd/singularity-lean#1038, the split of Theorem 7.13.36 is tamnd/singularity-lean#1043, tamnd/singularity-lean#1048 and tamnd/singularity-lean#1050, and the reduction of Theorem 7.13.29 is tamnd/singularity-lean#1060. The final assembly with no named hypothesis is tamnd/singularity-lean#1065, and tamnd/singularity-lean#1067 updated the documentation of the modules on the path of Target T3.
