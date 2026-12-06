---
title: "The statement and the tree"
nodes: [SG00000006]
sources: [Hir64, Abh56s, Lip78, CP19, KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The statement and the tree

This section states G0, says which cases are known and which are open, and gives the top level of the tree of targets with the status of each target. It proves nothing new. The status words are defined below. The status "provable" is a judgement on the remaining work, and it is not a theorem.

### Resolution in dimension n

A variety over a field $k$ is a reduced separated scheme of finite type over $k$.

**Definition 0.1.1 (resolution in dimension $n$).** Let $p$ be a prime and let $n \ge 0$. $\mathrm{Res}(p, n)$ is the statement: each variety $X$ of dimension at most $n$ over each field $k$ of characteristic $p$ has a resolution, that is a proper birational morphism $\pi \colon Y \to X$ such that $Y$ is regular, $\pi$ is an isomorphism over the regular locus $\operatorname{Reg}(X)$, and $\pi^{-1}(\operatorname{Reg}(X))$ is dense in $Y$.

Node: SG00000006 · Lean: `Singularity.ResolutionInDim`

This is Volume 9, Definition 2.5.1, for every $n$. The definition asks for no normal crossings condition, and it asks for no functoriality.

**Problem 0.1.2 (G0, resolution in every dimension).** For every prime $p$ and every $n \ge 0$, $\mathrm{Res}(p, n)$ holds.

Status: open for every prime $p$ and every $n \ge 4$; known for $n \le 3$.

A variety of dimension at most $m$ has dimension at most $n$ for each $n \ge m$. So $\mathrm{Res}(p, n)$ implies $\mathrm{Res}(p, m)$ for $m \le n$, and G0 holds if and only if $\mathrm{Res}(p, n)$ holds for every prime $p$ and every $n \ge 4$. This is elementary. Its Lean form is part of target G1.1.

### What is known

In characteristic 0 every variety has a resolution, in every dimension [Hir64]. In characteristic $p$ the known cases are the dimensions at most 3.

**Theorem 0.1.3 (resolution in dimension at most 3).** Let $p$ be a prime and let $n \le 3$. Then $\mathrm{Res}(p, n)$ holds.

Status: known. For $n \le 1$ the normalization is a resolution. For $n = 2$ the theorem is due to Abhyankar [Abh56s] and Lipman [Lip78] (Volume 9, Theorem 2.1.2). For $n = 3$ it is due to Cossart and Piltant [CP19] (Volume 9, Theorem 2.1.4), for reduced quasi-excellent noetherian schemes of dimension at most 3.

Lean: the cases $n = 2$ and $n = 3$ are not proved in Lean. The Lean assembly below takes local uniformization in transcendence degree 2 and 3 as cited hypotheses.

### What is open

For every prime $p$ and every $n \ge 4$, $\mathrm{Res}(p, n)$ is open. No case with $n \ge 4$ is known for any prime $p$, and no counterexample is known.

### The main arrow

We use these statements, for a prime $p$. Local uniformization is Volume 3, Definition 4.1.1.

- $\mathrm{LU}(p, m)$: each valuation of each function field of transcendence degree $m$ over each field of characteristic $p$ has local uniformization. $\mathrm{LU}^{\mathrm{ac}}(p, m)$ is the same statement over the algebraically closed fields of characteristic $p$.
- The cell $(r, s)$ with $r + s = m$: the rank one valuations $\nu$ of a function field $F/k$ of transcendence degree $m$, with $k$ algebraically closed, residue field $k$ and rational rank $r$ (Volume 9, Definition 14.3.1). For $s \ge 2$ the cell has a complete part, which is known [KK09, Theorem 1.5], and two other parts (Volume 9, Definition 14.11.1).
- $\mathrm{K3}_m(p)$: local uniformization in the cells $(r, m - r)$ with $1 \le r \le m - 2$ outside the complete part (Volume 9, Definition 14.7.1).
- $\mathrm{GF}_m(p)$: $\mathrm{LU}^{\mathrm{ac}}(p, m)$ implies $\mathrm{LU}(p, m)$. Volume 9, Definition 14.5.2 writes $\mathrm{G}_m(p)$. We write $\mathrm{GF}_m(p)$, because the letter G names the targets in this volume.
- $\mathrm{Patch}(p, n)$: for each integral variety $X$ of dimension $n$ over each field $k$ of characteristic $p$, if each valuation of $k(X)/k$ has local uniformization, then $X$ has a resolution (Volume 9, Definition 14.1.2).

**Theorem 0.1.4 (the main arrow).** Let $p$ be a prime and let $n \ge 4$. Assume these statements.

1. $\mathrm{LU}(p, 2)$ and $\mathrm{LU}(p, 3)$.
2. For each $m$ with $4 \le m \le n$: local uniformization in each cell $(r, m - r)$ with $r \ge 1$ and $m - r \ge 2$, and $\mathrm{GF}_m(p)$.
3. $\mathrm{Patch}(p, n)$.

Then $\mathrm{Res}(p, n)$ holds.

Status: a result of this project with cited input. Part 1 is known: it is (C1) and (C2) of Volume 9, Section 14.1 (Volume 9, Theorems 13.6.5 and 13.6.6). In part 2 the complete part of each cell is known [KK09, Theorem 1.5], and the rest of the cells is $\mathrm{K3}_m(p)$. So the open hypotheses are $\mathrm{K3}_m(p)$ and $\mathrm{GF}_m(p)$ for $4 \le m \le n$, and $\mathrm{Patch}(p, n)$. They are open for every prime $p$ and every $n \ge 4$, so the theorem proves no case of G0.

Lean: `Singularity.T0OpenInDim.resolutionInDim_of_openKernelsInDim`, proved for every $p$ and every $n$ (tamnd/singularity-lean#1113, in Release 0.10.5 of singularity-lean). Its only hypothesis is the structure `Singularity.T0OpenInDim.T0OpenKernelsInDim p n`, with the fields `two` and `three` (part 1), `cell` and `ground` (part 2) and `patch` (part 3). The cells with $s \le 1$ are not hypotheses: Lean proves them.

On paper the theorem is Volume 9, Theorem 14.11.10. There it is proved relative to Volume 9, Theorems 5.1.1 and 7.14.1, which give the kernel $\mathrm{K2}_m(p)$ and which no outside expert has read.

In the language of the tree the theorem says this. Let G4 be the statement "$\mathrm{LU}^{\mathrm{ac}}(p, m)$ for every prime $p$ and every $m$", let G7 be "$\mathrm{GF}_m(p)$ for every prime $p$ and every $m$", and let G8 be "$\mathrm{Patch}(p, n)$ for every prime $p$ and every $n \ge 4$". Then, given the cited inputs of target G3,
$$\mathrm{G4} \wedge \mathrm{G7} \wedge \mathrm{G8} \Longrightarrow \mathrm{G0}.$$

Lean states G4 and G7 for every $m$, as `Singularity.General.G4` and `Singularity.General.G7` (in `Singularity/General/Targets.lean`, Release 0.10.31 of singularity-lean). The statements for $m \le 3$ hold, so these forms and the forms with $m \ge 4$ are equivalent, given the cited inputs of target G3. For G4 and $\mathrm{K3}_m(p)$ the equivalence is `Singularity.General.G4_iff_kernelThreeEveryDim`, with the complete case and local uniformization in transcendence degree 2 and 3 as cited hypotheses and G7 as a hypothesis. For G7 it is `Singularity.General.G7GroundField.g7_iff_ground` (Release 0.10.32), with local uniformization in transcendence degree 2 and 3 as cited hypotheses.

Conversely, $\mathrm{Res}(p, n)$ implies $\mathrm{K3}_m(p)$ and $\mathrm{GF}_m(p)$ for $4 \le m \le n$, and $\mathrm{Patch}(p, n)$ (Volume 9, Proposition 14.7.6). So the three families are exactly as hard as G0. The converse is elementary on paper. It is not in Lean. Its Lean form is the bridge B4 of target G1.3.

### The tree

The table gives the top level of the tree. Chapter $k$ of this volume treats the target G$k$. The status words are these.

- Lean: proved in Lean in tamnd/singularity-lean, with no open hypothesis.
- paper: proved on paper in the project, with no outside reading.
- known: a theorem of the literature, with a reference.
- provable: no proof is written yet, but each ingredient is known and the remaining argument looks routine. This is a judgement.
- open: no proof, and no known counterexample.
- conj: open, and the statement is a new conjecture of the project. It can be false.
- refuted: a counterexample exists.
- reserved: a slot with no statement yet.

| Target | Name | Statement (summary) | Status |
|--|-------|----------------|-------|
| G0 | Resolution in every dimension | $\mathrm{Res}(p, n)$ for every prime $p$ and every $n$ | open for $n \ge 4$; known for $n \le 3$ |
| G1 | Faithful statements and infrastructure | G0 and the general targets have faithful Lean statements, the bridges B1 to B6 hold, the test singularities are in Lean, and the tools of trust cover them | partly Lean, rest provable |
| G2 | Reductions | the arrows between the general statements that are proved or provable now: the main arrow, the reduction to rank one, the Frobenius sandwich, reductions by alterations, localization, spreading out | many Lean; some provable |
| G3 | Known inputs | local uniformization and resolution in dimension at most 3, Abhyankar valuations and the complete part of the cells, the theorems of Temkin, special classes in every dimension | known |
| G4 | Layer I | $\mathrm{LU}^{\mathrm{ac}}(p, m)$ for every $m$, that is $\mathrm{K3}_m(p)$ for every $m \ge 4$ (the kernel K2 is proved in Lean) | open |
| G5 | The degree $p$ step | local uniformization goes up along each purely inseparable step of degree $p$ along a rank one valuation | open ($m \ge 4$) |
| G6 | Defect | local uniformization across immediate algebraic steps of degree $p$ with defect, in the cells with $s \ge 2$ | open |
| G7 | Ground field | $\mathrm{GF}_m(p)$ for every $m$ | open ($m \ge 4$) |
| G8 | Patching | $\mathrm{Patch}(p, n)$ for every $n$ | open ($n \ge 4$) |
| G9 | Descent and alterations | $\mathrm{Res}(p, n)$ through regular alterations and descent along steps of order $p$ | open |
| G10 | Invariants | a resolution algorithm, driven by an invariant that drops, in every dimension | open |
| G11 | Arcs | invariants of jets and arcs as measures that drop, and as necessary conditions | open |
| G12 | Other approaches | none yet | reserved |

Targets G1 to G3 are the frame: statements, reductions and cited theorems. Targets G4 to G8 are the current architecture, the route of the main arrow. In it, G0 follows from G4, G7 and G8. Targets G5 and G6 are the hard parts of G4, and each has a chapter of its own. Targets G9, G10 and G11 are other routes, which go around a part of the architecture. Target G12 is a slot for approaches that are not in the tree yet. The test singularities, the experiments and the checking of the proof are not targets: Chapters 13 and 14 treat them.

The project tracks the tree in the issue tamnd/singularity-handbook#1227 and in the issue tamnd/singularity-lean#1227. Each target G$k$ with $k \le 11$ has the milestone "G$k$. Name" in both repositories.

### Status

- The definition of $\mathrm{Res}(p, n)$ is a definition. Its Lean form is `Singularity.ResolutionInDim`.
- G0 is open for every prime $p$ and every $n \ge 4$.
- The theorem in dimension at most 3 is known, and it is cited.
- The main arrow is a result of this project with cited input, and it is proved in Lean. Its open hypotheses are $\mathrm{K3}_m(p)$, $\mathrm{GF}_m(p)$ and $\mathrm{Patch}(p, n)$.
- The converse of the main arrow is elementary on paper, and it is not in Lean.

### Notes and references

- [Hir64] H. Hironaka, Resolution of singularities of an algebraic variety over a field of characteristic zero, Ann. of Math. 79 (1964). Cited for characteristic 0.
- [Abh56s] S. S. Abhyankar, Local uniformization on algebraic surfaces over ground fields of characteristic $p \ne 0$, Ann. of Math. 63 (1956). Cited for $n = 2$.
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978). Cited for $n = 2$, and for $\mathrm{LU}(p, 2)$ (Volume 9, Theorem 13.6.5).
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019). Cited for $n = 3$. With the earlier papers of Cossart and Piltant it gives $\mathrm{LU}(p, 3)$ (Volume 9, Theorem 13.6.6).
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used: Theorem 1.5, the complete part of the cells.
