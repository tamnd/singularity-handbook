---
title: Excellent rings
nodes: [SG0000002T, SG00000030]
sources: [EGA4, EGA4-7, Mat, Nag62]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Excellent rings

An excellent ring has three properties. Its formal fibres are geometrically regular (Section 5.1). The regular locus of each algebra of finite type over it is open. Its chains of prime ideals behave as for a ring of finite type over a field. This section defines the second and the third property, and then the excellent rings.

### The J-2 property

**Definition 5.2.1.** A Noetherian ring $A$ is *J-1* if $\operatorname{Reg}(A)$ is open in $\operatorname{Spec} A$. It is *J-2* if each finitely generated $A$-algebra is J-1.

A J-2 ring is J-1, and each finitely generated algebra over a J-2 ring is J-2. Theorem 1.7.7 of Nagata is a criterion for J-1. For a field of characteristic $0$, Section 1.8 proves the J-2 property.

**Proposition 5.2.2.** A field of characteristic $0$ is J-2.

Node: SG0000002T · Lean: `Singularity.Algebra.isOpen_regularLocus_of_charZero`

*Proof.* This is Theorem 1.8.10: for each algebra $R$ of finite type over a field of characteristic $0$, the set $\operatorname{Reg}(R)$ is open. $\square$

**Theorem 5.2.3.** Every field is J-2. More generally, a complete Noetherian local ring and a Dedekind domain whose field of fractions has characteristic $0$ are J-2.

Lean: `Singularity.Algebra.isOpen_regularLocus_of_field`, `Singularity.Algebra.isJ2_of_field` (the case of a field), `Singularity.Algebra.isJ2_of_isDedekindDomain`, `Singularity.Algebra.isJ2_int` (the case of a Dedekind domain of characteristic $0$)

We prove Theorem 5.2.3 for a field $k$ and for a Dedekind domain whose field of fractions has characteristic $0$. A finitely generated $k$-algebra is of finite type over $k$, so this case is Theorem 1.9.5, part 1. In the literature it is [EGA4, Section 6.12]. The case of a complete local ring is in [EGA4-7, Section 7.8] and [Mat, Section 32], and we do not prove it. By the criterion of Nagata (Theorem 1.7.7), the statement for a field $k$ reduces to this: for each domain $D$ of finite type over $k$, the set $\operatorname{Reg}(D)$ contains a nonempty open set. When $k$ is perfect, $D$ is smooth over $k$ on a nonempty open set. When $k$ is imperfect, this can fail. For example, let $k = \mathbb{F}_p(t)$ and $D = k(a)$ with $a^p = t$. Then $D$ is a field, so it is regular, but $\Omega_{D/k} \ne 0$ (Example 6.2.6), so $D$ is not smooth over $k$ at its only point. Thus Section 1.9 uses the flat descent of regularity (Theorem 1.9.1) in its place. The Lean library of the project proves the case of characteristic $0$ (Proposition 5.2.2), the case of a perfect field (Theorem 1.8.17) and the case of an arbitrary field (Theorem 1.9.5).

Now let $A$ be a Dedekind domain whose field of fractions has characteristic $0$. By the criterion of Nagata, it is sufficient to show that each domain $D$ of finite type over $A$ has an element $f \neq 0$ with $D(f) \subseteq \operatorname{Reg}(D)$. Let $\mathfrak{p}$ be the kernel of $A \to D$. If $\mathfrak{p} \neq 0$, then $\mathfrak{p}$ is maximal, because $A$ has dimension at most $1$. Then $D$ is of finite type over the field $A/\mathfrak{p}$, and Theorem 1.9.4 gives $f$. If $\mathfrak{p} = 0$, then $A \subseteq D$. Let $x_1, \dots, x_m$ generate $D$ over $A$, and choose among them a transcendence basis $t_1, \dots, t_n$ of the field of fractions of $D$ over the field of fractions of $A$. The ring $B = A[t_1, \dots, t_n]$ is a polynomial ring over $A$. Thus $B$ is regular and integrally closed, and its field of fractions has characteristic $0$. Each $x_i$ is algebraic over $B$, so there is $g \neq 0$ in $B$ such that each $x_i$ is integral over $B_g$. Then $D_g$ is finite over $B_g$, and Theorem 1.8.8 gives $f \neq 0$ in $D_g$ with $D_g(f) \subseteq \operatorname{Reg}(D_g)$. A power of $g$ times $f$ is an element of $D$ with the required property. The proof does not apply in characteristic $p$, because Theorem 1.8.8 needs the separability of the field extension.

