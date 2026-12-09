---
title: Resolution theorems of other authors
nodes: [SG0V10A701, SG0V10A702, SG0V10A703]
sources: [Lip78, CJS20, CP08, CP09, CP19, Abh56s, Abh66, Cut09, Hir64, Moh87, dJ96, ILO14, Tem17, Zar40, KK05, KK09, Tem13, Gab04, KKMS, HPPS21]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Resolution theorems of other authors

The book proves its main theorem in every dimension from Statements M, F, C and P and a positive answer to Question 8.4.3. In dimensions two and three some of these hypotheses are known to hold by the theorems of Lipman, Cossart, Jannsen and Saito, and Cossart and Piltant, and Section 22.3 derives them from those theorems. The first three entries are the results used there. The table at the end lists the other theorems on resolution and local uniformization that the book reports; they describe the state of the subject and no proof in the book depends on them.

**A.7.1 (resolution of excellent surfaces).** Every reduced excellent Noetherian scheme of dimension at most two has a resolution: a proper birational morphism from a regular scheme that is an isomorphism over the regular locus.

Node: SG0V10A701 · Lean: `Singularity.LipmanSurfaceResolution`

Lean: stated for varieties over a field, as the named input `Singularity.LipmanSurfaceResolution`.

*Reference:* [Lip78]; for surfaces over an algebraically closed field, first [Abh56s]; a canonical form is in [CJS20]. *Used in:* Theorem 1.5.2, Corollary 17.2.14, Propositions 22.3.2 and 22.3.4 and Corollary 22.3.5; Sections 17.2 and 22.3. The introduction to Chapter 13 and Sections 17.3, 18.4, 20.4, 22.1, 23.3, 25.1 and 25.2 mention it in discussions.

**A.7.2 (embedded resolution on regular surfaces and threefolds).** (a) Let $X$ be a regular excellent scheme of dimension two and $D \subseteq X$ a closed subset of dimension at most one. There is a proper birational morphism $X' \to X$, a composite of blowups of closed points, with $X'$ regular and the preimage of $D$, with its reduced structure, an snc divisor.

(b) Let $X$ be a regular excellent scheme of dimension three and $D \subseteq X$ a reduced divisor. There is a proper birational morphism $X' \to X$ with $X'$ regular that is an isomorphism over $X \setminus D$ and such that the preimage of $D$, with its reduced structure, is an snc divisor.

Node: SG0V10A702 · Lean: in parts, below

Lean: part (a), for integral varieties over a field, is stated as the named input `Singularity.EmbeddedResolutionOfCurves`, and it is proved, `Singularity.embeddedResolutionOfCurves`, by induction on a measure of the bad closed points, `Singularity.exists_isSncDivisor_of_isBlowupSequence`: blow up a bad closed point until the preimage of $D$, with its reduced structure, is an snc divisor. Lean takes $X$ integral and of finite type over a field, which is excellent, and $D \ne X$, which for such $X$ of dimension two means that $D$ has dimension at most one; this is the case that Section 22.3 uses, and Propositions 22.3.2 and 22.3.4, Corollary 22.3.5 and the cases $n = 2$ and $n = 3$ of Theorems 22.1.1 and 22.1.3 use the proof, so part (a) is not a hypothesis there. Part (b), for integral varieties over a field and without the condition that $X' \to X$ is an isomorphism over $X \setminus D$, is stated as the named input `Singularity.EmbeddedResolutionOfDivisors`.

*Reference:* (a) [CJS20, Theorem 0.3 and Corollary 0.4]; (b) [CJS20, Corollary 0.4]. *Used in:* (a) in Propositions 22.3.2 and 22.3.4 and Corollary 22.3.5, (b) in Corollary 17.2.14 and Remark 22.3.3; Section 22.3. The introduction to Chapter 13 and Sections 17.3, 20.4, 22.1 and 25.1 mention it in discussions.

**A.7.3 (resolution of threefolds).** Every reduced separated scheme of finite type and of dimension at most three over a field of characteristic $p > 0$ has a resolution, and so does every reduced quasi-excellent scheme of dimension three.

Node: SG0V10A703 · Lean: `Singularity.ThreefoldResolution`

Lean: the first part, for varieties over a field, is stated as the named input `Singularity.ThreefoldResolution`.

*Reference:* [CP08] and [CP09] over fields $k$ with $[k : k^p] < \infty$, [CP19] in general; for $k$ algebraically closed and $p > 5$, first [Abh66], with a shorter proof in [Cut09]. *Used in:* Theorem 1.5.4, Corollary 17.2.14 and Remark 22.3.3; Section 22.3. The introduction to Chapter 13 and Sections 18.4, 20.4, 22.1, 23.3 and 25.1 mention it in discussions.

**A.7.4 (results reported and not used).** The following theorems are stated in the text with references and without proof. No proof in the book depends on them.

| In the text | Result | Reference |
|---|---|---|
| Theorem 1.3.5 | resolution, embedded resolution and principalization in characteristic zero | [Hir64] |
| Proposition 1.4.6 | Moh's bound for the increase of the order after a blowup | [Moh87] |
| Theorems 1.5.5 and 24.5.2 | de Jong's alterations | [dJ96, Theorem 4.1] |
| Theorems 1.5.6 and 24.5.3 | Gabber's alterations of degree prime to $\ell$ | [ILO14] |
| Theorems 1.5.7 and 24.5.4 | Temkin's alterations of $p$-power degree over a perfect field | [Tem17] |
| Theorem 1.5.9(1) | local uniformization in characteristic zero | [Zar40] |
| Theorems 1.5.9(2) and 24.6.2 | local uniformization of Abhyankar valuations | [KK05], see A.4.4 |
| Theorem 1.5.9(3) | local uniformization after a finite extension | [KK09] |
| Theorems 1.5.9(4) and 24.6.1 | local uniformization after a purely inseparable extension | [Tem13] |
| Theorem 24.7.3 | local uniformization in transcendence degree three | [CP08], [CP09], [CP19] |
| Theorem 6.5.7 | a multiple of every lattice polytope has a unimodular triangulation (Knudsen, Mumford and Waterman) | [KKMS, Chapter III], [HPPS21] |
| Section 3.4 | an F-finite Noetherian ring is a quotient of a regular F-finite ring | [Gab04, Remark 13.6] |
