---
title: From global control to one normalized blowup
nodes: [SG0V101201, SG0V101202, SG0V101203, SG0V101204]
sources: [Kat94, Niz06, KKMS, CLS]
status: drafted
drafted_by: writer
reviewed_by: []
---
## From global control to one normalized blowup

Theorem 8.5.1 is a statement about pairs $(X, B)$, while Theorem 11.2.4 is a statement about link frames. This section builds the bridge. To a pair we attach its trivial frames, one for each connected component of the model $X_1$ of Proposition 8.2.2. Global property (R) of a trivial frame, used in its absolute form with $J = \mathcal O$, gives one ideal $I$ whose normalized blowup is log regular at the centre of every link point. Every boundary point of the model is such a centre, so the model is log regular along the boundary and regular off it. Log regular schemes are resolved by the toric methods of Kato and Nizioł, and the composition lemma of Section 6.2 records the result as one normalized blowup of the normalization $\tilde X$. Section 12.2 turns this normalized blowup into an honest blowup of $X$ itself.

Throughout the chapter a *pair* $(X, B)$ over a field $k$ is as in Definition 7.3.1 and Chapter 8: $X$ is a reduced separated scheme of finite type over $k$, and $B \subseteq X$ is a closed subset that is nowhere dense and contains $\operatorname{Sing} X$. We write $\mathcal I_B$ for the ideal of $B$ with its reduced structure.

### The trivial frames of a pair

Let $(X, B)$ be a pair over $k$. Proposition 8.2.2 provides the normalization $\nu \colon \tilde X \to X$, which is finite, the ideal $\pi = \mathcal I_B\mathcal O_{\tilde X}$, and the normalized blowup $X_1 = \operatorname{Bl}^\nu_\pi\tilde X$. The ideal $\pi\mathcal O_{X_1}$ is invertible, $X_1 \to \tilde X$ is projective over every affine open subset of $\tilde X$, hence proper, and an isomorphism over $\tilde X \smallsetminus V(\pi)$, and $X_1 \smallsetminus V(\pi\mathcal O_{X_1})$ is isomorphic to $X \smallsetminus B$, hence regular. Each connected component of $X_1$ is a normal integral scheme, and with the restriction of $\pi$ it is a boundary pair with invertible boundary ideal (Definition 8.2.1). We use the same letter $\pi$ for $\mathcal I_B\mathcal O_{\tilde X}$ and for its pullbacks to $X_1$ and to the models over $X_1$.

**Definition 12.1.1 (the trivial frames of a pair).** Let $(X, B)$ be a pair over an F-finite field $k$, and let $\tilde X$, $\pi$ and $X_1$ be as above. Let $X_{1,1}, \dots, X_{1,m}$ be the connected components of $X_1$. The *trivial frames* of $(X, B)$ are the link frames
$$A_i = (X_{1,i},\ \pi\mathcal O_{X_{1,i}},\ \emptyset), \qquad i = 1, \dots, m,$$
with the trivial torus and the trivial chain (Definition 11.1.4).

Node: SG0V101201 · Lean: `Singularity.LinkFrame.trivialFrame`

By Lemma 11.1.2 with the trivial torus, $n(A_i) = \operatorname{trdeg}_k k(X_{1,i}) = \dim X_{1,i}$ and $j(A_i) = 0$ (Exercise 12.6.1). Since $X_{1,i}$ is birational to a component of $\tilde X$, and $\tilde X$ is finite and birational over $X$, we have $\dim X_{1,i} \le \dim X$. For the trivial chain the stability condition of Definition 11.1.4 is empty, so the stable ideals of $A_i$ are the admissible ones: the coherent ideals $J$ on $X_{1,i}$ with $\pi \subseteq \sqrt J$, that is, with $V(J) \subseteq V(\pi)$. The link of $A_i$ is the normalized link $\mathcal L(X_{1,i}, \pi)$ of Chapter 7.

