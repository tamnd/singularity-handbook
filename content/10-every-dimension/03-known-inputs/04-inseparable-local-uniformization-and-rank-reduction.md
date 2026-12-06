---
title: "Inseparable local uniformization and rank reduction"
nodes: [SG0000001G]
sources: [Tem13, NS14, Tem23]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Inseparable local uniformization and rank reduction

This section states the known inputs G3.6 and G3.7: the inseparable local uniformization of Temkin, and the reduction of local uniformization to valuations of rank 1. The book cites the first and does not prove it. The second is a theorem of the literature that is also proved in Lean. In Lean they are the fields `inseparable` and `rankOne` of the structure `Singularity.General.KnownInputs` (tamnd/singularity-lean#1260).

### Inseparable local uniformization

**Theorem 3.4.1 (G3.6, inseparable local uniformization).** Let $F/k$ be a function field over a field $k$, let $\nu$ be a valuation of $F/k$ with valuation ring $\mathcal{O}_\nu$, and let $S$ be a finite subset of $\mathcal{O}_\nu$. Then there are a finite purely inseparable extension $F'/F$ and an extension $\nu'$ of $\nu$ to $F'$ such that $\nu'$ has a regular center on an affine model of $F'/k$ that contains $S$.

Node: SG0000001G · Lean: `Singularity.localUniformization_inseparable`

Status: known (cited). The reference is Temkin [Tem13, Theorem 1.3.2]. The extension $F'$ depends on $S$. In characteristic 0 a purely inseparable extension is trivial, and the theorem is the theorem of Zariski. In short: every valuation can be uniformized by a purely inseparable alteration. The book does not yet give the idea of the proof. A full reading of [Tem13] is a task for a later edition of this chapter.

Lean: the field `inseparable : Singularity.localUniformization_inseparable` of `Singularity.General.KnownInputs` (the statement is in Release 0.10.30).

### Reduction to rank one

We use this statement. For a prime $p$ and $m \ge 0$, $\mathrm{LU}^{1}(p, m)$ is the statement: each valuation of rank 1 of each function field of transcendence degree $m$ over each field of characteristic $p$ has local uniformization.

**Theorem 3.4.2 (G3.7, reduction to rank one).** Let $p$ be a prime and let $n \ge 0$. If $\mathrm{LU}^{1}(p, m)$ holds for each $m \le n$, then $\mathrm{LU}(p, n)$ holds.

Lean: `Singularity.RankOneReductionInDim`, proved as `Singularity.T6RankReduction.rankOneReductionInDim_holds`.

Status: known, and proved in Lean. The references are Novacoski and Spivakovsky [NS14] for the reduction to rank 1, and Temkin [Tem23] for the reduction of the height. In Lean the theorem is proved from Volume 9, Proposition 3.43.8, for each $p$ and each $n$ (Release 0.10.30). The Lean proof does not check that the exact hypotheses of [NS14] match this form.

The idea of the proof is this. A valuation $\nu$ of rank $h > 1$ is a composite of a valuation $\nu_1$ of rank $h - 1$ of $F$ and a valuation $\bar\nu$ of rank 1 of the residue field of $\nu_1$. The residue field of $\nu_1$ has transcendence degree less than $n$ over $k$, because $\nu_1$ is not trivial (Abhyankar inequality). One uniformizes $\nu_1$ and $\bar\nu$ in turn, and one lifts the result. The lifting step is the content of [NS14].

Lean: the field `rankOne : ∀ p n, Singularity.RankOneReductionInDim p n` of `Singularity.General.KnownInputs` has the default value `Singularity.T6RankReduction.rankOneReductionInDim_holds`. So each term of the structure gets it for free, and it adds no cited hypothesis.

### Use in the tree

- Theorem 3.4.1 is the input of the Frobenius sandwich (target G2.3).
- Theorem 3.4.2 is the input of rank reduction (target G2.2). With it, the cells of the main arrow are valuations of rank 1.

### Notes and references

- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), arXiv 0804.1554. Used: Theorem 1.3.2.
- [NS14] J. Novacoski and M. Spivakovsky, Reduction of local uniformization to the rank one case, arXiv 1204.4751.
- [Tem23] M. Temkin, Height reduction for local uniformization of varieties and non-archimedean spaces, arXiv 2301.09160.
