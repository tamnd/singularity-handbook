---
title: "Canonical embedded resolution in dimension at most two"
nodes: [SG0000001C]
sources: [CJS20]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Canonical embedded resolution in dimension at most two

This section states the known input G3.3: the canonical embedded resolution of excellent schemes of dimension at most 2 of Cossart, Jannsen and Saito. The book cites it and does not prove it. In Lean it is the fields `embeddedDimTwo` and `embeddedBoundaryDimTwo` of the structure `Singularity.General.KnownInputs` (tamnd/singularity-lean#1260).

### The theorem

**Theorem 3.2.1 (G3.3, embedded resolution in dimension at most 2).** Let $Z$ be a regular excellent noetherian scheme, and let $X \subseteq Z$ be a reduced closed subscheme of dimension at most 2. Then there is a finite sequence of blowups $Z_m \to \dots \to Z_0 = Z$ with these properties. Put $X_0 = X$.

1. $Z_{i+1}$ is the blowup of $Z_i$ along a center $D_i$, and $X_{i+1}$ is the strict transform of $X_i$.
2. Each $D_i$ is regular, and $D_i$ is contained in the singular locus of $X_i$.
3. Each $Z_i$ is regular, and $X_m$ is regular.
4. The composite $\pi \colon Z_m \to Z$ is proper and surjective, and it is an isomorphism over an open set that contains the complement of the singular locus of $X$.

Node: SG0000001C · Lean: `Singularity.EmbeddedResolutionSurface`

Status: known (cited). The reference is Cossart, Jannsen and Saito [CJS20, Theorem 0.2 and the paragraph after it]. The sequence of [CJS20] is canonical: it is determined by $X \subseteq Z$ through an invariant built from the Hilbert-Samuel function and the characteristic polyhedron. The bound on the dimension is on $X$ only. The ambient scheme $Z$ can have any dimension.

**Theorem 3.2.2 (G3.3, the form with a boundary).** Let $Z$ and $X$ be as in Theorem 3.2.1. Then there is a finite sequence of blowups $Z_m \to \dots \to Z_0 = Z$ in regular centers $D_i \subseteq X_i$, with $X_0 = X$ and the empty boundary $B_0$, such that $X_{i+1}$ is the strict transform of $X_i$, $B_{i+1}$ is the union of the strict transform of $B_i$ and the exceptional divisor, each $Z_i$ is regular, $X_m$ is regular, $B_m$ is a divisor with simple normal crossings, $X_m$ and $B_m$ meet transversally, the preimage of $X$ is $X_m \cup B_m$ as a set, and $Z_m \to Z$ is an isomorphism over $Z \setminus X$.

Status: known (cited). The reference is [CJS20, Theorem 0.3], in the form of [CJS20, Theorem 5.9].

Lean: the fields `embeddedDimTwo : Singularity.EmbeddedResolutionDimTwo` and `embeddedBoundaryDimTwo : Singularity.EmbeddedResolutionWithBoundaryDimTwo` of `Singularity.General.KnownInputs` state Theorems 3.2.1 and 3.2.2 (Volume 9, Hypotheses 12.18.70 and 12.18.86). The Lean statements do not say that the sequence is canonical or functorial. `Singularity.EmbeddedResolutionSurface`, the Lean name of the node, is a weaker form over a field, with one proper morphism and no centers.

### What is not known

Chapter 9 needs a form of Theorem 3.2.1 that is functorial for étale morphisms. Whether the canonical sequence of [CJS20] has this property is an open question. The book does not use it as an input.

### Use in the tree

- Theorem 3.2.1 is the input of principalization in dimension 3 (target G8.3 for $n = 3$).
- It is the model for the embedded statement in dimension $n - 1$ of target G10.10.

### Notes and references

- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Mathematics 2270, Springer, 2020, arXiv 0905.2191. The arXiv title is "Canonical embedded and non-embedded resolution of singularities for excellent two-dimensional schemes".
