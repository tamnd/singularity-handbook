---
title: "The open targets"
nodes: []
sources: [Cos87, CP08, CP09, Pos24, CJS20, Gow05, BenV13, KM16, Wlo22, AS22]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The open targets

This section states the sub-targets of G10 that are in Lean, and it gives the status of each one. The Lean statements are in the file `Singularity/General/G10Invariants/Statements.lean` of singularity-lean. All of them are on main, not yet in a release. Each statement assumes a perfect field $k$ of characteristic $p$, a regular variety $Y$ over $k$ of dimension at most $n$, a divisor $E$ with simple normal crossings, and a function $f$ on $Y$ that is not a $p$-th power on any open set (`IsNowherePthPower`). For $f = g$ in the equation $z^p + g = 0$, the log-Jacobian ideal $\Theta_E(f)$ is the ideal of Section 10.3 and Section 10.4.

| Target | Lean statement | Status |
| --- | --- | --- |
| G10.1, $\mathrm{IB}_n$ | `CossartIBInDim` | known for $n \le 3$, open for $n \ge 4$ |
| G10.2, log-Jacobian theory | not stated as one proposition | parts proved (Section 10.3) |
| G10.3, the containment | `ContainmentInDim` | proved on paper (Section 10.4), not in Lean |
| G10.4, the toroidal end case | not stated | open |
| G10.5, the monomial case | `MonomialCaseInDim` | known for $n \le 3$, open for $n \ge 4$; Theorem B proved on paper (Section 10.6) |
| G10.8, kangaroo control | `MohBoundInDim` | proved, in Lean (Section 10.2) |
| G10.9, degree $p$ covers | `DegreePCoverResolutionInDim` | known for $n \le 3$, open for $n \ge 4$ |
| G10 | `Singularity.General.G10` | open for $n \ge 3$ |

The names without a prefix are in the namespace `Singularity.General.G10Invariants`.

### Principal monomial ideals and permissible centres

**Definition 10.5.1 (principal monomial, contains a monomial).** Let $R$ be a regular local ring and $E$ the ideal of a divisor with simple normal crossings. An ideal $J$ of $R$ is *principal monomial in $E$* if there are a regular system of parameters $x_1, \dots, x_n$ and a subset $t$ such that $E = (\prod_{i \in t} x_i)$ and $J = (\prod_{i \in t} x_i^{a_i})$ for some $a_i \ge 0$. The ideal $J$ *contains a monomial in $E$* if, with such $x$ and $t$, some product $\prod_{i \in t} x_i^{a_i}$ is in $J$.

Status: a definition. Lean: `IsPrincipalMonomialAt`, `ContainsMonomialAt`, and `IsPrincipalMonomialAt.containsMonomialAt`, which proves that a principal monomial ideal contains a monomial (on main, not yet in a release).

The exponents can be $0$, so $J = R$ is principal monomial. At a point $y \notin E$, $J$ is principal monomial if and only if $J = R$.

**Definition 10.5.2 (permissible centre, $\mathrm{IB}$ centre).** A closed subscheme $C$ is a *permissible centre for $E$* if at each point of $C$ there is a regular system of parameters $x$ such that a nonempty subset of $x$ generates $I_C$ and the product of a subset of $x$ generates $E$. The two subsets can meet. A centre $D$ on $Y_j$ in a sequence of blowups $\pi_{(j)} \colon Y_j \to Y$ is an *$\mathrm{IB}$ centre* if it is permissible for $E_j$ and $\Theta_{E_j}(\pi_{(j)}^* f)$ is not principal monomial at any point of $D$.

Status: a definition. Lean: `HasNormalCrossingsCenterAt`, `IsPermissibleCenter`, `IsIBCenter` (on main, not yet in a release). Over a perfect field a permissible centre has normal crossings with $E$ in the sense of Definition 10.4.1 (see the proof of Proposition 10.4.12).

### G10.1: Cossart's problem $\mathrm{IB}_n$

**Problem 10.5.3 (G10.1, $\mathrm{IB}_n$).** There is a finite sequence of blowups $\pi \colon Y' \to Y$, each along an $\mathrm{IB}$ centre, with the boundary $E_{j+1} = \pi_{j+1}^{-1}(E_j \cup D_j)_{\mathrm{red}}$, such that $\Theta_{E'}(\pi^* f)$ is principal monomial in $E'$ at each point of $Y'$.

