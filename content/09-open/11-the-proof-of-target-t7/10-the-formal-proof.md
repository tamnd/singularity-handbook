---
title: The formal proof
nodes: []
sources: [Tem13, Mathlib]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The formal proof

This section is for students who want to read the Lean side of this chapter. The project tamnd/singularity-lean states Target T7 in Lean, and its milestone issue tamnd/singularity-lean#685 plans the formal proof. Lean proves Target T7 for $n = 1$, for $n \le 3$ from the cited theorems for $n = 2$ and $n = 3$, and in the cells 2 and 3 of Definition 11.1.4. Lean also proves Target T7 and T7$^{\mathrm{rc}}$ in the cell 4, from its proof of the kernel K2 (#1094). Lean does not prove Target T7 for $n \ge 4$. Its end theorem for $n \ge 4$ takes T7$^{\mathrm{rc}}$ in the cells 4 and 5 as open inputs, and its form `Singularity.T3KernelTwo.hasLocalUniformization_of_cellFive` takes T7$^{\mathrm{rc}}$ in the cell 5 as its only open input (#1094). Proposition 11.10.1 shows that the Lean statement `Singularity.LocalUniformizationPthRootStep p n` says the same as Definition 11.1.2. Proposition 11.10.2 reads the case split of the Lean file. A table lists each numbered statement of Sections 11.1 to 11.9 and 11.11 to 11.20 with its Lean name, or says that the statement is not in Lean. Then we describe the Lean assembly of Target T7 as it is now, and we explain why its end theorem goes through T7$^{\mathrm{rc}}$ and not through Target T7. Then we describe the levels of the plan of #685, the check of the axioms, and the way the project states an open step as a hypothesis. Example 11.10.3 reads a short Lean proof line by line next to the proof of Theorem 11.3.6, part 1. Remark 11.10.4 gives the state of the formal proof.

### Conventions

Lean writes valuations multiplicatively. A smaller value means a nearer point. So the Lean inequality $v(x) \le v(y)$ is $\nu(x) \ge \nu(y)$ in the additive notation of this chapter, and the Lean value $0$ is the additive value $\infty$. The Lean value $1$ is the additive value $0$. So $v(u) \le 1$ means $u \in \mathcal{O}_\nu$, and $v(u) < 1$ means $\nu(u) > 0$.

A module is a file of tamnd/singularity-lean. The module `Singularity.Threefold.InseparableStep.PurelyInseparableStepStatement` is the file `Singularity/Threefold/InseparableStep/PurelyInseparableStepStatement.lean`. A number like #688 is a pull request of that project. "On main" means the branch `main` at the commit e033d21. Each Lean name in this section was read from that commit, except the names of the module `Singularity.Valuation.T3KernelTwo`, which were read at the commit 583712f (#1094). Earlier versions of this section read the names at the commit b903892, the release 0.8.5. The pull request #688 moved the statement of Target T7 from `Singularity/Valuation/` to `Singularity/Threefold/InseparableStep/`. Older texts, and the issue #685 itself, give the old path.

### The Lean statement of Target T7

Here is the Lean statement, as it stands on main.

```lean
def LocalUniformizationPthRootStep (p n : ℕ) : Prop :=
  ∀ (k K : Type u) [Field k] [IsAlgClosed k] [CharP k p] [Field K] [Algebra k K],
    IsFunctionField k K → Algebra.trdeg k K = n →
      ∀ (V : ValuationSubring K) [Algebra k V] [IsScalarTower k V K],
        ringKrullDim V = 1 → Function.Surjective (algebraMap k (ResidueField V)) →
          HasLocalUniformization k V → ∀ a : K, (∀ b : K, b ^ p ≠ a) →
            ∀ (L : Type u) [Field L] [Algebra K L] [Algebra k L] [IsScalarTower k K L] (z : L),
              z ^ p = algebraMap K L a → Algebra.adjoin K {z} = ⊤ →
                ∀ W : ValuationSubring L, W.comap (algebraMap K L) = V →
                  HasLocalUniformization k W
```

The word `def` and the type `Prop` say that this line defines a statement. Lean does not assume the statement, and no theorem of the library proves it. A theorem can use it only as a hypothesis. We read it from left to right. Each binder or arrow is one hypothesis of Definition 11.1.2.

1. `(k K : Type u) [Field k] [IsAlgClosed k] [CharP k p] [Field K] [Algebra k K]`. The field $k$ is algebraically closed of characteristic $p$, and $K$ is a field with a map $k \to K$. A map of fields is injective, so $K$ is an extension of $k$. All fields of the statement lie in one universe `u`.
2. `IsFunctionField k K`. In the module `Singularity.Statements.LocalUniformization` this is `(⊤ : IntermediateField k K).FG`: the field $K$ is generated over $k$ by finitely many elements.
3. `Algebra.trdeg k K = n`. The transcendence degree of $K/k$ is $n$. With item 2, $K/k$ is a function field of transcendence degree $n$.
4. `(V : ValuationSubring K) [Algebra k V] [IsScalarTower k V K]`. The ring $V = \mathcal{O}_\nu$ is a valuation ring of $K$. The two instances say that the map $k \to K$ goes through $V$. So $\nu(c) \ge 0$ for each $c \in k$, and then $\nu(c) = 0$ for $c \ne 0$, because $c^{-1} \in k$. This means that $\nu$ is a valuation of $K/k$.
5. `ringKrullDim V = 1`. The valuation ring has Krull dimension one. This holds if and only if $\nu$ has rank one (Volume 3, Section 1.2). In particular $\nu$ is not trivial.
6. `Function.Surjective (algebraMap k (ResidueField V))`. The map from $k$ to the residue field $K\nu$ is onto. It is injective, as a map of fields. So $K\nu = k$. Items 1 to 6 say that $(K, \nu) \in \mathcal{C}(n, k)$ (Definition 11.1.1).
7. `HasLocalUniformization k V`. The valuation $\nu$ has local uniformization. The Lean definition is the affine form of Section 11.1: for each finite set $S \subseteq V$ there is an affine model $A$ (a finitely generated $k$-subalgebra of $K$ with fraction field $K$, `Singularity.IsAffineModel`) with $S \subseteq A \subseteq V$ and a regular local ring at the center of $\nu$ (`Singularity.HasRegularCenter`).
8. `∀ a : K, (∀ b : K, b ^ p ≠ a)`. The element $a$ is not a $p$-th power in $K$, that is, $a \notin K^p$.
9. `(L : Type u) [Field L] [Algebra K L] [Algebra k L] [IsScalarTower k K L]`. The field $L$ is an extension of $K$. It is also a $k$-algebra, and the instance `IsScalarTower k K L` says that the map $k \to L$ is the map $k \to K \to L$. So $L$ carries only one structure of a $k$-algebra.
10. `(z : L), z ^ p = algebraMap K L a`. The element $z$ is a $p$-th root of $a$ in $L$.
11. `Algebra.adjoin K {z} = ⊤`. The ring $K[z]$ is all of $L$.
12. `W : ValuationSubring L, W.comap (algebraMap K L) = V`. The ring $W$ is a valuation ring of $L$ with $W \cap K = \mathcal{O}_\nu$. So the valuation $w$ of $W$ extends $\nu$.
13. `HasLocalUniformization k W`. The conclusion: $w$ has local uniformization on $L/k$.

The Lean statement does not build the field $K(\theta)$. It asks the conclusion for every field $L$, every root $z$ and every ring $W$ that satisfy items 9 to 12. The next proposition shows that this is the same as Definition 11.1.2.

**Proposition 11.10.1 (the Lean statement is Target T7).** Let $p$ be a prime and let $n \ge 1$. The statement `Singularity.LocalUniformizationPthRootStep p n` in the universe `u` holds if and only if T7($n, k$) of Definition 11.1.2 holds for each algebraically closed field $k$ of characteristic $p$ in the universe `u`.

This statement is not in Lean.

Status: proved here. The proof is a translation of the hypotheses, with Lemma 11.3.1.

*Proof.* A function field over $k$ is the fraction field of a finitely generated $k$-algebra, and such an algebra is a quotient of a polynomial ring over $k$ in finitely many variables. So each function field over $k$ is isomorphic over $k$ to a field in the universe of $k$. Local uniformization does not change under an isomorphism over $k$, because such a map sends affine models to affine models and centers to centers. So it is enough to treat fields $K$ in the universe `u`.

Assume the Lean statement, and let $(K, \nu)$, $a$, $K' = K(\theta)$ and $w$ be as in Definition 11.1.2. Put $V = \mathcal{O}_\nu$, $L = K'$, $z = \theta$ and $W = \mathcal{O}_w$. Give $L$ the map $k \to K \to L$. Items 1 to 8 hold by the definition of $\mathcal{C}(n, k)$ and by the hypotheses of T7($n, k$). Item 10 holds because $\theta^p = a$. The element $\theta$ is algebraic over $K$, so $K[\theta] = K(\theta) = L$, and item 11 holds. The valuation $w$ extends $\nu$, so $W \cap K = \mathcal{O}_\nu$, and item 12 holds. The Lean statement gives item 13, which is local uniformization of $w$.

Conversely, assume T7($n, k$) for each $k$, and take data $k, K, V, a, L, z, W$ that satisfy items 1 to 12. By the list above, $(K, \nu) \in \mathcal{C}(n, k)$, $\nu$ has local uniformization, and $a \notin K^p$. Let $K' = K(\theta)$ with $\theta^p = a$, and let $w$ be the extension of $\nu$ to $K'$. By Lemma 11.3.1, part 1, the polynomial $X^p - a$ is irreducible over $K$. So $K[X]/(X^p - a)$ is a field, and the two maps $X \mapsto z$ and $X \mapsto \theta$ give isomorphisms $K[X]/(X^p - a) \to K[z] = L$ and $K[X]/(X^p - a) \to K'$ over $K$. Let $\varphi : L \to K'$ be the composite. It is the identity on $K$, and so on $k$, by item 9. The ring $\varphi(W)$ is a valuation ring of $K'$ with $\varphi(W) \cap K = \mathcal{O}_\nu$. By Lemma 11.3.1, part 2, the extension of $\nu$ to $K'$ is unique, so $\varphi(W) = \mathcal{O}_w$. T7($n, k$) says that $w$ has local uniformization on $K'/k$. The map $\varphi^{-1}$ is an isomorphism over $k$ that sends $\mathcal{O}_w$ to $W$. So $W$ has local uniformization on $L/k$. $\square$

Two remarks on the proof. First, the Lean file states no relation between $L$ and $K(\theta)$, and it does not prove that $L/K$ has degree $p$. The proof above uses Lemma 11.3.1 on paper for this. In Lean the uniqueness of $W$ is `Singularity.existsUnique_valuationSubring_comap_eq` (Section 11.1), and the degree is `Singularity.finrank_adjoin_eq_of_pow` (Section 11.3). Second, the Lean statement does not assume that $p$ is prime. For a field, `CharP k p` forces $p$ to be $0$ or a prime. Exercise 2 shows that the statement is true for $p = 0$ for a trivial reason. So the content of the statement is the case of a prime $p$, as in Definition 11.1.2.

### The two cases and dimension four

The Lean file states case R of Definition 11.3.2 as follows.

```lean
def HasBestPthPowerApproximation (p : ℕ) (V : ValuationSubring K) (a : K) : Prop :=
  ∃ h : K, ∀ h' : K, V.valuation (a - h ^ p) ≤ V.valuation (a - h' ^ p)
```