Two examples. For the pair $(\mathbb A^2, V(y^2 - x^3))$ the plane is normal, so $\tilde X = \mathbb A^2$, and $\pi = (y^2 - x^3)$ is already invertible, so $X_1 = \mathbb A^2$ and there is one trivial frame, $(\mathbb A^2, (y^2 - x^3), \emptyset)$. For the running example E2 with $p = 2$ and $(a, b) = (3, 3)$, the surface $z^2 = x^3y^3$, Example 8.2.5 computes $\tilde X$ as the $A_1$ cone $w^2 = xy$ and $\pi = (w^2)$, which is invertible; again $X_1 = \tilde X$ and there is one trivial frame. Section 12.4 returns to this example.

The pair itself is in general not a frame. When $X$ is not normal, as for E2, the link of Chapter 7 is not defined for $(X, \mathcal I_B)$, since a boundary pair is normal by definition. When $\mathcal I_B$ is not invertible, as for the $A_N$ singularity with $B$ the vertex (Example 12.1.5), the pair $(\tilde X, \pi)$ is a boundary pair but not a frame, since a frame needs an invertible boundary ideal. The passage to $X_1$ fixes both defects at once.

### A log regular model

Recall from the Remark after Definition 11.1.9 and Corollary 11.1.12 the absolute form of global property (R): if a link frame $A$ has global property (R), then for every stable ideal $J$ of $A$ there is a stable ideal $I$ with $I \rhd_w J$ for every $w \in \mathcal L(A)$. It is the case $a = b = I_0 = \mathcal O$, $x' = 1/4$, $x = 1/2$ of the definition, for which the region $\{|a|_w \le x|b|_w\}$ is empty. Recall also that for an admissible $I$ on a boundary pair $(Y, \pi)$ we write $Y_I = \operatorname{Bl}^\nu_I Y$.

**Proposition 12.1.2 (log regular model).** Let $A$ be a trivial frame of a pair over an F-finite field $k$, on the component $Y = X_{1,i}$ with boundary ideal $\pi$, and assume that $A$ has global property (R). Then there is a stable ideal $I$ of $A$ such that $Y_I = \operatorname{Bl}^\nu_I Y$ is log regular for $\pi\mathcal O_{Y_I}$ at every point of $V(\pi\mathcal O_{Y_I})$ and regular at every other point.

Node: SG0V101202 · Lean: `Singularity.LinkFrame.exists_logRegular_model_of_trivialFrame`

Lean: over any field, for the trivial frame on a normal integral variety.

*Proof.* Step 1 (control of the unit ideal). The unit ideal $\mathcal O$ is stable. The absolute form of global property (R) with $J = \mathcal O$ gives a stable ideal $I$ with $I \rhd_w \mathcal O$ for every $w \in \mathcal L(A)$. By Definition 9.2.3, or Proposition 9.2.5(4), this says that the centre on $Y_I$ of every point $w$ of the link is a log regular local ring for $\pi$.

Step 2 (points of the boundary). Let $y \in V(\pi\mathcal O_{Y_I})$. The ideal $I$ is nonzero and $V(I) \subseteq V(\pi)$. By Lemma 12.2.2 below, whose proof does not use this section, $Y_I = \operatorname{Bl}_{\overline{I^d}} Y$ for $d$ large, an honest blowup of a nonzero ideal with $V(\overline{I^d}) = V(I) \subseteq V(\pi)$. So by Lemma 8.2.4(3) the point $y$ is the centre of a point $w$ of $\mathcal L(Y, \pi) = \mathcal L(A)$. By Step 1, $\mathcal O_{Y_I, y}$ is log regular for $\pi$.

Step 3 (points off the boundary). Since $V(I) \subseteq V(\pi)$ and $Y$ is normal, the normalized blowup $Y_I \to Y$ is an isomorphism over $Y \smallsetminus V(\pi)$ (Section 6.2). By Proposition 8.2.2, $Y \smallsetminus V(\pi) \subseteq X_1 \smallsetminus V(\pi\mathcal O_{X_1})$ is regular. So every point of $Y_I$ off $V(\pi\mathcal O_{Y_I})$ is regular. $\square$

The three hypotheses enter at separate places: global property (R) in Step 1, the description of boundary points as centres of link points (Chapter 7, through Lemma 8.2.4) in Step 2, and the condition $\operatorname{Sing} X \subseteq B$, through Proposition 8.2.2, in Step 3.

### The toric step

