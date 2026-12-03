---
title: Nodes and a plan
nodes: [SG0000001K, SG0000004W, SG0000001M, SG0000001N, SG0000001G, SG00000002, SG0000000V, SG00000004, SG0000004K, SG0000004G, SG0000004H, SG0000004J]
sources: [dJ96, DM69, Knu83, ILO14, Tem17]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Nodes and a plan

A proof on paper and a proof in Lean have different costs. On paper, Chapter 2 cites the blowup of a scheme, the moduli of stable curves and the flattening theorem in one line each. In Lean, each of these is a large piece of theory, and Mathlib has only some of it. So the Lean work needs a plan: an order of steps in which each step uses only the steps before it, and an honest record of what each step proves. This section gives that plan. A reader who wants to formalize a part of the volume can use it to find the first result that is not in Lean yet.

### The nodes of the map

The theorems of this volume are on route R6 of the map, the route through alterations. The table lists the nodes and their state in the Lean library.

| Node | Content | Section | Lean |
| --- | --- | --- | --- |
| SG0000001K | de Jong, regular alterations | Theorem 1.2.1 | `Singularity.deJongAlteration`, a statement with no proof |
| SG0000004W | alterations | Definition 1.1.1 | `Singularity.IsAlteration` |
| SG0000001M | Gabber, degree prime to $\ell$ | Corollary 3.2.5 | `Singularity.exists_regular_alteration_coprime`, planned, no statement yet |
| SG0000001N | Temkin, degree a power of $p$ | Corollary 3.3.3 | `Singularity.exists_regular_p_alteration`, planned, no statement yet |
| SG0000001G | inseparable local uniformization | Section 3.3 | `Singularity.localUniformization_inseparable`, statement only |
| SG00000002 | regular schemes | Theorem 1.2.1 | `Singularity.IsRegularScheme` |
| SG0000000V | divisors with simple normal crossings | Definition 1.1.10 | `Singularity.IsSncDivisor` |
| SG00000004 | resolutions | Proposition 1.3.4 | `Singularity.IsResolution` |
| SG0000004K | de Jong, regular model of a semistable curve | Theorem 2.1.8 | none yet |
| SG0000004G | Deligne-Mumford, Knudsen, moduli of stable pointed curves | Theorem 2.2.2 | none yet |
| SG0000004H | the level-$\ell$ moduli | Hypothesis 2.2.4 | none yet |
| SG0000004J | extension after an alteration | Hypothesis 2.2.5 | `Singularity.StableCurveModuli`, a named hypothesis (Hypothesis 2.2.11) |

The node SG0000001K uses SG00000002, SG0000000V and SG0000004J, and its note records Q-08. The nodes SG0000001M and SG0000001N use SG0000001K, and SG0000001N also uses SG0000001G. The node SG0000004J uses SG0000004H, and SG0000004H uses SG0000004G. The stable reduction theorem is part of the properness in SG0000004G, and the map has no separate node for it. The map has no node for the definition of a semistable curve in Section 2.1.

### The named hypothesis

Q-08 asks for a first form of the theorem of de Jong that takes the moduli of stable curves as a hypothesis. Chapter 2 gives two candidates.

1. Hypothesis 2.2.4 states the existence and the projectivity of the fine moduli scheme of stable $n$-pointed curves with level-$\ell$ structure. This is the input that [dJ96, 2.24] takes from [DM69] and [Knu83, Theorem 2.7]. A Lean form would need the definitions of a stable curve, of a level structure, and of the functor that the moduli scheme represents.
2. Hypothesis 2.2.5 states only the consequence that the proof uses: a smooth proper pointed curve over a dense open subset extends, after a projective generically étale alteration of the base, to a stable pointed curve over the whole base. Proposition 2.2.6 deduces it from Hypothesis 2.2.4.

