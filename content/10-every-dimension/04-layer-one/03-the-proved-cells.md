---
title: "The proved cells"
nodes: [SG0000001E]
sources: [KK05, Cut20, KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The proved cells

This section collects the parts of Layer I that are known or proved: the cell $(m, 0)$, the cell $(m - 1, 1)$, and the complete part of each cell with $s \ge 2$. This is target G4.1 (the cells with $s \le 1$) and target G4.2 (the complete part) of the plan. For each part we give the result on paper, its status, and its Lean name. The status words are those of Section 0.1. "Cited" means a theorem of the literature. "A result of this project, no outside reading" means a complete written proof of this project that no expert outside the project has read. "A claim" means a written proof of this project that this handbook does not yet count as proved. Under the policy of Volume 9, Theorem 13.9.7, a result with no outside reading does not close a kernel on paper. The Lean proofs are on the main branch of tamnd/singularity-lean. No reader outside the project has checked them. We did not run Lean for this section.

We keep the Setting of Section 4.1.

### The cell (m, 0)

**Theorem 4.3.1 (the Abhyankar cell).** Let $m \ge 1$, and let $\nu$ be in the cell $(m, 0)$ of a function field $F/k$ of dimension $m$. Then $\nu$ has local uniformization.

Status: cited [KK05, Theorem 1.1]. Over each field, not only over algebraically closed fields, it is [Cut20, Theorem 1.1] (Volume 9, Theorem 13.7.8). Volume 9, Theorem 13.7.5, gives a second proof over an algebraically closed field. That proof is a result of this project with no outside reading.

Lean: `Singularity.localUniformizationCellAlgClosed_abhyankar_holds p m`, a proof of `Singularity.LocalUniformizationCellAlgClosed p m 0` for each prime $p$ and each $m$, with no hypothesis (tamnd/singularity-lean#728). Its proof follows Volume 9, Theorem 13.7.5. It does not use the cited theorems [KK05] and [KK09].

By Lemma 4.1.2, part 3, the cell $(m, 0)$ is the class of Abhyankar valuations of rank one with residue field $k$. So Theorem 4.3.1 is a case of the theorem of Knaf and Kuhlmann on Abhyankar places, which is target G3.4 of the plan.

### The cell (m - 1, 1)

The three parts of the cell $(m - 1, 1)$ are treated by Targets T1, T2 and T3 of Volume 9. Each target is stated for each rational rank. We state them in the notation of this chapter.

**Theorem 4.3.2 (Target T1, the finitely generated part).** Let $m \ge 2$, and let $\nu$ be in the finitely generated part of the cell $(m - 1, 1)$, that is $\Gamma \cong \mathbb{Z}^{m - 1}$. Then $\nu$ has local uniformization.

Status: on paper, Volume 9, Theorem 4.1.1, with $n = m$. It is a result of this project with cited input. No expert outside the project has read it.

Lean: `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds p (m - 1)`, a proof of `Singularity.LocalUniformizationDefectOneFinitelyGenerated p (m - 1)` for each prime $p$ (tamnd/singularity-lean#667).

**Theorem 4.3.3 (Target T2, the tame part).** Let $m \ge 2$, and let $\nu$ be in the tame part of the cell $(m - 1, 1)$, that is $\Gamma$ is not finitely generated and $e(\Gamma) = m - 1$. Then $\nu$ has local uniformization.

Status: on paper, Volume 9, Theorem 5.1.1, with $m - 1$ in place of $m$. The handbook labels it a claim: it has a written proof of this project, no expert outside the project has read it, and the handbook does not count it as proved (Volume 9, Section 14.11 and Theorem 13.9.7).

Lean: `Singularity.T2Proof.localUniformizationTameCorankOne_holds p (m - 1)`, a proof of `Singularity.LocalUniformizationTameCorankOne p (m - 1)` for each prime $p$ (tamnd/singularity-lean#698).

**Theorem 4.3.4 (Target T3, the wild part).** Let $m \ge 2$, and let $\nu$ be in the wild part of the cell $(m - 1, 1)$, that is $\Gamma$ is not finitely generated and $e(\Gamma) < m - 1$. Then $\nu$ has local uniformization.

Status: on paper, Volume 9, Theorem 7.14.1, part 1, with $m - 1$ in place of $m$. It is a result of this project with a complete written proof. No expert outside the project has read it yet.

Lean: `Singularity.T3Main.localUniformizationWildCorankOne_holds p (m - 1)`, a proof of `Singularity.LocalUniformizationWildCorankOne p (m - 1)`.

The proofs of Theorems 4.3.2 to 4.3.4 are long, and they are in Volume 9, Chapters 4 to 7. We do not repeat them. The next statement puts the three parts together. Its proof is short, and it uses only the trichotomy.

**Theorem 4.3.5 (the cell $(m - 1, 1)$ and the kernel $\mathrm{K2}_m$).** Let $m \ge 2$.

1. Theorems 4.3.3 and 4.3.4 give $\mathrm{K2}_m(p)$.
2. Theorems 4.3.2, 4.3.3 and 4.3.4 give local uniformization for each valuation in the cell $(m - 1, 1)$, over each algebraically closed field $k$ of characteristic $p$.

Status: proved, elementary given Theorems 4.3.2 to 4.3.4. It is Volume 9, Proposition 14.11.5. On paper the inputs have the status above. So on paper $\mathrm{K2}_m(p)$ is open for each $m \ge 4$ under the policy of Volume 9, Theorem 13.9.7, and this theorem reduces it to Volume 9, Theorems 5.1.1 and 7.14.1. In Lean the whole cell is proved, with no open input.

Lean: part 1 is `Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds p (m - 1) hp`, also stated as `Singularity.General.kernelTwoInDim_holds hp m` (tamnd/singularity-lean#1259), and part 2 is `Singularity.T3KernelTwo.localUniformizationCellAlgClosed_defectOne_holds p (m - 1) hp`, with `hp : p.Prime` (tamnd/singularity-lean#1094).

*Proof.* Let $F/k$ be a function field of dimension $m$, and let $\nu$ be in the cell $(m - 1, 1)$. By Theorem 4.1.8, part 1, $\nu$ lies in exactly one of the finitely generated part, the tame part and the wild part. In each case one of Theorems 4.3.2 to 4.3.4 applies. This gives part 2. By Lemma 4.2.2, part 1, the valuations in the hypotheses of $\mathrm{K2}_m(k)$ are the valuations of the tame part and of the wild part, and Theorems 4.3.3 and 4.3.4 cover them. This holds for each algebraically closed field $k$ of characteristic $p$. This gives part 1. $\square$

**Corollary 4.3.6 (the cells with $s \le 1$).** Let $m \ge 1$. Each valuation in the cell $(m, 0)$ or $(m - 1, 1)$ of a function field of dimension $m$ over $k$ has local uniformization. This is target G4.1 of the plan.

Status: proved, given Theorems 4.3.1 and 4.3.5. On paper it has the status of its inputs: Theorem 4.3.1 is cited, Target T1 and Target T3 are results of this project with no outside reading, and Target T2 is a claim.

Lean: `Singularity.T0OpenInDim.localUniformizationCellAlgClosed_of_le_one hp`, with `hp : p.Prime` and a hypothesis `s ≤ 1`. It proves `Singularity.LocalUniformizationCellAlgClosed p r s` for each $r$ and each $s \le 1$. Because of it, the cells with $s \le 1$ are not hypotheses of the main arrow in Lean (Section 0.1, Theorem 0.1.4).

*Proof.* For $m = 1$ the only cell is $(1, 0)$, and Theorem 4.3.1 applies. For $m \ge 2$, Theorem 4.3.1 gives the cell $(m, 0)$ and Theorem 4.3.5, part 2, gives the cell $(m - 1, 1)$. $\square$

**Example 4.3.7 (dimension 5, the wild part of the cell $(4, 1)$).** Let $\alpha = 2^{1/4} \in \mathbb{R}$. The polynomial $X^4 - 2$ is irreducible over $\mathbb{Q}$ by the criterion of Eisenstein at 2, so $1, \alpha, \alpha^2, \alpha^3$ are linearly independent over $\mathbb{Q}$. Volume 9, Corollary 6.10.17, with $m = 4$ and the numbers $\alpha, \alpha^2, \alpha^3$, gives a field $F = k(x_1, x_2, x_3, x_4, t)$ of dimension 5 with a valuation of rank one, residue field $k$ and value group
$$\Gamma = \mathbb{Z}[1/p] \oplus \mathbb{Z}\alpha \oplus \mathbb{Z}\alpha^2 \oplus \mathbb{Z}\alpha^3 \subseteq \mathbb{R}.$$
The rational rank is 4, so $\nu$ is in the cell $(4, 1)$. The group contains $\mathbb{Z}[1/p]$, so it is not finitely generated (a finitely generated subgroup of $\mathbb{Q}$ is cyclic). Since $p$ is a unit in $\mathbb{Z}[1/p]$, $e(\Gamma) = 0 + 3 = 3 < 4$. So $\nu$ is in the wild part, and it is a valuation of $\mathrm{K2}_5(k)$. Theorem 4.3.4 covers it, and in Lean it is covered by `Singularity.T3Main.localUniformizationWildCorankOne_holds p 4`. Corollary 6.10.17 is a claim of Volume 9 with a written proof, so this example has that status. It is Volume 9, Example 14.11.13, which also gives a direct argument for this field.

### The complete part

**Theorem 4.3.8 (the complete part, Knaf and Kuhlmann [KK09, Theorem 1.5]).** Let $\nu$ be a valuation of a function field $F/k$ of rank one with $d = 0$, such that $(F, \nu)$ is in the complete case. Then $\nu$ has local uniformization. In particular local uniformization holds on the complete part of each cell $(r, s)$ with $s \ge 2$. This is target G4.2 of the plan.

Status: cited [KK09, Theorem 1.5] (Volume 9, Theorem 13.8.2). The step from the cited theorem to local uniformization is below. It is Volume 9, Corollary 13.8.6, written there for dimension 4. Its proof does not use the dimension.

Lean: the cited statement is `Singularity.LocalUniformizationCompleteCase p`. It is a definition of type `Prop`, and Lean does not prove it. Theorem 4.3.9 gives the part that Lean proves.

*Proof.* Let $F_0$ be as in Definition 4.1.5. We check the hypotheses of [KK09, Theorem 1.5] with $K = k$ and $P$ the place of $\nu$. The field $F$ lies in the completion of $F_0$, because $F_0$ is dense in $F$. The place $P|_{F_0}$ is an Abhyankar place of $F_0/k$. The valuation is trivial on $k$, so $vk = 0$, and $P|_k$ is the identity of $k$. The group $vF_0/vk = \nu(F_0^\times) = \Gamma$ is $\mathbb{Z}^r$ by Proposition 4.1.6, part 1, so it is torsion free. The residue field of $F_0$ lies between $k$ and $\kappa_\nu = k$, so it is $k$, and the extension $F_0P/k$ is separable. So [KK09, Theorem 1.5] says that $P$ is strongly smoothly $k$-uniformizable. A smooth center is regular, so $\nu$ has local uniformization (Volume 9, the paragraph after Theorem 13.8.2). $\square$

**Theorem 4.3.9 (Target T4, the closure of the first level).** Let $(F, x, t_1)$ be in the setting of Target T4 (Volume 9, Definition 8.1.1), with $x = (x_1, \dots, x_r)$ and $\operatorname{trdeg}_k F = r + s$, $s \ge 1$. So $\nu$ has rank one, the values of $x_1, \dots, x_r$ are linearly independent over $\mathbb{Q}$, and $F$ lies in the closure of the first level $k(x, t_1)$, with $t_1$ in a valued field over $F$. Then $\Gamma \cong \mathbb{Z}^r$, $\nu$ is in the cell $(r, s)$, and $\nu$ has local uniformization. If $s \ge 2$, then $\nu$ is in the complete part or in $\mathrm{Z}(r, s)$.

Status: on paper, Volume 9, Theorem 8.1.2 and Corollary 8.1.3, a result of this project with no outside reading. The last claim is elementary (Volume 9, Proposition 14.11.7, part 1). The plan lists Target T4 under target G4.2 as the case "complete over the first level". We do not know whether some field of Target T4 lies in a part $\mathrm{Z}(r, s)$ (Volume 9, Remark 8.1.6 and the paragraph after Proposition 14.11.7). So Target T4 gives a class of valuations with local uniformization inside the union of the complete part and $\mathrm{Z}(r, s)$, and it does not cover the whole complete part.

Lean: `Singularity.T4Final.localUniformizationCompleteFirstLevelClosure_holds p`, a proof of `Singularity.T4ClosureForm.LocalUniformizationCompleteFirstLevelClosure p` for each $p$, with the dimension $r + s$ as a parameter.

*Proof.* By Volume 9, Theorem 8.1.2, part 1, $\Gamma \cong \mathbb{Z}^r$ and the residue field of $F$ is $k$, so $d = 0$, and $\nu$ has rank one by Volume 9, Definition 8.1.1. So $\nu$ is in the cell $(r, s)$, and Volume 9, Theorem 8.1.2, gives local uniformization. If $s \ge 2$, the group is finitely generated, so Theorem 4.1.8, part 2, puts $\nu$ in the complete part or in $\mathrm{Z}(r, s)$. $\square$

So in Lean the complete part is a cited statement, and Target T4 is proved. Target G4.2 of the plan has a further step: a Lean proof of the whole complete part from Target T4 and the towers of Target T9, in place of the citation. It is not done.

**Remark 4.3.10 (the complete part in the Lean main arrow).** In Lean the main arrow `Singularity.T0OpenInDim.resolutionInDim_of_openKernelsInDim` (Section 0.1, Theorem 0.1.4) has a field `cell` that asks for local uniformization on the whole cell $(r, s)$ with $s \ge 2$. That field contains both $\mathrm{K3}_m$ and the complete part, which is known. The file `Singularity/General/G4LayerI/Kernels.lean` (tamnd/singularity-lean#1259) names this field: `Singularity.General.t0OpenKernelsInDim_iff` writes `cell` as `Singularity.General.CellsTwoLeInDim p m` for $4 \le m \le n$, and `Singularity.General.kernelThreeInDim_iff_cellsTwoLeInDim` proves that `CellsTwoLeInDim p m` is equivalent to `KernelThreeInDim p m`, given the cited complete case `Singularity.LocalUniformizationCompleteCase p`. The plan has a further item, issue G4-4: a form of the arrow whose hypothesis is $\mathrm{K3}_m(p)$ itself, with the complete part as a named known input. This is risk R6 of the plan. With it, the open hypotheses of the arrow in Lean are exactly $\mathrm{K3}_m(p)$, $\mathrm{GF}_m(p)$ and $\mathrm{Patch}(p, n)$, as on paper.

Status: a description of Lean statements and of a planned issue. It adds no claim.

### The table

**Remark 4.3.11 (the state of the parts of dimension $m$).** Let $m \ge 4$. The table gives the state of each part of each cell of dimension $m$.

| Cell | Part | On paper | In Lean |
|---|---|---|---|
| $(m, 0)$ | the cell | cited: [KK05, Theorem 1.1], [Cut20, Theorem 1.1] | proved: `Singularity.localUniformizationCellAlgClosed_abhyankar_holds p m` |
| $(m - 1, 1)$ | finitely generated | Target T1: a result of this project, no outside reading | proved: `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds p (m - 1)` |
| $(m - 1, 1)$ | tame | Target T2: a claim | proved: `Singularity.T2Proof.localUniformizationTameCorankOne_holds p (m - 1)` |
| $(m - 1, 1)$ | wild | Target T3: a result of this project, no outside reading | proved: `Singularity.T3Main.localUniformizationWildCorankOne_holds p (m - 1)` |
| $(r, m - r)$, $1 \le r \le m - 2$ | complete | cited: [KK09, Theorem 1.5] | cited: `Singularity.LocalUniformizationCompleteCase p`, not proved |
| $(r, m - r)$, $2 \le r \le m - 2$ | $\mathrm{Z}(r, m - r)$ | open, part of $\mathrm{K3}_m$ | open: `Singularity.LocalUniformizationNotCompleteCell p r (m - r)` |
| $(r, m - r)$, $1 \le r \le m - 2$ | $\mathrm{N}(r, m - r)$ | open, part of $\mathrm{K3}_m$ | open: the same statement |

So in each dimension $m \ge 4$ the cells $(m, 0)$ and $(m - 1, 1)$ are proved in Lean with no open input, and on paper they rest on cited results and on Targets T1, T2 and T3. In each cell with $s \ge 2$ only the complete part is covered, and it is cited.

Status: a summary of Theorems 4.3.1 to 4.3.8 and of Section 4.4 with their status. Target T4 (Theorem 4.3.9) is not in the table, because we do not know which parts its fields meet. It adds no claim. It is Volume 9, Remark 14.11.6.

**Remark 4.3.12 (the next step for the cells with $s \le 1$).** In Lean the cells with $s \le 1$ are done. On paper the open step is an outside reading. The plan has issue G4.1-1 for Phase 2: a referee style reading of Volume 9, Theorems 5.1.1 and 7.14.1. Until such a reading, this handbook does not count $\mathrm{K2}_m(p)$ as proved on paper for $m \ge 4$.

Status: a plan item. It adds no claim.

### Exercises

1. Let $\nu$ be in the cell $(2, 1)$ of a function field of dimension 3. Which of Theorems 4.3.2 to 4.3.4 applies when $\Gamma = \mathbb{Z}[1/\ell] \oplus \mathbb{Z}\sqrt 2$ with $\ell \ne p$ a prime, and when $\Gamma = \mathbb{Z}[1/p] \oplus \mathbb{Z}\sqrt 2$? Hint: compute $e(\Gamma)$.
2. In the proof of Theorem 4.3.8, explain why the residue field of $F_0$ is $k$ without Proposition 4.1.6. Hint: $k \subseteq F_0P \subseteq \kappa_\nu$.
3. Show that Example 4.1.10 and Example 4.1.11 are covered by Theorem 4.3.8.
4. Show that Theorem 4.3.5, part 2, with $m = 4$ is the statement that the cell $(3, 1)$ of dimension 4 is proved in Lean. Write the Lean name with its arguments.
5. Read the statement `Singularity.T0OpenInDim.localUniformizationCellAlgClosed_of_le_one`. Which two Lean theorems does its proof use for $s = 0$ and for $s = 1$?
6. Explain why the table of Remark 4.3.11 has no row for $\mathrm{Z}(1, m - 1)$. Hint: Theorem 4.1.8, part 3.

### What this section does not prove

- It does not prove $\mathrm{K3}_m(p)$ for any $m \ge 4$, or local uniformization on any part $\mathrm{Z}$ or $\mathrm{N}$.
- It does not close $\mathrm{K2}_m(p)$ on paper. Target T2 is a claim, and Targets T1 and T3 have no outside reading. Lean proves the cells with $s \le 1$.
- It does not repeat the proofs of Targets T1, T2 and T3, and it did not read them again for this section.
- It does not give a Lean proof of the whole complete part. Lean cites it.

### Status

- Theorem 4.3.1 is cited [KK05, Theorem 1.1] [Cut20, Theorem 1.1], and proved in Lean.
- Theorem 4.3.2 (Target T1) is a result of this project with no outside reading. Theorem 4.3.3 (Target T2) is labelled a claim by the handbook. Theorem 4.3.4 (Target T3) is a result of this project with a complete written proof and no outside reading. All three are proved in Lean.
- Theorem 4.3.5 and Corollary 4.3.6 are proved here, given Theorems 4.3.1 to 4.3.4, and proved in Lean.
- Theorem 4.3.8 is cited [KK09, Theorem 1.5]. The step to local uniformization is proved here. In Lean it is a cited statement.
- Theorem 4.3.9 (Target T4) is a result of this project with no outside reading, and it is proved in Lean. Its fields lie in the complete part or in a part $\mathrm{Z}$, and we do not know which.
- Example 4.3.7 has the status of Volume 9, Corollary 6.10.17, a claim.
- Remarks 4.3.10 to 4.3.12 add no claim.

### Notes and references

- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS 38 (2005). Used: Theorem 1.1, the cell $(m, 0)$, in Theorem 4.3.1.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022). Used: Theorem 1.1, the cell $(m, 0)$ over each field, in Theorem 4.3.1.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: Theorem 1.5, the complete case, in Theorem 4.3.8.
- The other inputs are sections of this handbook: Volume 9, Theorems 4.1.1, 5.1.1, 7.14.1, 8.1.2 and 13.7.5, Remark 8.1.6, Sections 13.8, 13.9 and 14.11, and Section 0.1 of this volume.