A log regular scheme is resolved by a log blowup. This is a theorem of Kato and Nizioł, which the book uses without proof (A.3.4); its toric case is proved in Section 6.5. We state it in the form in which it is used. Recall from Definition 9.1.1 that a local ring which is log regular for $\pi$ comes with a chart $Q$, and that its *boundary sections* are the products $u\,e^a$ with $u$ a unit and $a \in Q$. At a regular point off $V(\pi)$ the chart is $Q = 0$, and the boundary sections are the units.

**Theorem 12.1.3 (the toric step; Kato [Kat94, Sections 9 and 10], Nizioł [Niz06, Section 5]).** Let $Y$ be a scheme of finite type over a field $k$ whose connected components are integral, and let $\pi$ be an invertible ideal on $Y$ such that $Y$ is log regular for $\pi$ at every point of $V(\pi)$ and regular at every other point. Then there is a coherent ideal $I'$ on $Y$, generated near every point by boundary sections, with $\pi \subseteq \sqrt{I'}$, such that $Y' = \operatorname{Bl}^\nu_{I'} Y$ is regular and $V(\pi\mathcal O_{Y'})$, with its reduced structure, is an snc divisor in the sense of Definition 8.1.1.

Node: SG0V101203 · Lean: in parts, below

Lean: for integral schemes of finite type over an F-finite field of characteristic $p$, the case that Step 4 of the proof of Theorem 12.3.1 uses, the theorem is stated as `Singularity.ToricResolutionOfLogRegularCharP` and proved with no hypotheses, `Singularity.toricResolutionOfLogRegularCharP`. Lean proves it from a fan of $Y$ in the sense of Kato, `Singularity.toricResolutionOfLogRegularCharP_of_logFanData`, with the fan as `Singularity.LogFanData`, and proves that the fan exists, `Singularity.nonempty_logFanData`, with its cone complex, `Singularity.logFanComplex`. The comparison of the charts at a point and at its generizations, which the fan needs, is `Singularity.LogChart.rank_eq_sub_of_isLocalization` and `Singularity.LogChart.map_stratumIdeal_eq_span_mono`, through the prime `Singularity.generizationPrime`. The theorem over any field is stated as the cited result `Singularity.ToricResolutionOfLogRegular`, which Lean does not prove; the case of characteristic $p$ also follows from it by `Singularity.ToricResolutionOfLogRegular.charP`.

We explain how the statement relates to the cited sources and to Section 6.5. On a toric variety $X_\sigma$ with $\pi$ the ideal of the toric boundary, the theorem is Corollary 6.5.4: a regular subdivision of the fan (Theorem 6.5.3) is projective, so it is the normal fan of the Newton polyhedron of a monomial ideal $I'$, and $\operatorname{Bl}^\nu_{I'} X_\sigma$ is the toric variety of the subdivision (Proposition 6.4.6). In general, the ideal $\pi$ defines on $Y$ the log structure of the divisor $V(\pi)$, and Definition 9.1.1 is Kato's notion of log regularity for this log structure. Kato's structure theorem says that at each point $y$ of $V(\pi)$ a log regular scheme looks like a toric variety of the monoid $Q$ only formally and over the residue field: the completion of $\mathcal O_{Y,y}$ is a power series ring over $\kappa(y)[[Q]]$ (Step 1 of the proof of Theorem 9.1.4), and $Y$ need not be étale locally a toric variety over $k$, so the toric case enters through the monoids and not through a local isomorphism. The local subdivisions must, however, be compatible: a regular subdivision chosen at one point must agree with those chosen at nearby points, which see the faces of its monoid. [Kato attaches to $Y$ a fan, a combinatorial object glued from the monoids of all points, and Nizioł constructs a regular subdivision of this fan that is canonical and therefore glues.]{.unproved latex-cmd="hbwarn"} The ideal $I'$ is the ideal of the resulting log blowup. Over each point it is generated by boundary sections, and by Proposition 9.1.2(c) the local rings of $Y'$ are log regular with charts $Q'$ coming from the cones of the subdivision. These cones are regular, so $Q' \cong \mathbb N^{r'}$, and by Proposition 6.3.4 every point of $V(\pi\mathcal O_{Y'})$ is a regular point at which the reduced boundary is $V(z_1 \cdots z_{r'})$ for part $z_1, \dots, z_{r'}$ of a regular system of parameters. This is Theorem 6.5.6 in the form needed here.

Two details of the statement need a word. First, the components of the reduced boundary are regular, as Definition 8.1.1 requires. Indeed, let $C$ be an irreducible component of $V(\pi\mathcal O_{Y'})$ through a point $y$, where the reduced boundary is $V(z_1 \cdots z_{r'})$. The ideal of $C$ at $y$ is a prime of $\mathcal O_{Y', y}$, because the local ring of the integral scheme $C$ at $y$ is a domain, and it is minimal over $(z_1 \cdots z_{r'})$. So it equals $(z_i)$ for some $i$, and $\mathcal O_{C, y} = \mathcal O_{Y', y}/(z_i)$ is regular. Second, the condition $\pi \subseteq \sqrt{I'}$ costs nothing. The ideal $\pi$ is generated at every point of $V(\pi)$ by a boundary section (Lemma 9.1.8), and it is the unit ideal elsewhere. So $\pi^c I'$ is again generated by boundary sections for every $c \ge 1$, it satisfies $V(\pi^c I') \subseteq V(\pi)$ as soon as $c \ge 1$ and $V(I') \subseteq V(\pi)$, and, $\pi$ being invertible, $\operatorname{Bl}^\nu_{\pi^c I'} Y = \operatorname{Bl}^\nu_{I'} Y$ (Proposition 6.1.6 followed by normalization). The ideal of a log blowup is the unit ideal off $V(\pi)$, where the boundary sections are units, so $V(I') \subseteq V(\pi)$ holds from the start, and the multiplication by $\pi^c$ is needed only to have an ideal whose zero set is all of $V(\pi)$ when that is convenient.