### Universally catenary rings

**Definition 5.2.4.** A Noetherian ring $A$ is *catenary* if, for each pair of primes $\mathfrak{p} \subseteq \mathfrak{q}$ of $A$, all the maximal chains of primes from $\mathfrak{p}$ to $\mathfrak{q}$ have the same length. It is *universally catenary* if each finitely generated $A$-algebra is catenary.

A quotient of a catenary ring is catenary, and a localization of a catenary ring is catenary, because the primes of $A/I$ and of $S^{-1}A$ are primes of $A$ with the same order. A quotient of a universally catenary ring $A$ is universally catenary, because a finitely generated $A/I$-algebra is a finitely generated $A$-algebra. A localization $S^{-1}A$ of a universally catenary ring $A$ is universally catenary. Indeed, a finitely generated $S^{-1}A$-algebra has the form $C = S^{-1}A[X_1, \dots, X_m]/J$. Let $J_0$ be the inverse image of $J$ in $A[X_1, \dots, X_m]$ and let $C_0 = A[X_1, \dots, X_m]/J_0$. Then $S^{-1}J_0 = J$, because each element of $J$ is a fraction $g/s$ with $g \in J_0$ and $s \in S$. Localization is exact, so $C = S^{-1}C_0$. The ring $C_0$ is a finitely generated $A$-algebra, so it is catenary, and its localization $C$ is catenary.

**Theorem 5.2.5.** A Cohen-Macaulay ring is universally catenary. In particular, a regular ring is universally catenary.

Lean: `Singularity.Algebra.isCatenary_of_krullDimLE_one`, `Singularity.Algebra.isCatenary_of_isDedekindDomain` (catenary in dimension at most 1), `Singularity.Algebra.isCatenary_of_hasHeightDimFormula` (a Noetherian ring whose local rings satisfy $\operatorname{ht} \mathfrak{p} + \dim R/\mathfrak{p} = \dim R$ is catenary), `Singularity.Algebra.IsRegularRing.isUniversallyCatenary_of_hasHeightDimFormula` (a regular ring is universally catenary if each regular local ring satisfies this formula). For a Noetherian local ring, `Singularity.Algebra.length_eq_length_of_isRegular_of_maximal` (two maximal regular sequences in the maximal ideal have the same length, the depth), `Singularity.Algebra.depth_le_ringKrullDim_quotient_of_isAssociatedPrime` ($\operatorname{depth} M \le \dim R/\mathfrak{p}$ for each associated prime $\mathfrak{p}$ of $M$) and `Singularity.Algebra.mem_minimalPrimes_of_depth_eq` (if $\operatorname{depth} R = \dim R$, then each associated prime of $R$ is minimal). Then `Singularity.Algebra.hasHeightDimFormula_of_depth_eq` (a Noetherian local ring with $\operatorname{depth} R = \dim R$ satisfies the formula), `Singularity.Algebra.depth_eq_ringKrullDim_of_isRegularLocalRing` (a regular local ring has $\operatorname{depth} R = \dim R$), and `Singularity.Algebra.IsRegularRing.isUniversallyCatenary` (a regular ring is universally catenary, with no hypothesis). The proof in Lean uses induction on $\dim R$ and an $R$-regular element in $\mathfrak{p}$, and does not use the localization of depth. The statement that a polynomial ring over a Cohen-Macaulay ring is Cohen-Macaulay is not in Lean yet.

