---
title: "The ledger"
nodes: [SG00000007, SG00000006, SG0000001J, SG0000001H]
sources: [Lip78, CP08, CP09, CP19, KK05, KK09, Cut20, NS14, Tem23]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The ledger

This section collects in one table every statement that the proof of Target T0 in this chapter uses or names. For each statement the table gives its place in the handbook, its source, its state on paper, its state in Lean with the declaration and the issue, and the target of this volume to which it belongs. Proposition 14.8.2 proves that the table is complete for the proof of Theorem 14.6.2: each input of that proof is a row. Proposition 14.8.3 writes the same proof as a composite of declarations on main of tamnd/singularity-lean, with the open statements as hypotheses. The subsection on the Lean form describes the Lean form on main, with the sharp form of Theorem 14.1.9. Proposition 14.8.9 checks that the Lean statements of the assembly are the paper statements. The table records four open statements in dimension 4, and Target T0 stays open for each prime $p$.

### The table

**Definition 14.8.1 (the ledger).** The *ledger* of Target T0 is Table 14.8.1 below. Its columns are these.

1. *Name*: the label of Section 14.1, or the label of the definition in this chapter.
2. *Statement*: the statement in short form, with its number in the handbook.
3. *Source*: the paper, or the part of this volume, that proves it.
4. *State on paper*: one of *elementary*, *cited* (a theorem of the literature), *result of this project* (a written proof in the handbook that no outside expert has read), *claim* (a written proof with a gap or with no outside reading, as stated in its section), *definition*, or *open*.
5. *State in Lean*: the declaration on main of tamnd/singularity-lean, with one of *proved*, *statement only* (a definition of a proposition, not proved), *named hypothesis* (it enters a proved theorem as a hypothesis), *planned* (not on main), or *not in Lean*. An issue number `#N` is an issue of tamnd/singularity-lean. For the targets T3, T7 and T8 the column gives the milestone only, and the milestone records the Lean state. For Target T5 it gives the milestone and the parts that are proved.
6. *Target*: the target of this volume to which the row belongs, or which open row it serves. The rows of the assembly itself have the target T0.

Status: a definition.

Lean: the table is not in Lean.

Table 14.8.1. The ledger of Target T0.