The cited theorems are proved for log regular schemes in Kato's sense, and neither of them makes any assumption on a base field. In particular the toric step does not use that $k$ is perfect, nor even that it is F-finite.

### One normalized blowup of the normalization

We now put Proposition 12.1.2 and Theorem 12.1.3 together. The composition lemma for normalized blowups (Proposition 6.2.10) says the following. Let $Y_0$ be a reduced Noetherian scheme with finite normalization, $J_1$ a coherent ideal on $Y_0$, $p \colon Y_1 = \operatorname{Bl}^\nu_{J_1} Y_0 \to Y_0$, and $J_2$ a coherent ideal on $Y_1$. Then for $d$ large enough the ideal $J_3 = p_*(J_1^dJ_2)$ satisfies $\operatorname{Bl}^\nu_{J_3} Y_0 = \operatorname{Bl}^\nu_{J_2} Y_1$ over $Y_0$, and $J_3\mathcal O_{Y_1} = J_1^dJ_2$. We also need the zero set of $J_3$: since $p$ is an isomorphism over $Y_0 \smallsetminus V(J_1)$, the ideal $J_3$ restricted to this open set is the push forward of $J_2$, so
$$V(J_3) \subseteq V(J_1) \cup p(V(J_2)). \tag{12.1.1}$$

**Proposition 12.1.4 (one normalized blowup of the normalization).** Let $(X, B)$ be a pair over an F-finite field $k$, and assume that every trivial frame of $(X, B)$ has global property (R). Then there is a coherent ideal $J$ on $\tilde X$ with $V(J) \subseteq V(\pi)$ such that $W = \operatorname{Bl}^\nu_J\tilde X$ is regular, $W \to \tilde X$ factors through $X_1$, and $V(\pi\mathcal O_W)$, with its reduced structure, is an snc divisor.

Node: SG0V101204 · Lean: `Singularity.HasGlobalRTrivialFrames.exists_isNormalizedBlowup_regular_charP`

Lean: proved over an F-finite field of characteristic $p$ with no cited input, `Singularity.HasGlobalRTrivialFrames.exists_isNormalizedBlowup_regular_charP`, from Theorem 12.1.3 in characteristic $p$, `Singularity.toricResolutionOfLogRegularCharP`. The proof uses Theorem 12.1.3 only for integral schemes locally of finite type and quasi-compact over $k$, `Singularity.ToricResolutionOver`, and the form with that statement as a hypothesis is `Singularity.HasGlobalRTrivialFrames.exists_isNormalizedBlowup_regular_of_over`. Over any field the proposition is `Singularity.HasGlobalRTrivialFrames.exists_isNormalizedBlowup_regular`, with the cited input Theorem 12.1.3, `Singularity.ToricResolutionOfLogRegular`, as a hypothesis. Step 1 for one trivial frame is `Singularity.LinkFrame.exists_toric_model_of_trivialFrame`, Steps 1 and 2 on one component are `Singularity.TrivialFramesHaveGlobalR.exists_isBlowup_toric`, glued by `Singularity.exists_isBlowup_sigma`, and Step 2 for a normal variety is also `Singularity.IsNormalizedBlowup.exists_comp_of_support_subset`.

