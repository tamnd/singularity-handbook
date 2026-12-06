---
title: "Dimension at most three"
nodes: [SG0000001F, SG0000001V, SG0000001B, SG0000001D]
sources: [Abh56s, Lip78, CP08, CP09, CP19]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Dimension at most three

This section states the known inputs G3.1 and G3.2: local uniformization in transcendence degree at most 3, and resolution of quasi-excellent schemes of dimension at most 3. Both are theorems of the literature. The book cites them and does not prove them. In Lean they are the fields `luTwo`, `luThree` and `resThree` of the structure `Singularity.General.KnownInputs` (tamnd/singularity-lean#1260).

### Local uniformization in transcendence degree at most 3

We use the statement $\mathrm{LU}(p, m)$ of Section 0.1: each valuation of each function field of transcendence degree $m$ over each field of characteristic $p$ has local uniformization. Local uniformization is Volume 3, Definition 4.1.1.

**Theorem 3.1.1 (G3.1, local uniformization in transcendence degree at most 3).** Let $p$ be a prime and let $m \le 3$. Then $\mathrm{LU}(p, m)$ holds.

Node: SG0000001F · Lean: `Singularity.localUniformization_three`

Status: known (cited). The references are these.

- $m \le 1$. A valuation of a function field of transcendence degree 1 has its center on the normalization of a projective model, which is a regular curve. This is elementary.
- $m = 2$. Abhyankar proves the theorem over algebraically closed fields of characteristic $p$ [Abh56s]. Over each field it follows from the resolution of excellent surfaces of Lipman [Lip78]. This is Volume 9, Theorem 13.6.5.
- $m = 3$. Cossart and Piltant prove the theorem when $[k : k^p]$ is finite [CP08], [CP09], and over each field of characteristic $p$ in [CP19]. This is Volume 9, Theorem 13.6.6.

The idea of the proof for $m = 3$ is this. The first paper [CP08] reduces local uniformization of a valuation to local uniformization on Artin-Schreier coverings and on purely inseparable coverings of degree $p$ of a regular function field. The second paper [CP09] treats these two coverings, with the characteristic polyhedron of Hironaka as the main tool. The paper [CP19] removes the condition on $[k : k^p]$, and it also treats mixed characteristic.

Lean: the field `luTwo : Singularity.LocalUniformizationTrdegTwo` of `Singularity.General.KnownInputs` states the case $m = 2$ over each field, in each characteristic. The field `luThree : Singularity.localUniformization_three` states the case $m = 3$ for each prime $p$. The theorems `KnownInputs.localUniformizationInDim_two` and `KnownInputs.localUniformizationInDim_three` give them in the form `Singularity.LocalUniformizationInDim p 2` and `Singularity.LocalUniformizationInDim p 3`. The structure is on the main branch of tamnd/singularity-lean (#1260) and is not yet in a release. The two statements that it reuses are in Release 0.10.30.

### Resolution of quasi-excellent schemes of dimension at most 3

**Theorem 3.1.2 (G3.2, resolution of quasi-excellent schemes of dimension at most 3).** Let $X$ be a reduced separated noetherian quasi-excellent scheme of dimension at most 3. Then there is a proper birational morphism $\pi \colon X' \to X$ with these properties.

1. $X'$ is regular.
2. $\pi$ is an isomorphism over the regular locus $\operatorname{Reg}(X)$.
3. $\pi^{-1}(X \setminus \operatorname{Reg}(X))$ is a divisor with simple normal crossings on $X'$.

Node: SG0000001V

Status: known (cited). The reference is Cossart and Piltant [CP19, Section 4.1]. The theorem has no condition on the characteristic: it holds for schemes over fields of characteristic $p$, and in mixed characteristic.

A scheme of finite type over a field is excellent, so it is quasi-excellent. So Theorem 3.1.2 gives $\mathrm{Res}(p, 3)$ for each prime $p$, and with it $\mathrm{Res}(p, n)$ for each $n \le 3$ (Theorem 0.1.3).

**Remark 3.1.3 (the variety form).** For each prime $p$, each variety of dimension at most 3 over a field of characteristic $p$ has a resolution, that is $\mathrm{Res}(p, 3)$. For $n = 2$ this is also Lipman [Lip78].

Node: SG0000001D · Lean: `Singularity.ResolutionInDim`

Lean: the field `resThree : ∀ p, p.Prime → Singularity.ResolutionInDim p 3` of `Singularity.General.KnownInputs` states the variety form, Remark 3.1.3. It does not state the quasi-excellent form, Theorem 3.1.2, because the library has no statement of resolution for quasi-excellent schemes yet. The statement of the quasi-excellent form is issue tamnd/singularity-lean#1247.

### Use in the tree

- Theorem 3.1.1 for $m = 2$ and $m = 3$ is part 1 of the main arrow (Theorem 0.1.4, target G2.1): the fields `two` and `three` of `Singularity.T0OpenInDim.T0OpenKernelsInDim`. The theorem `KnownInputs.toOpenKernelsInDim` builds that structure from the known inputs and the three open fields `cell`, `ground` and `patch`.
- Theorem 3.1.2 is the base of patching (target G8) and of G7.5. In characteristic $p$ it is the only complete patching theorem in dimension at least 3.

### Notes and references

- [Abh56s] S. S. Abhyankar, Local uniformization on algebraic surfaces over ground fields of characteristic $p \ne 0$, Ann. of Math. 63 (1956) 491 to 526.
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978) 151 to 207.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008).
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009).
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019) 268 to 535, arXiv 1412.0868 (the arXiv title ends in "II").
