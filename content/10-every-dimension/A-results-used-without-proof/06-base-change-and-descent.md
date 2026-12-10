---
title: Base change and descent
nodes: [SG0V10A601, SG0V10A602, SG0V10A603, SG0V10A604, SG0V10A605, SG0V10A608, SG0V10A609]
sources: [Stacks, EGA4, RegSm, Pop86, Sil09, Har]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Base change and descent

Chapter 23 passes from F-finite ground fields to other fields by writing a field as a union of finitely generated subfields and descending schemes and morphisms to one of them. The entries below are the facts about limits, base change and separable field extensions that this uses, together with the comparison of regular and smooth schemes and the facts about elliptic curves used in an example.

**A.6.1 (schemes over a filtered union of rings).** Let $K = \operatorname{colim}_iK_i$ be a filtered colimit of rings and $X$ a scheme of finite presentation over $K$. Then there are an index $i$ and a scheme $X_i$ of finite presentation over $K_i$ with $X \cong X_i \times_{K_i}K$, and morphisms of finite presentation, and finite collections of them, descend in the same way. In particular, if $k \subseteq K$ are fields, a scheme of finite type over $K$ is defined over a subfield of $K$ that is finitely generated over $k$.

Node: SG0V10A601 · Lean: none

Lean: the case of fields is stated as `Singularity.SchemeOverFilteredUnion`, and it is proved for a separated scheme $X$ of finite type over $K$, which covers varieties, as `Singularity.schemeOverFilteredUnion_of_isSeparated`: the models of the charts of a finite affine cover closed under intersections, `Singularity.exists_finite_affine_infClosed`, glue, by `Singularity.exists_isPushout_modelSubring` and `Singularity.exists_finset_isPushout_modelSubring`. The case of an affine scheme is `Singularity.schemeOverFilteredUnion_of_isAffine`, from the algebra version `Singularity.exists_finset_tensor_algEquiv`. The results of Chapter 23 apply A.6.1 only to separated schemes, so they do not take it as a hypothesis in Lean. A.6.1 for a filtered colimit of rings, or for a scheme that is not separated, is not in Lean.

*Reference:* [Stacks, Tag 01ZM]; [EGA4, Section 8], in particular [EGA4, 8.8.2 and 8.10.5]. *Used in:* Proposition 23.1.3; Sections 1.6 and 23.1.

**A.6.2 (properties local for the fpqc topology).** Let $S' \to S$ be faithfully flat and quasi-compact and $X \to S$ a morphism. If $X \times_SS' \to S'$ is separated, of finite type, smooth or proper, then so is $X \to S$.

Node: SG0V10A602 · Lean: `Singularity.FpqcDescentSeparated`, `Singularity.fpqcDescentSeparated_holds`

Lean: separatedness, `Singularity.fpqcDescentSeparated_holds` (`Singularity.isSeparated_descendsAlong`); finite type, through quasi-compactness, `Singularity.quasiCompact_descendsAlong`, and local finite type, which Mathlib gives; smoothness, which Mathlib gives; and properness, `Singularity.isProper_descendsAlong`.

*Reference:* [Stacks, Tags 02KU, 02KZ, 02VL and 02L1]. *Used in:* Sections 23.1 and 23.3.

**A.6.3 (separable extensions are geometrically regular).** Let $K/K_0$ be a field extension. Then $K/K_0$ is separable, that is, $K \otimes_{K_0}K_0^{1/p}$ is reduced, if and only if the ring map $K_0 \to K$ is regular, which means that $K \otimes_{K_0}L$ is regular for every finite extension $L$ of $K_0$. Consequently, if $X$ is a locally Noetherian $K_0$-scheme such that $X_K$ is locally Noetherian and $K/K_0$ is separable, then $X_K \to X$ is flat with regular fibres, and the base change $X_K \to X$ preserves regularity, the singular locus and the snc condition.

Node: SG0V10A603 · Lean: in parts, below