*Proof.* Step 1 (the log regular model). For each trivial frame $A_i$, Proposition 12.1.2 gives a stable ideal $I_i$ on $X_{1,i}$. Let $I$ be the ideal on $X_1$ equal to $I_i$ on $X_{1,i}$. Then $V(I) \subseteq V(\pi)$, and $Y = X_{1,I} = \operatorname{Bl}^\nu_I X_1$ is log regular for $\pi$ along $V(\pi\mathcal O_Y)$ and regular elsewhere. Its connected components are integral, being normal and connected. Theorem 12.1.3 applied to $Y$ gives an ideal $I'$ on $Y$ with $V(I') \subseteq V(\pi\mathcal O_Y)$ such that $Y' = \operatorname{Bl}^\nu_{I'} Y$ is regular and $V(\pi\mathcal O_{Y'})_{\mathrm{red}}$ is an snc divisor.

Step 2 (composition). We have the chain of normalized blowups
$$\tilde X \xleftarrow{\ p_1\ } X_1 = \operatorname{Bl}^\nu_\pi\tilde X \xleftarrow{\ p_2\ } Y = \operatorname{Bl}^\nu_I X_1 \xleftarrow{\ p_3\ } Y' = \operatorname{Bl}^\nu_{I'} Y.$$
Apply Proposition 6.2.10 to $Y_0 = \tilde X$, $J_1 = \pi$ and $J_2 = I$: for $d$ large, $J_{12} = p_{1*}(\pi^dI)$ satisfies $\operatorname{Bl}^\nu_{J_{12}}\tilde X = Y$ over $\tilde X$, and by (12.1.1), $V(J_{12}) \subseteq V(\pi) \cup p_1(V(I)) \subseteq V(\pi)$. Apply it again to $Y_0 = \tilde X$, $J_1 = J_{12}$, whose normalized blowup is $Y$ with the map $q = p_1p_2$, and $J_2 = I'$: for $d'$ large, $J = q_*(J_{12}^{d'}I')$ satisfies $\operatorname{Bl}^\nu_J\tilde X = Y'$ over $\tilde X$, and $V(J) \subseteq V(J_{12}) \cup q(V(I')) \subseteq V(\pi)$, because $V(I') \subseteq V(\pi\mathcal O_Y)$ and $q$ maps $V(\pi\mathcal O_Y)$ into $V(\pi)$.

Step 3 (conclusion). Put $W = Y'$. By construction $W \to \tilde X$ is the composite $p_1p_2p_3$, so it factors through $X_1$. It is regular, and its reduced boundary is snc by Step 1. $\square$

Global property (R) is used in Step 1 only. Step 2 is commutative algebra and holds over any field.

### The $A_N$ singularities

The following example shows the section at work in a case where every step can be written down. It also shows that the trivial frame may need no further control at all: the normalized blowup of $\pi$ and the toric step do all the work.

**Example 12.1.5 ($A_N$ singularities).** Let $N \ge 2$ and $X = \operatorname{Spec} k[x, y, z]/(xy - z^{N+1})$ over a field $k$ of any characteristic $p \ge 0$, with $B$ the origin.

Step 1 (the singular locus). The partial derivatives of $xy - z^{N+1}$ are $y$, $x$ and $(N+1)z^N$. On $X$, the conditions $x = y = 0$ force $z^{N+1} = 0$, so $z = 0$, even if $p$ divides $N + 1$. Hence $\operatorname{Sing} X$ is the origin, and $\mathcal I_B = (x, y, z)$.

Step 2 (normalization). $X$ is a hypersurface, hence Cohen-Macaulay, and it is regular in codimension one, so it is normal by Serre's criterion. Thus $\tilde X = X$ and $\pi = (x, y, z)$, which is not invertible at the origin. So $X_1 = \operatorname{Bl}^\nu_\pi X$.

Step 3 (the charts of $\operatorname{Bl}_\pi X$). In the chart where $z$ generates $\pi$ we put $x = x'z$, $y = y'z$. The total transform of the equation is $z^2(x'y' - z^{N-1})$, and the chart is $\operatorname{Spec} k[x', y', z]/(x'y' - z^{N-1})$ with $\pi\mathcal O = (z)$. In the chart where $x$ generates we put $y = y'x$, $z = z'x$; the total transform is $x^2(y' - x^{N-1}z'^{N+1})$, the chart is $\operatorname{Spec} k[x, z']$ with $y' = x^{N-1}z'^{N+1}$, and $\pi\mathcal O = (x)$. The chart where $y$ generates is symmetric to it.

Step 4 (log regularity of $X_1$). The $x$ and $y$ charts are planes with boundary a coordinate line, so they are regular with snc boundary. In the $z$ chart, if $N = 2$, the equation is $z = x'y'$: the chart is a plane with coordinates $x', y'$ and boundary $V(z) = V(x'y')$, again snc. If $N \ge 3$, the chart is the $A_{N-2}$ singularity. It is the monoid algebra $k[Q]$ of
$$Q = \{(i, j) \in \mathbb N^2 : i \equiv j \bmod N - 1\}, \qquad x' = e^{(N-1, 0)},\ y' = e^{(0, N-1)},\ z = e^{(1,1)},$$
a saturated monoid in its group, and $z = e^{(1,1)}$ lies in the interior of its cone $\mathbb R^2_{\ge 0}$. So at the vertex the chart is log regular for $\pi = (z)$ with chart $Q$ (Definition 9.1.1: $k[Q]/I_Q = k$ is regular of dimension $0 = 2 - 2$). At the other points of $V(z) = V(x'y')$ one of $x'$, $y'$ is a unit, say $y'$, so $x' = z^{N-1}/y'$, the local ring is regular with parameters $z$ and a coordinate along $V(z)$, and the boundary $V(z)$ is a regular curve. In all cases $\operatorname{Bl}_\pi X$ is normal, so $X_1 = \operatorname{Bl}_\pi X$, and $X_1$ is log regular along $V(\pi)$ and regular off it. The conclusion of Proposition 12.1.2 holds with $I = \mathcal O$.

Step 5 (the exceptional curve). The preimage of the origin is $V(z)$ in the $z$ chart, the union of the two lines $V(x', z)$ and $V(y', z)$. The line $\{x = 0\}$ of the $x$ chart is the line $V(y', z)$ seen from the other side, since there $y' = 0$. So the exceptional curve of $X_1 \to X$ consists of two rational curves meeting at the origin of the $z$ chart, which is the $A_{N-2}$ point if $N \ge 3$ and a regular point where the curves cross transversally if $N = 2$.

Step 6 (the toric step). For $N \ge 3$, in the lattice $\mathbb Z^2$ dual to $Q$ (after a change of basis) the cone of the $A_{N-2}$ point is $\langle(1, 0), (1, N - 1)\rangle$, of determinant $N - 1$. Its subdivision by the rays $(1, i)$, $0 < i < N - 1$, is regular, and by Corollary 6.5.4 it is a normalized blowup of $X_1$ along a monomial ideal at that point, that is, along an ideal generated by boundary sections. It adds a chain of $N - 2$ rational curves between the two curves of Step 5. The resulting $W$ is regular, and its exceptional curve is the chain of $N$ rational curves of the classical resolution of the $A_N$ singularity. Exercise 12.6.2 asks for the details.

The computation used only that $X_1$ is log regular along the boundary. In the language of this chapter: the absolute form of global property (R) is needed only for $J = \mathcal O$, and here the ideal $I = \mathcal O$ already satisfies its conclusion. Nothing is said about global property (R) for other stable ideals $J$.

The section has reached its goal: under global property (R) of the trivial frames, a single normalized blowup of the normalization $\tilde X$ is regular, has snc boundary, and factors through $X_1$. Two problems remain: the blowup is normalized, and it lives on $\tilde X$ rather than on $X$. Section 12.2 removes both.