In the additive notation this says: there is $h \in K$ with $\nu(a - h^p) \ge \nu(a - h'^p)$ for each $h' \in K$. So $\nu(a - h^p)$ is the largest element of the set $A(a)$, and the step is in case R. Lean speaks of a least value, because the order is reversed. This is why the Lean names of the case R results end with `of_isLeast`. The negation of this statement is case D.

The statement `Singularity.LocalUniformizationPthRootStepRamified p n` is the statement of Target T7 with one more hypothesis `HasBestPthPowerApproximation p V a`, placed after item 8. The statement `Singularity.LocalUniformizationPthRootStepDefect p n` has the hypothesis `¬ HasBestPthPowerApproximation p V a` in the same place. The statement `Singularity.LocalUniformizationPthRootStepFour p` is the statement of Target T7 with $n = 4$.

**Proposition 11.10.2 (the case split).** Let $p$ and $n$ be natural numbers.

1. Target T7 in Lean for $(p, n)$ holds if and only if its case R and its case D both hold.
2. If the two cases hold for $n = 4$, then Target T7 holds for $n = 4$.
3. If $\nu(a - h^p)$ has no largest value for $h \in K$, then $a \notin K^p$.

Lean: `Singularity.localUniformizationPthRootStep_iff_cases` (part 1, with `Singularity.localUniformizationPthRootStep_of_cases`, `Singularity.localUniformizationPthRootStepRamified_of_pthRootStep` and `Singularity.localUniformizationPthRootStepDefect_of_pthRootStep`), `Singularity.localUniformizationPthRootStepFour_of_cases` (part 2) and `Singularity.ne_pow_of_not_hasBestPthPowerApproximation` (part 3)

Status: proved in Lean on main. The proposition proves no case of Target T7. Both cases are open for $n \ge 4$.

*Proof.* Part 1. Assume the two cases, and take data that satisfy items 1 to 12. Either $a$ has a best approximation by $p$-th powers or it has none. In the first case the statement for case R gives the conclusion. In the second case the statement for case D gives it. Conversely, each case statement has one hypothesis more than Target T7. So Target T7 gives each of them. Part 2 is part 1 with $n = 4$. Part 3. If $a = b^p$, then $\nu(a - b^p) = \infty$ is the largest value, and this contradicts the hypothesis. $\square$

The Lean proof of the direction from the two cases to Target T7 has four lines.

```lean
  intro k K _ _ _ _ _ hK htr V _ _ hV hres hLU a ha L _ _ _ _ z hz hL W hW
  by_cases hc : HasBestPthPowerApproximation p V a
  · exact hR k K hK htr V hV hres hLU a ha hc L z hz hL W hW
  · exact hD k K hK htr V hV hres hLU a ha hc L z hz hL W hW
```

The first line takes all the data. Each name stands for one item of the list above, and each symbol `_` stands for an instance, which Lean fills in. The second line splits into case R (`hc`) and case D (`¬ hc`). The last two lines apply the case statements `hR` and `hD` to the same data, with `hc` added. Part 3 shows that in case D the hypothesis $a \notin K^p$ follows from the hypothesis of case D. The Lean statement for case D keeps it anyway, so that its hypotheses agree with those of Target T7 item by item.

### The table

The table gives each numbered statement of Sections 11.1 to 11.9 and 11.11 to 11.28 and its Lean name on main. "Not in Lean" means that no Lean declaration states it. A "Prop" is a definition of a statement. It is a hypothesis of the theorems that use it, and it has no proof in Lean. The column "Remark" names the Lean form when it differs from the text. The Lean line of each statement in its section gives the details.

| Statement | Lean name on main | Remark |
|---|---|---|
| 11.1.1 | `Singularity.IsInT7Class` | A structure with four fields (#827). It does not ask that $k$ is algebraically closed. |
| 11.1.2 | `Singularity.LocalUniformizationPthRootStep` | Prop. Lean proves it for $n = 1$ (`Singularity.localUniformizationPthRootStep_one`, #851). Its cells are the Props `Singularity.LocalUniformizationPthRootStepCellOne` to `Singularity.LocalUniformizationPthRootStepCellFive`, and `Singularity.T7Assembly.localUniformizationPthRootStep_iff_cells` splits it into them (#831). Open in Lean for $n \ge 4$ in the cell 5. Lean proves the cell 4 for each $n$ (`Singularity.T3KernelTwo.localUniformizationPthRootStepCellFour_holds`, #1094), and `Singularity.T3KernelTwo.localUniformizationPthRootStep_of_cellFive` gives the statement for $n \ge 4$ from the cell 5. |
| 11.1.3 | `Singularity.RegularCenterPthRootStep` | Prop (#838). Its cells are the Props `Singularity.RegularCenterPthRootStepCellOne` to `Singularity.RegularCenterPthRootStepCellFive`, and `Singularity.T7Proof.regularCenterPthRootStep_iff_cells` splits it into them (#844). The form for all valuations is the Prop `Singularity.RegularCenterInseparableStep`. Lean proves the cell 4 for each $n$ (`Singularity.T3KernelTwo.regularCenterPthRootStepCellFour_holds`, #1094), and `Singularity.T3KernelTwo.regularCenterPthRootStep_of_cellFive` gives the statement for $n \ge 4$ from the cell 5. |
| 11.1.4 | `Singularity.T7Proof.cell_cases` | Lean gives each cell by the rational rank, in the cell Props of 11.1.2 and 11.1.3. Each pair lies in one of the five cells. The tame part and the wild part of the cell 4 are not in Lean. |
| 11.1.5 | `Singularity.localUniformization_inseparable` | Prop. A cited theorem of Temkin. |
| 11.1.6 | `Singularity.IsInT7Class.exists_pthRoot_tower` | For the pairs of the class, with the theorem of Temkin as a hypothesis (#838). The map $\varphi$ is `Singularity.T7ClassClosure.descent`. The form of Volume 5 is `Singularity.exists_intermediateField_hasRegularCenter_of_isPurelyInseparable`. |
| 11.1.7 | `Singularity.HasRegularCenter.union_of_pow_mem` | |
| 11.1.8 | `Singularity.hasLocalUniformization_of_regularCenterPthRootStep` | Part 1 for the whole class, from the Props of Temkin and T7$^{\mathrm{rc}}$ (#838). Part 2 for one pair is `Singularity.T7Proof.hasRegularCenter_image_of_hasLocalUniformization` (#844) and `Singularity.T7Assembly.hasLocalUniformization_of_step` (#831). Part 1 for one cell alone and part 3 are not in Lean in this form. |
| 11.1.9, 11.1.10 | not in Lean | `Singularity.IsInT7Class.hasLocalUniformization_of_localUniformizationPthRootStep` shows the gap of 11.1.9 (#838). |
| 11.2.1 | `Singularity.T7ClassGeneral.isFunctionField_of_isScalarTower`, `Singularity.T7ClassClosure.isFunctionField_of_finiteDimensional`, `Singularity.trdeg_eq_of_finiteDimensional` | Part 1 (#827), part 2 and the transcendence degree of part 1 (#783). |
| 11.2.2 | `Singularity.card_quotient_mul_finrank_residueField_le_finrank` | |
| 11.2.3, 11.2.8, 11.2.11 | not in Lean | |
| 11.2.7 | not in Lean in this form | `Singularity.T7Assembly.hasLocalUniformization_of_step` uses part 3 (#831). For parts 1 and 2, see 11.2.5 and 11.2.6. |
| 11.2.4 | `Singularity.T7ClassGeneral.surjective_algebraMap_residueField_comap`, `Singularity.T7ClassGeneral.surjective_algebraMap_residueField_of_finiteDimensional` | Parts 1 and 2, the second for an algebraically closed $k$ (#827). |
| 11.2.5 | `Singularity.IsInT7Class.comap_of_finiteDimensional`, `Singularity.IsInT7Class.rationalRank_eq_and_index_le`, `Singularity.IsInT7Class.localDomain` | Parts 1, 2 and 4 (#827). Part 3 is not in Lean. |
| 11.2.6 | `Singularity.IsInT7Class.of_finiteDimensional`, `Singularity.IsInT7Class.rationalRank_eq_and_index_le` | Parts 1 and 2, for an algebraically closed $k$ (#827). Part 3 is not in Lean. |
| 11.2.9 | `Singularity.IsInT7Class.exists_pthRoot_tower`, `Singularity.IsInT7Class.frobenius`, `Singularity.T7ClassGeneral.valueSubgroup_frobeniusField` | Parts 1 and 2, with the names of 11.2.5 and 11.2.6, and with the theorem of Temkin for the tower (#827, #838). The map $\varphi$ is `Singularity.T7ClassClosure.descent`. The parts of the cell 4 and part 3 are not in Lean. |
| 11.2.10 | `Singularity.T7ClassClosure.localUniformizationPthRootStepFinitelyGenerated_holds`, `Singularity.T7ClassClosure.localUniformizationPthRootStep_finitelyGeneratedCorankOne` | They prove the Prop `Singularity.LocalUniformizationPthRootStepFinitelyGenerated`, with no open Prop (#783). Its input is `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds`. T7 and T7$^{\mathrm{rc}}$ in the cell 3 are `Singularity.T7Assembly.localUniformizationPthRootStepCellThree_holds` (#831) and `Singularity.T7Proof.regularCenterPthRootStepCellThree_holds` (#844). |
| 11.3.1 | `Singularity.finrank_adjoin_eq_of_pow`, `Singularity.relfinrank_adjoin_eq_of_pow_eq`, `Singularity.valuation_eq_of_adjoin_eq_top`, `Singularity.existsUnique_valuationSubring_comap_eq`, `Singularity.valuation_sub_algebraMap_pow` | Part 1 (two names), part 2 (two names), part 3. |
| 11.3.2 | `Singularity.HasBestPthPowerApproximation` | Case R. |
| 11.3.3 | `Singularity.exists_valuation_sub_pow_lt`, `Singularity.valuation_sub_pow_ne_of_isLeast` | Part 1, and the second claim of part 3. |
| 11.3.4 | `Singularity.exists_valuation_sub_lt_one_of_mem_adjoin`, `Singularity.residueDegree_adjoin_eq_one`, `Singularity.relIndex_valueGroup_eq_one_or_eq`, `Singularity.ramificationIndex_adjoin_eq_one_or_eq` | Part 1 (two names, the first in an elementary form), and part 2 (two names). |
| 11.3.5 | `Singularity.exists_forall_mul_pow_lt`, `Singularity.exists_valuation_eval_eq` | The case $i_g = 0$, pointwise. |
| 11.3.6 | `Singularity.valuation_sub_pow_ne_of_isLeast`, `Singularity.relIndex_valueGroup_eq_of_isLeast`, `Singularity.ramificationIndex_adjoin_eq_of_hasBestPthPowerApproximation`, `Singularity.isImmediate_adjoin_of_not_hasBestPthPowerApproximation`, `Singularity.hasBestPthPowerApproximation_iff_not_immediate`, `Singularity.hasBestPthPowerApproximation_iff_of_adjoin_eq`, `Singularity.defect_adjoin_eq_of_not_hasBestPthPowerApproximation` | Parts 1 to 4 (#748), for subfields of a field $\Omega$ whose valuation has an archimedean value group. Part 4 has no hypothesis that $E$ is henselian. |
| 11.3.7 | `Singularity.not_hasBestPthPowerApproximation_henselization`, `Singularity.defect_henselization_adjoin_eq` | For a field inside an algebraically closed field $\Omega$ whose valuation has an archimedean value group, with the henselization `Singularity.henselization` built inside $\Omega$ (#748). |
| 11.3.8 to 11.3.10 | not in Lean | For 11.3.8, the claims on one step are the names of 11.3.6 and 11.3.7, and the tower is `Singularity.IsInT7Class.exists_pthRoot_tower` (#838). |
| 11.4.1 | `Singularity.derivation_eq_sum_pderiv`, `Singularity.lie_pderiv_pderiv`, `Singularity.isCoordinateFamily_localization_mvPolynomial`, `Singularity.isCoordinateFamily_atPrime_mvPolynomial` | Parts 2 and 3 for $k[x]$ and its localizations, as the structure `Singularity.IsCoordinateFamily` (#741). For $R$ when $\kappa = k$, `Singularity.exists_isCoordinateFamily_of_isRegularSystemOfParameters`, with no open Prop (#813). |
| 11.4.2 | `Singularity.tangentDerivations`, `Singularity.derivationIdeal`, `Singularity.logJacobian`, `Singularity.residualLogJacobian` | Definitions. |
| 11.4.3 | `Singularity.tangentDerivations_X_eq_span`, `Singularity.derivationIdeal_add_pow`, `Singularity.logJacobian_add_pow`, `Singularity.logJacobian_eq_bot_iff`, `Singularity.logJacobian_le_of_subset` | Parts 1, 3, 4 and 5, partly in $k[x]$. |
| 11.4.4 | `Singularity.taylorBasis`, `Singularity.exists_taylor`, `Singularity.taylor_coeff_unique` | |
| 11.4.5 | `Singularity.IsCoordinateFamily.existsUnique_eq_sum_pow_mul`, `Singularity.IsCoordinateFamily.mem_span_prod_pow_iff`, `Singularity.isRingPBasis_atPrime_mvPolynomial` | For a ring with a family of coordinates, so for the localizations of $k[x]$ (#741). Part 1 for $R$ when $\kappa = k$ is `Singularity.regularParametersArePBasis`, with no open Prop: it proves the Prop `Singularity.RegularParametersArePBasis` (#813). |
| 11.4.6 | `Singularity.IsCoordinateFamily.derivLogJacobian_le_span_iff`, `Singularity.derivLogJacobian_pow_add_prod_mul`, `Singularity.IsCoordinateFamily.derivLogJacobian_eq_span_iff`, `Singularity.residualDerivLogJacobian_eq_top_iff` | Parts 1 to 4, for a ring with a family of coordinates, and so for $R$ when $\kappa = k$ (#813). |
| 11.4.7 | `Singularity.IsCoordinateFamily.normalForm`, `Singularity.normalForm_localization_mvPolynomial`, `Singularity.isMonomialModPow_originLocalRing`, `Singularity.isMonomialModPow_of_isRegularSystemOfParameters` | The forms (A) and (B) for a ring with a family of coordinates and for the local rings of $k[x]$ at the points of $k^n$. The last claim for $k[x]_{(x)}$, and for $R$ when $\kappa = k$ with no open Prop (#813). |
| 11.4.8 to 11.4.10 | not in Lean | |
| 11.5.1 | `Singularity.IsMonomialModPow` | |
| 11.5.2 | `Singularity.exists_pow_eq_mem_subalgebra`, `Singularity.not_exists_pow_eq_of_pow_eq` | |
| 11.5.3 | `Singularity.exists_pow_eq_of_eq_add`, `Singularity.exists_normalForm_adjoin_eq`, `Singularity.IsRegularSystemOfParameters.image_changeParam`, `Singularity.IsMonomialModPow.exists_eq_add_prod_or`, `Singularity.exists_pow_eq_mul_prod_of_eq_add` | |
| 11.5.4 | `Singularity.Algebra.isRegularLocalRing_adjoinRoot_of_irreducible_map`, `Singularity.Algebra.maximalIdeal_adjoinRoot_of_irreducible_map`, `Singularity.Algebra.isRegularLocalRing_adjoinRoot_X_pow_sub_C_of_forall_pow_ne`, `Singularity.Algebra.isRegularLocalRing_adjoinRoot_X_pow_sub_C`, `Singularity.Algebra.maximalIdeal_adjoinRoot_X_pow_sub_C` | |
| 11.5.5 | `Singularity.hasRegularCenter_insert_of_forall_pow_ne`, `Singularity.hasRegularCenter_insert_of_mem_maximalIdeal` | |
| 11.5.6 | `Singularity.exists_toric_chart`, `Singularity.toricValuationHom`, `Singularity.exists_toric_chart_valuationSubring`, `Singularity.exists_toric_chart_mem` | |
| 11.5.7 | `Singularity.Algebra.isRegularLocalRing_quotient_binomials`, `Singularity.isRegularLocalRing_centerSubring_eval₂Hom`, `Singularity.toricChartRegularAt_of_finrank_prime`, `Singularity.toricChartRegular_of_prime`, `Singularity.toricChartRegularResidueAlgebraic_of_prime` | The conclusion, as `Singularity.ToricChartRegularAt`, for each prime $p$ (#739). Part 1 and the isomorphism of part 3 are not separate statements. |
| 11.5.8 | `Singularity.hasRegularCenter_of_centerSubring_closure`, `Singularity.hasRegularCenter_of_toricChartRegularAt`, `Singularity.toricInseparableStep_of_prime`, `Singularity.toricInseparableStepResidueAlgebraic_of_prime` | The toric step for each prime $p$, with no hypothesis. |
| 11.5.9 | `Singularity.monomialInseparableStep_of_prime`, `Singularity.monomialInseparableStepResidueAlgebraic_of_prime` | The Prop `Singularity.MonomialInseparableStep` for each prime $p$, with no hypothesis. Proved from `Singularity.toricInseparableStep_of_prime` by `Singularity.monomialInseparableStep_of_toricInseparableStep`. |
| 11.5.10 | `Singularity.hasRegularCenter_of_derivLogJacobian_eq_span_of_isRegularSystemOfParameters` | No open Prop (#755, #813). It takes $[E' : E] = p$, the residue field $k$ and a regular system of parameters of $R$. Case (B) with $\rho = 0$ is `Singularity.hasRegularCenter_of_eq_add_parameter`. |
| 11.5.11, 11.5.12 | not in Lean | |
| 11.6.1 | `Singularity.MonomialJacobian`, `Singularity.MonomialJacobianInDim` | Props (#757). $\mathrm{MJ}(F, \nu)$ and $\mathrm{MJ}(n, k)$. The divisor is a part of a family of coordinates (`Singularity.HasMonomialLogJacobian`). |
| 11.6.2 | `Singularity.hasLocalUniformization_of_monomialJacobian` | For each valuation of a function field over a perfect field, with the theorem of Temkin as the hypothesis `Singularity.localUniformization_inseparable` (#757). |
| 11.6.3 | `Singularity.monomialJacobianInDim_one` | No open Prop, for a perfect $k$ (#851). The form for one pair is `Singularity.IsInT7Class.monomialJacobian_one`, and the form for an algebraically closed $k$ is `Singularity.monomialJacobianInDim_one_of_isAlgClosed`. #851 fixed the hypothesis of `Singularity.monomialJacobian_of_forall_ringKrullDim_eq_one`: it now asks only for the fields $M$ with $[F : M] < \infty$. The step in one ring is `Singularity.IsCoordinateFamily.monomialJacobian_dim_one`. |
| 11.6.4 | not in Lean in this form | Part 1 for the pairs of $\mathcal{C}(4, k)$ is `Singularity.hasLocalUniformization_of_monomialJacobianInDim` with $n = 4$, from the Props of Temkin and MJ (#838). |
| 11.6.5 | not in Lean | $\mathrm{MJ}(n, k)$ is the Prop `Singularity.MonomialJacobianInDim`. Lean proves it for $n = 1$ (#851), and for no $n \ge 2$. |
| 11.6.6 | `Singularity.map_centerChart_logJacobian_of_subset`, `Singularity.logJacobian_centerChart_eq_span_of_subset`, `Singularity.logJacobian_centerChart_le_map` | In one chart of $k[x]$. |
| 11.6.7 | `Singularity.blowupExample_logJacobian_eq_top`, `Singularity.blowupExample_logJacobian_centerChart_ne_span` | |
| 11.6.8 to 11.6.10 | not in Lean | |
| 11.7.1 | `Singularity.isAbhyankarValuation_iff_of_cell`, `Singularity.IsAbhyankarValuation.free_valueGroup` | Part 1. |
| 11.7.2 | `Singularity.hasLocalUniformization_of_trdeg_le_one`, `Singularity.localUniformizationPthRootStep_one` | Part 2, and T7($1, k$) of part 3 with no hypothesis (#851). |
| 11.7.3 | `Singularity.T7Assembly.localUniformizationPthRootStepCellOne_of_cited`, `Singularity.T7Proof.regularCenterPthRootStepCellOne_of_cited`, `Singularity.T7Proof.hasLocalUniformization_of_le_three` | From the cited theorems, the Props `Singularity.LocalUniformizationTrdegTwo` and `Singularity.localUniformization_three` (#831, #844). |
| 11.7.4 | `Singularity.T7Assembly.localUniformizationPthRootStepCellTwo_holds`, `Singularity.T7Proof.regularCenterPthRootStepCellTwo_holds` | No open Prop (#831, #844). The proofs use Theorem 13.7.5 (`Singularity.localUniformizationCellAlgClosed_abhyankar_holds`) in place of the cited theorem. Theorem 13.7.5 is a result of this project that no outside expert has read. The form with the cited theorem, the Prop `Singularity.localUniformization_abhyankar`, is `Singularity.T7Assembly.localUniformizationPthRootStepCellTwo_of_localUniformization_abhyankar`. |
| 11.7.5 | not in Lean | Part 4 is `Singularity.T7Assembly.localUniformizationPthRootStepCellThree_holds` and `Singularity.T7Proof.regularCenterPthRootStepCellThree_holds`, with no open Prop (#831, #844). Local uniformization of the cell is `Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds`. The property M of the cell is `Singularity.T1PropertyM.propertyMDefectOneFinitelyGenerated_holds` (#712). Part 2 for the property M is `Singularity.T7PropertyMStep.propertyM_pthRootStep_finitelyGenerated` (#787). Good rings are defined (`Singularity.IsGoodRing`, #830), but the good rings of the theorem are not in Lean. |
| 11.7.6 | `Singularity.T7Assembly.localUniformizationPthRootStep_of_le_three`, `Singularity.T7Proof.regularCenterPthRootStep_of_le_three`, `Singularity.T7Proof.hasLocalUniformization_of_le_three` | For $n \le 3$, from the cited theorems (#831, #844). For $n = 1$, `Singularity.localUniformizationPthRootStep_one` has no hypothesis (#851). The cells 2 and 3 are the names of 11.7.4 and 11.7.5. |
| 11.7.7 to 11.7.9 | not in Lean | |
| 11.8.1 | not in Lean | Part 4 in part, by the names of 11.2.6 (#827). |
| 11.8.2 | `Singularity.PropertyMPthRootStep` | Prop (#787). The property M is `Singularity.HasPropertyM`, and `Singularity.hasLocalUniformization_of_hasPropertyM` gives local uniformization from it. |
| 11.8.3 | not in Lean | The form for the property M is `Singularity.T7PropertyMStep.propertyM_pthRootStep_ramified`, from the Prop `Singularity.PropertyMRamifiedRadicalStep` (#787). `Singularity.T7GoodRing.propertyMRamifiedRadicalStep` and `Singularity.T7GoodRing.propertyMPthRootStepRamified` prove them from the open Prop `Singularity.T3Assembly.RationalM` alone (#861). The chart of Lemma 3.50.10 is `Singularity.T7RamifiedStep.exists_isGoodRing_of_pow_eq`, with no open Prop (#830). |
| 11.8.4, 11.8.5, 11.8.10 to 11.8.12 | not in Lean | |
| 11.8.6 | not in Lean in this form | The form for the property M is `Singularity.T7PropertyMStep.propertyM_pthRootStep_rationalBase`, with no open Prop and with other hypotheses (#787). |
| 11.8.7 | `Singularity.T7PropertyMStep.propertyMPthRootStep_iff_defect`, `Singularity.T7PropertyMStep.propertyMPthRootStep_of_cases` | Statements 1 and 2, from the Prop `Singularity.PropertyMRamifiedRadicalStep` (#787). `Singularity.T7GoodRing.propertyMPthRootStep_iff_defect` proves statements 1 and 2 from the open Prop `Singularity.T3Assembly.RationalM` alone (#861). Statement 3 is not in Lean. |
| 11.8.8 | `Singularity.T7PropertyMStep.propertyM_pthRootStep_finitelyGenerated`, `Singularity.T7PropertyMStep.propertyM_pthRootStepDefect_finitelyGenerated` | Part 1 for the property M, with no open Prop (#787). The good rings, part 2 and part 3 are not in Lean. |
| 11.8.9 | not in Lean | Part 1 is now Theorem 11.12.2. The M form of Theorem 5.1.1 is the Prop `Singularity.PropertyMTameCorankOne`. |
| 11.9.1 | not in Lean in this form | For one pair, `Singularity.T7Proof.hasRegularCenter_image_of_hasLocalUniformization` (#844) and `Singularity.T7Assembly.hasLocalUniformization_of_step` (#831). |
| 11.9.2, 11.9.6 to 11.9.11 | not in Lean | Problem 11.9.6 names the Props `Singularity.PropertyMSecondLevel` (T5-R) and `Singularity.PropertyMPseudoLimitStep` (T9). |
| 11.9.3 | not in Lean in this form | The "if" directions of parts 1, 3 and 4 for $n \ge 4$, parts 3 and 4 with a stronger hypothesis than K3: `Singularity.T7Proof.regularCenterPthRootStepCellFour_of_notFinitelyGenerated`, `Singularity.T7Proof.regularCenterPthRootStepCellFive_of_cells` and `Singularity.T7Proof.regularCenterPthRootStep_of_four_le` (#844), with the forms for T7 in `Singularity.T7Assembly` (#831). Target T7 for $n = 4$ is also the Prop `Singularity.LocalUniformizationPthRootStepFour`. With the Lean proof of K2, part 1 gives T7$^{\mathrm{rc}}$ and Target T7 in the cell 4 with no hypothesis: `Singularity.T3KernelTwo.regularCenterPthRootStepCellFour_holds`, `Singularity.T3KernelTwo.localUniformizationPthRootStepCellFour_holds` (#1094). |
| 11.9.4 | not in Lean | Replaced by Corollary 11.12.3. The Props `Singularity.LocalUniformizationTameCorankOne` and `Singularity.PropertyMTameCorankOne`. |
| 11.9.5 | not in Lean | Its part on local uniformization is the Prop `Singularity.LocalUniformizationWildCorankOne` with $r = 3$, proved with no named hypothesis (tamnd/singularity-lean#1065), and (UP$_m$) is the Prop `Singularity.StepByPthRootProblem`, proved with no named hypothesis (tamnd/singularity-lean#1035). |
| 11.11.1 to 11.11.8, 11.11.10 to 11.11.17 | not in Lean | |
| 11.11.9 | not in Lean | It is $\mathrm{MJ}(2, k)$, the case $n = 2$ of Problem 11.6.5. $\mathrm{MJ}(n, k)$ is the Prop `Singularity.MonomialJacobianInDim`. Lean proves it for $n = 1$ (#851), and for no $n \ge 2$. |
| 11.12.1, 11.12.4 to 11.12.7, 11.12.9, 11.12.10 | not in Lean | |
| 11.12.2 | not in Lean | The two forms of Theorem 5.1.1 that its proof uses are the Props `Singularity.LocalUniformizationTameCorankOne` and `Singularity.PropertyMTameCorankOne`. `Singularity.T2Assembly.localUniformizationTameCorankOne_of_hypotheses` and `Singularity.T2Assembly.propertyMTameCorankOne_of_hypotheses` derive them from inputs with Lean proofs on main for a prime $p$. `Singularity.T2Proof.localUniformizationTameCorankOne_holds` and `Singularity.T2Proof.propertyMTameCorankOne_holds` (#698) prove them for each prime $p$ (Remark 11.12.5). `Singularity.T2CharZero.localUniformizationTameCorankOne_zero` and `Singularity.T2CharZero.propertyMTameCorankOne_zero` (#744) prove them for $p = 0$ (Volume 9, Section 5.19). |
| 11.12.3 | not in Lean | The restriction of `Singularity.LocalUniformizationPthRootStep` to the tame part of the cell 4 is not stated. |
| 11.12.8 | not in Lean in this form | It is the restriction of the Prop `Singularity.LocalUniformizationPthRootStepRamified` to the wild part of the cell 4. |
| 11.13.1, 11.13.3 to 11.13.6, 11.13.9 to 11.13.16 | not in Lean | |
| 11.13.2 | not in Lean | Two inputs are in Lean: `Singularity.IsEtaleGenerator.centerSubring_closure_eq` (Volume 5, Lemma 1.3.3, first part) and `Singularity.T6AbhyankarCell.le_henselization_adjoin` (the inclusion of Proposition 13.7.4, part 1). |
| 11.13.7 | not in Lean | The lattice lemma that its proof uses is `Singularity.latticeLemma`. |
| 11.13.8 | not in Lean | It is the case $s = 0$ of Problem 11.6.5. $\mathrm{MJ}(n, k)$ is the Prop `Singularity.MonomialJacobianInDim`. Lean proves it for $n = 1$ (#851), and for no $n \ge 2$. |
| 11.14.1 to 11.14.7, 11.14.10, 11.14.11, 11.14.13 to 11.14.18 | not in Lean | |
| 11.14.8 | not in Lean | The lattice lemma that its proof uses is `Singularity.latticeLemma`. |
| 11.14.9 | not in Lean | It reduces $\mathrm{MJ}$ to the existence of an arc chart. $\mathrm{MJ}(n, k)$ is the Prop `Singularity.MonomialJacobianInDim`. Lean proves it for $n = 1$ (#851), and for no $n \ge 2$. |
| 11.14.12 | not in Lean | It is the case $\Gamma \cong \mathbb{Z}$ of Problem 11.6.5. Its input, Proposition 11.9.2, part 2, is not in Lean. |
| 11.15.1 to 11.15.13 | not in Lean | Definition 3.45.4 of a dense subfield, which Lemma 11.15.3 and Corollary 11.15.4 use, is `Singularity.DenseSubfield`. |
| 11.16.1 to 11.16.14 | not in Lean | The lattice lemma, which Lemma 11.16.2 uses, is `Singularity.latticeLemma`. Definition 3.45.4 of a dense subfield, which Lemma 11.16.4 and Theorem 11.16.5 use, is `Singularity.DenseSubfield`. |
| 11.17.1 to 11.17.10 | not in Lean | The log Jacobian ideal, which Theorem 11.17.5 uses, is `Singularity.derivationIdeal`, and in the polynomial model `Singularity.logJacobian`. Proposition 2.7.9, part 1, which Lemma 11.17.2 uses, is `Singularity.IsCompleteCase.finite_free`. |
| 11.18.1 to 11.18.11 | not in Lean | Theorem 12.5.4, which Theorem 11.18.7 uses, is `Singularity.Algebra.exists_quadraticTransform_chain`. The log Jacobian ideal, which Corollary 11.18.8 uses, is `Singularity.derivationIdeal`. |
| 11.19.1 to 11.19.15 | not in Lean | The log Jacobian ideal, which Theorem 11.19.7 uses, is `Singularity.derivationIdeal`. The statement $\mathrm{MJ}(F, \nu)$, whose conclusion Theorem 11.19.7, part 3, and Proposition 11.19.12 give in special cases, is the Prop `Singularity.MonomialJacobian`. |
| 11.20.1 to 11.20.11 | not in Lean | The statement $\mathrm{MJ}(F, \nu)$, whose conclusion Theorem 11.20.6 gives for the field $M = F$, is the Prop `Singularity.MonomialJacobian`, and the log Jacobian ideal is `Singularity.derivationIdeal`. Lemma 11.20.2 uses Proposition 11.6.2, whose Lean form `Singularity.hasLocalUniformization_of_monomialJacobian` takes the full Prop `Singularity.MonomialJacobian` and the hypothesis `Singularity.localUniformization_inseparable`. |
| 11.21.1 to 11.21.13 | not in Lean | The statement $\mathrm{MJ}(F, \nu)$, whose conclusion Theorem 11.21.9 and Corollaries 11.21.10 and 11.21.11 give for some subfields $M$, is the Prop `Singularity.MonomialJacobian`, and the log Jacobian ideal is `Singularity.derivationIdeal`. |
| 11.22.1 to 11.22.15 | not in Lean | The statement $\mathrm{MJ}(F, \nu)$, whose conclusion Theorem 11.22.5 gives for the field $M = F$ and Theorem 11.22.11 and Corollary 11.22.12 give for some subfields $M$, is the Prop `Singularity.MonomialJacobian`, and the log Jacobian ideal is `Singularity.derivationIdeal`. |
| 11.23.1 to 11.23.12 | not in Lean | The statement $\mathrm{MJ}(F, \nu)$, whose conclusion Theorem 11.23.3 and Theorem 11.23.7 give for some subfields $M$, is the Prop `Singularity.MonomialJacobian`, and the log Jacobian ideal is `Singularity.derivationIdeal`. |
| 11.24.1 to 11.24.6 | not in Lean | The statement $\mathrm{MJ}(F, \nu)$, whose conclusion Theorem 11.24.2 gives for some subfields $M$, is the Prop `Singularity.MonomialJacobian`, and the log Jacobian ideal is `Singularity.derivationIdeal`. |
| 11.25.1 to 11.25.12 | not in Lean | The statement $\mathrm{MJ}(F, \nu)$, whose conclusion Theorem 11.25.5 transfers to some separable extensions, is the Prop `Singularity.MonomialJacobian`, the log Jacobian ideal is `Singularity.derivationIdeal`, and Definition 3.45.4 of a dense subfield is `Singularity.DenseSubfield`. |
| 11.26.1 to 11.26.7 | not in Lean | The statement $\mathrm{MJ}(F, \nu)$, whose conclusion Corollaries 11.26.4 and 11.26.5 give for some separable extensions of fields with a surface system, is the Prop `Singularity.MonomialJacobian`, and the log Jacobian ideal is `Singularity.derivationIdeal`. |
| 11.27.1 to 11.27.13 | not in Lean | Target T7, which Theorem 11.27.3 proves for the class $\mathcal{W}$ given claims of Chapters 3 and 6, is the Prop `Singularity.LocalUniformizationPthRootStep`, and its form for M is `Singularity.PropertyMPthRootStep`. Problem 11.9.5, which Theorem 7.14.1 solves on paper as a result of this project, is `Singularity.LocalUniformizationWildCorankOne p 3`, proved in Lean with no named hypothesis (tamnd/singularity-lean#1065), and (UP$_m$) is `Singularity.StepByPthRootProblem p m`, proved with no named hypothesis (tamnd/singularity-lean#1035). |
| 11.28.1 to 11.28.13 | not in Lean | Good rings are `Singularity.IsGoodRing`. The equality $\Gamma_{L^q} = q\Gamma_L$ of Proposition 11.28.3, part 1, is `Singularity.T7ClassGeneral.valueSubgroup_frobeniusField`, and HR under the Frobenius map is `Singularity.T3FrobeniusLink.hrWith_frobenius_iff`. The HR input of Theorem 11.28.5 is `Singularity.T3PerturbDischarged.hrWith_fieldFn_of_temkin`, with the theorems of Temkin and of Knaf and Kuhlmann as named hypotheses, and its links are `Singularity.T3InseparableBase.towerField_link`. |
| 11.29.1 to 11.29.17 | not in Lean | The chart of type M, Lemma 11.29.4, is `Singularity.T7RamifiedStep.exists_isGoodRing_of_pow_eq` with $\ell = p$, with no open Prop. Good rings are `Singularity.IsGoodRing`, and the regular system of parameters as a $p$-basis, which Lemma 11.29.1 uses, is `Singularity.regularParametersArePBasis`. The chart of type T, the criterion, the fibration and the descent are not in Lean. |
| 11.30.1 to 11.30.9 | not in Lean | The statement $\mathrm{MJ}(F, \nu)$, whose conclusion Theorem 11.30.3 and Corollaries 11.30.4, 11.30.6 and 11.30.7 give for some fields of the pairs of Definition 11.22.1 in dimension four, is the Prop `Singularity.MonomialJacobian`, and the log Jacobian ideal is `Singularity.derivationIdeal`. |
| 11.31.1 to 11.31.17 | not in Lean | Good rings of corank $1$ are `Singularity.IsGoodRing`, and the corank $s \ge 2$ of Definition 11.31.1 is not in Lean. M is `Singularity.HasPropertyM`, the data of Target T5 are `Singularity.T5Data`, and T5-R is the Prop `Singularity.PropertyMSecondLevel`. For $s = 1$ the chart of Theorem 11.31.6, part 1, with $\ell = p$ is `Singularity.T7RamifiedStep.exists_isGoodRing_of_pow_eq`, and the Lean proof of `Singularity.PropertyMRamifiedRadicalStep` uses the open Prop `Singularity.T3Assembly.RationalM`, which the route of Theorem 11.31.6 avoids. |
| 11.32.1 to 11.32.13 | not in Lean | The statement $\mathrm{MJ}(F, \nu)$, whose conclusion Theorem 11.32.5 and Corollaries 11.32.8 to 11.32.11 give for some fields of the pairs of Proposition 11.19.11 and Definition 11.22.1 for $p = 2$, is the Prop `Singularity.MonomialJacobian`, and the log Jacobian ideal is `Singularity.derivationIdeal`. |
| 11.33.1 to 11.33.12 | not in Lean | Good rings are `Singularity.IsGoodRing`, and elements of monomial type are `Singularity.IsMonomialType`. Case 1 of Theorem 4.4.16, which Theorem 11.33.4, part 2, uses, is `Singularity.exists_first_integral_of_derivLogJacobian_eq_span`, and its consequence for foliated monomial elements is `Singularity.isFoliatedMonomial_of_derivLogJacobian_eq_span`. The Taylor basis of Theorem 11.33.3, part 2, is close to `Singularity.taylorBasis`. The saturated forms, the criteria and Theorem 11.33.6 are not in Lean. Problem 11.33.12 restates the question whether an obstructed step exists. Problems 11.29.17 and 11.9.9 stay open, and they are not in Lean. |
| 11.34.1 to 11.34.10 | not in Lean | Good rings of corank $1$ are `Singularity.IsGoodRing`, and the corank $s \ge 2$ is not in Lean. M is `Singularity.HasPropertyM`, and the data of Target T5 are `Singularity.T5Data`. The Artin-Schreier chart of Theorem 11.34.3 and the Hensel chart of Lemma 11.34.2 are not in Lean. |

### The Lean assembly of Target T7

The milestone issue #685 plans a complete Lean proof of Target T7 in each case where it can be proved, and a precise Lean statement of each case that stays open. It does not claim the open case. On main the assembly of this plan exists. We describe it in five parts: the class, the cells, the tower, T7$^{\mathrm{rc}}$, and the end theorems with their open inputs. The modules are `Singularity.Valuation.T7ClassGeneral`, `Singularity.Valuation.T7Assembly`, `Singularity.Valuation.T7Tower`, `Singularity.Valuation.T7Proof` and `Singularity.Valuation.T7MonomialJacobianOne`.

The class. The structure `Singularity.IsInT7Class k n V` (#827) is the class $\mathcal{C}(n, k)$ of Definition 11.1.1. Its four fields say that $F/k$ is a function field, that its transcendence degree is $n$, that $\mathcal{O}_\nu$ has Krull dimension one, and that $k$ maps onto the residue field. It does not ask that $k$ is algebraically closed. The theorems that need this ask it separately. `Singularity.IsInT7Class.of_finiteDimensional` puts each finite extension in the class, for an algebraically closed $k$ (Proposition 11.2.6). `Singularity.IsInT7Class.comap_of_finiteDimensional` puts each subfield of finite index in the class (Proposition 11.2.5). `Singularity.IsInT7Class.rationalRank_eq_and_index_le` gives the equal rational ranks, the bound on the index of the value groups and the finite generation. `Singularity.IsInT7Class.frobenius` puts the field $F^q$ in the class. So the class and each cell are closed under the steps of Target T7. The parts on regular local rings, part 3 of Propositions 11.2.5 and 11.2.6, are not in Lean.

The cells. The module `Singularity.Valuation.T7Assembly` (#831) states Target T7 in each cell, as the Props `Singularity.LocalUniformizationPthRootStepCellOne` to `Singularity.LocalUniformizationPthRootStepCellFive`. Lean gives each cell by the rational rank $r$ of $\nu$. This is the same as Definition 11.1.4, because $s = n - r$ when the residue field is $k$. The cell 1 is $n \le 3$. The cell 2 is $n \ge 4$ and $r = n$. The cells 3 and 4 are $n \ge 4$ and $r + 1 = n$, with a value group that is finitely generated in the cell 3 and not finitely generated in the cell 4. The cell 5 is $n \ge 4$ and $r + 2 \le n$. `Singularity.T7Assembly.localUniformizationPthRootStep_iff_cells` says that Target T7 holds if and only if it holds in the five cells. The module proves Target T7 in the cell 1 from the cited theorems for $n = 2$ and $n = 3$ (`Singularity.T7Assembly.localUniformizationPthRootStepCellOne_of_cited`). It proves Target T7 in the cells 2 and 3 with no open Prop (`Singularity.T7Assembly.localUniformizationPthRootStepCellTwo_holds`, `Singularity.T7Assembly.localUniformizationPthRootStepCellThree_holds`). The proof in the cell 2 uses Theorem 13.7.5, a result of this project that no outside expert has read. The proof in the cell 3 uses Target T1 in Lean. In the cell 4 the module proves Target T7 from the kernel K2, the Prop `Singularity.LocalUniformizationDefectOneNotFinitelyGenerated p (n - 1)` (`Singularity.T7Assembly.localUniformizationPthRootStepCellFour_of_notFinitelyGenerated`). Lean proves this Prop for each prime $p$ and each $r$ (`Singularity.T3KernelTwo.localUniformizationDefectOneNotFinitelyGenerated_holds`), so `Singularity.T3KernelTwo.localUniformizationPthRootStepCellFour_holds` proves Target T7 in the cell 4 with no hypothesis (#1094). In the cell 5 it proves Target T7 from local uniformization in each cell $(r, s)$ with $r + s = n$ and $s \ge 2$, the Props `Singularity.LocalUniformizationCellAlgClosed p r s` (`Singularity.T7Assembly.localUniformizationPthRootStepCellFive_of_cells`). This hypothesis asks more than the kernel K3, because it includes the complete case. The structure `Singularity.T7Hypotheses` collects four inputs: the two cited theorems and Target T7 in the cells 4 and 5. `Singularity.T7Assembly.localUniformizationPthRootStep_of_t7Hypotheses` gives Target T7 from it. `Singularity.T3KernelTwo.t7Hypotheses_of_cellFive` builds this structure from the two cited theorems and Target T7 in the cell 5, and `Singularity.T3KernelTwo.localUniformizationPthRootStep_of_cellFive` gives Target T7 for $n \ge 4$ from the cell 5 alone (#1094).

The tower. The module `Singularity.Valuation.T7Tower` (#838) states T7$^{\mathrm{rc}}$ as the Prop `Singularity.RegularCenterPthRootStep p n` (Definition 11.1.3). `Singularity.localUniformizationPthRootStep_of_regularCenterPthRootStep` proves that T7$^{\mathrm{rc}}$ gives Target T7 (Exercise 2 of Section 11.1). `Singularity.IsInT7Class.exists_pthRoot_tower` builds the tower of Proposition 11.1.6 from the theorem of Temkin, and it puts each field of the tower in the class. `Singularity.hasLocalUniformization_of_regularCenterPthRootStep` is Theorem 11.1.8, part 1, for the whole class: the theorem of Temkin and T7$^{\mathrm{rc}}$($n, k$) give local uniformization of each pair of $\mathcal{C}(n, k)$. The same module proves `Singularity.hasLocalUniformization_of_monomialJacobianInDim`: the theorem of Temkin and $\mathrm{MJ}(n, k)$ give local uniformization of each pair of $\mathcal{C}(n, k)$.

The cells of T7$^{\mathrm{rc}}$. The module `Singularity.Valuation.T7Proof` (#844) states T7$^{\mathrm{rc}}$ in each cell, as the Props `Singularity.RegularCenterPthRootStepCellOne` to `Singularity.RegularCenterPthRootStepCellFive`, with the same cells. `Singularity.T7Proof.cell_cases` proves that each pair lies in one of the five cells, and `Singularity.T7Proof.regularCenterPthRootStep_iff_cells` says that T7$^{\mathrm{rc}}$ holds if and only if it holds in the five cells. The module proves T7$^{\mathrm{rc}}$ in the cell 1 from the cited theorems (`Singularity.T7Proof.regularCenterPthRootStepCellOne_of_cited`), and in the cells 2 and 3 with no open Prop (`Singularity.T7Proof.regularCenterPthRootStepCellTwo_holds`, `Singularity.T7Proof.regularCenterPthRootStepCellThree_holds`). These proofs use Theorem 11.1.8, part 2, for one pair (`Singularity.T7Proof.hasRegularCenter_image_of_hasLocalUniformization`). In the cells 4 and 5 it proves T7$^{\mathrm{rc}}$ from the same hypotheses as for Target T7 (`Singularity.T7Proof.regularCenterPthRootStepCellFour_of_notFinitelyGenerated`, `Singularity.T7Proof.regularCenterPthRootStepCellFive_of_cells`). The structure `Singularity.T7RCHypotheses` has four fields: the cited theorems for $n = 2$ and $n = 3$, and T7$^{\mathrm{rc}}$ in the cells 4 and 5. For $n \le 3$ the cells 4 and 5 are empty, and `Singularity.T7RCHypotheses.of_le_three` gives the structure from the cited theorems. For $n \ge 4$ the cell 1 is empty (`Singularity.T7Proof.regularCenterPthRootStepCellOne_of_four_le`). With the Lean proof of K2, `Singularity.T3KernelTwo.regularCenterPthRootStepCellFour_holds` proves T7$^{\mathrm{rc}}$ in the cell 4 with no hypothesis. `Singularity.T3KernelTwo.t7RCHypotheses_of_cellFive` builds `Singularity.T7RCHypotheses p n` from the cited theorems and T7$^{\mathrm{rc}}$ in the cell 5, and `Singularity.T3KernelTwo.regularCenterPthRootStep_of_cellFive` gives T7$^{\mathrm{rc}}$ for $n \ge 4$ from the cell 5 alone (#1094).

The end theorems. They are in the module `Singularity.Valuation.T7Proof` (#844). In each of them $p$ is a prime, and $(F, \nu) \in \mathcal{C}(n, k)$ is given by `Singularity.IsInT7Class k n V`.

1. `Singularity.T7Proof.hasLocalUniformization_of_four_le`. Let $k$ be algebraically closed of characteristic $p$, and let $n \ge 4$. Then each pair of $\mathcal{C}(n, k)$ has local uniformization if three statements hold: the theorem of Temkin (`Singularity.localUniformization_inseparable`), T7$^{\mathrm{rc}}$ in the cell 4 (`Singularity.RegularCenterPthRootStepCellFour p n`) and T7$^{\mathrm{rc}}$ in the cell 5 (`Singularity.RegularCenterPthRootStepCellFive p n`). The theorem has no other input. Its proof is `Singularity.hasLocalUniformization_of_regularCenterPthRootStep` with `Singularity.T7Proof.regularCenterPthRootStep_of_four_le`.
2. `Singularity.T7Proof.hasLocalUniformization_of_le_three`. Let $k$ be any field of characteristic $p$, and let $n \le 3$. Then the cited theorems for $n = 2$ and $n = 3$ give local uniformization of each pair of $\mathcal{C}(n, k)$. The theorem of Temkin is not used.
3. `Singularity.T7Proof.hasLocalUniformization_of_t7RCHypotheses`. Let $k$ be algebraically closed of characteristic $p$. Then the theorem of Temkin and `Singularity.T7RCHypotheses p n` give local uniformization of each pair of $\mathcal{C}(n, k)$, for each $n$.

`Singularity.T7Proof.localUniformizationPthRootStep_of_t7RCHypotheses` and `Singularity.T7Proof.localUniformizationPthRootStep_of_four_le'` give Target T7 from the same inputs, with no use of the theorem of Temkin.

The open inputs. The end theorem for $n \ge 4$ has exactly three inputs. Each of them is a Prop, not an axiom.

1. The theorem of Temkin, `Singularity.localUniformization_inseparable` (box C5 of #685). It is cited, and it is not proved in Lean.
2. T7$^{\mathrm{rc}}$ in the cell 4, `Singularity.RegularCenterPthRootStepCellFour p n` (box C2). It follows from the kernel K2 (Section 11.9). On paper K2 is open (Section 2.7). Lean proves K2, and so it proves this input: `Singularity.T3KernelTwo.regularCenterPthRootStepCellFour_holds` (#1094). On paper its tame part follows from Theorem 5.1.1 (Corollary 11.12.3), a claim of this project. This step is not in Lean.
3. T7$^{\mathrm{rc}}$ in the cell 5, `Singularity.RegularCenterPthRootStepCellFive p n` (box C1). It is open (Problem 11.9.6).

So `Singularity.T3KernelTwo.hasLocalUniformization_of_cellFive` is the end theorem for $n \ge 4$ with the input 2 proved. It has two inputs: the theorem of Temkin, which is cited, and T7$^{\mathrm{rc}}$ in the cell 5, which is open (#1094).

For $n \le 3$ the inputs are the cited theorems, the Props `Singularity.LocalUniformizationTrdegTwo` and `Singularity.localUniformization_three`. Two parts of the plan are routes and not inputs: $\mathrm{MJ}(n, k)$ for $n \ge 2$ (box C3, the Prop `Singularity.MonomialJacobianInDim`) and the good rings (box C4). A proof of $\mathrm{MJ}(n, k)$ gives local uniformization in $\mathcal{C}(n, k)$ by `Singularity.hasLocalUniformization_of_monomialJacobianInDim`, and so T7$^{\mathrm{rc}}$ in the cells 4 and 5 by Theorem 11.1.8, part 2. The end theorems do not use these routes.

### Why the end theorem uses T7$^{\mathrm{rc}}$

A student may ask why the end theorem takes T7$^{\mathrm{rc}}$ in the cells 4 and 5 as inputs, and not Target T7. Target T7 is the statement of this chapter, and it is weaker. The reason is Remark 11.1.9. The tower of Proposition 11.1.6 starts at the field $K_0 = L^q$. This field depends on the finite set $S$, through the field $L$ of the theorem of Temkin. On $K_0$ we know only one regular center, for the one set $S^q$. Target T7 climbs one step only if $\nu$ has local uniformization on the lower field, for all finite sets at once. So to climb from $K_0$ with Target T7, we need local uniformization of $\nu$ on $K_0$. By Exercise 4 of Section 11.1 this is local uniformization of $w$ on $L$, and $(L, w)$ lies in the same cell as $(F, \nu)$ (Proposition 11.2.9, part 2). So we need the result that we want to prove, and the argument is circular. T7$^{\mathrm{rc}}$ climbs one step from one regular center for one finite set. The theorem of Temkin gives exactly this on $K_0$. So the tower climbs to $F$ with T7$^{\mathrm{rc}}$, and the argument is not circular.

Lean shows the same gap. `Singularity.IsInT7Class.hasLocalUniformization_of_localUniformizationPthRootStep` climbs a finite purely inseparable tower with Target T7, but it needs local uniformization of $\nu$ on the bottom field as a hypothesis. `Singularity.hasLocalUniformization_of_regularCenterPthRootStep` climbs with T7$^{\mathrm{rc}}$, and it needs only the theorem of Temkin. T7$^{\mathrm{rc}}$ gives Target T7 (`Singularity.localUniformizationPthRootStep_of_regularCenterPthRootStep`). By Theorem 11.1.8, part 3, T7$^{\mathrm{rc}}$ in a cell holds if and only if each pair of the cell has local uniformization. So the inputs of the end theorem are exactly as hard as local uniformization in the cells 4 and 5, and not harder. A proof of Target T7 alone in the cells 4 and 5 would not give the end theorem, because we do not know a proof that Target T7 in a cell gives local uniformization in the cell.

### The levels of the plan

The plan of #685 has nine levels, and each level uses only the levels before it. The file `formalization.yaml` of the project lists each Prop that the final theorems use. We give the state of each level on main.

Level 0, the statements. This level is done. The class is `Singularity.IsInT7Class` (#827). Target T7 and T7$^{\mathrm{rc}}$ are stated in each cell (#831, #844), and the structures `Singularity.T7Hypotheses` and `Singularity.T7RCHypotheses` collect their inputs. MJ is stated as the Props `Singularity.MonomialJacobian` and `Singularity.MonomialJacobianInDim` (#757). The two cases of Target T7 are stated (Proposition 11.10.2), Target T7 in the cell 3 also as the Prop `Singularity.LocalUniformizationPthRootStepFinitelyGenerated` (#783), and the form M of Target T7 as the Prop `Singularity.PropertyMPthRootStep` (#787).

Level 1, the class. This level is done, except the parts on regular local rings. The inequality $ef \le [L : K]$ is Lemma 11.2.2. The module `Singularity.Valuation.T7ClassClosure` (#783) proves the closure for an extension $L/K$ with $L^{p^e} \subseteq K$. The module `Singularity.Valuation.T7ClassGeneral` (#827) proves it for each finite extension and each subfield of finite index, with the rational rank, the finite generation and the bound on the index of value groups. Part 3 of Propositions 11.2.5, 11.2.6 and 11.2.9 is not in Lean.

Level 2, the two cases. This is Theorem 11.3.6 and Lemma 11.3.7. Part 1 of Theorem 11.3.6 is on main, and Example 11.10.3 reads its proof. Parts 2 to 4 and Lemma 11.3.7 are on main in the module `Singularity.Valuation.T7TwoCases` (#748). In case D the step is immediate (`Singularity.isImmediate_adjoin_of_not_hasBestPthPowerApproximation`) and its defect is $p$ (`Singularity.defect_adjoin_eq_of_not_hasBestPthPowerApproximation`, with the defect `Singularity.Valuation.defect` of #668). The step is in case R if and only if it is not immediate (`Singularity.hasBestPthPowerApproximation_iff_not_immediate`). Case D passes to the henselization (`Singularity.not_hasBestPthPowerApproximation_henselization`, `Singularity.defect_henselization_adjoin_eq`). The rank one is the hypothesis `MulArchimedean` on the value group of an ambient field $\Omega$, and the henselization part needs an algebraically closed $\Omega$. Corollary 11.3.8 is not on main.

Level 3, the normal form. This is Section 11.4: the basis of $R$ over $R^p$, the divisibility rule, the criterion for the log Jacobian ideal, and the normal forms (A) and (B). On main the library has the Taylor basis (`Singularity.taylorBasis`) and the log Jacobian ideal in the polynomial model (`Singularity.logJacobian`). It proves Lemma 11.4.5 and Propositions 11.4.6 and 11.4.7 for each ring with a family of coordinates, the structure `Singularity.IsCoordinateFamily` (module `Singularity.Valuation.T7NormalForm`, #708). It constructs families of coordinates for $k[x]$, for each of its localizations and for its local ring at each prime (`Singularity.isCoordinateFamily_localization_mvPolynomial`, `Singularity.isCoordinateFamily_atPrime_mvPolynomial`, #741), and it proves that a family of coordinates is a $p$-basis (`Singularity.IsCoordinateFamily.isRingPBasis`). For a regular local ring that is essentially of finite type over a perfect field $k$, with residue field $k$, each regular system of parameters is a $p$-basis (`Singularity.regularParametersArePBasis`, module `Singularity.Valuation.T7RegularPBasis`, #813), by the theorem of Kunz (module `Singularity.Algebra.KunzRegular`). So the normal form holds for these rings with no open Prop. For the localizations of $k[x]$ the normal form is `Singularity.normalForm_localization_mvPolynomial`. The case of a residue field $\kappa \ne k$ is not in Lean.

Level 4, the monomial step. This is Section 11.5. On main the monomial step for an algebraic residue field is equivalent to the toric step (`Singularity.monomialInseparableStepResidueAlgebraic_iff_toric`), and the toric step follows from the Prop `Singularity.ToricChartRegular` (`Singularity.toricInseparableStep_of_toricChartRegular`). This Prop is the regularity of the toric chart, the conclusion of Proposition 11.5.7. It is proved for each prime $p$ (`Singularity.toricChartRegular_of_prime`, #739). So the toric step and the monomial step are proved for each prime $p$, with no hypothesis (`Singularity.toricInseparableStep_of_prime`, `Singularity.monomialInseparableStep_of_prime`). The step from a monomial log Jacobian ideal, Proposition 11.5.10, is proved with no open Prop (`Singularity.hasRegularCenter_of_derivLogJacobian_eq_span_of_isRegularSystemOfParameters`, module `Singularity.Valuation.T7MonomialJacobianStep`, #755 and #813). This level is done.

Level 5, the tower and MJ. The tower is done. The tower in the class is `Singularity.IsInT7Class.exists_pthRoot_tower`, and Theorem 11.1.8, part 1, is `Singularity.hasLocalUniformization_of_regularCenterPthRootStep` (#838). Both take the theorem of Temkin as a hypothesis. The module `Singularity.Valuation.T7MonomialJacobian` (#757) states MJ, and it proves Proposition 11.6.2 with the theorem of Temkin as a hypothesis (`Singularity.hasLocalUniformization_of_monomialJacobian`). The module `Singularity.Valuation.T7MonomialJacobianOne` (#851) proves $\mathrm{MJ}(1, k)$, Proposition 11.6.3, with no open Prop (`Singularity.monomialJacobianInDim_one`). It also proves Target T7 for $n = 1$ (`Singularity.localUniformizationPthRootStep_one`). #851 fixed the hypothesis of `Singularity.monomialJacobian_of_forall_ringKrullDim_eq_one` and of `Singularity.monomialJacobian_of_forall_exists_coordinate`: it now asks only for the fields $M$ with $[F : M] < \infty$. Lean proves $\mathrm{MJ}(n, k)$ for no $n \ge 2$.

Level 6, the known cells. This level is done for the cells 1, 2 and 3. Target T7 and T7$^{\mathrm{rc}}$ are proved in the cell 1 from the cited theorems, and in the cells 2 and 3 with no open Prop (#831, #844). The cell 2 uses Theorem 13.7.5 (`Singularity.localUniformizationCellAlgClosed_abhyankar_holds`, #728), a result of this project that no outside expert has read. The cell 3 uses Target T1 (`Singularity.T1Proof.localUniformizationDefectOneFinitelyGenerated_holds`) and Level 1. Local uniformization for $n \le 1$ is `Singularity.hasLocalUniformization_of_trdeg_le_one`. The cited theorems for $n = 2$ and $n = 3$ stay Props.

Level 7, the property M. This is Section 11.8. On main the property M and the step from M to local uniformization exist (`Singularity.HasPropertyM`, `Singularity.hasLocalUniformization_of_hasPropertyM`). The property M of Target T1 is the input of Theorem 11.7.5 and of Problem 2.8.19 in the cell 3. It is proved on main for each prime $p$ (`Singularity.T1PropertyM.propertyMDefectOneFinitelyGenerated_holds`, tamnd/singularity-lean#712, box A4 of the earlier milestone #509). The module `Singularity.Valuation.T7PropertyMStep` (#787) states the form M of Target T7 as the Prop `Singularity.PropertyMPthRootStep`. It proves this form for a finitely generated value group with no open Prop (`Singularity.T7PropertyMStep.propertyM_pthRootStep_finitelyGenerated`), and the case over a rational base with no open Prop (`Singularity.T7PropertyMStep.propertyM_pthRootStep_rationalBase`). Case R and the reduction to case D are proved from the Prop `Singularity.PropertyMRamifiedRadicalStep` (`Singularity.T7PropertyMStep.propertyM_pthRootStep_ramified`, `Singularity.T7PropertyMStep.propertyMPthRootStep_iff_defect`). Case D for a value group that is not finitely generated is open. The module `Singularity.Valuation.T7RamifiedStep` (#830) defines good rings (`Singularity.IsGoodRing`). It proves the chart of Lemma 3.50.10 with no open Prop (`Singularity.T7RamifiedStep.exists_isGoodRing_of_pow_eq`), and it derives `Singularity.PropertyMRamifiedRadicalStep` from `Singularity.GoodRingMonomialOfPropertyM`, `Singularity.GoodRingLeHenselization` and `Singularity.T3Assembly.RationalM` (`Singularity.T7RamifiedStep.propertyMRamifiedRadicalStep_of_rationalM`). The module `Singularity.Valuation.T7GoodRing` (#861) proves the first two with no hypothesis (`Singularity.T7GoodRing.goodRingMonomialOfPropertyM`, `Singularity.T7GoodRing.goodRingLeHenselization`). So `Singularity.T7GoodRing.propertyMRamifiedRadicalStep` needs only the open Prop `Singularity.T3Assembly.RationalM`. The end theorems do not use Level 7.

Level 8, the assembly. This level is done (#844). Its end theorems are described above. The parts of the plan that stay open are the parts of Level 1 on regular local rings, the normal form for a residue field $\kappa \ne k$ (Level 3), $\mathrm{MJ}(n, k)$ for $n \ge 2$ (Level 5), and the property M across the step of case D (Level 7). None of them is an input of the end theorems.

### The axioms

Lean checks each proof with a small program, the kernel. A proof may use axioms, that is, statements that Lean accepts with no proof. The command `#print axioms foo` lists each axiom that the proof of `foo` uses, directly or through the results that it cites. Mathlib uses three axioms.

1. `propext`: two propositions that imply each other are equal.
2. `Classical.choice`: from a proof that a type is not empty, one can choose an element of it. Lean proves the law of the excluded middle from this axiom, with the other two.
3. `Quot.sound`: two elements that are related give the same element of the quotient. Lean proves from it that two functions with the same values are equal.

These three axioms are the standard axioms. A proof that uses only them is a proof in ordinary mathematics with the axiom of choice. Any other axiom in the list is a warning. The most common one is `sorryAx`. Lean inserts it where a proof is missing and the author wrote `sorry`. An `axiom` declaration of the project would also show up in the list.

The project checks the axioms of every declaration on each pull request and on each push to main. The workflow `.github/workflows/build.yml` builds the library with `lake build`. Then it runs the script `scripts/Export.lean`. For each declaration in the namespace `Singularity`, this script writes its kind, its file, its line, its type, and its axioms, computed by the Lean function `collectAxioms` that `#print axioms` uses. A declaration whose axioms contain `sorryAx` gets the status "stated". The record is the file `records/lean.json`. Then the script `scripts/axioms.py` reads the record. It prints each declaration that uses an axiom outside the set {`propext`, `Classical.choice`, `Quot.sound`}, and it fails if there is one. A second workflow, `check.yml`, runs `scripts/scan.sh`. This script rejects the words `sorry` and `admit`, a new `axiom`, `native_decide`, `implemented_by` and `@[extern]` in the main tree. The same workflow checks the files of `Singularity/Statements/` against a list of hashes. A weekly workflow, `trust.yml`, checks the library again: it replays the proofs in the Lean kernel and checks them with two independent kernels.

A hypothesis Prop is a definition. Lean adds no axiom for it, so `#print axioms` does not list it. The list of axioms of a theorem that takes Target T7 as a hypothesis does not show Target T7. The hypothesis is visible only in the type of the theorem. This is the main point of the next part.

### Hypotheses as propositions

The project states each open step as a definition of type `Prop`, and it never states an open step as an axiom. For example, the module `Singularity.Valuation.RegularCenterTowers` proves this theorem.

```lean
theorem hasLocalUniformization_of_regularCenterInseparableStep (p n : ℕ) [hp : Fact p.Prime]
    {k : Type u} [Field k] [CharP k p] [PerfectField k]
    (htem : localUniformization_inseparable.{u})
    (hstep : RegularCenterInseparableStep.{u} p n k)
    {K : Type u} [Field K] [Algebra k K] (hK : IsFunctionField k K)
    (htr : Algebra.trdeg k K = n) (V : ValuationSubring K) [Algebra k V]
    [IsScalarTower k V K] :
    HasLocalUniformization k V
```

To read such a statement, follow these steps.

1. Find the conclusion. It is the type after the last colon: here `HasLocalUniformization k V`.
2. Find each hypothesis whose type is a Prop of the project. Here these are `htem`, the theorem of Temkin, and `hstep`, the step of degree $p$ with a regular center. Each of them is an argument of the theorem. So the theorem says: if the theorem of Temkin holds and the step holds, then each valuation of a function field of transcendence degree $n$ over $k$ has local uniformization.
3. Look up each Prop. Its definition is a statement. Find out whether the library proves it. A Prop that is the conclusion of a theorem with no open Prop among its hypotheses is proved. A Prop that only appears as a hypothesis is open in Lean. The file `formalization.yaml` records the status of each.
4. Translate the other hypotheses into the text. The brackets `[...]` are structure that Lean fills in, such as `[Field k]`. The arrows are hypotheses that a user must supply, such as `hK`.

This form has three reasons. First, a false axiom would let Lean prove every statement, and a careless axiom can be false. A Prop that is false does no harm: the theorems that assume it stay true, and they become empty. Second, Lean checks that the Prop is a well formed statement, and it checks every use of it. Third, a proof of the Prop can later be passed as the argument, and then the conclusion holds with no hypothesis. This is how Target T1 was assembled (Section 4.8).

The form has one danger. A Prop that misstates the mathematics can be false, or empty, or too weak, and Lean does not see this. A reader must check that the Prop says what the text says. Proposition 11.10.1 is this check for Target T7. Exercise 2 shows a value of a parameter for which the Lean statement is empty.

### A worked example

**Example 11.10.3 (part 1 of Theorem 11.3.6 in Lean).** We read the Lean proof of part 1 of Theorem 11.3.6 next to the text proof. The text proof is: "By Lemma 11.3.3, part 3, $\delta(a) = v(a - h^p) \notin p\Gamma$. If $w(\theta - h) \in \Gamma$, then $v(a - h^p) = p\,w(\theta - h) \in p\Gamma$ by Lemma 11.3.1, part 3. This is false. So $w(\theta - h) \in \Gamma_w \setminus \Gamma$, and $e(E'/E) > 1$. By Lemma 11.3.4, $e(E'/E) = p$."

Lean: `Singularity.valuation_sub_pow_ne_of_isLeast`, `Singularity.valuation_sub_algebraMap_ne_of_isLeast` and `Singularity.relIndex_valueGroup_eq_of_isLeast`

Status: proved in Lean on main. The text proof is in Section 11.3.

The first Lean result is the first sentence of the text proof. It lies in the module `Singularity.Valuation.Temkin.PthPowerApproximation`. The module fixes a field $K$, a valuation `v : Valuation K Γ₀` with values in an ordered group with zero, a prime $p$ (`[Fact p.Prime]`), and the characteristic `[CharP K p]`. In the text these are $E$, $v$ and $p$. The Lean module does not assume that $v$ has rank one.

```lean
theorem valuation_sub_pow_ne_of_isLeast
    (hres : ∀ u : K, v u ≤ 1 → ∃ r : K, v r ≤ 1 ∧ v (u - r ^ p) < 1)
    {f h : K} (hmax : ∀ h' : K, v (f - h ^ p) ≤ v (f - h' ^ p)) (hne : f ≠ h ^ p) (a : K) :
    v (f - h ^ p) ≠ v (a ^ p) := by
  intro hfa
  by_cases ha : a = 0
  · rw [ha, zero_pow (Fact.out : p.Prime).ne_zero, map_zero, Valuation.zero_iff,
      sub_eq_zero] at hfa
    exact hne hfa
  · obtain ⟨h', hh'⟩ := exists_valuation_sub_pow_lt v hres ha hfa
    exact (hmax h').not_gt hh'
```

The hypotheses, one by one.

- `hres`: for each $u \in \mathcal{O}_v$ there is $r \in \mathcal{O}_v$ with $v(u - r^p) > 0$ in the additive notation. So each residue is a $p$-th power. This is the hypothesis of the setting of Section 11.3 that the residue field $Ev$ is perfect.
- `f` and `h`: in the text, $f$ is $a$ and $h$ is $h$. The Lean name `a` is used below for another element.
- `hmax`: $v(f - h^p) \ge v(f - h'^p)$ for each $h'$ in the additive notation. So $h$ is a best approximation, and the step is in case R with $\delta(f) = v(f - h^p)$.
- `hne`: $f \ne h^p$. In the text this follows from $f \notin E^p$.
- `(a : K)`: any element of $K$.

The conclusion says $v(f - h^p) \ne p\,v(a)$ in the additive notation, for each $a \in K$. For $a \ne 0$ this says $\delta(f) \notin p\Gamma$. For $a = 0$ it says that $\delta(f)$ is finite.

The proof, line by line.

- `intro hfa`. The goal is an inequality, that is, an implication to `False`. We assume `hfa : v (f - h ^ p) = v (a ^ p)` and look for a contradiction.
- `by_cases ha : a = 0`. Two cases.
- If $a = 0$, the `rw` line rewrites `hfa` in five steps: $a^p = 0^p = 0$ (as $p \ne 0$), $v(0) = 0$, a value is $0$ only at $0$, and $f - h^p = 0$ means $f = h^p$. So `hfa` becomes $f = h^p$, and `exact hne hfa` gives the contradiction with `hne`. In the text this is the remark that $v(f - h^p)$ is finite (Lemma 11.3.1, part 3).
- If $a \ne 0$, then $v(f - h^p) = p\,v(a) \in p\Gamma$. The improvement lemma `Singularity.exists_valuation_sub_pow_lt` (Lemma 11.3.3, part 1) gives $h'$ with `hh' : v (f - h' ^ p) < v (f - h ^ p)`, that is, $v(f - h'^p) > v(f - h^p)$ in the additive notation. But `hmax h'` says $v(f - h^p) \le v(f - h'^p)$ in the Lean order. The two inequalities contradict each other (`not_gt`). In the text this is: "part 1 shows that $\delta(a) \notin p\Gamma$, because no $h'$ improves on $h$".

The second Lean result is the second and third sentences of the text proof. It lies in the same module, with a second valuation `w` on a field $L$ over $K$.

```lean
theorem valuation_sub_algebraMap_ne_of_isLeast
    (hres : ∀ u : K, v u ≤ 1 → ∃ r : K, v r ≤ 1 ∧ v (u - r ^ p) < 1)
    (hw : ∀ x : K, w (algebraMap K L x) = v x) {f h : K} {θ : L}
    (hθ : θ ^ p = algebraMap K L f)
    (hmax : ∀ h' : K, v (f - h ^ p) ≤ v (f - h' ^ p)) (hne : f ≠ h ^ p) (x : K) :
    w (θ - algebraMap K L h) ≠ v x := by
  intro hx
  apply valuation_sub_pow_ne_of_isLeast v hres hmax hne x
  rw [← valuation_sub_algebraMap_pow v w hw hθ, hx, map_pow]
```

The new hypotheses are `hw`, which says that $w$ extends $v$ (Lemma 11.3.1, part 2), and `hθ`, which says $\theta^p = f$. The conclusion says $w(\theta - h) \ne v(x)$ for each $x \in K$: the value $w(\theta - h)$ is not in $\Gamma$.

- `intro hx`. Assume $w(\theta - h) = v(x)$. This is "if $w(\theta - h) \in \Gamma$".
- `apply valuation_sub_pow_ne_of_isLeast v hres hmax hne x`. The first result with $a = x$ says $v(f - h^p) \ne v(x^p)$. So it is enough to prove $v(f - h^p) = v(x^p)$. This is "This is false".
- `rw [← valuation_sub_algebraMap_pow v w hw hθ, hx, map_pow]`. The result `Singularity.valuation_sub_algebraMap_pow` is Lemma 11.3.1, part 3: $w(\theta - h)^p = v(f - h^p)$ in the Lean notation, that is, $p\,w(\theta - h) = v(f - h^p)$. The rewriting turns the goal into $w(\theta - h)^p = v(x^p)$. Then `hx` turns it into $v(x)^p = v(x^p)$, and `map_pow` closes it. This is "$v(a - h^p) = p\,w(\theta - h) \in p\Gamma$ by Lemma 11.3.1, part 3".

The last sentence of the text proof is `Singularity.relIndex_valueGroup_eq_of_isLeast` in the module `Singularity.Valuation.Temkin.PthRootRamified`. It has the same hypotheses as the second result. Its conclusion is that the value group of $v$ has index $p$ in the value group of $w$ on the ring $K[\theta]$. The proof shows that the quotient group is cyclic, generated by the class of $w(\theta - h)$, and that this class has order $p$. Two points differ from the text. First, the Lean value group is the group of the values on the subalgebra $K[\theta]$. This ring is the field $K(\theta)$, but the module does not prove that the two value groups agree. Second, the Lean proof does not go through Lemma 11.3.4. It computes the index directly from a formula for the value of each element of $K[\theta]$.

### Remark on the state of the formal proof

**Remark 11.10.4 (the state of the formal proof).** On main, Lean proves Target T7 for $n = 1$ with no hypothesis (#851), for $n \le 3$ from the cited theorems for $n = 2$ and $n = 3$, and in the cells 2 and 3 for each $n$ with no open Prop (#831, #844). For $n \ge 4$, Lean proves local uniformization of each pair of $\mathcal{C}(n, k)$ from three inputs: the theorem of Temkin, which is cited, and T7$^{\mathrm{rc}}$ in the cells 4 and 5 (`Singularity.T7Proof.hasLocalUniformization_of_four_le`, #844). Lean proves T7 and T7$^{\mathrm{rc}}$ in the cell 4 from its proof of the kernel K2 (#1094). So `Singularity.T3KernelTwo.hasLocalUniformization_of_cellFive` proves local uniformization of each pair of $\mathcal{C}(n, k)$ for $n \ge 4$ from two inputs: the theorem of Temkin and T7$^{\mathrm{rc}}$ in the cell 5, which is open. On paper Target T7 holds for $n \le 3$ (Section 11.7). The Lean library also proves the case split (Proposition 11.10.2), Theorem 11.3.6 and Lemma 11.3.7 (Level 2, #748), the class and its closure (Level 1, #783 and #827), the tower in the class (Level 5, #838), $\mathrm{MJ}(1, k)$ (Level 5, #851), Target T1, and the property M of Target T1 (#712). It proves the toric step and the monomial step for each prime $p$, with no hypothesis (Level 4, #739). It proves the normal form of Section 11.4 for the localizations of $k[x]$ (Level 3, #708 and #741), and for a regular local ring that is essentially of finite type over a perfect field $k$, with residue field $k$ (Level 3, #813). It proves the step from a monomial log Jacobian ideal (Level 4, #755). It proves the form M of Target T7 for a finitely generated value group with no open Prop, and case R of the form M from the open Prop `Singularity.T3Assembly.RationalM` (Level 7, #787, #830 and #861). The Lean proof in the cell 2 rests on Theorem 13.7.5, and the Lean proof in the cell 3 rests on Target T1. Both are results of this project that no outside expert has read. Lean checks these proofs, but it does not check that the Lean statements say what the text says. In the cell 5 Target T7 stays open in Lean for $n = 4$, because there it is as hard as local uniformization in dimension 4 for these valuations, and that is open. In the cell 4 it is as hard as K2 (Theorem 11.9.3, part 1). Lean proves K2, and on paper K2 stays open (Section 2.7).

This statement is not in Lean.

### Exercises

1. Find the Lean names of Lemma 11.3.1, part 1, and of the uniqueness in Lemma 11.3.1, part 2. Explain which hypothesis of the proof of Proposition 11.10.1 each one replaces. Hint: use the table. The degree is used to build $\varphi$, and the uniqueness gives $\varphi(W) = \mathcal{O}_w$.
2. Show that `Singularity.LocalUniformizationPthRootStep 0 n` holds for each $n$, and that `Singularity.LocalUniformizationPthRootStep p 0` holds for each $p$. Hint: for $p = 0$, item 8 says $1 \ne a$, and item 10 says $1 = a$. For $n = 0$, the field $K$ is algebraic over the algebraically closed field $k$, so $K = k$ and $V = K$ has Krull dimension $0$.
3. Explain where the proof of Proposition 11.10.1 uses the instance `IsScalarTower k K L` of item 9. Hint: the map $\varphi$ is the identity on $K$. It must be a map over $k$ to carry the affine models of $L/k$ to the affine models of $K'/k$. Without the instance, the map $k \to L$ need not be the map $k \to K \to L$.
4. Write the hypothesis `hres` of Example 11.10.3 in the additive notation, and prove that it holds if and only if the residue field $Ev$ is perfect. Hint: $\bar{u} = \bar{r}^p$ in $Ev$ if and only if $\nu(u - r^p) > 0$. A field of characteristic $p$ is perfect if and only if each element is a $p$-th power.
5. The theorem `Singularity.localUniformizationPthRootStep_iff_cases` is an equivalence between two Props. Explain why `#print axioms` for it cannot list `Singularity.LocalUniformizationPthRootStep`, and why its proof uses the excluded middle. Which of the three standard axioms gives the excluded middle? Hint: a Prop is a definition. The tactic `by_cases` splits on a proposition that need not be decidable.

### What this section does not prove

- It does not prove Target T7 in any case. It reads the Lean statement, its case split and the Lean assembly.
- It does not prove that the Lean statements of the cells or of MJ match the text. On main MJ is stated (#757), and Target T7 and T7$^{\mathrm{rc}}$ are stated in each of the five cells (#831, #844). Proposition 11.10.1 checks only the statement of Target T7.
- It does not run `#print axioms`. It describes how the project checks the axioms.
- It does not check the Lean proofs. The names were read from main, and the proofs were not built for this section.

### Status

- Proposition 11.10.1 is proved in this handbook. It is not in Lean.
- Proposition 11.10.2 is proved in Lean on main. It proves no case of Target T7.
- Example 11.10.3 reads Lean proofs that are on main. Part 1 of Theorem 11.3.6 is proved in Lean, with the value group on the subalgebra $K[\theta]$. The form for the field $K(\theta)$, with $e = p$ and $f = 1$, is `Singularity.ramificationIndex_adjoin_eq_of_hasBestPthPowerApproximation` (#748).
- Remark 11.10.4 reports the state of the formal proof at the commit e033d21. Lean proves Target T7 for $n = 1$, for $n \le 3$ from the cited theorems, and in the cells 2 and 3. For $n \ge 4$ Target T7 is open. Lean proves the cell 4 (#1094), and the end theorem `Singularity.T3KernelTwo.hasLocalUniformization_of_cellFive` takes T7$^{\mathrm{rc}}$ in the cell 5 as its only open input.
- Each Lean name of this section was checked against the declarations on main at the commit 749fba0. The names in the rows of Section 11.12 and of the statements 11.8.9 and 11.9.4 were checked again at the commit 7f209ca. The names in the rows of 11.5.7 to 11.5.9 and of Level 4 were checked again at the commit 618bd3b. The names in the rows of 11.3.1 to 11.4.10 and of Levels 2 and 3 were checked again at the commit 00092a0. All the names of this section were checked again at the commit b903892 and at the commit 7d5a43c, with the names of tamnd/singularity-lean#755, #757, #783, #787 and #813. All the names of this section were checked again at the commit e033d21, with the names of tamnd/singularity-lean#827, #830, #831, #838, #844 and #851. The names in the row of 11.18.1 to 11.18.11 were checked at the commit c364a62, and again at the commit e78bedd. The names in the row of 11.19.1 to 11.19.15 were checked at the commit f3869c9a, and again at the commit 90c9375. The names in the row of 11.20.1 to 11.20.11 were checked at the commit 43e960b3, and again at the commit 3e9c98d. The Lean proofs were not built for this section, and `#print axioms` was not run. The last build of main that the workflow `build.yml` completed, at the commit 4f611fe, passed the check of the axioms. The builds of the later commits were cancelled or are still running.

### Notes and references

- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65 to 119, arXiv 0804.1554. Used: the theorem of Temkin, the Prop `Singularity.localUniformization_inseparable`, in the Lean assembly of Target T7 and in the reading of a hypothesis Prop.
- [Mathlib] The Mathlib Community, Mathlib, the library of mathematics in Lean 4 (2026). Used: the definitions `ValuationSubring`, `Valuation`, `IsAlgClosed`, `CharP`, `Algebra.trdeg`, `Algebra.adjoin`, `ringKrullDim` and `IsScalarTower` in the reading of the Lean statement, and the three standard axioms of Lean.
- The Lean statements are in tamnd/singularity-lean, the milestone issue is tamnd/singularity-lean#685, and the handbook issue is tamnd/singularity-handbook#735.
