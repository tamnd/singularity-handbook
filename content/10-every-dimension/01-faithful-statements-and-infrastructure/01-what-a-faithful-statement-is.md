---
title: "What a faithful statement is"
nodes: [SG00000004, SG0000000A, SG0000000B, SG00000006]
sources: [Mathlib, EGA4, Har, Hir64, KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## What a faithful statement is

A proof in Lean of a statement is worth as much as the statement. If the Lean statement says less than the handbook statement, a Lean proof proves less than the handbook claims. If it says more, it can be false, and then no proof will come. This section makes the word "faithful" precise, gives the checklist that the project uses, and shows the two kinds of checks: the fidelity lemmas, which test a definition on known cases, and the non-vacuity checks, which test the hypotheses of a reduction theorem. Section 1.3 applies the checklist to `Singularity.ResolutionInDim`.

### The dictionary

A Lean statement uses the objects of Mathlib [Mathlib] and of the project. A handbook statement uses the objects of the literature. To compare the two we need a dictionary. These are the entries that the statements of this volume use.

1. A field $k$ with `[Field k] [CharP k p]` is a field of characteristic $p$, for $p$ a prime. For $p = 0$ it is a field of characteristic 0.
2. A term `X : Scheme.{u}` is a scheme. A morphism `f : X ⟶ Spec (.of k)` makes $X$ a scheme over $k$.
3. `IsRegularLocalRing R` is the class of Mathlib: $R$ is a noetherian local ring, and its maximal ideal has $\dim R$ generators.
4. `IsReduced`, `LocallyOfFiniteType`, `QuasiCompact`, `IsSeparated` and `IsProper` are the properties of [EGA4] and [Har] with the same names.
5. `topologicalKrullDim X` is the supremum of the lengths of chains of irreducible closed subsets of the space of $X$, in $\mathbb{N} \cup \{\pm\infty\}$ (written `WithBot ℕ∞`). The empty space has dimension $-\infty$.
6. For an open set $U$ of $X$ and $\pi \colon Y \to X$, the morphism `π ∣_ U` is the restriction $\pi^{-1}(U) \to U$.
7. A function field `IsFunctionField k K` is a finitely generated field extension $K$ of $k$. `Algebra.trdeg k K` is the transcendence degree.
8. A `ValuationSubring K` is a valuation ring of $K$. The instance `[Algebra k V]` with `IsScalarTower k V K` says that $V$ contains $k$.

Each entry is a definition of Mathlib or of the files `Singularity/Statements/`. We take the Mathlib definitions as correct. This is the only trust in Mathlib that the volume needs beyond the kernel.

**Definition 1.1.1 (faithful statement).** Let $S$ be a statement of the handbook and let $P$ be a Lean proposition. $P$ is *faithful* to $S$ if, after the translation of the dictionary, $P$ and $S$ are equivalent by a written argument that uses only the definitions and standard facts with exact references. The argument is part of the handbook, next to the statement $S$.

Status: a definition.

Faithfulness is a claim on paper. Lean cannot check it, because $S$ is not a Lean object. What Lean can check is a set of consequences of faithfulness: that $P$ holds in the known cases, that $P$ rejects the known non-examples, and that the hypotheses of a reduction are no stronger than its conclusion.

### The checklist

The project uses one checklist for each statement of the statement layer. A reviewer answers each item, and the answers go into a review record in the folder `reviews/` of the Lean repository (Section 13.5). The items are these.

1. Ground field. Which fields are allowed? Is perfectness assumed? Is the characteristic fixed by `CharP`?
2. Objects. Are the schemes, rings and maps the ones of the handbook? Is a variety reduced, separated and of finite type?
3. Dimension. Which notion of dimension is used, and is the bound "at most $n$" or "equal to $n$"?
4. Quantifier order. Does each "there exists" come after the data that it may depend on, and not before?
5. Universes. In which universe do the fields and schemes live?
6. Existence or data. Does the statement assert that an object exists (a `Prop`), or does it give the object as data?
7. Degenerate cases. What happens for the empty scheme, for dimension 0, for $p$ not prime, and for $n = 0$?

A statement that fails one item can be too weak, so that it is trivial, or too strong, so that it is false. Both happen with small changes, as the examples show.

### Fidelity lemmas

A fidelity lemma tests a definition on a case where the answer is known. A *positive* lemma proves that a known example satisfies the definition. This shows that the definition is not too strong. A *negative* lemma proves that a known non-example fails the definition. This shows that the definition is not too weak.

**Proposition 1.1.2 (a regular scheme resolves itself).** Let $X$ be a regular scheme. Then the identity $X \to X$ is a resolution in the sense of `Singularity.IsResolution`.

Node: SG0000000A · Lean: `Singularity.Fidelity.isResolution_id`

Status: proved in Lean, in Release 0.10.32 of tamnd/singularity-lean.

*Proof.* The scheme $X$ is regular. The identity is proper. The regular locus is all of $X$, which is open, and the identity is an isomorphism over it. The preimage of the regular locus is $X$, which is dense in $X$. $\square$

**Proposition 1.1.3 (two copies are not a resolution).** Let $X$ be a scheme and let $x \in \operatorname{Reg}(X)$. Then the codiagonal $X \sqcup X \to X$ is not a resolution of $X$.

Node: SG0000000B · Lean: `Singularity.Fidelity.not_isResolution_codiag`

Status: proved in Lean, in Release 0.10.32 of tamnd/singularity-lean.

*Proof.* Let $U$ be an open set with $x \in U$. If the codiagonal were an isomorphism over $U$, it would be injective on the preimage of $U$. The two copies of $x$ lie in this preimage and have the same image, and they are different points. $\square$

If $X$ is regular, the codiagonal is proper, its source is regular, and the preimage of $\operatorname{Reg}(X) = X$ is everything. So the condition "isomorphism over the regular locus" is the only condition of `IsResolution` that the codiagonal fails. The Lean form of this remark is `Singularity.Fidelity.not_isResolution_codiag_of_isRegularScheme`. Without that condition, each finite étale cover of a regular variety would count as a resolution, and so would the alterations of de Jong.

Proposition 1.1.2 tests the definition of a resolution. Three theorems test the definition of `ResolutionInDim` itself, because they prove it in cases where the answer is known.

**Proposition 1.1.4 (the proved instances of $\mathrm{Res}$ in Lean).**

1. For each $p$, $\mathrm{Res}(p, 0)$ holds.
2. For each $p$, $\mathrm{Res}(p, 1)$ holds.
3. For each $n$, resolution holds for the varieties of dimension at most $n$ over the fields of characteristic 0.

Status: proved in Lean, in Release 0.10.32 of tamnd/singularity-lean. Part 3 uses Main Theorem I of resolutionorg/hironaka, the Lean form of [Hir64], at the commit that the package pins.

Lean: part 1 is `Singularity.resolutionInDim_dim_zero`, part 2 is `Singularity.Curves.resolutionInDim_one`, and part 3 is `Singularity.resolutionInDim_charZero` in the separate package `SingularityBase` (folder `base/`).

*Proof.* Part 1. A reduced scheme of dimension at most 0 has local rings that are reduced of dimension 0, so they are fields, and a field is a regular local ring. So $X$ is regular, and Proposition 1.1.2 applies. Part 2. Resolve each irreducible component by its normalization, which is regular in dimension 1, and take the disjoint union. A regular point of $X$ lies on one component only, because a regular local ring is a domain. Part 3. For an integral variety, Main Theorem I gives an ideal sheaf whose support is the singular locus and whose blowup is regular. The blowup is proper, it is an isomorphism off its centre, and the complement of the exceptional divisor is dense. The reduction to integral varieties is the same as in part 2. $\square$

Part 3 is the strongest positive check. It proves the Lean statement in every dimension in characteristic 0. A wrong notion of dimension, of regularity or of properness would make part 3 false or would make the proof break.

### Non-vacuity

A reduction theorem has the form $H \Rightarrow C$. It proves nothing if $H$ is false. It proves less than it seems if $H$ is stronger than the intended open statement. The check is a converse.

**Definition 1.1.5 (non-vacuous reduction).** A reduction $H \Rightarrow C$ is *non-vacuous* if also $C \Rightarrow H$, so that $H$ and $C$ are equivalent. It is *non-vacuous given* a set $A$ of statements if $A \wedge C \Rightarrow H$.

Status: a definition.

**Example 1.1.6 (a vacuous reduction).** Let $H$ say: each variety over each field of characteristic $p$ is regular. Then $H \Rightarrow \mathrm{Res}(p, n)$ for each $n$, by Proposition 1.1.2. But $H$ is false: the cusp $y^2 = x^3$ is not regular at the origin. A structure with a field of this kind proves its conclusion with no content. In a large structure the false field can be hard to see. For example, a field "each valuation of the class $\mathcal{C}$ has local uniformization" is false if $\mathcal{C}$ contains a valuation that is not centred on any model. The converse is the systematic test against such errors.

**Proposition 1.1.7 (the hypotheses of Theorem 0.3.2 are as strong as G0).** Assume the bridge B3 of G1.3: for each prime $p$ and each $m$, $\mathrm{Res}(p, m)$ implies $\mathrm{LU}(p, m)$. Then G0 implies G4, G7 and G8. So the reduction $\mathrm{G4} \wedge \mathrm{G7} \wedge \mathrm{G8} \Rightarrow \mathrm{G0}$ of Theorem 0.3.2 is non-vacuous given B3.

Status: proved here, given B3. B3 is proved on paper for $m = 4$ (Volume 9, Proposition 14.2.4), and for general $m$ it has the status provable. G0 implies G8 with no hypothesis. None of this is in Lean.

Lean: no Lean form on main.

*Proof.* Assume G0 and fix a prime $p$. G8 asks, for each $n$, that $\mathrm{LU}(p, m)$ for $m \le n$ implies $\mathrm{Res}(p, n)$. The conclusion holds by G0, so the implication holds. By B3, G0 gives $\mathrm{LU}(p, m)$ for each $m$, over each field of characteristic $p$. An algebraically closed field is such a field, so $\mathrm{LU}^{\mathrm{ac}}(p, m)$ holds, and this is G4. G7 is an implication whose conclusion is $\mathrm{LU}(p, m)$, so it holds too. $\square$

The same test for the assembly G2.1 is the converse B4 (Volume 9, Proposition 14.7.6 for $n = 4$). There the structure `T0OpenKernelsInDim p n` has one field more than the open content: the field `cell` contains the complete part of each cell, which is a cited theorem [KK09, Theorem 1.5] (Section 2.1, Remark 2.1.6). This does not make the structure stronger than $\mathrm{Res}(p, n)$, because the complete part is true, but it puts a cited theorem among the hypotheses. The plan calls this risk R6.

### Examples

**Example 1.1.8 (the density condition).** Let $X$ be the cusp $y^2 = x^3$ over a field $k$, let $\tilde{X} \to X$ be its normalization, and let $x_0$ be the origin. The map $\pi \colon \tilde{X} \sqcup \operatorname{Spec} k \to X$ that sends the extra point to $x_0$ is proper, its source is regular, and it is an isomorphism over $\operatorname{Reg}(X) = X \setminus \{x_0\}$, because the extra point lies over $x_0$. But the preimage of $\operatorname{Reg}(X)$ is not dense, because the extra point is open. So $\pi$ is not a resolution. The density condition makes a resolution birational: no component of $Y$ lies over the singular locus only.

**Example 1.1.9 (dimension "at most" or "exactly").** Let $\mathrm{Res}^{=}(p, m)$ be the statement for the varieties of dimension exactly $m$. Each non-empty variety of dimension at most $n$ has dimension exactly $m$ for one $m \le n$, and the empty variety has the empty resolution. So $\mathrm{Res}(p, n)$ is the conjunction of $\mathrm{Res}^{=}(p, m)$ for $m \le n$. A Lean statement with "exactly $n$" for one $n$ would be weaker than $\mathrm{Res}(p, n)$ on its face. The gap closes by a short argument: if $X$ has dimension $m < n$, then $X \sqcup \mathbb{A}^n_k$ has dimension exactly $n$, and a resolution of it restricts to a resolution of the open and closed part $X$ (Exercise 4). The form "at most $n$" makes this argument unnecessary, and it makes the monotonicity in $n$ formal (Proposition 1.2.2).

### Exercises

1. Show that if the condition "isomorphism over the regular locus" is replaced by "isomorphism over a dense open set", then the codiagonal of Proposition 1.1.3 is still excluded. Find a map that the weaker condition accepts and `IsResolution` rejects. Hint: Example 0.2.6.
2. Show that the empty scheme is a variety in the sense of `IsVariety` and that it has a resolution. Which item of the checklist does this test?
3. Let $H$ be the statement "each variety of dimension at most $n$ over a field of characteristic $p$ has a resolution $\pi$ with $Y$ irreducible". Show that $H$ is false for $n \ge 0$. Which item of the checklist does this test?
4. Prove the claim of Example 1.1.9: if $\pi \colon Y \to X \sqcup X'$ is a resolution, then the restriction of $\pi$ over $X$ is a resolution of $X$.
5. (L) State in Lean that the identity of $\mathbb{A}^1_k$ is a resolution, and prove it from `Singularity.Fidelity.isResolution_id`. You need a proof that $\mathbb{A}^1_k$ is regular.

### Status

- Definitions 1.1.1 and 1.1.5 are definitions.
- Propositions 1.1.2, 1.1.3 and 1.1.4 are proved in Lean, in Release 0.10.32 of tamnd/singularity-lean. Part 3 of Proposition 1.1.4 uses the pinned base resolutionorg/hironaka.
- Proposition 1.1.7 is proved here given B3, which is paper for $m = 4$ and provable for general $m$. It is not in Lean.
- Examples 1.1.6, 1.1.8 and 1.1.9 are elementary.

### Notes and references

- [Mathlib] The Mathlib Community, Mathlib, version v4.35.0, the library of mathematics of Lean 4. Used: the definitions of the dictionary.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV, Publ. Math. IHÉS (1964 to 1967). Used: the properties of morphisms in the dictionary.
- [Har] R. Hartshorne, Algebraic Geometry, Springer (1977). Used: Chapter II, the same properties.
- [Hir64] H. Hironaka, Resolution of singularities of an algebraic variety over a field of characteristic zero I, II, Ann. of Math. 79 (1964). Main Theorem I, in the Lean form of resolutionorg/hironaka, is the input of Proposition 1.1.4, part 3.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Cited: Theorem 1.5, the complete case, in the remark on risk R6.

The checklist is the review checklist of project note 10, Section A.3. The fidelity lemmas are the checks F2 (positive instances) and F3 (negative instances) of spec 06.3 of tamnd/singularity-lean, in the folder `Singularity/Fidelity/`.
