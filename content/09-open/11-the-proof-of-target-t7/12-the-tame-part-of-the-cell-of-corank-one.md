---
title: The tame part of the cell of corank one
nodes: []
sources: [Kap42, Har, Mat, Ful93, Kuh10, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The tame part of the cell of corank one

Section 11.8 states the tame case of the form M of Target T7 as a claim (Corollary 11.8.9, part 1). Section 11.9 proves Target T7 in the tame part of the cell 4 only under the hypothesis "Assume Theorem 5.1.1" (Proposition 11.9.4). This section gives complete proofs of both statements. It uses only statements with a written proof in the handbook, and for each input it says what its standing is. The main input is Theorem 5.1.1. Chapter 5 gives a complete written proof of it, and its Status asks the reader to treat it as a claim, because no outside expert has read it. So the results of this section on the tame part have the standing of Theorem 5.1.1. They do not depend on Theorem 7.1.3, Proposition 3.50.7, Section 3.47 or Theorem 11.8.7.

The word "tame" has two meanings near Target T7. A pair of the cell 4 is tame if $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = n - 1$ (Definition 11.1.4). A step $K \subseteq K(a^{1/p})$ has a trivial defect if it is in case R (Lemma 11.12.1, part 3). We treat both. For a tame pair, each step gives local uniformization above, in case R and in case D (Corollary 11.12.3). For a wild pair, a step of case R is open when only local uniformization is known below (Problem 11.12.8). It follows from the property M below (Proposition 11.12.7).

The section also says what Lean proves. Each input of the Lean form of Theorem 5.1.1 has a Lean proof on the main branch for a prime $p$, and Target T1 has one too. The module `Singularity.T2Proof` (tamnd/singularity-lean#698) puts them together, so for each prime $p$ the Lean forms of Theorem 5.1.1 are proved in Lean, as a result of this project. The case $p = 0$ is proved in Lean too, as a result of this project (tamnd/singularity-lean#744, Volume 9, Section 5.19). The statements of this section are not in Lean.

### The setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$, and $n = m + 1 \ge 2$. We use the class $\mathcal{C}(n, k)$ and the cells of Definition 11.1.4, the statements T7, T7$^{\mathrm{rc}}$ and T7$^{\mathrm{M}}$ of Definitions 11.1.2, 11.1.3 and 11.8.2, the Setting of Section 11.8, the property M of Definition 3.45.3, the good rings of Definition 3.50.1, and the notation of Section 11.3 for a step: $a \in K \setminus K^p$, $K' = K(\theta)$ with $\theta^p = a$, and $w$ the extension of $\nu$ to $K'$. A set of pairs is *closed under steps* as in Section 11.9. We write $\mathcal{T}_n$ for the set of the pairs $(K, \nu) \in \mathcal{C}(n, k)$ with $s = 1$ and $\dim_{\mathbb{F}_p}\Gamma_K/p\Gamma_K = n - 1$. By Lemma 11.8.1, parts 1 and 3, $\mathcal{T}_n$ is the set of the tame fields of the Setting with $m = n - 1$. For $n \ge 4$ the tame part of the cell 4 is the set of the pairs of $\mathcal{T}_n$ whose value group is not finitely generated.

### The tame pairs under a step

**Lemma 11.12.1 (the tame pairs under a step).** Let $(K, \nu) \in \mathcal{T}_n$, let $a \in K \setminus K^p$, let $K' = K(\theta)$ with $\theta^p = a$, and let $w$ extend $\nu$ to $K'$.

1. The pairs $(K, \nu)$ and $(K', w)$ satisfy the hypotheses of Theorem 5.1.1 with $m = n - 1$.
2. $(K', w) \in \mathcal{T}_n$, and $\Gamma_{K'}$ is finitely generated if and only if $\Gamma_K$ is. So $\mathcal{T}_n$ is closed under steps, and for $n \ge 4$ the tame part of the cell 4 is closed under steps.
3. The extension $w$ is unique. The step has a trivial defect, that is, $[K' : K] = e(K'/K)f(K'/K)$, if and only if it is in case R. In case D we have $e(K'/K) = f(K'/K) = 1$.

This statement is not in Lean.

Status: proved in this handbook. It is bookkeeping with Lemma 11.8.1, Lemma 11.3.1 and Theorem 11.3.6.

*Proof.* Part 1. By Lemma 11.8.1, part 1, $(K, \nu)$ is in the Setting: $K/k$ is a function field of transcendence degree $m + 1$, $\nu$ has rank one, $\operatorname{rr}\Gamma_K = m$ and $K\nu = k$. With $\dim_{\mathbb{F}_p}\Gamma_K/p\Gamma_K = m$ these are exactly the hypotheses of Theorem 5.1.1 for $F = K$ and $G = \Gamma_K$. By Lemma 11.8.1, part 4, $(K', w)$ is in the Setting with $\dim_{\mathbb{F}_p}\Gamma_{K'}/p\Gamma_{K'} = m$, so the same holds for it.

Part 2. The first claim is part 1 with Lemma 11.8.1, parts 1 and 4. For $n \ge 4$, a pair of $\mathcal{T}_n$ lies in the cell 4 if and only if its value group is not finitely generated, and then it is tame (Definition 11.1.4). Lemma 11.8.1, part 4, keeps both conditions. This is also Corollary 11.2.7, part 1.

Part 3. The field $K$ has rank one and the perfect residue field $k$, so the setting of Section 11.3 holds, and Lemma 11.3.1 gives a unique extension $w$. In case R, Theorem 11.3.6, part 3, gives $e(K'/K) = p$ and $f(K'/K) = 1$, so $e f = p = [K' : K]$. In case D, Theorem 11.3.6, part 2, gives $\Gamma_{K'} = \Gamma_K$ and $K'w = K\nu$, so $e f = 1 < p$. $\square$

### The tame fields of the Setting

The next theorem replaces Corollary 11.8.9, part 1. It gives the same conclusion with a complete proof, and it does not use Theorem 11.8.7, Proposition 11.8.3 or Proposition 3.50.7.

**Theorem 11.12.2 (the tame fields of the Setting).** Let $(E, \nu) \in \mathcal{T}_n$, let $a \in E \setminus E^p$, and let $E' = E(a^{1/p})$ with the extension of $\nu$.

1. M($E$) and M($E'$) hold, and the valuations of $E$ and $E'$ have local uniformization. The fields $E$ and $E'$ have good rings. More precisely, for each local ring $A \subseteq E'$ that is essentially of finite type over $k$ and dominated by the valuation, and each finite set $Z \subset E'^\times$, there is a good ring $R$ of $E'$ with parameters $(x, t)$ such that $A \subseteq R$ and each $z \in Z$ is $x^{b(z)}u_z$ with $b(z) \in \mathbb{Z}^m$ and $u_z \in R^\times$. The same holds for $E$.
2. T7$^{\mathrm{M}}$ holds in $\mathcal{T}_n$. Problem 2.8.19 holds for each $(E, \nu) \in \mathcal{T}_n$.
3. T7 and T7$^{\mathrm{rc}}$ hold in $\mathcal{T}_n$.

This statement is not in Lean. The two forms of Theorem 5.1.1 that the proof uses are the propositions `Singularity.LocalUniformizationTameCorankOne p r` and `Singularity.PropertyMTameCorankOne p r`. Remark 11.12.5 says what Lean proves of them. The step from $E$ to $E'$, the good rings and the forms T7, T7$^{\mathrm{rc}}$ and T7$^{\mathrm{M}}$ in $\mathcal{T}_n$ are not stated in Lean.

Status: proved in this handbook from Theorem 5.1.1 and Lemma 3.50.6, with Lemmas 11.12.1 and 11.9.1, which are proved in this handbook. Theorem 5.1.1 is a result of this project with a complete written proof and the cited input of its Status; no outside expert has read it, and its Status asks the reader to treat it as a claim. Lemma 3.50.6 is a result of this project with cited input [Ful93, Section 2.6] through Lemma 3.50.2, read line by line inside the project. So this theorem has the standing of Theorem 5.1.1. When $\Gamma_E$ is finitely generated, it is also Theorem 11.8.8, part 1, from Theorem 4.1.3.

*Proof.* Part 1. By Lemma 11.12.1, part 1, Theorem 5.1.1 applies to $E$ and to $E'$. It gives M($E$), M($E'$) and local uniformization of both valuations. Lemma 3.50.6 applies to $E'$, because $E'$ is in the Setting and M($E'$) holds. It gives the good ring $R$ with $A \subseteq R$ and the monomial form of each $z \in Z$. With $A = k$ and $Z = \emptyset$ it gives a good ring of $E'$. The same argument works for $E$.

Part 2. Let $(K, \nu) \in \mathcal{T}_n$, let $a \in K \setminus K^p$ and let $K' = K(a^{1/p})$. Part 1 for $E = K$ gives M($K'$). So the conclusion of Definition 11.8.2 holds, and we did not use its hypothesis M($K$). For Problem 2.8.19, let $(E, \nu) \in \mathcal{T}_n$ have a good ring, let $a \in E \setminus E^p$, and let $F = E(a^{1/p})$ be immediate over $E$. Part 1 with $E' = F$ gives a good ring of $F$. Here too we did not use the hypotheses of the problem.

Part 3. By Lemma 11.12.1, part 2, $\mathcal{T}_n$ is closed under steps. By part 1 each pair of $\mathcal{T}_n$ has local uniformization. Lemma 11.9.1 for $c = \mathcal{T}_n$ gives T7 and T7$^{\mathrm{rc}}$ in $\mathcal{T}_n$. $\square$

The proof of part 2 gets the good ring from M by Lemma 3.50.6. Section 11.8 gets it from Proposition 3.50.7, which is an equivalence and rests on Theorem 3.47.2. Only the direction "M gives a good ring" is needed here, and Lemma 3.50.6 gives it without Theorem 3.47.2 (Exercise 4).

Chapter 4 adds nothing to Theorem 11.12.2. Theorem 4.1.3 needs a finitely generated value group. A tame field with a finitely generated value group is covered by Theorem 11.8.8, part 1, and by Theorem 5.1.1 too (Section 5.1, remark 1 after Theorem 5.1.1). A wild field never has a finitely generated value group (Lemma 11.8.1, part 3), and Chapter 5 needs the tame case. So neither chapter reaches a wild field.

### Target T7 in the tame part of the cell 4

The next corollary replaces Proposition 11.9.4. It has no hypothesis "Assume Theorem 5.1.1": it uses Theorem 5.1.1 as a cited result, with its standing.

**Corollary 11.12.3 (Target T7 in the tame part of the cell 4).** Let $n \ge 4$, let $(K, \nu)$ be a tame pair of the cell 4, let $a \in K \setminus K^p$, let $K' = K(\theta)$ with $\theta^p = a$, and let $w$ be the extension of $\nu$ to $K'$.

1. $(K', w)$ is a tame pair of the cell 4.
2. The valuation $w$ has local uniformization, M($K'$) holds, and $K'$ has a good ring. This holds in case R, where the step has a trivial defect, and in case D.
3. Let $S \subseteq K$ be finite. If $\nu$ has a regular center on an affine model of $K/k$ that contains $S$, then $w$ has a regular center on an affine model of $K'/k$ that contains $S$.

So T7, T7$^{\mathrm{rc}}$ and T7$^{\mathrm{M}}$ hold in the tame part of the cell 4, and each pair of it has local uniformization, the property M and a good ring.

This statement is not in Lean. Target T7 is `Singularity.LocalUniformizationPthRootStep p n` in Lean, and its two cases are `Singularity.LocalUniformizationPthRootStepRamified p n` and `Singularity.LocalUniformizationPthRootStepDefect p n` (`Singularity.localUniformizationPthRootStep_iff_cases`). They are stated and open for $n \ge 4$. Their restriction to the tame part of the cell 4 is not stated in Lean.

Status: proved in this handbook from Theorem 11.12.2, so from Theorem 5.1.1 and Lemma 3.50.6. It has the standing of Theorem 5.1.1: a complete written proof that no outside expert has read, which the reader must treat as a claim.

*Proof.* The tame part of the cell 4 is a subset of $\mathcal{T}_n$, and it is closed under steps by Lemma 11.12.1, part 2. This gives part 1. Theorem 11.12.2, part 1, applies to $(K, \nu)$ and to $(K', w)$, and gives part 2. The case of the step plays no role. Lemma 11.9.1 for the tame part of the cell 4 gives part 3 and T7. Theorem 11.12.2, part 2, gives T7$^{\mathrm{M}}$, because the tame part is a subset of $\mathcal{T}_n$. $\square$

**Remark 11.12.4 (the statements of Chapter 5 that give local uniformization of $w$).** In Corollary 11.12.3 the value group $G = \Gamma_{K'}$ is not finitely generated. So the proof of Theorem 5.1.1 for $(K', w)$ takes the branch for such a group. The proof at the end of Section 5.5 cites these statements in its steps. They rest in turn on Sections 5.2 to 5.4, 5.11 to 5.13 and 3.55, as the Status of Theorem 5.1.1 lists.

1. Step (i): Lemma 5.1.2 gives positive $\gamma_1, \dots, \gamma_m \in G$ whose classes form a basis of $G/pG$, and elements $x_i \in K'$ with $w(x_i) = \gamma_i$.
2. Step (ii): Proposition 3.55.7, part 1, gives $t \in K'$ such that $(x, t)$ is a $p$-basis of $K'$.
3. Step (iii): Lemma 3.55.11 gives the monomials, and Lemma 5.4.1, part 3, gives the union base $B$. Let $\lambda = \operatorname{dist}(t, B)$.
4. Step (iv), the case $\lambda = \infty$: Proposition 5.12.5, Lemma 3.55.18, the proof of Proposition 3.55.19 up to its last sentence, Lemma 3.55.5, part 2, and Lemma 3.55.15, part 4. They give $W \in K'$ with $k(x, W) \subseteq K' \subseteq k(x, W)^h$ and an infinite support of $W$.
5. Step (v), the case $\lambda < \infty$: Propositions 5.4.10 and 5.4.12, Theorem 5.5.3 and Lemma 5.5.1, part 2. They give the same, with $W = V''$.
6. Step (vi): Lemma 5.5.6 applies to $W$, Theorem 5.13.11, part 3, gives M($k(x, W)$), Corollary 5.10.4 gives M($K'$), and Lemma 3.45.6 gives local uniformization of $w$.

The proof does not use Corollary 5.14.6 or Section 5.14, which serve a finitely generated $G$. It does not use Proposition 5.5.8, Section 3.47, Proposition 3.50.7, Theorem 4.1.3 or Target T1. The cited input of this branch is [Kap42, Theorem 3], [Har, Chapter I, Theorem 4.8A, and Chapter II, Theorem 8.6A], [Mat, Section 26] and [Mat, Theorems 14.4, 15.1, 17.8, 23.1 and 23.7] (the Status of Theorem 5.1.1, items 1 to 3). Step (vi) in this form had no check by a reader of the project who did not write it (Section 5.5, Status).

The proof starts again at $K'$, and it does not use the data of $K$. Two links remain. First, $d(K') = d(K)$ (Section 11.9, Exercise 3). By Theorem 5.8.6, conditions 1 and 5, the same case, (iv) or (v), occurs for $K$ and for $K'$. Theorem 5.8.6 is a result of this project that had no check by a second person. Second, in case D we have $\Gamma_{K'} = \Gamma_K$, so the elements $x_i \in K$ chosen for $K$ also serve in step (i) for $K'$. In case R this can fail. If $\nu(a) = \gamma_1$, then $\gamma_1 = p\,w(\theta) \in p\Gamma_{K'}$, and step (i) must replace $x_1$, for example by $\theta$.

The Lean proof of `Singularity.T2Assembly.localUniformizationTameCorankOne_of_hypotheses` splits on `Module.Finite ℤ (Additive V.ValueGroupˣ)` in the same way. In the branch where the value group is not finitely generated, it does not use its hypothesis on Target T1 or the field `finiteChainM`. It uses the field `chainM` and the theorem `Singularity.T1EtaleLift.hasLocalUniformization_of_denseSubfield`.

This statement is not in Lean.

### What is proved, what is in Lean, what is a claim

**Remark 11.12.5 (the inputs and their standing).** The table lists each input of Theorem 11.12.2 and Corollary 11.12.3, and the inputs of the two statements below on wild pairs.

| Input | Used in | Standing |
|---|---|---|
| Lemma 11.8.1, Corollary 11.2.7, Lemma 11.9.1 | Lemma 11.12.1, Theorem 11.12.2, part 3, Corollary 11.12.3 | proved in this handbook |
| Lemma 11.3.1, Lemma 11.3.3, Theorem 11.3.6 | Lemma 11.12.1, part 3, Proposition 11.12.7, examples | classical, with a proof in this handbook; Theorem 11.3.6 is in Lean in all four parts (tamnd/singularity-lean#748) |
| Lemma 3.45.6 | step (vi) of Theorem 5.1.1 | proved in this handbook, and in Lean as `Singularity.hasLocalUniformization_of_hasPropertyM` |
| Theorem 5.1.1 | Theorem 11.12.2, part 1 | a result of this project with a complete written proof; no outside reading; a claim by its Status |
| Lemma 3.50.6 | Theorem 11.12.2, parts 1 and 2, Proposition 11.12.7 | a result of this project with [Ful93, Section 2.6]; read inside the project |
| Proposition 3.50.7, Theorem 3.47.2 | Proposition 11.12.7 (M and local uniformization of $E'$) | results of this project with cited input; for a wild field, case (a) of Theorem 3.47.2 has no literature support |
| Theorem 7.3.12, through Theorem 7.1.3, part 1 | Remark 11.12.6 only | a claim with a written proof |

In Lean, on the main branch, Theorem 5.1.1 has the two forms `Singularity.LocalUniformizationTameCorankOne p r` and `Singularity.PropertyMTameCorankOne p r`. The theorems `Singularity.T2Assembly.localUniformizationTameCorankOne_of_hypotheses` and `Singularity.T2Assembly.propertyMTameCorankOne_of_hypotheses` derive them from the structure `Singularity.T2Assembly.T2Hypotheses p r`, and the first one also from `Singularity.LocalUniformizationDefectOneFinitelyGenerated p r`. Each field of the structure has a Lean proof on the main branch. The list gives the item of Remark 5.15.1, the field and its proof.

1. B1, `pBasis`: `Singularity.T2PBasis.pBasisExists_holds`.
2. B2, `monomials`: `Singularity.T2MonomialSection.monomialSection_holds`.
3. B3, `complete`: `Singularity.T2SupportChoice.completeChoice_holds`, for $p$ prime.
4. B4, `completeSupport`: `Singularity.T2SupportSequence.completeSupport_holds`.
5. B5, `chain`: `Singularity.T2ChainExists.chainExists_holds`, for $p$ prime.
6. B6, `defect`: `Singularity.T2CaseOneIrrational.defectStep_holds`.
7. B7, `tame`: `Singularity.T2ConjugateSwap.tameDescent_holds`, for $p$ prime.
8. B8, `support`: `Singularity.T2SupportSequence.supportSequence_holds`.
9. B9, `perturb`: `Singularity.T2UnionPerturbation.perturbation_holds`, for $p$ prime.
10. B10, `change`: `Singularity.T2SupportFiniteIndex.monomialChange_holds`, for $p$ prime.
11. B11, `rational`: `Singularity.T2RationalSubfield.rationalSubfield_holds`.
12. B12, `chainM`: `Singularity.T2MonomialTransform.chainM_holds`.
13. B13, `finiteChainM`: `Singularity.T2FiniteChainM.finiteChainM_holds_of_prime`, for $p$ prime.
14. B14, `transfer`: `Singularity.T2Transfer.transfer_holds`.

Target T1 is `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds`, for $p$ prime. So the two assembly theorems, applied to these proofs, give the two Lean forms of Theorem 5.1.1 for each prime $p$. This is Remark 5.17.9. The theorems `Singularity.T2Proof.localUniformizationTameCorankOne_holds` and `Singularity.T2Proof.propertyMTameCorankOne_holds` of tamnd/singularity-lean#698 state the result of this application (Volume 9, Section 5.18). The second one uses no Target T1, and Lemma 3.45.6 gives local uniformization from it (`Singularity.T2Proof.localUniformizationTameCorankOne_of_propertyMTameCorankOne`). The case $p = 0$ is proved in Lean too, as a result of this project (tamnd/singularity-lean#744, Volume 9, Section 5.19). This is not a Lean proof of Theorem 11.12.2. The Lean forms of Theorem 5.1.1 are about one field. The step to $E'$, the closure of $\mathcal{T}_n$ under steps, the good rings and the forms of Target T7 in this section are not in Lean. The agreement between the Lean statements and Theorem 5.1.1 is Section 5.15, and it is a reading by the project.

This statement is not in Lean.

### The case $d \le m$

**Remark 11.12.6 (Corollary 11.8.9, part 2, stays a claim).** Part 2 of Corollary 11.8.9 says that $d(E') \le m$ gives M($E'$), from Theorem 7.1.3, parts 1 and 3. This section does not prove it. If $E$ is tame, then $E'$ is tame (Lemma 11.12.1, part 2), and Theorem 11.12.2 gives M($E'$) for each value of $d$. If $E$ is wild, then $E'$ is wild, and its value group is not finitely generated (Lemma 11.8.1, part 3). Then Theorem 4.1.3 does not apply, because it needs a finitely generated value group, and Theorem 5.1.1 does not apply, because it needs the tame case. So for a wild $E$ part 2 needs Chapter 7. It rests on Theorem 7.3.12, a claim with a written proof, and on Proposition 3.50.7 with Theorem 3.47.2 in case (a), for which the project knows no literature support (Section 11.9, after Problem 11.9.5). Note that $d(E') = d(E)$ (Section 11.9, Exercise 3). So part 2 is a statement on the wild fields $E$ with $d(E) \le m$, and the step plays no role in it.

This statement is not in Lean.

### A step of case R over a wild pair

The proof of Corollary 11.12.3 does not use the hypothesis of Target T7: it proves local uniformization above the step directly. Over a wild pair no such direct proof is known. The next proposition shows what the property M below gives in case R.

**Proposition 11.12.7 (case R from the property M below).** Let $(E, \nu)$ be in the Setting, tame or wild, with M($E$). Let $a \in E \setminus E^p$, and assume that the step $E' = E(\theta)$ with $\theta^p = a$ is in case R.

1. $E'$ has a good ring.
2. M($E'$) holds, and the valuation of $E'$ has local uniformization.

This statement is not in Lean.

Status: a result of this project, with cited input. Part 1 rests on Lemma 3.50.6 and on Steps 2 to 4 of the proof of Lemma 3.50.10, so on Lemmas 3.50.2 and 3.50.3 with [Ful93, Section 2.6], and not on Theorem 3.47.2. These lemmas are results of this project. Part 2 adds Proposition 3.50.7, so Theorem 3.47.2 with its cited input [Kuh10, Theorem 1.1], [Nar21], [NN, Section 7], [Ful93, Section 2.6] and [Har, Chapter I, Theorem 1.8A]. For a wild field $E'$ this uses Theorem 3.47.2 in case (a), for which the project knows no literature support, so for a wild field part 2 is a claim. The proof is short once these results are given, and it is not yet in a journal.

*Proof.* Part 1. Choose $h \in E$ with $\nu(a - h^p) = \delta(a)$. By Theorem 11.3.6, part 1, $\nu(a - h^p) \notin p\Gamma_E$. Put $g = a - h^p$ and $\theta' = \theta - h$. Then $g \ne 0$, $\theta'^p = g$ and $E(\theta') = E'$, as in the proof of Proposition 11.8.3. Lemma 3.50.6 with $A = k$ and $Z = \{g\}$, which applies because M($E$) holds, gives a good ring $R$ of $E$ with parameters $(x, t)$ and $g = x^bu$ with $b \in \mathbb{Z}^m$ and $u \in R^\times$. This is Step 1 of the proof of Lemma 3.50.10 with $\ell = p$, without its first sentence, which gets M($E$) from Proposition 3.50.7. Steps 2 to 4 of that proof, for $R$, $g$ and the root $\theta'$, give a good ring of $E'$. These steps use Lemmas 3.50.2 and 3.50.3, the construction of Step 4 of the proof of Lemma 3.50.9, and the fact $b \notin p\mathbb{Z}^m$ of Step 1. They do not use Proposition 3.50.7.

Part 2. By part 1 and Proposition 3.50.7, statement 2 gives statement 1 and local uniformization. $\square$

By Proposition 11.12.7, case R over a pair of the Setting is solved once M is known below. The hypothesis of Target T7 is weaker: it gives local uniformization below, and Section 11.8 says that we do not know that local uniformization gives M for a pair of the Setting. This is the gap.

**Problem 11.12.8 (a step of case R over a wild pair).** Let $n \ge 4$, and let $(K, \nu)$ be a wild pair of the cell 4 such that $\nu$ has local uniformization. Let $a \in K \setminus K^p$, and assume that the step $K' = K(a^{1/p})$ is in case R. Prove that the extension $w$ of $\nu$ to $K'$ has local uniformization.

Status: solved by Theorem 7.14.1, part 1. The field $K'$ is in the Setting with the same $\dim_{\mathbb{F}_p}\Gamma/p\Gamma$ as $K$, and its value group is not finitely generated (Lemma 11.8.1, part 4), so $(K', w)$ is again a wild pair of the cell 4. Theorem 7.14.1, part 1, with $m = n - 1$, gives local uniformization of $w$ on $K'$. The hypotheses that $\nu$ has local uniformization and that the step is in case R are not needed. Theorem 7.14.1 is a result of this project with a complete written proof in this handbook. The proof is new, it is not yet in a journal, and no outside expert has read it. The problem was open when this section was written, and we keep its statement and the text after it as they were. This statement is not in Lean in this form. It is the restriction of `Singularity.LocalUniformizationPthRootStepRamified p n` to the wild part of the cell 4, and this restriction is not stated in Lean. Lean proves local uniformization for each wild field of the Setting with no named hypothesis (`Singularity.T3Main.localUniformizationWildCorankOne_holds`, tamnd/singularity-lean#1065).

This is Target T7 in the wild part of the cell 4, for the steps with a trivial defect.

What is missing. A way to write the element $g = a - h^p$ of the proof of Proposition 11.12.7 as a monomial times a unit in a regular system of parameters whose values are linearly independent, on a regular center of $\nu$. The property M gives this (Lemma 3.50.6). Local uniformization gives only a regular center that contains $g$. On such a center the ring generated by $\theta - h$ need not be regular (Example 11.12.10), and the handbook has no statement that monomializes $g$ along $\nu$ for a wild pair of the cell 4 with only local uniformization below. Chapter 5 does not help. Step (i) of its proof needs $m$ values whose classes form a basis of $\Gamma/p\Gamma$ (Lemma 5.1.2), and for a wild pair $\dim_{\mathbb{F}_p}\Gamma/p\Gamma < m$.

What is known.

1. If $(K, \nu)$ is tame, then Corollary 11.12.3 gives the conclusion, with the standing of Theorem 5.1.1.
2. If M($K$) holds, then Proposition 11.12.7 gives the conclusion, with the status of Proposition 3.50.7 in the wild case.
3. The wild pairs for which Chapters 6 and 7 give local uniformization get it from HR and M: Corollaries 6.3.4 and 6.6.8, and Theorem 7.1.3, parts 1 and 3. These are claims with written proofs. For these pairs M($K$) holds as a claim, and item 2 applies. So Chapters 6 and 7 give no wild pair where the hypothesis of Problem 11.12.8 holds and M is not known.
4. For $n = 4$, local uniformization of each wild pair of the cell 4 would solve the problem, because $(K', w)$ is again such a pair. That is Problem 11.9.5.

The smallest open statement. Problem 11.12.8 for $n = 4$. By Proposition 11.12.7 it follows from this statement: for each wild pair $(K, \nu)$ of the cell 4 with $n = 4$, local uniformization of $\nu$ gives M($K$). It is the question of Section 11.8, after Definition 11.8.2, for these pairs.

### Worked examples

**Example 11.12.9 (a tame pair of the cell 4 with steps of both cases).** Let $\ell \ne p$ be a prime, and let $F = E(z_1, z_2)$ be the field of Example 13.9.11, with $E = k(u, y)$, $y = \sum_{i \ge 1}u^{1 - \ell^{-i}}$ and
$$\Gamma = \Gamma_F = \mathbb{Z}[1/\ell] + \mathbb{Z}\sqrt 2 + \mathbb{Z}\sqrt 3, \qquad \nu(u) = 1, \quad \nu(z_1) = \sqrt 2, \quad \nu(z_2) = \sqrt 3.$$
Put $v = y^p$ and $K = k(u, v, z_1, z_2) \subseteq F$. The elements $u$ and $y$ are algebraically independent over $k$ (Example 3.46.17), and $z_1, z_2$ are algebraically independent over $E$. So $u, v, z_1, z_2$ are algebraically independent over $k$, and $K$ is a rational function field of transcendence degree 4. Then $F = K(y)$ with $y^p = v$, and $v \notin K^p$, because $v$ is one of the variables. The residue field of $K$ is $k$, because $k \subseteq K \subseteq F$ and $F\nu = k$.

We show $\Gamma_K = \Gamma$. For each $\gamma \in \Gamma$ we have $p\gamma \in \Gamma_K$, because $F^p \subseteq K$. The group $\Gamma_K$ contains $1, \sqrt 2, \sqrt 3$ and $p\Gamma$. We have $\mathbb{Z} + p\mathbb{Z}[1/\ell] = \mathbb{Z}[1/\ell]$, because $\mathbb{Z}[1/\ell]/p\mathbb{Z}[1/\ell] \cong \mathbb{F}_p$ and $1 \notin p\mathbb{Z}[1/\ell]$ (Exercise 2). So $\Gamma_K \supseteq \mathbb{Z}[1/\ell] + \mathbb{Z}\sqrt 2 + \mathbb{Z}\sqrt 3 = \Gamma$. Thus $(K, \nu) \in \mathcal{C}(4, k)$ with $r = 3$, $s = 1$, a value group that is not finitely generated, and $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = 3$. It is a tame pair of the cell 4.

Three steps of $K$.

1. $a = v$. Then $K' = F$, and $e(F/K) = 1$. By Theorem 11.3.6, part 3, the step is in case D. Its defect is $p$ (Lemma 11.12.1, part 3).
2. $a = z_1$. Then $\nu(a) = \sqrt 2 \notin p\Gamma$, so the step is in case R by Lemma 11.3.3, part 3, and $\Gamma_{K'} = \mathbb{Z}[1/\ell] + \mathbb{Z}\frac{\sqrt 2}{p} + \mathbb{Z}\sqrt 3$.
3. $a = u$. Then $\nu(a) = 1 \notin p\Gamma$, so the step is in case R, and $\Gamma_{K'} = \frac{1}{p}\mathbb{Z}[1/\ell] + \mathbb{Z}\sqrt 2 + \mathbb{Z}\sqrt 3$.

Exercise 1 computes the groups. By Corollary 11.12.3, in each of the three steps $w$ has local uniformization, M($K'$) holds and $K'$ has a good ring, with the standing of Theorem 5.1.1. In step 1 the field $K' = F$ is the pair of Example 13.9.11, and Theorem 13.9.7 states local uniformization for it as a claim. Corollary 11.12.3 gives it with the proof of Theorem 5.1.1. The proof for $K'$ takes the branch of Remark 11.12.4, because $\Gamma_{K'}$ is not finitely generated.

**Example 11.12.10 (a step of case R over a wild pair).** Let $p \ge 3$, and let $F = k(x_1, x_2, x_3, t)$ be the field of Corollary 6.10.17 with $m = 3$, $\gamma_2 = \sqrt 2$ and $\gamma_3 = \sqrt 3$, as in Example 11.9.11. That corollary is a claim with a written proof. It gives $\Gamma_F = \mathbb{Z}[1/p] \oplus \mathbb{Z}\sqrt 2 \oplus \mathbb{Z}\sqrt 3$, $\nu(x_1) = 1$, $\nu(x_2) = \sqrt 2$, $\nu(x_3) = \sqrt 3$ and $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F = 2$. So the pair is a wild pair of the cell 4 with $n = 4$. In its proof $\nu(t) = -1/p$, because $\psi_1 = X$ and $c_1 \ne 0$ (Lemma 6.10.10, part 4). Put $s = 1/t$, so $\nu(s) = 1/p$. The ring
$$R = k[x_1, x_2, x_3, s]_{(x_1, x_2, x_3, s)}$$
is a good ring of $F$ with the parameters $(x_1, x_2, x_3; s)$: it is regular of dimension 4, its fraction field is $F$, the four parameters have positive values, and $1, \sqrt 2, \sqrt 3$ are linearly independent over $\mathbb{Q}$.

Let $a = x_2^2 + x_3^3$. Then $\nu(x_2^2) = 2\sqrt 2 < 3\sqrt 3 = \nu(x_3^3)$, so $\nu(a) = 2\sqrt 2$. Its coordinate on $\sqrt 2$ is $2$, which is prime to $p$, so $\nu(a) \notin p\Gamma_F$. So $a \notin F^p$, and the step $F' = F(\theta)$ with $\theta^p = a$ is in case R by Lemma 11.3.3, part 3. Its defect is trivial, and $F'$ is a wild pair of the cell 4.

The first model fails. The local ring $S_0$ of $R[Y]/(Y^p - a)$ at the ideal $(x_1, x_2, x_3, s, Y)$ is a local ring of $F'$ dominated by $w$, because $w(\theta) = 2\sqrt 2/p > 0$. It is not regular, because $Y^p - x_2^2 - x_3^3$ lies in the square of the maximal ideal of the regular local ring $R[Y]_{(x_1, x_2, x_3, s, Y)}$ (Exercise 3). So a regular center of $\nu$ that contains $a$ does not give, by adjoining $\theta$, a regular center of $w$.

One blow-up repairs it. Put $x_3' = x_3/x_2$, with $\nu(x_3') = \sqrt 3 - \sqrt 2 > 0$, and $R_1 = k[x_1, x_2, x_3', s]_{(x_1, x_2, x_3', s)}$. It is a good ring of $F$, because $1, \sqrt 2, \sqrt 3 - \sqrt 2$ are linearly independent over $\mathbb{Q}$. In $R_1$ we have $a = x_2^2u$ with the unit $u = 1 + x_2x_3'^3$. Choose integers $\alpha, \beta$ with $2\alpha + p\beta = 1$, and put $z = \theta^\alpha x_2^\beta$. Then $z^p = x_2u^\alpha$, and $F(z) = F'$, because $\alpha$ is prime to $p$. The local ring $S$ of $R_1[Z]/(Z^p - x_2u^\alpha)$ at $(x_1, x_2, x_3', s, Z)$ is regular with the parameters $(x_1, x_3', Z; s)$, because the relation has the term $x_2u^\alpha$ of order one. Its parameters have the values $1$, $\sqrt 3 - \sqrt 2$ and $\sqrt 2/p$, which are linearly independent over $\mathbb{Q}$. So $S$ is a good ring of $F'$. By Proposition 3.50.7, M($F'$) and local uniformization of $w$ follow, with the status of Proposition 3.50.7 in the wild case.

The lesson. Here the monomial form $a = x_2^2u$ came from one blow-up that we found by hand. Lemma 3.50.6 gives such a form for each $a$ when M($F$) holds. Local uniformization of $\nu$ gives only the ring $R$, on which $a$ is not a monomial. For this pair M($F$) is known as a claim (Example 11.9.11), so the step is not open. Problem 11.12.8 asks the same step for a wild pair where only local uniformization is known.

### Exercises

1. In Example 11.12.9, compute $\Gamma_{K'}$ for $a = z_1$ and for $a = u$. Show that $\Gamma_{K'} = \Gamma + \mathbb{Z}w(\theta)$ in both cases, and that $\frac{1}{p}\mathbb{Z} + \mathbb{Z}[1/\ell] = \frac{1}{p}\mathbb{Z}[1/\ell]$. Hint: by Theorem 11.3.6, part 1, $e(K'/K) = p$ and $w(\theta) \notin \Gamma$. For the last claim write $1/(p\ell^j) = x/\ell^j + y/p$ with $xp + y\ell^j = 1$.
2. Let $\ell \ne p$ be primes. Show that $1 \notin p\mathbb{Z}[1/\ell]$, that $\mathbb{Z}[1/\ell]/p\mathbb{Z}[1/\ell] \cong \mathbb{F}_p$, and that $\mathbb{Z} + p\mathbb{Z}[1/\ell] = \mathbb{Z}[1/\ell]$. Show that the rational elements of $p\Gamma$ in Example 11.12.9 are the elements of $p\mathbb{Z}[1/\ell]$, so $1 \notin p\Gamma$. Hint: if $1 = pb/\ell^j$, then $p$ divides $\ell^j$. For the quotient, $\ell$ is invertible modulo $p$.
3. In Example 11.12.10, show that $R[Y]_{(x_1, x_2, x_3, s, Y)}/(Y^p - x_2^2 - x_3^3)$ is not regular, and that $R_1[Z]_{(x_1, x_2, x_3', s, Z)}/(Z^p - x_2u^\alpha)$ is regular with the parameters $(x_1, x_3', Z, s)$. Show that $\theta \in F(z)$. Hint: for a regular local ring $(B, \mathfrak{n})$ and $0 \ne f \in \mathfrak{n}$, the ring $B/(f)$ is regular if and only if $f \notin \mathfrak{n}^2$ [Mat]. For $\theta$, take $\alpha'$ with $\alpha\alpha' \equiv 1 \bmod p$.
4. Show that the proof of Theorem 11.12.2, part 2, uses Lemma 3.50.6 and not Proposition 3.50.7. Find the places where Theorem 11.8.7 and Proposition 11.8.3 use Proposition 3.50.7, and say which of them need the direction "a good ring gives M". Hint: Theorem 11.8.7 turns the good ring of Problem 2.8.19 into M($E$) and back; Proposition 11.8.3 uses Lemma 3.50.10, whose Step 1 and last sentence use Proposition 3.50.7.
5. Let $(K, \nu) \in \mathcal{T}_n$ and $K' = K(a^{1/p})$. Show that $m \le d(K') = d(K) \le m + 1$, and conclude that step (iv) of the proof of Theorem 5.1.1 is the case that occurs for $K'$ if and only if it is the case that occurs for $K$. Hint: Section 11.9, Exercise 3, Lemma 6.1.3 with $s = m$, and Theorem 5.8.6.

### What this section does not prove

- It does not give an outside reading of Theorem 5.1.1. Theorem 11.12.2 and Corollary 11.12.3 have its standing, and the reader must treat them as claims with complete written proofs until Theorem 5.1.1 has such a reading.
- It does not prove part 2 of Corollary 11.8.9 for a wild field. That part rests on Theorem 7.3.12 and on Theorem 3.47.2 in case (a) (Remark 11.12.6).
- It does not prove Target T7 in the wild part of the cell 4, not even for the steps of case R (Problem 11.12.8).
- It does not prove that local uniformization of a pair of the Setting gives the property M.
- It does not use the hypothesis of Target T7. In the tame part of the cell 4 it proves local uniformization above the step directly, so it gives no method that moves local uniformization along a step.
- It does not state its results in Lean. The Lean forms of Theorem 5.1.1 are proved in Lean for each prime $p$ (tamnd/singularity-lean#698) and for $p = 0$ (tamnd/singularity-lean#744).

### Status

- Lemma 11.12.1 is proved in this handbook.
- Theorem 11.12.2 is proved in this handbook from Theorem 5.1.1 and Lemma 3.50.6. It has the standing of Theorem 5.1.1, a result of this project with a complete written proof that no outside expert has read. It replaces Corollary 11.8.9, part 1.
- Corollary 11.12.3 is proved in this handbook from Theorem 11.12.2, with the same standing. It replaces Proposition 11.9.4 and has no hypothesis "Assume Theorem 5.1.1".
- Remark 11.12.4 lists the statements of Chapter 5 used for a value group that is not finitely generated. It is not a theorem.
- Remark 11.12.5 lists the inputs and their standing in the handbook and in Lean. It is not a theorem.
- Remark 11.12.6 explains why part 2 of Corollary 11.8.9 stays a claim. It is not a theorem.
- Proposition 11.12.7 is a result of this project with cited input. Part 1 rests on Lemma 3.50.6 and Lemmas 3.50.2 and 3.50.3. Part 2 adds Proposition 3.50.7, and for a wild field it is a claim.
- Problem 11.12.8 is open.
- Example 11.12.10 uses Corollary 6.10.17, a claim with a written proof.
- Nothing in this section is in Lean. The two Lean forms of Theorem 5.1.1, their fourteen inputs, Target T1 and Lemma 3.45.6 are in Lean, and the two forms are proved for each prime $p$ (tamnd/singularity-lean#698).

### Notes and references

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, in the form of Theorem 4.2.6, through Theorem 5.1.1 in Theorem 11.12.2.
- [Har] R. Hartshorne, Algebraic Geometry. Used: Chapter I, Theorem 4.8A, and Chapter II, Theorem 8.6A, through Lemma 3.55.5 and Theorem 5.1.1. Chapter I, Theorem 1.8A, through Theorem 3.47.2, only in Proposition 11.12.7, part 2.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 26 and Theorems 14.4, 15.1, 17.8, 23.1 and 23.7, through Theorem 5.1.1, and the criterion for a quotient of a regular local ring by one element in Example 11.12.10 and Exercise 3. We recalled the numbers through Chapter 5 and did not check them.
- [Ful93] W. Fulton, Introduction to toric varieties, Annals of Mathematics Studies 131, Princeton University Press, 1993. Used: Section 2.6, through Lemma 3.50.2, in Lemma 3.50.6 and Proposition 11.12.7.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727, arXiv 1003.5678. Used: Theorem 1.1, through Theorem 3.47.2 and Proposition 3.50.7, only in Proposition 11.12.7, part 2. Theorem 5.1.1 does not use it.
- [Nar21] E. Nart, MacLane-Vaquié chains of valuations on a polynomial ring, Pacific J. Math. 311 (2021), 165-195, arXiv 1911.01714. Used through Theorem 3.47.2, only in Proposition 11.12.7, part 2.
- [NN] E. Nart and J. Novacoski, The defect formula, arXiv 2207.11119. Used: Section 7, through Theorem 3.47.2, only in Proposition 11.12.7, part 2.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: facts (a) and (b) of Section 3.45, through Corollary 5.10.4 in Theorem 5.1.1.
- The Lean names of Remark 11.12.5 were checked on the main branch of tamnd/singularity-lean. Remark 5.15.1 maps the items B1 to B14 to the statements of Chapter 5, and Remark 5.17.9 says that each of them has a Lean proof for a prime $p$.