We propose Hypothesis 2.2.5 as the named hypothesis of the first Lean statement. It needs the definitions of a family of semistable and of stable pointed curves, but no moduli functor, no level structure and no representability. It is also the exact point where Chapter 2 uses the moduli, in Step 6 of Section 2.3. The statement with Hypothesis 2.2.4 can come later, together with a Lean proof of Proposition 2.2.6. A formalization of [DM69] itself is a large separate project.

The proposed Lean statement has the form "Hypothesis 2.2.5 implies Theorem 1.2.1". Its conclusion uses `Singularity.IsRegularScheme` and `Singularity.IsSncDivisor`, which are in the library. It also uses the definition of an alteration of an integral scheme, Definition 1.1.1, which is `Singularity.IsAlteration` in the library. The library states Theorem 1.2.1 with no hypothesis as `Singularity.deJongAlteration`, with "proper" in place of "projective" and with no generically étale part, and it does not prove it. The library does not state Hypothesis 2.2.5 yet, because Mathlib has no semistable curves and no projective morphisms. The name of the hypothesis is not fixed.

### The steps of the Lean work

The project does the Lean work in the steps below, in this order. A step starts only when the steps before it are done. The names are those of the milestone S8 of the project. For each step we give the result of the handbook that it proves, the Lean declarations that exist, and the state: proved, open, or a named hypothesis. "Open" means that the step has no Lean proof yet. It does not mean that the mathematics is open: all the results of Chapter 2 have proofs on paper.

The first group of steps, B1, is done. It proves the blowup of a node in an algebraic form. The theorem of de Jong is stated as `Singularity.deJongAlteration`, with alterations `Singularity.IsAlteration`. The charts of Proposition 2.4.3 are `Singularity.Algebra.nodeBlowupChartUEquiv`, `Singularity.Algebra.nodeBlowupChartTEquiv`, `Singularity.Algebra.nodeBlowupChartVEquiv` and `Singularity.Algebra.nodeBlowupChartT₂Equiv`. The monomial part lemma of Volume 2, Lemma 3.3.7, for several components at once is `Singularity.familyMonoPart_mul_familyNonmonoPart`, with the uniqueness `Singularity.eq_familyNonmonoPart_of_mul`. The four charts cover the blowup by `Singularity.Algebra.nodeBlowup_exists_reesGen_notMem`. The degree 0 part of the Rees algebra localized at $x t$ is the chart $P[I/x]$ by `Singularity.Algebra.reesAwayEquivIdealChart`, and for the four charts of the node by `Singularity.Algebra.nodeBlowupAwayEquiv`. All of these are proved.

