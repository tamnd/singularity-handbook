---
title: Notes
nodes: []
sources: [EGA4, Stacks, Mac39, Mat, Lan02, Pop86, Sil09, Har, Tem13, Lip78, CP19]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Notes

**Fields of definition and descent.** That a scheme of finite presentation over a field is defined over a subfield containing finitely many coefficients, and that its properties descend, is part of Grothendieck's theory of limits and of fpqc descent [EGA4, Sections 2, 6 and 8]. Proposition 23.1.3 uses it in the form of [Stacks, Tags 01ZM, 02KU and 00P3]. The behaviour of regularity under base change along a separable field extension is the statement that such an extension is a regular ring map [Stacks, Tag 07EQ], combined with the ascent and descent of regularity along flat local maps with regular fibres [Mat, Theorem 23.7]. Example 23.1.5 is the standard example of a regular scheme over an imperfect field that becomes singular after an inseparable extension of the ground field.

**Separability and $p$-bases.** The definition of separability by linear disjointness and the criterion of Theorem 3.2.7 are due to Mac Lane [Mac39]; textbook accounts are in [Mat, Section 26] and [Lan02, Chapter VIII]. The transitivity and the passage to subextensions in Lemma 23.1.2, and the coefficient lemma 23.1.2(c), are consequences of Mac Lane's criterion. Proposition 23.2.7(3) is Mac Lane's theorem that separably generated extensions are separable, in the form of Corollary 3.2.10.

**The hull, the closure and the class (FU).** The separable hull $C_K(S)$ of Section 23.1, the closure $K_{B_0}$ of Section 23.2, the class (FU), the reduction to own-hull fields (Proposition 23.3.2) and the field of Theorem 23.3.3 are the method of this book. The point of the closure is that it turns the existential definition of class (FU) into a formula (Corollary 23.2.5); the point of the hull is that it is the smallest separably placed field of definition containing a given set of coefficients, and that it is countable when the set is.

**Necessity of the hypotheses.** Theorem 23.2.2 needs the subfield $K_0$ to be separably placed: Example 23.1.5 shows that a regular scheme over a non-separably placed subfield can acquire singularities after base change. It needs $K_0$ to be F-finite only because the hypothesis $\mathrm{Res}_n$ is available over F-finite fields; finitely generated subfields, which are F-finite, do not suffice (Proposition 23.2.9). The class (FU) is not all fields (Theorem 23.3.3), and for fields outside it the descent step itself fails for some smooth curves (Proposition 23.3.5). Whether resolution itself fails over such fields is Question 23.3.8.

**Popescu's theorem.** Popescu proved that a regular homomorphism of Noetherian rings is a filtered colimit of smooth algebras [Pop86]; a complete proof is in [Stacks, Tag 07GC]. Proposition 23.2.10 shows that, for the problem of this chapter, regular maps from F-finite rings lead back to the class (FU), so the theorem adds nothing here.

**Elliptic curves.** The Weierstrass equation with prescribed $j$-invariant used in Proposition 23.3.5 and the facts on $j$-invariants are in [Sil09, Sections III.1 and III.3]: a nonsingular Weierstrass cubic over an algebraically closed field is an integral projective curve of genus $1$ [Sil09, Proposition III.3.1(c)], a curve of genus $1$ with a point has a Weierstrass equation [Sil09, Proposition III.3.1(a)], isomorphisms fixing the point at infinity are changes of coordinates [Sil09, Proposition III.3.1(b)], and translations are automorphisms [Sil09, Example III.4.7]. The dimension of $H^0(\Omega^1)$ is computed by flat base change [Har, Proposition III.9.3], and Serre duality identifies it with the genus $\dim H^1(\mathcal O)$ [Har, Corollaries III.7.7 and III.7.12]. These are A.6.8 and A.6.9.

**Small dimensions and other approaches.** Resolution of excellent surfaces is due to Lipman [Lip78] and of quasi-excellent threefolds to Cossart and Piltant [CP19]; [their theorems apply to schemes of finite type over any field, in particular over the fields of Section 23.3, and give a proper birational morphism from a regular scheme, not directly the form of Definition 23.1.1]{.unproved latex-cmd="hbwarn"}. Temkin's inseparable local uniformization [Tem13], discussed in Section 24.6, handles the ground field by passing to a purely inseparable extension, which is a different way around the problem of this chapter: it changes the ground field instead of descending to a subfield.