Lean: the consequence for schemes, that the singular locus and the snc condition pull back along the base change, is the named input `Singularity.SeparableGeometricallyRegular`, for $f_0$ locally of finite type over $K_0$, and it is proved, `Singularity.separableGeometricallyRegular_holds`, from `Singularity.separableGeometricallyRegular_of_locallyOfFiniteType`. This is the case that Theorems 1.6.6 and 23.1.4 use. For $X$ and $X_K$ locally Noetherian it is `Singularity.separableGeometricallyRegular_of_isLocallyNoetherian`, from which the case of finite type follows. A first piece of the ring theory is in Lean: a flat local homomorphism of Noetherian local rings with a regular base and a regular closed fibre has a regular target, which gives `Singularity.General.G7GroundField.regularAscent_holds`. For rings more is proved: a local ring essentially of finite type and formally smooth over a field is regular, `Singularity.Algebra.isRegularLocalRing_of_formallySmooth`, regularity ascends along flat formally smooth maps essentially of finite type, `Singularity.Algebra.isRegularLocalRing_of_formallySmooth_of_flat`, and for $K/K_0$ separable, $A$ a $K_0$-algebra such that $A$ and $A \otimes_{K_0}K$ are Noetherian, and a prime $Q$ of $A \otimes_{K_0}K$ over the prime $P$ of $A$, $A_P$ is regular if and only if $(A \otimes_{K_0}K)_Q$ is, `Singularity.Algebra.isRegularLocalRing_localization_tensorProduct_iff`. The statement on fields is proved: $K/K_0$ is separable if and only if $K \otimes_{K_0}L$ is a regular ring for every finite extension $L$ of $K_0$, `Singularity.isTranscendentalSeparable_iff_isGeometricallyRegular`, with the converse proved with no F-finite hypothesis, through the criterion of Mac Lane, `Singularity.isTranscendentalSeparable_of_forall_isReduced_tensorProduct`. That $X_K \to X$ is flat with regular fibres is not stated in Lean.

*Remark (a correction).* Earlier editions stated the consequence for schemes with only $X$ locally Noetherian, and that statement is false. Let $K = K_0(x_1, x_2, \dots)$ be purely transcendental of infinite transcendence degree, so that $K/K_0$ is separable, and let $X = \operatorname{Spec}K$, which is regular. The kernel $\mathfrak p$ of the multiplication map $K \otimes_{K_0}K \to K$ is a prime of $X_K = \operatorname{Spec}(K \otimes_{K_0}K)$, and the maximal ideal $\mathfrak m$ of the local ring $R$ there has $\mathfrak m/\mathfrak m^2 \cong \mathfrak p/\mathfrak p^2 \cong \Omega_{K/K_0}$, with the basis $dx_1, dx_2, \dots$ over $K$. So $\mathfrak m/\mathfrak m^2$ has infinite dimension, $R$ is not Noetherian, and $X_K$ is not regular at $\mathfrak p$, although $X$ is regular. The added hypothesis that $X_K$ is locally Noetherian holds when $X$ is locally of finite type over $K_0$ or $K/K_0$ is finitely generated. The book uses A.6.3 only for $X$ of finite type over $K_0$, so no result of the book changes.

*Reference:* [Stacks, Tags 0322, 07BZ, 07EQ, 0381 and 0382]; [EGA4, Section 6]. Together with A.1.9 this gives the statement on base change. *Used in:* Theorem 23.1.4; Sections 1.6, 23.1 and 23.2.

**A.6.4 (reducedness and dimension under field extension).** Let $E \subseteq K$ be fields. If $A$ is a reduced $E$-algebra and $K/E$ is separable, then $A \otimes_EK$ is reduced. If $A$ is a finitely generated $E$-algebra, then $\dim(A \otimes_EK) = \dim A$.

Node: SG0V10A604 · Lean: in parts, below

Lean: the two claims are stated as `Singularity.ReducedBaseChangeSeparable` and `Singularity.KrullDimBaseChangeField`, and both are proved. The first, reducedness under a separable extension, is `Singularity.reducedBaseChangeSeparable_holds`, through a separating transcendence basis. The second, $\dim(A \otimes_EK) = \dim A$, is `Singularity.krullDimBaseChangeField_holds`, by Noether normalization through `Singularity.ringKrullDim_tensorProduct_eq`.

*Reference:* [Stacks, Tag 030U] and [Stacks, Tag 00P3]. *Used in:* Proposition 23.1.3 and Theorem 23.1.4; Sections 23.1 and 23.3.