**Step B2.1. The blowup of the node ideal as a scheme.** The Lean files write the ring of Proposition 2.4.3 as $P = R[u, v, t_1, t_2]/(uv - t_1 t_2 c)$ over a commutative ring $R$ with $c \in R$. For $R = k[t_3, \dots, t_m]$ and $c = t_3 \cdots t_\mu$ this is the ring $P$ of Proposition 2.4.3. Let $I = (u, v, t_1, t_2)$. The step proves that the blowup of $\operatorname{Spec} P$ along $I$ is $\operatorname{Proj}$ of the Rees algebra, and that its four charts $D_+(x t)$ for $x = u, v, t_1, t_2$ are $\operatorname{Spec} P[I/x]$ as schemes. The general form for an affine base is proved: `Singularity.Algebra.blowupScheme` is $\operatorname{Proj}$ of the grading `Singularity.Algebra.reesGrade`, `Singularity.Algebra.blowupSchemeChartIso` gives $D_+(x t) \cong \operatorname{Spec} A[I/x]$ for each $x \in I$, and `Singularity.Algebra.iSup_blowupSchemeChartOpen_eq_top` and `Singularity.Algebra.blowupSchemeChartCover` say that the charts of a set of generators cover the blowup (Volume 4, Lemma 1.1.3, parts 1 and 2). The inverse image of $I$ is locally principal by `Singularity.Algebra.exists_exceptionalIdealSheaf_comap_eq_span`. The form for the node joins these results to the charts of step B1 (tamnd/singularity-lean#658, file `Singularity/Alteration/NodeBlowup/Scheme.lean`). `Singularity.Algebra.nodeBlowupScheme` is the blowup of $\operatorname{Spec} P$ along $I$, and `Singularity.Algebra.nodeBlowupScheme_eq_proj` says that it is $\operatorname{Proj}$ of `Singularity.Algebra.reesGrade` $I$. `Singularity.Algebra.nodeBlowupSchemeToSpec` is its map to $\operatorname{Spec} P$. `Singularity.Algebra.nodeBlowupSchemeChartIso` gives $D_+(x t) \cong \operatorname{Spec} P[I/x]$, with the ring charts of step B1 identified with $P[I/x]$ by `Singularity.Algebra.nodeBlowupChartRingEquiv`, and `Singularity.Algebra.blowupSchemeChartIso_nodeBlowup` says that this isomorphism comes from the ring isomorphism `Singularity.Algebra.nodeBlowupAwayEquiv` of step B1.5. The charts are the open immersions `Singularity.Algebra.nodeBlowupSchemeChartι` with image $D_+(x t)$ (`Singularity.Algebra.opensRange_nodeBlowupSchemeChartι`), and they cover the blowup (`Singularity.Algebra.iSup_nodeBlowupSchemeChartOpen_eq_top`, `Singularity.Algebra.nodeBlowupSchemeChartCover`). `Singularity.Algebra.nodeBlowupSchemeChartUIso`, `Singularity.Algebra.nodeBlowupSchemeChartVIso`, `Singularity.Algebra.nodeBlowupSchemeChartTIso` and `Singularity.Algebra.nodeBlowupSchemeChartT₂Iso` give parts 1 and 2 of Proposition 2.4.3 as isomorphisms of schemes. State: proved.

**Step B2.2. Proposition 2.4.3 on schemes.** The step asks that the blowup of a node of a family of curves is again a semistable family. Over the old base this is not correct: the blowup $X'$ of $\operatorname{Spec} P$ along $I$ is not flat over $\operatorname{Spec} R[t_1, t_2]$, because in the chart $u$ the fibre over $t_1 = t_2 = 0$ contains the plane $u = 0$ (Section 2.4, the blowup over the base). So the step proves the local form of de Jong [dJ96, 4.26], in the file `Singularity/Alteration/NodeBlowup/Family.lean` (tamnd/singularity-lean#704). The node $B[x, y]/(xy - h)$ of a family over a ring $B$ is `Singularity.Algebra.NodeFamilyRing`, and it is free and flat over $B$ by `Singularity.Algebra.nodeFamilyRing_free` and `Singularity.Algebra.nodeFamilyRing_flat`, through `Singularity.Algebra.nodeFamilyAdjoinRootEquiv`. The charts $t_1$ and $t_2$ are the node of a family over the new base $R[t_1, t_2']$ with $h = t_2' c$ by `Singularity.Algebra.nodeBlowupQFamilyEquiv`, so they have one factor less in the equation, and they are flat over the new base by `Singularity.Algebra.nodeBlowupQBaseHom_flat`, `Singularity.Algebra.nodeBlowupSchemeChartT_flat` and `Singularity.Algebra.nodeBlowupSchemeChartT₂_flat`. The charts $u$ and $v$ are smooth over $\operatorname{Spec} R$ by `Singularity.Algebra.nodeBlowupSchemeChartU_smooth` and `Singularity.Algebra.nodeBlowupSchemeChartV_smooth`. The blowup is flat over $\operatorname{Spec} R$ by `Singularity.Algebra.nodeBlowupSchemeToBase_flat`. In each chart the exceptional locus is cut out by one equation (`Singularity.Algebra.nodeBlowupUBackHom_map_center` and the three other theorems `_map_center`), and the inverse image of $Z$ is given as a closed set (`Singularity.Algebra.nodeBlowupUBackHom_map_Z` and the three other theorems `_map_Z`). State: the local form is proved. A semistable family of curves over a base scheme (Definition 2.1.1) is not defined in Mathlib, so the form of the step as a family of curves stays open. The gluing of the new bases of the charts $t_1$ and $t_2$, the regrouping $c = t_3 \cdots t_\mu$ and the singular locus of the chart $t_1$ for $\mu \ge 3$ are not in Lean.

