---
title: Commutative algebra
nodes: [SG0V10A10G, SG0V10A10J]
sources: [Kunz69, Kunz76, Coh46, Mat, Mac39, EGA4, EGA2, Eis95, Stacks, HS, ZS2]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Commutative algebra

Rings are commutative and Noetherian unless the contrary is said, and $p$ is a prime. The first three entries are the theorems of Kunz and Cohen on rings of characteristic $p$ and complete local rings. The rest concern separability, excellence, flatness and étale maps.

**A.1.1 (Kunz's regularity criterion).** A Noetherian ring $A$ of characteristic $p$ is regular if and only if its Frobenius endomorphism $F_A \colon A \to A$, $a \mapsto a^p$, is flat.

*Reference:* [Kunz69, Theorem 2.1]. *Used in:* Theorem 3.4.3; Section 3.4.

**A.1.2 (Kunz's excellence theorem).** Every F-finite Noetherian ring of characteristic $p$ is excellent.

Lean: proved, as Theorem 3.4.5, `Singularity.Algebra.kunzExcellence`, so this is no longer a cited input of the Lean proofs: an F-finite Noetherian ring of characteristic $p$ is excellent, `Singularity.Algebra.isExcellent_of_isFFinite`, with no cited input. The book still cites [Kunz76] for it.

*Reference:* [Kunz76, Theorem 2.5]. *Used in:* Theorem 3.4.5; Sections 3.4, 6.2 and 22.1, and through A.1.7 wherever the regular locus or the normalization of a scheme of finite type over an F-finite field or ring is used.

**A.1.3 (Cohen's structure theorem).** Let $(A, \mathfrak m, \kappa)$ be a complete Noetherian local ring that contains a field.

(a) $A$ has a coefficient field, that is, a subfield $C$ that maps isomorphically onto $\kappa$. If $C$ is a coefficient field and $\mathfrak m = (x_1, \dots, x_m)$, then $C[[X_1, \dots, X_m]] \to A$, $X_i \mapsto x_i$, is surjective.

(b) If $A$ is regular of dimension $m$ and $x_1, \dots, x_m$ is a regular system of parameters, this map is an isomorphism for every coefficient field $C$, so $A \cong \kappa[[X_1, \dots, X_m]]$.

*Reference:* [Coh46]; [Mat, Theorem 28.3] for the existence of coefficient fields, and [Mat, Sections 28 and 29] for the rest. In characteristic $p$ the existence of a coefficient field is also proved in the text, as Theorem 3.5.3(a). *Used in:* Theorem 3.5.2; Sections 3.4, 3.5, 4.4, 7.2, 7.5, 9.1, 16.4, 17.6, 18.4 and 19.2.

**A.1.4 (separating transcendence bases).** Let $K/k$ be a finitely generated field extension. If $K/k$ is separable, it has a separating transcendence basis: a transcendence basis $t_1, \dots, t_n$ such that $K/k(t_1, \dots, t_n)$ is finite separable. In particular this holds whenever $k$ is perfect.

*Reference:* [Mac39]; [Mat, Theorem 26.2] and [Mat, Section 26]. *Used in:* Proposition 13.4.2 and Theorem 20.4.1; Sections 13.4, 17.1 and 20.4. Section 3.2 mentions the result and does not use it.

**A.1.5 (differentials of a field extension).** Let $K/k$ be a finitely generated field extension. Then $\dim_K\Omega_{K/k} \ge \operatorname{trdeg}_kK$, with equality if and only if $K/k$ is separably generated. If $W_1, \dots, W_s$ is a separating transcendence basis of $K/k$, then $dW_1, \dots, dW_s$ is a basis of $\Omega_{K/k}$.

*Reference:* [Eis95, Corollary 16.17(a)] for the inequality and the case of equality; [Eis95, Theorem 16.14] for the basis. *Used in:* Lemma 13.3.3; Section 13.3.

**A.1.6 (separable extensions are $0$-smooth).** A separably generated field extension $\kappa/k$ is $0$-smooth. Consequently, for a local $k$-algebra $(R, \mathfrak m_R, \kappa)$ whose residue field is separably generated over $k$, the second fundamental sequence
$$0 \to \mathfrak m_R/\mathfrak m_R^2 \to \Omega_{R/k} \otimes_R \kappa \to \Omega_{\kappa/k} \to 0$$
is exact.

*Reference:* [Mat, Theorem 26.9] for the first statement; the second then follows from [Mat, Theorem 25.2]. *Used in:* Lemma 13.3.3; Section 13.3.

**A.1.7 (quasi-excellent schemes).** Let $X$ be a quasi-excellent Noetherian scheme.

(a) The regular locus $\operatorname{Reg} X$ is open in $X$.

(b) If $X$ is reduced, its normalization $\tilde X \to X$ is finite.

(c) Every scheme of finite type over $X$ is quasi-excellent.

In particular every scheme of finite type over a field, and every scheme of finite type over an F-finite Noetherian ring (by A.1.2), has these properties. For schemes of finite type over a field, (b) is the classical finiteness theorem of Emmy Noether.

Lean: for rings of finite type over an F-finite Noetherian ring of characteristic $p$, which are F-finite, (b) follows from `Singularity.Algebra.isNagataRing_of_isFFinite`, with no cited input, and the openness of the regular locus in (a) from `Singularity.Algebra.isJ2_of_isFFinite`.

*Reference:* [EGA4, Scholie 7.8.3], [Mat, Section 32]. For Noether's theorem, [Eis95, Corollary 13.13]. *Used in:* Theorem 6.2.4; Sections 1.1, 3.4, 6.2, 7.3, 8.1, 8.2, 12.2, 22.1 and 22.3.

**A.1.8 (miracle flatness).** Let $(A, \mathfrak m_A) \to (B, \mathfrak m_B)$ be a local homomorphism of Noetherian local rings, with $A$ regular and $B$ Cohen-Macaulay. If $\dim B = \dim A + \dim B/\mathfrak m_AB$, then $B$ is flat over $A$.

*Reference:* [Mat, Theorem 23.1]. *Used in:* Lemma 13.3.3; Section 13.3.

**A.1.9 (regularity and flat local homomorphisms).** Let $(A, \mathfrak m_A) \to (B, \mathfrak m_B)$ be a flat local homomorphism of Noetherian local rings.

(a) If $B$ is regular, then $A$ is regular.

(b) If $A$ and the closed fibre $B/\mathfrak m_AB$ are regular, then $B$ is regular.

*Reference:* [Mat, Theorem 23.7]; see also [Stacks, Tags 031E and 07NG]. *Used in:* (a) in Proposition 6.4.4; Sections 6.4, 13.3 and 23.1.

**A.1.10 (Serre's criterion).** A Noetherian ring is normal if and only if it satisfies Serre's conditions $(\mathrm R_1)$ and $(\mathrm S_2)$. In particular a Cohen-Macaulay ring, for example a hypersurface, that is regular in codimension one is normal.

*Reference:* [Mat, Theorem 23.8]. *Used in:* Sections 1.5 and 8.2.

**A.1.11 (normality under flat maps with normal fibres).** Let $A \to B$ be a flat homomorphism of Noetherian rings. If $A$ is normal and the fibre ring $B \otimes_A \kappa(\mathfrak p)$ is normal for every prime $\mathfrak p$ of $A$, then $B$ is normal. In particular a scheme smooth over a normal scheme is normal, and a polynomial ring over a normal Noetherian domain is normal.

*Reference:* [Mat, Theorem 23.9 and the Corollary to it]. *Used in:* Sections 6.2 and 11.1.

**A.1.12 (a criterion for étale maps).** Let $(A, \mathfrak m_A) \to (B, \mathfrak m_B)$ be a flat local homomorphism of Noetherian local rings, essentially of finite type, such that $\mathfrak m_AB = \mathfrak m_B$ and the residue field extension is finite and separable. Then $B$ is essentially étale over $A$.

*Reference:* [EGA4, Théorème 17.6.1]. *Used in:* Lemma 13.3.3; Section 13.3.

**A.1.13 (local structure of étale maps).** Let $A \to B$ be an étale ring homomorphism and $\mathfrak q$ a prime of $B$. Then there is $g \in B \setminus \mathfrak q$ such that $B_g$ is standard étale over $A$: $B_g \cong (A[X]/(G))_h$ with $G \in A[X]$ monic and the derivative $G'$ invertible in $(A[X]/(G))_h$. In particular a local ring that is essentially étale over $A$ is a localization of $A[\theta]$ for an element $\theta$ that is a simple root of a monic polynomial over $A$.

*Reference:* [EGA4, Théorème 18.4.6], [Stacks, Tag 00UE]. *Used in:* Lemma 13.3.3; Sections 13.3 and 21.3.

**A.1.14 (Rees valuations are minimal).** Let $A$ be a quasi-excellent Noetherian domain and $I \neq 0$ an ideal with Rees valuations $v_1, \dots, v_s$. No proper subset of $\{v_1, \dots, v_s\}$ has the property that $f \in \overline{I^n}$ if and only if $v_j(f) \ge n\,v_j(I)$ for all $j$.

*Reference:* [HS, Chapter 10]. *Used in:* Theorem 6.2.8, part 2; Section 6.2. Part 1 of Theorem 6.2.8 is proved in the text.

**A.1.15 (integral closure of graded rings).** Let $A \subseteq B$ be rings graded by $\mathbb N$, with $A$ a graded subring of $B$. Then the integral closure of $A$ in $B$ is a graded subring of $B$.

*Reference:* [HS, Theorem 2.3.2]. *Used in:* Section 12.2.

**A.1.16 (dominating discrete valuation rings).** Let $R$ be a Noetherian local domain that is not a field. Then there is a discrete valuation ring of the fraction field of $R$ that dominates $R$.

Node: SG0V10A10G · Lean: `Singularity.exists_dominating_isDiscreteValuationRing`

Lean: proved, `Singularity.exists_dominating_isDiscreteValuationRing`; a valuation ring that dominates a Noetherian local domain of dimension at most one is discrete by `Singularity.isDiscreteValuationRing_of_krullDimLE_one`. The valuation and the seminorm that the book takes from it are `Singularity.exists_dominating_valuation` and `Singularity.exists_dominating_seminorm`.

*Reference:* [EGA2, (7.1.7)]. *Used in:* Sections 6.2 and 8.2.

**A.1.17 (Zariski's product theorem).** Let $A$ be a two-dimensional regular local ring. A product of integrally closed ideals of $A$ is integrally closed.

*Reference:* [ZS2, Appendix 5]; [HS, Theorem 14.4.4]. *Used in:* Proposition 6.4.6, part 3; Sections 6.4, 12.2 and 12.3.

**A.1.18 (polynomial rings over normal domains).** If $A$ is a normal domain, then every polynomial ring $A[x_1, \dots, x_n]$ and every localization of it is a normal domain.

*Reference:* [Stacks, Tag 00H1]. *Used in:* Proposition 6.4.4, part 3; Section 6.4.

**A.1.19 (excellent rings are Nagata rings).** An excellent ring $A$ is a Nagata ring: $A$ is Noetherian, and for every prime $\mathfrak p$ of $A$ the integral closure of $A/\mathfrak p$ in every finite extension of its fraction field is a finite $A/\mathfrak p$-module. In particular the integral closure of an excellent domain in its fraction field is a finite module, and the normalization of a reduced excellent scheme is finite.

Node: SG0V10A10J · Lean: `Singularity.Algebra.excellent_isNagataRing`

Lean: proved, `Singularity.Algebra.excellentIsNagataRing`, for the statement `Singularity.Algebra.excellent_isNagataRing`, so this is no longer a cited input of the Lean proofs, with Nagata rings `Singularity.Algebra.IsNagataRing` and Japanese rings `Singularity.Algebra.IsJapanese`. The globalization step of Nagata's criterion, which reduces finiteness to the local case, is proved: over a Noetherian ring, a module with a nonzerodivisor $f$ is finite if it is finite after inverting $f$ and finite at every maximal ideal, `Singularity.Algebra.module_finite_of_isSMulRegular_of_forall_isMaximal`. A Noetherian J-2 domain whose localizations at maximal ideals are Japanese is Japanese, `Singularity.Algebra.isJapanese_of_isJ2`, so a quasi-excellent ring whose quotient domains have Nagata completions at their maximal ideals is a Nagata ring, `Singularity.Algebra.IsQuasiExcellent.isNagataRing`. The complete case is proved in characteristic $p$: a complete Noetherian local domain of characteristic $p$ is Japanese, `Singularity.Algebra.isJapanese_of_isAdicComplete_of_charP`, by induction on power series rings with Tate's lemma, so a complete Noetherian local ring of characteristic $p$ is a Nagata ring, `Singularity.Algebra.isNagataRing_of_isAdicComplete_of_charP`. Hence a quasi-excellent ring of characteristic $p$ is a Nagata ring, `Singularity.Algebra.IsQuasiExcellent.isNagataRing_of_charP`. In mixed characteristic a complete Noetherian local domain of characteristic zero whose residue field has characteristic $p$ is finite over a power series ring over a Cohen ring, which is regular, so it is Japanese, `Singularity.Algebra.isJapanese_of_isAdicComplete_of_charP_residueField`. So every complete Noetherian local ring is a Nagata ring, `Singularity.Algebra.isNagataRing_of_isAdicComplete`, every quasi-excellent ring is a Nagata ring, `Singularity.Algebra.isNagataRing_of_isQuasiExcellent`, and in particular every excellent ring. The steps of the proof of the theorem of Nagata [Stacks, Tag 0334] are proved for rings in which a natural number $n$ vanishes, for every $n$, and $n = 0$ is the case of all rings: complete local rings are Nagata rings, `Singularity.Algebra.completeLocalNagataOf_holds`, the local birational case, `Singularity.Algebra.nagataBirationalLocalN1_holds`, the birational case, `Singularity.Algebra.nagataBirationalN1_holds`, and domains generated by one element over a Nagata domain are Japanese, `Singularity.Algebra.nagataAdjoinJapaneseOf_holds` and `Singularity.Algebra.nagataAdjoinJapanese_holds` (tamnd/singularity-lean#3060). With it the first clause of Theorem 6.2.4 is proved: a domain of finite type over a quasi-excellent ring has a finite normalization, `Singularity.finiteNormalizationOverQuasiExcellent`. For an F-finite Noetherian ring of characteristic $p$ the conclusion is proved, `Singularity.Algebra.isNagataRing_of_isFFinite` (Theorem 3.4.5).

*Reference:* [Mat, Section 32], [EGA4, Scholie 7.8.3]. *Used in:* Theorem 1.1.6; Section 1.1.
