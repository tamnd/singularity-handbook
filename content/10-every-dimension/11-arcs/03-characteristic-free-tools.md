---
title: "Characteristic free tools"
nodes: []
sources: [IR15, Ish18, BEP, EM09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Characteristic free tools

This section collects the results on arcs that hold in characteristic $p$ and that the plan uses: the divisorial valuations of cylinders and the Mather-Jacobian discrepancies of Ishii and Reguera [IR15], the finite determination conjectures of Ishii [Ish18], and the arc formula for the order of Hironaka of Bravo, Encinas and Pascual-Escudero [BEP]. We state each result in the form of the source, with the place in the source and its hypothesis on the field, and we say what it gives for G0. We checked each statement against the arXiv text: version 2 of [IR15], version 3 of [Ish18] and version 2 of arXiv:1802.02566 for [BEP]. Remark 11.3.14 is [U]: it records that, read in characteristic $2$, Proposition 4.7 of [IR15] seems to conflict with an example that Theorem 4.8 of [IR15] allows. We did not check the published versions of [IR15] and [Ish18].

### Setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$, and a variety is a reduced scheme of finite type over $k$ of pure dimension $d$, as in [IR15, Section 2]. We keep the notation of Section 11.1. The results of [IR15] hold in every characteristic, and [IR15, Remark 4.14] says that the results of its Section 4 hold over a perfect field, except Theorem 4.8 and Corollary 4.11.

### Mather-Jacobian discrepancies

**Definition 11.3.1 (Mather-Jacobian discrepancies).** Let $X$ be a variety of dimension $d$.

1. A *partial resolution* of $X$ is a proper birational morphism $\varphi \colon Y \to X$ with $Y$ normal. A *prime divisor over $X$* is a prime divisor $E$ on some partial resolution. Its *center* on $X$ is the closure of the image of $E$.
2. Let $E$ be a prime divisor over $X$, on a partial resolution $Y$ that factors through the Nash blowup of $X$. Then the image of $\varphi^* \Omega^d_X \to \omega_Y$ is $I\, \omega_Y$ on the smooth locus of $Y$, for an invertible ideal $I$. The *Mather discrepancy* is $\hat k_E = \operatorname{val}_E(I)$. The *Jacobian discrepancy* is $j_E = \operatorname{val}_E(J_X)$.
3. For an ideal $\mathfrak{a} \subseteq \mathcal{O}_X$ and a real $n \ge 0$, the *Mather-Jacobian log discrepancy* of $(X, \mathfrak{a}^n)$ at $E$ is $a_{MJ}(E; X, \mathfrak{a}^n) = \hat k_E - j_E - n \operatorname{val}_E(\mathfrak{a}) + 1$.
4. The pair is *MJ-canonical* (resp. *MJ-log canonical*) at a point $x$ if $a_{MJ}(E; X, \mathfrak{a}^n) \ge 1$ (resp. $\ge 0$) for each exceptional prime divisor $E$ over $X$ whose center contains $x$.
5. For a point $\eta \in X$ and $\dim X \ge 2$, $\mathrm{mld}_{MJ}(\eta; X, \mathfrak{a}^n)$ is the infimum of $a_{MJ}(E; X, \mathfrak{a}^n)$ over the exceptional prime divisors $E$ over $X$ with center $\overline{\{\eta\}}$. For $\dim X = 1$ the same infimum is used if it is $\ge 0$, and otherwise $\mathrm{mld}_{MJ} = -\infty$. We write $\mathrm{mld}_{MJ}(\eta; X)$ for $\mathfrak{a} = \mathcal{O}_X$.

Status: a definition. It is [IR15, Definitions 2.2, 2.3, 2.4 and 2.6]. By [IR15, Remark 2.5], if $X$ is normal and a local complete intersection, then $\hat k_E - j_E = k_E$, so the MJ notions are the usual ones.

**Definition 11.3.2 (maximal divisorial sets).** Let $E$ be a prime divisor over $X$, on a partial resolution $\varphi \colon Y \to X$, and let $q \ge 1$. Let $p_{q - 1}$ be the generic point of $(\pi^Y_{q - 1})^{-1}\big((E \cap Y_{\mathrm{reg}})_{q - 1}\big)$. The *maximal divisorial set* of $q \operatorname{val}_E$ is $C_X(q \operatorname{val}_E) = \overline{\varphi_\infty\big((\psi^Y_{q - 1})^{-1}(p_{q - 1})\big)}$.

Status: a definition. It is [IR15, Definition 3.6]. It is the closure of the set of the arcs $\gamma$ with $\operatorname{ord}_\gamma = q \operatorname{val}_E$ on $\mathcal{O}_X$.

**Theorem 11.3.3 (Ishii and Reguera, the codimension of a maximal divisorial set).** Let $E$ be a prime divisor over a variety $X$ and $q \ge 1$. Then $C_X(q \operatorname{val}_E)$ is a cylinder in $X_\infty$, and
$$\operatorname{codim}\big(C_X(q \operatorname{val}_E), X_\infty\big) = q\, (\hat k_E + 1).$$

Status: known (cited). It is [IR15, Theorem 3.13], in every characteristic. The proof uses a partial resolution on which $E$ appears and the lemma [IR15, Lemma 3.12] on the fibres of $f_m \colon Y_m \to X_m$ for a birational morphism $f$ from a smooth $Y$. It does not use a resolution of singularities.

Lean: not in Lean.

**Corollary 11.3.4 (Ishii and Reguera, cylinders give divisorial valuations).** Let $X$ be a variety and let $C$ be an irreducible component of a cylinder in $X_\infty$ with $C \not\subseteq (\mathrm{Sing}\,X)_\infty$. Then there are a prime divisor $E$ over $X$ and $q \ge 1$ such that $\operatorname{ord}_\alpha = q \operatorname{val}_E$ for the generic point $\alpha$ of $C$. If $C$ is an irreducible component of a finite intersection $\mathrm{Cont}^{m_1}(\mathfrak{a}_1) \cap \dots \cap \mathrm{Cont}^{m_s}(\mathfrak{a}_s)$, then $\overline{C}$ is a maximal divisorial set.

Status: known (cited). It is [IR15, Corollary 3.16], in every characteristic. In characteristic $0$ it is due to de Fernex, Ein and Ishii, with a resolution of singularities, and [IR15] notes a proof by Reguera with stable points.

Lean: not in Lean.

The proof in [IR15] is a process of blowups driven by the generic arc, and it ends for a reason that is worth seeing. Let $B$ be the center of $\alpha$, of dimension $s$. If $s = d - 1$ we are done. If $s < d - 1$, embed $X$ in $\mathbb{A}^N$, blow up $\mathbb{A}^N$ along $B$, and lift $\alpha$ to the strict transform $X^{(1)}$, by the valuative criterion. The lift is the generic point of an irreducible component $C^{(1)}$ of a cylinder. For a general arc $\gamma$ of $C$ with center a closed point of $B$ and $e = \operatorname{ord}_\gamma(I_B)$, [IR15, Lemma 3.14] gives a fibre of $f_m$ of dimension at least $(d - s - 1) e \ge 1$. So $\operatorname{codim} C^{(1)} < \operatorname{codim} C$. The codimension is a nonnegative integer, so after finitely many blowups the center of the lifted arc is a prime divisor $E$. Then the arc factors through $\widehat{\mathcal{O}}_{E} = k(E)[[\tau]] \to K[[t]]$ with $\tau \mapsto t^q$, and $\operatorname{ord}_\alpha = q \operatorname{val}_E$. So for a divisorial valuation the process of blowups at its centers ends, and the codimension of the cylinder bounds the number of steps.

**Example 11.3.5 (the process for the weighted blowup).** Take $C = \mathrm{Cont}^{\ge 2}(x) \cap \mathrm{Cont}^{\ge 3}(y)$ in $\mathbb{A}^2$ from Example 11.1.10, with generic arc $x = \alpha t^2 + \dots$, $y = \beta t^3 + \dots$, and $\operatorname{codim} C = 5$. Blow up the origin. In the chart $x = x_1$, $y = x_1 y_1$ the lift is $x_1 = \alpha t^2 + \dots$, $y_1 = (\beta/\alpha) t + \dots$, with center the origin. Blow up again. In the chart $x_1 = x_2 y_1$ the lift is $x_2 = (\alpha^2/\beta) t + \dots$, $y_1 = (\beta/\alpha) t + \dots$, with center the origin, the meeting point of $E_2 = \{y_1 = 0\}$ and the strict transform of $E_1$. Blow up a third time. In the chart $x_2 = x_3 y_1$ the lift is $x_3 = \alpha^3/\beta^2 + \dots$, $y_1 = (\beta/\alpha) t + \dots$. Since $\alpha^3/\beta^2$ is transcendental over $k$, the center is the generic point of $E_3 = \{y_1 = 0\}$, and $q = \operatorname{ord}_t y_1 = 1$. The discrepancies are $k_{E_1} = 1$, $k_{E_2} = 2$ and $k_{E_3} = 1 + 2 + 1 = 4$. So $\operatorname{codim} C = 5 = k_{E_3} + 1$, as Theorem 11.3.3 says, and $E_3$ is the divisor of the weighted blowup of Example 11.1.10.

Status: proved, elementary.

### Minimal log discrepancies from jets

**Theorem 11.3.6 (Ishii and Reguera, inversion of adjunction).** Let $X$ be a variety, closed of codimension $c$ in a smooth variety $A$, with ideal $I_X$. Let $\tilde{\mathfrak{a}} \subseteq \mathcal{O}_A$ be an ideal whose image $\mathfrak{a}$ in $\mathcal{O}_X$ is not zero, and let $W \subsetneq X$ be closed. Then $\mathrm{mld}_{MJ}(W; X, \mathfrak{a}^n) = \mathrm{mld}(W; A, \tilde{\mathfrak{a}}^n I_X^c)$.

Status: known (cited). It is [IR15, Theorem 3.23], in every characteristic. The right side is the usual minimal log discrepancy of a pair on a smooth variety.

Lean: not in Lean.

**Corollary 11.3.7 (Ishii and Reguera, the minimal log discrepancy from jet dimensions).** Let $X$ be a variety of dimension $d$ and let $\eta \in X$. For $m \ge 0$ let $r_m = \dim \pi_m^{-1}(x)$ for a general closed point $x$ of $\overline{\{\eta\}}$. Then
$$\mathrm{mld}_{MJ}(\eta; X) = \inf_{m \ge 0} \big( (m + 1) d - \dim \pi_m^{-1}(\eta) \big) = \inf_{m \ge 0} \big( (m + 1) d - \dim \overline{\{\eta\}} - r_m \big).$$
In particular, for a closed point $x$, $\mathrm{mld}_{MJ}(x; X) = \inf_m \big( (m + 1) d - \dim \pi_m^{-1}(x) \big)$.

Status: known (cited). It is [IR15, Corollary 3.26], in every characteristic. Ishii writes $s_m(X, x) = (m + 1) d - \dim \pi_m^{-1}(x)$ [Ish18, Section 1].

Lean: not in Lean.

**Corollary 11.3.8 (Ishii and Reguera, the regularity criterion).** Let $X$ be a variety of dimension $d$, let $\mathfrak{a} \subseteq \mathcal{O}_X$ be an ideal, and let $V \subseteq W$ be irreducible proper closed subsets of $X$ with generic points $\eta_V$ and $\eta_W$.

1. $\mathrm{mld}_{MJ}(\eta_V; X, \mathfrak{a}) \le \operatorname{codim}(V, X)$, with equality if and only if $\eta_V$ is a regular point of $X$ and $\mathfrak{a} = \mathcal{O}_X$ near $\eta_V$. For a closed point $x$: $\mathrm{mld}_{MJ}(x; X, \mathfrak{a}) \le d$, with equality if and only if $X$ is smooth at $x$ and $\mathfrak{a} = \mathcal{O}_X$ near $x$.
2. $\mathrm{mld}_{MJ}(\eta_V; X, \mathfrak{a}) \le \mathrm{mld}_{MJ}(\eta_W; X, \mathfrak{a}) + \operatorname{codim}(V, W)$, with equality for a very general $V$ in $W$, that is, for $\eta_V$ outside a countable union of proper closed subsets of $W$.
3. If $\operatorname{char} k = 0$, equality in part 2 holds for a general $V$ in $W$.

Status: known (cited). It is [IR15, Corollary 3.27]. Parts 1 and 2 hold in every characteristic. Part 3 is proved only in characteristic $0$, with a log resolution. For the usual minimal log discrepancy, the statement of part 1 is a conjecture of Shokurov, and [IR15] notes that it is not proved.

Lean: not in Lean.

**Remark 11.3.9 (a test that could refute resolution).** [IR15, Remark 3.28] says that the proof of Corollary 11.3.8, part 3, shows: if part 3 fails in positive characteristic, this gives a counterexample to the existence of resolution of singularities. So part 3 in characteristic $p$ is a necessary condition for G0 that one can test on examples. This is target G11.9(a) of the plan: check the equality for general $V$ on the test bank of Chapter 14.

### Finite determination

Corollary 11.3.7 computes $\mathrm{mld}_{MJ}$ as an infimum over all jet levels. Ishii asks for a bound on the level that one needs, uniform in the dimension.

**Definition 11.3.10 (the conjectures of Ishii).** Let $d \ge 1$, and for a closed point $x$ of a variety $X$ of dimension $d$ put $s_m(X, x) = (m + 1) d - \dim X_m(x)$, where $X_m(x) = \pi_m^{-1}(x)$.

1. *Conjecture $C_d$*: there is $N_d$, depending only on $d$, such that for each closed point $x$ of each variety $X$ of dimension $d$ there is $m \le N_d$ with $s_m(X, x) = \mathrm{mld}_{MJ}(x; X) \ge 0$, or with $s_m(X, x) < 0$ when $\mathrm{mld}_{MJ}(x; X) = -\infty$.
2. For a prime divisor $E$ over $X$ there is a sequence of blowups $X^{(n)} \to \dots \to X^{(0)} = X$, each with center the center $p_{i - 1}$ of $E$ on $X^{(i - 1)}$, such that $E$ appears on $X^{(n)}$. The least such $n$ is $\tilde b(E)$, and the least $i$ with $\operatorname{codim} \overline{\{p_i\}} = 1$ is $b(E)$. We have $\tilde b(E) \ge b(E)$, with equality if $X$ is nonsingular.
3. *Conjecture $U_d$*: there is $B_d$, depending only on $d$, such that for each singularity $(X, x)$ of dimension $d$ in a nonsingular variety $A$ with $\dim A$ equal to the embedding dimension of $(X, x)$, some prime divisor $E$ over $A$ computes $\mathrm{mld}_{MJ}(x; X)$ and has $\tilde b(E) = b(E) \le B_d$.

Status: a definition. It is [Ish18, Conjecture 1.1, Proposition-Definition 1.5 and Conjecture 1.6], over an algebraically closed field of any characteristic. [Ish18] also states a conjecture $D_d$ with a bound $M_d$ on $k_E$ [Ish18, Conjecture 1.4].

**Theorem 11.3.11 (Ishii, finite determination).** Over an algebraically closed field:

1. The conjectures $C_d$, $D_d$ and $U_d$ are equivalent [Ish18, Proposition 1.7].
2. If $C_d$ holds, then the MJ-log canonical and the MJ-canonical loci of a variety of dimension $d$ are open, these properties are stable under small deformations, and $x \mapsto \mathrm{mld}_{MJ}(x; X)$ is lower semicontinuous on the closed points [Ish18, Theorem 1.3].
3. $C_1$ holds in every characteristic, with $N_1 = 5$, $M_1 = 4$ and $B_1 = 3$ [Ish18, Theorem 1.11].
4. If $\operatorname{char} k \ne 2$, then $C_2$ holds, with $N_2 \le 41$, $M_2 \le 58$ and $B_2 \le 39$ [Ish18, Theorem 1.12].
5. $C_d$ holds for the nondegenerate hypersurfaces, in every characteristic [Ish18, Theorem 1.10]. The parts $C_{d, d}$ and $C_{d, d - 1}$, for the singularities with $\mathrm{mld}_{MJ}$ equal to $d$ and $d - 1$, hold with bounds $1$ and $5$ [Ish18, Proposition 1.8].

Status: known (cited), [Ish18], version 3 of arXiv:1703.08500. Conjecture $C_d$ is open for $d \ge 3$, and $C_2$ is open in characteristic $2$. These are targets G11.5(a) to (c) of the plan.

Lean: not in Lean.

The equivalence $C_d \Leftrightarrow U_d$ turns a bound on jet levels into a bound on the number of point blowups along a valuation that computes the minimal log discrepancy. This is the kind of uniform bound that target G11.6 needs (Section 11.4).

### Nash multiplicity sequences

**Definition 11.3.12 (persistance and order of contact).** Let $X$ be a variety of dimension $d$ over a perfect field $k$, let $\mathrm{Max\,mult}\, X$ be the closed set where the multiplicity takes its maximum $m_0$, and let $\xi \in \mathrm{Max\,mult}\, X$. Let $\varphi$ be an arc of $X$ with center $\xi$ whose generic point is not in $\mathrm{Max\,mult}\, X$. The graph of $\varphi$ gives an arc $\Gamma_0$ of $X_0 = X \times \mathbb{A}^1$ with center $(\xi, 0)$. Blow up $X_0$ at the center of $\Gamma_0$, lift $\Gamma_0$ to an arc $\Gamma_1$ of the blowup $X_1$, blow up at the center of $\Gamma_1$, and so on. This is the sequence of blowups directed by $\varphi$, and the multiplicities $m_0 \ge m_1 \ge \dots$ at the centers are the *Nash multiplicity sequence* of $\varphi$.

1. The *persistance* $\rho_{X, \varphi}$ is the number of blowups until the multiplicity drops below $m_0$ for the first time.
2. The *order of contact* $r_{X, \varphi}$ of $\varphi$ with $\mathrm{Max\,mult}\, X$ is the order at $\xi$ of an algebra of contact of $\varphi$, a Rees algebra built from a local presentation of the multiplicity. It is a rational number, and $\bar r_{X, \varphi} = r_{X, \varphi} / \nu_t(\varphi) \in \mathbb{Q}_{\ge 1}$, where $\nu_t(\varphi)$ is the order of the arc.
3. $\Phi_{X, \xi} = \{\bar r_{X, \varphi}\}_\varphi \subseteq \mathbb{Q}_{\ge 1}$, over the arcs $\varphi$ as above.

Status: a definition. It is [BEP, Section 0, (0.0.1) to (0.0.4), and Definitions 5.2, 5.6 and 5.8]. The sequences are due to Lejeune-Jalabert, for hypersurfaces, and to Hickel in general. We give the algebra of contact only in words, and we refer to [BEP, Section 5] for its definition.

**Theorem 11.3.13 (Bravo, Encinas and Pascual-Escudero, the arc formula).** Let $X$ be a variety of dimension $d$ over a perfect field $k$, and let $\xi \in \mathrm{Max\,mult}\, X$.

1. For each arc $\varphi$ as in Definition 11.3.12, $\rho_{X, \varphi} = \lfloor r_{X, \varphi} \rfloor$ [BEP, Proposition 5.11].
2. $\inf \Phi_{X, \xi} = \min \Phi_{X, \xi} = \mathrm{ord}^{(d)}_\xi(X)$, the order of Hironaka of $X$ at $\xi$ in dimension $d$ [BEP, Theorem 6.1].

Status: known (cited), [BEP], arXiv:1802.02566 version 2, published in Indiana Univ. Math. J. 69 (2020). Both parts hold over each perfect field. Part 1 is quoted in [BEP] from an earlier paper of the same authors. The limit formula [BEP, (6.0.1)] for $\bar r_{X, \varphi}$ through the arcs $\varphi(t^n)$ is stated there for characteristic $0$.

Lean: not in Lean.

[BEP, Remark 6.2] says that in positive characteristic the number $\mathrm{ord}^{(d)}_\xi(X)$, which is defined from a local presentation of the multiplicity, is too coarse to build a simplification of the multiplicity. So Theorem 11.3.13 gives an intrinsic meaning to $\mathrm{ord}^{(d)}_\xi(X)$ in characteristic $p$, and it does not give an invariant that drops. Target G11.9(b) of the plan asks whether $\min \Phi_{X, \xi}$ can increase at the kangaroo point of the test bank.

### A remark on normal crossing double points in characteristic 2

**Remark 11.3.14 (Proposition 4.7 of [IR15] in characteristic 2, [U]).** Proposition 4.7 of [IR15] says: if a variety $X$ is MJ-log canonical, then a general point of each component of codimension $1$ of $\mathrm{Sing}\,X$ is a normal crossing double point, that is $\widehat{\mathcal{O}}_{X, x} \cong k[[x_1, \dots, x_N]]/(x_1 x_2)$ [IR15, Definition 4.6]. Let $\operatorname{char} k = 2$ and let $X = \{z^2 = x^2 y\} \subseteq \mathbb{A}^3$, the pinch point of Example 11.2.11. After the change of names $x \mapsto y$, $y \mapsto x$ it is $z^2 + x y^2 = 0$, which is case (ii) of [IR15, Theorem 4.8] in characteristic $2$ with $g = 0$, a case with $\mathrm{mld}_{MJ} = \dim X - 1 = 1$ at the origin. We checked the following by hand.

1. $\mathrm{mld}_{MJ}(0; X) = 1$, by Example 11.2.11.
2. The singular locus is the line $S = \{x = z = 0\}$. At a point $(0, c, 0)$ of $S$ with $c = \gamma^2$, put $u = z + \gamma x$. Then $z^2 + x^2 y = u^2 + x^2 (y + c)$, and $y + c = y - c$ vanishes at the point, so each closed point of $S$ has the same analytic type as the origin. The tangent cone at each point of $S$ is the double plane $u^2 = 0$, so no point of $S$ is a normal crossing double point.
3. Blow up $\mathbb{A}^3$ along $S$. In the chart $z = z_1 x$, the strict transform of $X$ is $z_1^2 = y$, which is smooth and meets the exceptional divisor $E_1 = \{x = 0\}$ transversally along $S_1 = \{x = 0,\ y = z_1^2\}$. The other chart is similar. So this is a log resolution of $(\mathbb{A}^3, X)$, with $a(E_1; \mathbb{A}^3, X) = k_{E_1} - \operatorname{val}_{E_1}(I_X) + 1 = 1 - 2 + 1 = 0$. So $(\mathbb{A}^3, X)$ is log canonical, and by Theorem 11.3.6 with $c = 1$, $X$ is MJ-log canonical.

If items 1 to 3 are right, then $X$ satisfies the hypothesis of [IR15, Proposition 4.7] and not its conclusion, in characteristic $2$. The proof of [IR15, Proposition 4.7] blows up $S$ and argues that $E_1$ and the strict transform meet with a reduced intersection over the general points of $S$, and that this gives a normal crossing double point. Here the intersection is reduced, but the map $S_1 \to S$, $z_1 \mapsto z_1^2$, is purely inseparable of degree $2$. In characteristic $0$ the same map is a double cover that separates the two branches. So the last step of the proof seems to need $\operatorname{char} k \ne 2$, or that $S_1 \to S$ is separable. We state this with care. It is [U]: the hand checks above are ours, and two hand checks of the project notes agree with them, but no one outside the project has checked it. We did not read the published version of [IR15], and it may state the proposition in a different form. We use [IR15, Proposition 4.7] nowhere in this handbook. Test J8 of the plan is an independent check of this remark and of the published version.

### What the tools give for G0

- Theorem 11.3.3 and Corollary 11.3.4 identify the divisorial valuations with the irreducible cylinders that are not thin, in every characteristic and with no resolution. The process of blowups along the generic arc ends, with a bound given by the codimension. But divisorial valuations are Abhyankar valuations, and they have local uniformization in every characteristic (Theorem 3.3.1). So these results give tests and invariants for G0, and no new case of local uniformization. Section 11.4 explains why the open cells are out of their reach.
- Corollaries 11.3.7 and 11.3.8 give a distance from regularity, $\delta_{MJ}(x) = d - \mathrm{mld}_{MJ}(x; X) \ge 0$, that is defined in every characteristic with no resolution, that is computed from jet dimensions, and that is $0$ exactly at the regular points. For $z^p = f$ it is $\sup_m e_m(f)$ (Corollary 11.2.8). It is not known to drop under any blowup, and it is constant on large classes: it is $1$ for $z^p = xy$ and for the pinch point (Examples 11.2.10 and 11.2.11). Target G11.2 asks for a refinement that drops (Problem 11.4.6).
- Remark 11.3.9 gives a test that could refute resolution in characteristic $p$ (target G11.9(a)).
- Theorem 11.3.11 gives a uniform bound in dimensions $1$ and $2$ (the latter for $p \ne 2$) and translates bounds on jet levels into bounds on point blowups. In dimension $d \ge 3$ the conjecture $C_d$ is open in each characteristic, and so is upper semicontinuity of $\delta_{MJ}$ in characteristic $p$.
- Theorem 11.3.13 reads the order of Hironaka from arcs over a perfect field. By [BEP, Remark 6.2] this order alone does not give a resolution invariant in characteristic $p$.

### Exercises

1. Let $X = \mathbb{A}^2$ and let $E$ be the exceptional divisor of the blowup of the origin. Compute $C_X(q \operatorname{val}_E)$ for $q = 1, 2$ and check Theorem 11.3.3.
2. In Example 11.3.5, write down the two other charts at each step and check that the generic arc lifts to the chart used there.
3. Let $X = \{xy = 0\} \subseteq \mathbb{A}^2$. Use Example 11.1.4 and Corollary 11.3.7 to show that $\mathrm{mld}_{MJ}(0; X) = 0$. Find a divisor over $\mathbb{A}^2$ that computes $\mathrm{mld}(0; \mathbb{A}^2, I_X)$, and check Theorem 11.3.6.
4. Let $x$ be a closed point of $X$ and $\mathfrak{a} = \mathcal{O}_X$. Use Corollary 11.3.7 with $m = 0$ and $m = 1$, and the fact that $\pi_1^{-1}(x)$ is the Zariski tangent space $T_x X$, to prove Corollary 11.3.8, part 1, for $x$.
5. In Remark 11.3.14, do the blowup of $\mathbb{A}^3$ along $S$ in the second chart, $x = x_1 z$, and check that the strict transform is smooth there and meets $E_1$ transversally.
6. Let $\operatorname{char} k \ne 2$ and $X = \{z^2 = x^2 y\}$. Show that each point $(0, c, 0)$ of $S$ with $c \ne 0$ is a normal crossing double point, and that $S_1 \to S$ is a separable double cover branched over the origin. So this case agrees with [IR15, Proposition 4.7].

### Status

- Definitions 11.3.1, 11.3.2, 11.3.10 and 11.3.12 are definitions from [IR15], [Ish18] and [BEP].
- Theorems 11.3.3, 11.3.6, 11.3.11 and 11.3.13 and Corollaries 11.3.4, 11.3.7 and 11.3.8 are cited. We checked the statements against the arXiv versions named in the first paragraph. None of them is in Lean.
- Example 11.3.5 is proved here, elementary. Remark 11.3.9 restates [IR15, Remark 3.28].
- Remark 11.3.14 is [U].

### Notes and references

- [IR15] S. Ishii and A. J. Reguera, Singularities in arbitrary characteristic via jet schemes, arXiv:1510.05210 (version 2, 2016). The project notes give the published version as Adv. Lect. Math. 39 (2017); we did not check it. Used: Definitions 2.2 to 2.6, Remark 2.5, Definition 3.6, Lemmas 3.12 and 3.14, Theorem 3.13, Corollary 3.16, Theorem 3.23, Corollaries 3.26 and 3.27, Remark 3.28, Definition 4.6, Proposition 4.7, Theorem 4.8 and Remark 4.14. Theorem 4.8 and Corollary 4.11 there need an algebraically closed field.
- [Ish18] S. Ishii, Finite determination conjecture for Mather-Jacobian minimal log discrepancies and its applications, Eur. J. Math. 4 (2018), 1433 to 1475, arXiv:1703.08500. Used: Conjectures 1.1, 1.4 and 1.6, Theorem 1.3, Proposition-Definition 1.5, Propositions 1.7 and 1.8, Theorems 1.10, 1.11 and 1.12.
- [BEP] A. Bravo, S. Encinas and B. Pascual-Escudero, Nash multiplicity sequences and Hironaka's order function, Indiana Univ. Math. J. 69 (2020), 1933 to 1973, arXiv:1802.02566. Used: Definitions 5.2, 5.6 and 5.8, Proposition 5.11, Theorem 6.1 and Remark 6.2. The map record BEP also lists the related papers arXiv:1811.12203, 1912.00006 and 2307.11489.
- [EM09] L. Ein and M. Mustaţă, Jet schemes and singularities, Proc. Sympos. Pure Math. 80, Part 2 (2009), 505 to 546. Used: the set up of Section 11.1, which this section keeps.
- An earlier project note called Theorem 11.3.13 open in characteristic $p$. That was wrong: [BEP, Theorem 6.1] holds over each perfect field. A conditional paper of Ishii on resolution, arXiv:2410.15291, is withdrawn, and we do not use it.