**Step B3.1. The moduli of stable curves as a named hypothesis.** The step writes a Lean structure that holds the properties of the moduli that Section 2.2 uses, as Q-08 asks. Our proposal is the hypothesis above, in the form of Hypothesis 2.2.5. State: a named hypothesis, written as the structure `Singularity.StableCurveModuli` in the file `Singularity/Alteration/Moduli/StableCurves.lean`. Section 2.2 gives it as Hypothesis 2.2.11 and explains each field. The step does not prove the theorem of Deligne-Mumford and Knudsen. When it is done, the Lean statements that use it take it as a hypothesis, and their state is proved-mod, not proved.

**Step B3.2. The curve case of Section 2.1.** The step proves the results of Section 2.1 on semistable curves, with Theorem 2.1.8 (node SG0000004K) as the goal. The local parts are proved. `Singularity.Algebra.isRegularLocalRing_quotient_span_singleton_iff` and `Singularity.Algebra.isRegularLocalRing_quotient_X_mul_X_sub_C_iff` give Lemma 2.1.3, with the regularity of $A[[u, v]]$ as a hypothesis. `Singularity.Algebra.isRegularLocalRing_quotient_X_mul_X_sub_C_monomial_iff` gives Corollary 2.1.4 with the same hypothesis. `Singularity.Algebra.nodeChartEquiv` and `Singularity.Algebra.nodeChartTwoEquiv` give the two charts of Proposition 2.1.5 as quotient rings. State: open. Definition 2.1.1, Proposition 2.1.2 and Theorem 2.1.8 are not in Lean.

**Step B3.3. The induction step of Section 2.3.** The step proves the induction on the dimension from steps B3.1 and B3.2. Some parts are proved. `Singularity.DeJongSolution.of_isAlteration`, `Singularity.IsAlteration.isClosed_preimage` and `Singularity.IsAlteration.preimage_ne_univ` give Lemma 2.3.1 without the generically étale part. `Singularity.exists_eq_biUnion_of_subset_iUnion` and `Singularity.isSncAt_span_prod_of_subset` give the topological core and the local core of Lemma 2.3.2. `Singularity.isReduced_tensorProduct_of_isSeparable` and `Singularity.isSeparable_of_tensorProduct_equiv` give the algebra of the generic fibre in Lemma 2.3.5. State: open. Lemmas 2.3.3 and 2.3.4 need projective space, linear projections and a Bertini argument, and Mathlib has none of them.

**Step B3.4. The theorem of de Jong.** The step proves Theorem 1.2.1 from steps B3.1 to B3.3, with the end of the proof in Section 2.4. The goal is the statement "the hypothesis of step B3.1 implies `Singularity.deJongAlteration`". Some parts are proved. `Singularity.not_three_disjoint_of_card_le_two` gives the counting step of Lemma 2.4.1. `Singularity.algebraMap_bijective_of_isIntegral_of_birational` gives the commutative algebra of the last step of Proposition 2.4.2. `Singularity.nodeBlowupQOneEquiv` gives the case $\mu = 2$ of Proposition 2.4.4. State: open. The statement `Singularity.deJongAlteration` has no proof, and no Lean statement takes the moduli as a hypothesis yet.

**Step B4.1. The count of the library.** The step counts the proved nodes of tiers T1 to T7 of the map, and it lists the nodes that are not proved. It needs no new Lean proof. The result is in the next subsection.

