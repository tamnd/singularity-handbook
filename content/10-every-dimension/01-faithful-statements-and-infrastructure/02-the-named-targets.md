---
title: "The named targets"
nodes: [SG00000006, SG0000001F, SG0000001J]
sources: [Lip78, CP19, KK09, Har]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The named targets

This section treats sub-target G1.1: the named statement of G0 and the index of the target tree in Lean. It gives the Lean forms of the targets that have one, proves that G0 is equivalent to its cases with $n \ge 4$, and says which targets have no Lean form yet. All Lean names in this section are in Release 0.10.32 of tamnd/singularity-lean, unless the text says otherwise.

### The index

The file `Singularity/General/Targets.lean` is the index of the tree. Its module docstring has four lines, the same in each file of `Singularity/General/`: the target that the file serves, the place in the handbook, the status, and the source. Then it lists G0 to G12 with one entry each. An entry names the Lean statement if there is one, or says "Statement: not yet" and describes the form that the statement will take. The file states four targets as definitions of propositions and proves one theorem. It proves none of the targets.

**Definition 1.2.1 (the named targets in Lean).** In the namespace `Singularity.General` the file `Targets.lean` defines these four propositions. The notation is that of Section 0.1 and Definition 0.3.1.

1. `G0 : Prop := ∀ p n : ℕ, p.Prime → ResolutionInDim.{u} p n`, that is $\mathrm{Res}(p, n)$ for every prime $p$ and every $n$.
2. `G4`: for every prime $p$ and every $m$, `LocalUniformizationAlgClosedInDim p m`, that is $\mathrm{LU}^{\mathrm{ac}}(p, m)$.
3. `G7`: for every prime $p$ and every $m$, $\mathrm{LU}^{\mathrm{ac}}(p, m)$ implies `LocalUniformizationInDim p m`, that is $\mathrm{LU}(p, m)$.
4. `G8`: for every prime $p$ and every $n$, `Singularity.T0Statements.PatchInDim p n`, that is: if $\mathrm{LU}(p, m)$ holds for each $m \le n$, then $\mathrm{Res}(p, n)$ holds.

Status: a definition. Each part is a definition of a proposition, not an axiom.

Lean: `Singularity.General.G0`, `Singularity.General.G4`, `Singularity.General.G7` and `Singularity.General.G8`. The theorem of the file is `Singularity.General.G0_of_G4_G7_G8` (Theorem 0.3.2).

