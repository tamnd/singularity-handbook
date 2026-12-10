---
title: The theorem and the plan
nodes: [SG00000007, SG0000001H, SG0000001J]
sources: [Lip78, CP08, CP09, CP19, KK05, KK09, Cut20, NS14, Tem23, Zar44, Cut09, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The theorem and the plan

This section states Target T0 and the two layers of its proof. It lists the named statements that the proof uses, with the exact place and the status of each one. It states the main theorem of the chapter: Target T0 follows from the list. It proves the converse: each statement of the list follows from Target T0. So the list is not stronger than the problem. The section ends with the plan of the chapter.

### Setting

In this chapter $p$ is a prime number. A *variety* over a field $k$ is a reduced scheme that is separated and of finite type over $k$ (Volume 0, Definition 2.1.4). It need not be irreducible. For a scheme $X$ we write $\operatorname{Reg} X$ for the set of the points $x$ with $\mathcal{O}_{X,x}$ regular. A *resolution* of a variety $X$ is a morphism $\pi \colon Y \to X$ with four properties (Volume 0, Definition 2.1.5): $Y$ is regular; $\pi$ is proper; $\pi$ is an isomorphism over $\operatorname{Reg} X$, that is, $\pi^{-1}(\operatorname{Reg} X) \to \operatorname{Reg} X$ is an isomorphism; and $\pi^{-1}(\operatorname{Reg} X)$ is dense in $Y$. The Lean form is `Singularity.IsResolution`.

For $n \ge 0$, $\mathrm{Res}(p, n)$ is the statement: each variety of dimension at most $n$ over each field of characteristic $p$ has a resolution (Definition 2.5.1). The Lean form is `Singularity.ResolutionInDim p n`. The field need not be perfect.

A *function field* $F/k$ is a finitely generated field extension, and a *valuation* of $F/k$ is a valuation ring $\mathcal{O}_\nu$ of $F$ with $k \subseteq \mathcal{O}_\nu$. We use local uniformization in its affine form (Volume 3, Proposition 4.1.6): $\nu$ has *local uniformization* if for each finite set $Z \subseteq \mathcal{O}_\nu$ there is a finitely generated $k$-algebra $A$ with $\operatorname{Frac} A = F$ and $Z \subseteq A \subseteq \mathcal{O}_\nu$ such that the local ring $A_{\mathfrak{m}_\nu \cap A}$ is regular. For $n \ge 0$, $\mathrm{LU}(p, n)$ is the statement: for each field $k$ of characteristic $p$ and each function field $F/k$ of transcendence degree $n$, each valuation of $F/k$ has local uniformization (Definition 13.1.1). The Lean form is `Singularity.LocalUniformizationInDim p n`.

We use the invariants of Definition 13.1.2: the rank of $\nu$, the rational rank $r = \dim_{\mathbb{Q}} (\Gamma \otimes \mathbb{Q})$ of the value group $\Gamma$, the transcendence degree $d$ of the residue field $\kappa_\nu$ over $k$, and $s = n - r - d$. The *cell* $(r, s)$ is the class of the valuations of rank one with $d = 0$ and rational rank $r$ of function fields of transcendence degree $r + s$ (Definition 13.1.4). The statement $\mathrm{LU}_{\mathrm{cell}}(p, r, s)$ says that each valuation in the cell $(r, s)$ over each field of characteristic $p$ has local uniformization. A valued function field $(F, \nu)$ is in the *complete case* if a subfunction field $F_0$ on which $\nu$ is an Abhyankar valuation is dense in $F$ (Definition 13.8.1).

### Target T0 and the two layers

**Conjecture 14.1.1 (Target T0).** Let $p$ be a prime. Then $\mathrm{Res}(p, 4)$ holds: each variety of dimension at most 4 over each field of characteristic $p$ has a resolution.

Node: SG00000007 · Lean: `Singularity.ResolutionDimFourCharP` (the statement only)

Status: open for each prime $p$. This chapter does not prove it.

The Lean statement `Singularity.ResolutionDimFourCharP` is $\mathrm{Res}(p, 4)$ for each prime $p$ at the same time. Conjecture 2.1.1 asks for a resolution of each variety of dimension 4. The two forms are equivalent, because $\mathrm{Res}(p, 3)$ holds by the theorem of Cossart and Piltant (Theorem 2.1.4) and a variety of dimension at most 4 has dimension 4 or dimension at most 3 (Exercise 1).

**Definition 14.1.2 (the two layers).** Let $p$ be a prime and let $n \ge 0$.

1. *Layer I in dimension $n$* is the statement: $\mathrm{LU}(p, m)$ holds for each $m \le n$.
2. $\mathrm{Patch}(p, n)$ is the statement: if $\mathrm{LU}(p, m)$ holds for each $m \le n$, then $\mathrm{Res}(p, n)$ holds. *Layer II in dimension $n$* is $\mathrm{Patch}(p, n)$.
3. $\mathrm{P}(p)$ is $\mathrm{Patch}(p, 4)$. This is Conjecture 13.11.11 for the prime $p$.

Node: SG0000001H · Lean: `Singularity.LocalUniformizationFour` (the statement only)

Node: SG0000001J · Lean: `Singularity.resolution_of_localUniformization_four` (the statement only)

Lean: `Singularity.LocalUniformizationFour` is $\mathrm{LU}(p, 4)$ for each prime $p$, and `Singularity.resolution_of_localUniformization_four` is $\mathrm{P}(p)$ for each prime $p$. The form $\mathrm{Patch}(p, n)$ for each $n$ is `Singularity.T0Statements.PatchInDim p n`, the statement only (tamnd/singularity-lean#702). `Singularity.T0Statements.resolution_of_localUniformization_four_iff` proves that `Singularity.resolution_of_localUniformization_four` is $\mathrm{Patch}(p, 4)$ for each prime $p$.

Layer I in dimension $n$ is a statement on valuations, one at a time. Layer II is the step from the local statement to one global model. Definition 2.7.1 and Definition 12.1.2 give the same two layers over one field, with a regular modification in place of a resolution in Layer II. Proposition 14.2.5 proves that $\mathrm{Res}(p, n)$ is equivalent to the two layers together. So the split into layers does not make the problem smaller. It names the two halves of the problem.

The forms of the patching statement for one variety, Conjectures 2.3.2 and 2.7.13, imply $\mathrm{P}(p)$, with Theorem 2.1.4 for the varieties of dimension at most 3. Target T8 (Conjecture 12.1.1) is a form for one integral variety, and its conclusion is a regular modification, not a resolution. Proposition 14.2.7 and Remark 14.2.8 compare it with $\mathrm{P}(p)$.

### The list of named statements

The proof of Target T0 in this chapter uses the statements below and no other input. Each statement has a label, its place in the handbook, its status and its Lean name. The statements of the first two groups are theorems: cited theorems of the literature, or results of this project with a written proof. The statements of the third group are open.

The cited theorems are these.

- (C1) The theorem of Lipman: $\mathrm{LU}(p, 2)$ holds (Theorem 13.6.5, from [Lip78] through Lemma 13.6.4). Lean: `Singularity.LocalUniformizationTrdegTwo`, the statement only.
- (C2) The theorem of Cossart and Piltant: $\mathrm{LU}(p, m)$ holds for each $m \le 3$ (Theorem 13.6.6, from [CP08, CP09, CP19]). Lean: `Singularity.localUniformization_three`, the statement only (node SG0000001F). The cases $m = 0$ and $m = 1$ are elementary (Lemma 13.6.1 and Proposition 13.6.2), and they are proved in Lean.
- (C3) The theorem of Knaf and Kuhlmann on Abhyankar valuations: $\mathrm{LU}_{\mathrm{cell}}(p, n, 0)$ holds for each $n \ge 1$ ([KK05, Theorem 1.1] over a perfect field, Corollary 13.7.7; [Cut20, Theorem 1.1] over each field, Theorem 13.7.8). Over an algebraically closed field, Theorem 13.7.5 gives a proof of this project. Lean: `Singularity.localUniformization_abhyankar` (node SG0000001E), proved in every characteristic as `Singularity.localUniformization_abhyankar_holds` (tamnd/singularity-lean#2870). The form over each field, [Cut20], is not proved in Lean. Theorem 13.7.5 is `Singularity.localUniformizationCellAlgClosed_abhyankar_holds`, proved for each prime $p$ with no hypothesis (tamnd/singularity-lean#728).
- (C4) The theorem of Knaf and Kuhlmann on the complete case: over an algebraically closed field, a valuation in the complete case has local uniformization ([KK09, Theorem 1.5], Theorem 13.8.2 and Theorem 13.8.5). Lean: `Singularity.LocalUniformizationCompleteCase p`, the statement only.
- (C5) The reduction to rank one of Novacoski and Spivakovsky [NS14, Theorem 1.1]. It is a variant of (R1). Its Lean statements are `Singularity.RankOneReductionInDim p n`, over all fields of characteristic $p$, and `Singularity.RankOneReductionOverField k n`, over one field $k$. Lean proves the first for each $p$ and $n$ (tamnd/singularity-lean#735). The theorems of the case split over the algebraically closed fields take the second as a named hypothesis. For $n = 4$, `Singularity.T6Proof.rankOneReductionOverField_four` proves the second over each field of characteristic $p$ from (C1), (C2) and the Lean proof of (R1) (box A7, tamnd/singularity-lean#808). So the Lean form of Theorem 14.1.9 has no hypothesis for this step. The handbook proof of the same step is (R1). Temkin gives another form [Tem23, Theorem 2.3.1].

The results of this project are these. Each has a written proof in the handbook. None is in a journal, and no outside expert has read them.

- (R1) Arrow (a), the reduction of rank at least 2: Proposition 13.5.5, which is Proposition 3.43.8.
- (R2) Arrow (b), the change of the ground field: Corollary 13.4.6, which is Lemma 3.43.4. Lean: `Singularity.hasLocalUniformization_of_residueTrdeg_ne_zero`, proved.
- (R3) Target T1: Theorem 4.1.1 (Theorem 13.9.4). Over an algebraically closed field, a valuation of rank one with residue field $k$ and value group $\mathbb{Z}^{n-1}$ in transcendence degree $n$ has local uniformization. Lean milestone tamnd/singularity-lean#509; the part on local uniformization is proved as `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds` (tamnd/singularity-lean#667), and the property M as `Singularity.T1PropertyM.propertyMDefectOneFinitelyGenerated_holds` (tamnd/singularity-lean#712).

The open statements are these. Each is open for each prime $p$.

- (K2) Kernel K2: Conjecture 13.11.2 (Conjecture 2.7.11) for each algebraically closed field of characteristic $p$. It is the part of the cell $(3, 1)$ with a value group that is not finitely generated. Lean: `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated p 3`. Lean proves this statement for each prime $p$ (`Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds`, tamnd/singularity-lean#1094), from the Lean proofs of Targets T2 and T3, and Proposition 14.8.9 shows that it is the paper statement. On paper (K2) stays open by the policy of Theorem 13.9.7, because no outside expert has read the written proofs. Given Theorem 13.9.7, (K2) is equivalent to its wild part (Proposition 14.4.17), and Theorem 14.1.9 takes only the wild part as a hypothesis.
- (K3) Kernel K3: Conjecture 13.11.4 (Conjecture 2.7.12) for each algebraically closed field of characteristic $p$. It is the part of the cells $(2, 2)$ and $(1, 3)$ outside the complete case. Lean: `Singularity.LocalUniformizationNotCompleteCell p r s` for $(r, s) = (2, 2)$ and $(1, 3)$, the statement only.
- (G) The step from algebraically closed fields, $\mathrm{G}(p)$: Conjecture 13.11.7 (Definition 13.10.5). If each valuation of each function field of transcendence degree 4 over each algebraically closed field of characteristic $p$ has local uniformization, then $\mathrm{LU}(p, 4)$ holds. Lean: `Singularity.LocalUniformizationOfAlgClosedFour`, the statement only, for each prime at the same time.
- (P) The patching statement $\mathrm{P}(p)$ of Definition 14.1.2: Conjecture 13.11.11 (Conjecture 2.7.13). Lean: `Singularity.resolution_of_localUniformization_four`, the statement only, for each prime at the same time.

The targets of this volume serve the list as follows. Target T1 is (R3), and it is a theorem. Target T6 (Chapter 13) is the table of the cells: it gives Layer I over an algebraically closed field from (C1) to (C4), (R1) to (R3), (K2) and (K3). The other targets are routes toward the open statements. They are not hypotheses of the main theorem.

| Target | Part | Statement | Serves | Status | Lean milestone |
|---|---|---|---|---|---|
| T1 | 4 | Theorem 4.1.1 | (R3), cell $(3, 1)$, $\Gamma$ finitely generated | result of this project | #509, proved in #667; the property M in #712 |
| T2 | 5 | Theorem 5.1.1 | (K2), the tame part | a claim of this project, no outside reading | #580, proved in Lean for a prime $p$ in #698 and for the characteristic $0$ in #744 |
| T3 | 6, 7 | Theorem 7.1.3 | (K2), the wild part | proved under the hypothesis (UP$_3$); Theorem 7.14.1 proves (UP$_3$) and T3 in this text, a result of this project with no outside reading, so under the policy of Theorem 13.9.7 it does not yet close the row K2; the Lean forms of (UP$_3$) and T3 are proved (tamnd/singularity-lean#1035, tamnd/singularity-lean#1065) | #673 |
| T4 | 8 | Theorem 8.1.2 | (K3), fields in the completion of the first level | result of this project; it names no case of K3 | #676, the form with $t_1 \in F$ proved in #777; the closure form, which contains the completion form, proved in tamnd/singularity-lean#768 and #777 |
| T5 | 9 | Definitions 9.1.4 and 9.1.5 | (K3), the closure of the second level | T5-R proved in cells 1 to 3 of Chapter 9 and open in cell 4; T5-HR open | #678; T5-R in the case of transcendental type, Theorem 9.4.6, box C1 (#819) and Corollaries P' and P'' (#823) proved; boxes G1 to G7 proved (#886, #865, #898, #921); T5-R follows from SLE (box G8) alone (#823), and SLE is open |
| T6 | 13 | Theorem 13.1.7 | Layer I over an algebraically closed field, from (K2) and (K3) | result of this project with cited input | #687 |
| T7 | 11 | Theorem 11.9.3 | (K2) and (K3), one step of degree $p$ | open for $n = 4$; as hard as (K2) and (K3) | #685 |
| T8 | 12 | Conjecture 12.1.1 | (P), one integral variety | open | #686 |
| T9 | 10 | Theorem 10.1.1 | (K3), a step of transcendental type | result of this project | #677, proved in #717 |

The Lean milestones are in the repository tamnd/singularity-lean. Section 14.4 gives the place of each target inside the cells. No target of the table proves one of the four open statements.

### The main theorem

**Theorem 14.1.3 (Target T0 from the list).** Let $p$ be a prime. Assume (K2) and (K3) for each algebraically closed field of characteristic $p$, and assume $\mathrm{G}(p)$ and $\mathrm{P}(p)$. Then $\mathrm{Res}(p, 4)$ holds: each variety of dimension at most 4 over each field of characteristic $p$ has a resolution.

Status: a result of this project with cited input. The cited input is (C1) to (C4). The results of this project that it uses are (R1), (R2) and (R3). They have written proofs, they are not in a journal, and no outside expert has read them. The four hypotheses are open for each prime $p$. So the theorem does not prove $\mathrm{Res}(p, 4)$ for any prime $p$.

Lean: `Singularity.T0Assembly.resolutionDimFourCharP_of_kernels`, for all primes at the same time. It is proved (tamnd/singularity-lean#702), with the structure `Singularity.T0Statements.T0KernelsFour` as its only hypothesis. The fields of this structure do not follow the list term by term. They are (C1), (C2), the reduction to rank one in transcendence degree 4, the four cells of dimension 4 over each field of characteristic $p$, and (P). So each field of a cell contains the cited part of the cell, its kernel and the step G for that cell. `Singularity.T0Statements.t0KernelsFour_iff` proves that the structure is equivalent to (C1), (C2), $\mathrm{LU}(p, 4)$ for each prime $p$, and (P). The Lean form of Theorem 14.1.9 has one field for each open statement. Also on main, Step 2 of the proof below is `Singularity.localUniformizationAlgClosedFour_of_cellTable_of_arrows`, and Steps 2 and 3 together are `Singularity.localUniformizationFour_of_cellTable_of_arrows`. Both are proved, with (K2), (K3), (G) and the reduction to rank one as named hypotheses. The forms `Singularity.T3KernelTwo.localUniformizationAlgClosedFour_of_kernelThree` and `Singularity.T3KernelTwo.localUniformizationFour_of_kernelThree` have no hypothesis for (K2), because Lean proves it (tamnd/singularity-lean#1094).

*Proof.* Step 1. By (C1) and (C2), $\mathrm{LU}(p, m)$ holds for each $m \le 3$ (Proposition 14.3.5).

Step 2. Let $k$ be an algebraically closed field of characteristic $p$. By (K2) and (K3) for $k$ and Theorem 14.4.8, each valuation of each function field of transcendence degree 4 over $k$ has local uniformization. The proof of Theorem 14.4.8 uses Step 1, (R1), (R2), (C3), (R3) and (C4).

Step 3. Step 2 holds for each algebraically closed field $k$ of characteristic $p$. This is the premise of $\mathrm{G}(p)$. So $\mathrm{G}(p)$ gives $\mathrm{LU}(p, 4)$.

Step 4. Steps 1 and 3 give $\mathrm{LU}(p, m)$ for each $m \le 4$. This is the premise of $\mathrm{P}(p)$. So $\mathrm{P}(p)$ gives $\mathrm{Res}(p, 4)$. $\square$

The proof is short, because the hard parts are in the hypotheses and in the cited statements. Sections 14.2 to 14.4 prove the steps between them in full. Section 14.6 collects the proof with all its references, and it derives the consequences. If the hypotheses hold for each prime $p$, then Theorem 14.1.3 gives Conjecture 14.1.1 for each prime $p$, which is `Singularity.ResolutionDimFourCharP`.

**Proposition 14.1.4 (the list is not stronger than Target T0).** Let $p$ be a prime, and assume $\mathrm{Res}(p, 4)$. Then (K2) and (K3) hold for each algebraically closed field of characteristic $p$, and $\mathrm{G}(p)$ and $\mathrm{P}(p)$ hold.

Status: elementary, given Proposition 14.2.4. We do not claim it as new.

Lean: `Singularity.T0Statements.T0KernelsFour.of_layers`, proved (tamnd/singularity-lean#702). It derives the structure `Singularity.T0Statements.T0KernelsFour` from (C1), (C2), `Singularity.LocalUniformizationFour` and `Singularity.resolution_of_localUniformization_four`. The form of the structure in Lean is not the list term by term (see the Lean line of Theorem 14.1.3). The step from $\mathrm{Res}(p, 4)$ to $\mathrm{LU}(p, 4)$, Proposition 14.2.4, is not in Lean, so the Lean form starts from $\mathrm{LU}(p, 4)$.

*Proof.* By Proposition 14.2.4, $\mathrm{Res}(p, 4)$ gives $\mathrm{LU}(p, m)$ for each $m \le 4$. The conclusions of (K2) and (K3) for an algebraically closed field $k$ of characteristic $p$ say that certain valuations of function fields of transcendence degree 4 over $k$ have local uniformization. These are cases of $\mathrm{LU}(p, 4)$. So (K2) and (K3) hold. The statement $\mathrm{G}(p)$ is an implication with the conclusion $\mathrm{LU}(p, 4)$, and this conclusion is true. So $\mathrm{G}(p)$ holds. The statement $\mathrm{P}(p)$ is an implication with the conclusion $\mathrm{Res}(p, 4)$, and this conclusion is true by hypothesis. So $\mathrm{P}(p)$ holds. $\square$

So, given the inputs (C1) to (C4) and (R1) to (R3), $\mathrm{Res}(p, 4)$ holds if and only if the four open statements hold. The proof of the second direction has no content beyond Proposition 14.2.4. It shows only that a proof of $\mathrm{Res}(p, 4)$ along Theorem 14.1.3 must prove the four statements, or replace one of them by a stronger input.

**Remark 14.1.5 (what Theorem 14.1.3 does not claim).**

1. Theorem 14.1.3 does not prove Target T0 for any prime $p$. Its four hypotheses are open for each prime $p$ (Section 13.11 and Remark 13.11.12).
2. The theorem is a step of bookkeeping. It proves two things: the list is complete, that is, no other input is needed; and the list is not stronger than the problem (Proposition 14.1.4).
3. The results (R1), (R2) and (R3) are results of this project. If one of them fails, the list must grow. For (R1) the step can be taken from [NS14, Theorem 1.1] instead, after a check that its hypotheses match. For (R3) we know no other source, and the finitely generated part of the cell $(3, 1)$ would join kernel K2.
4. Targets T2 to T5, T7, T8 and T9 do not appear as hypotheses. A proof of one of them proves no open statement of the list by itself, unless the table above says so.

**Remark 14.1.6 (the names K1 to K4).** The kernels K2 and K3 of this chapter are those of Section 2.7. They are statements of Layer I. Chapter 12 uses the names K1, K2, K3 and K4 for four statements of Layer II: weak principalization in dimension 4 (Conjecture 12.8.4), the condition (A$^{\rm w}$) (Conjecture 12.8.19), the fundamental theorem $\mathrm{Fund}_4$ (Conjecture 12.8.24), and the change of the ground field (Conjecture 12.8.26). They are parts of the route of Chapter 12 toward $\mathrm{P}(p)$. A proof of a kernel of one kind says nothing about the kernel of the same name of the other kind (Example 13.11.15). In this chapter, K2 and K3 always mean the kernels of Section 2.7, and we name the kernels of Chapter 12 by their conjecture numbers.

### The plan of the chapter

1. Section 14.1 states Target T0, the two layers, the list and the main theorem.
2. Section 14.2 proves the reductions from varieties to local uniformization and patching.
3. Section 14.3 proves local uniformization in each dimension $m \le n$ from the cells, by strong induction on $m$.
4. Section 14.4 treats the four cells of dimension 4 and the targets inside them.
5. Section 14.5 treats the ground field and the step $\mathrm{G}(p)$ (Remark 3.43.13).
6. Section 14.6 gives the proof of Theorem 14.1.3 with all references, and its consequences: the regular alterations in dimension 4 and the core problem P1 (Conjecture 1.5.1).
7. Section 14.7 treats dimension $n \ge 5$.
8. Section 14.8 gives the ledger of the open statements.

### Examples

**Example 14.1.7 (the two layers for curves).** Let $n = 1$. Layer I is $\mathrm{LU}(p, 0)$ and $\mathrm{LU}(p, 1)$, which hold by Lemma 13.6.1 and Proposition 13.6.2. Layer II is $\mathrm{Patch}(p, 1)$. It holds because its conclusion $\mathrm{Res}(p, 1)$ holds (Corollary 1.6.2): the normalization of an integral curve is a resolution (Theorem 1.6.1). For example, let $X$ be the curve $y^2 = x^2(x + 1)$ over a field $k$ of characteristic $p \ne 2$. Its normalization is $\mathbb{A}^1_k \to X$, $t \mapsto (t^2 - 1, t(t^2 - 1))$. Here $\operatorname{Reg} X$ is $X$ without the origin, and the map is an isomorphism over it. So in dimension 1 both layers are theorems, and the patching is the normalization.

Status: elementary.

**Example 14.1.8 (four valuations and their places in the list).** Let $k$ be an algebraically closed field of characteristic $p$, and let $F = k(x_1, x_2, x_3, x_4)$.

1. Let $\nu$ be the order of vanishing along $x_1 = 0$. Then $\nu$ has rank one, $\kappa_\nu = k(x_2, x_3, x_4)$ and $d = 3$. Arrow (b), (R2), reduces it to transcendence degree 1, and (C2) ends the proof.
2. Let $\alpha = 2^{1/4}$, and let $\nu$ be the monomial valuation with the weights $1, \alpha, \alpha^2, \alpha^3$. These four numbers are linearly independent over $\mathbb{Q}$ (Lemma 14.4.10). So $\nu$ is in the cell $(4, 0)$, and (C3) applies.
3. Let $\nu$ be the monomial valuation with values in $\mathbb{Z}^4$ with the lexicographic order and $\nu(x_i) = e_i$. Then $\nu$ has rank 4, and arrow (a), (R1), reduces it to lower transcendence degree.
4. The valuation of Example 13.9.11 lies in the cell $(3, 1)$, and its value group is not finitely generated. It is a case of kernel K2, which is open.

Status: elementary, given Lemma 14.4.10 for part 2.

### The sharp form of the main theorem

Theorem 14.1.3 takes all of (K2) as a hypothesis. Given Theorem 13.9.7, the tame part of (K2) is not needed as a hypothesis. The *wild part of (K2)* for an algebraically closed field $k$ of characteristic $p$ is this statement: each valuation in the cell $(3, 1)$ of a function field over $k$, with a value group $\Gamma$ that is not finitely generated and with $e(\Gamma) \le 2$, has local uniformization (Lemma 13.9.3, part 3). It is the part of T3($3$) of Definition 7.1.2 on local uniformization.

**Theorem 14.1.9 (Target T0 from the sharp list).** Let $p$ be a prime. Assume the wild part of (K2) and (K3) for each algebraically closed field of characteristic $p$, and assume $\mathrm{G}(p)$ and $\mathrm{P}(p)$. Then $\mathrm{Res}(p, 4)$ holds.

Status: a result of this project with cited input. The input is that of Theorem 14.1.3, together with Theorem 13.9.7. Theorem 13.9.7 is a claim of this project that no outside expert has read, and it is proved in Lean (tamnd/singularity-lean#698). The hypotheses (K3), $\mathrm{G}(p)$ and $\mathrm{P}(p)$ are open for each prime $p$. By Corollary 7.1.5, the wild part of (K2) is equivalent to (UP$_3$). Theorem 7.14.1 proves both in this text, as a result of this project that no outside expert has read. So, under the policy of Theorem 13.9.7, they do not yet close the row K2, and the theorem keeps the wild part of (K2) as a hypothesis. The Lean forms of (UP$_3$) and of Target T3 are proved in Lean (tamnd/singularity-lean#1035, tamnd/singularity-lean#1065), and Corollary 7.1.5 is in Lean only in one direction. So the theorem does not prove $\mathrm{Res}(p, 4)$ for any prime $p$. Given Theorem 13.9.7, its hypotheses are equivalent to those of Theorem 14.1.3 (Proposition 14.4.17).

Lean: `Singularity.T0GroundField.resolutionDimFourCharP_of_sharpKernels`, for all primes at the same time. It is proved (tamnd/singularity-lean#702), with the structure `Singularity.T0GroundField.T0KernelsFourSharp` as its only hypothesis. The structure has seven fields: `twoDim` and `threeDim` are (C1) and (C2), cited; `k2` is the wild part of (K2), `Singularity.LocalUniformizationWildCorankOne p 3`; `cell22` and `cell13` are the cells $(2, 2)$ and $(1, 3)$ over the algebraically closed fields, that is (C4) and (K3) together; `ground` is $\mathrm{G}(p)$, `Singularity.LocalUniformizationOfAlgClosedFour`; and `patch` is $\mathrm{P}(p)$. The fields `cell22`, `cell13`, `ground` and `patch` are open. Lean proves the field `k2` (`Singularity.T3Main.localUniformizationWildCorankOne_holds`, tamnd/singularity-lean#1065). `Singularity.T3KernelTwo.t0KernelsFourSharp_of_kernels` puts this proof into the structure, so the other six fields give the structure. `Singularity.T3KernelTwo.resolutionDimFourCharP_of_kernels` gives `Singularity.ResolutionDimFourCharP` from (C1), (C2), the cells $(2, 2)$ and $(1, 3)$, $\mathrm{G}(p)$ and $\mathrm{P}(p)$ (tamnd/singularity-lean#1094). These hypotheses include open statements, so this theorem does not prove Target T0. There is no field for (C3), (C5), (R1), (R3) or the tame part of (K2), because Lean proves them (Theorem 13.7.5, `Singularity.T6Proof.rankOneReductionOverField_four`, Target T1 and Theorem 13.9.7). There is a field for (C4), because Lean has no proof of it. `Singularity.T0GroundField.t0KernelsFourSharp_iff` proves that the structure is equivalent to `Singularity.T0Statements.T0KernelsFour`.

*Proof.* Let $k$ be an algebraically closed field of characteristic $p$. By Proposition 14.4.17, the wild part of (K2) for $k$ gives (K2) for $k$. So the hypotheses of Theorem 14.1.3 hold, and Theorem 14.1.3 gives $\mathrm{Res}(p, 4)$. $\square$

The proof of Proposition 14.4.17 uses Theorem 13.9.7 for the tame part. In the steps of the proof of Theorem 14.1.3, only Step 2 changes: Theorem 14.4.16 replaces Theorem 14.4.8. Section 14.8 records the state of each hypothesis in Lean.

### Exercises

1. Show that $\mathrm{Res}(p, 4)$ holds if and only if each variety of dimension 4 over each field of characteristic $p$ has a resolution. Hint: a variety of dimension at most 4 has dimension 4 or dimension at most 3, and Theorem 2.1.4 gives $\mathrm{Res}(p, 3)$.
2. Show that Theorem 14.1.3 stays true if $\mathrm{P}(p)$ is replaced by this statement: if $\mathrm{LU}(p, m)$ holds for each $m \le 4$, then each integral variety of dimension 4 over each field of characteristic $p$ has a resolution. Hint: use Proposition 14.2.2 and Theorem 2.1.4.
3. Show that (K2), (K3) and $\mathrm{G}(p)$ together are equivalent to $\mathrm{LU}(p, 4)$, given (C1) to (C4) and (R1) to (R3). Compare with Proposition 13.11.1.
4. Show that $\mathrm{Patch}(p, n)$ holds if $\mathrm{LU}(p, m)$ fails for some $m \le n$. Show with Proposition 14.2.4 that $\mathrm{Res}(p, n)$ then fails. So a proof of $\mathrm{Res}(p, n)$ needs Layer I in any case.
5. Find the rank, $r$, $d$ and $s$ of the valuations in parts 1 and 3 of Example 14.1.8. Hint: for part 3 the convex subgroups of $\mathbb{Z}^4$ with the lexicographic order form a chain of length 4.

### What this section does not prove

- It does not prove Target T0 for any prime $p$. Theorem 14.1.3 and Theorem 14.1.9 each assume four open statements.
- It does not prove any of the open statements (K2), (K3), $\mathrm{G}(p)$ and $\mathrm{P}(p)$, or any new case of them.
- It does not prove the cited theorems (C1) to (C5), and it does not prove (R1) to (R3) again. Chapters 4 and 13 contain their proofs, or the references.
- It does not decide whether Target T8 gives $\mathrm{P}(p)$. Proposition 14.2.7 and Remark 14.2.8 state what we know.

### Status

- Conjecture 14.1.1 is open for each prime $p$.
- Definition 14.1.2 restates Definitions 2.5.1, 2.7.1 and 13.1.1 and Conjecture 13.11.11.
- Theorem 14.1.3 is a result of this project with cited input. It is not in a journal, and an outside expert has not read it. It is proved in Lean with named hypotheses (tamnd/singularity-lean#702).
- Proposition 14.1.4 is elementary, given Proposition 14.2.4. It is proved in Lean.
- Theorem 14.1.9 is a result of this project with cited input, given Theorem 13.9.7. It is proved in Lean with named hypotheses. Its four hypotheses are open, so it does not prove $\mathrm{Res}(p, 4)$.
- Remarks 14.1.5 and 14.1.6 and Examples 14.1.7 and 14.1.8 add no claim beyond the cited results.

### Notes and references

- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978). Used: (C1), through Theorem 13.6.5.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Used: (C2), with [CP09].
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Used: (C2).
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019). Used: (C2) over each field, through Lemma 3.43.3.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS 38 (2005). Used: Theorem 1.1, for (C3).
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022). Used: Theorem 1.1, for (C3) over each field.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: Theorem 1.5, for (C4).
- [NS14] J. Novacoski and M. Spivakovsky, Reduction of local uniformization to the rank one case, arXiv 1204.4751. Cited for (C5), Theorem 1.1.
- [Tem23] M. Temkin, the reduction of local uniformization to height one, arXiv 2301.09160. Cited for another form of (C5), Theorem 2.3.1.
- [Zar44] O. Zariski, Reduction of the singularities of algebraic three dimensional varieties, Ann. of Math. 45 (1944). Cited for the patching in dimension 3 in characteristic 0.
- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009). Cited for the patching of threefolds, Theorem 9.1.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013). Cited in Remark 13.11.12 for the open step from local uniformization to resolution in higher dimension.
