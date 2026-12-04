---
title: The formal proof
nodes: [SG0000001J, SG000000BQ, SG000000BV, SG000000C9, SG000000C6, SG0000000X, SG0000000K, SG0000001B]
sources: [ZS2, Har, Cut09, CP19, Abh56]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The formal proof

This section is a guide for a student who wants to read the Lean proof of Target T8. The Lean work is in the repository tamnd/singularity-lean, and its plan is the milestone tamnd/singularity-lean#686. For each statement of Sections 12.1 to 12.8, a table gives the Lean name, the file and the status. Then we read one Lean statement line by line, we describe the order of the Lean work, and we list what is still open.

The tables describe the branch `main` of tamnd/singularity-lean at commit a9a6ce2 (4 December 2026), after the pull requests #733 (boxes E5 and E7), #752 (box A1), #756 (box D1), #758 (box D3), #761 (box E9), #762 (box C2), #765 (box A1n), #792 (box S5a) and #837 (box S5b). The pull requests #776, #781, #784, #788, #790, #795, #801, #803, #809, #812, #815, #816, #822, #826, #828 and #833 prove the parts of box S5b (Section 12.14), and #837 puts them together. The rows for Proposition 12.1.7 over any field and for Remark 12.1.16, and the subsection on the known gaps, also use the pull requests #900 (the file `Singularity/Valuation/T8KernelTwoTrivial.lean`) and #901 (the file `Singularity/Valuation/T8AnyField.lean`), which were merged on `main` after commit a9a6ce2. Work in a pull request that is not merged is not on `main`. For such work we give the box of #686 and no Lean name, because the names can still change. A name that is planned and not on `main` is marked as planned.

### The models in Lean

Section 12.2 defines a model as an integral separated scheme of finite type over $k$ with function field $F$. The Lean files do not use schemes for Target T8. They use the models of Zariski (Definition 12.2.14), in the file `Singularity/Valuation/T8Statements.lean`. Write $K$ for the function field and $k$ for the base field. Then:

- An affine model is a $k$-subalgebra $A \subseteq K$ that is finitely generated over $k$ and has fraction field $K$. This is `Singularity.IsAffineModel`.
- A model is a set $M$ of affine models that is nonempty and finite, with the separation condition of Definition 12.2.14: if $A, A' \in M$ lie in a valuation ring $V$, then $A$ lies in the local ring of $A'$ at the center of $V$. This is `Singularity.T8Statements.IsModel`. The local ring of $A'$ at the center of $V$ is `Singularity.centerLocalRing`.
- A valuation $V$ has a center on $M$ if some chart of $M$ lies in $V$. This is `Singularity.T8Statements.HasCenterOn`.
- A morphism $W \to M$ is a domination: for each chart $B$ of $W$ and each $V \supseteq B$, some chart of $M$ lies in the local ring of $B$ at the center of $V$. This is `Singularity.ModelDominates`. All charts have the fraction field $K$, so each morphism is birational.
- A morphism $W \to M$ is proper if it is a domination and each valuation with a center on $M$ has a center on $W$. This is the valuative criterion of properness (Theorem 12.2.7), and it is `Singularity.T8Statements.IsProperBirational`.
- A model is regular if each localization of each chart at a prime is a regular local ring. This is `Singularity.T8Statements.IsRegularModel`.

So separatedness and properness are not theorems about these models. They are part of the definitions, in the valuative form.

### Why the Lean files do not use schemes, and what this costs

Mathlib has schemes, and the statement `Singularity.ResolutionInDim` is about schemes. But Mathlib has no blowups of schemes and no projective morphisms, and it has no theory of birational morphisms between models of a function field. A proof of Target T8 with schemes would first need this theory. The models of Zariski need only subalgebras of a field, valuation rings and localizations, and Mathlib has all of these.

The choice has a cost.

1. There is no blowup. Each construction that uses a blowup, such as the join (Definition 12.2.18), the normalization, or Chow's lemma, must be done again with charts. The join is box B4 of #686.
2. The Lean statements ask for a proper morphism in place of a projective one. For Target T8 this is no change, because Conjecture 12.1.1 asks for a proper morphism. For $\mathrm{Fund}_4$ and $\mathrm{Res}_4^{\rm pr}$ it is a change, and the Lean lines of Sections 12.6 and 12.7 say so.
3. A model of Zariski is separated by definition. A scheme that is not separated, such as the doubled line of Example 12.2.6, has no model of Zariski. Remark 12.2.17 explains this.
4. The comparison of models and models of Zariski (Proposition 12.2.15) is not in Lean. The docstrings of the Lean files argue it in prose only. So a reader who wants Target T8 for schemes must still trust Proposition 12.2.15.

### How to read a named Prop

A theorem in Lean has a proof. A definition of the form `def P : Prop := ...` has no proof. It only gives a name to a statement. We call it a *named Prop*. If the statement is open, then no file proves it, and a theorem can only take it as a hypothesis. In `formalization.yaml` such a name has the kind `statement` and the status `open`.

For example, `Singularity.patchingAlgClosedFour_of_fundamental` in `Singularity/Valuation/OpenCasePatchFund4.lean` has this form:

```lean
theorem patchingAlgClosedFour_of_fundamental (hfund : FundamentalTheoremFour.{u})
    (hreg : regularModification_of_weakLocalUniformization_fundamental_four.{u})
    (hstrong : StrongResolutionOfRegularModificationFour.{u}) : PatchingAlgClosedFour.{u}
```

All four names are named Props. The theorem is proved, but it says only this: if the three open statements hold, then `PatchingAlgClosedFour` holds. It does not prove any of the four. So when you read a Lean theorem, first list its hypotheses that are named Props. The theorem moves the open problem to these hypotheses. It does not make the problem smaller unless the hypotheses are weaker than the conclusion.