The four forms are faithful to Definition 0.3.1. For G0 this is Section 1.3. For G4 and G7 it is the reading of `LocalUniformizationInDim` with the dictionary of Section 1.1: a field $k$ of characteristic $p$, a function field $K$ of $k$ with $\operatorname{trdeg}_k K = m$, and a valuation ring $V$ of $K$ that contains $k$. The predicate `HasLocalUniformization k V` asks, for each finite subset $s \subseteq V$, for an affine model $A$ of $K/k$ with $s \subseteq A \subseteq V$ whose localization at the centre of $V$ is regular. This is the affine form of local uniformization. The equivalence with the form with models that are varieties is the bridge B1 of G1.3, and the docstring of `Singularity/Statements/LocalUniformization.lean` gives the argument. The review record `reviews/general-cells.md` of the Lean repository answers the checklist of Section 1.1 for G0, G7, the cells and the parts (tamnd/singularity-lean#1297).

### G0 and its cases in dimension at least 4

**Proposition 1.2.2 (monotonicity in the dimension).** Let $p$ be a prime and let $m \le n$. Then $\mathrm{Res}(p, n)$ implies $\mathrm{Res}(p, m)$.

Node: SG00000006 · Lean: `Singularity.ResolutionInDim`

Status: proved here. The proof is formal. It is not yet a Lean theorem; the plan puts it in the Lean target G1.1-1.

*Proof.* Let $X$ be a variety over a field of characteristic $p$ with $\dim X \le m$. Then $\dim X \le n$, and $\mathrm{Res}(p, n)$ gives a resolution of $X$. $\square$

In Lean the proof is one line: from `h : ResolutionInDim p n` and `hmn : m ≤ n`, the term `fun k _ _ X f _ hX => h k X f (hX.trans (by exact_mod_cast hmn))` has type `ResolutionInDim p m`. The cast is needed because the bound lives in `WithBot ℕ∞`.

**Theorem 1.2.3 (G0 is its cases with $n \ge 4$).** The following are equivalent.

1. G0.
2. For every prime $p$ and every $n \ge 4$, $\mathrm{Res}(p, n)$.
3. For every prime $p$ there are infinitely many $n$ with $\mathrm{Res}(p, n)$.

Status: proved here, elementary. Not in Lean.

Lean: no Lean form on main. The statement `G0 ↔ ∀ p n, p.Prime → 4 ≤ n → ResolutionInDim p n` is the Lean target G1.1-1.

*Proof.* (1) implies (2), and (2) implies (3), with no argument. Assume (3), and let $p$ be a prime and $n \ge 0$. There is $N \ge n$ with $\mathrm{Res}(p, N)$, and Proposition 1.2.2 gives $\mathrm{Res}(p, n)$. $\square$

The proof of (3) $\Rightarrow$ (1) does not use the known cases of Theorem 0.1.3. For $n \le 3$ the theorem says only that $\mathrm{Res}(p, 4)$ would give them again. The known cases are a separate statement. In Lean, $\mathrm{Res}(p, 0)$ and $\mathrm{Res}(p, 1)$ are proved (Proposition 1.1.4). $\mathrm{Res}(p, 2)$ and $\mathrm{Res}(p, 3)$ are cited theorems [Lip78], [CP19], and they are not in Lean in the form `ResolutionInDim`.

### The other targets

**Proposition 1.2.4 (G4 and G7 against the kernel forms).** Assume $\mathrm{LU}(p, 2)$ and $\mathrm{LU}(p, 3)$ for every prime $p$ (cited, [Lip78] and [CP19]).

1. G7 holds if and only if, for every prime $p$ and every $n$, the field `ground` of `T0OpenKernelsInDim p n` holds, that is $\mathrm{GF}_m(p)$ for $4 \le m \le n$.
2. Assume also G7 and the complete case [KK09, Theorem 1.5]. Then G4 holds if and only if $\mathrm{K3}_m(p)$ holds for every prime $p$ and every $m \ge 4$.

Status: proved in Lean from the cited theorems as hypotheses. Part 1 is in Release 0.10.32 and part 2 is in Release 0.10.31 of tamnd/singularity-lean.

Lean: part 1 is `Singularity.General.G7GroundField.g7_iff_ground`, and part 2 is `Singularity.General.G4_iff_kernelThreeEveryDim`.

Proposition 1.2.4 is the link between the forms of Definition 1.2.1 and the forms of the main arrow (Theorem 0.1.4), which ask G7 only for $m \ge 4$ and name G4 as the kernels $\mathrm{K3}_m(p)$. Chapters 4 and 7 treat the two parts.

The other entries of the index are these.

- G1 and G2 have no single statement. G1 will be the conjunction of the bridges B1 to B6, and G2 the conjunction of the arrows G2.1 to G2.8. The arrow G2.1 is the Lean theorem `Singularity.T0OpenInDim.resolutionInDim_of_openKernelsInDim` (Section 2.1).
- G3 is `Singularity.General.G3` in `G3Known/KnownInputs.lean`: the structure `Singularity.General.KnownInputs` of the cited theorems G3.1 to G3.13 has an element. Its fields are statements, and the status of G3 is known (cited). Chapter 3 treats it.
- G5, the degree $p$ step, has no statement on main. Its model form and the proof that it gives Layer I are issue tamnd/singularity-lean#1305 (G5-1), which is open. This volume states no Lean form of G5 until that work is merged.
- G9 is `Singularity.General.G9` in `Targets.lean`: for every prime $p$ and every $n$, the statement `Singularity.General.G9Descent.ZModPReductionInDim p n`, the local valuative form of G9.5(a)' (tamnd/singularity-lean#1360, Release 0.10.36). Its state predicates `IsE1` and `IsTotaroState` are in `G9Descent/Statements.lean`. The status of G9 is open. Chapter 9 treats it, and Problem 9.2.15 states the Lean form.
- G6 and G10 have no statement on main. The forms of G10 are an open pull request (tamnd/singularity-lean#1308).
- G11 is `Singularity.General.G11` in `G11Arcs/PthPower.lean`. Its present form is the statement G11.3(a) for the arcs of $z^p = f$, and this form is proved as `Singularity.General.G11Arcs.g11` (Release 0.10.31). The later sub-targets of G11 are open.
- G12 is reserved.

### Examples

**Example 1.2.5 (reading G8 at $n = 0$).** `PatchInDim p 0` says: if $\mathrm{LU}(p, 0)$, then $\mathrm{Res}(p, 0)$. The conclusion is proved (Proposition 1.1.4), so `PatchInDim p 0` holds with no use of the hypothesis. In the same way `PatchInDim p 1` holds. For $n = 2$ and $n = 3$ it follows from the cited theorems [Lip78] and [CP19], because its conclusion is one of them. So G8 is open only through $n \ge 4$, as the docstring of `Singularity.General.G8` says.

**Example 1.2.6 (why G7 is stated for every $m$).** For $m \le 1$ local uniformization holds over every field. If $m = 0$, then $K$ is finite over $k$, each element of $K$ is integral over $k \subseteq V$, and so $V = K$. The model $A = K$ is a finitely generated $k$-algebra, and its localization at the centre is the field $K$, which is regular. If $m = 1$, let $A_0$ be the $k$-algebra generated by $s$ and by a transcendence basis of $K/k$ in $V$, and let $A$ be the normalization of $A_0$ in $K$. Then $A$ is finite over $A_0$ [Har, Theorem I.3.9A], so it is an affine model, and $A \subseteq V$ because $V$ is integrally closed. The local rings of $A$ are normal of dimension at most 1, so they are fields or discrete valuation rings, and these are regular. So G7 for $m \le 1$ adds nothing, and for $m = 2, 3$ it follows from the cited theorems. Stating G7 for every $m$ keeps the Lean form short. Part 1 of Proposition 1.2.4 shows that the short form loses nothing.

### Exercises

1. (L) Prove Proposition 1.2.2 in Lean, and derive Theorem 1.2.3 from it.
2. Show that G0 holds if and only if $\mathrm{Res}(p, n)$ holds for every prime $p$ and every $n$ in an infinite set $S \subseteq \mathbb{N}$ that does not depend on $p$.
3. Read the docstring of `Singularity.General.G4` and say which hypotheses the converse of "G4 gives $\mathrm{K3}_m(p)$" needs. Why does it need G7?
4. Show that G8 at $n$ implies $\mathrm{Res}(p, n)$ from $\mathrm{LU}(p, m)$ for $m \le n$, and that the restriction to $m \le n$ matters: find the step of the patching argument that uses $\mathrm{LU}(p, m)$ for $m < n$. Hint: a variety of dimension $n$ can have components of smaller dimension.

### Status

- Definition 1.2.1 is a definition, in Lean, in Release 0.10.32.
- Proposition 1.2.2 and Theorem 1.2.3 are proved here, elementary. They are not in Lean.
- Proposition 1.2.4 is proved in Lean from cited theorems as hypotheses: part 1 in Release 0.10.32, part 2 in Release 0.10.31.
- Examples 1.2.5 and 1.2.6 are elementary.
- G5 has no Lean form on main (tamnd/singularity-lean#1305 is open).

### Notes and references

- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978). Cited for $\mathrm{Res}(p, 2)$ and $\mathrm{LU}(p, 2)$.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019). Cited for $\mathrm{Res}(p, 3)$ and $\mathrm{LU}(p, 3)$ over all fields.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Cited: Theorem 1.5, the complete case.
- [Har] R. Hartshorne, Algebraic Geometry, Springer (1977). Used: Theorem I.3.9A, the finiteness of the integral closure, in Example 1.2.6.

The index follows the target tree of project note 20. In note 10 the top statement is called `ResolutionCharPAll`; the Lean name is `Singularity.General.G0`.
