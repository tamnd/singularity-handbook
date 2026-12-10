---
title: "The formal proof"
nodes: []
sources: [Lip78, CP08, CP19, KK05, KK09, Cut20, NS14]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The formal proof

This section describes the Lean form of Chapter 13 in the project tamnd/singularity-lean. The Lean work on the chapter is Target T6, and its tracking issue is tamnd/singularity-lean#687. The section has six parts. The first part is a guide to the Lean definitions that a reader meets, with the file of each (Definitions 13.12.1 to 13.12.7). The second part is a table of the numbered statements of Sections 13.1 to 13.11 that have a Lean form, with the Lean name, the file and the state of each. The third part lists the cited and the open hypotheses, with their sources. The fourth part gives the main theorems as they are on the main branch now (Theorems 13.12.10 and 13.12.12, Corollary 13.12.13), and the final forms of box A7 (Remark 13.12.14). The fifth part is about the axioms, and it says how a reader runs the check. The sixth part explains what a Lean proof of a theorem with a hypothesis means. Lean does not prove local uniformization in dimension 4. The main theorems have the open kernels K2 and K3 and the open step from algebraically closed fields among their hypotheses, so they are reductions, and Section 13.11 says why each open hypothesis is hard. Lean now proves the Lean form of K2 (tamnd/singularity-lean#1094), and the forms of the main theorems in `Valuation/T3KernelTwo.lean` do not have K2 as a hypothesis. On paper K2 stays open (Section 2.7).

All boxes of tamnd/singularity-lean#687 are now on the main branch. The kernels K2 and K3 and the step from algebraically closed fields to all fields are not boxes. K3 and the step stay open, and the main theorems take them as hypotheses. Lean proves K2 from the Lean proofs of Targets T2 and T3 with `Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds` (tamnd/singularity-lean#1094). The proof of Target T3 is a result of this project that no reader outside the project has checked, so on paper K2 stays open (Section 2.7).

### Conventions

The state that this section describes is the commit `21693eb` of the branch `main` of tamnd/singularity-lean, of 2026-12-03, after the pull requests #691 (boxes B2 and B3), #693 (box B1) and #703 (boxes B0 and B10). The later commits up to the release 0.5.2 (#707) do not change the files of Target T6. The two rows on the property M of Target T1 were read from main after #712 (release 0.5.3), which adds `Valuation/T1PropertyM.lean`. The rows of boxes B4, B6 with A3, and B8 with A5 were read from main after #710, #716 and #728, at the commit `8d1c346`. The rows of boxes B5 and A1 were read from main after #735, at the commit `388f13d`. The rows of boxes B7 with A4, A7, and B9 with A6 were read from main after #738, #808 and #810, at the commit `05e7fa7`. The rows of `Valuation/T3KernelTwo.lean` were read from main after #1094, at the commit `583712f`. A number like #703 is a pull request of tamnd/singularity-lean. A file `Valuation/T6Statements.lean` is the file `Singularity/Valuation/T6Statements.lean` of that project. Each Lean name is written with its full namespace.

Each Lean statement in this section has one of four states.

