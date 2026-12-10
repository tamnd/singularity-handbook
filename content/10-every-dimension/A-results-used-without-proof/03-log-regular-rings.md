---
title: Log regular rings and toric geometry
nodes: [SG0V10A302]
sources: [Kat94, Niz06, ILO14, Ful93, CLS]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Log regular rings and toric geometry

The book works with log regular local rings in the chart form of Definition 9.1.1, which is Kato's definition [Kat94, (2.1)] written with a chart $(Q, e)$. In Kato's language the log structure of a log regular scheme is the sheaf of functions that are units off the boundary [Kat94, (11.6)], so the two definitions describe the same rings. Section 6.3 uses the same notion for a local ring and an ideal $\pi$. The first four entries below are the results of Kato and Nizioł that the book takes from this theory; the last three are facts on monoids, cones and the orbits of a toric variety from toric geometry.

**A.3.1 (Kato's theorem on log regular rings).** Let $R$ be a Noetherian local ring that is log regular for an ideal $\pi$.

(a) $R$ is a normal Cohen-Macaulay domain.

(b) Let $W$ be a scheme of finite type over an F-finite field and $\pi$ a coherent ideal on $W$. The set of points of $W$ at which $W$ is log regular for $\pi$ is open in $W$.

*Reference:* [Kat94, Theorem 4.1] for (a). For (b), [Kat94, (7.1)] shows that the log regular locus is stable under generization; [ILO14, Exposé VI, 1.3] notes that the proof given there is incomplete and refers to Gabber and Ramero for a complete one. [No complete published proof of the openness of the log regular locus in general is known to us, so in that generality it stays a cited input; (b) as stated, over an F-finite field, is proved in Lean (below). No numbered statement of the openness itself was found in Kato or Nizioł; Section 4 of Nizioł treats log blowups.]{.unproved latex-cmd="hbwarn"} *Used in:* Theorem 6.3.5 and Proposition 9.1.2(a), (b); Sections 6.3 and 9.1.

Lean: the statements `Singularity.KatoLogRegularNormal` for (a) and `Singularity.KatoLogRegularLocusOpen` for (b), in characteristic $p$. In characteristic $p$, the setting of this volume, all of (a) is proved: a log regular local ring of characteristic $p$ is a normal Cohen-Macaulay domain, `Singularity.IsLogRegular.isDomain_isIntegrallyClosed_isCohenMacaulay`, with no cited input. In equal characteristic $0$ a log regular local ring is a normal domain, `Singularity.IsLogRegular.isDomain_isIntegrallyClosed_of_charZero`, and Hochster's theorem for the monoid algebra over a field of characteristic $0$ is proved, `Singularity.LogChart.isCohenMacaulayLocalRing_localization_degIdeal_of_charZero`; the Cohen-Macaulay property in equal characteristic $0$ is not yet assembled from it. Kato's theorem in general, including mixed characteristic, stays cited in `Singularity.KatoLogRegularNormal`, which no theorem of the library takes as a hypothesis. All of (b) is proved, for each prime $p$, which covers every F-finite field: `Singularity.katoLogRegularLocusOpen` derives it from A.3.2, `Singularity.katoChartNear`, through `Singularity.katoLogRegularLocusOpen_of_katoChartNear`.

**A.3.2 (charts spread out).** Let $W$ be a normal integral scheme of finite type over an F-finite field and $\pi$ a nonzero coherent ideal on $W$. Let $\mathcal O_{W,x}$ be log regular for $\pi$ with chart $(Q, e)$, let $V_0$ be an open neighbourhood of $x$ on which every $e^a$ with $a \in Q$ is a regular function and $\sqrt{\pi\mathcal O_{V_0}} = \sqrt{e^{a_0}\mathcal O_{V_0}}$ for an interior $a_0 \in Q$, and let $N$ be the log structure on $V_0$ associated with $a \mapsto e^a$. If $(V_0, N)$ is log regular at $z \in V_0$, then $\mathcal O_{W,z}$ is log regular for $\pi$ and every boundary section of $\mathcal O_{W,z}$ has the form $u\,e^a$ with $u$ a unit of $\mathcal O_{W,z}$ and $a \in Q$. The set of such $z$ contains $x$, so if it is open, as in A.3.1(b) for the log structure $N$, there is an open neighbourhood $V$ of $x$ such that every $z \in V$ has these two properties.

Node: SG0V10A302 · Lean: in parts, below

Lean: stated together with the openness of the log regular locus of A.3.1(b) as `Singularity.KatoChartNear`, and proved for each prime $p$, which covers every F-finite field, `Singularity.katoChartNear`: there is an open neighbourhood $V$ of $x$ such that every $z \in V$ has the two properties, which is the form the book uses. Lean has no log structures, so the first claim, at every $z$ at which $(V_0, N)$ is log regular, is not in Lean, and the result is partial in Lean. The proof spreads the chart out to an affine open $V_0$ and localizes it to a face chart at each generization of $x$, Kato (7.1) at the ring level, `Singularity.LogChart.isFaceChart_localization`. The points of $V_0$ with a face chart form a constructible set, `Singularity.Face.isConstructible_goodSet`, which contains every generization of $x$ and so is a neighbourhood of $x$, `Singularity.Face.goodSet_mem_nhds`, and at those points the face chart gives both properties, `Singularity.Face.isFaceChart_of_mem_goodSet`. Off the boundary the proof uses that an F-finite log regular local ring of characteristic $p$ is regular at every prime that contains no $e^a$, `Singularity.LogChart.isRegularLocalRing_localization_of_forall_mono_notMem`, through the regular ring $k[\mathbb Z^r \times \mathbb N^c]$, `Singularity.isRegularRing_torusMonoid`.

*Reference:* by [Kat94, (7.1)], $(V_0, N)$ is log regular at every point of $\operatorname{Spec}\mathcal O_{W,z}$, and [Kat94, (11.6)], applied there, identifies $N$ with the sheaf of functions that are units off $V(\pi)$, the trivial locus of $N$; [Niz06, Proposition 2.6] is the étale form. [The open neighbourhood $V$ rests on the openness of the log regular locus of $(V_0, N)$, for which, as in A.3.1(b), no numbered source was found.]{.unproved latex-cmd="hbwarn"} In the setting of A.3.2 Lean proves the neighbourhood $V$ directly (above). *Used in:* Proposition 9.1.2(a); Sections 9.1, 9.3, 12.1 and 12.3.

**A.3.3 (normalized blowups of boundary ideals).** Let $R = \mathcal O_{W,x}$ be as in A.3.2, log regular for $\pi$ with chart $(Q, e)$. Let $\mathfrak a$ be a coherent ideal on a neighbourhood of $x$ generated at $x$ by boundary sections, and $R'$ the local ring of a point of the normalized blowup $\operatorname{Bl}^\nu_{\mathfrak a}W$ over $x$. Then $R'$ is log regular for $\pi R'$, every boundary section of $R'$ has the form $u\,e^c$ with $u$ a unit of $R'$ and $c \in Q^{\mathrm{gp}}$, and $R'$ is a localization of the subring $R[e^c : c \in Q^{\mathrm{gp}},\ e^c \in R']$ of the function field.

Lean: in characteristic $p$, for $W$ integral and Noetherian with universally finite normalizations locally and normal local rings, as in Proposition 9.1.2(c), proved, `Singularity.katoLogRefinement_of_charP`. In all characteristics it is the cited input `Singularity.KatoLogRefinement`, which no Lean theorem takes as a hypothesis: every use is over a field of characteristic $p$, where it is `Singularity.katoLogRefinement_of_field`.

*Reference:* [Kat94, (10.3)]; the normalized blowup is identified with the log blowup in [Niz06, Proposition 4.3 and Theorem 4.7]. *Used in:* Proposition 9.1.2(c); Sections 9.1, 9.3, 12.1 and 12.3.

**A.3.4 (the toric step).** Let $Y$ be a scheme of finite type over a field $k$ whose connected components are integral, and $\pi$ an invertible ideal on $Y$ such that $Y$ is log regular for $\pi$ at every point of $V(\pi)$ and regular at every other point. Then there is a coherent ideal $I'$ on $Y$, generated near every point by boundary sections, with $\pi \subseteq \sqrt{I'}$, such that $Y' = \operatorname{Bl}^\nu_{I'}Y$ is regular and $V(\pi\mathcal O_{Y'})$ with its reduced structure is an snc divisor in the sense of Definition 8.1.1.

Lean: this is Theorem 12.1.3, stated as `Singularity.ToricResolutionOfLogRegular`, which Lean does not prove. For $Y$ integral, of finite type over an F-finite field of characteristic $p$, Lean proves it with no hypotheses, `Singularity.toricResolutionOfLogRegularCharP`: the fan of $Y$ in the sense of Kato, `Singularity.LogFanData`, exists for $Y$ of finite type over an F-finite field of characteristic $p$ with normal local rings and log regular everywhere, `Singularity.nonempty_logFanData`, and the theorem follows from a fan, `Singularity.toricResolutionOfLogRegularCharP_of_logFanData`.

*Reference:* [Kat94, Sections 9 and 10], [Niz06, Section 5]. The text states the general form, for a Noetherian scheme log regular for $\pi$ at every point, as Theorem 6.5.6, and proves it for a toric variety with its boundary as Corollary 6.5.4. *Used in:* Theorem 12.1.3; Sections 6.5, 12.1, 12.3, 22.1 and 24.3.

**A.3.5 (normal monoid algebras).** Let $Q$ be a finitely generated submonoid of a lattice $\mathbb Z^n$ that is saturated, that is, $Q = Q^{\mathrm{gp}} \cap \sigma$ for a rational polyhedral cone $\sigma$. Then the monoid algebra $k[Q]$ over a field $k$ is a normal domain.

*Reference:* [Ful93, Section 2.1]. For the monoids $S_\sigma$ of Definition 6.4.1, and over a normal domain, this is proved in Proposition 6.4.4, part 3. *Used in:* Section 9.3, in a worked example.

**A.3.6 (rational polyhedral cones).** Let $N$ be a lattice, $M$ its dual, and $\sigma \subseteq N_{\mathbb R}$ a rational polyhedral cone.

(a) The dual cone $\sigma^\vee$ is a rational polyhedral cone and $(\sigma^\vee)^\vee = \sigma$. A closed convex set and a point outside it are separated by a linear form.

(b) $\sigma$ has finitely many faces; each is $\sigma \cap m^\perp$ with $m \in \sigma^\vee \cap M$ and is generated by the generators of $\sigma$ it contains. Faces of faces and intersections of faces are faces, and the relative interior of $\sigma$ is the complement of the union of its proper faces.

(c) $\sigma$ contains no line if and only if $\sigma^\vee$ spans $M_{\mathbb R}$. Such a cone is generated by its rays, each proper face is the intersection of the facets containing it, and $\sigma$ is cut out in its span by the inequalities $n_F \ge 0$, one for each facet $F$, with $n_F \in \sigma^\vee \cap M$ and $F = \sigma \cap n_F^\perp$.

(d) If two rational polyhedral cones $\sigma, \sigma'$ meet in a common face, there is $m \in \sigma^\vee \cap (-\sigma')^\vee \cap M$ with $\sigma \cap m^\perp = \sigma' \cap m^\perp = \sigma \cap \sigma'$.

*Reference:* [Ful93, Section 1.2]; [CLS, Section 1.2]. These are the facts (C1) to (C4) of Section 6.4. *Used in:* Proposition 7.5.4(2); Sections 6.4, 6.5 and 7.5.

**A.3.7 (orbits of a toric variety).** Let $\Sigma$ be a fan in $N_{\mathbb R}$ and $X_\Sigma$ the toric variety over a field $k$. Then $X_\Sigma$ is the disjoint union of the orbits $O(\tau)$ of the torus, one for each $\tau \in \Sigma$, and $O(\tau)$ has dimension $n - \dim\tau$. The closure of $O(\tau)$ is the closed set $V(\tau)$ of Proposition 6.4.4, part 5; it is irreducible of codimension $\dim\tau$ and is the union of the orbits $O(\tau')$ with $\tau \subseteq \tau'$. If every cone of $\Sigma$ is regular, the complement of the torus is an snc divisor whose components are the $V(\rho)$ for the rays $\rho$ of $\Sigma$, and its strata are the $V(\tau)$ with $\tau \ne 0$.

*Reference:* [Ful93, Section 3.1]. *Used in:* Proposition 7.5.4(3); Section 7.5.
