---
title: "The plan"
nodes: [SG00000006]
sources: [KK09, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The plan

This section gives the plan of work on the tree of Section 0.3: the milestones, the phases, the release rule and the decision points. The plan is a schedule, and it proves nothing. Each length and each size below is an estimate of the project [U]. The plan changes when a status in the tree changes, and Section 0.3 is the reference for the statuses.

### What each milestone gives to G0

By the main arrow (Theorem 0.1.4, Lean for every $n$), G0 follows in dimension $n$ from $\mathrm{K3}_m(p)$ (G4) and $\mathrm{GF}_m(p)$ (G7) for $4 \le m \le n$ and from $\mathrm{Patch}(p, n)$ (G8), with the cited inputs of G3. So only G4, G7 and G8 are on the direct path to G0 (Theorem 0.3.2). The other milestones make that path trustworthy (G1, G2, G3), attack its bottleneck (G5, G6), or give a second path (G9, G10, G11).

| Milestone | What it gives to G0 | When it changes the status of G0 |
|---|------|------|
| G1 | trust: the statements are faithful, not vacuous, reproducible and hashed | never alone |
| G2 | the shape: the assembly (Lean), the sandwich that moves Layer I into G5, the split of the ground field | never alone |
| G3 | the cited inputs as visible hypotheses | never alone |
| G4 | the first conjunct of the main arrow: local uniformization on the open parts of $\mathrm{K3}_m$ | with G7 and G8 at $n = 4$: $\mathrm{Res}(p, 4)$ |
| G5 | through the sandwich (G2.3) and [Tem13], G4 for all $m$ (the main line) | it gives G4; then G7 and G8 remain |
| G6 | the case of defect inside G5 and G4 | as a part of G4 |
| G7 | the second conjunct of the main arrow | with G4 and G8 |
| G8 | the third conjunct of the main arrow | with G4 and G7 |
| G9 | a second path to resolution over perfect fields; G0 over fields of finite $p$-degree by G7.4 | if G9.4 and G9.5 hold for all $n$ |
| G10 | a third path, which does not use patching | if an invariant drops in every dimension |
| G11 | tests, and a candidate measure for G5 | only through G5 or G10 |

**Remark 0.5.1 (the bottleneck).** The plan puts G5, the step by a $p$-th root, before the other open targets, because every route to G0 in the project notes goes through it. This is a thesis of the plan [U]. It is not a theorem. What is proved is narrower: G2.3 (open in Lean, paper [U]) and [Tem13] reduce Layer I in each dimension to G5 in that dimension, and the complete part of each cell is cited from [KK09, Theorem 1.5]. Chapter 2, Section 2.3, states the sandwich.

### The milestones

There are twelve milestones, G0 to G11, with the same titles and numbers in tamnd/singularity-lean and tamnd/singularity-handbook. G12 is reserved and has no milestone. The size counts Lean, handbook and research work together, in person weeks (pw).

| Milestone | Phases | Size (pw) | Needs |
|---|---|---|---|
| G0. Resolution in every dimension | 0 to the end | 2, then upkeep | none |
| G1. Faithful statements and infrastructure | 0, 1, 3, 4, 5, 6 | 60 to 100 | none |
| G2. Reductions | 1, 2, 3 | 6 to 9 | G1 (Phase 0) |
| G3. Known inputs | 1 | 1 | G1 (Phase 0) |
| G4. Layer I | 1, 2, 4, 5, 6 | 25 to open ended | G2, G5 |
| G5. The degree p step | 2, 4 | 20 to 30 | G2.3 |
| G6. Defect | 5 | 10 to 16 | G4 (the corank one interface) |
| G7. Ground field | 1, 3 | 5 to 7 | G2.7 |
| G8. Patching | 5, 6 | 20 to 33 | G1.3 |
| G9. Descent and alterations | 3, 4 | 6 to 10 | G1 |
| G10. Invariants | 3, 4 | 8 to 12 | G1.6 |
| G11. Arcs | 2, 3, 5 | 8 to 12 | none |

G0 is the umbrella. It stays open until the last open target falls.

### The phases

Each phase has a list of active milestones. At the end of a phase each active milestone closes: its planned issues are done or moved to a later phase. G0 stays open.

| Phase | Length [U] | Active milestones | Main content |
|---|---|---|---|
| 0 | 3 weeks | G0, G1 | the manifest, the hashes, the comparator and the docstrings; the index `Targets.lean` with `Singularity.General.G0`; the milestones, labels and tracking issues; the skeleton of this volume and Section 0.1 |
| 1 | 6 weeks | G0, G1, G2, G3, G4, G7 | the statements of the open targets (kernels, parts, ground field); the discriminant G2.6; the known inputs as a Lean structure; the faithfulness review of cells and parts; Chapter 0 in full and Chapters 2, 3 and 4 |
| 2 | 1 quarter | G0, G2, G4, G5, G11 | the degree $p$ step: the sandwich, the end state, the definitions for foliations, the equivalence of towers; research on G5.2 at $m = 4$; an outside reading of T2 and T3; arcs of $z^p = f$; Chapter 5 |
| 3 | 1 quarter | G0, G1, G2, G7, G9, G10, G11 | the bridges B3 to B6; the assembly with split kernels; the Galois half of G7; the test bank; jet counts; the statements for alterations |
| 4 | 2 quarters, three lanes | G0; core lane G5; global lane G4, G9, G10; infrastructure lane G1 | G5.2 past the nilpotent case; the monomial case in dimension 4; the wild and tame split of G9.4; the variants of Section 0.2 |
| 5 | 2 quarters | G0, G1, G4, G6, G8, G11 | defect (G6.1 to G6.3); the tame parts $\mathrm{N}(r, s)$ and the corank one interface; patching in the language of models, and G8.3 at $n = 4$ |
| 6 | open ended | G0, G1, G4, G8 | $\mathrm{K3}_4$, that is, local uniformization on $\mathrm{Z}(2, 2)$, $\mathrm{N}(2, 2)$ and $\mathrm{N}(1, 3)$; patching continued |

The order has three reasons. Phases 0 and 1 make the general targets visible in both repositories, and every later issue cites them. Phase 2 puts G5 before the bridges, because G5 is the bottleneck (Remark 0.5.1) and its statements are short. Phase 3 closes the assembly with split kernels, so that each later proof plugs into G2.1 directly, and it proves the converse bridge B4 before any large proof is merged.

**Remark 0.5.2 (the decision points).** Two phase ends are decision points. At the end of Phase 2, the research on G5.2, the experiment on the degree $p$ step and the first arc table decide whether the main line stays on G5.2. At the end of Phase 3, an experiment on invariants decides the global lane. A decision changes the plan. It does not change a status in the tree.

### The release rule

The two repositories keep their own version lines.

- After every 2 to 4 merged pull requests of the programme, each repository makes a patch release.
- When one or more milestones close, at the end of a phase, both repositories make a minor release on the same day. The two release notes cite each other.
- A patch release does not change a statement. A change to the hashed statement layer waits for a minor release.
- The release note of a minor release starts with one line for each closed milestone, with the status of its target in the tree and the sub-targets that changed status. Each release note says whether G0 changed status.

When a release records a status change, the same day's pull requests update Section 0.3 and the checklist of the G0 tracking issue.

### Nodes with no issue

Some sub-targets have no issue in any phase. The main one for this chapter is G4.9, the monomial Jacobian condition. It has no issue, no Lean module and no chapter, because the method meant to prove it is refuted in part (Section 0.6). Other nodes with no issue get one only when a route needs them, and the issue then goes to the milestone of its top level node.

### Exercises

1. Use the table of Section 0.3 to list the open sub-targets that are on the direct path to $\mathrm{Res}(p, 4)$. Hint: they are the parts of $\mathrm{K3}_4$, $\mathrm{GF}_4$ and $\mathrm{Patch}(p, 4)$.
2. Explain why closing G5 for every $m$ does not close G0. Hint: the main arrow has three conjuncts.
3. Which milestones could change the status of G0 without G8? Hint: read the last column of the first table.

### Status

- This section is a plan. It states no theorem.
- Each length and each size is an estimate [U].
- Remark 0.5.1 is a thesis of the plan [U]. The reduction it uses is G2.3, which is paper [U] and open in Lean.

### Notes and references

- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), arXiv:0804.1554. Cited for the reduction of local uniformization to the inseparable case.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Cited: Theorem 1.5, the complete part of the cells.