This is [Mat, Section 17]. The proof shows that a Cohen-Macaulay local ring is catenary, and that a polynomial ring over a Cohen-Macaulay ring is Cohen-Macaulay. A regular local ring is Cohen-Macaulay, because its maximal ideal is generated by a regular sequence of length equal to the dimension (Theorem 1.5.3). A field is regular, so it is universally catenary. This says that all the maximal chains of primes between two primes of an algebra of finite type over a field have the same length.

**Proposition 5.2.6.** A complete Noetherian local ring is universally catenary.

Lean: `Singularity.Algebra.isUniversallyCatenary_of_perfectField_residueField` (the statement for a perfect residue field), `Singularity.Algebra.isUniversallyCatenary_of_charZero_residueField` (a residue field of characteristic $0$), `Singularity.Algebra.isUniversallyCatenary_of_charP_residueField` (a perfect residue field of characteristic $p$, which contains the case of mixed characteristic), `Singularity.Algebra.isRegularLocalRing_mvPowerSeries_of_field` and `Singularity.Algebra.isRegularLocalRing_mvPowerSeries_wittVector` (the rings $\kappa[[X_1, \dots, X_n]]$ and $W(\kappa)[[X_1, \dots, X_n]]$ are regular), `Singularity.Algebra.IsUniversallyCatenary.of_surjective` (the last step of the proof). The case of a residue field of characteristic $p$ that is not perfect is not in Lean yet, because the Cohen ring of a field that is not perfect is not in Lean yet.

*Proof.* Let $(R, \mathfrak{m}, \kappa)$ be a complete Noetherian local ring. If $R$ contains a field, then $R$ is a quotient of $\kappa[[X_1, \dots, X_e]]$ by Corollary 4.4.8. Otherwise $R$ is a quotient of $C[[X_1, \dots, X_n]]$, where $C$ is a Cohen ring, by Theorem 4.4.9. In both cases $R$ is a quotient of a regular local ring $S$: the ring $\kappa[[X_1, \dots, X_e]]$ is regular by Corollary 4.3.4, and $C[[X_1, \dots, X_n]]$ is regular because its maximal ideal $(p, X_1, \dots, X_n)$ has $n + 1$ generators and its dimension is $n + 1$. By Theorem 5.2.5, $S$ is universally catenary, so its quotient $R$ is universally catenary. $\square$

A Noetherian local ring need not be catenary. Nagata constructed Noetherian local domains that are not catenary, and Noetherian local domains that are catenary but not universally catenary [Nag62, Appendix]. Such a ring is not a quotient of a regular local ring, by Theorem 5.2.5.

### Excellent rings

**Definition 5.2.7.** A Noetherian ring $A$ is *quasi-excellent* if it is a G-ring and it is J-2. It is *excellent* if, in addition, it is universally catenary.

Node: SG00000030 · Lean: `Singularity.Algebra.IsQuasiExcellent`, `Singularity.Algebra.IsExcellent`, `Singularity.Algebra.IsQuasiExcellent.isJ1`

The conditions are local in a weak sense. A G-ring is defined by its local rings, and the regular locus and the chains of primes are defined by the primes. The next theorem gives the main examples. It is due to Grothendieck.

**Theorem 5.2.8 (Grothendieck).**

1. A field, a complete Noetherian local ring, and a Dedekind domain whose field of fractions has characteristic $0$ are excellent. In particular, $\mathbb{Z}$ is excellent.
2. Each localization and each finitely generated algebra of an excellent ring is excellent. The same holds for quasi-excellent rings.