Status: open for each $n \ge 4$. For $n \le 3$ it is cited: Cossart [Cos87] and the form of [CP08, CP09]; [Pos24, Appendix A] writes the case $n = 3$. Lean: `CossartIBInDim p n` (on main, not yet in a release).

The end condition has a local form. By project note 97, Theorem 97.2, $\Theta_{E'}(\pi^* f)$ is principal monomial at a point if and only if locally $\pi^* f = c^p + u x^\alpha$ with $u$ a unit and $p \nmid \alpha_i$ for some $i$, or $\pi^* f$ is a $p$-th power plus a coordinate. For $\rho = 0$, Proposition 10.3.17 gives the same normal forms over an algebraically closed field. So $\mathrm{IB}_n$ asks for a sequence of blowups that makes $\rho$ drop to $0$ at every point. Theorem 10.3.10 says that $\rho$ does not increase at point centres. It does not say that $\rho$ drops, and Example 10.3.14 shows that it can stay constant.

### G10.3: the containment

**Problem 10.5.4 (G10.3).** For each permissible centre $C$, with $\pi$ the blowup of $C$ and $E' = \pi^{-1}(E \cup C)_{\mathrm{red}}$, $\pi^* I_C \cdot \pi^* \Theta_E(f) \subseteq \Theta_{E'}(\pi^* f)$ at each point of $Y'$.

Status: proved on paper by Corollary 10.4.6 and Proposition 10.4.12 (project note 39, Theorem A). The Lean statement `ContainmentInDim p n` (on main, not yet in a release) still has the status "conjecture" in its docstring, and it is not proved in Lean. Project note 03, Proposition 14.1, had only a sketch.

