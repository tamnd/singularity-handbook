---
title: "Alterations and tame destackification"
nodes: [SG0000004W, SG0000001K, SG0000001M, SG0000001N]
sources: [dJ96, dJ97, ILO14, Tem17, Ber17, BR19]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Alterations and tame destackification

This section states the known inputs G3.8 and G3.9: the regular alterations of de Jong, Gabber and Temkin, and tame destackification. The book cites them and does not prove them. It states each one as a black box with its exact hypotheses. Chapter 9 uses them. In Lean, G3.8 is the fields `deJong` and `alterations` of the structure `Singularity.General.KnownInputs`, and G3.9 is the field `destackification` (tamnd/singularity-lean#1260). Three of these fields are named propositions with a follow-up issue for the statement.

### Alterations

**Definition 3.5.1 (alteration).** Let $X$ be an integral noetherian scheme. An alteration of $X$ is a proper, dominant and generically finite morphism $X' \to X$ from an integral scheme $X'$. Its degree is the degree $[k(X') : k(X)]$ of the extension of function fields.

Node: SG0000004W

Volume 8 treats alterations. An alteration of degree 1 is a modification. An alteration of degree greater than 1 is not a resolution.

**Theorem 3.5.2 (G3.8, regular alterations of de Jong).** Let $X$ be a variety over a field $k$, and let $Z \subsetneq X$ be a closed subset. Then there are an alteration $X_1 \to X$ and an open immersion $X_1 \subseteq \bar X_1$ with $\bar X_1$ projective and regular, such that the preimage of $Z$ together with $\bar X_1 \setminus X_1$ is a divisor with strict normal crossings on $\bar X_1$.

Node: SG0000001K · Lean: `Singularity.deJongAlteration`

Status: known (cited). The reference is de Jong [dJ96, Theorem 4.1] (Volume 8, Theorem 3.1.5). Over a perfect field, $\bar X_1$ can be taken smooth over a finite extension of $k$.

Lean: the field `deJong : Singularity.deJongAlteration` of `Singularity.General.KnownInputs`. The Lean form is weaker than [dJ96] in two points: it asks for a proper $\bar X_1$ in place of a projective one, and it has no part on smoothness over a perfect field.

**Theorem 3.5.3 (G3.8, Galois alterations of de Jong).** Let $X$ be an integral scheme of finite type over a field, and let $Z \subsetneq X$ be a closed subset. Then there is a Galois alteration $(X', G) \to X$ with $X'$ regular, such that the inverse image of $Z$ in the stack $[X'/G]$ is the support of a divisor with strict normal crossings.

Here a Galois alteration is an alteration $X' \to X$ with an action of a finite group $G$ on $X'$ over $X$, such that the extension $k(X')^G / k(X)$ is purely inseparable.

Lean: the named proposition `Singularity.General.GaloisAndPAlterations`, the field `alterations` of `Singularity.General.KnownInputs`. Statement: issue tamnd/singularity-lean#1248.

Status: known (cited). The reference is de Jong [dJ97, Corollary 5.15], in the form of Bergh and Rydh [BR19, Theorem 1.4].

**Theorem 3.5.4 (G3.8, prime to $\ell$ alterations of Gabber).** Let $k$ be a field, let $\ell \ne \operatorname{char} k$ be a prime, let $X$ be a separated scheme of finite type over $k$, and let $Z \subseteq X$ be a closed nowhere dense subset. Then there are a finite extension $k'/k$ of degree prime to $\ell$ and a projective alteration $\tilde X \to X$ of generic degree prime to $\ell$, such that $\tilde X$ is smooth and quasi-projective over $k'$ and the preimage of $Z$ is a divisor with strict normal crossings relative to $k'$.

Node: SG0000001M

Status: known (cited). The reference is Illusie, Laszlo and Orgogozo [ILO14] (Volume 8, Theorem 3.2.4). In Lean it is part of the named proposition `Singularity.General.GaloisAndPAlterations` (#1248).

**Theorem 3.5.5 (G3.8, $p$-alterations of Temkin).** Let $X$ be a scheme of finite type over a quasi-excellent scheme $S$ of dimension at most 3, and let $Z \subseteq X$ be a closed nowhere dense subset. Then there is a projective alteration $X' \to X$ whose degree is divisible only by primes that are not invertible on $X$, such that $X'$ is regular and the preimage of $Z$ is a divisor with simple normal crossings. If $S = \operatorname{Spec} k$ with $k$ perfect, the alteration can be taken separable.

Node: SG0000001N

Status: known (cited). The reference is Temkin [Tem17] (Volume 8, Theorem 3.3.2). For a variety over a field of characteristic $p$ the degree is a power of $p$. Temkin also shows that an alteration splits, after an enlargement, into a tame Galois alteration followed by a $p$-alteration. In Lean it is part of the named proposition `Singularity.General.GaloisAndPAlterations` (#1248).

The four theorems leave the same gap. The degree of the alteration is a power of $p$ in the best case, and a trace argument cannot remove a degree that is a power of $p$. Chapter 9 explains this gap.

### Tame destackification

**Theorem 3.5.6 (G3.9, tame destackification).** Let $\mathcal{X}$ be a smooth tame algebraic stack with finite inertia, with a divisor $D$ with simple normal crossings. Then there is a sequence of stacky blowups (blowups and root stacks) with smooth centers, functorial for smooth morphisms that preserve stabilizers, such that the result has a coarse space that is regular with a divisor with simple normal crossings.

Lean: the named proposition `Singularity.General.TameDestackification`, the field `destackification` of `Singularity.General.KnownInputs`. Statement: issue tamnd/singularity-lean#1249. Mathlib has no algebraic stacks yet.

Status: known (cited). The references are Bergh [Ber17] for stacks with abelian stabilizers, and Bergh and Rydh [BR19, Theorems A and B] for tame stabilizers. Theorem A first makes the stabilizers diagonalizable by ordinary blowups. Theorem B then removes them by stacky blowups.

### Use in the tree

- Theorems 3.5.2 to 3.5.5 are the inputs of target G9 (descent and alterations). Chapter 9 uses them.
- Theorem 3.5.6 is the input of target G9.3. It also reproves Gabber's Theorem 3.5.4 [BR19].

### Notes and references

- [dJ96] A. J. de Jong, Smoothness, semi-stability and alterations, Publ. Math. IHÉS 83 (1996) 51 to 93. Used: Theorem 4.1.
- [dJ97] A. J. de Jong, Families of curves and alterations, Ann. Inst. Fourier 47 (1997) 599 to 621. Used: Corollary 5.15.
- [ILO14] L. Illusie, Y. Laszlo and F. Orgogozo (eds.), Travaux de Gabber sur l'uniformisation locale et la cohomologie étale des schémas quasi-excellents, Astérisque 363 to 364 (2014), arXiv 1207.3648.
- [Tem17] M. Temkin, Tame distillation and desingularization by $p$-alterations, Ann. of Math. 186 (2017) 97 to 126, arXiv 1508.06255.
- [Ber17] D. Bergh, Functorial destackification of tame stacks with abelian stabilisers, Compositio Math. 153 (2017) 1257 to 1315, arXiv 1409.5713.
- [BR19] D. Bergh and D. Rydh, Functorial destackification and weak factorization of orbifolds, arXiv 1905.00872. Used: Theorems 1.4, A and B.