Lean: `Singularity.Algebra.isExcellent_of_field` (part 1 for a field), `Singularity.Algebra.isUniversallyCatenary_of_isDedekindDomain` (a Dedekind domain is universally catenary), `Singularity.Algebra.isGRing_of_isDedekindDomain_of_isFractionRing`, `Singularity.Algebra.isJ1_of_isDedekindDomain` (part 1 for a Dedekind domain, the G-ring and J-1 properties), `Singularity.Algebra.IsExcellent.isJ2_of_finiteType`, `Singularity.Algebra.IsExcellent.isUniversallyCatenary_of_finiteType` (two properties of part 2), `Singularity.Algebra.IsExcellent.quotient`, `Singularity.Algebra.IsQuasiExcellent.quotient` (part 2 for a quotient), `Singularity.Algebra.IsExcellent.of_isLocalization`, `Singularity.Algebra.IsQuasiExcellent.of_isLocalization` (part 2 for a localization), `Singularity.Algebra.IsExcellent.of_finiteType` (part 2 for a finitely generated algebra that is a G-ring). Part 1 for a complete local ring, the J-2 property of a Dedekind domain in part 1, and the G-ring property of a finitely generated algebra in part 2, are not in Lean yet.

For the proof see [EGA4-7, Section 7.8] and [Mat, Section 32]. Part 1 combines Theorem 5.1.7, Proposition 5.1.6, Theorem 5.2.3, Theorem 5.2.5 and Proposition 5.2.6. For example, a Dedekind domain is regular, so it is universally catenary by Theorem 5.2.5. Part 2 for the G-ring property is Theorem 5.1.7. For the J-2 property it follows from the definition, since a finitely generated algebra over a finitely generated $A$-algebra is a finitely generated $A$-algebra, and the same holds for the universally catenary property. A localization $S^{-1}A$ is not a finitely generated $A$-algebra in general, so for localizations one needs more work.

**Corollary 5.2.9.** Let $A$ be a ring of finite type over a field, over $\mathbb{Z}$ or over a complete Noetherian local ring, or a localization of such a ring. Then $A$ is excellent. In particular, the local ring of a variety at a point is excellent.

Lean: `Singularity.Algebra.isJ2_of_finiteType_field` (the J-2 property over a field), `Singularity.Algebra.isJ2_of_finiteType_isDedekindDomain` (the J-2 property over a Dedekind domain of characteristic $0$, for example $\mathbb{Z}$), `Singularity.Algebra.isUniversallyCatenary_of_finiteType_field`, `Singularity.Algebra.isUniversallyCatenary_of_finiteType_int`, `Singularity.Algebra.isUniversallyCatenary_of_finiteType_complete` (universal catenarity over a field, over $\mathbb{Z}$, and over a complete Noetherian local ring with a perfect residue field), `Singularity.Algebra.isUniversallyCatenary_of_isLocalization_finiteType_field` (universal catenarity of a localization, over a field). The G-ring property, and the J-2 property over a complete local ring, are not in Lean yet.

*Proof.* This follows from Theorem 5.2.8. $\square$

The part of Corollary 5.2.9 that this volume proves is the following. Let $k$ be a field and let $A$ be of finite type over $k$. Then $A$ is J-2 by Theorem 1.9.5, because a finitely generated $A$-algebra is of finite type over $k$. If $k$ has characteristic $0$, then the formal fibres of the local rings of $A$ are geometrically regular as soon as they are regular, by Proposition 5.1.2. The regularity of these formal fibres is the content of Theorem 5.1.7, part 2, and we do not prove it.

### Notes and references

Excellent rings are due to Grothendieck [EGA4-7, Section 7.8], who called them "anneaux excellents". Matsumura gives an account in [Mat, Section 32]. The J-2 property is the name of Matsumura; Grothendieck states it in the form that the regular locus is open for each finitely generated algebra. Nagata studied the same class of rings under another name, and he gave the examples of bad Noetherian rings in [Nag62, Appendix]. Matsumura treats the chain conditions on prime ideals, with the theorems of Ratliff on universally catenary rings, in [Mat, Section 31].