Theorem 10.4.5 says more than the target. The ideal $\Theta_{E'}(\pi^* f)$ is the pull-back of the ideal $\Theta_{E, C}(f)$, and the loss against $\pi^* \Theta_E(f)$ is only in the free directions normal to $C$ (Corollary 10.4.7).

### G10.5: the monomial case

**Problem 10.5.5 (G10.5).** Assume that $\Theta_E(f)$ contains a monomial in $E$ at each point of $Y$. Then the conclusion of $\mathrm{IB}_n$ holds.

Status: open for each $n \ge 4$. For $n \le 3$ it follows from $\mathrm{IB}_3$. Lean: `MonomialCaseInDim p n`, and `monomialCaseInDim_of_cossartIBInDim`, which proves that $\mathrm{IB}_n$ implies G10.5 (on main, not yet in a release).

We call the hypothesis of G10.5 the *monomial case*. It depends only on the critical locus $\operatorname{Crit}(f) = V(\partial_1 f, \dots, \partial_n f)$. This set does not depend on the coordinates: it is the set of points where $df$ vanishes in $\Omega_{Y/k} \otimes k(y)$.

**Proposition 10.5.6 (the monomial case and the critical locus).** The following are equivalent: (1) $\Theta_E(f)$ contains a monomial in $E$ at each point; (2) $V(\Theta_E(f)) \subseteq E$; (3) $\operatorname{Crit}(f) \subseteq E$.

Status: proved here; project note 39, Proposition 4.2.

Lean: not in Lean.

*Proof.* (1) implies (2): at a point $y \notin E$ the monomial is a unit, so $y \notin V(\Theta_E(f))$. (2) implies (1): let $y \in Y$ and let $x_1 \cdots x_s$ be a local equation of $E$ at $y$. By (2), $V(\Theta_E(f)_y) \subseteq V(x_1 \cdots x_s)$ in $\operatorname{Spec} \mathcal{O}_{Y, y}$, so $x_1 \cdots x_s$ is in the radical of $\Theta_E(f)_y$, and some power $(x_1 \cdots x_s)^N$ is a monomial in $\Theta_E(f)_y$. (2) is equivalent to (3): on $Y \setminus E$, $T(-\log E) = T_Y$, so $\Theta_E(f) = (\partial_1 f, \dots, \partial_n f)$ there, and $V(\Theta_E(f)) \setminus E = \operatorname{Crit}(f) \setminus E$. $\square$

The monomial case does not see how far $\Theta_E(f)$ is from a principal monomial ideal. Theorem 10.4.5 gives this information.

**Proposition 10.5.7 (the monomial case is stable).** Let $\pi$ be the blowup of a smooth centre $C$ with normal crossings with $E$. If $\Theta_E(f)$ contains a monomial in $E$ at each point, then $\Theta_{E'}(\pi^* f)$ contains a monomial in $E'$ at each point. The same holds for $g' = x_l^{-pm} \pi^* g + c^p$ as in Corollary 10.4.8.

Status: proved here; project note 39, Proposition 4.3.

Lean: not in Lean.

*Proof.* By Corollary 10.4.10 and Proposition 10.5.6, $V(\Theta_{E'}(\pi^* f)) \subseteq \pi^{-1}(V(\Theta_E(f)) \cup C) \subseteq \pi^{-1}(E \cup C) = E'$ as sets. For $g'$, Corollary 10.4.8 gives $\Theta_{E'}(g') = x_l^{-pm} \Theta_{E'}(\pi^* g)$, and $x_l$ is a unit outside $E'$. Apply Proposition 10.5.6 again. $\square$

**Proposition 10.5.8 (how to reach the monomial case).** Let $Y_k \to \dots \to Y_0 = Y$ be blowups as in Corollary 10.4.9, with the composite $\pi_{(k)}$. Then $\Theta_{E_k}(\pi_{(k)}^* f)$ contains a monomial in $E_k$ at each point if and only if $\pi_{(k)}^{-1}(\operatorname{Crit}(f)) \subseteq E_k$.

Status: proved here; project note 39, Proposition 4.4.

Lean: not in Lean.

*Proof.* Each centre $C_j$ lies in $E_{j+1}$ after the blowup, so $Y_{j+1} \setminus E_{j+1}$ maps isomorphically onto the open set $Y_j \setminus (E_j \cup C_j)$. By induction, $\pi_{(k)}$ maps $Y_k \setminus E_k$ isomorphically onto an open subset of $Y \setminus E$. There $\operatorname{Crit}(\pi_{(k)}^* f) = \pi_{(k)}^{-1}(\operatorname{Crit}(f))$. Apply Proposition 10.5.6 on $Y_k$. $\square$

Let $\mathrm{LogRes}_n$ be the statement: for each $(Y, E)$ as above of dimension $n$ and each nowhere dense closed subset $Z \subseteq Y$, there is a sequence of blowups as in Corollary 10.4.9, with centres over $Z$, such that $\pi^{-1}(Z) \subseteq E_k$. Principalization of $I_Z$ by such blowups implies $\mathrm{LogRes}_n$, because the zero set of a monomial ideal lies in the boundary.

**Corollary 10.5.9 (reduction to the monomial case).** Assume $\mathrm{LogRes}_n$. Then for each $(Y, E, f)$ of dimension $n$, with $f$ not a $p$-th power on any open set, there is a sequence of blowups as in Corollary 10.4.9, with centres over $\operatorname{Crit}(f)$, after which the monomial case holds.

Status: proved here, as an implication; project note 39, Corollary 4.5, with the correction of the referee report 39a that $Z$ must be nowhere dense. $\mathrm{LogRes}_n$ is known for $n \le 3$ from [CJS20], but we did not check the condition of normal crossings on the centres or the case with a boundary; it is open for $n \ge 4$ in general (Problem 10.6.25). Theorem 10.4.5 is not used.

Lean: not in Lean.

*Proof.* Since $k$ is perfect and $Y$ is smooth, a function with $df = 0$ on a dense open subset $V$ of a component is a $p$-th power on $V$ (the kernel of $d$ is $\mathcal{O}^p$, by the Cartier isomorphism). So $\operatorname{Crit}(f)$ is nowhere dense. Apply $\mathrm{LogRes}_n$ to $Z = \operatorname{Crit}(f)$ and use Proposition 10.5.8. $\square$

So, for $e = 1$, the hard part of G10.5 is after the monomial case is reached. If $\Theta_E(f)$ is principalized by blowups with centres in its zero locus, Corollary 10.4.9 gives the sandwich $x^{\gamma + \mu} \in \Theta_k \subseteq (x^\gamma)$ at each point. The residual ideal $J_k = \Theta_k : x^\gamma$ contains $x^\mu$, and $\mu$ comes only from the centres that are not combinatorial. What remains is to make $J_k$ equal to $(1)$.

Section 10.6 treats this step. It proves Theorem B of project note 39 (Theorem 10.6.10): if the clean representative $u_c$ of the unit is $\Theta$-non-degenerate at a point, then combinatorial blowups make $\Theta$ principal monomial over a neighbourhood of the point. It also proves the converse at the points where $s = n$ (Proposition 10.6.11 and Corollary 10.6.12), with the repair of the referee report 39a, and the description of degenerate faces (Proposition 10.6.13). All of these are proved on paper, after the fixes F10 to F17 of the referee report 39a.

**Problem 10.5.10 (R1$'$, degenerate faces at $n = 4$).** Let $n = 4$, $e = 1$, and assume the monomial case near $y$. Then there is a finite sequence of blowups with centres in the locus where $\Theta$ is not principal monomial, after which $u_c$ is $\Theta$-non-degenerate at every point over $y$.

Status: open; project note 39, Section 5.4. With Theorem B it would give G10.5 for $n = 4$ and $e = 1$. Two candidates for an invariant fail: the order of $J$ can increase at curve centres when (H2) fails (Example 10.3.16), and the number of degenerate faces is not monotone. The comparison of $\Theta$-non-degeneracy with the strong monomial case of [BenV13, Definition 8.4] and the tight monomial case of [KM16, Definition 7] is open (Problem 10.6.23). Kawanoue and Matsuki prove the termination of their monomial case for ambient dimension $3$, that is, $n = 2$ [KM16, Theorem 1].

The chain of implications is the following. $\mathrm{LogRes}_n$ gives the monomial case (Corollary 10.5.9, proved). After that, G10.5 gives a sequence of $\mathrm{IB}$ centres that ends with $\Theta$ principal monomial. The composite sequence reaches the end condition of $\mathrm{IB}_n$, but its first part need not consist of $\mathrm{IB}$ centres, so it does not give `CossartIBInDim` as stated. Whether all the centres can be chosen as $\mathrm{IB}$ centres is open. They cannot all be chosen inside the image of the singular locus of $z^p + g = 0$: Example 10.6.17 needs a centre outside it, and Example 10.6.18 shows that the effect on $X$ is not an isomorphism over the regular locus. Remark 10.6.19 records the consequence (project issue G10-21). The end form that G10.5 gives is the form $x^r$ or $x^r x_j$ of Proposition 10.3.17, up to a unit and $p$-th powers. $\mathrm{IB}_n$ and G10.4 give $\mathrm{PIRes}_n$, and $\mathrm{PIRes}_n$ with the existence of purely inseparable regular alterations ($\mathrm{AO}_n$, target G9.9) gives G0 in dimension $n$. These two steps are claims of the project target tree (project note 20, items G9.9 and G2.4), not proved here.

### G10.9: degree $p$ covers

**Problem 10.5.11 (G10.9).** Let $h$ and $f$ be functions on $Y$. If the closed subscheme $t^p + h^{p-1} t + f = 0$ of $Y \times_k \mathbb{A}^1_k$ is reduced, then it has a resolution.

Status: open for each $n \ge 4$; for $n \le 3$ cited from Cossart and Piltant [CP08, CP09]. Lean: `DegreePCoverResolutionInDim p n`, with the subscheme `coverIdeal p g h f` (on main, not yet in a release). The case $h = 0$ is $\mathrm{PIRes}_n$, `PIResolutionInDim p n`, and `pIResolutionInDim_of_degreePCoverResolutionInDim` proves that G10.9 implies it (on main, not yet in a release).

For $h = 0$ the cover is purely inseparable. For $h \ne 0$ the equation is of Artin to Schreier type where $h$ is a unit, and it is purely inseparable along $V(h)$. Project note 03 asks for a resolution of the normalization that is equivariant for the Galois action when $h \ne 0$. The Lean statement asks only for a resolution of the cover itself.

### G10.4 and the other targets

The toroidal end case G10.4 asks that the local normal forms $z^p + x^r$ and $z^p + x^r x_j$ of Proposition 10.3.17 glue to a global toroidal resolution. Each local form is binomial and has a resolution [Wlo22, AS22]. The gluing is open, and G10.4 has no Lean statement. Targets G10.6, G10.7 and G10.10 to G10.14 have no Lean statement, and this edition does not treat them.

**Problem 10.5.12 (G10).** Each reduced hypersurface in a regular variety of dimension at most $n$ over a perfect field of characteristic $p$ has a resolving invariant (Problem 10.1.2).

Status: open for $n \ge 3$ in the form with permissible centres; for $n \le 2$ cited [CJS20]. Lean: `InvariantResolutionInDim p n` and `Singularity.General.G10` (on main, not yet in a release).

### Exercises

1. Show that the ideal $(x^2, x y)$ of $k[[x, y]]$ contains a monomial in $E = V(x y)$ but is not principal monomial, and that $(x^2, y)$ is not principal monomial in $E = V(x)$.
2. Let $p = 2$, $E = V(x)$ and $f = x y^2 + y^3$ on $\mathbb{A}^2$. Compute $\operatorname{Crit}(f)$ and decide whether the monomial case holds. Blow up the origin and check Proposition 10.5.8 in both charts.
3. Prove that in Proposition 10.5.8 the open set $Y_k \setminus E_k$ maps onto $Y \setminus (E \cup \pi_{(k)}(\text{exceptional locus}))$, and give an example where this set is strictly smaller than $Y \setminus E$.
4. Let $k = \mathbb{F}_p(a)$ with $a$ transcendental and $f = a x^p$ on $\mathbb{A}^1_k$. Show that $df = 0$ and that $f$ is not a $p$-th power. Which step of Corollary 10.5.9 fails?
5. Let $p = 3$, $E = V(x_1 x_2)$ and $u = 1 + x_1 x_2 + x_1^2 x_2^2$ near the origin of $\mathbb{A}^2$. Show that the constant term is removed in the clean representative, so that $u_c = x_1 x_2 + x_1^2 x_2^2$. Show that the only compact face of the Newton polyhedron of $u_c$ is the vertex $(1, 1)$, and that $u_c$ is $\Theta$-non-degenerate. Compute $\Theta_E(u)$ at the origin and show that it is principal monomial, with no blowup.
6. Show that the Lean statement `monomialCaseInDim_of_cossartIBInDim` holds because the hypothesis of G10.5 is not used. Which implication would need a proof to give G10.5 from weaker inputs?

### Status

- G10.1 ($\mathrm{IB}_n$, `CossartIBInDim`): open for $n \ge 4$; cited for $n \le 3$.
- G10.3 (`ContainmentInDim`): proved on paper (Section 10.4); not in Lean.
- G10.5 (`MonomialCaseInDim`): open for $n \ge 4$. Propositions 10.5.6 to 10.5.8 and Corollary 10.5.9: proved here. Theorem B and Propositions 5.2 to 5.4 of project note 39: proved on paper in Section 10.6 (Theorem 10.6.10, Proposition 10.6.11, Corollary 10.6.12, Proposition 10.6.13), with the fixes of the referee report 39a. R1$'$: open. The globalization of Theorem B (Problem 10.6.22) and the comparison with [BenV13] and [KM16] (Problem 10.6.23): open.
- G10.9 (`DegreePCoverResolutionInDim`, `PIResolutionInDim`): open for $n \ge 4$; cited for $n \le 3$.
- G10.4: open, no Lean statement. G10.8: proved (Section 10.2). G10: open.
- All the Lean names of this section are on main, not yet in a release.

### Notes and references

Problem I.B is from the thesis of Cossart [Cos87]; Cossart and Piltant use it in dimension $3$ [CP08, CP09], and Posva gives an account [Pos24, Appendix A]. The canonical resolution of surfaces is [CJS20]. The monomial case and the strong monomial case in the sense of Benito and Villamayor are in [BenV13]; Kawanoue and Matsuki treat the tight monomial case [KM16]. Goward's algorithm for monomial ideals is [Gow05]. The reduction of this section and the target R1$'$ are from project note 39, Sections 4 and 5. Binomial resolution is in [Wlo22] and [AS22].