**A.6.5 (blowups and flat base change).** Let $X$ be a scheme, $J$ a quasi-coherent ideal of finite type on $X$ and $X' \to X$ a flat morphism. Then $\operatorname{Bl}_{J\mathcal O_{X'}}X' \cong \operatorname{Bl}_JX \times_XX'$.

Node: SG0V10A605 · Lean: in parts, below

Lean: stated for locally Noetherian schemes as `Singularity.BlowupFlatBaseChange`, and proved there, from Theorem 6.1.3(3), as `Singularity.blowupFlatBaseChange_holds`. The case of a scheme that is not locally Noetherian is not in Lean.

*Reference:* [Stacks, Tag 0805]. The text also states this as part of Theorem 6.1.3. *Used in:* Theorem 23.1.4; Sections 7.6 and 23.1.

**A.6.6 (Popescu's theorem).** A regular homomorphism of Noetherian rings is a filtered colimit of smooth ring homomorphisms.

*Reference:* [Pop86], [Stacks, Tag 07GC]. *Used in:* Section 23.2, in a remark on why the reduction to F-finite fields does not reach all fields; no proof uses it.

**A.6.7 (regular and smooth).** A scheme locally of finite type over a perfect field $k$ is smooth over $k$ if and only if it is regular. Over every field, a scheme smooth over $k$ is regular.

*Reference:* [RegSm]. *Used in:* Sections 1.1, 1.3, 1.6, 22.2 and 25.1.

**A.6.8 (curves over an algebraically closed field).** Let $\bar k$ be an algebraically closed field.

(a) A connected scheme of finite type over $\bar k$ is geometrically connected. More generally, a connected scheme over a field $k$ with a $k$-rational point is geometrically connected.

(b) A proper scheme of dimension one over $\bar k$ is projective.

(c) Let $D$ be a proper scheme over $\bar k$ and $\Omega/\bar k$ a field extension. Then $\dim_\Omega H^0(D_\Omega, \Omega^1_{D_\Omega/\Omega}) = \dim_{\bar k}H^0(D, \Omega^1_{D/\bar k})$ and $\dim_\Omega H^1(D_\Omega, \mathcal O) = \dim_{\bar k}H^1(D, \mathcal O_D)$.

(d) Let $D$ be a nonsingular projective curve over $\bar k$, that is, an integral nonsingular projective scheme of dimension $1$ over $\bar k$. The genus of $D$ is $\dim_{\bar k}H^1(D, \mathcal O_D)$, and Serre duality gives $\dim_{\bar k}H^0(D, \Omega^1_{D/\bar k}) = \dim_{\bar k}H^1(D, \mathcal O_D)$, so the genus is also $\dim_{\bar k}H^0(D, \Omega^1_{D/\bar k})$.

Node: SG0V10A608 · Lean: in parts, below

Lean: the second sentence of (a) is proved, `Singularity.geometricallyConnected_of_connectedSpace_of_section`: the base change to an algebraic closure is connected (`Singularity.connectedSpace_pullback_of_isIntegralHom`), and over an algebraically closed field the spectrum of a field extension is geometrically connected (`Singularity.geometricallyConnected_SpecMap_of_isAlgClosed`). The first sentence of (a) is not in Lean. Parts (b) and (c) are not separate inputs in Lean: the named input for A.6.9(d), `Singularity.GenusOneWeierstrassModel`, takes a proper curve whose genus is $1$ after a base change to a field extension, and so packages (b) and the first equality of (c). Lean does not prove them, and no Lean theorem uses that named input, since Lean proves Proposition 23.3.5 without it. Mathlib has no coherent cohomology, so the genus in Lean is $\dim_kH^0(D, \Omega^1_{D/k})$, `Singularity.genus`, which is the genus of (d) for a nonsingular projective curve by (d). Part (d) is not in Lean.

*Reference:* (a) [Stacks, Tag 04KV]; (b) [Stacks, Tag 0A26]; (c) flat base change [Har, Proposition III.9.3], applied to $\Omega^1_{D/\bar k}$, whose pullback to $D_\Omega$ is $\Omega^1_{D_\Omega/\Omega}$, and to $\mathcal O_D$; (d) [Har, Corollary III.7.7], with the canonical sheaf as dualizing sheaf by [Har, Corollary III.7.12]. *Used in:* Section 23.3.

**A.6.9 (Weierstrass equations).** Let $F$ be a field.

(a) For $j \in F$ with $j \ne 0, 1728$, the curve $W(j)$ with affine equation $y^2 + xy = x^3 - \frac{36}{j - 1728}x - \frac{1}{j - 1728}$ has discriminant $\Delta = j^2/(j - 1728)^3$ and $j$-invariant $j$.

(b) A Weierstrass equation with $\Delta \ne 0$ defines a nonsingular plane cubic. Two elliptic curves over an algebraically closed field that are isomorphic have the same $j$-invariant.

(c) Let $C$ be a nonsingular plane cubic given by a Weierstrass equation over an algebraically closed field $\bar F$. Then $C$ is a curve in the sense of [Sil09], that is, an integral projective scheme of dimension $1$ over $\bar F$; in particular $C$ is connected. Its genus in the sense of [Sil09] is $\dim_{\bar F}H^0(C, \Omega^1_{C/\bar F}) = 1$, which by A.6.8(d) is its genus $\dim_{\bar F}H^1(C, \mathcal O_C)$. Hence $C$ is an elliptic curve with base point the point at infinity.

(d) Let $D$ be a nonsingular projective curve of genus $1$ over an algebraically closed field, and $O$ a point of $D$. Then $D$ is isomorphic to the curve of a Weierstrass equation, by an isomorphism carrying $O$ to the point at infinity.

(e) An isomorphism between the curves of two Weierstrass equations over an algebraically closed field that carries the point at infinity to the point at infinity is a change of Weierstrass coordinates.

(f) A translation of an elliptic curve is an automorphism of the underlying curve.

Node: SG0V10A609 · Lean: in parts, below

Lean: (a) is `Singularity.isElliptic_weierstrassJ`, `Singularity.weierstrassJ_Δ` and `Singularity.weierstrassJ_j`. For part (b), a Weierstrass equation with $\Delta \ne 0$ defines a nonsingular cubic by `WeierstrassCurve.Affine.equation_iff_nonsingular_of_Δ_ne_zero`, and $j$ does not change under a change of Weierstrass coordinates by `WeierstrassCurve.variableChange_j`, both in Mathlib, the second used as `Singularity.j_eq_of_variableChange_map`; that isomorphic curves have the same $j$-invariant is not stated in Lean, though for the curves of two Weierstrass equations with $\Delta \ne 0$ over an algebraically closed field it follows from `Singularity.functionFieldAlgEquivOfIso`, `Singularity.exists_variableChange_of_functionField_algEquiv` and `WeierstrassCurve.variableChange_j`. Part (c), in the form that $C$ is integral of dimension $1$ with $\dim_{\bar F}H^0(C, \Omega^1_{C/\bar F}) = 1$, part (d), for a smooth proper curve whose genus $\dim H^0(\Omega^1)$ is $1$ after a base change to a field extension, so that it packages A.6.8(b) and the first equality of A.6.8(c), part (e), and part (f), in the form that some automorphism over $F$ carries a given rational point to the point at infinity, are stated as the named inputs `Singularity.WeierstrassGenusOneCurve`, `Singularity.GenusOneWeierstrassModel`, `Singularity.WeierstrassIsoVariableChange` and `Singularity.WeierstrassTranslation`. [Parts (c) to (f) stay cited: Lean does not prove them.]{.unproved latex-cmd="hbwarn"} No Lean theorem takes these named inputs: Lean proves Proposition 23.3.5 without them, by comparing $j$-invariants (see there). The point at infinity is `Singularity.weierstrassInfinity`.

*Reference:* (a) [Sil09, proof of Proposition III.1.4(c)]; (b) [Sil09, Proposition III.1.4(a) and (b)]; (c) [Sil09, Proposition III.3.1(c)], where a curve is a projective variety of dimension one [Sil09, Chapter II], so irreducible, and the genus $g$ satisfies $\dim_{\bar F}H^0(C, \Omega^1_{C/\bar F}) = g$ [Sil09, Theorem II.5.4(a)]; the cubic is irreducible because a reducible plane cubic is singular where its components meet; (d) [Sil09, Proposition III.3.1(a)]; (e) [Sil09, Proposition III.3.1(b)]; (f) [Sil09, Example III.4.7]. *Used in:* Section 23.3.