- *Proved on main.* The statement and its proof are on the main branch, with no `sorry` and no new axiom. A proved theorem can have hypotheses. Then the text lists them, and Lean proves only the implication. For a definition, "proved on main" means that the definition is on the main branch and Lean accepts it.
- *Cited hypothesis.* A definition of type `Prop` on the main branch that states a theorem of the literature. Lean has no proof of it. A theorem that uses it takes it as a hypothesis.
- *Open hypothesis.* A definition of type `Prop` on the main branch that states an open problem. Lean has no proof of it, and nobody has one.
- *In progress (tamnd/singularity-lean#687).* The name is planned in tamnd/singularity-lean#687, and it is not on the main branch. Its exact form can change.

Lean writes valuations multiplicatively. The value group of a valuation ring `V` is the group of units `V.ValueGroupˣ`, the trivial subgroup $0$ of this chapter is `⊥`, and a smaller value means a nearer point. The rank of $\nu$ is the Krull dimension `ringKrullDim V` of its valuation ring. The rational rank and the residue transcendence degree are cardinals in Lean. The statements are universe polymorphic: the fields `k` and `K` are in a fixed universe `Type u`, and a name with `.{u}` is the statement for that universe.

The referee passes tamnd/singularity-handbook#772, #773 and #775 brought the Lean lines of Sections 13.2 to 13.11 up to the state of this section. The Lean lines of Section 13.1 are also up to date. Remark 13.12.9 gives the one difference in the cell $(4, 0)$ between the two forms of the main theorem on the main branch. Where a Lean line of Sections 13.1 to 13.11 differs from this section, this section gives the state on the main branch.

The boxes of tamnd/singularity-lean#687 are in this state.

- On the main branch: boxes B1, B2 and B3 (#693, #691), the dimension formulas and the coarsening. Boxes B0 and B10 (#703), the statements and the table. Box B4 (#710), the gluing lemma, Lemma 13.5.2. Boxes B8 and A5 (#716), parts 1 and 3 of Proposition 13.8.3 and the complete parts of the cells $(2, 2)$ and $(1, 3)$, with the cited complete case [KK09] as a hypothesis. Boxes B6 and A3 (#728), the cell $(n, 0)$ over an algebraically closed field of characteristic $p > 0$, with no hypothesis (Theorem 13.7.5). Boxes B5 and A1 (#735), the reduction to rank one: Proposition 13.5.5, Theorem 13.5.6, Corollaries 13.5.7 and 13.5.8, and arrow (a) in the form `Singularity.RankOneReductionInDim`. Boxes B7 and A4 (#738), the cell $(n, 0)$ over a perfect field from the theorem [KK05], with no hypothesis since #2898, and over each field from the cited theorem [Cut20]. Boxes B9 and A6 (#810), the finitely generated part of the cell $(3, 1)$ from Target T1, and the reduction of K2 to Targets T2 and T3. Box A7 (#808), arrow (a) over one fixed field and the final forms (Remark 13.12.14).
- Open, and not a box: the kernel K3 and the step from algebraically closed fields to all fields, `Singularity.LocalUniformizationOfAlgClosedFour`. Nobody has a proof of them.
- Not a box, proved in Lean, open on paper: the kernel K2. Lean proves it in `Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds` (#1094), from Targets T2 and T3.

### The definitions

**Definition 13.12.1 (local uniformization in Lean).** Let $F/k$ be a function field, and let $\nu$ be a valuation of $F/k$ with valuation ring $V$. In Lean, the function field is `K`, and `V : ValuationSubring K` contains the image of `k`. The valuation has *local uniformization* if for each finite set $s \subseteq V$ there is an affine model $A \subseteq V$ that contains $s$ such that the localization of $A$ at the center of $\nu$ is a regular local ring:

```lean
def HasRegularCenter (V : ValuationSubring K) (S : Set K) : Prop :=
  ∃ (A : Subalgebra k K) (h : ∀ a : A, (a : K) ∈ V), IsAffineModel A ∧ S ⊆ (A : Set K) ∧
    IsRegularLocalRing (Localization.AtPrime (valuationCenter V A h))

def HasLocalUniformization (V : ValuationSubring K) : Prop :=
  ∀ s : Finset K, (∀ x ∈ s, x ∈ V) → HasRegularCenter k V s
```

This is the affine form of Section 13.1 (Volume 3, Proposition 4.1.6). The center `valuationCenter V A h` is the prime $\mathfrak{m}_\nu \cap A$. An affine model `IsAffineModel A` is a finitely generated $k$-subalgebra of $K$ with fraction field $K$.

Status: a definition. Proved on main.

Lean: `Singularity.HasLocalUniformization`, with `Singularity.HasRegularCenter`, `Singularity.IsAffineModel` and `Singularity.valuationCenter`, in the file `Statements/LocalUniformization.lean`.

**Definition 13.12.2 (the statements $\mathrm{LU}(p, n)$ in Lean).** The statement $\mathrm{LU}(p, n)$ of Definition 13.1.1 and its form over algebraically closed fields are:

```lean
def LocalUniformizationInDim (p n : ℕ) : Prop :=
  ∀ (k K : Type u) [Field k] [CharP k p] [Field K] [Algebra k K], IsFunctionField k K →
    Algebra.trdeg k K = n → ∀ (V : ValuationSubring K) [Algebra k V] [IsScalarTower k V K],
      HasLocalUniformization k V

def LocalUniformizationAlgClosedInDim (p n : ℕ) : Prop :=
  ∀ (k K : Type u) [Field k] [IsAlgClosed k] [CharP k p] [Field K] [Algebra k K],
    IsFunctionField k K → Algebra.trdeg k K = n →
      ∀ (V : ValuationSubring K) [Algebra k V] [IsScalarTower k V K], HasLocalUniformization k V
```

The second statement has the extra instance `[IsAlgClosed k]`, so it asks less. The statement $\mathrm{LU}(p, 4)$ for each prime $p$ is `LocalUniformizationFour`, Conjecture 2.3.1 of this volume. It is open.

Status: three definitions. Proved on main. `Singularity.LocalUniformizationFour` is the open statement of the milestone, and no theorem on main proves it.

Lean: `Singularity.LocalUniformizationInDim` and `Singularity.LocalUniformizationFour` in `Statements/LocalUniformization.lean`. `Singularity.LocalUniformizationAlgClosedInDim` in `Valuation/T6Statements.lean` (#703).

**Definition 13.12.3 (the invariants in Lean).** The rational rank $r$ and the residue transcendence degree $d$ of Definition 13.1.2 are:

```lean
noncomputable def rationalRank (V : ValuationSubring K) : Cardinal :=
  Module.rank ℚ (ℚ ⊗[ℤ] Additive V.ValueGroupˣ)

noncomputable def residueTrdeg (V : ValuationSubring K) [Algebra k V] : Cardinal :=
  Algebra.trdeg k (ResidueField V)
```

The rational rank is the dimension of $\Gamma \otimes_\mathbb{Z} \mathbb{Q}$ over $\mathbb{Q}$. The word `Additive` turns the multiplicative group of values into an additive group, so that the tensor product makes sense.

Status: two definitions. Proved on main.

Lean: `Singularity.rationalRank` and `Singularity.residueTrdeg` in `Valuation/LocalUniformizationCells.lean`.

**Definition 13.12.4 (the cells in Lean).** The cell $(r, s)$ of Definition 13.1.4 over the algebraically closed fields of characteristic $p$ is:

```lean
def LocalUniformizationCellAlgClosed (p r s : ℕ) : Prop :=
  ∀ (k K : Type u) [Field k] [IsAlgClosed k] [CharP k p] [Field K] [Algebra k K],
    IsFunctionField k K → Algebra.trdeg k K = (r + s : ℕ) →
      ∀ (V : ValuationSubring K) [Algebra k V] [IsScalarTower k V K],
        ringKrullDim V = 1 → residueTrdeg k V = 0 → rationalRank V = r →
          HasLocalUniformization k V
```

The three conditions on `V` are: the rank is 1, $d = 0$, and the rational rank is $r$. Then $s = n - r$ is the transcendence defect, because $n = r + s$. The form `LocalUniformizationCell` over each field of characteristic $p$ is the same without `[IsAlgClosed k]`.

Status: a definition. Proved on main.

Lean: `Singularity.LocalUniformizationCellAlgClosed` in `Valuation/T6Statements.lean` (#703). `Singularity.LocalUniformizationCell`, `Singularity.LocalUniformizationAbhyankarCell` and `Singularity.LocalUniformizationDefectOneCell` in `Valuation/LocalUniformizationCells.lean`.

**Definition 13.12.5 (the reduction to rank one in Lean).** Arrow (a) of Section 13.5 has two Lean forms. The first one is over all fields of characteristic $p$:

```lean
def LocalUniformizationRankOneInDim (p n : ℕ) : Prop :=
  ∀ (k K : Type u) [Field k] [CharP k p] [Field K] [Algebra k K], IsFunctionField k K →
    Algebra.trdeg k K = n → ∀ (V : ValuationSubring K) [Algebra k V] [IsScalarTower k V K],
      ringKrullDim V = 1 → HasLocalUniformization k V

def RankOneReductionInDim (p n : ℕ) : Prop :=
  (∀ m ≤ n, LocalUniformizationRankOneInDim.{u} p m) → LocalUniformizationInDim.{u} p n
```

The second one fixes the ground field `k`:

```lean
def RankOneReductionOverField (k : Type u) [Field k] (n : ℕ) : Prop :=
  (∀ (K : Type u) [Field K] [Algebra k K], IsFunctionField k K → Algebra.trdeg k K ≤ n →
    ∀ (V : ValuationSubring K) [Algebra k V] [IsScalarTower k V K], ringKrullDim V = 1 →
      HasLocalUniformization k V) →
  ∀ (K : Type u) [Field K] [Algebra k K], IsFunctionField k K → Algebra.trdeg k K = n →
    ∀ (V : ValuationSubring K) [Algebra k V] [IsScalarTower k V K], HasLocalUniformization k V
```

`RankOneReductionInDim p n` is a close form of Corollary 13.5.8. The main theorem uses `RankOneReductionOverField k 4` for each algebraically closed field `k` of characteristic $p$, because the table gives the cells only over algebraically closed fields. Both statements are theorems of the literature [NS14, Theorem 1.1], and Section 13.5 proves arrow (a) on paper.

Status: definitions. Proved on main. Lean proves the first statement for each $p$ and $n$, with no hypothesis: `Singularity.T6RankReduction.rankOneReductionInDim_holds` (box A1, #735). Its proof is a strong induction on $n$, with Proposition 13.5.5 (box B5) in each step. The step of the proof works over one fixed field. The theorem `Singularity.T6RankReduction.hasLocalUniformization_of_ringKrullDim_eq_one_imp` takes $\mathrm{LU}(p, m)$ for each $m < n$, over all fields of characteristic $p$, and local uniformization of the valuations of rank one of one function field $K/k$. It gives local uniformization of each valuation of $K/k$. For $n = 4$ and $p$ prime, Lemma 13.6.1, Proposition 13.6.2 and the cited Theorems 13.6.5 and 13.6.6 give $\mathrm{LU}(p, m)$ for each $m < 4$ (Lean: `Singularity.localUniformizationInDim_lt_four`). So `RankOneReductionOverField k 4` follows from the fields `two` and `three` of the table, for each field $k$ of characteristic $p$ (Exercise 8). Box A7 (#808) proves this step in Lean. The theorem `Singularity.T6Proof.rankOneReductionOverField_of_lt` takes $\mathrm{LU}(p, m)$ for each $m < n$ and gives `RankOneReductionOverField k n` for each field `k` of characteristic $p$. The theorem `Singularity.T6Proof.rankOneReductionOverField_four` takes the cited statements `Singularity.LocalUniformizationTrdegTwo` and `Singularity.localUniformization_three` and a prime $p$, and gives `RankOneReductionOverField k 4` for each field `k` of characteristic $p$.

Lean: `Singularity.LocalUniformizationRankOneInDim` and `Singularity.RankOneReductionInDim` in `Valuation/LocalUniformizationCells.lean`. `Singularity.RankOneReductionOverField` in `Valuation/OpenCaseRankOne.lean`. `Singularity.T6Proof.rankOneReductionOverField_of_lt` and `Singularity.T6Proof.rankOneReductionOverField_four` in `Valuation/T6Proof.lean` (#808).

**Definition 13.12.6 (the complete case in Lean).** The complete case of Definition 13.8.1 is:

```lean
def IsCompleteCase (V : ValuationSubring K) [Algebra k V] : Prop :=
  ∃ F₀ : IntermediateField k K, DenseSubfield V.valuation F₀.toSubfield ∧
    rationalRank V + residueTrdeg k V = Algebra.trdeg k F₀
```

The field $F_0$ is an intermediate field of $K/k$, and `DenseSubfield` says that $F_0$ is dense in $K$ for $\nu$: for each $z \in K$ and each $y \ne 0$ there is $x \in F_0$ with $\nu(z - x) > \nu(y)$. A dense subfield has the same value group and the same residue field as $K$ (Lemma 3.45.5, part 2). So the equation says that $\nu|_{F_0}$ is an Abhyankar valuation of $F_0/k$. The intermediate field $F_0$ is finitely generated over $k$, because each intermediate field of a finitely generated field extension is finitely generated. So $F_0$ is a subfunction field, as in Definition 13.8.1 (Exercise 3).

Status: a definition. Proved on main.

Lean: `Singularity.IsCompleteCase` in `Valuation/T6Statements.lean` (#703), with `Singularity.DenseSubfield` in `Valuation/DenseSubfield.lean`.

**Definition 13.12.7 (the table in Lean).** The structure that collects the cited and the open parts of Theorem 13.1.7 is:

```lean
structure T6CellTableFour : Prop where
  /-- The theorem of Lipman in transcendence degree 2 over each field (cited). -/
  two : LocalUniformizationTrdegTwo.{u}
  /-- The theorem of Cossart and Piltant in transcendence degree 3 (cited). -/
  three : localUniformization_three.{u}
  /-- The complete case [KK09, Theorem 1.5] over an algebraically closed field (cited). -/
  complete : ∀ p : ℕ, p.Prime → LocalUniformizationCompleteCase.{u} p
  /-- The kernel K2 in the cell `(3, 1)` (open). -/
  k2 : ∀ p : ℕ, p.Prime → LocalUniformizationDefectOneNotFinitelyGenerated.{u} p 3
  /-- The kernel K3 in the cells `(2, 2)` and `(1, 3)` (open). -/
  k3 : ∀ p : ℕ, p.Prime → ∀ r s : ℕ, r + s = 4 → r ≤ 2 →
    LocalUniformizationNotCompleteCell.{u} p r s
```

A term `h : T6CellTableFour` is a proof of all five fields at once. The fields `two`, `three` and `complete` are cited hypotheses, and the field `k3` is an open hypothesis. The field `k2` is proved on main (#1094), and `Singularity.T3KernelTwo.t6CellTableFour_of_kernelThree` builds a term of this type from the other four fields. So no term of this type with no hypothesis is on the main branch, and a theorem with the hypothesis `h : T6CellTableFour` is a conditional theorem.

Status: a definition. Proved on main. The structure itself is not proved, because its field `k3` is open. Its field `k2` is proved (#1094).

Lean: `Singularity.T6CellTableFour` in `Valuation/T6Statements.lean` (#703).

**Example 13.12.8 (one valuation through the Lean definitions).** Let $k$ be algebraically closed of characteristic $p$, let $K = k(x_1, x_2, x_3, x_4)$, and let $\nu$ be the monomial valuation with $\nu(x_1) = 1$, $\nu(x_2) = \sqrt{2}$, $\nu(x_3) = \sqrt{3}$ and $\nu(x_4) = \sqrt{5}$. So $\nu(\sum a_\alpha x^\alpha) = \min\{\sum_i \alpha_i \nu(x_i) : a_\alpha \ne 0\}$. The four values are linearly independent over $\mathbb{Q}$. So the value group $\mathbb{Z} + \mathbb{Z}\sqrt{2} + \mathbb{Z}\sqrt{3} + \mathbb{Z}\sqrt{5}$ is free of rank 4, and `rationalRank V = 4`. It lies in $\mathbb{R}$, so the rank is 1, and `ringKrullDim V = 1`. The residue field is $k$, so `residueTrdeg k V = 0`. Thus $\nu$ is in the cell $(4, 0)$, and the statement `LocalUniformizationCellAlgClosed p 4 0` applies to it. The valuation is an Abhyankar valuation, because $4 + 0 = 4$. So `IsCompleteCase k V` holds with $F_0 = K$ (Exercise 3, part 1). On the main branch, the cell $(4, 0)$ comes from the cited field `complete` in this way (Proposition 13.12.11).

Status: elementary. The facts on the monomial valuation are standard (Example 13.7.10 treats a valuation of this kind).

Lean: this example is not in Lean. Its general steps are `Singularity.isAbhyankarValuation_iff_of_cell` and `Singularity.isCompleteCase_of_isAbhyankarValuation`.

### The statements of Sections 13.1 to 13.11

The table lists each numbered statement of Sections 13.1 to 13.11 that has a Lean form. A statement with no row has the Lean line "this statement is not in Lean" in its section. If only some parts of a statement are in Lean, the row says which. Mathlib is the Lean library that the project uses, and a name from Mathlib has no namespace `Singularity`.

| Statement | Lean name | File | State |
|---|---|---|---|
| 13.1.1 | `Singularity.LocalUniformizationInDim`, `Singularity.LocalUniformizationRankOneAlgebraicInDim` | `Statements/LocalUniformization.lean`, `Valuation/LocalUniformizationCells.lean` | proved on main (definitions) |
| 13.1.2 | `Singularity.rationalRank`, `Singularity.residueTrdeg` | `Valuation/LocalUniformizationCells.lean` | proved on main (definitions) |
| 13.1.3 | `Singularity.abhyankar_inequality` | `Valuation/Abhyankar/Basic.lean` | proved on main |
| 13.1.4 | `Singularity.LocalUniformizationCell`, `Singularity.LocalUniformizationAbhyankarCell`, `Singularity.LocalUniformizationDefectOneCell`; `Singularity.LocalUniformizationCellAlgClosed` | `Valuation/LocalUniformizationCells.lean`; `Valuation/T6Statements.lean` | proved on main (definitions) |
| 13.1.5 | `Singularity.exists_rationalRank_eq_of_ringKrullDim_eq_one`, `Singularity.localUniformizationCell_zero_left`, `Singularity.localUniformizationRankOneAlgebraicInDim_iff_cells` | `Valuation/LocalUniformizationCells.lean` | proved on main |
| 13.1.6 | `Singularity.surjective_algebraMap_residueField_iff` | `Valuation/DefectOneFinitelyGenerated.lean` | proved on main |
| 13.1.7 | `Singularity.localUniformizationAlgClosedFour_of_cellTable_of_arrows` | `Valuation/T6Statements.lean` | proved on main, with the hypotheses `h`, `hred` and `hT1` (Theorem 13.12.12) |
| 13.1.7, final form | `Singularity.T6Proof.localUniformizationAlgClosedFour_of_cellTable` (box A7) | `Valuation/T6Proof.lean` | proved on main (#808), with the hypothesis `h` only (Remark 13.12.14) |
| 13.1.7, final form without K2 | `Singularity.T3KernelTwo.localUniformizationAlgClosedFour_of_kernelThree`, `Singularity.T3KernelTwo.t6CellTableFour_of_kernelThree` | `Valuation/T3KernelTwo.lean` | proved on main (#1094), with the cited hypotheses `htwo`, `hthree`, `hcomplete` and the open hypothesis `hk3` (K3) only |
| 13.1.8 | `Singularity.T6CellTableFour` | `Valuation/T6Statements.lean` | proved on main (definition); fields `two`, `three`, `complete` are cited hypotheses, field `k3` is an open hypothesis, field `k2` is proved on main (#1094) |
| 13.1.11, part 2 | `Singularity.LocalUniformizationOfAlgClosedFour` | `Valuation/T6Statements.lean` | open hypothesis |
| 13.2.1 | `exists_finite_inj_algHom_of_fg` | Mathlib | proved in Mathlib |
| 13.2.2 | `Ideal.exists_ideal_over_prime_of_isIntegral` and the other Mathlib names of its Lean line | Mathlib | proved in Mathlib |
| 13.2.7, part 2 | `Singularity.ringKrullDim_eq_toENat_trdeg`, `Singularity.exists_ringKrullDim_eq_and_trdeg_eq` | `Scheme/AffineDimension.lean` | proved on main |
| 13.2.5, 13.2.7, parts 1 and 3 | `Singularity.Algebra.height_eq_height_add_one_of_covBy_of_finiteType` (13.2.5 in the height form, and the step of part 1), `Singularity.Algebra.height_add_trdeg_residueField`, `Singularity.Algebra.hasHeightDimFormula_of_finiteType` (part 3) | `Algebra/T6DimensionFormula.lean` | proved on main (#693) |
| 13.2.8 | `Singularity.Algebra.ringKrullDim_add_trdeg_residueField`, `Singularity.Algebra.ringKrullDim_add_trdeg_residueField_eq_trdeg`, `Singularity.Algebra.exists_ringKrullDim_eq_and_trdeg_eq_add` (D1); `Singularity.Algebra.hasHeightDimFormula_of_essFiniteType` (D2) | `Algebra/T6DimensionFormula.lean` | proved on main (#693) |
| 13.2.11 | `Singularity.IsConvexSubgroup.le_or_le` | `Valuation/ConvexSubgroup.lean` | proved on main |
| 13.2.12 | `Singularity.IsConvexSubgroup.finite_and_card_le` | `Valuation/ConvexSubgroup.lean` | proved on main |
| 13.2.13 | `Singularity.rank_le_and_ringKrullDim_le_trdeg` | `Valuation/RankDimension.lean` | proved on main |
| 13.3.2, parts 1 and 2, and $\Delta_1 \ne \Gamma$ | `Singularity.T6Coarsening.exists_isSmallestNontrivialConvexSubgroup_le`, `Singularity.T6Coarsening.IsSmallestNontrivialConvexSubgroup.mulArchimedean`, `Singularity.T6Coarsening.exists_isSmallestNontrivialConvexSubgroup_of_two_le_ringKrullDim`, `Singularity.rankOne_iff_mulArchimedean` and the other names of its Lean line | `Valuation/T6Coarsening.lean`, `Valuation/RankOneArchimedean.lean` | proved on main (#691); the rank of $\Gamma/\Delta_1$ in part 3 is not in Lean |
| 13.3.5 | `Singularity.coarsening` | `Valuation/Coarsening.lean` | proved on main (definition) |
| 13.3.6 | `Singularity.le_coarsening`, `Singularity.mem_coarsening_and_inv_mem_iff`, `Singularity.nonempty_mulEquiv_valueGroup_coarsening` and the other names of its Lean line | `Valuation/Coarsening.lean`, `Valuation/CoarseningValueGroup.lean` | proved on main |
| 13.3.7 | `Singularity.ValuationSubring.reductionOfLE`, `Singularity.ValuationSubring.residueFieldEquivReductionOfLE` and the other names of its Lean line | `Valuation/CompositeValuation.lean` | proved on main |
| 13.3.8 | `Singularity.T6Coarsening.mem_of_isAlgebraic`, `Singularity.T6Coarsening.eq_top_of_isAlgebraic` | `Valuation/T6Coarsening.lean` | proved on main (#691) |
| 13.3.9, part 2 and $d(\nu_1) \ge 1$ in part 4 | `Singularity.T6Coarsening.reductionOfLE_coarsening_ne_top`, `Singularity.T6Coarsening.algebraMap_mem_reductionOfLE_coarsening`, `Singularity.nonempty_mulEquiv_valueGroup_reductionOfLE_coarsening`, `Singularity.T6Coarsening.residueTrdeg_coarsening_ne_zero` | `Valuation/T6Coarsening.lean`, `Valuation/CompositeValuation.lean` | proved on main (#691) |
| 13.3.10, parts 1 and 2 | `Singularity.T6Coarsening.exists_valuation_eq_lt_one`, `Singularity.T6Coarsening.exists_pow_mul_mem` | `Valuation/T6Coarsening.lean` | proved on main (#691) |
| 13.3.10, part 3, in the form of Step (i) | `Singularity.T6RankReduction.isRegularLocalRing_center_iff_of_le`, `Singularity.T6RankReduction.exists_isRegularLocalRing_center_coarsening` | `Valuation/T6RankReductionSteps.lean` | proved on main (#735); the equality $(A_1)_{\mathfrak{q}_1} = A_\mathfrak{q}$ is not in the statement |
| 13.4.1 | `Singularity.algebraicIndependent_of_residue`, `Singularity.residueAdjoinHom`, `Singularity.trdeg_adjoin_add_trdeg_residueField` and the other names of its Lean line | `Valuation/Uniformization/MonomialGroundField.lean`, `Valuation/GroundFieldTrdeg.lean` | proved on main |
| 13.4.2 | `Singularity.HasLocalUniformization.of_intermediateField` | `Valuation/Uniformization/MonomialGroundField.lean` | proved on main |
| 13.4.3, 13.4.4 | `Singularity.exists_intermediateField_trdeg_add_trdeg_residueField` (the equation $n' + d = n$) | `Valuation/ResidueTranscendenceReduction.lean` | proved on main |
| 13.4.5 | `Singularity.hasLocalUniformization_of_trdeg_le_trdeg_residueField_add` | `Valuation/ResidueTranscendenceReduction.lean` | proved on main |
| 13.4.6 | `Singularity.hasLocalUniformization_of_residueTrdeg_ne_zero`, `Singularity.localUniformizationInDim_iff_zeroDimensional` | `Valuation/LocalUniformizationCells.lean`, `Valuation/ResidueTranscendenceReduction.lean` | proved on main |
| 13.4.7 | `Singularity.localUniformizationFour_iff_zeroDimensional` | `Valuation/ResidueTranscendenceReduction.lean` | proved on main, with the cited hypotheses `LocalUniformizationTrdegTwo` and `localUniformization_three` |
| 13.5.2, Steps 2 to 4 | `Singularity.Algebra.isRegularLocalRing_of_gluing`, `Singularity.Algebra.isRegularLocalRing_of_gluing_span` | `Algebra/GluingRegular.lean` | proved on main |
| 13.5.2, the full lemma | `Singularity.T6Gluing.exists_isRegularLocalRing_of_gluing`, `Singularity.T6Gluing.hasRegularCenter_of_gluing`, with the steps `Singularity.T6Gluing.exists_mul_mem_span_of_isRegularLocalRing`, `Singularity.T6Gluing.valuation_div_lt_one`, `Singularity.T6Gluing.chart` and `Singularity.T6Gluing.bijective_localRingHom_of_forall_exists` (box B4) | `Valuation/T6Gluing.lean` | proved on main (#710), in the affine form; the equality $\dim R' = \dim R$ is not in the statement |
| 13.5.5, the preparation | `Singularity.T6Coarsening.exists_isSmallestNontrivialConvexSubgroup_of_two_le_ringKrullDim`, `Singularity.T6Coarsening.residueTrdeg_coarsening_ne_zero`, `Singularity.T6Coarsening.hasLocalUniformization_coarsening` | `Valuation/T6Coarsening.lean` | proved on main (#691) |
| 13.5.5, the full proposition | `Singularity.T6RankReduction.hasLocalUniformization_of_two_le_ringKrullDim` (box B5), with Step (i) `Singularity.T6RankReduction.exists_isRegularLocalRing_center_coarsening`, Step (ii) `Singularity.T6RankReduction.exists_regular_quotient` and Step (iii) `Singularity.T6Gluing.hasRegularCenter_of_gluing` | `Valuation/T6RankReduction.lean`, `Valuation/T6RankReductionSteps.lean`, `Valuation/T6Gluing.lean` | proved on main (#735), with $\mathrm{LU}(p, m)$ for $m < n$ as the hypothesis `hlow` |
| 13.5.6 | `Singularity.T6RankReduction.localUniformizationInDim_iff_rankOneAlgebraic` | `Valuation/T6RankReduction.lean` | proved on main (#735), with the hypothesis `hlow` |
| 13.5.6, 13.5.7, weaker forms | `Singularity.localUniformizationInDim_iff_zeroDimensional`, `Singularity.localUniformizationFour_iff_zeroDimensional` | `Valuation/ResidueTranscendenceReduction.lean` | proved on main |
| 13.5.7 | `Singularity.T6RankReduction.hasLocalUniformization_of_two_le_ringKrullDim_four` (rank at least 2), `Singularity.T6RankReduction.localUniformizationInDim_four_iff` (the equivalence); the case $d \ge 1$ is the row 13.4.6 | `Valuation/T6RankReduction.lean` | proved on main (#735), for $p$ prime, with the cited hypotheses `LocalUniformizationTrdegTwo` and `localUniformization_three` |
| 13.5.8 | `Singularity.T6RankReduction.forall_localUniformizationInDim_iff` | `Valuation/T6RankReduction.lean` | proved on main (#735) |
| 13.5.8, close form | `Singularity.RankOneReductionInDim`, with the proof `Singularity.T6RankReduction.rankOneReductionInDim_holds` (box A1) | `Valuation/LocalUniformizationCells.lean`, `Valuation/T6RankReduction.lean` | proved on main (#735), with no hypothesis |
| 13.6.1 | `Singularity.localUniformizationInDim_zero` | `Valuation/LocalUniformizationCurves.lean` | proved on main |
| 13.6.2 | `Singularity.localUniformizationInDim_one`, `Singularity.hasLocalUniformization_of_trdeg_le_one` | `Valuation/LocalUniformizationCurves.lean` | proved on main |
| 13.6.4, another form | `Singularity.hasLocalUniformization_of_affineResolution` | `Valuation/UniformizationCorollaries.lean` | proved on main |
| 13.6.5 | `Singularity.LocalUniformizationTrdegTwo` | `Valuation/LocalUniformizationTrdegTwo.lean` | cited hypothesis; the case $d \ge 1$, `Singularity.hasLocalUniformization_of_trdeg_eq_two_of_one_le`, is proved on main |
| 13.6.6 | `Singularity.localUniformization_three` | `Statements/LocalUniformization.lean` | cited hypothesis |
| 13.6.8 | `Singularity.localUniformizationFour_iff_zeroDimensional`, `Singularity.localUniformizationInDim_lt_four` | `Valuation/ResidueTranscendenceReduction.lean`, `Valuation/OpenCaseRankOne.lean` | proved on main, with the two cited hypotheses of 13.6.5 and 13.6.6 |
| 13.7.1 | `Singularity.isAbhyankarValuation_iff_of_cell`, `Singularity.IsAbhyankarValuation.free_valueGroup`, `Singularity.IsAbhyankarValuation.exists_basis_valueGroup`, `Singularity.IsAbhyankarValuation.finiteDimensional_residueField` | `Valuation/LocalUniformizationCells.lean`, `Valuation/Abhyankar/ValueGroup.lean`, `Valuation/Abhyankar/ResidueField.lean` | proved on main |
| 13.7.2 | `Singularity.IsAbhyankarValuation.exists_isMonomialValuation_comap`, `Singularity.hasLocalUniformization_of_isMonomialValuation` | `Valuation/AbhyankarSubfield.lean`, `Valuation/LocalUniformizationMonomial.lean` | proved on main |
| 13.7.3 | `Singularity.isAlgebraicallyMaximalIn_henselization_of_hasFreeValues`; the form for the cell $(n, 0)$, `Singularity.isAlgebraicallyMaximalIn_henselization_of_comap_eq` | `Valuation/T1MonomialAlgMax.lean` | proved on main, for $p$ prime; the form for the cell by #728 |
| 13.7.4, the forms of Target T1 | `Singularity.T1CompleteCase.completeCase_of_algebraicallyMaximal`, `Singularity.T1HenselizationDense.henselizationDense_holds` | `Valuation/T1CompleteCase.lean`, `Valuation/T1HenselizationDense.lean` | proved on main |
| 13.7.4, the form for the cell $(n, 0)$ | `Singularity.T6AbhyankarCell.le_henselization_adjoin` (the inclusion of part 1), `Singularity.T1DescentAssembly.isSeparable_of_le_henselization` (part 2), `Singularity.T1DescentAssembly.denseSubfield_of_le_henselization` (part 3) (box B6) | `Valuation/T6AbhyankarCell.lean`, `Valuation/T1DescentAssembly.lean` | proved on main (#728), with (M1) and (M2) as hypotheses, which the proof of 13.7.5 proves; the equality $h_\Omega(F) = K^h$ is not in Lean |
| 13.7.5 | `Singularity.localUniformizationCellAlgClosed_abhyankar_holds` (box A3), `Singularity.T6AbhyankarCell.hasLocalUniformization_abhyankar_algClosed` (box B6) | `Valuation/T6AbhyankarCell.lean` | proved on main, with no hypothesis: for each prime $p$ (#728), and in characteristic 0 too (#3028) |
| 13.7.5, from the complete case | `Singularity.localUniformizationCellAlgClosed_abhyankar_of_completeCase` | `Valuation/T6Statements.lean` | proved on main, with the cited hypothesis `LocalUniformizationCompleteCase` |
| 13.7.5, from [KK05] | `Singularity.localUniformizationCellAlgClosed_abhyankar_holds`, the case where $p$ is not a prime | `Valuation/T6AbhyankarCell.lean` | proved on main (#3028), from `Singularity.localUniformization_abhyankar_holds`, with no hypothesis; it replaces the form with the hypothesis `localUniformization_abhyankar` |
| 13.7.7 | `Singularity.hasLocalUniformization_of_isAbhyankarValuation_of_perfectField` | `Monomialization/Abhyankar/PerfectUniformization.lean` | proved on main with no hypothesis (#2977), from the proof `localUniformization_abhyankar_holds` of [KK05] |
| 13.7.7, the cell form | `Singularity.hasLocalUniformization_of_cell_of_perfectField`, `Singularity.localUniformizationCellPerfect_abhyankar_of_localUniformization_abhyankar` (box A4), with the step `Singularity.isSeparablyGenerated_residueField_of_residueTrdeg_eq_zero` (box B7) | `Valuation/T6PerfectCell.lean` | proved on main (#738), with no hypothesis since #2898, from the proof `localUniformization_abhyankar_holds` of [KK05]; the step on the residue field with no hypothesis |
| 13.7.8 | `Singularity.localUniformization_abhyankar` (part 1), `Singularity.LocalUniformizationAbhyankarInseparable` (part 2) | `Statements/LocalUniformization.lean`, `Valuation/T6Statements.lean` | part 1 proved (`Singularity.localUniformization_abhyankar_holds`, #2870); part 2 a cited hypothesis |
| 13.7.8, the cell form | `Singularity.localUniformizationAbhyankarCell_of_abhyankarInseparable` | `Valuation/T6Statements.lean` | proved on main, with the cited hypothesis of part 2 |
| 13.7.8, the residue field | `Singularity.finiteDimensional_residueField_of_cell` (box B7) | `Valuation/T6PerfectCell.lean` | proved on main (#738), over each field, with no hypothesis |
| 13.8.1 | `Singularity.IsCompleteCase` | `Valuation/T6Statements.lean` | proved on main (definition, #703) |
| 13.8.2, 13.8.5 | `Singularity.LocalUniformizationCompleteCase` | `Valuation/T6Statements.lean` | cited hypothesis |
| 13.8.3, part 1 | `Singularity.IsCompleteCase.finite_free`, `Singularity.IsCompleteCase.exists_valueGroup_linearEquiv` (box B8) | `Valuation/T6CompleteCase.lean` | proved on main (#716), over each field; the claim $\Gamma \cong \mathbb{Z}^r$ |
| 13.8.3, part 3 | `Singularity.T6CompleteCase.exists_denseSubfield_adjoin`, `Singularity.T6CompleteCase.isCompleteCase_of_rationalRank_eq_one_of_finite`, `Singularity.T6CompleteCase.isCompleteCase_iff_finite_of_rationalRank_eq_one` (box B8) | `Valuation/T6CompleteCase.lean` | proved on main (#716), for $k$ algebraically closed; part 2 is not in Lean |
| 13.8.6 | `Singularity.T6CompleteCase.hasLocalUniformization_of_rationalRank_eq_one_of_finite` (part 1), `Singularity.T6CompleteCase.localUniformizationCompleteCell_one_three`, `Singularity.T6CompleteCase.localUniformizationCompleteCell_two_two` (part 2) (box A5); `Singularity.T6CompleteCase.not_isCompleteCase_of_not_finite` (part 3); `Singularity.localUniformizationCellAlgClosed_of_completeCase` | `Valuation/T6CompleteCase.lean`, `Valuation/T6Statements.lean` | proved on main (#716), with the cited hypothesis `LocalUniformizationCompleteCase`; part 3 with no hypothesis |
| 13.8.7 | `Singularity.T6CompleteCase.LocalUniformizationCompleteCell`, `Singularity.T6CompleteCase.localUniformizationCellAlgClosed_of_completeCell` | `Valuation/T6CompleteCase.lean` | proved on main (#716) (a definition and the join of the two parts of a cell) |
| 13.9.1, parts 2 and 3 | `Singularity.nonempty_valueGroup_linearEquiv_fin`, `Singularity.isIndependentModP_of_linearEquiv` | `Valuation/DefectOneFinitelyGenerated.lean`, `Valuation/TameCorankOne.lean` | proved on main |
| 13.9.2, one step | `Singularity.residueTrdeg_eq_zero_of_surjective` | `Valuation/DefectOneFinitelyGenerated.lean` | proved on main |
| 13.9.4 | `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds` | `Valuation/T1Proof.lean` | proved on main |
| 13.9.4, the property M | `Singularity.T1PropertyM.propertyMDefectOneFinitelyGenerated_holds` | `Valuation/T1PropertyM.lean` | proved on main (tamnd/singularity-lean#712) |
| 13.9.5 | `Singularity.T1Proof.localUniformizationDefectOneFinitelyGeneratedFour_holds` | `Valuation/T1Proof.lean` | proved on main |
| 13.9.5, the cell form | `Singularity.T6DefectOneCell.hasLocalUniformization_defectOne_of_finite`, `Singularity.T6DefectOneCell.localUniformizationDefectOneFinitelyGeneratedFour_holds` (box A6) | `Valuation/T6DefectOneCell.lean` | proved on main (#810), for $p$ prime, with no hypothesis |
| 13.9.5, the property M | `Singularity.T1PropertyM.propertyMDefectOneFinitelyGeneratedFour_holds` | `Valuation/T1PropertyM.lean` | proved on main (tamnd/singularity-lean#712) |
| 13.9.6 | `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated` (kernel K2); `Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds` | `Valuation/T6Statements.lean`; `Valuation/T3KernelTwo.lean` | the statement is a definition; the theorem is proved on main (#1094), for each prime $p$ and each $r$, from Targets T2 and T3; on paper K2 stays open (Section 2.7) |
| 13.9.6, the cell from K2 | `Singularity.T6DefectOneCell.localUniformizationCellAlgClosed_defectOne_of_notFinitelyGenerated` (box B9) | `Valuation/T6DefectOneCell.lean` | proved on main (#810), with the hypothesis K2, which Lean proves (#1094) |
| 13.9.6, the cell with no hypothesis | `Singularity.T3KernelTwo.localUniformizationCellAlgClosed_defectOne_holds`, `Singularity.T3KernelTwo.localUniformizationCellAlgClosed_three_one_holds` | `Valuation/T3KernelTwo.lean` | proved on main (#1094), for $p$ prime, with no hypothesis: the cell $(r, 1)$ for each $r$, and the cell $(3, 1)$ |
| 13.9.7 | `Singularity.LocalUniformizationTameCorankOne` | `Valuation/TameCorankOne.lean` | open hypothesis; `Singularity.T2Assembly.localUniformizationTameCorankOne_of_hypotheses` proves it on main from `Singularity.T2Assembly.T2Hypotheses` and Target T1 |
| 13.9.8 | `Singularity.LocalUniformizationWildCorankOne`, `Singularity.StepByPthRootProblem` | `Valuation/TameCorankOne.lean`, `Valuation/StepByPthRoot.lean` | open hypotheses; `StepByPthRootProblem` is proved later, with no named hypothesis (tamnd/singularity-lean#1035), and so is `LocalUniformizationWildCorankOne` (tamnd/singularity-lean#1065) |
| 13.9.9 | `Singularity.localUniformization_of_tame_of_wild` | `Valuation/TameCorankOne.lean` | proved on main |
| 13.9.9, the form for K2 | `Singularity.T6DefectOneCell.localUniformizationDefectOneNotFinitelyGenerated_of_tame_of_wild`, `Singularity.T6DefectOneCell.localUniformizationDefectOneNotFinitelyGenerated_of_wild`, `Singularity.T6DefectOneCell.localUniformizationCellAlgClosed_defectOne_of_wild` | `Valuation/T6DefectOneCell.lean` | proved on main (#810); the first with the hypotheses `LocalUniformizationTameCorankOne` and `LocalUniformizationWildCorankOne`, the other two with the hypothesis `LocalUniformizationWildCorankOne` only, which is proved later (tamnd/singularity-lean#1065), since the Lean form of Target T2 is proved; `Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds` applies the first to the proofs of Targets T2 and T3 (#1094) |
| 13.10.1, the bounds | `Singularity.exists_rationalRank_eq_of_ringKrullDim_eq_one` | `Valuation/LocalUniformizationCells.lean` | proved on main |
| 13.10.2 | as Theorem 13.1.7 | | as Theorem 13.1.7 |
| 13.10.3, the two splits | `Singularity.localUniformizationCellAlgClosed_defectOne`, `Singularity.localUniformizationCellAlgClosed_of_completeCase` | `Valuation/T6Statements.lean` | proved on main |
| 13.10.3, one theorem per cell | `Singularity.T6Proof.localUniformizationCellAlgClosed_four_zero`, `Singularity.T6Proof.localUniformizationCellAlgClosed_three_one`, `Singularity.T6Proof.localUniformizationCellAlgClosed_two_two`, `Singularity.T6Proof.localUniformizationCellAlgClosed_one_three`, `Singularity.T6Proof.localUniformizationCellAlgClosed_of_cellTable` (box A7) | `Valuation/T6Proof.lean` | proved on main (#808); the cell $(4, 0)$ with no hypothesis, the cell $(3, 1)$ with K2, the cells $(2, 2)$ and $(1, 3)$ with `complete` and K3; the cell $(3, 1)$ with no hypothesis is `Singularity.T3KernelTwo.localUniformizationCellAlgClosed_three_one_holds` (#1094) |
| 13.10.5 | `Singularity.LocalUniformizationOfAlgClosedFour` | `Valuation/T6Statements.lean` | open hypothesis |
| 13.10.6 | `Singularity.localUniformizationFour_of_cellTable_of_arrows` | `Valuation/T6Statements.lean` | proved on main, with the hypotheses `h`, `hred`, `hT1` and `hground` (Corollary 13.12.13) |
| 13.10.6, final form | `Singularity.T6Proof.localUniformizationFour_of_cellTable` (box A7) | `Valuation/T6Proof.lean` | proved on main (#808), with the hypotheses `h` and `hground` only (Remark 13.12.14) |
| 13.10.6, final form without K2 | `Singularity.T3KernelTwo.localUniformizationFour_of_kernelThree` | `Valuation/T3KernelTwo.lean` | proved on main (#1094), with the cited hypotheses `htwo`, `hthree`, `hcomplete` and the open hypotheses `hk3` (K3) and `hground` only |
| 13.10.7 | `Singularity.localUniformizationFour_of_cells` | `Valuation/LocalUniformizationCells.lean` | proved on main, with open cell hypotheses |
| 13.10.7, the four cells over algebraically closed fields | `Singularity.T6Proof.localUniformizationFour_of_fourCells` (box A7) | `Valuation/T6Proof.lean` | proved on main (#808), with the cited hypotheses `two` and `three` and the four cells as hypotheses |
| 13.11.1, part (a) | the four names of Proposition 13.12.15 | `Valuation/T6Statements.lean` | proved on main, step by step |
| 13.11.1, part (b) | `Singularity.localUniformizationFour_of_cellTable_of_arrows`; `Singularity.T6Proof.localUniformizationFour_of_cellTable` | `Valuation/T6Statements.lean`; `Valuation/T6Proof.lean` | proved on main, with the hypotheses of Corollary 13.12.13; the second with `h` and `hground` only (#808) |
| 13.11.2 | `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated` (kernel K2); `Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds` | `Valuation/T6Statements.lean`; `Valuation/T3KernelTwo.lean` | as 13.9.6: proved on main (#1094); open on paper |
| 13.11.4 | `Singularity.LocalUniformizationNotCompleteCell` (kernel K3) | `Valuation/T6Statements.lean` | open hypothesis |
| 13.11.7 | `Singularity.LocalUniformizationOfAlgClosedFour` | `Valuation/T6Statements.lean` | open hypothesis |
| 13.11.8, part 2 | `Singularity.localUniformizationAbhyankarCell_of_abhyankarInseparable` | `Valuation/T6Statements.lean` | proved on main, with the cited hypothesis `LocalUniformizationAbhyankarInseparable` |
| 13.11.11 | `Singularity.resolution_of_localUniformization_four` | `Statements/LocalUniformization.lean` | open hypothesis; the split `Singularity.resolution_of_localUniformization_four_iff` is proved on main |

**Remark 13.12.9 (the cell $(4, 0)$ in the two forms on the main branch).** Remark 13.1.8 describes the final form, in which the cell $(4, 0)$ has no cited input. Box A3 proves the cell $(n, 0)$ over the algebraically closed fields of each prime characteristic with no hypothesis: `Singularity.localUniformizationCellAlgClosed_abhyankar_holds` is on the main branch (#728). The theorems of the table in `Valuation/T6Statements.lean` do not use it. In them the cell $(4, 0)$ still comes from the cited field `complete` (Proposition 13.12.11, and Remark 13.10.7, item 4). The final forms of box A7 in `Valuation/T6Proof.lean` use box A3: `Singularity.T6Proof.localUniformizationCellAlgClosed_four_zero` gives the cell $(4, 0)$ from box A3, with no hypothesis (#808).

Status: a remark on the state of the Lean proof.

Lean: this remark states no theorem. Its names are in the table.

### The cited and the open hypotheses

The cited hypotheses are theorems of the literature. Lean does not prove them, and the theorems on the main branch take them as hypotheses.

- `Singularity.LocalUniformizationTrdegTwo`, in `Valuation/LocalUniformizationTrdegTwo.lean`: local uniformization in transcendence degree 2 over each field. Source: Lipman [Lip78], Theorem 13.6.5. It is the field `two` of the table.
- `Singularity.localUniformization_three`, in `Statements/LocalUniformization.lean`: $\mathrm{LU}(p, 3)$ for each prime $p$. Source: Cossart and Piltant [CP08, CP19], Theorem 13.6.6. It is the field `three` of the table.
- `Singularity.LocalUniformizationCompleteCase`, in `Valuation/T6Statements.lean`: each valuation in the complete case has local uniformization, over each algebraically closed field of characteristic $p$. Source: Knaf and Kuhlmann [KK09, Theorem 1.5], Theorems 13.8.2 and 13.8.5. It is the field `complete` of the table. Box A5 (#716) uses it for the complete parts of the cells $(2, 2)$ and $(1, 3)$. The cell $(n, 0)$ over an algebraically closed field of characteristic $p > 0$ does not need it any more (#728).
- `Singularity.LocalUniformizationAbhyankarInseparable`, in `Valuation/T6Statements.lean`: each Abhyankar valuation of a function field over each field has local uniformization, with no condition on the residue field. Source: Cutkosky [Cut20, Theorem 1.1], Theorem 13.7.8, part 2. It is not a field of the table. It gives the cell $(n, 0)$ over each field (`Singularity.localUniformizationAbhyankarCell_of_abhyankarInseparable`).

Two more statements of the literature are on the main branch. The statement `Singularity.localUniformization_abhyankar` is the theorem of Knaf and Kuhlmann [KK05] for Abhyankar valuations with a separably generated residue field. The library proves it (`Singularity.localUniformization_abhyankar_holds`), so since #2977 it is no longer a hypothesis of Corollary 13.7.7. Cutkosky's statement implies it (`Singularity.localUniformization_abhyankar_of_abhyankarInseparable`). Over an algebraically closed field of characteristic $p > 0$, the cell $(n, 0)$ does not need it any more, because `Singularity.localUniformizationCellAlgClosed_abhyankar_holds` proves this cell with no hypothesis (#728). Since #2898 the cell form over a perfect field (box A4) does not take it as a hypothesis either. Since #3028 no form of the cell takes it: the older form with this hypothesis is removed, and `Singularity.localUniformizationCellAlgClosed_abhyankar_holds` covers characteristic 0 too. The reduction to rank one, `Singularity.RankOneReductionOverField`, is the theorem of Novacoski and Spivakovsky [NS14, Theorem 1.1]. It is the hypothesis `hred` of the main theorems in `Valuation/T6Statements.lean`. The project does not keep it as a cited hypothesis: Section 13.5 proves it on paper, and boxes B4, B5 and A1 prove the steps in Lean (#710, #735). The form over all fields, `Singularity.RankOneReductionInDim`, is proved on main with no hypothesis. The form over one field follows from the fields `two` and `three` of the table (Definition 13.12.5), and `Singularity.T6Proof.rankOneReductionOverField_four` proves this in Lean (#808). The hypothesis `hred` stays in the forms of `Valuation/T6Statements.lean`. The final forms of box A7 in `Valuation/T6Proof.lean` do not have it (Remark 13.12.14).

The open hypotheses are open problems on paper. Nobody has a proof of K3 or of the step from algebraically closed fields. Lean proves K2, but K2 stays open on paper (Section 2.7).

- `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated p 3`, in `Valuation/T6Statements.lean`: the kernel K2, Conjecture 13.9.6, which is Conjecture 13.11.2 and Conjecture 2.7.11. It is the field `k2` of the table. It is no longer an open hypothesis in Lean: `Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds` proves it for each prime $p$ and each $r$ (#1094).
- `Singularity.LocalUniformizationNotCompleteCell p r s` with $r + s = 4$ and $r \le 2$, in `Valuation/T6Statements.lean`: the kernel K3, Conjecture 13.11.4, which is Conjecture 2.7.12. It is the field `k3` of the table.
- `Singularity.LocalUniformizationOfAlgClosedFour`, in `Valuation/T6Statements.lean`: the step from algebraically closed fields to all fields, Definition 13.10.5 and Conjecture 13.11.7. It is the hypothesis `hground` of Corollary 13.12.13.

Their Lean statements are:

```lean
def LocalUniformizationDefectOneNotFinitelyGenerated (p r : ℕ) : Prop :=
  ∀ (k K : Type u) [Field k] [IsAlgClosed k] [CharP k p] [Field K] [Algebra k K],
    IsFunctionField k K → Algebra.trdeg k K = (r + 1 : ℕ) →
      ∀ (V : ValuationSubring K) [Algebra k V] [IsScalarTower k V K],
        ringKrullDim V = 1 → residueTrdeg k V = 0 → rationalRank V = r →
          ¬ Module.Finite ℤ (Additive V.ValueGroupˣ) → HasLocalUniformization k V

def LocalUniformizationNotCompleteCell (p r s : ℕ) : Prop :=
  ∀ (k K : Type u) [Field k] [IsAlgClosed k] [CharP k p] [Field K] [Algebra k K],
    IsFunctionField k K → Algebra.trdeg k K = (r + s : ℕ) →
      ∀ (V : ValuationSubring K) [Algebra k V] [IsScalarTower k V K],
        ringKrullDim V = 1 → residueTrdeg k V = 0 → rationalRank V = r →
          ¬ IsCompleteCase k V → HasLocalUniformization k V

def LocalUniformizationOfAlgClosedFour : Prop :=
  ∀ p : ℕ, p.Prime → LocalUniformizationAlgClosedInDim.{u} p 4 → LocalUniformizationInDim.{u} p 4
```

The kernel K2 is the cell $(3, 1)$ with one extra condition: the value group is not finitely generated. The kernel K3 is the cell $(r, s)$ with one extra condition: the valuation is not in the complete case. Each open hypothesis follows from $\mathrm{LU}(p, 4)$ (Proposition 13.12.15). So the open hypotheses do not ask for more than the goal.

### The main theorems

**Theorem 13.12.10 (the cell split over an algebraically closed field).** Let $p$ and $n$ be natural numbers. Assume arrow (a) over each algebraically closed field of characteristic $p$, $\mathrm{LU}(p, m)$ for each $m < n$, and each cell $(r, s)$ with $r + s = n$ and $r \ge 1$ over the algebraically closed fields of characteristic $p$. Then local uniformization holds in transcendence degree $n$ over each algebraically closed field of characteristic $p$. In Lean:

```lean
theorem localUniformizationAlgClosedInDim_of_cells
    (hred : ∀ (k : Type u) [Field k] [IsAlgClosed k] [CharP k p], RankOneReductionOverField.{u} k n)
    (hlow : ∀ m < n, LocalUniformizationInDim.{u} p m)
    (hcell : ∀ r s : ℕ, r + s = n → 1 ≤ r → LocalUniformizationCellAlgClosed.{u} p r s) :
    LocalUniformizationAlgClosedInDim.{u} p n
```

Status: proved on main, with the three hypotheses. It is the case split of the proof of Theorem 13.10.2 for a general $n$.

Lean: `Singularity.localUniformizationAlgClosedInDim_of_cells` in `Valuation/T6Statements.lean` (#703).

*Proof.* Let $k$ be algebraically closed of characteristic $p$, let $K/k$ be a function field with $\operatorname{trdeg}_k K = n$, and let $V$ be a valuation ring of $K/k$. By `hred k`, it is enough to prove local uniformization for each valuation $V'$ of rank 1 of each function field $K'/k$ with $\operatorname{trdeg}_k K' = m \le n$. If $m < n$, then `hlow m` gives it. Let $m = n$. If $d(V') \ne 0$, then arrow (b), Corollary 13.4.6, gives it from `hlow` (Lean: `Singularity.hasLocalUniformization_of_residueTrdeg_ne_zero`). If $d(V') = 0$, then Lemma 13.1.5 gives $r$ with $1 \le r \le n$ and rational rank $r$ (Lean: `Singularity.exists_rationalRank_eq_of_ringKrullDim_eq_one`). So $V'$ is in the cell $(r, n - r)$, and `hcell r (n - r)` gives it. $\square$

The Lean proof has the same steps. The only extra step turns the cardinal inequality $\operatorname{trdeg}_k K' \le n$ into a natural number $m \le n$.

**Proposition 13.12.11 (the four cells from the table).** Let $p$ be prime. Assume the table `h` and Target T1 in dimension 4. Then each cell $(r, s)$ with $r + s = 4$ and $r \ge 1$ holds over the algebraically closed fields of characteristic $p$. In Lean:

```lean
theorem localUniformizationCellAlgClosed_four_of_cellTable (h : T6CellTableFour.{u})
    (hp : p.Prime) (hT1 : LocalUniformizationDefectOneFinitelyGeneratedFour.{u} p) :
    ∀ r s : ℕ, r + s = 4 → 1 ≤ r → LocalUniformizationCellAlgClosed.{u} p r s
```

Status: proved on main, with the hypotheses `h` and `hT1`.

Lean: `Singularity.localUniformizationCellAlgClosed_four_of_cellTable` in `Valuation/T6Statements.lean` (#703), with `Singularity.localUniformizationCellAlgClosed_of_completeCase`, `Singularity.localUniformizationCellAlgClosed_defectOne` and `Singularity.localUniformizationCellAlgClosed_abhyankar_of_completeCase`.

*Proof.* We have $s = 4 - r$ and $1 \le r \le 4$. We take the four values of $r$ in turn.

- $r = 1$ and $r = 2$. Let $V$ be in the cell. Either $V$ is in the complete case or it is not. In the first case, the field `h.complete p hp` gives local uniformization. In the second case, the field `h.k3 p hp r (4 - r)` gives it, because $r \le 2$. This is `localUniformizationCellAlgClosed_of_completeCase`.
- $r = 3$. Either the value group is finitely generated or it is not. In the first case, $V$ is a valuation of Target T1: its residue field is $k$ by Remark 13.1.6 (Lean: `Singularity.surjective_algebraMap_residueField_iff`), so `hT1` gives local uniformization. In the second case, the field `h.k2 p hp` gives it. This is `localUniformizationCellAlgClosed_defectOne`.
- $r = 4$. Then $V$ is an Abhyankar valuation by Lemma 13.7.1 (Lean: `Singularity.isAbhyankarValuation_iff_of_cell`). So $V$ is in the complete case with $F_0 = K$ (Lean: `Singularity.isCompleteCase_of_isAbhyankarValuation`), and `h.complete p hp` gives local uniformization. This is `localUniformizationCellAlgClosed_abhyankar_of_completeCase`. $\square$

The proof for $r = 4$ differs from Section 13.7. Theorem 13.7.5 proves the cell $(4, 0)$ over an algebraically closed field with the methods of Target T1, and the proof of Theorem 13.1.7 cites [KK05] for it. The Lean proof of Proposition 13.12.11 uses the cited complete case [KK09] instead. The table needs the field `complete` for the cells $(2, 2)$ and $(1, 3)$ in any case, so this choice adds no hypothesis. Since #728, Lean also proves Theorem 13.7.5 for each prime $p$ with no hypothesis (`Singularity.localUniformizationCellAlgClosed_abhyankar_holds`). So the cited theorems of Knaf and Kuhlmann [KK05] and [KK09] are no longer needed for the cell $(n, 0)$ over an algebraically closed field of characteristic $p > 0$. The theorem [KK05] is still cited for the cell $(n, 0)$ over a perfect field (Corollary 13.7.7), and [KK09] is still cited for the complete parts of the cells $(2, 2)$ and $(1, 3)$. Proposition 13.12.11 does not use the new theorem. The final forms of box A7 use it (Remark 13.12.9). The discrete part of the cell $(1, 3)$ needs no separate Lean proof, because K3 is stated for the valuations outside the complete case, and the valuations of the cell with $\Gamma \cong \mathbb{Z}$ are in the complete case (Proposition 13.8.3, part 3).

**Theorem 13.12.12 (Theorem 13.1.7 in Lean, with two named arrows).** Assume the table, arrow (a) in transcendence degree 4 over each algebraically closed field of each characteristic $p$, and Target T1 in dimension 4 for each prime $p$. Then local uniformization holds in transcendence degree 4 over each algebraically closed field of each prime characteristic. In Lean:

```lean
theorem localUniformizationAlgClosedFour_of_cellTable_of_arrows (h : T6CellTableFour.{u})
    (hred : ∀ p : ℕ, p.Prime → ∀ (k : Type u) [Field k] [IsAlgClosed k] [CharP k p],
      RankOneReductionOverField.{u} k 4)
    (hT1 : ∀ p : ℕ, p.Prime → LocalUniformizationDefectOneFinitelyGeneratedFour.{u} p) :
    ∀ p : ℕ, p.Prime → LocalUniformizationAlgClosedInDim.{u} p 4 := fun p hp =>
  localUniformizationAlgClosedInDim_of_cells (hred p hp)
    (localUniformizationInDim_lt_four p hp h.two h.three)
    (localUniformizationCellAlgClosed_four_of_cellTable h hp (hT1 p hp))
```

Status: proved on main, with the hypotheses `h`, `hred` and `hT1`. The table `h` has the open field `k3`, so this theorem does not prove local uniformization in dimension 4. Its field `k2` is proved in Lean (#1094). The hypothesis `hred` is a theorem of the literature [NS14] with a paper proof in Section 13.5. The steps of its Lean proof are on main (#735), and it follows from the fields `two` and `three` of `h` (Definition 13.12.5). It stays a hypothesis of this theorem, and `Singularity.T6Proof.rankOneReductionOverField_four` proves it from `h.two` and `h.three` (#808). The hypothesis `hT1` is proved on main in another file (Theorem 13.9.5, and `Singularity.T6DefectOneCell.localUniformizationDefectOneFinitelyGeneratedFour_holds`, #810). The final form of Remark 13.12.14 has neither hypothesis.

Lean: `Singularity.localUniformizationAlgClosedFour_of_cellTable_of_arrows` in `Valuation/T6Statements.lean` (#703). It is the form of Theorem 13.1.7 in this file. The final form is in `Valuation/T6Proof.lean` (Remark 13.12.14).

*Proof.* Fix a prime $p$. The statements $\mathrm{LU}(p, m)$ for $m < 4$ come from the fields `two` and `three` and from Lemma 13.6.1 and Proposition 13.6.2 (Lean: `Singularity.localUniformizationInDim_lt_four`). Proposition 13.12.11 gives the four cells. Theorem 13.12.10 with $n = 4$ joins them with `hred p hp`. $\square$

**Corollary 13.12.13 (Corollary 13.10.6 in Lean, with two named arrows).** Add the open hypothesis `hground` to Theorem 13.12.12. Then $\mathrm{LU}(p, 4)$ holds for each prime $p$. In Lean:

```lean
theorem localUniformizationFour_of_cellTable_of_arrows (h : T6CellTableFour.{u})
    (hred : ∀ p : ℕ, p.Prime → ∀ (k : Type u) [Field k] [IsAlgClosed k] [CharP k p],
      RankOneReductionOverField.{u} k 4)
    (hT1 : ∀ p : ℕ, p.Prime → LocalUniformizationDefectOneFinitelyGeneratedFour.{u} p)
    (hground : LocalUniformizationOfAlgClosedFour.{u}) : LocalUniformizationFour.{u} :=
  fun p hp => hground p hp (localUniformizationAlgClosedFour_of_cellTable_of_arrows h hred hT1 p hp)
```

Status: proved on main, with the hypotheses `h`, `hred`, `hT1` and `hground`. Two of them have open parts: `h` has `k3`, and `hground` is open. The field `k2` of `h` is proved in Lean (#1094). The hypotheses `hred` and `hT1` are proved on main (#808, #810), and the final form of Remark 13.12.14 does not have them. So this corollary does not prove $\mathrm{LU}(p, 4)$.

Lean: `Singularity.localUniformizationFour_of_cellTable_of_arrows` in `Valuation/T6Statements.lean` (#703).

*Proof.* For a prime $p$, Theorem 13.12.12 gives `LocalUniformizationAlgClosedInDim p 4`, and `hground p hp` turns it into `LocalUniformizationInDim p 4`. $\square$

**Remark 13.12.14 (the final forms of box A7).** Box A7 of tamnd/singularity-lean#687 is the file `Valuation/T6Proof.lean` (#808). It states the final forms of Theorem 13.1.7 and Corollary 13.10.6:

```lean
theorem localUniformizationAlgClosedFour_of_cellTable (h : T6CellTableFour.{u}) :
    ∀ p : ℕ, p.Prime → LocalUniformizationAlgClosedInDim.{u} p 4 := fun p hp =>
  localUniformizationAlgClosedInDim_of_lt_of_cells (localUniformizationInDim_lt_four p hp h.two h.three)
    (localUniformizationCellAlgClosed_of_cellTable h hp)

theorem localUniformizationFour_of_cellTable (h : T6CellTableFour.{u})
    (hground : LocalUniformizationOfAlgClosedFour.{u}) : LocalUniformizationFour.{u} :=
  fun p hp => hground p hp (localUniformizationAlgClosedFour_of_cellTable h p hp)
```

These forms have no hypothesis `hred` and no hypothesis `hT1`. The boxes of tamnd/singularity-lean#687 remove them as follows.

1. The hypothesis `hred`. Box B5 is the Lean proof of Proposition 13.5.5 and of the theorem and corollaries after it (Proposition 3.43.8, Theorem 3.43.9, Corollaries 3.43.10 and 3.43.11). It uses box B4, the full gluing lemma (Lemma 13.5.2, #710). Box A1 is arrow (a) in the form `Singularity.T6RankReduction.rankOneReductionInDim_holds`. Boxes B5 and A1 are on the main branch (#735). Their step `Singularity.T6RankReduction.hasLocalUniformization_of_ringKrullDim_eq_one_imp` works over one fixed field $k$, given $\mathrm{LU}(p, m)$ for each $m < 4$ over all fields of characteristic $p$, and the fields `two` and `three` give these statements. Box A7 states this step as `Singularity.T6Proof.rankOneReductionOverField_of_lt` and `Singularity.T6Proof.rankOneReductionOverField_four` (Exercise 8). Then `Singularity.T6Proof.localUniformizationAlgClosedInDim_of_lt_of_cells` is Theorem 13.12.10 with `hred` proved in this way.
2. The hypothesis `hT1`. Box B9 shows that the cell $(r, 1)$ with a finitely generated value group over an algebraically closed field is the statement of Target T1. Box A6 then gets this part of the cell from `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds`, with no hypothesis (`Singularity.T6DefectOneCell.hasLocalUniformization_defectOne_of_finite`, #810). The file `Valuation/T6Statements.lean` does not import `Valuation/T1Proof.lean`, and this is why `hT1` is a hypothesis there. The file `Valuation/T6Proof.lean` imports it, and `Singularity.T6Proof.localUniformizationCellAlgClosed_three_one` uses the proof of Target T1 in place of `hT1`.

The four cells come from one theorem each (Corollary 13.10.3): `Singularity.T6Proof.localUniformizationCellAlgClosed_four_zero` with no hypothesis, from box A3; `Singularity.T6Proof.localUniformizationCellAlgClosed_three_one` from K2; and `Singularity.T6Proof.localUniformizationCellAlgClosed_two_two` and `Singularity.T6Proof.localUniformizationCellAlgClosed_one_three` from the cited field `complete` [KK09] and K3. The theorem `Singularity.T6Proof.localUniformizationCellAlgClosed_of_cellTable` joins them. It is Proposition 13.12.11 with no hypothesis `hT1`. With the Lean proof of K2, `Singularity.T3KernelTwo.localUniformizationCellAlgClosed_three_one_holds` gives the cell $(3, 1)$ with no hypothesis (#1094).

The hypothesis `h` stays in the final forms, because its field `k3` is open and its fields `two`, `three` and `complete` are not formalized. The hypothesis `hground` stays in the second form, because it is open. So the final forms are also conditional theorems. They do not prove local uniformization in dimension 4.

The field `k2` of `h` is proved in Lean (#1094). The theorem `Singularity.T3KernelTwo.t6CellTableFour_of_kernelThree` builds `h` from the hypotheses `htwo`, `hthree`, `hcomplete` and `hk3`, and it fills the field `k2` with `Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds`. The theorems `Singularity.T3KernelTwo.localUniformizationAlgClosedFour_of_kernelThree` and `Singularity.T3KernelTwo.localUniformizationFour_of_kernelThree` are the two final forms with this table. Their open inputs are K3 and, in the second form, `hground`. They are also conditional theorems.

Status: proved on main (#808), the first form with the hypothesis `h`, the second form with the hypotheses `h` and `hground`. The table `h` has the open field `k3`, and `hground` is open. The forms of `Valuation/T3KernelTwo.lean` are proved on main (#1094), with the open hypothesis `hk3` and, in the second form, `hground`. So neither form proves local uniformization in dimension 4.

Lean: `Singularity.T6Proof.localUniformizationAlgClosedFour_of_cellTable` and `Singularity.T6Proof.localUniformizationFour_of_cellTable` in `Valuation/T6Proof.lean` (#808), with `Singularity.T6Proof.localUniformizationAlgClosedInDim_of_lt_of_cells` and `Singularity.T6Proof.localUniformizationCellAlgClosed_of_cellTable`. The other form over all fields, with the four cells over all fields as hypotheses, is `Singularity.T6Proof.localUniformizationFour_of_fourCells`. The forms without K2 are `Singularity.T3KernelTwo.localUniformizationAlgClosedFour_of_kernelThree` and `Singularity.T3KernelTwo.localUniformizationFour_of_kernelThree`, with `Singularity.T3KernelTwo.t6CellTableFour_of_kernelThree`, in `Valuation/T3KernelTwo.lean` (#1094).

**Proposition 13.12.15 (the open hypotheses follow from the goal; Proposition 13.11.1, part (a)).** Assume `LocalUniformizationFour`, that is, $\mathrm{LU}(p, 4)$ for each prime $p$. Then for each prime $p$:

1. the kernel K2, `LocalUniformizationDefectOneNotFinitelyGenerated p 3`, holds;
2. the kernel K3, `LocalUniformizationNotCompleteCell p r s`, holds for each $r$ and $s$ with $r + s = 4$;
3. `LocalUniformizationOfAlgClosedFour` holds.

Status: elementary. This is Proposition 13.11.1, part (a), in the Lean forms of the three statements. The steps of each proof are proved on main. The proposition is not stated in Lean as one theorem.

Lean: the steps are `Singularity.LocalUniformizationAlgClosedInDim.of_localUniformizationInDim`, `Singularity.localUniformizationCellAlgClosed_of_algClosedInDim`, `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated.of_cellAlgClosed` and `Singularity.LocalUniformizationNotCompleteCell.of_cellAlgClosed`, in `Valuation/T6Statements.lean` (#703).

*Proof.* Fix a prime $p$. Each statement over all fields of characteristic $p$ gives the same statement over the algebraically closed fields, because it asks for more fields. So $\mathrm{LU}(p, 4)$ gives `LocalUniformizationAlgClosedInDim p 4`. A cell $(r, s)$ with $r + s = 4$ asks for local uniformization of some valuations of function fields of transcendence degree 4, so it follows. K2 and K3 are the cells with one more condition on $V$, so they follow too. This proves parts 1 and 2. For part 3, the conclusion $\mathrm{LU}(p, 4)$ of `LocalUniformizationOfAlgClosedFour` holds by assumption. $\square$

So the main theorems are true reductions: the open hypotheses are consequences of the goal. Proposition 13.12.15 does not make an open problem smaller.

### The axioms

Lean has three standard axioms beyond its type theory: `propext` (two equivalent propositions are equal), `Classical.choice` (a nonempty type has an element, which gives the law of the excluded middle) and `Quot.sound` (the quotient types). Mathlib uses all three. The command `#print axioms T` lists each axiom that the proof of `T` uses, through all the lemmas that it calls. If a proof used `sorry`, the list would also show `sorryAx`. If a file declared a new axiom with the word `axiom`, the list would show it.

For the proved theorems of this section, `#print axioms` shows only `propext`, `Classical.choice` and `Quot.sound`. The records of tamnd/singularity-lean#687 for #691, #693 and #703 say this, #735 says it for the main theorems of `Valuation/T6RankReduction.lean`, and the module doc of `Valuation/T1Proof.lean` says it for the two main theorems of Target T1. The project also checks it on each change of the main branch. The build workflow runs `lake build`, then it writes the axioms of each declaration to `records/lean.json` with `scripts/Export.lean`, and `scripts/axioms.py` fails if a declaration in the namespace `Singularity` uses an axiom other than these three. The script `scripts/scan.sh` rejects the words `sorry`, `admit` and `axiom` in the source files. This text did not run Lean. It reports these records.

A definition of type `Prop` is not an axiom. The cited and the open hypotheses are definitions of this kind, so `#print axioms` does not show them. They appear in the statement of a theorem, as the types of its hypotheses `h`, `hred`, `hT1` and `hground`. A reader finds them there, and not in the list of axioms.

A reader runs the check in this way. Lean needs a machine with several gigabytes of memory and disk for Mathlib.

1. Clone the project: `git clone https://github.com/tamnd/singularity-lean` and enter the folder `singularity-lean`. The file `lean-toolchain` fixes the version of Lean.
2. Get the compiled Mathlib files with `lake exe cache get`. This step is not necessary, but without it the build compiles Mathlib, and that takes hours.
3. Run `lake build`. It checks each proof of the project. It must end with no error.
4. Make a scratch file `Scratch.lean` in the folder of the project with these lines:

```lean
import Singularity.Valuation.T6Proof

#print axioms Singularity.localUniformizationAlgClosedFour_of_cellTable_of_arrows
#print axioms Singularity.localUniformizationFour_of_cellTable_of_arrows
#print axioms Singularity.T6Proof.localUniformizationAlgClosedFour_of_cellTable
#print axioms Singularity.T6Proof.localUniformizationFour_of_cellTable
```

5. Run `lake env lean Scratch.lean`. For each name, Lean prints a line of the form `'Singularity.localUniformizationAlgClosedFour_of_cellTable_of_arrows' depends on axioms: [propext, Classical.choice, Quot.sound]`. The order of the three names can differ.

The same check works for each proved name of the table, with the import of its file. The file `Singularity.lean` imports all files of the project, so `import Singularity` works for each name.

**Example 13.12.16 (what the check would catch).** Suppose that a contributor wrote `axiom k2_holds : ∀ p : ℕ, p.Prime → LocalUniformizationDefectOneNotFinitelyGenerated.{u} p 3` and used it in place of the field `k2` of the table. Then `#print axioms` of the new theorem would show `k2_holds`, `scripts/axioms.py` would fail, and `scripts/scan.sh` would reject the word `axiom`. The difference between a hypothesis and an axiom is this: a hypothesis is visible in the statement of each theorem that uses it, and an axiom is visible only in the output of `#print axioms`. The project allows hypotheses and forbids new axioms.

Status: a description of the checks of the project.

Lean: this example states no theorem. The checks are `scripts/axioms.py` and `scripts/scan.sh` of tamnd/singularity-lean.

### What a Lean proof with a hypothesis means

A theorem `T (h : P) : Q` in Lean is a proof of the implication $P \Rightarrow Q$. Lean checks that the proof of this implication is correct, from the definitions of $P$ and $Q$ and the three axioms. Lean says nothing about $P$. A reader who wants $Q$ needs a proof of $P$ from somewhere else.

So Theorem 13.12.12 says: if the five fields of the table hold, and arrow (a) and Target T1 hold, then local uniformization holds in dimension 4 over algebraically closed fields. The final form of Remark 13.12.14 says the same with the table as the only hypothesis. Lean checks these implications. It does not check the fields of the table.

**Remark 13.12.17 (a cited hypothesis).** A cited hypothesis, such as the field `complete`, states a theorem of the literature. It is not a gap of this project, for two reasons. First, its proof exists: it is published [KK09], and the mathematical community has read it. The project does not claim to prove it, and it does not need to, in the same way that a paper cites a theorem of another paper. Second, the project states it once, as a named definition, so each theorem that uses it shows it as a hypothesis. A reader sees each cited input in the statement.

But a cited hypothesis is not checked by Lean. Two things can go wrong, and Lean catches neither. The published proof can have an error. And the Lean statement can differ from the published theorem. The second risk is real: [KK09] speaks of places and of smooth models (Theorem 13.8.2), and `Singularity.LocalUniformizationCompleteCase` speaks of valuation rings and of regular local rings (Definition 13.12.1). The file `Valuation/T6Statements.lean` says that it does not check that the hypotheses of [KK09] and [Cut20] match the form of `HasLocalUniformization` exactly. A smooth point is regular, so the published conclusion gives the Lean conclusion after the choice of an affine chart at the center. But a reader must check this step and the hypotheses by hand. This is why this section quotes each cited statement in full.

Status: an explanation.

Lean: this remark states no theorem.

**Example 13.12.18 (a false hypothesis).** Let `P` be a false proposition. Then each implication $P \Rightarrow Q$ is true, and Lean accepts a proof of it, whatever $Q$ is. So a theorem with a false hypothesis says nothing. Lean does not check that the hypotheses of a theorem can hold together. For the main theorems, Proposition 13.12.15 gives some evidence: the open hypotheses follow from $\mathrm{LU}(p, 4)$, so they are false only if $\mathrm{LU}(p, 4)$ is false. For the cited hypotheses, the evidence is the published proofs. Neither is a Lean proof that the hypotheses are consistent. An open hypothesis is a different case from a cited one. A theorem with an open hypothesis is a reduction: it gives its conclusion only after somebody proves the hypothesis. This is the state of K3 and `hground` (Section 13.11). It was the state of K2 in Lean before tamnd/singularity-lean#1094.

Status: elementary logic.

Lean: this example states no theorem.

### Exercises

1. Write a Lean term for the hypothesis `hT1` of Theorem 13.12.12 from the theorem `Singularity.T1Proof.localUniformizationDefectOneFinitelyGeneratedFour_holds (p : ℕ) [Fact p.Prime]`. Then write the theorem with no hypothesis `hT1` in a file that imports both `Valuation/T6Statements.lean` and `Valuation/T1Proof.lean`. Hint: the hypothesis asks for a function of `p` and `hp : p.Prime`. The theorem asks for an instance `Fact p.Prime`, and `haveI : Fact p.Prime := ⟨hp⟩` makes one from `hp`. A possible term is `fun p hp => haveI : Fact p.Prime := ⟨hp⟩; T1Proof.localUniformizationDefectOneFinitelyGeneratedFour_holds p`. Check it on a build server. This text has not compiled it. Box A6 states this step as `Singularity.T6DefectOneCell.localUniformizationDefectOneFinitelyGeneratedFour_holds` (#810), with the same term.
2. Show that `LocalUniformizationCellAlgClosed p 0 s` holds for each $p$ and $s$. Hint: a valuation of rank 1 has a value group that is not trivial, so its rational rank is at least 1 (Lemma 13.1.5). So no valuation satisfies the hypotheses with $r = 0$. The Lean names are `Singularity.localUniformizationCell_zero_left` and `Singularity.localUniformizationCellAlgClosed_zero_left`.
3. (1) Let $\nu$ be an Abhyankar valuation of $K/k$. Show that `IsCompleteCase k V` holds with $F_0 = K$. Hint: $K$ is dense in itself, because $z - z = 0$ has value $\infty$. The equation is the definition of an Abhyankar valuation. The Lean proof is `Singularity.isCompleteCase_of_isAbhyankarValuation`. (2) Show that Definition 13.12.6 is Definition 13.8.1 over each field $k$. Hint: for a dense subfield $F_0$, show that each value and each residue of $K$ is a value and a residue of $F_0$. For a value $\nu(z)$, take $x \in F_0$ with $\nu(z - x) > \nu(z)$. Then $\nu(x) = \nu(z)$. For the residue of a unit $z$, take $x$ with $\nu(z - x) > 0$. Then use that an intermediate field of a finitely generated field extension is finitely generated.
4. Write out the Lean proof of Proposition 13.12.15, part 1, from the four names of its Lean line. Hint: from `h : LocalUniformizationFour.{u}` and `hp`, the term `h p hp` has type `LocalUniformizationInDim p 4`. Apply `LocalUniformizationAlgClosedInDim.of_localUniformizationInDim`, then `localUniformizationCellAlgClosed_of_algClosedInDim` with $r = 3$ and $s = 1$, where $3 + 1 = 4$ holds by `rfl` or `norm_num`, then `LocalUniformizationDefectOneNotFinitelyGenerated.of_cellAlgClosed`.
5. Theorem 13.12.10 takes `hred` over algebraically closed fields only, but `hlow` over all fields of characteristic $p$. Explain why the proof needs `hlow` over all fields. Hint: arrow (b) changes the ground field $k$ to $k' = k(y_1, \dots, y_d)$ (Section 13.4), and $k'$ is not perfect by Lemma 13.1.9, so it is not algebraically closed.
6. Run the check of the axioms for `Singularity.localUniformizationAlgClosedInDim_of_cells` and `Singularity.T1Proof.localUniformizationDefectOneFinitelyGeneratedFour_holds` on a build server. Which imports does the scratch file need? Hint: the second name is in `Singularity/Valuation/T1Proof.lean`, so use `import Singularity.Valuation.T1Proof`, or `import Singularity` for both.
7. Explain why `#print axioms` of Theorem 13.12.12 does not show the field `k2`, although K2 is open on paper. Hint: `T6CellTableFour` is a structure of type `Prop`, and `h` is a variable of the theorem. A variable is not an axiom.
8. Let $p$ be prime, and let $k$ be a field of characteristic $p$. Write a Lean proof of `RankOneReductionOverField.{u} k 4` from `hp : p.Prime`, `htwo : LocalUniformizationTrdegTwo.{u}` and `hthree : localUniformization_three.{u}`. Hint: let `hrk` be the hypothesis on the valuations of rank one, and let `K`, `hK`, `htr` and `V` be given. Apply `T6RankReduction.hasLocalUniformization_of_ringKrullDim_eq_one_imp` with the hypothesis `localUniformizationInDim_lt_four p hp htwo hthree`, and take its last argument from `hrk K hK htr.le V`. This is the proof of `Singularity.T6Proof.rankOneReductionOverField_four` (#808), through `Singularity.T6Proof.rankOneReductionOverField_of_lt`.

### What this section does not prove

- It does not prove local uniformization in dimension 4. The kernel K3 and the step `LocalUniformizationOfAlgClosedFour` are open, and they are hypotheses of each main theorem. The kernel K2 is open on paper. Lean proves it (#1094), so the forms in `Valuation/T3KernelTwo.lean` do not have it as a hypothesis.
- It proves no new mathematics. Its proofs are the paper forms of Lean proofs on the main branch, and they repeat steps of Sections 13.4 to 13.10.
- It does not check the cited theorems of Lipman, Cossart and Piltant, Knaf and Kuhlmann and Cutkosky, and it does not prove that their Lean forms match the published statements.
- It did not run Lean. The statement on the axioms reports the records of tamnd/singularity-lean#687, the module doc of `Valuation/T1Proof.lean` and the checks of the project.
- The final forms of Remark 13.12.14 are proved on main, but only as implications. Their hypotheses `h` and `hground` contain the open kernel K3 and the open ground field step. The field `k2` of `h` is proved in Lean (#1094).

### Status

Drafted. The section describes the main branch of tamnd/singularity-lean at the commit `21693eb` (2026-12-03), for boxes B4, B6, A3, B8 and A5 at the commit `8d1c346`, and for boxes B5 and A1 at the commit `388f13d`. These boxes are on the main branch: box B4 and the file `Valuation/T6Gluing.lean` (the gluing lemma, #710), boxes B8 and A5 and the file `Valuation/T6CompleteCase.lean` (the complete case, #716), and boxes B6 and A3 and the file `Valuation/T6AbhyankarCell.lean` (the cell $(n, 0)$ over an algebraically closed field with no cited input, #728), and boxes B5 and A1 and the files `Valuation/T6RankReduction.lean` and `Valuation/T6RankReductionSteps.lean` (the reduction to rank one, #735). Boxes B7 with A4, A7, and B9 with A6 are described at the commit `05e7fa7`. They are also on the main branch: boxes B7 and A4 and the file `Valuation/T6PerfectCell.lean` (the cell $(n, 0)$ over a perfect field from the cited theorem [KK05], #738), boxes B9 and A6 and the file `Valuation/T6DefectOneCell.lean` (the finitely generated part of the cell $(3, 1)$ from Target T1, and K2 from Target T3, #810), and box A7 and the file `Valuation/T6Proof.lean` (arrow (a) over one field and the final forms with no hypothesis `hred` and no hypothesis `hT1`, #808). So all boxes of tamnd/singularity-lean#687 are on the main branch. The file `Valuation/T3KernelTwo.lean` (#1094, commit `583712f`) is also on the main branch. It proves K2 in Lean and gives the final forms without K2. The final forms are conditional theorems. The kernel K3 and the ground field step `Singularity.LocalUniformizationOfAlgClosedFour` are open, no box proves them, and local uniformization in characteristic $p$ in dimension 4 is not proved. The theorems of Lipman, Cossart and Piltant, Knaf and Kuhlmann [KK05, KK09] and Cutkosky [Cut20] stay cited hypotheses. No reader outside the project has checked the Lean proofs.

### Notes and references

The Lean project is tamnd/singularity-lean, and the plan of Target T6 is tamnd/singularity-lean#687. The definitions of local uniformization follow Volume 3, Section 4.1. The cited theorems are Lipman [Lip78] in transcendence degree 2, Cossart and Piltant [CP08, CP19] in transcendence degree 3, Knaf and Kuhlmann [KK05] for Abhyankar valuations with a separable residue field and [KK09, Theorem 1.5] for the complete case, and Cutkosky [Cut20, Theorem 1.1] for Abhyankar valuations over each field. The reduction to rank one is due to Novacoski and Spivakovsky [NS14]. The model for this section is Section 4.8, which describes the Lean proof of Target T1.