The names of the kernels of Section 12.8 are named Props: `Singularity.WeakPrincipalizationFour` for K1, `Singularity.T8FundamentalRoute.KernelTwoFour` for K2, `Singularity.FundamentalTheoremFour` for K3 and `Singularity.ResolutionBaseChangeFour` for K4. The file `Singularity/Valuation/T8FundamentalRoute.lean` adds more open named Props: `RemovalStep` is Step 5 of the proof of Theorem 12.7.13 for one function field, `PrincipalizationGivesRemoval` says that K1 gives `RemovalStep` in dimension 4, and `KernelTwo` is K2 for one function field. It also has two definitions with nothing to prove: `WeakPatchingCondition` is the condition (A$^{\rm w}$)$(N_0)$ of Definition 12.7.12, and `IsCutkoskyData` lists the properties of the models $V_2$ and $V_3$ of Construction 12.7.11. The file `Singularity/Valuation/T8RemovalModel.lean` (pull request #792) adds more named Props. `WeakPrincipalizationFourModel` is the model form of K1, and `RemovalStepProj` is `RemovalStep` with a projective normal $V_3$. The theorem `removalStepProj_of_model` proves that the first gives the second, so it proves the claim of Step 5 (box S5a). `WeakPrincipalizationModelBridge` is box S5b: K1 gives its model form. It is known mathematics (Section 12.14). The file `Singularity/Valuation/T8Bridge.lean` (pull request #837) proves it from the theorem of Nagata: this is `Singularity.T8Bridge.weakPrincipalizationModelBridge_of_nagata`. `KernelTwoFourProj` is K2 in the projective form, with a projective normal $V_3$. It is open, and it gives `KernelTwoFour`.

Some named Props on `main` are known theorems. In `Singularity/Valuation/T8Reductions.lean`, `Singularity.T8Reductions.CompleteNormalCompletion` says that each model has a normal completion. This is the theorem of Nagata on compactification, with the finiteness of the normalization. `Singularity.T8Reductions.ModelRestriction` says that the part of a model where a rational map to a second model is a morphism is again a model. This is the openness of the domain of definition of a rational map, as in Lemma 12.2.23 (EGA I, Proposition 7.2.1). Box E9 of #686 (pull request #761) proves `ModelRestriction` with no hypothesis: this is `Singularity.T8Completion.modelRestriction` in `Singularity/Valuation/T8Completion.lean`. It does not prove `CompleteNormalCompletion` with no hypothesis. It proves the parts that the route to Target T8 uses, and it derives the full statement from the named Prop `Singularity.T8Completion.NagataCompactification`, the theorem of Nagata (1962) for the models of Zariski, by `Singularity.T8Completion.completeNormalCompletion_of_nagataCompactification`. The theorem of Nagata is a known theorem, and Lean does not prove it. The named Prop `Singularity.T8Bridge.NagataCompactificationFour p` is this theorem for the function fields of transcendence degree 4 over the algebraically closed fields of characteristic $p$. It is the hypothesis of box S5b. In `Singularity/Valuation/T8TwoModelsSurface.lean`, `Singularity.T8TwoModelsSurface.ResolutionOfSurfaces` is resolution of surfaces for the models of Zariski over each field, the theorem of Lipman (1978). It is a known theorem, and Lean does not prove it. In `Singularity/Valuation/T8Bookkeeping.lean`, `Singularity.T8Bookkeeping.ModelResolutionBridge` says that resolution for schemes gives resolution for the models of Zariski. It is the link of Proposition 12.2.15, and the Lean files do not prove it. A theorem with these hypotheses is proved, but it is not yet a theorem with no hypotheses.

### The status values

The column Status of each table has one of these values.

- *proved on main*: a theorem on `main` proves the statement, or the part of it that the row names.
- *proved on main, with named hypotheses*: a theorem on `main` proves the statement, but it takes one or more named Props as hypotheses. The column Lean name gives these named Props. The row is not a proof with no hypotheses.
- *stated and open*: a named Prop on `main` states the statement, and no file proves it.
- *open in #686, box X*: box X of #686 asks for this statement. The box is not done, and its work is not on `main`.
- *not formalized*: there is no Lean statement on `main`, and no box of #686 works on it now.
- *defined on main*: a definition of the handbook has a Lean definition on `main`. A definition has nothing to prove, so we use this value for definitions only.

The column Lean name gives full names. If a name is only related to the statement, the column says so. All files are in tamnd/singularity-lean.

### Section 12.1

| Statement | Lean name | File | Status |
|---|---|---|---|
| Conjecture 12.1.1 (Target T8) | `Singularity.T8Statements.PatchFour` | `Singularity/Valuation/T8Statements.lean` | stated and open |
| Conjecture 12.1.1 over an algebraically closed field | `Singularity.T8Reductions.PatchFourAlgClosed` | `Singularity/Valuation/T8Reductions.lean` | stated and open |
| Definition 12.1.2, parts 1 and 2 | `Singularity.LocalUniformizationInDim`, `Singularity.ResolutionInDim`, over all fields of characteristic $p$ at once | `Singularity/Statements/LocalUniformization.lean`, `Singularity/Statements/Main.lean` | defined on main |
| Definition 12.1.2, part 3, for $n = 4$ and all fields of characteristic $p$ | `Singularity.resolution_of_localUniformization_four` | `Singularity/Statements/LocalUniformization.lean` | stated and open |
| Definition 12.1.3, part 2 (affine form) | `Singularity.HasLocalUniformization` | `Singularity/Statements/LocalUniformization.lean` | defined on main |
| Definition 12.1.3, part 4 (weak form) | inside `Singularity.WeakLocalUniformizationInDim` | `Singularity/Statements/Fundamental.lean` | defined on main |
| Definition 12.1.3, part 5 (embedded form, for affine models) | `Singularity.T8Statements.HasEmbeddedLocalUniformization` | `Singularity/Valuation/T8Statements.lean` | defined on main |
| Definition 12.1.3, parts 1 and 3 | none | none | not formalized |
| Lemma 12.1.4, part 1, first claim (for the affine forms) | `Singularity.T8Statements.hasLocalUniformization_of_hasEmbeddedLocalUniformization` | `Singularity/Valuation/T8Statements.lean` | proved on main |
| Lemma 12.1.4, the other claims | none | none | not formalized |
| Proposition 12.1.6, parts 1 and 2 | none | none | not formalized |
| Proposition 12.1.6, part 3, for models of Zariski | `Singularity.T8Bookkeeping.modelResolutionFour_iff_twoModelsFour`, `Singularity.T8Bookkeeping.patchFour_of_modelResolutionFour`, `Singularity.T8Bookkeeping.modelResolutionFour_of_patchFour` (box C4) | `Singularity/Valuation/T8Bookkeeping.lean` | proved on main |
| Proposition 12.1.7, for models of Zariski | `Singularity.T8Reductions.patchFourAlgClosed_of_fundamentalTheoremInDim` (box E8), with `Singularity.T8Reductions.CompleteNormalCompletion` and `Singularity.T8Reductions.ModelRestriction` as hypotheses | `Singularity/Valuation/T8Reductions.lean` | proved on main, with named hypotheses |
| Proposition 12.1.7, for models of Zariski, without the known statements | `Singularity.T8Completion.patchFourAlgClosed_of_fundamentalTheoremInDim'` (box E9), with $\mathrm{Fund}_4$ as its only hypothesis | `Singularity/Valuation/T8Completion.lean` | proved on main, with named hypotheses |
| Proposition 12.1.7 over any field, for one function field and models of Zariski | `Singularity.T8Completion.patchFour_conclusion_of_fundamentalPair'`, with the conclusion of $\mathrm{Fund}_4$ (`Singularity.T8Reductions.FundamentalPair`) as its only hypothesis | `Singularity/Valuation/T8Completion.lean` | proved on main, with named hypotheses |
| Proposition 12.1.7 and Theorem 12.7.13 over any field, together | `Singularity.T8AnyField.patchFour_conclusion_of_kernelsProj_of_nagata` for one field, and `Singularity.T8AnyField.patchFour_of_kernelsProj_of_nagata_allFields` for all fields of characteristic $p$, with K1, K2 in the projective form and the theorem of Nagata over each field as hypotheses | `Singularity/Valuation/T8AnyField.lean` | proved on main, with named hypotheses |
| Proposition 12.1.8 | `Singularity.resolution_of_localUniformization_four_iff` | `Singularity/Valuation/OpenCasePatchFund4.lean` | proved on main |
| Conjecture 12.1.9 (K1) | `Singularity.WeakPrincipalizationFour` | `Singularity/Statements/Principalization.lean` | stated and open |
| Conjecture 12.1.10 (K2) | `Singularity.T8FundamentalRoute.KernelTwoFour`, with complete normal models | `Singularity/Valuation/T8FundamentalRoute.lean` | stated and open |
| Conjecture 12.1.10 (K2), in the projective form | `Singularity.T8RemovalModel.KernelTwoFourProj`, with a projective normal $V_3$ | `Singularity/Valuation/T8RemovalModel.lean` | stated and open |
| Conjecture 12.1.11 (K4) | `Singularity.ResolutionBaseChangeFour` | `Singularity/Valuation/OpenCasePatchFund4.lean` | stated and open |
| K1 and K2 in the projective form, and the theorem of Nagata, over each field of characteristic $p$ (the premises of the relations after Conjecture 12.1.11) | `Singularity.T8AnyField.WeakPrincipalizationFourAllFields`, `Singularity.T8AnyField.KernelTwoFourProjAllFields`, `Singularity.T8AnyField.NagataCompactificationFourAllFields` | `Singularity/Valuation/T8AnyField.lean` | stated and open |
| The two relations after Conjecture 12.1.11 | none | none | not formalized |
| Proposition 12.1.12, for models of Zariski | `Singularity.T8FundamentalRoute.fundamentalTheoremInDim_of_kernelTwo` (box E5), with K1, `Singularity.T8FundamentalRoute.PrincipalizationGivesRemoval`, `Singularity.T8FundamentalRoute.KernelTwoFour` and `Singularity.T8Reductions.CompleteNormalCompletion` as hypotheses | `Singularity/Valuation/T8FundamentalRoute.lean` | proved on main, with named hypotheses |
| Proposition 12.1.12, for models of Zariski, without the completion | `Singularity.T8AssemblyNoCompletion.fundamentalTheoremInDim_of_kernelTwo'` (box A1n), with K1, `PrincipalizationGivesRemoval` and `KernelTwoFour` as its only hypotheses | `Singularity/Valuation/T8AssemblyNoCompletion.lean` | proved on main, with named hypotheses |
| Proposition 12.1.12, for models of Zariski, in the projective form | `Singularity.T8RemovalModel.fundamentalTheoremInDim_of_kernelTwoProj`, with K1, `Singularity.T8RemovalModel.PrincipalizationGivesRemovalProj` and `Singularity.T8RemovalModel.KernelTwoFourProj` as its only hypotheses | `Singularity/Valuation/T8RemovalModel.lean` | proved on main, with named hypotheses |
| Corollary 12.1.13, for models of Zariski | `Singularity.T8AssemblyNoCompletion.patchFourAlgClosed_of_kernels'` (box A1n), with K1, `PrincipalizationGivesRemoval` and `KernelTwoFour` as its only hypotheses | `Singularity/Valuation/T8AssemblyNoCompletion.lean` | proved on main, with named hypotheses |
| Corollary 12.1.13, the form with two models | `Singularity.T8AssemblyNoCompletion.twoModelsFourAlgClosed_of_kernels'` (box A1n), with the same three hypotheses | `Singularity/Valuation/T8AssemblyNoCompletion.lean` | proved on main, with named hypotheses |
| Corollary 12.1.13, for models of Zariski, with Step 5 proved | `Singularity.T8RemovalModel.patchFourAlgClosed_of_kernelsProj` (boxes S5a and A1n), with K1, the bridge `Singularity.T8RemovalModel.WeakPrincipalizationModelBridge` (box S5b) and K2 in the projective form `Singularity.T8RemovalModel.KernelTwoFourProj` as its only hypotheses | `Singularity/Valuation/T8RemovalModel.lean` | proved on main, with named hypotheses |
| Corollary 12.1.13, the form with two models, with Step 5 proved | `Singularity.T8RemovalModel.twoModelsFourAlgClosed_of_kernelsProj`, with the same three hypotheses | `Singularity/Valuation/T8RemovalModel.lean` | proved on main, with named hypotheses |
| Corollary 12.1.13, for models of Zariski, with Step 5 and the bridge proved | `Singularity.T8Bridge.patchFourAlgClosed_of_kernelsProj_of_nagata` (boxes S5a, S5b and A1n), with K1, K2 in the projective form `Singularity.T8RemovalModel.KernelTwoFourProj` and the theorem of Nagata `Singularity.T8Bridge.NagataCompactificationFour` as its only hypotheses | `Singularity/Valuation/T8Bridge.lean` | proved on main, with named hypotheses |
| Corollary 12.1.13, the form with two models, with Step 5 and the bridge proved | `Singularity.T8Bridge.twoModelsFourAlgClosed_of_kernelsProj_of_nagata`, with the same three hypotheses | `Singularity/Valuation/T8Bridge.lean` | proved on main, with named hypotheses |
| Remark 12.1.16, part 1 (the trivial pair) | `Singularity.T8KernelTwoTrivial.kernelTwo_of_fundamentalPair`, `Singularity.T8KernelTwoTrivial.kernelTwoProj_of_fundamentalPairProj`, with `Singularity.T8KernelTwoTrivial.exists_regularLocusModel`, `Singularity.T8KernelTwoTrivial.isCutkoskyData_self` and `Singularity.T8KernelTwoTrivial.weakPatchingCondition_self` | `Singularity/Valuation/T8KernelTwoTrivial.lean` | proved on main |
| Remark 12.1.16, part 2 | `Singularity.T8KernelTwoTrivial.kernelTwo_iff_fundamentalPair` with Step 5 (`Singularity.T8FundamentalRoute.RemovalStep`), and `Singularity.T8KernelTwoTrivial.kernelTwoProj_iff_fundamentalPair_and_regularProjectiveChow` with Step 5 in the projective form | `Singularity/Valuation/T8KernelTwoTrivial.lean` | proved on main, with named hypotheses |
| Remark 12.1.16, part 3 | `Singularity.T8KernelTwoTrivial.regularProjectiveChow_of_kernelTwoProj`, `Singularity.T8KernelTwoTrivial.regularProjectiveChowFour_of_kernelTwoFourProj` | `Singularity/Valuation/T8KernelTwoTrivial.lean` | proved on main |
| $\mathrm{RegChow}_4$ (Remark 12.1.16) | `Singularity.T8KernelTwoTrivial.RegularProjectiveChowFour` | `Singularity/Valuation/T8KernelTwoTrivial.lean` | stated and open |
| Corollary 12.1.13, the older form | `Singularity.T8Assembly.patchFourAlgClosed_of_kernels`, `Singularity.T8Assembly.twoModelsFourAlgClosed_of_kernels` (box A1), with K1, `PrincipalizationGivesRemoval`, `KernelTwoFour`, `CompleteNormalCompletion` and `ModelRestriction` as hypotheses | `Singularity/Valuation/T8Assembly.lean` | proved on main, with named hypotheses |

The Lean form of Target T8 is for one model at a time, as in Conjecture 12.1.1. The docstrings of `T8Statements.lean` use the numbers of Section 2.9: `PatchFour` is Conjecture 2.9.7, `PatchFourEmbedded` is Conjecture 2.9.8 and `TwoModelsFour` is Conjecture 2.9.9.

### Section 12.2

| Statement | Lean name | File | Status |
|---|---|---|---|
| Definition 12.2.1 | none; the Lean files use the models of Definition 12.2.14 | none | not formalized |
| Definition 12.2.2 | `Singularity.valuationCenter` (on an affine model), `Singularity.T8Statements.HasCenterOn` | `Singularity/Statements/LocalUniformization.lean`, `Singularity/Valuation/T8Statements.lean` | defined on main |
| Lemma 12.2.3 | `Singularity.exists_center_iff` | `Singularity/Valuation/Center.lean` | proved on main |
| Lemma 12.2.4 | none | none | not formalized |
| Proposition 12.2.5 | `Singularity.Scheme.eq_of_isCenter` | `Singularity/Valuation/SchemeCenter.lean` | proved on main |
| Theorem 12.2.7 | none; it is cited, and the Lean models build the criteria into the definitions | none | not formalized |
| Proposition 12.2.8, part 1 | `Singularity.Scheme.existsUnique_isCenter` | `Singularity/Valuation/CenterExists.lean` | proved on main |
| Proposition 12.2.8, part 2, for models of Zariski | `Singularity.T8Models.centerLocalRing_subset_of_modelDominates`, `Singularity.T8Models.hasCenterOn_of_modelDominates` | `Singularity/Valuation/T8Models.lean` | proved on main |
| Proposition 12.2.8, part 3, for models of Zariski | part of the definition `Singularity.T8Statements.IsProperBirational` | `Singularity/Valuation/T8Statements.lean` | defined on main |
| Theorem 12.2.10, Lemmas 12.2.11 and 12.2.12 | none | none | not formalized |
| Proposition 12.2.13 | none; Lean takes domination as the definition of a morphism, `Singularity.ModelDominates` | `Singularity/Statements/Fundamental.lean` | not formalized |
| Definition 12.2.14 | `Singularity.T8Statements.IsModel` (it also asks that $M$ is nonempty), `Singularity.IsCompleteNormalModel` | `Singularity/Valuation/T8Statements.lean`, `Singularity/Statements/Fundamental.lean` | defined on main |
| The claim after Definition 12.2.14 that $A_\nu = A'_\nu$ | `Singularity.T8Models.centerLocalRing_eq_of_isModel` | `Singularity/Valuation/T8Models.lean` | proved on main |
| Proposition 12.2.15 | none; the docstrings argue it in prose | none | not formalized |
| Definition 12.2.18 and Proposition 12.2.19 (the join), for models of Zariski, with proper in place of projective in part 3 | `Singularity.T8Join.join`, `Singularity.T8Join.isModel_join`, `Singularity.T8Join.modelDominates_join_left`, `Singularity.T8Join.modelDominates_join_right`, `Singularity.T8Join.isProperBirational_join_left`, `Singularity.T8Join.isProperBirational_join_right`, `Singularity.T8Join.hasCenterOn_join_iff` (box B4) | `Singularity/Valuation/T8Join.lean` | proved on main |
| Lemmas 12.2.20 and 12.2.23 | none | none | not formalized |
| Lemma 12.2.23, a related form for models of Zariski | the statement `Singularity.T8Reductions.ModelRestriction`, proved by `Singularity.T8Completion.modelRestriction` (box E9) with no hypothesis | `Singularity/Valuation/T8Reductions.lean`, `Singularity/Valuation/T8Completion.lean` | proved on main |
| Theorem 12.2.24, for a normal model of Zariski and a complete model of Zariski | `Singularity.T8FundamentalLocus.isDefinedAt_of_ringKrullDim_le_one`, `Singularity.T8FundamentalLocus.not_isInFundamentalLocus_of_ringKrullDim_le_one` (box D1) | `Singularity/Valuation/T8FundamentalLocus.lean` | proved on main |

The theorems `Singularity.T8Models.modelDominates_trans` and `Singularity.T8Models.isProperBirational_trans` prove that a composite of morphisms of models is a morphism, and that a composite of proper morphisms is proper. The handbook uses these facts without a number.

### Section 12.3

| Statement | Lean name | File | Status |
|---|---|---|---|
| Definition 12.3.1 | `Singularity.ZariskiRiemann` | `Singularity/Valuation/ZariskiRiemann.lean` | defined on main |
| Theorem 12.3.2 | `Singularity.ZariskiRiemann.compactSpace` | `Singularity/Valuation/ZariskiRiemann.lean` | proved on main |
| Proposition 12.3.3 | `Singularity.ZariskiRiemann.continuous_and_surjective_centerMap` | `Singularity/Valuation/CenterMap.lean` | proved on main |
| Lemma 12.3.5 | none | none | not formalized |
| Theorem 12.3.6 | `Singularity.Algebra.isOpen_regularLocus_of_field`, `Singularity.regularLocus_isOpen_of_field` | `Singularity/Algebra/RegularLocusField.lean`, `Singularity/Scheme/RegularLocus.lean` | proved on main |
| Theorem 12.3.6, used for the charts of a model of Zariski | `Singularity.T8RegularLocus.isOpen_regularLocus_of_isAffineModel`, `Singularity.T8RegularLocus.isOpen_regularLocus_of_isModel` (box B6) | `Singularity/Valuation/T8RegularLocus.lean` | proved on main |
| Corollary 12.3.7 | `Singularity.isOpen_setOf_regularCenter`, with the openness of the regular locus as a hypothesis; with no such hypothesis, `Singularity.T8RegularLocus.isOpen_regularCenterSet` and `Singularity.T8RegularLocus.isOpen_setOf_hasRegularCenterOn_of_isModel` | `Singularity/Valuation/OstrowskiCases.lean`, `Singularity/Valuation/T8RegularLocus.lean` | proved on main |
| Lemma 12.3.8 | none | none | not formalized |
| Lemma 12.3.8, a related form in terms of valuations | `Singularity.T8CompactnessIdeal.isOpen_setOf_isPrincipalAtCenter`, `Singularity.T8CompactnessIdeal.isOpen_regularPrincipalCenterSet` (box C2) | `Singularity/Valuation/T8CompactnessIdeal.lean` | proved on main |
| Theorem 12.3.9, part 1, for models of Zariski, with proper in place of projective | `Singularity.T8Compactness.exists_finset_regularCenter_of_isModel`, `Singularity.T8Compactness.exists_finset_isProperBirational_hasRegularCenterOn` (box C1) | `Singularity/Valuation/T8Compactness.lean` | proved on main |
| Theorem 12.3.9, part 2, for models of Zariski, with proper in place of projective | `Singularity.T8CompactnessIdeal.exists_finset_regularPrincipalCenter_of_isModel`, `Singularity.T8CompactnessIdeal.exists_finset_isProperBirational_isPrincipalAtCenter`, `Singularity.T8CompactnessIdeal.exists_finset_isProperBirational_isInvertibleAt` (box C2) | `Singularity/Valuation/T8CompactnessIdeal.lean` | proved on main |
| Corollary 12.3.10 | none | none | not formalized |

Two theorems on `main` are steps of Theorem 12.3.9. The theorem `Singularity.ZariskiRiemann.exists_finset_forall_exists_centerMap_mem` in `Singularity/Valuation/ZariskiRiemannCover.lean` says that finitely many affine charts cover the Zariski-Riemann space. The theorem `Singularity.exists_finset_affineModel_regularCenter` in `Singularity/Valuation/OstrowskiCases.lean` is part 1 for all of $\operatorname{ZR}(K/k)$, with two hypotheses: local uniformization for each valuation, and the openness of the regular locus of each affine model. Box B6 removes the second hypothesis: `Singularity.T8RegularLocus.exists_finset_affineModel_regularCenter_of_hasLocalUniformization` has only the first one. Box C1 then gives part 1 for the valuations with a center on one model $X$. Its only hypothesis is local uniformization for these valuations. Box C2 (pull request #762) gives part 2 in the same form. Its hypothesis is the embedded form `HasEmbeddedLocalUniformization` for each valuation with a center on $X$, and the ideal is a nonzero ideal on each chart of $X$ (`Singularity.T8CompactnessIdeal.IsNonzeroIdealOn`). As in C1, the open sets $U_i$ are sets of valuations, here `Singularity.T8CompactnessIdeal.regularPrincipalCenterSet`.

### Section 12.4

| Statement | Lean name | File | Status |
|---|---|---|---|
| Definition 12.4.1, regular modification | `Singularity.IsRegularModification`, `Singularity.RegularModificationInDim` | `Singularity/Statements/Fundamental.lean` | defined on main |
| Definition 12.4.1, parts 1 to 3, for $n = 4$ | `Singularity.T8Statements.TwoModelsFour`, `Singularity.T8Statements.PatchFour`, `Singularity.T8Statements.PatchFourEmbedded` | `Singularity/Valuation/T8Statements.lean` | stated and open |
| Theorem 12.4.3, for models of Zariski | `Singularity.T8Bookkeeping.exists_isRegularModel_of_twoModels` (each dimension), `Singularity.T8Bookkeeping.patchFour_of_twoModelsFour` (box C3, $n = 4$) | `Singularity/Valuation/T8Bookkeeping.lean` | proved on main |
| Theorem 12.4.4, for $n = 4$ and models of Zariski | `Singularity.T8Bookkeeping.twoModelsFour_of_modelResolutionFour`, `Singularity.T8Bookkeeping.modelResolutionFour_iff_twoModelsFour` (box C4) | `Singularity/Valuation/T8Bookkeeping.lean` | proved on main |
| Theorem 12.4.4, for each $n$ and models of Zariski | `Singularity.T8TwoModelsSurface.twoModelsInDim_of_modelResolutionInDim`, `Singularity.T8TwoModelsSurface.modelResolutionInDim_iff_twoModelsInDim` (box D3) | `Singularity/Valuation/T8TwoModelsSurface.lean` | proved on main |
| Corollary 12.4.5 | none | none | not formalized |
| Proposition 12.4.7, for $n = 4$ | `Singularity.T8Statements.patchFourEmbedded_of_patchFour` | `Singularity/Valuation/T8Statements.lean` | proved on main |
| Theorem 12.4.9, for $n = 4$ and models of Zariski | `Singularity.T8Bookkeeping.charZero_of_resolutionInDim` (box C6), with `Singularity.ResolutionInDim 0 4` and `Singularity.T8Bookkeeping.ModelResolutionBridge` as hypotheses | `Singularity/Valuation/T8Bookkeeping.lean` | proved on main, with named hypotheses |
| Lemma 12.4.11, part 1 | `Singularity.Fidelity.hasLocalUniformization_top` | `Singularity/Fidelity/LocalUniformization.lean` | proved on main |
| Lemma 12.4.11, parts 2 and 3 | none | none | not formalized |
| Proposition 12.4.12 | none; a related reduction is `Singularity.localUniformizationFour_iff_zeroDimensional` | `Singularity/Valuation/ResidueTranscendenceReduction.lean` | not formalized |
| Proposition 12.4.13 | none | none | not formalized |

In `TwoModelsFour` the last condition of $\mathrm{E}_4$ reads: each valuation with a regular center on $X_1$ or on $X_2$ has a regular center on $Y$. This is the inclusion $\pi_1^{-1}(\operatorname{Reg} X_1) \cup \pi_2^{-1}(\operatorname{Reg} X_2) \subseteq \operatorname{Reg} Y$ in terms of valuations, because each point of a model is the center of some valuation. Exercise 1 asks for the details.

### Section 12.5

| Statement | Lean name | File | Status |
|---|---|---|---|
| Corollary 12.5.1 | none; the bound of Theorem 12.2.24 that it uses is box D1 | none | not formalized |
| Lemma 12.5.3 | `Singularity.Algebra.exists_isQuadraticTransform_of_ne` | `Singularity/Algebra/QuadraticFactorization.lean` | proved on main |
| Theorem 12.5.4 | `Singularity.Algebra.exists_quadraticTransform_chain` | `Singularity/Algebra/QuadraticFactorization.lean` | proved on main |
| Theorem 12.5.5 and Corollary 12.5.6 | none | none | not formalized |
| Theorem 12.5.7 (Lipman) | none; the statement $\mathrm{Res}_2$ is the definition `Singularity.ResolutionInDim` at $n = 2$ | `Singularity/Statements/Main.lean` | not formalized |
| Theorem 12.5.8, the claim $\mathrm{E}_2$, for models of Zariski | `Singularity.T8TwoModelsSurface.twoModelsTwo_of_resolutionOfSurfaces`, `Singularity.T8TwoModelsSurface.exists_twoModels_of_resolutionOfSurfaces` (box D3), with `Singularity.T8TwoModelsSurface.ResolutionOfSurfaces` as a hypothesis | `Singularity/Valuation/T8TwoModelsSurface.lean` | proved on main, with named hypotheses |
| Theorem 12.5.8, the other claims | none | none | not formalized |
| Example 12.5.10, the chart algebra | `Singularity.T8Example.isRegularLocalRing_modelChart_iff_ne`, `Singularity.T8Example.isRegularLocalRing_joinChart_iff_ne`, `Singularity.T8Example.blowup_chartA` and the other chart equalities (box D4, pull request #771) | `Singularity/Valuation/T8Example.lean` | proved on main; the gluing of the charts into models is not formalized |

Box D2 of #686 was merged into `main` in pull request #706. The Lean proof of Theorem 12.5.4 is the proof of Abhyankar in the form of Huneke and Swanson (Theorem 14.5.2 of their book on integral closure). It does not use a valuation that dominates $T$, as the handbook proof does. It uses an induction on the orders of the denominators of a regular system of parameters of $T$. The definition `Singularity.Algebra.IsQuadraticTransform` is Volume 5, Definition 1.1.2, for local subrings of a field. The Lean form of the chain $A = A_0 \subseteq \dots \subseteq A_n = T$ is the reflexive transitive closure `Relation.ReflTransGen IsQuadraticTransform A T`.

Box D3 was merged in pull request #758. The named Prop `Singularity.T8TwoModelsSurface.ResolutionOfSurfaces` says that each model of Zariski of dimension 2 has a regular model that is proper and birational over it. It is the form of Theorem 12.5.7 (Lipman) for models of Zariski. Lipman's theorem is known, but Lean does not prove it, and the link from schemes to models of Zariski is not in Lean either. So the Lean form of $\mathrm{E}_2$ is proved with this named Prop as a hypothesis. It holds over each field $k$, and the model $Y$ is regular.

### Section 12.6

| Statement | Lean name | File | Status |
|---|---|---|---|
| Definition 12.6.1 | `Singularity.FundamentalTheoremInDim` | `Singularity/Statements/Fundamental.lean` | defined on main |
| Definition 12.6.1, for $n = 4$ ($\mathrm{Fund}_4$) | `Singularity.FundamentalTheoremFour`, with complete normal models in place of projective ones | `Singularity/Statements/Fundamental.lean` | stated and open |
| Theorems 12.6.2 and 12.6.3 (cited) | none | none | not formalized |
| Lemmas 12.6.4 and 12.6.5 | none | none | not formalized |
| Theorem 12.6.6 and Corollary 12.6.7 | none | none | not formalized |
| Lemma 12.6.8 and Corollary 12.6.9 | none | none | not formalized |
| Theorems 12.6.10, 12.6.11 and 12.6.13 | none | none | not formalized |

### Section 12.7

| Statement | Lean name | File | Status |
|---|---|---|---|
| Definition 12.7.1, parts 1 and 4 | `Singularity.RegularModificationInDim`, `Singularity.WeakLocalUniformizationInDim` | `Singularity/Statements/Fundamental.lean` | defined on main |
| Theorem 12.7.2, the statement | `Singularity.regularModification_of_weakLocalUniformization_fundamental_four` | `Singularity/Valuation/OpenCasePatchFund4.lean` | stated and open |
| Theorem 12.7.2, part 1, with complete normal models | `Singularity.T8Reductions.exists_regular_of_weakLocalUniformization_fundamental` (box E3), with `Singularity.T8Reductions.CompleteNormalCompletion` as a hypothesis | `Singularity/Valuation/T8Reductions.lean` | proved on main, with named hypotheses |
| Proposition 12.7.4 | none; the equivalence of its two statements is not in Lean | none | not formalized |
| The passage of Proposition 12.7.4, open by Remark 12.7.5 | `Singularity.StrongResolutionOfRegularModificationFour` (box E4) | `Singularity/Valuation/OpenCasePatchFund4.lean` | stated and open |
| Lemmas 12.7.6, 12.7.7 and 12.7.9 | none | none | not formalized |
| Lemma 12.7.8, the claim on centers, for the join of models of Zariski without the normalization | `Singularity.T8FundamentalRoute.hasRegularCenterOn_join_left`, `Singularity.T8FundamentalRoute.hasRegularCenterOn_join_right` (box E5) | `Singularity/Valuation/T8FundamentalRoute.lean` | proved on main |
| Definition 12.7.10, part 1 | `Singularity.WeakPrincipalizationFour` | `Singularity/Statements/Principalization.lean` | defined on main |
| Construction 12.7.11 | none; the properties of $V_2$ and $V_3$ that the proof uses are `Singularity.T8FundamentalRoute.IsCutkoskyData` | `Singularity/Valuation/T8FundamentalRoute.lean` | not formalized |
| Definition 12.7.12, in topological form | `Singularity.WeakPatching` | `Singularity/Scheme/PatchingChains.lean` | defined on main |
| Definition 12.7.12, for models of Zariski | `Singularity.T8FundamentalRoute.WeakPatchingCondition` | `Singularity/Valuation/T8FundamentalRoute.lean` | defined on main |
| Theorem 12.7.13, for models of Zariski | `Singularity.T8FundamentalRoute.fundamentalOn_univ_of_weakPatchingCondition` (part 1), `Singularity.T8FundamentalRoute.fundamentalOn_of_weakPatchingCondition` (part 2), `Singularity.T8FundamentalRoute.fundamentalTheoremInDim_of_kernelTwo` (the last sentence) (box E5), with `Singularity.T8Reductions.CompleteNormalCompletion` and Step 5 (`Singularity.T8FundamentalRoute.RemovalStep`) as hypotheses | `Singularity/Valuation/T8FundamentalRoute.lean` | proved on main, with named hypotheses |
| Theorem 12.7.13, part 2 and the last sentence, without the completion | `Singularity.T8AssemblyNoCompletion.fundamentalOn_of_weakPatchingCondition'`, `Singularity.T8AssemblyNoCompletion.fundamentalTheoremInDim_of_kernelTwo'` (box A1n), with Step 5 as the only hypothesis besides K1 and K2 | `Singularity/Valuation/T8AssemblyNoCompletion.lean` | proved on main, with named hypotheses |
| Theorem 12.7.13, part 2, with a projective normal $V_3$ and without the completion | `Singularity.T8RemovalModel.fundamentalOn_of_weakPatchingConditionProj` (box E5 in the projective form), with `Singularity.T8RemovalModel.RemovalStepProj` as its only hypothesis | `Singularity/Valuation/T8RemovalModel.lean` | proved on main, with named hypotheses |
| Step 5 of the proof of Theorem 12.7.13, the claim, for models of Zariski, from the model form of K1 | `Singularity.T8RemovalModel.removalStepProj_of_model` (box S5a): `WeakPrincipalizationFourModel k K` gives `RemovalStepProj k K` | `Singularity/Valuation/T8RemovalModel.lean` | proved on main |
| Step 5 of the proof of Theorem 12.7.13, from K1 | `Singularity.T8RemovalModel.principalizationGivesRemovalProj_of_bridge`, with the bridge `Singularity.T8RemovalModel.WeakPrincipalizationModelBridge` (box S5b) as a hypothesis | `Singularity/Valuation/T8RemovalModel.lean` | proved on main, with named hypotheses |
| Step 5 of the proof of Theorem 12.7.13, the bridge from K1 to its model form (Theorem 12.14.14) | `Singularity.T8Bridge.weakPrincipalizationModelBridge_of_nagata` (box S5b): the theorem of Nagata `Singularity.T8Bridge.NagataCompactificationFour p` gives `WeakPrincipalizationModelBridge p` | `Singularity/Valuation/T8Bridge.lean` | proved on main, with named hypotheses |
| Step 5 of the proof of Theorem 12.7.13, the stronger form for each complete normal $V_3$ | `Singularity.T8FundamentalRoute.RemovalStep`, `Singularity.T8FundamentalRoute.PrincipalizationGivesRemoval` | `Singularity/Valuation/T8FundamentalRoute.lean` | stated and open |
| Theorem 12.7.15, in topological form | `Singularity.weakPatching_iff_not_hasBadChain` | `Singularity/Scheme/PatchingChains.lean` | proved on main |
| Corollary 12.7.16, parts 1 and 4 | `Singularity.weakPatching_of_subset`, `Singularity.not_weakPatching_of_meets` | `Singularity/Scheme/PatchingChains.lean` | proved on main |
| Corollary 12.7.16, parts 2 and 3 | none | none | not formalized |
| Proposition 12.7.18, for models of Zariski | `Singularity.T8FundamentalRoute.exists_divisorial_centers`, `Singularity.T8FundamentalRoute.fundamentalOn_of_divisorial` (box E7), with `Singularity.T8Reductions.CompleteNormalCompletion` as a hypothesis | `Singularity/Valuation/T8FundamentalRoute.lean` | proved on main, with named hypotheses |
| Definition 12.7.20, part 2 | `Singularity.EmbeddedResolutionThreefoldBoundaryIso` | `Singularity/Statements/Principalization.lean` | defined on main |
| Lemmas 12.7.21 to 12.7.26 and Corollary 12.7.28 | none | none | not formalized |
| Theorem 12.7.29 | `Singularity.weakPrincipalization_of_embeddedResolution` (box E6), for infinite perfect fields | `Singularity/Statements/Principalization.lean` | stated and open |
| Theorem 12.7.29, applied over an algebraically closed field | `Singularity.T8FundamentalRoute.weakPrincipalizationFour_of_embeddedResolution_of_isAlgClosed`, with `Singularity.weakPrincipalization_of_embeddedResolution` as a hypothesis | `Singularity/Valuation/T8FundamentalRoute.lean` | proved on main, with named hypotheses |
| Corollary 12.7.31, parts 1 and 2, for models of Zariski | `Singularity.T8FundamentalRoute.fundamentalTheoremInDim_of_embeddedResolution`, `Singularity.T8FundamentalRoute.patchFourAlgClosed_of_embeddedResolution`, with Theorem 3.29.11, $\mathrm{Emb}_3^{\rm bd,iso}$, Step 5, K2 and the known statements of box E9 as hypotheses | `Singularity/Valuation/T8FundamentalRoute.lean` | proved on main, with named hypotheses |
| Corollary 12.7.31, part 3 | none | none | not formalized |

The statement of Theorem 12.7.2 is a named Prop, so its status is "stated and open", although Theorem 12.7.2 is a theorem of the handbook. Box E3 of #686 is done, but it does not prove this named Prop. It proves part 1 of Theorem 12.7.2 in the form with complete normal models: `Singularity.T8Reductions.exists_regular_of_weakLocalUniformization_fundamental` says that $\mathrm{LU}_4^-$ and $\mathrm{Fund}_4$ give a regular complete normal model that dominates a given complete normal model. It takes `Singularity.T8Reductions.CompleteNormalCompletion` as a hypothesis. The named Prop is about schemes, and the T8 files work with models of Zariski. A Lean proof of the named Prop needs the link of Proposition 12.2.15, which is not in Lean. The same holds for Theorem 12.7.29 (box E6): its statement is a named Prop, and no file proves it. Pull request #733 only applies it. The theorem `Singularity.T8FundamentalRoute.weakPrincipalizationFour_of_embeddedResolution_of_isAlgClosed` takes the named Prop as a hypothesis and specializes it to an algebraically closed field, and `patchFourAlgClosed_of_embeddedResolution` uses it in the same way. So Theorem 3.29.11 enters the Lean route as a named hypothesis, and box E6 stays open. The named Prop of box E4 is different: it is the passage from a regular modification to a resolution, and it is open in the handbook too (Remark 12.7.5). The handbook route to Target T8 does not need it.

### Section 12.8

| Statement | Lean name | File | Status |
|---|---|---|---|
| Definition 12.8.1 | `Singularity.WeakPrincipalizationFour`, `Singularity.VeryWeakPrincipalizationFour` | `Singularity/Statements/Principalization.lean` | defined on main |
| Definition 12.8.2 | `Singularity.EmbeddedResolutionThreefoldBoundary`, `Singularity.EmbeddedResolutionThreefoldBoundaryIso` | `Singularity/Statements/Principalization.lean` | defined on main |
| Definition 12.8.3, the condition (A$^{\rm w}$) in topological form | `Singularity.WeakPatching` | `Singularity/Scheme/PatchingChains.lean` | defined on main |
| Conjecture 12.8.4 (K1) | `Singularity.WeakPrincipalizationFour` | `Singularity/Statements/Principalization.lean` | stated and open |
| Proposition 12.8.5, the arrows into K1 | `Singularity.weakPrincipalization_of_embeddedResolution`, `Singularity.veryWeakPrincipalization_of_embeddedResolution` | `Singularity/Statements/Principalization.lean` | stated and open |
| The statements 12.8.6 to 12.8.18 | none | none | not formalized |
| Conjecture 12.8.19 (K2) | `Singularity.T8FundamentalRoute.KernelTwoFour`, with complete normal models | `Singularity/Valuation/T8FundamentalRoute.lean` | stated and open |
| Proposition 12.8.20, parts 1 and 4 | `Singularity.weakPatching_of_subset`, `Singularity.not_weakPatching_of_meets` | `Singularity/Scheme/PatchingChains.lean` | proved on main |
| Proposition 12.8.20, parts 2 and 3 | none | none | not formalized |
| Theorem 12.8.21, in topological form | `Singularity.weakPatching_iff_not_hasBadChain` | `Singularity/Scheme/PatchingChains.lean` | proved on main |
| Theorems 12.8.22 and 12.8.23 (cited) | none | none | not formalized |
| Conjecture 12.8.24 (K3) | `Singularity.FundamentalTheoremFour` | `Singularity/Statements/Fundamental.lean` | stated and open |
| Proposition 12.8.25, part 5, for models of Zariski | `Singularity.T8FundamentalRoute.fundamentalOn_of_divisorial` (box E7), with `Singularity.T8Reductions.CompleteNormalCompletion` as a hypothesis | `Singularity/Valuation/T8FundamentalRoute.lean` | proved on main, with named hypotheses |
| Proposition 12.8.25, parts 1 to 4 | none | none | not formalized |
| Conjecture 12.8.26 (K4) | `Singularity.ResolutionBaseChangeFour` | `Singularity/Valuation/OpenCasePatchFund4.lean` | stated and open |
| Proposition 12.8.27 | none | none | not formalized |

The Lean statements of Section 12.8 are over each field $k$, and the Lean form of K1 uses a proper surjective morphism in place of a projective birational one. The Lean lines under the statements of Section 12.8 give the other differences.

### A worked example

We read the theorem `Singularity.T8Models.centerLocalRing_eq_of_isModel` from `Singularity/Valuation/T8Models.lean`. It is the claim in the paragraph after Definition 12.2.14: if $A$ and $A'$ are charts of a model of Zariski $M$, and both lie in $\mathcal{O}_\nu$, then $A_\nu = A'_\nu$. Here $A_\nu$ is the localization of $A$ at the prime $\mathfrak{m}_\nu \cap A$. This is the fact that makes the center of a valuation on $M$ well defined, and box B5 of #686 uses it. This is the Lean text on `main`.

```lean
theorem centerLocalRing_eq_of_isModel {M : Set (Subalgebra k K)} (hM : IsModel k M)
    {V : ValuationSubring K} {A A' : Subalgebra k K} (hA : A ∈ M) (hA' : A' ∈ M)
    (hAV : ∀ a : A, (a : K) ∈ V) (hA'V : ∀ a : A', (a : K) ∈ V) :
    centerLocalRing V A = centerLocalRing V A' :=
  (centerLocalRing_subset_of_subset (hM.2.2.2 A hA A' hA' V hAV hA'V)).antisymm
    (centerLocalRing_subset_of_subset (hM.2.2.2 A' hA' A hA V hA'V hAV))
```

The file declares `k` and `K` as fields with an algebra map from `k` to `K`. So $K$ plays the part of $F$ in the handbook. We read the text line by line.

1. `{M : Set (Subalgebra k K)} (hM : IsModel k M)`. The model $M$ is a set of $k$-subalgebras of $K$, and `hM` says that it is a model of Zariski. The braces mean that Lean finds $M$ from the other arguments. This is "let $M$ be a Zariski model" in the handbook.
2. `{V : ValuationSubring K}`. A valuation ring of $K$. This is $\mathcal{O}_\nu$. The theorem does not ask that $k \subseteq V$. That follows from the next hypotheses, because $k \subseteq A \subseteq V$.
3. `{A A' : Subalgebra k K} (hA : A ∈ M) (hA' : A' ∈ M)`. Two charts of $M$.
4. `(hAV : ∀ a : A, (a : K) ∈ V) (hA'V : ∀ a : A', (a : K) ∈ V)`. These are $A \subseteq \mathcal{O}_\nu$ and $A' \subseteq \mathcal{O}_\nu$. Lean writes the inclusion element by element, because $A$ and $V$ have different types. The notation `(a : K)` views an element of $A$ as an element of $K$.
5. `centerLocalRing V A = centerLocalRing V A'`. The conclusion $A_\nu = A'_\nu$. The set `centerLocalRing V A` is the set of fractions $a/s$ with $a, s \in A$, $s \ne 0$ and $s^{-1} \in V$. If $A \subseteq V$, then $s$ and $s^{-1}$ lie in $V$, so $s$ is a unit of $V$ and $s \notin \mathfrak{m}_\nu$. So the set is the localization $A_{\mathfrak{m}_\nu \cap A}$, as a subset of $K$.
6. `hM.2.2.2 A hA A' hA' V hAV hA'V`. The definition `IsModel k M` is a conjunction of four conditions: nonempty, finite, each member an affine model, and the separation condition. The notation `hM.2.2.2` takes the fourth condition. Applied to $A$, $A'$ and $V$, it gives $A \subseteq A'_\nu$. This is the first sentence of the handbook argument: "Indeed, $A \subseteq A'_\nu$."
7. `centerLocalRing_subset_of_subset (...)`. This lemma turns $A \subseteq A'_\nu$ into $A_\nu \subseteq A'_\nu$. The handbook proves this step with Lemma 12.2.3: an element $s \in A \setminus \mathfrak{m}_\nu$ is a unit of $A'_\nu$. The Lean lemma computes with fractions instead. If $a = b/t$ and $s = c/t'$ with $b, c, t, t' \in A'$, then $a/s = b t'/(t c)$, and $c = s t'$ is a unit of $V$.
8. `(...).antisymm (...)`. The second line is the same argument with $A$ and $A'$ exchanged, and it gives $A'_\nu \subseteq A_\nu$. Two inclusions in both directions give the equality. This is "By symmetry the two rings are equal."

So the Lean proof follows the handbook proof step by step. The only difference is in step 7, where Lean uses the formula for $A_\nu$ in place of Lemma 12.2.3.

### The dependency structure

The plan of #686 has seven levels. Each level uses only the levels before it.

| Level | Content | Boxes | State on main |
|---|---|---|---|
| 0 | The statements: `PatchFour`, `PatchFourEmbedded`, `TwoModelsFour`, `HasEmbeddedLocalUniformization`, with fidelity lemmas | B1, B2, B3 | done (pull request #701) |
| 1 | The models: the join, the center and its uniqueness, centers map to centers, the openness of the regular locus, the compactness of the Zariski-Riemann space | B4, B5, B6, B7 | done (pull requests #701 and #711) |
| 2 | Compactness, Theorem 12.3.9 | C1, C2 | done (pull requests #722 and #762) |
| 3 | The bookkeeping: Theorems 12.4.3, 12.4.4 and 12.4.9, Proposition 12.4.7 | C3, C4, C5, C6 | done (pull requests #701 and #725); C6 has the named Prop `ModelResolutionBridge` as a hypothesis |
| 4 | Dimension 2: Theorems 12.2.24, 12.5.4 and 12.5.8, Example 12.5.10 | D1, D2, D3, D4 | D1, D2, D3 and D4 done (pull requests #756, #706, #758 and #771); D3 has the named Prop `ResolutionOfSurfaces` (Lipman) as a hypothesis; D4 proves the chart algebra of Example 12.5.10 in each characteristic |
| 5 | The reductions of Part 3: Theorems 12.7.2, 12.7.13 and 12.7.29, Propositions 12.1.7, 12.7.4 and 12.7.18, the arrows of E1 and E2, the two known statements of box E9, and Step 5 of Theorem 12.7.13 | E1 to E9, S5a, S5b | E1, E2, E3, E5, E7, E8 and E9 done (pull request #727 for E3 and E8, pull request #733 for E5 and E7, pull request #761 for E9); E9 proves `ModelRestriction`, and it gives `CompleteNormalCompletion` from the named Prop `NagataCompactification`; E3 and E7 have `CompleteNormalCompletion` as a hypothesis, and E5 has Step 5; S5a done (pull request #792), so Step 5 in the projective form follows from the model form of K1; S5b done (pull request #837), so the bridge from K1 to its model form follows from the named Prop `NagataCompactificationFour`, the theorem of Nagata (Section 12.14); E4 and E6 open, and #733 only applies the statement of E6 |
| 6 | The assembly in `T8Assembly.lean` | A1, A2, A3 | A1 done (pull request #752), with five named hypotheses; its form A1n in `T8AssemblyNoCompletion.lean` done (pull request #765), with the three named hypotheses K1, Step 5 and K2; its form `patchFourAlgClosed_of_kernelsProj` (pull request #792) has the three named hypotheses K1, the bridge S5b and K2 in the projective form; its form `patchFourAlgClosed_of_kernelsProj_of_nagata` (pull request #837) has the three named hypotheses K1, K2 in the projective form and the theorem of Nagata; A2 and A3 open |

The kernels sit above the levels. They are the open problem, and no known method proves them in characteristic $p$.

- K1 is `Singularity.WeakPrincipalizationFour`. By Theorem 3.29.11 it also follows from embedded resolution of threefolds with a boundary, `Singularity.EmbeddedResolutionThreefoldBoundaryIso`. Lean does not prove Theorem 3.29.11 (box E6). It enters the Lean route as the named hypothesis `Singularity.weakPrincipalization_of_embeddedResolution`.
- K2 is the condition (A$^{\rm w}$) along the fundamental curves. On `main` it is `Singularity.T8FundamentalRoute.KernelTwoFour`, and its projective form is `Singularity.T8RemovalModel.KernelTwoFourProj`. The Lean form is a statement of existence: given Step 5, it is equivalent to the conclusion of $\mathrm{Fund}_4$ (Remark 12.1.16, `Singularity.T8KernelTwoTrivial.kernelTwo_iff_fundamentalPair`). So it is not a smaller problem than K3.
- K3 is `Singularity.FundamentalTheoremFour`. By box E5, K1 and K2 give K3, with Step 5 and `CompleteNormalCompletion` as further hypotheses. By box A1n (pull request #765), K1 and K2 give K3 with Step 5 as the only further hypothesis. By box S5a (pull request #792), K1 and K2 in the projective form give K3 with the bridge S5b as the only further hypothesis (`Singularity.T8RemovalModel.fundamentalTheoremInDim_of_kernelTwoProj` with `Singularity.T8RemovalModel.principalizationGivesRemovalProj_of_bridge`). By box S5b (pull request #837), the theorem of Nagata gives the bridge.
- K4 is `Singularity.ResolutionBaseChangeFour`. By the relations after Conjecture 12.1.11, it follows from K1 and K2 over each field of characteristic $p$ together with K6 over each field. These relations are not in Lean.
- K5 is Target T8 for one variety over a field that is not algebraically closed, from the case of the algebraic closure. Its form for one variety has no Lean name on `main`. K4 does not give it (Remark 12.1.15). Section 12.13 studies it, and Conjecture 12.13.13 proposes the sub-boxes K5.1 (Galois descent of a regular modification) and K5.2 (K5 over a separably closed field). Neither has a Lean name. Pull request #901 states the global form of K5 for the models of Zariski as `Singularity.T8AnyField.PatchFourOfAlgClosed`, and `Singularity.T8AnyField.patchFourOfAlgClosed_of_kernelsProj_of_nagata_allFields` proves it from K1 and K2 in the projective form over each field of characteristic $p$ and the theorem of Nagata over each field. The proof does not use the case of the algebraic closure.
- K6 is the isomorphism over the regular locus for integral 4-folds (Remark 12.7.5, item 5). The named Prop `Singularity.StrongResolutionOfRegularModificationFour` of box E4 is equivalent to it, by Proposition 12.7.4. K6 has no Lean name of its own, and the route to Target T8 does not need it.

The theorem `Singularity.T8Assembly.patchFourAlgClosed_of_kernels` (box A1, pull request #752) is on `main`, and so is its form `Singularity.T8AssemblyNoCompletion.patchFourAlgClosed_of_kernels'` (box A1n, pull request #765). Each is Target T8 for one model over an algebraically closed field of characteristic $p$, from named hypotheses. Its conclusion is `Singularity.T8Reductions.PatchFourAlgClosed`. The route is the route of the handbook: K1 and K2 give K3 by box E5 (Theorem 12.7.13), and K3 gives Target T8 by box E8 (Proposition 12.1.7). The companions `Singularity.T8Assembly.twoModelsFourAlgClosed_of_kernels` and `Singularity.T8AssemblyNoCompletion.twoModelsFourAlgClosed_of_kernels'` give the problem on two models, `Singularity.T8Reductions.TwoModelsFourAlgClosed`, with the same hypotheses. The only axioms of these theorems are `propext`, `Classical.choice` and `Quot.sound`. The route needs neither E3 nor E4. The older theorem `Singularity.patchingAlgClosedFour_of_fundamental` has the global form over algebraically closed fields as its conclusion, so it needs E4, which is open (Remark 12.7.5). A second route is box C3, from $\mathrm{E}_4$. Over a field that is not algebraically closed, Target T8 for one variety is the kernel K5. K4 does not give it: the premise of K4 is local uniformization for all function fields, and the hypothesis of `PatchFour` gives it only for the valuations with a center on $M$ (Remark 12.1.15). Box A2 is Target T8 with no hypothesis. The plan says that it can be ticked only when K1, K2 and K4 are ticked. Over a field that is not algebraically closed it also needs K5. Box A3 is the global form `Singularity.resolution_of_localUniformization_four`.

The theorem `patchFourAlgClosed_of_kernels` of box A1 has five hypotheses. (1) `hK1`: K1, `Singularity.WeakPrincipalizationFour k`, for each algebraically closed field $k$ of characteristic $p$. It is open. (2) `hPR`: Step 5 of the proof of Theorem 12.7.13, `Singularity.T8FundamentalRoute.PrincipalizationGivesRemoval p`. It is open in Lean. This form allows each complete normal $V_3$, and it starts from a proper morphism. The handbook proves Step 5 from K1 for a projective $V_3$, and this proof is not in a journal. Box S5a (pull request #792) puts this proof in Lean for the models of Zariski: `Singularity.T8RemovalModel.removalStepProj_of_model` derives `RemovalStepProj`, Step 5 with a projective normal $V_3$, from the model form of K1. The step from K1 to its model form is box S5b, the named Prop `Singularity.T8RemovalModel.WeakPrincipalizationModelBridge p`. It is known mathematics (Section 12.14). Box S5b (pull request #837) proves it in Lean from the theorem of Nagata. (3) `hK2`: K2, `Singularity.T8FundamentalRoute.KernelTwoFour p`. It is open. (4) `hN`: `Singularity.T8Reductions.CompleteNormalCompletion k K` for each function field $K/k$. Each function field has a complete normal model, by the theorem of Nagata on compactification and the finiteness of the normalization. This is a known theorem, and Lean does not prove it yet. (5) `hR`: `Singularity.T8Reductions.ModelRestriction k K` for each function field $K/k$. This is the openness of the domain of definition of a rational map, a known theorem that Lean does not prove yet. Box E9 asks for Lean proofs of (4) and (5).

Pull requests #761 and #765 remove the two known hypotheses (4) and (5). Box E9 (pull request #761) proves (5) with no hypothesis: this is `Singularity.T8Completion.modelRestriction`. It does not prove (4) with no hypothesis. It proves the parts of (4) that the route uses: each model of Zariski $M$ has a complete normal model that maps to $M$ (`Singularity.T8Completion.exists_completion_of_isModel`), and each affine model has a normal completion (`Singularity.T8Completion.exists_isNormalCompletion_singleton`). The full statement (4) follows from the named Prop `Singularity.T8Completion.NagataCompactification` by `completeNormalCompletion_of_nagataCompactification`. With these parts, `Singularity.T8Completion.patchFourAlgClosed_of_fundamentalTheoremInDim'` is box E8 with $\mathrm{Fund}_4$ as its only hypothesis. Box A1n (pull request #765) does the same for box E5: `Singularity.T8AssemblyNoCompletion.fundamentalTheoremInDim_of_kernelTwo'` has K1, Step 5 and K2 as its only hypotheses. So the theorem `Singularity.T8AssemblyNoCompletion.patchFourAlgClosed_of_kernels'` has exactly three hypotheses: (1) `hK1`, (2) `hPR` and (3) `hK2`, as above. Its only axioms are `propext`, `Classical.choice` and `Quot.sound`. So over an algebraically closed field of characteristic $p$, box A1n needs exactly the three statements K1, Step 5 and K2. Pull request #792 removes Step 5 from this list. The theorem `Singularity.T8RemovalModel.patchFourAlgClosed_of_kernelsProj` has exactly three hypotheses: `hK1`, which is (1) above, `hB`, which is the bridge S5b `WeakPrincipalizationModelBridge p`, and `hK2`, which is K2 in the projective form `KernelTwoFourProj p`. This form of K2 asks that the model $V_3$ of Construction 12.7.11 is projective and normal, but its inputs $V_0$ and $V_1$ are only complete and normal. In the handbook $V_0$ and $V_1$ are projective. So `KernelTwoFourProj p` is stronger than `KernelTwoFour p`, and also stronger than Conjecture 12.1.10 as far as we know: it contains the open statement $\mathrm{RegChow}_4$ (Remark 12.1.16 and gap 2 below). The only axioms are again `propext`, `Classical.choice` and `Quot.sound`. So Step 5 is no longer a hypothesis. Pull request #837 replaces the bridge by the theorem of Nagata. The theorem `Singularity.T8Bridge.patchFourAlgClosed_of_kernelsProj_of_nagata` has exactly three hypotheses: `hK1`, which is (1) above, `hK2`, which is K2 in the projective form `KernelTwoFourProj p`, and `hN`, which is `Singularity.T8Bridge.NagataCompactificationFour p`. The last one is the theorem of Nagata for the function fields of transcendence degree 4 over the algebraically closed fields of characteristic $p$. So a known hypothesis comes back. After pull requests #761 and #765, no theorem on the path of box A1n used the named Prop `Singularity.T8Completion.NagataCompactification`. The proof of the bridge uses it again, because the relative compactification of Proposition 12.14.11 (pull request #812) is derived from it. So the theorem of Nagata is again a hypothesis of the assembly, now through box S5b. It is a known theorem and not a gap, but Lean does not prove it. K1 and K2 are open. The Lean result is still a conditional assembly, and Target T8 stays open.

### Known gaps between the Lean kernels and the handbook

The Lean kernels on `main` do not match the handbook kernels exactly. We know of three gaps. A fix is in progress. It will change the Lean statements, and the tables above will change with it.

1. The Lean K1, `Singularity.WeakPrincipalizationFour`, asks for weak principalization on each regular scheme that is separated and of finite type over $k$, of dimension at most 4. It does not ask that the scheme is quasi-projective. The handbook K1 (Conjecture 12.1.9) is for regular 4-folds, and in this handbook a 4-fold is quasi-projective. The theorem `Singularity.T8Bridge.patchFourAlgClosed_of_kernelsProj_of_nagata` uses K1 on the regular locus $\operatorname{Reg}(V_i)$ of a complete normal model $V_i$. This regular locus need not be quasi-projective. Theorem 3.29.11 gives K1 from embedded resolution of threefolds only for a quasi-projective scheme (Section 3.29 and gap G5 of Section 12.14). So the Lean K1 is stronger than the handbook K1, and Theorem 3.29.11 does not give it.
2. The Lean K2 in the projective form, `Singularity.T8RemovalModel.KernelTwoFourProj`, asks for a projective normal model $V_3$ for each pair of complete normal models $V_0$, $V_1$. For $V_0 = V_1 = X$ with $X$ complete and normal, this gives a projective regular model of the function field of $X$. So `KernelTwoFourProj p` contains the statement $\mathrm{RegChow}_4$ (Remark 12.1.16, part 3, and `Singularity.T8KernelTwoTrivial.regularProjectiveChowFour_of_kernelTwoFourProj`). In characteristic 0, $\mathrm{RegChow}_4$ follows from the lemma of Chow and the theorem of Hironaka. In characteristic $p$ and dimension 4 it is open. The handbook K2 (Conjecture 12.1.10) is for projective models and does not ask for it.
3. The Lean K2 is a statement of existence. Given Step 5, it is equivalent to the conclusion of $\mathrm{Fund}_4$ (Remark 12.1.16, part 2). So the Lean route reduces Target T8 to K1 and a statement that is as strong as K3. The handbook K2 (Conjecture 12.1.10) asks for a method, a choice of the principalizations in Steps 2 and 3, and the Lean form does not contain this method. Its gluing form is Problem 3.67.16 (Remark 3.67.17).

The fix in progress asks for quasi-projective schemes in K1, and for projective models in K2, or for a model $V_3$ that is a normalized blowup of $V_1$. No Lean name for the fix is on `main`, so we give none here.

### Exercises

1. Read the definition `Singularity.T8Statements.TwoModelsFour` in `T8Statements.lean`. Find the statement of the handbook that it formalizes. Then prove that its last condition is equivalent to $\pi_1^{-1}(\operatorname{Reg} X_1) \cup \pi_2^{-1}(\operatorname{Reg} X_2) \subseteq \operatorname{Reg} Y$. Hint: each point of a model is the center of some valuation, and centers map to centers (Proposition 12.2.8, part 2).
2. In `Singularity.T8Statements.PatchFour`, match each hypothesis with a hypothesis of Conjecture 12.1.1. Then show that the hypothesis `IsFunctionField k K` follows from `IsModel k M`. Hint: a chart is finitely generated over $k$ and has fraction field $K$. Why is it still useful to keep this hypothesis in the statement?
3. Show that `PatchFour p` is not trivially true. Use `Singularity.T8Statements.hasRegularCenterOn_of_patchFour_conclusion` and explain what the conclusion of `PatchFour` gives for a valuation with a center on $M$. Which form of Definition 12.1.3 is it?
4. The theorem `Singularity.isOpen_setOf_regularCenter` has the hypothesis `hopen`: the regular locus of $\operatorname{Spec} A$ is open. Explain why the proof needs it. Then explain why `Singularity.Algebra.isOpen_regularLocus_of_field` gives this hypothesis for each finitely generated $k$-algebra $A$, and say which box of #686 does this for the charts of a model.
5. The theorem `Singularity.weakPatching_iff_not_hasBadChain` asks that the index type of the components is finite. Read the proof of `Singularity.weakPatching_of_not_hasBadChain`, and find the step that uses this. Hint: a union of finitely many closed sets is closed.
6. In the worked example, replace the hypothesis `hM : IsModel k M` by the weaker hypothesis that $M$ is a finite set of affine models. Show that the conclusion can then fail. Hint: take $A = k[x, y]$ and $A' = k[x, y/x]$ in $k(x, y)$, and a valuation with $x$ and $y/x$ in $\mathfrak{m}_\nu$. Which condition of `IsModel` fails for $\{A, A'\}$?
7. Box E3 is done, but the status of the named Prop of Theorem 12.7.2 in the table is still "stated and open", although the handbook proves the theorem. Explain why. What must a pull request contain to change the status to "proved on main"?

### What this section does not prove

This section proves nothing new. It is a map from the handbook to the Lean files. It does not prove Target T8 in Lean or in the handbook, and it does not prove a kernel. A row with the status "proved on main" says only that a Lean theorem on `main` proves the statement of that row, in the Lean form that the row names. Where the Lean form differs from the handbook, for example with proper models in place of projective ones or with a topological form of (A$^{\rm w}$), the row does not claim the handbook form. The comparison of models and models of Zariski (Proposition 12.2.15 and Section 12.14) is in Lean only in part, so a Lean theorem about models of Zariski is not yet a theorem about schemes.

### Status

This section records the state of tamnd/singularity-lean at commit a9a6ce2 on `main`, which includes pull requests #792 and #837. Pull requests #900 and #901, merged after commit a9a6ce2, add the rows for Remark 12.1.16 and for the route over any field. The tables will change as the boxes of #686 are merged. In the T8 work on `main`, the boxes B1 to B7, C1 to C6, D1 to D4, E1, E2, E3, E5, E7, E8, E9, S5a, S5b, A1 and A1n are done. Box C6 has the named Prop `ModelResolutionBridge` as a hypothesis, and box D3 has the named Prop `ResolutionOfSurfaces` (Lipman) as a hypothesis. Box E9 proves `ModelRestriction` with no hypothesis, and it gives `CompleteNormalCompletion` from the named Prop `NagataCompactification`. Boxes E3 and E7 still have `CompleteNormalCompletion` as a hypothesis. Box A1 has five hypotheses, and box A1n has only the three hypotheses K1, Step 5 and K2. Box S5a proves Step 5 in the projective form from the model form of K1. Box S5b proves the bridge from K1 to its model form, given the named Prop `NagataCompactificationFour`, the theorem of Nagata (Section 12.14). The boxes E4 and E6 are open. Pull request #733 only applies the statement of box E6, Theorem 3.29.11. The kernels K1 to K5 and the boxes A2 and A3 are open. So over an algebraically closed field, Target T8 for one model in Lean needs exactly K1, K2 in the projective form and the theorem of Nagata (`Singularity.T8Bridge.patchFourAlgClosed_of_kernelsProj_of_nagata`). The theorem of Nagata is known, but K1 and K2 are open, so Target T8 is open. No outside expert has checked the tables.

### Notes and references

- The plan, the boxes and the levels are those of tamnd/singularity-lean#686. The handbook side is tamnd/singularity-handbook#736.
- The names and the statuses in the tables come from the files of tamnd/singularity-lean on `main` and from its `formalization.yaml`.
- [ZS2] O. Zariski and P. Samuel, Commutative Algebra, Volume II. Used: Chapter VI, Section 17, for the models of Zariski, as in Section 12.2.
- [Har] R. Hartshorne, Algebraic Geometry, Springer 1977. Used: Chapter II, Theorems 4.3 and 4.7, the valuative criteria, as in Section 12.2.
- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956). Used: Theorem 3, which is the Lean proof of Theorem 12.5.4.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019). Used: Proposition 4.2, the form of Theorem 12.5.4 that the Lean file cites.
- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009). Used: Theorems 16.1 and 16.2, through box E3. The numbers are those of the journal version, as in Section 12.6.