| Name | Statement | Source | State on paper | State in Lean (declaration and issue) | Target |
|---|---|---|---|---|---|
| T0 | $\mathrm{Res}(p, 4)$, Conjecture 14.1.1 | Conjecture 2.1.1 | open for each prime $p$ | `Singularity.ResolutionDimFourCharP`, statement only (SG00000007) | T0 |
| $\mathrm{Res}(p, n)$ | resolution in dimension $n$, Definition 2.5.1 | Section 2.5 | holds for $n \le 3$ (Theorem 2.1.4); open for $n \ge 4$ | `Singularity.ResolutionInDim p n`, statement only (SG00000006) | T0 |
| E | $\mathrm{LU}(p, 0)$ and $\mathrm{LU}(p, 1)$, Lemma 13.6.1 and Proposition 13.6.2 | this volume | elementary | `Singularity.localUniformizationInDim_zero`, `Singularity.localUniformizationInDim_one`, proved | T6 |
| C1 | $\mathrm{LU}(p, 2)$, Theorem 13.6.5 | [Lip78] | cited | `Singularity.LocalUniformizationTrdegTwo`, statement only; field `two` of `Singularity.T6CellTableFour` | T6 |
| C2 | $\mathrm{LU}(p, m)$ for $m \le 3$, Theorem 13.6.6 | [CP08, CP09, CP19] | cited | `Singularity.localUniformization_three`, statement only (SG0000001F); field `three` | T6 |
| C3 | $\mathrm{LU}_{\mathrm{cell}}(p, n, 0)$, Theorem 13.7.8 | [KK05, Theorem 1.1], [Cut20, Theorem 1.1] | cited | `Singularity.localUniformization_abhyankar` (SG0000001E) and `Singularity.LocalUniformizationAbhyankarInseparable`, statements only. Over the algebraically closed fields, Theorem 13.7.5: `Singularity.localUniformizationCellAlgClosed_abhyankar_holds`, proved with no hypothesis; #728. Over a perfect field: `Singularity.hasLocalUniformization_of_cell_of_perfectField`, proved from [KK05]; #738 | T6 |
| C4 | the complete case over an algebraically closed field, Theorem 13.8.2 | [KK09, Theorem 1.5] | cited | `Singularity.LocalUniformizationCompleteCase p`, statement only; field `complete` | T6 |
| C5 | the reduction to rank one | [NS14, Theorem 1.1], [Tem23, Theorem 2.3.1] | cited; the handbook proof of the step is (R1) | `Singularity.RankOneReductionInDim p n`, proved (`Singularity.T6RankReduction.rankOneReductionInDim_holds`, #735); `Singularity.RankOneReductionOverField k n`, a named hypothesis of the case split; for $n = 4$ proved from C1, C2 and R1 (`Singularity.T6Proof.rankOneReductionOverField_four`, #808) | T6 |
| R1 | arrow (a), Proposition 13.5.5 (Proposition 3.43.8) | this volume | result of this project | `Singularity.T6RankReduction.hasLocalUniformization_of_two_le_ringKrullDim`, proved (#735); the case split on main uses (C5) in its place. Over one field: `Singularity.T6Proof.rankOneReductionOverField_of_lt`, proved; #808 | T6 |
| R2 | arrow (b), Corollary 13.4.6 (Lemma 3.43.4) | this volume | result of this project | `Singularity.hasLocalUniformization_of_residueTrdeg_ne_zero`, proved | T6 |
| R3 | the finitely generated part of the cell $(n - 1, 1)$, Theorem 4.1.1 and Theorem 14.4.2 | Part 4 | result of this project | `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds p r`, proved; #509, #667. The property M: `Singularity.T1PropertyM.propertyMDefectOneFinitelyGenerated_holds p r`, proved; #712. For $r = 3$: `Singularity.T6DefectOneCell.hasLocalUniformization_defectOne_of_finite`, proved; #810 | T1 |
| K2 | the cell $(3, 1)$ with $\Gamma$ not finitely generated, Conjecture 14.4.3 (Conjecture 13.11.2) | Section 2.7 | open for each prime $p$ in the sense of the policy of Theorem 13.9.7; Theorems 13.9.7 and 7.14.1 give written proofs of its two parts, with no outside reading | `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated p 3`, proved for each prime $p$ by `Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds` (tamnd/singularity-lean#1094), from the Lean proofs of T2 and T3; field `k2` of `Singularity.T6CellTableFour`; #687. The cells $(r, 1)$ and $(3, 1)$: `Singularity.T3KernelTwo.localUniformizationCellAlgClosed_defectOne_holds` and `Singularity.T3KernelTwo.localUniformizationCellAlgClosed_three_one_holds`, proved (tamnd/singularity-lean#1094). Equivalent to K2$^{\mathrm{w}}$ (Proposition 14.4.17): `Singularity.T0DefectOne.localUniformizationDefectOneNotFinitelyGenerated_iff_wild`, proved; #702. From T3 alone: `Singularity.T6DefectOneCell.localUniformizationDefectOneNotFinitelyGenerated_of_wild`, proved; #810. The Lean statement is the paper statement (Proposition 14.8.9) | T0; served by T2, T3, T7 |
| K2$^{\mathrm{w}}$ | the wild part of K2: the cell $(3, 1)$ with $\Gamma$ not finitely generated and $e(\Gamma) \le 2$, Lemma 13.9.3, part 3 | Section 13.9 | open for each prime $p$ in the sense of the policy of Theorem 13.9.7; equivalent to (UP$_3$) by Corollary 7.1.5, a claim; proved in this text by Theorem 7.14.1, a result of this project with no outside reading | `Singularity.LocalUniformizationWildCorankOne p 3`, proved by `Singularity.T3Main.localUniformizationWildCorankOne_holds`, tamnd/singularity-lean#1065; field `k2` of `Singularity.T0GroundField.T0KernelsFourSharp`; #673, #702. The Lean statement is the paper statement (Proposition 14.8.9) | T0; served by T3 |
| K3 | the cells $(2, 2)$ and $(1, 3)$ outside the complete case, Conjecture 14.4.6 (Conjecture 13.11.4) | Section 2.7 | open for each prime $p$ | `Singularity.LocalUniformizationNotCompleteCell p r s`, statement only; field `k3`; #687 | T0; served by T4, T5, T7, T9 |
| $\mathcal{D}_3$ | the pairs one step over dimension three, Definition 14.9.3; they have local uniformization (Lemma 14.9.4) | Section 14.9 | result of this project, with the cited input [CP19, Theorem 1.1] and [CJS20, Corollary 0.4] through Theorem 3.48.7 | `Singularity.T0KernelThreeStep.IsOneStepOverDimThree`; Lemma 14.9.4, parts 1 and 2: `Singularity.T0KernelThreeStep.hasPropertyM_and_hasLocalUniformization` and `Singularity.T0KernelThreeStep.isImmediateWithin_univ`, proved with M($E$) as a hypothesis; part 3: `Singularity.T0KernelThreeStep.localUniformizationNotCompleteCellOneStep_of_propertyM`, proved with Theorem 3.48.7 as a named hypothesis; tamnd/singularity-lean#1106 | T0; serves (K3) |
| K3.a | the pairs of part 1 of $\mathcal{K}_3(k)$ that are not in $\mathcal{D}_3$, Definition 14.9.8 | Section 14.9 | open for each prime $p$; Example 14.9.20 is a test pair | not in Lean | T0; part of (K3) by Theorem 14.9.9 |
| K3.b | the pairs of part 2 of $\mathcal{K}_3(k)$ that are not in $\mathcal{D}_3$, Definition 14.9.8 | Section 14.9 | open for each prime $p$; Example 14.9.22 is a test pair | not in Lean | T0; part of (K3) by Theorem 14.9.9 |
| K3.c | the pairs of part 3 of $\mathcal{K}_3(k)$ in neither $\mathcal{D}_3$ nor $\mathcal{T}_5$, Definition 14.9.8 | Section 14.9 | open for each prime $p$; no pair of part 3 is known | not in Lean | T0; part of (K3) by Theorem 14.9.9 |
| K3.$x^{\mathrm{w}}$ | for $x \in \{\mathrm{a}, \mathrm{b}, \mathrm{c}\}$, the pairs of K3.$x$ with a step with the full group, Definition 14.14.17 | Section 14.14 | open for each prime $p$ | not in Lean | T0; with K3.$x^{\mathrm{nf}}$ it is K3.$x$ (Proposition 14.14.18) |
| K3.$x^{\mathrm{nf}}$ | for $x \in \{\mathrm{a}, \mathrm{b}, \mathrm{c}\}$, the pairs of part 1, 2 or 3 with no step with the full group, Definition 14.14.17 | Section 14.14 | open for each prime $p$ | not in Lean | T0; with K3.$x^{\mathrm{w}}$ it is K3.$x$ (Proposition 14.14.18) |
| HD | statement 2 of Remark 14.14.16: for $F \subseteq F' \subseteq h(F)$ with $F'/F$ finite, local uniformization on $F'$ gives local uniformization on $F$; HD($F'/F$) of Definition 14.15.8 | Sections 14.14 and 14.15 | open; equivalent to a descent form on models (Proposition 14.15.5); follows from (Iso) and local uniformization on $F'$ (Corollary 14.15.9) | not in Lean | T0; with statement 1 of Remark 14.14.16 it gives local uniformization for the test pairs of K3.a and K3.b |
| (Iso) | Iso($F'/F$) of Definition 14.15.8: for each adapted model, an ideal of the integral closure in $F'$ that meets no other prime over the center and has a blow-up regular at the center of $\nu'$ | Section 14.15 | open | not in Lean | T0; with local uniformization on $F'$ it gives HD($F'/F$) (Corollary 14.15.9) |
| G | $\mathrm{G}(p) = \mathrm{G}_4(p)$, Definition 14.5.2 (Conjecture 13.11.7) | Remark 3.43.13 | open for each prime $p$ | `Singularity.LocalUniformizationOfAlgClosedFour`, statement only | T0 |
| $\mathrm{G}^{\mathrm{perf} \to \mathrm{all}}_4$ | the second layer of G, Definition 14.5.2 | Section 14.5 | open | `Singularity.LocalUniformizationOfPerfectFour`, statement only | T0 |
| $\mathrm{G}^{\mathrm{ac} \to \mathrm{perf}}_4$ | the first layer of G, Definition 14.5.2 | Section 14.5 | open | not in Lean | T0 |
| $\mathrm{D}^{\mathrm{c}}_4$ | descent along a finite extension of the constants, Definition 14.5.13; it implies G (Proposition 14.5.14) | Section 14.5 | open | not in Lean | T0 |
| $\mathrm{D}^{\mathrm{ins}}_4$ | descent along an inseparable step $k' = k(\alpha)$, Definition 14.10.2, part 1; it implies $\mathrm{G}^{\mathrm{perf} \to \mathrm{all}}_4$ (Theorem 14.10.3) | Section 14.10 | open; the reduced form $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4$ is the monogenic part and the other part (Theorem 14.12.13) | not in Lean | T0; serves (G) |
| (Mono) | a uniformizing model over $k'$ that contains $\beta$ and is stable under $E_\beta$, for the monogenic steps | Section 14.12 | open for each prime $p$; equivalent to $\mathrm{D}^{\mathrm{ins},\mathrm{mono}}_4(p)$ (Theorem 14.12.8, part 3) | not in Lean | T0; serves (G) |
| (Sing) | a uniformizing model over $k'$ with a principal foliation ideal at the center, for the other steps | Section 14.12 | open for each prime $p$; it implies $\mathrm{D}^{\mathrm{ins},\mathrm{sing}}_4(p)$ (Theorem 14.12.13, part 3); the converse is not known | not in Lean | T0; serves (G) |
| $\mathrm{D}^{\mathrm{Gal}}_4$ | descent along a finite Galois extension of a perfect field, Definition 14.10.2, part 2; it implies $\mathrm{G}^{\mathrm{ac} \to \mathrm{perf}}_4$ (Theorem 14.10.3) | Section 14.10 | open; the reduced form is the inert part and the split part (Proposition 14.13.10) | not in Lean | T0; serves (G) |
| $\mathrm{IEU}(p)$ | isolated equivariant local uniformization, Definition 14.13.15 (Question 14.13.17); with $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ it gives $\mathrm{LU}^{\mathrm{perf}}(p, 4)$ (Proposition 14.13.16) | Section 14.13 | open for each prime $p$ | not in Lean | T0; serves (G) |
| Cor 14.10.20 | $\mathrm{G}(p)$ holds if and only if $\mathrm{LU}^{\mathrm{ac}}(p, 4)$ implies $\mathrm{D}^{\mathrm{ins},\mathrm{red}}_4(p)$ and $\mathrm{D}^{\mathrm{Gal},\mathrm{red}}_4(p)$ | Section 14.10 | a consequence of Theorem 14.10.3 and Proposition 13.11.8, with the status of Proposition 13.11.8 | not in Lean | T0; serves (G) |
| P | $\mathrm{P}(p) = \mathrm{Patch}(p, 4)$, Definition 14.1.2 (Conjecture 13.11.11) | Section 2.7 | open for each prime $p$ | `Singularity.resolution_of_localUniformization_four`, statement only (SG0000001J); `Singularity.resolution_of_localUniformization_four_iff`, proved | T0; served by T8 |
| $\mathrm{P}^{\mathrm{ac}}$ | patching over algebraically closed fields, Definition 14.6.9 | Section 14.6 | open | not in Lean; the nearest statement is `Singularity.PatchingAlgClosedFour` | T0 |
| $\mathrm{K2}_m$ | the cell $(m - 1, 1)$ with $\Gamma$ not finitely generated, Definition 14.7.1 | Section 14.7 | open for $m \ge 4$ in the sense of the policy of Theorem 13.9.7; Theorems 5.1.1 and 7.14.1 give written proofs of its two parts, with no outside reading | `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated p (m - 1)`, proved for each prime $p$ and each $m$ by `Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds` (tamnd/singularity-lean#1094) | T0 |
| $\mathrm{K3}_m$ | the cells $(r, m - r)$ with $1 \le r \le m - 2$ outside the complete case, Definition 14.7.1 | Section 14.7 | open for $m \ge 4$ | `Singularity.LocalUniformizationNotCompleteCell p r (m - r)`, statement only | T0 |
| $\mathrm{G}_m$ | the step from algebraically closed fields in dimension $m$, Definition 14.5.2 | Section 14.5 | holds for $m \le 3$; open for $m \ge 4$ | not in Lean for $m \ne 4$ | T0 |
| $\mathrm{Patch}(p, n)$ | patching in dimension $n$, Definition 14.1.2 | Section 14.1 | open for $n \ge 4$ | `Singularity.T0Statements.PatchInDim p n`, statement only; #702 | T0 |
| Thm 14.6.2 | (K2), (K3), (G) and (P) give $\mathrm{Res}(p, 4)$ | Section 14.6 | result of this project with cited input | `Singularity.T0Assembly.resolutionDimFourCharP_of_kernels`, proved with `Singularity.T0Statements.T0KernelsFour` as named hypothesis; #702. Steps 1 to 3: `Singularity.localUniformizationFour_of_cellTable_of_arrows`, proved with named hypotheses, and `Singularity.T6Proof.localUniformizationFour_of_cellTable`, proved with `Singularity.T6CellTableFour` and the ground field statement; #808. `Singularity.T3KernelTwo.localUniformizationFour_of_kernelThree`, proved with C1, C2, C4, K3 and the ground field statement, with no hypothesis for K2; #1094. `Singularity.T0Open.resolutionDimFourCharP_of_openKernelsK3`, proved with `Singularity.T0Open.T0OpenKernelsFourK3` as named hypothesis, whose open fields are `k3_22`, `k3_13`, `ground` and `patch` (K3 in the cells $(2, 2)$ and $(1, 3)$, G and P) and whose fields `twoDim`, `threeDim` and `complete` are the cited rows C1, C2 and C4; tamnd/singularity-lean#1112 | T0 |
| Thm 14.1.9 | K2$^{\mathrm{w}}$, (K3), (G) and (P) give $\mathrm{Res}(p, 4)$ | Section 14.1 | result of this project with cited input, given Theorem 13.9.7 | `Singularity.T0GroundField.resolutionDimFourCharP_of_sharpKernels`, proved with `Singularity.T0GroundField.T0KernelsFourSharp` as named hypothesis; #702. `Singularity.T3KernelTwo.resolutionDimFourCharP_of_kernels`, proved with C1, C2, the cells $(2, 2)$ and $(1, 3)$, G and P, with no hypothesis for K2$^{\mathrm{w}}$; #1094 | T0 |
| Thm 14.7.5 | the kernels in each dimension $m \le n$ and $\mathrm{Patch}(p, n)$ give $\mathrm{Res}(p, n)$ | Section 14.7 | result of this project with cited input | `Singularity.T0Assembly.resolutionInDim_of_kernels`, proved with `Singularity.T0Statements.T0KernelsInDim p n` as named hypothesis, whose fields are the cells over each field in place of the kernels; #702. One step: `Singularity.localUniformizationAlgClosedInDim_of_cells`, proved with named hypotheses. `Singularity.T0OpenInDim.resolutionInDim_of_openKernelsInDim`, proved for a prime $p$ with `Singularity.T0OpenInDim.T0OpenKernelsInDim p n` as named hypothesis, whose fields are C1 (`two`), C2 (`three`), the cells $(r, s)$ with $2 \le s$ over the algebraically closed fields in each dimension $m$ with $4 \le m \le n$ (`cell`), the ground field statement in these dimensions (`ground`) and $\mathrm{Patch}(p, n)$ (`patch`); the cells with $s \le 1$ are proved; tamnd/singularity-lean#1113 | T0 |
| T1 | Theorem 4.1.1 | Part 4 | result of this project | `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds`, proved; #509, #667. The property M: `Singularity.T1PropertyM.propertyMDefectOneFinitelyGenerated_holds`, proved; #712 | T1; it is (R3) |
| T2 | Theorem 5.1.1 | Part 5 | result of this project (the status of Theorem 5.1.1), no outside reading | `Singularity.T2Proof.localUniformizationTameCorankOne_holds` and `Singularity.T2Proof.propertyMTameCorankOne_holds`, proved for a prime $p$; #580, #698. The case $p = 0$: `Singularity.T2CharZero.localUniformizationTameCorankOne_zero` and `Singularity.T2CharZero.propertyMTameCorankOne_zero`, #737, #743, #744. The Lean statement for local uniformization is the paper statement (Proposition 14.8.9) | T2; serves (K2), the tame part |
| T3 | Theorem 7.1.3 | Parts 6 and 7 | result of this project (the status of Theorem 7.14.1), no outside reading: Theorem 7.1.3 proves it under the hypothesis (UP$_3$), and Theorem 7.14.1 proves T3($m$) and (UP$_m$) for each $m$; under the policy of Theorem 13.9.7 it does not yet close the row K2 | `Singularity.T3Main.localUniformizationWildCorankOne_holds` and `Singularity.T3Main.propertyMWildCorankOne_holds`, proved for each $p$ and each $r$ with no named hypothesis (tamnd/singularity-lean#1065). (UP$_m$): `Singularity.T3StepByPthRootProof.stepByPthRootProblem_holds`, proved (tamnd/singularity-lean#1035). Milestone #673. The Lean statement for local uniformization is the paper statement (Proposition 14.8.9) | T3; serves (K2), the wild part |
| T4 | Theorem 8.1.2 | Part 8 | result of this project; it names no case of K3 | the form with $t_1 \in F$ (Corollary 8.1.3): `Singularity.T4Final.propertyMCompleteFirstLevel_holds`, `Singularity.T4Final.localUniformizationCompleteFirstLevel_holds` and `Singularity.T4Final.henselianRationalCompleteFirstLevel_holds`, proved; #676, #777. The closure form, which contains the completion form (Theorem 8.1.2, parts 3 and 4): `Singularity.T4Final.propertyMCompleteFirstLevelClosure_holds`, `Singularity.T4Final.localUniformizationCompleteFirstLevelClosure_holds` and `Singularity.T4Final.henselianRationalCompleteFirstLevelClosure_holds`, proved; box A4 of #676, tamnd/singularity-lean#768, #777. Theorem 3.47.2, part 3, for an immediate extension: `Singularity.T4Final.rationalFieldM_holds`, proved; #777 | T4; serves (K3) |
| T5 | Definitions 9.1.4 and 9.1.5 | Part 9 | T5-R proved in cells 1 to 3 of Chapter 9 and open in cell 4; T5-HR open | milestone #678. T5-R in the case of transcendental type (Corollary 3.59.11, Theorem 9.3.3): `Singularity.T5Transcendental.propertyMSecondLevelTranscendental_holds`, proved. Theorem 9.4.6: `Singularity.T5PerturbSeparable.descentByPerturbation_holds`, proved. Box C1 (Lemma 9.2.8): `Singularity.T5ExchangeOfLevels.exchangeOfLevels_holds`, proved (#819). Corollaries P' and P'' of the Lean plan (Corollaries 9.4.21 and 9.4.22): `Singularity.T5ExchangeBase.exchangeBasePropertyM_holds`, proved (#823). The hypotheses of the descent: `Singularity.T5Descent.t5DescentHypotheses_holds`, proved (#823). Boxes G1 to G7 of the plan: proved (#886, #865, #898, #921); box G4 (Theorem 3.59.14, part 4): `Singularity.T5SettingSMain.hasPropertyM_adjoin_root_secondLevel`, proved (#921). T5-R from SLE alone: `Singularity.T5Descent.propertyMSecondLevel_of_secondLevelExchange` (#823). Later steps, each proved: Theorem 9.31.2 for each $h_0$ (tamnd/singularity-lean#1066); the open items of Example 9.37.18 (tamnd/singularity-lean#1085, tamnd/singularity-lean#1096); Proposition 9.5.57, part 2, and Corollary 9.5.59, part 1, in the data of T5 (tamnd/singularity-lean#1089, tamnd/singularity-lean#1091). The open statement of Corollary 9.31.7 is split into two smaller open statements (tamnd/singularity-lean#1090). SLE (box G8), T5-R and T5-HR: not proved | T5; serves (K3) |
| T6 | Theorem 13.1.7 | Part 13 | result of this project with cited input | `Singularity.localUniformizationFour_of_cellTable_of_arrows`, proved with named hypotheses; #687. `Singularity.T6Proof.localUniformizationFour_of_cellTable`, proved with `Singularity.T6CellTableFour` and the ground field statement; #808. `Singularity.T3KernelTwo.localUniformizationAlgClosedFour_of_kernelThree` and `Singularity.T3KernelTwo.localUniformizationFour_of_kernelThree`, proved with C1, C2, C4 and K3, the second also with the ground field statement; #1094 | T6; Layer I over an algebraically closed field |
| T7 | Theorem 11.9.3 | Part 11 | open for $n = 4$; as hard as (K2) and (K3) | milestone #685. The cell 4: `Singularity.T3KernelTwo.localUniformizationPthRootStepCellFour_holds` and `Singularity.T3KernelTwo.regularCenterPthRootStepCellFour_holds`, proved; `Singularity.T3KernelTwo.hasLocalUniformization_of_cellFive`, proved with the cited theorem of Temkin and the cell 5 as hypotheses; #1094. The cell 5 is open. `Singularity.T3KernelTwo.localUniformizationPthRootStep_of_cellFive` gives T7 for $n \ge 4$ with the cell 5 as its only hypothesis | T7; serves (K2) and (K3) |
| T8 | Conjecture 12.1.1 | Part 12 | open | milestone #686. `Singularity.T8Statements.PatchFour p`, statement only. `Singularity.T8RegularLocalUFD.patchFour_of_kernelOneTwo_allFields`, proved with two hypotheses, the kernels K1 and K2 of Part 12 over each field, which are open (tamnd/singularity-lean#1107). The projective bridge is proved (tamnd/singularity-lean#1092, tamnd/singularity-lean#1107), and `RegularLocalUFD` is no longer a hypothesis, because `Singularity.T8RegularLocalUFD.regularLocalUFD` proves it (tamnd/singularity-lean#1103) | T8; serves (P) |
| T9 | Theorem 10.1.1 | Part 10 | result of this project | `Singularity.T9Assembly.propertyMPseudoLimitStep_holds`, proved; #677, #717; for each index set `Singularity.T9Family.propertyMPseudoLimitStepFamily_holds`, proved; #770 | T9; serves (K3) |

The rows K2, K3, G and P are the four open hypotheses of Theorem 14.6.2. The rows K2$^{\mathrm{w}}$, K3, G and P are the four open hypotheses of Theorem 14.1.9. In Lean the rows K2 and K2$^{\mathrm{w}}$ are proved (tamnd/singularity-lean#1094, tamnd/singularity-lean#1065). So the Lean form `Singularity.T3KernelTwo.resolutionDimFourCharP_of_kernels` takes the cited rows C1 and C2 and the open inputs: the cells $(2, 2)$ and $(1, 3)$, which contain K3 and C4, and the rows G and P. The rows $\mathrm{G}^{\mathrm{perf} \to \mathrm{all}}_4$, $\mathrm{G}^{\mathrm{ac} \to \mathrm{perf}}_4$ and $\mathrm{D}^{\mathrm{c}}_4$ are forms of G (Proposition 14.5.4 and Proposition 14.5.14). The row $\mathrm{P}^{\mathrm{ac}}$ is the form of P over algebraically closed fields (Theorem 14.6.10). The rows with an index $m$ or $n$ are those of Section 14.7. The rows K2, K2$^{\mathrm{w}}$ and $\mathrm{K2}_m$ are open on paper, and their Lean statements are proved in Lean. The row T3 is proved on paper by Theorem 7.14.1, a result of this project with no outside reading, so under the policy of Theorem 13.9.7 it does not yet close these rows. Proposition 14.8.9 shows that each of these Lean statements is the paper statement, so the difference comes only from the policy of Theorem 13.9.7. So among the rows that the proof of Theorem 14.6.2 uses, the open rows with no proof on paper and no proof in Lean are K3, G and P. The rows $\mathcal{D}_3$, K3.a, K3.b, K3.c, K3.$x^{\mathrm{w}}$ and K3.$x^{\mathrm{nf}}$ split K3 (Theorem 14.9.9 and Proposition 14.14.18), the rows HD and (Iso) are the descent inside the henselization of Remark 14.14.16 (Section 14.15), and the rows $\mathrm{D}^{\mathrm{ins}}_4$, (Mono), (Sing), $\mathrm{D}^{\mathrm{Gal}}_4$, $\mathrm{IEU}(p)$ and Cor 14.10.20 are forms of G (Theorem 14.10.3, Corollary 14.10.20, Theorem 14.12.13 and Proposition 14.13.16). The proof of Theorem 14.6.2 does not use these rows, so they do not change Proposition 14.8.2. Each of them except $\mathcal{D}_3$ and Cor 14.10.20 is open.

### Completeness of the ledger

**Proposition 14.8.2 (the ledger is complete for Theorem 14.6.2).** Let $p$ be a prime. Each statement that the proof of Theorem 14.6.2 uses is a row of Table 14.8.1, or an elementary step of that proof. The rows of Table 14.8.1 that the proof uses and that are open are exactly K2, K3, G and P.

Status: elementary, given the proof of Theorem 14.6.2.

Lean: this statement is not in Lean.

*Proof.* We go through the proof of Theorem 14.6.2 step by step.

Step 1 uses Lemma 13.6.1 and Proposition 13.6.2 (row E), the theorem of Lipman (row C1) and the theorem of Cossart and Piltant (row C2).

Step 2 uses Lemma 14.6.1, which is elementary, and the eight cases. Case 1 uses no input: a trivial valuation has local uniformization by Case 1 of the proof of Theorem 14.3.6. Case 2 uses Step 1 and arrow (a) (row R1). Case 3 uses Step 1 and arrow (b) (row R2). Case 4 uses row C3. Case 5 uses row R3. Case 6 uses row K2. Case 7 uses row C4. Case 8 uses row K3.

Step 3 applies row G to the conclusion of Step 2. Step 4 applies row P to the conclusions of Steps 1 and 3.

So each input is a row, or Lemma 14.6.1, or Case 1. Among the rows E, C1 to C4, R1 to R3, K2, K3, G and P, the rows E, C1 to C4 and R1 to R3 are elementary, cited or results of this project, and the rows K2, K3, G and P are open. Row C5 is not used on paper: the proof of Case 2 uses (R1). $\square$

**Corollary 14.8.3 (a failure of an open row is a failure of T0).** Let $p$ be a prime. If one of K2, K3 for one algebraically closed field of characteristic $p$, $\mathrm{G}(p)$ or $\mathrm{P}(p)$ is false, then $\mathrm{Res}(p, 4)$ is false.

Status: elementary, given Proposition 14.1.4.

Lean: this statement is not in Lean.

*Proof.* Proposition 14.1.4 says that $\mathrm{Res}(p, 4)$ implies K2 and K3 for each algebraically closed field of characteristic $p$, $\mathrm{G}(p)$ and $\mathrm{P}(p)$. The corollary is the contrapositive. $\square$

By Proposition 14.8.2, Corollary 14.8.3 and Theorem 14.6.2, given the rows E, C1 to C4 and R1 to R3, $\mathrm{Res}(p, 4)$ holds if and only if the four open rows hold. The ledger does not say whether they hold.

### The proof on main as a composite

**Proposition 14.8.4 (the proof of Theorem 14.6.2 from declarations on main).** Assume these statements, for one universe of Lean types.

1. `Singularity.T6CellTableFour`, with the cited fields `two` (C1), `three` (C2) and `complete` (C4), and the open fields `k2` (K2 for each prime) and `k3` (K3 for each prime).
2. For each prime $p$ and each algebraically closed field $k$ of characteristic $p$, `Singularity.RankOneReductionOverField k 4` (C5).
3. `Singularity.LocalUniformizationOfAlgClosedFour` (G for each prime).
4. `Singularity.resolution_of_localUniformization_four` (P for each prime).

Then `Singularity.ResolutionDimFourCharP` holds, and so do `Singularity.LocalUniformizationFour` and `Singularity.ResolutionInDim p 4` for each prime $p$.

Node: SG00000007 · Lean: `Singularity.ResolutionDimFourCharP` (the statement only)

Node: SG0000001H · Lean: `Singularity.LocalUniformizationFour` (the statement only)

Status: elementary, given the declarations named in the proof. Hypotheses 1 to 4 have the open parts K2, K3, G and P, so the proposition does not prove `Singularity.ResolutionDimFourCharP`. Hypothesis 2 is not open: it follows from the fields `two` and `three` of hypothesis 1 by `Singularity.T6Proof.rankOneReductionOverField_four` (tamnd/singularity-lean#808), which uses `Singularity.T6RankReduction.hasLocalUniformization_of_ringKrullDim_eq_one_imp` (tamnd/singularity-lean#735).

Lean: each declaration of the proof is on main. The proposition without hypothesis 2 is the composite of two proved declarations: `Singularity.T0GroundField.T0KernelsFourSharp.of_cellTable` takes hypotheses 1, 3 and 4 and gives `Singularity.T0GroundField.T0KernelsFourSharp`, and `Singularity.T0GroundField.resolutionDimFourCharP_of_sharpKernels` gives `Singularity.ResolutionDimFourCharP` (tamnd/singularity-lean#702). This composite is not one named theorem. The field `k2` of hypothesis 1 is not an open input in Lean: `Singularity.T3KernelTwo.t6CellTableFour_of_kernelThree` builds hypothesis 1 from the fields `two`, `three`, `complete` and `k3` (tamnd/singularity-lean#1094).

*Proof.* Let $h$ be hypothesis 1, $h_{\mathrm{red}}$ hypothesis 2, $h_G$ hypothesis 3 and $h_P$ hypothesis 4.

Target T1 in dimension 4. For each prime $p$, `Singularity.T1Proof.localUniformizationDefectOneFinitelyGeneratedFour_holds p` gives `Singularity.LocalUniformizationDefectOneFinitelyGeneratedFour p`. It is proved, and it needs the instance `Fact p.Prime`, which the proof of $p$ prime gives. Call this family $h_{T1}$.

Local uniformization in dimension 4. The proved theorem `Singularity.localUniformizationFour_of_cellTable_of_arrows` takes $h$, $h_{\mathrm{red}}$, $h_{T1}$ and $h_G$, and gives `Singularity.LocalUniformizationFour`: for each prime $p$, $\mathrm{LU}(p, 4)$. Its proof is Steps 1 to 3 of Theorem 14.6.2: it uses `Singularity.localUniformizationInDim_lt_four p hp h.two h.three` for $m < 4$ (Step 1), `Singularity.localUniformizationAlgClosedInDim_of_cells` and `Singularity.localUniformizationCellAlgClosed_four_of_cellTable` for the cases of Step 2, and the application of $h_G$ (Step 3).

Patching. Let $p$ be a prime. For $m \le 4$, either $m < 4$, and `Singularity.localUniformizationInDim_lt_four p hp h.two h.three m` gives $\mathrm{LU}(p, m)$, or $m = 4$, and the previous paragraph gives it. So the premise of $h_P\ p$ holds, and $h_P$ gives `Singularity.ResolutionInDim p 4`. This holds for each prime $p$, which is the definition of `Singularity.ResolutionDimFourCharP`. $\square$

### The Lean form

The Lean form of the main theorem of this chapter is on main (tamnd/singularity-lean#702). The declarations of the assembly are these. Each theorem is proved, with the structure that it names as its only hypothesis. No field of a structure with an open state is proved, so no theorem of this list proves `Singularity.ResolutionDimFourCharP`.

- `Singularity.T0Statements.PatchInDim p n`: $\mathrm{Patch}(p, n)$, the statement only. `Singularity.T0Statements.resolution_of_localUniformization_four_iff` proves that P for each prime is $\mathrm{Patch}(p, 4)$ for each prime $p$.
- `Singularity.T0Statements.T0KernelsFour`: a structure with the fields `twoDim` (C1), `threeDim` (C2), `rankOne` (the reduction to rank one in transcendence degree 4), `cell40`, `cell31`, `cell22` and `cell13` (the four cells of dimension 4 over each field), and `patch` (P). Each field of a cell contains the step G for that cell. `Singularity.T0Statements.t0KernelsFour_iff` proves that the structure is equivalent to C1, C2, $\mathrm{LU}(p, 4)$ for each prime $p$ and P, and `Singularity.T0Statements.T0KernelsFour.of_layers` is Proposition 14.1.4 from $\mathrm{LU}(p, 4)$.
- `Singularity.T0Assembly.resolutionDimFourCharP_of_kernels`: Theorem 14.6.2 for each prime, from `Singularity.T0Statements.T0KernelsFour`.
- `Singularity.T0Statements.T0KernelsInDim p n` and `Singularity.T0Assembly.resolutionInDim_of_kernels`: Theorem 14.7.5 in the form with the cells over each field (Section 14.7, Exercise 5). The induction of Theorem 14.3.7 is `Singularity.T0Induction.localUniformizationInDim_le_of_cells`.
- The consequences: `Singularity.T0Assembly.regularAlterationInDimFour_of_kernels` (Corollary 14.6.5) and `Singularity.T0Assembly.purelyInseparableHypersurfaceResolution_four_of_kernels` (Corollary 14.6.7).

The sharp form of Theorem 14.1.9 is in the module `T0GroundField`. Its structure `Singularity.T0GroundField.T0KernelsFourSharp` has the fields below.

| Field | Statement | Row | State |
|---|---|---|---|
| `twoDim` | `Singularity.LocalUniformizationTrdegTwo` | C1 | cited |
| `threeDim` | `Singularity.localUniformization_three` | C2 | cited |
| `k2` | `Singularity.LocalUniformizationWildCorankOne p 3` for each prime $p$ | K2$^{\mathrm{w}}$ | proved in Lean (tamnd/singularity-lean#1065); `Singularity.T3KernelTwo.t0KernelsFourSharp_of_kernels` fills it (tamnd/singularity-lean#1094) |
| `cell22` | `Singularity.LocalUniformizationCellAlgClosed p 2 2` for each prime $p$ | C4 and K3 | open |
| `cell13` | `Singularity.LocalUniformizationCellAlgClosed p 1 3` for each prime $p$ | C4 and K3 | open |
| `ground` | `Singularity.LocalUniformizationOfAlgClosedFour` | G | open |
| `patch` | `Singularity.resolution_of_localUniformization_four` | P | open |

The structure has no field for the rows C3, C5, R1, R3 or for the tame part of K2, because Lean proves them: `Singularity.localUniformizationCellAlgClosed_abhyankar_holds` (Theorem 13.7.5), `Singularity.T6Proof.rankOneReductionOverField_four`, `Singularity.T6DefectOneCell.hasLocalUniformization_defectOne_of_finite` (Target T1) and `Singularity.T2Proof.localUniformizationTameCorankOne_holds` (Theorem 13.9.7). It has fields for the cells $(2, 2)$ and $(1, 3)$ in place of K3, because Lean has no proof of row C4. The declarations of the sharp form are these, each proved with the hypotheses that it names.

- `Singularity.T0GroundField.resolutionDimFourCharP_of_sharpKernels`: Theorem 14.1.9 for each prime.
- `Singularity.T0GroundField.t0KernelsFourSharp_iff`: the two structures are equivalent. The two directions are `Singularity.T0GroundField.T0KernelsFourSharp.toKernelsFour` and `Singularity.T0GroundField.T0KernelsFourSharp.of_kernelsFour`. `Singularity.T0GroundField.T0KernelsFourSharp.of_cellTable` derives the structure from `Singularity.T6CellTableFour`, G and P.
- `Singularity.T0GroundField.localUniformizationAlgClosedInDim_four_of_kernels`: Theorem 14.4.16. Its cell step is `Singularity.T0GroundField.localUniformizationCellAlgClosed_four_of_kernels`.
- `Singularity.T0GroundField.localUniformizationInDim_iff_algClosed_and_ground`: Proposition 14.5.4, part 1.
- `Singularity.T0GroundField.localUniformizationCell_of_algClosedInDim_of_ground` and `Singularity.T0GroundField.localUniformizationCell_four_of_kernels`: Corollary 14.5.23.
- In the module `T0DefectOne`: `Singularity.T0DefectOne.localUniformizationCellAlgClosed_defectOne_iff` (Proposition 14.4.4), `Singularity.T0DefectOne.localUniformizationDefectOneNotFinitelyGenerated_iff_wild` (Proposition 14.4.17) and `Singularity.T0DefectOne.localUniformizationCellAlgClosed_defectOne_iff_wild` (the cell $(3, 1)$ is equivalent to K2$^{\mathrm{w}}$).
- In the module `T3KernelTwo`: `Singularity.T3KernelTwo.t0KernelsFourSharp_of_kernels` builds the structure from the fields `twoDim`, `threeDim`, `cell22`, `cell13`, `ground` and `patch`, and it fills the field `k2` with `Singularity.T3Main.localUniformizationWildCorankOne_holds`. `Singularity.T3KernelTwo.resolutionDimFourCharP_of_kernels` is Theorem 14.1.9 with these six inputs (tamnd/singularity-lean#1094).

The parts on main that the assembly uses are these.

- The statements of the problem and of the two layers: `Singularity.ResolutionDimFourCharP`, `Singularity.ResolutionInDim`, `Singularity.LocalUniformizationInDim`, `Singularity.LocalUniformizationFour` and `Singularity.resolution_of_localUniformization_four`.
- The cells and the kernels: `Singularity.LocalUniformizationCell`, `Singularity.LocalUniformizationCellAlgClosed`, `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated`, `Singularity.LocalUniformizationWildCorankOne`, `Singularity.LocalUniformizationNotCompleteCell`, `Singularity.LocalUniformizationCompleteCase` and the structure `Singularity.T6CellTableFour` (#687).
- The ground field: `Singularity.LocalUniformizationOfAlgClosedFour` and `Singularity.LocalUniformizationOfPerfectFour`.
- The reduction to rank one: `Singularity.T6RankReduction.hasLocalUniformization_of_two_le_ringKrullDim` (R1) and `Singularity.T6RankReduction.rankOneReductionInDim_holds`, proved (#735).
- Target T1: `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds`, proved (#667). The property M of Target T1: the statements `Singularity.PropertyMDefectOneFinitelyGenerated` and `Singularity.PropertyMDefectOneFinitelyGeneratedFour`, with the proofs `Singularity.T1PropertyM.propertyMDefectOneFinitelyGenerated_holds` and `Singularity.T1PropertyM.propertyMDefectOneFinitelyGeneratedFour_holds`, for each prime $p$ (#712). The proof of Theorem 14.6.2 does not use the property M.
- The case split: `Singularity.localUniformizationAlgClosedInDim_of_cells`, `Singularity.localUniformizationCellAlgClosed_four_of_cellTable`, `Singularity.localUniformizationAlgClosedFour_of_cellTable_of_arrows` and `Singularity.localUniformizationFour_of_cellTable_of_arrows`, proved with named hypotheses. The final forms `Singularity.T6Proof.localUniformizationAlgClosedFour_of_cellTable` and `Singularity.T6Proof.localUniformizationFour_of_cellTable`, with the reduction over one field `Singularity.T6Proof.rankOneReductionOverField_four` and the cell step `Singularity.T6Proof.localUniformizationCellAlgClosed_of_cellTable`, proved with named hypotheses (#808).
- The consequences: `Singularity.purelyInseparableHypersurfaceResolution_four`, `Singularity.purelyInseparableHypersurfaceResolution_of_resolutionInDim` and `Singularity.regularAlterationInDim_of_resolutionInDim`, proved from the statement of resolution.

Node: SG00000006 · Lean: `Singularity.ResolutionInDim` (the statement only)

Node: SG0000001J · Lean: `Singularity.resolution_of_localUniformization_four` (the statement only)

The open rows keep the state *statement only* until a proof of them exists. In Lean, the fields `cell22`, `cell13`, `ground` and `patch` of the sharp structure are the open part of Target T0. Lean proves the field `k2` (`Singularity.T3Main.localUniformizationWildCorankOne_holds`, tamnd/singularity-lean#1065). `Singularity.T3KernelTwo.t0KernelsFourSharp_of_kernels` puts this proof into the structure, and `Singularity.T3KernelTwo.resolutionDimFourCharP_of_kernels` gives `Singularity.ResolutionDimFourCharP` from the six other fields (tamnd/singularity-lean#1094). Four of these six fields are open, so this theorem does not prove `Singularity.ResolutionDimFourCharP`.

### Examples

**Example 14.8.5 (reading the row K2).** The row K2 says: the statement is Conjecture 14.4.3; its source is Section 2.7; it is open for each prime $p$; in Lean it is `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated p 3`, and the field `k2` of `Singularity.T6CellTableFour`; Lean proves this statement for each prime $p$ (`Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds`, tamnd/singularity-lean#1094); Targets T2, T3 and T7 serve it. Example 13.9.11 gives a valuation in K2 for which no theorem of the literature known to this text gives local uniformization. Target T2 claims local uniformization for it (Theorem 13.9.7). For a prime $p$ the Lean statement of Target T2 is proved in Lean (#698), as a result of this project, but T2 has no outside reading. The wild part of K2 is Target T3. Theorem 7.14.1 proves it in this text, as a result of this project with no outside reading, and its Lean form is proved in Lean (tamnd/singularity-lean#1065). By the policy of Theorem 13.9.7 the row stays open on paper. By Proposition 14.8.9 the Lean statement is the paper statement.

Status: elementary.

**Example 14.8.6 (a row with different states on paper and in Lean).** The row R1 is a result of this project on paper, and it is proved in Lean (tamnd/singularity-lean#735). But the case split on main uses the cited statement (C5) over one field in its place, as a named hypothesis. So Proposition 14.8.4 has hypothesis 2, and the paper proof of Theorem 14.6.2 does not. Hypothesis 2 follows from hypothesis 1 and row R1 in Lean (`Singularity.T6Proof.rankOneReductionOverField_four`), and the sharp structure of Theorem 14.1.9 has no field for it. The two proofs have the same open rows.

Status: elementary.

**Example 14.8.7 (the rows of dimension 5).** For $n = 5$, Theorem 14.7.5 uses the rows $\mathrm{K2}_4 = $ K2, $\mathrm{K3}_4 = $ K3, $\mathrm{G}_4 = $ G, $\mathrm{K2}_5$, $\mathrm{K3}_5$, $\mathrm{G}_5$ and $\mathrm{Patch}(p, 5)$, and not the row P. In Lean, $\mathrm{K2}_5$ is `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated p 4`, proved for each prime $p$ (tamnd/singularity-lean#1094), and $\mathrm{K3}_5$ is `Singularity.LocalUniformizationNotCompleteCell p r (5 - r)` for $r = 1, 2, 3$, statements only. $\mathrm{G}_5$ and $\mathrm{Patch}(p, 5)$ are not in Lean.

Status: elementary.

**Example 14.8.8 (reading the row K2$^{\mathrm{w}}$).** The row K2$^{\mathrm{w}}$ says: the statement is the wild part of K2 of Lemma 13.9.3, part 3; it is open for each prime $p$; in Lean it is `Singularity.LocalUniformizationWildCorankOne p 3`, proved in Lean, and the field `k2` of `Singularity.T0GroundField.T0KernelsFourSharp`; Target T3 serves it. Example 13.9.12 gives a field in the wild part for which local uniformization holds, so the row is not empty and has no known counterexample. By Proposition 14.4.17 the row K2 holds if and only if the row K2$^{\mathrm{w}}$ holds, given Theorem 13.9.7. So a proof of K2$^{\mathrm{w}}$ is what remains of K2, and by Corollary 7.1.5 it is equivalent to (UP$_3$). Theorem 7.14.1 proves both in this text, as a result of this project with no outside reading, and Lean proves `Singularity.T3Main.localUniformizationWildCorankOne_holds` (tamnd/singularity-lean#1065). `Singularity.T3KernelTwo.t0KernelsFourSharp_of_kernels` uses this proof for the field `k2` (tamnd/singularity-lean#1094). By the policy of Theorem 13.9.7 the row stays open on paper. By Proposition 14.8.9 the Lean statement is the paper statement.

Status: elementary, given Proposition 14.4.17 and Corollary 7.1.5 with their status.

### Fidelity of the Lean statements

A row can be open on paper and proved in Lean. This is correct only if two things are true. First, the Lean statement must say the same thing as the paper statement. If the Lean definition is weaker, then the Lean proof proves less than the row, and the Lean column is wrong. Second, the paper state must be open only because of the policy of Theorem 13.9.7: a written proof exists, but no outside expert has read it. A Lean proof checks the Lean statement. It does not replace an outside reading of the paper proof, and the policy does not count it. Proposition 14.8.9 checks the first point for the statements of the assembly and for the rows K2, K2$^{\mathrm{w}}$, $\mathrm{K2}_m$, T2 and T3.

**Proposition 14.8.9 (the Lean statements of the assembly are the paper statements).** Let $p$ be a prime. Each declaration below, on main of tamnd/singularity-lean, has the same hypotheses and the same conclusion as the paper statement that it names, up to the changes of form in the remarks after the list.

1. `Singularity.HasLocalUniformization k V` is local uniformization in the form $\mathrm{LU}_n$ of Definition 2.5.1, part 3. For each finite subset $s$ of the valuation ring $\mathcal{O}_V$, it asks for a finitely generated $k$-subalgebra $A$ of $K$ with fraction field $K$ and $s \subseteq A \subseteq \mathcal{O}_V$, such that the localization of $A$ at the center $\mathfrak{m}_V \cap A$ is a regular local ring. Regular means the class `IsRegularLocalRing` of Mathlib: a Noetherian local ring whose maximal ideal has $\dim R$ generators.
2. `Singularity.LocalUniformizationInDim p n` is $\mathrm{LU}(p, n)$, and `Singularity.LocalUniformizationFour` is $\mathrm{LU}(p, 4)$ for each prime $p$. They quantify over each field $k$ of characteristic $p$, perfect or not, each function field $K$ of $k$ with $\operatorname{trdeg}_k K = n$, and each valuation ring of $K$ that contains $k$.
3. `Singularity.ResolutionInDim p n` is $\mathrm{Res}(p, n)$ of Definition 2.5.1, and `Singularity.ResolutionDimFourCharP` is Conjecture 14.1.1. A variety is a reduced scheme that is separated and of finite type over $k$, and a resolution has the four conditions of Definition 2.1.5: $Y$ is regular, $\pi$ is proper, the regular locus of $X$ is open and $\pi$ is an isomorphism over it, and the inverse image of the regular locus is dense in $Y$.
4. `Singularity.resolution_of_localUniformization_four` is P for each prime, and `Singularity.T0Statements.PatchInDim p n` is $\mathrm{Patch}(p, n)$ of Definition 14.1.2. They are the same statement for $n = 4$ (`Singularity.T0Statements.resolution_of_localUniformization_four_iff`). Both are definitions of propositions, not theorems.
5. `Singularity.LocalUniformizationCellAlgClosed p r s` is the cell $(r, s)$ over an algebraically closed field: $\operatorname{trdeg}_k K = r + s$, the valuation ring has Krull dimension 1, the residue field is algebraic over $k$, and the rational rank is $r$. `Singularity.LocalUniformizationNotCompleteCell p r s` adds the hypothesis that $(K, \nu)$ is not in the complete case, and for $r \le 2$ and $r + s = 4$ it is K3 (Conjecture 14.4.6). `Singularity.LocalUniformizationCompleteCase p` is row C4 (Theorem 13.8.2). `Singularity.LocalUniformizationOfAlgClosedFour` is $\mathrm{G}(p)$ for each prime $p$ (Definition 14.5.2).
6. `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated p 3` is K2 (Conjecture 14.4.3): the cell $(3, 1)$ with a value group that is not finitely generated over $\mathbb{Z}$.
7. `Singularity.LocalUniformizationWildCorankOne p r` is T3($r$) for local uniformization (Definition 7.1.2, part 1): the Setting of Definition 7.1.1 with the rational rank $r$, and no $r$ elements of $\Gamma$ that are independent modulo $p$, that is $s < r$. For $r = 3$ it is K2$^{\mathrm{w}}$ of Lemma 13.9.3, part 3. Lean proves that the value group of such a valuation is not finitely generated (`Singularity.T3Assembly.not_finite_of_wild`), so this condition of K2$^{\mathrm{w}}$ is not lost.
8. `Singularity.LocalUniformizationTameCorankOne p r` is Theorem 5.1.1 for local uniformization. The hypothesis $s = r$ is written as: there are $r$ elements of $\Gamma$ that are independent modulo $p$. This says $s \ge r$, and $s \le r$ holds for each torsion free group of rational rank $r$.

Status: elementary. It compares definitions, and it uses no deep result. It does not check the Lean proofs.

Lean: this statement is not in Lean. It records an audit of the definitions on main at commit 3573220 of tamnd/singularity-lean, after release 0.10.2.

*Proof.* For each item, read the definition in the Lean file and compare it with the paper statement. Local uniformization is in `Singularity/Statements/LocalUniformization.lean`, resolution in `Singularity/Statements/Basic.lean` and `Singularity/Statements/Main.lean`, the patching statement in `Singularity/Valuation/T0Statements.lean`, the cells, K2, K3, C4 and G in `Singularity/Valuation/T6Statements.lean`, and T2 and T3 in `Singularity/Valuation/TameCorankOne.lean`. The words of each definition give the hypotheses and the conclusion in the items above. For item 6, the hypothesis $\kappa_\nu = k$ of Conjecture 14.4.3 is written as residue transcendence degree 0. Over an algebraically closed field the two conditions are the same (`Singularity.surjective_algebraMap_residueField_iff`). Items 7 and 8 write $\kappa_\nu = k$ as the surjectivity of the map from $k$ to the residue field. For item 8, let $g_1, \dots, g_{r+1}$ be elements of $\Gamma$. They are linearly dependent over $\mathbb{Z}$, so there is a relation $\sum c_i g_i = 0$ with integers $c_i$ that have no common divisor. Some $c_i$ is not divisible by $p$, so the classes of the $g_i$ in $\Gamma / p\Gamma$ are linearly dependent over $\mathbb{F}_p$. Thus $s \le r$. $\square$

Remarks on the changes of form.

- The Lean statements use affine models in place of varieties. The docstring of `Singularity/Statements/LocalUniformization.lean` proves on paper that the affine form is equivalent to Definition 4.1.1 of Volume 3. This equivalence is not proved in Lean.
- The finite set $s$ in item 1 is necessary. Without it, the definition asks for a regular center on one model only, and that is weaker. The Lean definition has it. The model must contain $s$, and the localization at the center must be regular, so the definition is not true for a trivial reason: the identity model works only when its local ring at the center is already regular.
- The valuations in items 2 and 5 to 8 are all the valuation rings of $K$ that contain $k$, with the structure of a $k$-algebra that comes from $k \to K$. No class of valuations is left out.
- All the fields are in one universe of Lean types, and the proved theorems hold for each universe.

Where the Lean statements say less, or are not checked. The audit found no Lean statement in the list above that is weaker than its paper statement. Three points are not covered by the proposition.

- The intermediate statements of the Lean proof of T3 are not all faithful forms of the handbook. `Singularity.T3QuotedInputs.TemkinTypeFourSplit p` asks that the residue field of $k$ is algebraically closed, so it is weaker than [Tem13, Theorem 3.2.3], and its docstring says so. `Singularity.T3QuotedInputs.TemkinSplitDisc p` is false as stated, and its docstring says so. The proof uses the corrected form `Singularity.T3QuotedInputs.TemkinSplitDiscOver p`. These statements are steps of a proof. Lean proves `Singularity.T3Main.temkinTypeFourSplit_holds`, `Singularity.T3Main.temkinSplitDiscOver_holds` and `Singularity.T3Main.t3Hypotheses_holds` with no hypothesis, so they do not change the final statement.
- The proposition does not compare the property M of Definition 3.45.3 with `Singularity.HasPropertyM`. So the Lean proof of T3 for the property M (`Singularity.T3Main.propertyMWildCorankOne_holds`) is not part of this audit.
- The Lean proofs use only the axioms `propext`, `Classical.choice` and `Quot.sound`. The build of tamnd/singularity-lean checks this for each declaration. The source files under `Singularity/` have no `sorry`, no `axiom`, no `opaque`, no `native_decide` and no `implemented_by`.

So, for the rows K2, K2$^{\mathrm{w}}$ and $\mathrm{K2}_m$, the Lean column records a machine check of the paper statement, and the paper column records that no outside expert has read the written proofs of Theorems 5.1.1 and 7.14.1. The rows are not errors. They will change their state on paper only after an outside reading of Theorems 5.1.1 and 7.14.1. The rows K3, G and P are open on paper and in Lean, so Target T0 stays open for each prime $p$.

### Exercises

1. For each row C1 to C5, find the statement in the handbook and check its source against Section 14.1.
2. Rewrite the proof of Proposition 14.8.2 for Theorem 14.6.10. Show that the open rows it uses are K2, K3 and $\mathrm{P}^{\mathrm{ac}}$, and that it does not use G.
3. Rewrite the proof of Proposition 14.8.2 for Theorem 14.7.5. List the rows it uses for $n = 6$.
4. In the proof of Proposition 14.8.4, where is the instance `Fact p.Prime` needed, and why does the hypothesis $p$ prime give it?
5. Suppose a proof of $\mathrm{D}^{\mathrm{c}}_4$ appears. Which rows of Table 14.8.1 change their state on paper? Use Proposition 14.5.14.
6. List the rows of Table 14.8.1 whose state on paper is open and whose state in Lean is proved. For each one, use Proposition 14.8.9 to explain why the two states do not contradict each other. Which rows would change their state on paper after an outside reading of Theorems 5.1.1 and 7.14.1? Explain why the row T3 is not in your list, although Theorem 7.14.1 proves Target T3 in this text.

### What this section does not prove

- It does not prove any of the open rows of Table 14.8.1, and it does not prove $\mathrm{Res}(p, 4)$ or $\mathrm{Res}(p, n)$ for $n \ge 4$ and any prime $p$.
- It does not check the Lean states by running Lean. The states are those recorded in the declarations on main and in the issues.
- It does not record each Lean declaration of Targets T5, T7 and T8. It records only their main proved steps and the statements that stay open. For Target T2 it records the Lean theorems of #698 for a prime $p$ and of #744 for $p = 0$.
- Proposition 14.8.9 compares definitions. It does not check the Lean proofs, and it does not check the property M of Definition 3.45.3 against its Lean form `Singularity.HasPropertyM`.

### Status

- Definition 14.8.1 is a definition. Table 14.8.1 records the states of the other sections, and it adds no claim.
- Proposition 14.8.2 and Corollary 14.8.3 are elementary.
- Proposition 14.8.4 is elementary on paper. Without hypothesis 2 it is a composite of two declarations proved in Lean (tamnd/singularity-lean#702).
- Examples 14.8.5 to 14.8.8 add no claim.
- The rows K2$^{\mathrm{w}}$ and Thm 14.1.9 and the table of the fields of `Singularity.T0GroundField.T0KernelsFourSharp` record tamnd/singularity-lean#702 (release 0.8.4). They do not change the open rows: Target T0 has four open hypotheses in each form.
- The rows K2, K2$^{\mathrm{w}}$, $\mathrm{K2}_m$, Thm 14.6.2, Thm 14.1.9, T6 and T7 record tamnd/singularity-lean#1094. Lean proves K2, so the Lean forms of Target T0 in `Singularity.T3KernelTwo` have no hypothesis for K2 or K2$^{\mathrm{w}}$. They do not change the open rows on paper. Under the policy of Theorem 13.9.7 the row K2 stays open, because no reader outside the project has checked the proof of Target T3.
- Rows R3 and T1 record the Lean proof of the property M of Target T1 (tamnd/singularity-lean#712, release 0.5.3). No reader outside the project has checked it.
- Rows K2, $\mathrm{K2}_m$, Thm 14.1.9, T6 and T7 record tamnd/singularity-lean#1094 (release 0.10.2). Row T8 records tamnd/singularity-lean#1092 (release 0.10.1). Theorem 7.14.1 proves Target T3 in this text, as a result of this project. The rows K2, K2$^{\mathrm{w}}$ and $\mathrm{K2}_m$ stay open on paper by the policy of Theorem 13.9.7.
- Proposition 14.8.9 is elementary. It compares the Lean definitions on main with the paper statements.
- Target T0 is open for each prime $p$.

### Notes and references

- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978). Row C1.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Row C2.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Row C2.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019). Row C2.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS 38 (2005). Row C3, Theorem 1.1.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022). Row C3, Theorem 1.1.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Row C4, Theorem 1.5.
- [NS14] J. Novacoski and M. Spivakovsky, Reduction of local uniformization to the rank one case, arXiv 1204.4751. Row C5, Theorem 1.1.
- [Tem23] M. Temkin, arXiv 2301.09160. Row C5, Theorem 2.3.1.