**Step B4.2. The library to 90 percent.** The step proves nodes of tiers T1 to T7 until 90 percent of them are proved. The project adds one item to the milestone for each group of nodes before it starts the group. State: open.

### The count of the library

At the map release v0.4.96, the tiers T1 to T7 have 369 nodes, and 106 of them are proved in Lean, that is 28.7 percent. By tier, T1 has 59 proved nodes of 77, T2 has 39 of 208, T3 has 0 of 14, T4 has 4 of 22, T5 has 2 of 11, T6 has 2 of 29, and T7 has 0 of 8. A node counts as proved when the tool `sing status` of the project gives it the status proved: its Lean proof is in the record of the Lean build, it uses only the three standard axioms, it takes no named hypothesis, and each node that it uses is proved or defined. The goal of 90 percent is 333 proved nodes, so 227 more nodes need a Lean proof.

### The pieces that the proof needs

The proof of Chapter 2 uses the following results. For each we give the state of the library.

1. Blowups of ideals and their charts (Volume 4, Chapter 1). The library has the algebraic charts, for example `Singularity.Algebra.blowupChart`, and the blowup of an affine scheme $\operatorname{Spec} A$ along an ideal as $\operatorname{Proj}$ of the Rees algebra, `Singularity.Algebra.blowupScheme`, with its charts. It has no global blowup of a scheme along an ideal sheaf with its universal property.
2. Normalization in a finite extension of the function field, and its finiteness (Volume 1, Theorem 2.4.7). The library has the normalization of a curve, `Singularity.Curves.normalizationHom`, with `Singularity.Curves.isFinite_normalizationHom`. It has no normalization of a variety of higher dimension in an extension field.
3. The lemma of Chow, the theorem of flattening of Raynaud-Gruson [dJ96, 2.19], and the generic projections of Lemma 2.3.3. None of them is in the library.
4. Semistable and stable curves, and the local structure of Proposition 2.1.2 [dJ96, 2.23]. Not in the library.
5. The local computations: Lemma 2.1.3, Proposition 2.1.5 and Proposition 2.4.3. These are statements on explicit rings. Steps B1 and B3.2 above give their Lean forms in algebraic form.
6. The criterion for strict normal crossings, Lemma 1.1.11. The library has `Singularity.Algebra.exists_span_union_iff_isRegularLocalRing_quotient`, and `Singularity.isSncAt_of_isRegularLocalRing_quotient` for one component: a prime $P$ of a regular local ring $R$ with $R/P$ regular of dimension $\dim R - 1$ gives a divisor with simple normal crossings at $P$.

For Chapter 3, the field theory of Proposition 3.1.1 rests on `Singularity.Algebra.isPurelyInseparable_fixedField_top` (Volume 1, Lemma 2.4.5). Lemma 3.2.2 is finite group theory and Galois theory, and Mathlib has the Sylow theorems and the Galois correspondence. The theorems of Gabber and Temkin need the modification theorem of Gabber and log geometry [ILO14], and the tame distillation of [Tem17]. We see no short path to them in Lean.

### Summary

The first Lean goal for this volume is the statement "the hypothesis of step B3.1 implies the theorem of de Jong". The local computations of Sections 2.1 and 2.4 are proved as lemmas, and the blowup of an affine scheme is in Lean as a scheme. The global inputs (semistable curves, projective morphisms, normalization, Chow, flattening, projections) are general library work that other volumes also need. The refinements of Chapter 3 are far from the library.

### Exercises

1. Take the order of the steps above. Explain why step B3.3 cannot start before step B3.1. Hint: find the step of Section 2.3 that uses Hypothesis 2.2.5.
2. Step B3.1 takes Hypothesis 2.2.5 and not Hypothesis 2.2.4. List the definitions that each of the two needs in Lean, and say which list is shorter. Hint: compare with Proposition 2.2.6 and its proof.
