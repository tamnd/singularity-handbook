---
title: The canonical strategy on double points of dimension four
nodes: [SG000000BV, SG0000001J, SG0000001C]
sources: [CJS20, CPS26, CSch21, CP08, CP09, CP19, Cut09, KM16, HP24, Benn70, Hir64, Gir75, Nar83, Kol07, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The canonical strategy on double points of dimension four

Remark 12.56.14 records that the canonical resolution sequence of [CJS20, Remark 5.29] is defined in every dimension, and that in dimension 4 the proof of [CJS20] does not cover (a) points whose directrix has geometric dimension 3 or 4 and (b) the characteristic $p = 2$. Problem 12.56.23, part 2, asks for termination of this sequence. This section tests the sequence on the simplest class of points of type (a): the 4-dimensional double points whose equation is, after completion and a separable extension of the residue field, a unit times $Y_1 Y_2 + G(u_1, u_2, u_3)$ with $\operatorname{ord} G \ge 3$. At such a point the directrix has dimension 3. By Proposition 12.59.9 every 4-dimensional double point with $\bar e = 3$ at a closed point has this form, with $\operatorname{ord} G \ge 3$ or $G = 0$, and Problem 12.59.16 asks whether the sequence terminates on it. We do not answer the question. We reduce it to a problem on a regular 3-fold, split the run into two phases, show that the second phase is a surface problem under two hypotheses, one of which is a gap that we state precisely, and prove termination for four families. A run in characteristic 2 shows what the first phase can do, and the section ends with the open problem that we think comes first.

The results are these.

1. *The reduction.* Along the sequence the singular locus stays inside a regular 3-fold $W_n = V(Y_1, Y_2)$, every singular point is a double point, the history is empty on the singular locus, and the whole run is one $\tilde\nu$-elimination. So the sequence is a labelled strategy for the marked ideal $(G, 2)$ on $W$, and its centres are the centres of that strategy (Proposition 12.63.2). At points with $\operatorname{ord} G = 2$ the directrix of $X$ is the directrix of $S = V(G) \subseteq W$; at points with $\operatorname{ord} G \ge 3$ it is all of $T_x W$ (Proposition 12.63.2 and Remark 12.63.3). The germ problem is the problem on a complete local ring (Proposition 12.63.4).
2. *Two phases.* Phase I lasts while some singular point has $\operatorname{ord} G \ge 3$. Once it ends it never returns (Definition 12.63.5, Proposition 12.63.6).
3. *Phase II is a surface problem, conditionally.* If Phase I ends, the singular locus is then at most a curve, condition (4$_2$) of [CJS20, Theorem 5.28] holds, and the proof of that theorem works for a run that starts with inherited labels (Hypothesis 12.63.7), then the sequence terminates, in every characteristic (Theorem 12.63.8). The last hypothesis is a real gap: the proof in [CJS20] uses that all labels start at 0 (Remark 12.63.9).
4. *Condition (4$_2$) can fail.* For $G = x^3 + x^2 z - y^2 z + z^4$ it fails at the start of Phase II, in every characteristic (Proposition 12.63.12). Lemma 12.63.13 proves termination near an exceptional divisor $E = V(w)$ along which $G = w h$ with $V(h)$ regular. This covers the example.
5. *Families that terminate.* Smooth tangent cones, with an exact count of steps (Theorem 12.63.15); squares of reduced surfaces (Theorem 12.63.16); and $G$ in two variables for $p \ne 2$ (Theorem 12.63.17). For $G = xyz$ the labels of [CJS20, Remark 5.29] prevent a loop, and the run takes 3 steps (Proposition 12.63.18). Computations in a toric model support termination for monomials (Remark 12.63.19).
6. *Phase I.* At $p = 2$ the polynomial $x^3 + x^2 z - y^2 z + x^5 + y^5 + z^5$ takes 10 blowups at the origin. In Phase I its order rises to 5, a component of dimension 2 enters the singular locus, and a curve with $e = 3$ survives four blowups (Example 12.63.20). Remark 12.63.21 lists the obstructions in Phase I, and Remark 12.63.22 tabulates the examples.
7. *The literature and the open problem.* No paper that we know proves termination of a canonical strategy for $(G, 2)$ on a regular 3-fold when $\operatorname{ord} G \ge 3$ (Remark 12.63.23). Problem 12.63.24 asks for termination of Phase I when $G$ is an exceptional monomial times one regular surface, which is the shape of every example from its second step on.

The external inputs are statements of [CJS20], with the numbering of arXiv:0905.2191v2: the history rule, Definition 4.29, Corollary 4.28, Lemma 4.34, Theorem 5.28 and its proof, Remark 5.29, Lemma 5.30, Proposition 5.31 and Corollary 5.32. From Section 12.59 we use the normal form of Proposition 12.59.9 and the reading of [CJS20] in Remark 12.59.10. We also use the theorem of Bennett and Hironaka that the order does not rise under a permissible blowup [Benn70], [Hir64], and the embedded resolution of curves on a regular surface (Volume 4, Section 3.1, and [Kol07, Chapter 1]). The step counts and the run of Example 12.63.20 were computed by machine, with the bookkeeping of labels by hand; they are marked as computed. The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts, with the corrections listed in the Status subsection. Nothing here is in Lean.

### Conventions

Let $k$ be a perfect field of characteristic $p \ge 0$. The case $p = 2$ is allowed throughout. Schemes are excellent and of finite type over $k$, or local rings of such schemes, or their completions. For a regular local ring $A$ with maximal ideal $\mathfrak{m}$ and $0 \ne f \in A$, $\operatorname{ord} f$ is the largest $d$ with $f \in \mathfrak{m}^d$, and $\operatorname{in}(f)$ is the class of $f$ in $\mathfrak{m}^d / \mathfrak{m}^{d+1}$, a form of degree $d$ in the polynomial ring $\operatorname{gr}_{\mathfrak{m}} A$. Since $\operatorname{gr}_{\mathfrak{m}} A$ is a domain, $\operatorname{ord}(fg) = \operatorname{ord} f + \operatorname{ord} g$.

*Directrix.* Let $P$ be a nonzero form in a polynomial ring $\kappa[X_1, \dots, X_N]$ over a field $\kappa$, and let $s$ be a further variable. The *directrix* $\mathrm{Dir}(P)$ is the set of $t \in \kappa^N$ with $P(X + s t) = P(X)$ in $\kappa[X, s]$. It is a subspace: if $t_1, t_2 \in \mathrm{Dir}(P)$, then $P(X + s t_1 + s t_2) = P(X + s t_1) = P(X)$. In coordinates in which $\mathrm{Dir}(P)$ is spanned by the last basis vectors, $P$ does not involve the last variables, because $P(\dots, X_j + s, \dots) - P(\dots, X_j, \dots) = 0$ forces $P$ to be constant in $X_j$. So $\mathrm{Dir}(P)$ is the largest subspace $T$ such that $P$ is a polynomial in linear forms that vanish on $T$. This is the directrix of [CJS20] for a hypersurface. For a hypersurface $X = V(F)$ in a regular scheme $Z$ and a closed point $x \in X$, $\mathrm{Dir}_x(X) = \mathrm{Dir}(\operatorname{in}_x F)$ inside the tangent space $T_x Z$, and $e_x(X) = \dim \mathrm{Dir}_x(X)$. Closed points have perfect residue fields, since $k$ is perfect.

*Boundary and transversality.* The boundary $B$ is a set of regular divisors with simple normal crossings, and the history $O$ assigns to each point $x$ a subset $O(x)$ of the set $B(x)$ of the components of $B$ through $x$. Put $N(x) = B(x) \setminus O(x)$. A set $N(x)$ is *transversal* to $\mathrm{Dir}_x(X)$, written $N(x) \pitchfork \mathrm{Dir}_x(X)$, if the linear forms $d w_E$, for $E = V(w_E) \in N(x)$, are linearly independent on $\mathrm{Dir}_x(X)$. This is the form of the condition of [CJS20] that we use.

*Inputs.* An *input of type $Y_1 Y_2 + G$* is a triple $(Z, W, X)$, where $Z$ is a regular scheme of dimension 5, $W \subseteq Z$ is a regular closed subscheme of dimension 3, $X \subseteq Z$ is a reduced hypersurface that is regular off $W$, and every point of $W$ has an open neighbourhood $Z^\circ$ in $Z$ with these properties. With $V = W \cap Z^\circ$, there is an open immersion $Z^\circ \to \mathbb{A}^2_V$ that maps $W \cap Z^\circ$ onto the zero section, and $X \cap Z^\circ = V(c (Y_1 Y_2 + G))$, where $Y_1, Y_2$ are the coordinates of $\mathbb{A}^2$, $c$ is a unit and $G \in \mathcal{O}(V)$. The ideal of $S = X \cap W$ in $W$ is locally generated by $G$, and we write $G$ for a local generator. For a point $x \in W$, $\operatorname{ord}_x G$ is the order of $G$ in $\mathcal{O}_{W,x}$. The set $\operatorname{Sing}(G, 2)$ is the closed set of points of $W$ with $\operatorname{ord}_x G \ge 2$. A germ $(X, x_0)$ of a 4-dimensional hypersurface in a regular 5-fold is *of type $Y_1 Y_2 + G$* if, after a finite separable extension of the residue field and completion, its equation becomes $c(Y_1 Y_2 + G(u))$ in a regular system of parameters $(Y_1, Y_2, u_1, u_2, u_3)$, with $G \in \kappa[[u]]$. By Proposition 12.59.9, part 1, a double point of dimension 4 with $\bar e = 3$ at a closed point is of this type, with a separable extension of degree at most 2. We assume $G \ne 0$: if $G = 0$, then $X = V(Y_1 Y_2)$ is the union of two regular hypersurfaces that meet transversally along $W$, the singular locus is $W$, and one blowup of $W$ resolves $X$.

*The sequence.* We run the canonical sequence of [CJS20, Remark 5.29] on $(X, B, O)$ with $B = O = \emptyset$. It gives blowups $Z_{n+1} \to Z_n$ in regular centres $D_n \subseteq X_n$, with strict transforms $X_n$ and boundaries $B_n$. The strict transform $W_n$ of $W$ is defined since every centre lies in it (Proposition 12.63.2). We write $G_n$ for a local generator of the ideal of $S_n = X_n \cap W_n$ in $W_n$, $B^W_n$ for the restriction of $B_n$ to $W_n$, and $E = V(w)$ for a component of $B_n$ or of $B^W_n$. For a regular divisor $E = V(w)$ of $W_n$ and $f \in \mathcal{O}_{W_n}$ we call the largest $a$ with $w^a \mid f$ the *exponent* of $E$ in $f$. If $D \subseteq W_n$ is a regular centre with $G_n \in I_D^2$ and $t$ is a local equation of the exceptional divisor of $\mathrm{Bl}_D W_n$, then $G_n / t^2$ is the *controlled transform* of $G_n$.

### What [CJS20] proves

We first record the statements of [CJS20] that this section uses, as the research note and its referee report read them in arXiv:0905.2191v2.

**Remark 12.63.1 (the hypotheses of [CJS20, Theorem 5.28]).** Let $X$ be an excellent scheme embedded in a regular scheme $Z$, with an admissible boundary $(B, O)$ in the sense of [CJS20, Definition 4.29], and let $\tilde\nu$ be the maximal value of the refined Hilbert-Samuel function $H^O = (H, |O|)$. [CJS20, Theorem 5.28] says that the canonical sequence of [CJS20, Remark 5.29] eliminates $\tilde\nu$ in finitely many steps under these conditions.

1. The residue characteristic is 0 or at least $\dim X / 2 + 1$.
2. $\dim X(\tilde\nu) \le 1$.
3. (3$_e$) $e_x(X) \le e$ for every $x \in X(\tilde\nu)$, where $e \le 2$.
4. (4$_e$) $N(x) \pitchfork \mathrm{Dir}_x(X)$ at every $x \in X(\tilde\nu)$ with $e_x(X) = e$. It is a condition only at the points where $e_x$ equals the bound $e$.

The sequence works with labels. Put $Y_n = X_n(\tilde\nu)$. The components of $Y_0$ get the label 0. A component of $Y_n$ that dominates a component of $Y_{n-1}$ inherits its label, and every other component of $Y_n$ gets the label $n$. A step takes the lowest label $i$ present, makes the union $Y^{(i)}$ of the components with label $i$ regular and of normal crossings with the boundary by the canonical resolution of [CJS20] in dimension at most 2, with the same centres in $X$, and then blows up $Y^{(i)}$. A new exceptional component is put into $O$ only where the Hilbert-Samuel function drops [CJS20, (4.11)]. [CJS20, Corollary 4.28] propagates (4$_e$) along the sequence. [CJS20, Lemma 5.30] says that a regular curve that is blown up again and again disappears after finitely many steps. [CJS20, Proposition 5.31] says that the sequence commutes with flat morphisms with geometrically regular fibres. With $O = \emptyset$ on the singular locus, which is the case here (Proposition 12.63.2), the condition (4$_e$) of [CJS20] at a point with $e_x = e$ is the transversality in item 4. Remark 12.59.10 lists where the proof of [CJS20, Theorem 5.28] uses each hypothesis.

Status: a summary of statements of [CJS20], with the numbering of arXiv:0905.2191v2, as read by the research note and its referee. The exact form of the conditions is that of [CJS20]; we use them only as listed here.

Lean: none.

### The reduction to the marked ideal $(G, 2)$

**Proposition 12.63.2 (the reduction).** Let $(Z, W, X)$ be an input of type $Y_1 Y_2 + G$, and run the canonical sequence from $B = O = \emptyset$. For every $n$ the following hold.

1. $(Z_n, W_n, X_n)$ is an input of type $Y_1 Y_2 + G_n$, and $G_{n+1}$ is the controlled transform $G_n / t^2$ of $G_n$ along $D_n$. Near $W_n$, every component of $B_n$ is the pullback of a component of $B^W_n$ along the local projections $\mathbb{A}^2_V \to V$, and $B^W_n$ is the exceptional divisor of the blowups $W_n \to \dots \to W_0 = W$ in the centres $D_0, \dots, D_{n-1}$.
2. $\operatorname{Sing} X_n = \operatorname{Sing}(G_n, 2) \subseteq W_n$, and every singular point is a double point. So the Hilbert-Samuel function of $X_n$ takes one value on $\operatorname{Sing} X_n$.
3. $O_n(x) = \emptyset$ and $N_n(x) = B_n(x)$ at every singular point $x$, and $O_n(x) = B_n(x)$ at every regular point. So $X_n(\tilde\nu) = \operatorname{Sing} X_n$, and the whole sequence is one $\tilde\nu$-elimination.
4. Let $x$ be a closed point of $\operatorname{Sing} X_n$. If $\operatorname{ord}_x G_n \ge 3$, then $\mathrm{Dir}_x(X_n) = T_x W_n$ and $e_x(X_n) = 3$. If $\operatorname{ord}_x G_n = 2$, then $\mathrm{Dir}_x(X_n) = \mathrm{Dir}_x(S_n)$ as subspaces of $T_x W_n \subseteq T_x Z_n$. In that case $e_x(X_n) = e_x(S_n)$, and $e_x = 2$ if $\operatorname{in}_x G_n$ is a nonzero multiple of the square of a linear form, and $e_x \le 1$ otherwise.
5. Let $x$ be a closed point of $\operatorname{Sing} X_n$. Then $N_n(x) \pitchfork \mathrm{Dir}_x(X_n)$ in $T_x Z_n$ if and only if the restrictions of the components of $N_n(x)$ to $W_n$ are transversal to $\mathrm{Dir}_x(X_n)$ in $T_x W_n$. If $\operatorname{ord}_x G_n = 2$, this is transversality to $\mathrm{Dir}_x(S_n)$.

Status: proved here, given the history rule [CJS20, (4.11)] and the restart rule of [CJS20, Corollary 5.26] for part 3. In the formal-local case, parts 1 and 2 and the singular locus of part 4 are Proposition 12.59.9, parts 2 and 3, and part 3 is in the Conventions of Section 12.59.

Lean: none.

*Proof.* We prove parts 1 and 2 together by induction on $n$, and we work on an open set $Z^\circ \subseteq \mathbb{A}^2_V$ as in the Conventions, with $F = Y_1 Y_2 + G$.

Regularity off $W$. Let $x \in X \cap Z^\circ$ with $x \notin W$. Then $Y_1$ or $Y_2$ is a unit at $x$, say $Y_1$. On the open set $\{Y_1 \ne 0\}$ of $\mathbb{A}^2_V$ the map $(v, Y_1, Y_2) \mapsto (v, Y_1, Y_2 + G(v)/Y_1)$ is an automorphism, with inverse $Y_2 \mapsto Y_2 - G/Y_1$, and it maps $X$ onto $V(Y_2)$, which is regular. So $X$ is regular at $x$.

Singular points on $W$. Let $x \in W \cap Z^\circ$ lie over $v \in V$. Then $\mathfrak{m}_x = (Y_1, Y_2) + \mathfrak{m}_v \mathcal{O}_{Z,x}$, and the composite $\mathcal{O}_{V,v} \to \mathcal{O}_{Z,x} \to \mathcal{O}_{Z,x}/(Y_1, Y_2) = \mathcal{O}_{V,v}$ is the identity, so $\mathfrak{m}_x^2 \cap \mathcal{O}_{V,v} = \mathfrak{m}_v^2$. Since $Y_1 Y_2 \in \mathfrak{m}_x^2$, we get $F \in \mathfrak{m}_x^2$ if and only if $G \in \mathfrak{m}_v^2$. So $x \in \operatorname{Sing} X$ if and only if $\operatorname{ord}_v G \ge 2$. At such a point $\operatorname{in}(F) = Y_1 Y_2 + \operatorname{in}_2(G)$, where $\operatorname{in}_2(G)$ is the part of degree 2 and may be 0, so $\operatorname{ord}_x F = 2$. The Hilbert-Samuel function of a hypersurface at a point depends only on its order and on the dimension of the ambient ring, so it is constant on $\operatorname{Sing} X$. This is part 2 for $n = 0$.

The blowup. Let $D = D_n \subseteq \operatorname{Sing} X_n \subseteq W_n$ be the centre. Every point of $D$, generic points included, lies in $\operatorname{Sing}(G_n, 2)$, so $G_n$ has order at least 2 at the generic points of $D$. Since $D$ is regular in the regular scheme $V$, the symbolic and ordinary squares of $I_D$ agree, and $G_n \in I_D^2$. In $Z^\circ$ the ideal of $D$ is $(Y_1, Y_2) + I_D \mathcal{O}$. Let $f_1, \dots, f_c$ be local generators of $I_D$ in $V$. The chart of $\mathrm{Bl}_D \mathbb{A}^2_V$ for $f_j$ is $\mathbb{A}^2$ over the chart $V'_j$ of $\mathrm{Bl}_D V$ for $f_j$, with coordinates $Y'_i = Y_i / f_j$. There $F = f_j^2 (Y'_1 Y'_2 + G_n / f_j^2)$, and $G_n / f_j^2 \in \mathcal{O}(V'_j)$. Since $Y_1 Y_2 \notin I_D^3$, the order of $F$ along $D$ is 2, so $Y'_1 Y'_2 + G_n / f_j^2$ is the equation of the strict transform. The strict transform $W_{n+1} = \mathrm{Bl}_D V$ lies in the union of these charts, which is locally on $W_{n+1}$ of the form $\mathbb{A}^2_{V'}$. The exceptional divisor is $V(f_j)$, the pullback of the exceptional divisor of $\mathrm{Bl}_D V$, and the strict transform of a component of $B_n$ that is the pullback of $V(b)$ with $b \in \mathcal{O}_V$ is the pullback of the strict transform of $V(b)$. In the chart for $Y_1$ the ring is the polynomial ring in $Y'_2 = Y_2 / Y_1$ over the chart for $Y_1$ of the blowup of $\mathbb{A}^1_V$ along $(Y_1) + I_D$. There $F = Y_1^2 (Y'_2 + G_n / Y_1^2)$, and $G_n / Y_1^2$ does not involve $Y'_2$, so the strict transform is regular by the automorphism $Y'_2 \mapsto Y'_2 - G_n / Y_1^2$. The chart for $Y_2$ is the same. This proves part 1 for $n + 1$, and part 2 for $n + 1$ follows as for $n = 0$.

Part 3. By part 2 every singular point $x'$ of $X_{n+1}$ over a singular point $x$ of $X_n$ has the same Hilbert-Samuel function as $x$, so $x'$ is near to $x$, and the history rule [CJS20, (4.11)] gives $O_{n+1}(x') = \tilde O_n(x) \cap B_{n+1}(x')$, where $\tilde O_n(x)$ is the set of strict transforms of the components in $O_n(x)$. Since $O_0 = \emptyset$, induction gives $O_n(x) = \emptyset$ on $\operatorname{Sing} X_n$. Points off the centre do not change. At a regular point the rule puts every component into $O$. Then $H^O = (H, 0)$ is constant on $\operatorname{Sing} X_n$, so $X_n(\tilde\nu) = \operatorname{Sing} X_n$. The procedure of [CJS20, Corollary 5.26] starts a new elimination only when the maximal value drops, and the next value after a double point is a regular point. So the run is one $\tilde\nu$-elimination.

Part 4. Choose a regular system of parameters $u = (u_1, u_2, u_3)$ of $\mathcal{O}_{W_n, x}$. Then $(Y_1, Y_2, u)$ is one of $\mathcal{O}_{Z_n, x}$, and $\operatorname{in}_x F = Y_1 Y_2 + q(u)$ with $q = \operatorname{in}_2 G_n$, or $q = 0$ if $\operatorname{ord}_x G_n \ge 3$. Let $t = (a, b, c)$ with $a, b \in \kappa(x)$ and $c \in \kappa(x)^3$. Then $\operatorname{in}_x F(X + s t) - \operatorname{in}_x F(X) = s (a Y_2 + b Y_1) + s^2 a b + q(u + s c) - q(u)$. The coefficients of $s Y_2$ and of $s Y_1$ are $a$ and $b$, and no other term contains $Y_1$ or $Y_2$. So $t \in \mathrm{Dir}_x(X_n)$ if and only if $a = b = 0$ and $q(u + s c) = q(u)$. This gives $\mathrm{Dir}_x(X_n) = 0 \oplus \mathrm{Dir}(q)$, where $\mathrm{Dir}(q)$ is all of $T_x W_n$ if $q = 0$. If $q \ne 0$, then $\mathrm{Dir}(q) = \mathrm{Dir}_x(S_n)$ by definition. Its dimension is 3 only for $q = 0$, and it is 2 if and only if $q$ is a polynomial in one linear form $l$, that is, $q = c\, l^2$ with $c \in \kappa(x)^*$. The computation holds in every characteristic.

Part 5. By part 1 each component $E$ of $B_n$ through $x$ has a local equation $w$ in $\mathcal{O}_{W_n}$, pulled back to $Z_n$. So $d w$ is a linear form in $d u_1, d u_2, d u_3$ only, and its restriction to $\mathrm{Dir}_x(X_n) \subseteq T_x W_n$ is the restriction of $d(w|_{W_n})$. Linear independence of these restrictions is the same condition in $T_x Z_n$ and in $T_x W_n$. $\square$

**Remark 12.63.3 (Phase I points).** Part 4 of Proposition 12.63.2 needs $\operatorname{ord}_x G_n = 2$.

1. For $G = x^3$ we have $e_x(X) = 3$, while $S = V(x^3)$ has the directrix $V(X)$ and $e_x(S) = 2$. So $e_x(X) \ne e_x(S)$ at points with $\operatorname{ord} G \ge 3$, and the directions $Y_1, Y_2$ are cut out of the directrix of $X$, not added to it.
2. At a point with $e_x(X_n) = 3$, condition (4$_3$) holds: $\mathrm{Dir}_x(X_n) = T_x W_n$, and by part 1 of the proposition the components of $B^W_n$ through $x$ have local equations that are part of a regular system of parameters of $\mathcal{O}_{W_n, x}$, because $B^W_n$ is the exceptional divisor of blowups in regular centres that have normal crossings with the boundary. So their differentials are independent on $T_x W_n$. Thus in this class the hypothesis of [CJS20, Theorem 5.28] that fails at points with $\operatorname{ord} G \ge 3$ is (3$_e$) with $e \le 2$, not (4$_e$). Failures of (4$_e$) matter only at points with $\operatorname{ord} G = 2$ and $\operatorname{in}_2 G = c\, l^2$.

Status: proved here.

Lean: none.

**Proposition 12.63.4 (germs).** Let $(X, x_0) \subseteq (Z, x_0)$ be a germ, and let $\varphi \colon \tilde Z \to Z$ be a flat morphism with geometrically regular fibres whose image contains $x_0$. Put $\tilde X = X \times_Z \tilde Z$.

1. The canonical sequence of $\tilde X$, with the empty boundary, is the pullback of that of $X$.
2. The sequence of $X$ terminates over a neighbourhood of $x_0$ if and only if the sequence of $\tilde X$ terminates over a neighbourhood of $\varphi^{-1}(x_0)$, and the numbers of steps at $x_0$ and over $x_0$ agree.
3. The morphisms of part 1 include the localization at $x_0$, the completion of the local ring, an étale extension of the local ring that induces a finite separable extension of the residue field, and the projection $X' \times \mathbb{A}^1 \to X'$.

So for a germ of type $Y_1 Y_2 + G$ the question of termination is a question about the marked ideal $(G, 2)$ on $\operatorname{Spec} \kappa[[u_1, u_2, u_3]]$.

Status: proved here, given [CJS20, Proposition 5.31]. For the completion and the separable extension this is Proposition 12.59.9, part 4.

Lean: none.

*Proof.* Part 1 is [CJS20, Proposition 5.31]. For part 2, the blowup of a pulled back centre is the pullback of the blowup, because $\varphi$ is flat. Regularity of a local ring ascends along a flat local homomorphism with regular closed fibre and descends along a faithfully flat one [Mat, Theorem 23.7], so $X_n$ is regular at a point over $x_0$ if and only if $\tilde X_n$ is regular at the points over it. For part 3, localization and étale morphisms are flat with geometrically regular fibres, and so is the completion of an excellent local ring. A finite separable extension of the residue field comes from an étale extension of the local ring. In characteristic different from 2 it splits a nondegenerate binary form $Y_1^2 - a Y_2^2$; in characteristic 2 the form $Y_1^2 + Y_1 Y_2 + a Y_2^2$ splits over an Artin-Schreier extension, which is separable. The projection is smooth. $\square$

A global representative of a germ can have other singular points. For example $x^3 + x^2 z - y^2 z + x^5 + y^5 + z^5$ at $p = 2$ has a second point $(1, 0, 1)$ of $\operatorname{Sing}(G, 2)$, an isolated point of order 2 with $\operatorname{in}_2 G = y^2$ (computed). All step counts in this section are counts of the centres over $x_0$.

### Two phases

**Definition 12.63.5 (phases and labels).** In the setting of Proposition 12.63.2, let $n_0$ be the least $n$ such that $\operatorname{ord}_x G_n \le 2$ at every $x \in \operatorname{Sing}(G_n, 2)$, or $n_0 = \infty$ if there is no such $n$. For a germ we take the points over $x_0$. *Phase I* is the range $n < n_0$, and *Phase II* is the range $n \ge n_0$. The labels are those of Remark 12.63.1 with $Y_n = \operatorname{Sing} X_n$. We read "dominates" literally: a component of $Y_n$ dominates a component of $Y_{n-1}$ if it maps onto it. A curve in the exceptional divisor over an isolated point $x_0$ of $Y_0$ then inherits the label of $x_0$. The other reading asks in addition that the two components have the same dimension. When a class $Y^{(i)}$ has dimension 2, which [CJS20, Theorem 5.28] excludes by its condition 2, we use the evident extension of [CJS20, Remark 5.29]: the class is made regular and of normal crossings by the canonical resolution of [CJS20] in dimension 2 and then blown up. A class of dimension 2 has codimension 1 in $W_n$, so its blowup does not change $W_n$ and replaces $G_n$ by $G_n / w^2$.

Status: definition. The extension to classes of dimension 2 is a convention, not a statement of [CJS20]. In every example below the two readings of "dominates" give the same order of centres.

Lean: none.

**Proposition 12.63.6 (Phase II is absorbing).** If $n_0 < \infty$, then for every $n \ge n_0$:

1. $\operatorname{ord}_x G_n = 2$ at every $x \in \operatorname{Sing}(G_n, 2)$;
2. every centre $D_n$ has $\operatorname{ord}_D G_n = 2$, so $S_n$ is normally flat along $D_n$, and $S_{n+1}$ is the strict transform of $S_n$ in $W_{n+1}$;
3. $n + 1$ lies in Phase II again.

Status: proved here, given [Benn70] and [Hir64].

Lean: none.

*Proof.* Part 1 holds at $n = n_0$ by definition. Assume it at $n$. The centre $D = D_n$ lies in $\operatorname{Sing}(G_n, 2)$, where the order is 2, so $G_n$ has order 2 at every point of $D$. A hypersurface of constant order along a regular centre is normally flat along it, and $G_n / t^2$ is then its strict transform. By the theorem of Bennett and Hironaka [Benn70], [Hir64], the order of the strict transform at a point over $D$ is at most the order at its image, so it is at most 2. Points off $D$ do not change. So part 1 holds at $n + 1$, and parts 2 and 3 follow. $\square$

### Phase II as a surface problem

The surface $S_n = V(G_n) \subseteq W_n$ carries a boundary and a history from the 4-fold. Put $B_S = B^W_n$, and let $O_S(x) = \emptyset$ at the singular points of $S_n$ and $O_S(x) = B_S(x)$ at the regular points, as Proposition 12.63.2, part 3, gives for $X_n$.

**Hypothesis 12.63.7 (label robustness (L)).** Let $n_0 < \infty$ with $\dim \operatorname{Sing}(G_{n_0}, 2) \le 1$. Hypothesis (L) for the run says: the canonical sequence of [CJS20, Remark 5.29] for $(S_{n_0}, B_S, O_S)$, started with the labels that the components of $\operatorname{Sing} X_{n_0}$ carry from steps $0, \dots, n_0 - 1$, eliminates $\tilde\nu$ in finitely many steps whenever conditions 1, 2, (3$_2$) and (4$_2$) of Remark 12.63.1 hold for $S_{n_0}$ at its start.

Status: a hypothesis. It is not proved; see Remark 12.63.9.

Lean: none.

**Theorem 12.63.8 (the surface trick, conditional).** Let $(Z, W, X)$ be an input of type $Y_1 Y_2 + G$, or a germ of this type. Assume:

1. $n_0 < \infty$;
2. $\dim \operatorname{Sing}(G_{n_0}, 2) \le 1$;
3. (4$_2$) at $n_0$: $N(x) \pitchfork \mathrm{Dir}_x(X_{n_0})$ at every point $x$ of $\operatorname{Sing} X_{n_0}$ with $e_x(X_{n_0}) = 2$;
4. Hypothesis (L) of Hypothesis 12.63.7.

Then for $n \ge n_0$ the canonical sequence of $X$ is the canonical sequence of $(S_{n_0}, B_S, O_S)$ with inherited labels, and it terminates. This holds for every $p$, including $p = 2$.

Status: conditional. The identification of the two sequences is proved here, given [CJS20, Lemma 4.34(4)] and Remark 12.63.1. Termination is proved given hypotheses 1 to 4, of which 1, 3 and 4 are open in general.

Lean: none.

*Proof.* We compare the two runs step by step from $n_0$ on.

Step 1: the same sets. By Proposition 12.63.6 every centre $D_n$ with $n \ge n_0$ has $\operatorname{ord}_{D_n} G_n = 2$, so $S_{n+1}$ is the strict transform of $S_n$, which is $\mathrm{Bl}_{D_n} S_n$ inside $W_{n+1} = \mathrm{Bl}_{D_n} W_n$. The singular points of $S_n$ are the points of $\operatorname{Sing}(G_n, 2)$, so $\operatorname{Sing} S_n = \operatorname{Sing} X_n$ as sets.

Step 2: the same histories. In Phase II every singular point of $S_n$ is a double point of a surface, so the Hilbert-Samuel function of $S_n$ is constant on $\operatorname{Sing} S_n$. By the argument of Proposition 12.63.2, part 3, the history rule keeps $O_S$ empty on $\operatorname{Sing} S_n$. So both histories are empty on the singular locus, both refined functions $H^O$ are constant there, and $X_n(\tilde\nu) = \operatorname{Sing} X_n = \operatorname{Sing} S_n = S_n(\tilde\nu)$.

Step 3: the same labels. The labels of Remark 12.63.1 are defined from the sets $Y_n$ alone, so they agree.

Step 4: the same centres. A step of either run resolves $(Y^{(i)}, B_Y)$ and then blows up $Y^{(i)}$. The resolution depends only on $Y^{(i)}$ and on the boundary $B_Y$ induced on it, and $B_Y$ is the same whether it is induced from $B_n$ on $X_n$ or from $B_S$ on $S_n$ [CJS20, Lemma 4.34(4)]. The centres lie in $Y^{(i)} \subseteq S_n \subseteq W_n$, so blowing them up in $Z_n$ or in $W_n$ gives the same strict transforms of $S_n$.

Step 5: admissibility. The pair $(B_S, O_S)$ is admissible in the sense of [CJS20, Definition 4.29]. At a singular point $x$ of the hypersurface $S_n$ of $W_n$ the Zariski tangent space is $T_x S_n = T_x W_n$, so transversality of $N_S(x)$ to $T_x S_n$ says only that $B_S$ has normal crossings at $x$, which holds by Proposition 12.63.2, part 1. At regular points $N_S = \emptyset$. We do not use [CJS20, Lemma 4.34(2)]: it goes from $Y$ to $X$, not from $X$ to $Y$.

Step 6: the conditions of [CJS20, Theorem 5.28] for $S_{n_0}$. Condition 1 holds for every $p$, since $\dim S / 2 + 1 = 2$. Condition 2 is hypothesis 2. Condition (3$_2$) holds because $e_x(S) \le \dim S = 2$. Condition (4$_2$) is hypothesis 3, transported to $S$ by Proposition 12.63.2, parts 4 and 5, which apply because $\operatorname{ord} G = 2$ on the singular locus. [CJS20, Corollary 4.28] propagates (4$_2$) along the run. By Proposition 12.63.6 the run stays in Phase II.

By Steps 1 to 4 the sequence of $X$ from $n_0$ on is the sequence of $(S_{n_0}, B_S, O_S)$ with inherited labels, and by Step 6 and hypothesis 4 it terminates. $\square$

**Remark 12.63.9 (the gap in Hypothesis (L)).** [CJS20] prove Theorem 5.28 for a run that starts with all labels 0. Theorem 12.63.8 starts in the middle of a run. The proof of [CJS20, Theorem 5.28], in Steps 4 to 9, uses the start in an essential way.

1. Step 5 resolves only $Y_0$. Claim 1 then says that every class $Y^{(i)}_m$ is regular and permissible for the boundary, because each class with $i > 0$ was born from point blowups on $Y_0$ and is a union of points and projective lines (Step 1). With inherited labels, a higher class can be any curve, singular or without normal crossings with $B$.
2. Claims 2 and 3 say that classes of different labels are disjoint. They use that new classes are created by blowing up regular centres inside one class. With inherited labels, classes can meet from the start. For instance, in Example 12.63.20 the curves $C'$ and $L$ of different labels meet at $Q$.
3. Claim 4, that $Y_n$ is regular for large $n$, is derived from Claims 1 to 3 and Lemma 5.30.

What survives unchanged is Lemma 5.30, Steps 1, 2 and 9, which are local and do not use labels, and the gluing of Step 8. Step 8 already restarts the canonical sequence on a set of isolated points, so [CJS20] accept a relabelling that keeps the order. A proof of (L) could go by induction on the number of label classes present at $n_0$: treat the lowest class, resolve it by finitely many point blowups (the canonical resolution of [CJS20] for curves), and bound its curve blowups by Lemma 5.30. The work is to show that the higher classes, which these blowups may change, do not feed new components back into lower labels. This is plausible, since labels are only inherited or new, but it is in neither [CJS20] nor the research note.

Status: a reading of the proof of [CJS20, Theorem 5.28] by the referee of the research note. (L) is open.

Lean: none.

**Remark 12.63.10 (the history of the 4-fold and the history of $S$).** The surface $S$ has its own canonical sequence, with its own history. In Phase I the blowups at points where $S$ has order at least 3 make the exceptional divisors old for $S$, since the Hilbert-Samuel function of $S$ drops there, and with that history (4$_2$) would hold trivially at the start of Phase II. But $\tilde\nu$ is a maximal value of $H^O = (H, |O|)$, not of $H$, so a change of $O$ can change $X(\tilde\nu)$ and the centres. Theorem 12.63.8 uses the history of the 4-fold, empty on the singular locus, and then (4$_2$) is a real condition (Proposition 12.63.12). We do not know a double point of our shape on which the two strategies choose different centres. The idealistic algorithm of [CPS26] starts with its own fresh history, so the comparison of its centres with ours is the same question (Remark 12.63.23).

Status: an observation; whether the two strategies differ on some input is open.

Lean: none.

**Remark 12.63.11 (maximal contact and $p = 2$ in Phase II).** Let $x$ be a point of Phase II with $e_x = 2$.

1. If $p \ne 2$, then after a change of coordinates in $\widehat{\mathcal{O}}_{W, x}$, by Weierstrass preparation and by completing the square, $G = c (u_1^2 + g(u_2, u_3))$ with $c$ a unit. Since $b = 2 < p$, the hypersurface $V(u_1)$ has maximal contact with $(G, 2)$ [Gir75], and (4$_2$) at $x$ says that the components of $N(x)$ meet $V(u_1)$ transversally. So for $p \ge 3$ Phase II is a marked ideal $(g, 2)$ of dimension 2 together with the condition that $V(u_1)$ stays transversal to the new boundary, and that condition is (4$_2$).
2. If $p = 2$ and $\operatorname{in}_2 G = l^2$, the condition $b < p$ of [Gir75] fails, since $d(l^2) = 0$, and there is no hypersurface of maximal contact of this form. [Nar83] gives a hypersurface in characteristic 2 whose locus of maximal order is not contained in any regular hypersurface, even locally. The space $W$ itself has maximal contact for $X$ in every characteristic, because $Y_1 Y_2$ is not the square of a linear form (Proposition 12.63.2).
3. Theorem 12.63.8 does not use maximal contact. It uses [CJS20] for surfaces, which holds for $p = 2$. So in Phase II the characteristic 2 is not by itself an obstruction for this class, given (4$_2$) and (L). The obstruction is Phase I, in every characteristic.

Status: an assessment, with parts 1 and 2 given [Gir75] and [Nar83]. It refines item (b) of Remark 12.56.14, part 4, for this class.

Lean: none.

### Condition (4$_2$) and Lemma T

**Proposition 12.63.12 ((4$_2$) can fail at the start of Phase II).** Let $G = x^3 + x^2 z - y^2 z + z^4$, in any characteristic, and consider the germ at the origin $x_0$.

1. $\operatorname{ord}_{x_0} G = 3$, so $e_{x_0} = 3$, and $x_0$ is an isolated point of $\operatorname{Sing}(G, 2)$ near $x_0$. The first centre over $x_0$ is $x_0$.
2. After the blowup of $x_0$, with exceptional divisor $E_1$, every chart has $G_1 = w h$ with $E_1 = V(w)$ and $V(h)$ regular along $E_1$. So $\operatorname{Sing}(G_1, 2)$ is the curve $C = E_1 \cap V(h)$ near $E_1$, the order is 2 along it, and $n_0 = 1$.
3. At the origin $P$ of the $z$-chart, $\operatorname{in}_P G_1 = z^2$, so $e_P = 2$ and $\mathrm{Dir}_P = V(Z)$. Here $N(P) = B(P) = \{E_1\}$ with $E_1 = V(z)$, and $T_P E_1 = V(Z)$ contains $\mathrm{Dir}_P$. So (4$_2$) fails at $P$, and Theorem 12.63.8 does not apply.

The run terminates by Lemma 12.63.13. It takes 4 steps at the origin for $p = 0, 3, 5, 7$ and 9 steps for $p = 2$ (computed).

Status: parts 1 to 3 proved here. The step counts are computed.

Lean: none.

*Proof.* The form of degree 3 is $x^3 + x^2 z - y^2 z \ne 0$. We prove part 2 first. In the $z$-chart, $x = x_1 z$ and $y = y_1 z$, so $G = z^3 (x_1^3 + x_1^2 - y_1^2 + z)$ and $G_1 = z h$ with $h = z + x_1^3 + x_1^2 - y_1^2$; here $\partial h / \partial z = 1$. In the $x$-chart, $y = y_2 x$ and $z = z_2 x$, and $G_1 = x h$ with $h = 1 + z_2 - y_2^2 z_2 + x z_2^4$. On $V(x, h)$ we have $z_2 \ne 0$, since $h = 1$ when $x = z_2 = 0$, so $\partial h / \partial x = z_2^4 \ne 0$. In the $y$-chart, $x = x_3 y$ and $z = z_3 y$, and $G_1 = y h$ with $h = x_3^3 + x_3^2 z_3 - z_3 + y z_3^4$. On $V(y, h)$, if $z_3 \ne 0$ then $\partial h / \partial y = z_3^4 \ne 0$, and if $z_3 = 0$ then $x_3 = 0$ and $\partial h / \partial z_3 = -1$. These derivatives are formal derivatives of polynomials, so the computation holds in every characteristic. So $V(h)$ is regular at every point of $E_1 \cap V(h)$, and hence on a neighbourhood of $E_1$, since $E_1$ is proper over $x_0$. Since $w$ and $h$ have order at most 1 there, $\operatorname{Sing}(G_1, 2)$ is $E_1 \cap V(h)$ near $E_1$, with order 2 (Lemma 12.63.13, part 1). For part 1, if $\operatorname{Sing}(G, 2)$ contained a curve or a surface through $x_0$, its strict transform would meet $E_1$ and would lie in $\operatorname{Sing}(G_1, 2)$ off $E_1$, where $G_1$ is a unit times $h$ near $E_1$. This contradicts the regularity of $V(h)$ near $E_1$. So $Y_0 = \{x_0\}$ near $x_0$, and $x_0$ is the first centre over $x_0$. For part 3, $G_1 = z^2 + z(x_1^2 - y_1^2) + z x_1^3$, whose part of degree 2 is $z^2$. By Proposition 12.63.2, part 3, $O(P) = \emptyset$. $\square$

At $p = 2$ the tangent cone is $x^3 + x^2 z + y^2 z = x^3 + z (x + y)^2$, a cuspidal cubic, so $C$ has a cusp at $P$. This is why the count at $p = 2$ is that of the cusp in Example 12.63.14.

The next lemma is the shape that occurs in Proposition 12.63.12 and in every example below. We call it Lemma T.

**Lemma 12.63.13 (Lemma T: Phase II next to an exceptional divisor).** Let $n \ge 0$ and let $U \subseteq W_n$ be open. Assume that $E \subseteq U$ is a component of $B^W_n|_U$ and that the ideal of $S_n$ on $U$ is $I_E I_V$, where $V \subseteq U$ is a regular closed subscheme of codimension 1 that contains no component of $E$. Locally $G_n = c\, w h$ with $E = V(w)$, $V = V(h)$ and $c$ a unit.

1. $\operatorname{Sing}(G_n, 2) \cap U = E \cap V$, and $\operatorname{ord}_x G_n = 2$ at every $x \in E \cap V$.
2. Let $U' \subseteq W_{n+1}$ be the preimage of $U$, and $E'$, $V'$ the strict transforms. Then $U'$, $E'$, $V'$ satisfy the hypothesis again, and the new exceptional divisor has exponent 0 in $G_{n+1}$ on $U'$.
3. Let $\Delta = \operatorname{div}(h|_E) = \sum_j m_j c_j$, a Cartier divisor on the regular surface $E$ with irreducible components $c_j$, and let $T$ be the reduced curve on $E$ formed by $\operatorname{Supp} \Delta$ and the traces on $E$ of the other components of $B^W_n$. The centre $D_n \cap U$ is a disjoint union of closed points and of curves $c_j$. If $c_j$ is blown up, then $E' \cong E$ and $\Delta' = \Delta - c_j$, and $T' = T$. If a closed point $y$ is blown up, then $E' = \mathrm{Bl}_y E$ with exceptional curve $\ell$, $\Delta'$ is the strict transform of $\Delta$ plus $(\operatorname{mult}_y \Delta - 1) \ell$, and $T'$ is the reduced total transform of $T$.
4. A closed point $y$ of $U$ is a centre only if $T$ does not have simple normal crossings at $y$, or $y$ is a node of $T$ whose two branches are components of $\operatorname{Supp} \Delta$ with the same label.
5. Only finitely many centres of the canonical sequence meet the preimages of $U$. In particular, if the preimage of $U$ contains $\operatorname{Sing} X_n$, the sequence terminates.

Status: proved here, given [CJS20, Remark 5.29] and the canonical resolution of [CJS20] for curves in part 4, and the labels of Remark 12.63.1 and the embedded resolution of curves on a regular surface in part 5.

Lean: none.

*Proof.* Part 1. At a point $x \in U$ the orders of $w$ and $h$ are at most 1, since $E$ and $V$ are regular, and $\operatorname{ord}_x G_n = \operatorname{ord}_x w + \operatorname{ord}_x h$. So $\operatorname{ord}_x G_n \ge 2$ if and only if $x \in E \cap V$, and then it is 2.

Part 2. Every centre meeting $U$ lies in $\operatorname{Sing} X_n$, so its intersection with $U$ lies in $E \cap V$ by part 1. Let $D$ be a component of $D_n \cap U$ and $t$ a local equation of the exceptional divisor. Since $E$ and $V$ are regular and contain $D$, $w$ and $h$ have order exactly 1 along $D$, so $w = t w'$ and $h = t h'$, where $w'$ and $h'$ define the strict transforms, which are regular: $\mathrm{Bl}_D E$ and $\mathrm{Bl}_D V$ are blowups of regular surfaces in a point or in a Cartier divisor. So $G_{n+1} = G_n / t^2 = c\, w' h'$, and the exponent of the new divisor is 0. The strict transform $V'$ contains no component of $E'$: by the computation in part 3, the restriction of $h'$ to $E'$ is the pullback of $h|_E \ne 0$ divided by a power of a local equation of the trace of the new exceptional divisor, so it is not zero. Hence the hypothesis holds on $U'$.

Part 3. By part 1, $D_n \cap U \subseteq E \cap V = \operatorname{Supp} \Delta$. A component of $D_n \cap U$ of dimension 1 is open in a component of $D_n$ and closed in $U$, so it is an irreducible closed curve in $\operatorname{Supp} \Delta$, that is, some $c_j$. If $c_j$ is blown up, then $c_j$ is a Cartier divisor on $E$, so $E' = \mathrm{Bl}_{c_j} E \cong E$, and the trace of the new exceptional divisor on $E'$ is $c_j$. Restricting $h = t h'$ to $E'$ gives $h|_E = t|_E \cdot h'|_{E'}$ with $\operatorname{div}(t|_E) = c_j$, so $\Delta' = \Delta - c_j$. The support of $\Delta'$ and the traces form $T$ again. If a closed point $y$ is blown up, then $E' = \mathrm{Bl}_y E$, the trace of the new exceptional divisor is $\ell$, and $h|_E$ pulls back to $t^{\operatorname{mult}_y \Delta}$ times the strict transform. Dividing by $t$ gives the formula for $\Delta'$. The support of $\Delta'$ together with the strict transforms of the traces and $\ell$ is the reduced total transform of $T$.

Part 4. A closed point is a centre in one of two ways. Either it is a class $Y^{(i)}$ or a component of one, which cannot happen in $U$, since $\operatorname{Sing} X_n \cap U = \operatorname{Supp} \Delta$ is a curve without isolated points. Or it is a centre of the canonical resolution of $(Y^{(i)}, B_Y)$ for a curve $Y^{(i)} \subseteq \operatorname{Supp} \Delta$, and the centres of that resolution lie over the points where $Y^{(i)}$ is not regular or does not have normal crossings with $B$, by [CJS20, Remark 5.29] and the canonical resolution of curves in [CJS20]. Let $y$ be a point where $T$ has simple normal crossings and which is not a node of two components of $\operatorname{Supp} \Delta$ with the same label. Then $T$ has at most two branches at $y$, both regular and transversal, and at most one of them lies in $Y^{(i)}$, since the components of $Y^{(i)}$ have the label $i$. So $Y^{(i)}$ is regular at $y$. If another component $F$ of $B^W_n$ passes through $y$, its trace is the second branch, and with $F = V(f)$ and $Y^{(i)} = V(w, g)$ near $y$ the functions $w, f, g$ form a regular system of parameters of $\mathcal{O}_{W_n, y}$, because $f|_E$ and $g|_E$ form one of $\mathcal{O}_{E, y}$. A third component of $B^W_n$ through $y$ would give a third branch of $T$. So $Y^{(i)}$ has normal crossings with $B^W_n$ at $y$, and by Proposition 12.63.2, part 1, with $B_n$. So $y$ is not a centre.

Part 5. By part 3 the curve blowups leave the pair $(E, T)$ unchanged up to isomorphism. By part 4 every point centre is of one of two kinds: a point where the current total curve does not have simple normal crossings, or a node of two components of $\operatorname{Supp} \Delta$ with the same label. The blowup of a point $y$ where $T$ has simple normal crossings is an isomorphism over the other points, and $T'$ has simple normal crossings at every point over $y$, since $\ell$ meets the strict transforms of the at most two branches transversally at distinct points. So these blowups do not change the set of points where the total curve fails to have simple normal crossings, or the local form of the curve there. A reduced curve on a regular surface has finitely many points where it does not have simple normal crossings, and every sequence of blowups of such points of the reduced total transform is finite. This is the embedded resolution of curves on a regular surface: Volume 4, Theorem 3.1.8 for the singular points of the strict transform, and Proposition 3 in its proof for the rest, which holds for any residue field; see also [Kol07, Chapter 1]. Over a perfect field we may pass to $\bar k$: the base change of the blowup of a closed point is the blowup of the finitely many points over it, and a point where $T$ fails to have simple normal crossings lies under points where $T_{\bar k}$ fails too, since regularity over a perfect field is geometric. So only finitely many point centres of the first kind meet the preimages of $U$. For the second kind, let $\nu$ be the number of nodes of $T$ whose two branches are components of $\operatorname{Supp} \Delta$ with the same label. A curve blowup does not change $\nu$, since it creates no new component of $\operatorname{Supp} \Delta$. A point blowup at $y$ does not change the curve away from $y$, and a node over $y$ lies on $\ell$, with $\ell$ as one branch. If $\ell$ is a component of $\operatorname{Supp} \Delta'$, it maps onto the point $y$, so it dominates no component of the singular locus and gets a new label, which no other component of $\operatorname{Supp} \Delta'$ carries: the other curves born at the same step lie over other points and do not meet $\ell$. So no point blowup raises $\nu$, and a blowup of the second kind lowers it by 1. Hence there are at most $\nu$ point centres of the second kind, with $\nu$ taken at step $n$. After the last point centre, each centre meeting the preimage of $U$ is a union of curves $c_j$ and lowers $\sum_j m_j$, which is finite since $U$ is Noetherian. So only finitely many centres meet the preimages of $U$. This argument does not use the order of the centres, so it holds for the global sequence, whatever centres it takes outside $U$. If the preimage of $U$ contains the singular locus, every centre meets it, and the sequence stops. $\square$

The research note stated Lemma T with the hypothesis $G = w (w a + g)$, $a$ a unit. That hypothesis is too weak, since $V(w a + g)$ need not be regular near $E$ if $g$ involves $w$, and too strong, since $a$ vanishes at some singular points in the examples of three lines and of a conic and a line below. The hypothesis of Lemma 12.63.13 persists by part 2.

**Example 12.63.14 (Lemma T on four cubic cones).** The text after Problem 12.59.16 names the germs whose cubic part is nodal, cuspidal or three lines as first tests. For the four polynomials in the table, after the blowup of $x_0$ every chart has $G_1 = w h$ with $V(h)$ regular along $E_1$, so Lemma 12.63.13 applies from step 1 on. The first chart shown is the chart in which the curve $C = E_1 \cap V(h)$ has its singular point.

| $G$ | tangent cone | first chart | $p$ | steps at $x_0$ |
|---|---|---|---|---|
| $x^3 + x^2 z - y^2 z + z^4$ | nodal cubic | $z(z + x^3 + x^2 - y^2)$ | $0, 3, 5, 7$ | 4 |
| $x^3 + x^2 z - y^2 z + z^4$ | cuspidal cubic | $z(z + x^3 + (x+y)^2)$ | $2$ | 9 |
| $y^2 z - x^3 + z^4$ | cuspidal cubic | $z(z - x^3 + y^2)$ | $0, 2, 3$ | 9 |
| $xyz + x^4 + y^4 + z^4$ | three lines | $x(x(1 + y^4 + z^4) + yz)$ | $0, 2, 3$ | 4 |
| $z(xy - z^2) + x^4 + y^4$ | conic and line | $x(x(1 + y^4) + yz - z^3)$ | $0, 2, 3$ | 4 |

For the nodal cubic the centres are $x_0$, the node $P$ of $C$, the strict transform $C'$, and the line $L = E_2 \cap E_1'$. For the cusp, the cusp of $C$ and then the tangency of $C'$ with the next exceptional line need point blowups before $C'$ has normal crossings, which is why the count is 9.

Status: the shape $G_1 = w h$ is checked as in Proposition 12.63.12. The step counts are computed, with the bookkeeping of labels by hand, and the referee checked them by hand.

Lean: none.

### Families that terminate

**Theorem 12.63.15 (smooth tangent cone).** Let $(X, x_0)$ be a germ of type $Y_1 Y_2 + G$ with $\operatorname{ord}_{x_0} G = d \ge 3$, and assume that the plane curve $V(G_d) \subseteq \mathbb{P}^2_{\kappa}$ of the form $G_d$ of degree $d$ is regular. Then the canonical sequence terminates over $x_0$ after exactly $1 + \lfloor (d - 2)/2 \rfloor + [d \text{ odd}]$ blowups, where $[d \text{ odd}]$ is 1 for odd $d$ and 0 for even $d$. This holds for every $p$.

Status: proved here, given the convention of Definition 12.63.5 for classes of dimension 2.

Lean: none.

*Proof.* Blow up $x_0$, with exceptional divisor $E_1 \cong \mathbb{P}^2_\kappa$. In the chart where $w = u_1$ and $u_j = w u'_j$ for $j = 2, 3$, $G = w^d (G_d(1, u'_2, u'_3) + w R)$, so $G_1 = G / w^2 = w^{d-2} h$ with $h|_{E_1} = G_d(1, u'_2, u'_3)$, and the other charts are the same. Since $V(G_d)$ is regular, $h|_{E_1} \notin \mathfrak{m}_{E_1, y}^2$ at every point $y$ of $E_1 \cap V(h)$. Since $\mathfrak{m}_{E_1, y} = \mathfrak{m}_y / (w)$, this gives $h \notin \mathfrak{m}_y^2$, and $w, h$ are part of a regular system of parameters at $y$. So $V(h)$ is regular near $E_1$, and $C = E_1 \cap V(h)$ is a regular curve along which $E_1$ and $V(h)$ meet transversally. As in Proposition 12.63.12, $x_0$ is isolated in $\operatorname{Sing}(G, 2)$, so it is the first centre. Off $E_1$ near $E_1$ the order of $G_1$ is that of $h$, at most 1.

Let $r = d - 2$. If $r \ge 2$, then $\operatorname{Sing}(G_1, 2) = E_1$ near $E_1$: a regular surface with normal crossings with $B^W = \{E_1\}$, and the only class. It is blown up, which does not change $W$ and gives $w^{r-2} h$. The new component of $B$ restricts to $E_1$ on $W$, and the strict transform of the old one does not meet the new $W$, so $B^W = \{E_1\}$ again, and the new singular component $E_1$ inherits the label. After $\lfloor r/2 \rfloor$ such steps the exponent is $r \bmod 2$. If it is 0, then $G = h$ has order at most 1 near $E_1$, and the run is over. If it is 1, then $\operatorname{Sing} = C$, a regular curve with normal crossings with $E_1$, since $w, h$ are part of a regular system of parameters. It is blown up once, and then $G = w' h'$ with $V(w') \cap V(h') = \emptyset$, because the strict transforms of two transversal regular surfaces along their intersection curve are disjoint. The total is $1 + \lfloor (d-2)/2 \rfloor + [d \text{ odd}]$. $\square$

For $d = 3, 4, 5, 6$ the count is $2, 2, 3, 3$. For $d = 3$ this is the count of Example 12.59.11, where $G$ is minus a smooth plane cubic. The Fermat curve $x^d + y^d + z^d$ is regular if and only if $p \nmid d$, so the Fermat quartic takes 2 steps for $p \ne 2$ and the Fermat quintic 3 steps for $p \ne 5$. At $p = 2$ the quartic is $(x + y + z)^4$, outside the hypothesis: $\operatorname{Sing}(G, 2)$ is the plane $V(x + y + z)$, blown up twice ($l^4 \to l^2 \to 1$), so 2 steps. At $p = 5$ the quintic is $(x + y + z)^5$, and the plane is blown up twice ($l^5 \to l^3 \to l$), so 2 steps, not 3.

**Theorem 12.63.16 (squares).** Let $G = c\, s^2$ with $c$ a unit and $V(s) \subseteq W$ a reduced surface.

1. For every $n$, $G_n = c_n (M_n s_n)^2$, where $c_n$ is a unit, $s_n$ defines the strict transform of $V(s)$, and $M_n = \prod_i w_i^{a_i}$ is a monomial in the components $E_i = V(w_i)$ of $B^W_n$. So $\operatorname{Sing}(G_n, 2) = V(M_n s_n)$ is empty or of pure dimension 2.
2. As long as $V(s_n) \ne \emptyset$, the class of lowest label is $V(s_n)$, with label 0. The steps are the steps of the canonical resolution of $(V(s_n), B)$ by [CJS20] in dimension 2, and then one blowup of $V(s_n)$, which replaces $G_n$ by $c_n M_n^2$.
3. After that, the singular locus is the union of the $E_i$ with $a_i \ge 1$. Each class is a disjoint union of such $E_i$, regular and with normal crossings with $B$, and its blowup lowers each of its $a_i$ by 1 and creates no new component.
4. So the sequence terminates after the resolution of $(V(s), B)$ and at most $1 + \sum_i a_i$ further steps, with the $a_i$ taken when $V(s_n)$ is blown up.

Status: proved here, given [CJS20] for surfaces (Volume 4, Theorem 3.1.4) and the convention of Definition 12.63.5 for classes of dimension 2. This holds for every $p$.

Lean: none.

*Proof.* Part 1 by induction. Let $D$ be a centre. It lies in $V(M_n s_n)$. Put $\alpha = \operatorname{ord}_D s_n \ge 0$ and $\beta = \operatorname{ord}_D M_n$, so $\alpha + \beta \ge 1$, and write $s_n = t^\alpha s_{n+1}$ and $M_n = t^\beta M'$ with $t$ the new exceptional equation. Then $G_n / t^2 = c_n (t^{\alpha + \beta - 1} M' s_{n+1})^2$, a square of the same form. The research note said that $\alpha = 1$, which is false in general, since a centre inside a singular curve of $V(s_n)$ can have higher order; only the formula is used. Part 2. The strict transforms of $V(s)$ dominate it and keep the label 0, which is the lowest label, so the strategy resolves this class first, with the convention for classes of dimension 2, and then blows it up. Since $V(s_n)$ is then a regular divisor of $W_n$, this blowup does not change $W_n$ and divides $G_n$ by $s_n^2$. Part 3. After that, $\operatorname{Sing}(G_n, 2) = V(M_n)$ is the union of the $E_i$ with $a_i \ge 1$. Components of the same label were born at the same step over disjoint components of a regular centre, or inherited from such, so they are disjoint. The blowup of $E_i$, of codimension 1 in $W_n$, gives a new component of $B$ whose trace on $W_n$ is $E_i$ itself, with exponent $a_i - 1$, and it inherits the label. Part 4 follows, using termination of the resolution of [CJS20] for surfaces. $\square$

At $p = 2$ a square is the worst case for maximal contact, and the strategy handles it without maximal contact. For instance, at $p = 2$ the polynomial $(y^2 + xz)^2 + x^6 + z^6$ equals $(y^2 + xz + x^3 + z^3)^2$, and the theorem applies with the reduced surface $s = y^2 + xz + x^3 + z^3$.

**Theorem 12.63.17 (two variables).** Let $p = 0$ or $p \ge 3$, and let $(X, x_0)$ be a germ of type $Y_1 Y_2 + G$ with $G \in \kappa[[u_1, u_2]]$. Then the canonical sequence terminates over $x_0$.

Status: proved here, given [CJS20, Theorem 5.28 and Proposition 5.31].

Lean: none.

*Proof.* Let $A' = \kappa[[Y_1, Y_2, u_1, u_2]]$ and $X' = V(Y_1 Y_2 + G)$ in $\operatorname{Spec} A'$, a 3-fold. The map $A' \to A' [[u_3]]$ is flat with geometrically regular fibres, and $X$ is the pullback of $X'$, so by Proposition 12.63.4 it suffices to treat $X'$. Proposition 12.63.2 holds for $X'$ with $W' = V(Y_1, Y_2)$, a regular surface, with the same proof. We check the conditions of Remark 12.63.1 for $X'$ at the start. Condition 1 needs $p \ge 3/2 + 1$, that is, $p \ge 3$ or $p = 0$. Condition 2 holds, because $X'(\tilde\nu) = \operatorname{Sing}(G, 2)$ lies in the curve $V(G)$ of the surface $W'$. Condition (3$_2$) holds, because $\mathrm{Dir}_x(X') \subseteq T_x W'$ has dimension at most 2 by part 4 of Proposition 12.63.2. Condition (4$_2$) holds, because $B = \emptyset$ at the start, and [CJS20, Corollary 4.28] propagates it. So [CJS20, Theorem 5.28] applies, and the sequence of $X'$ eliminates $\tilde\nu = $ the double points in finitely many steps. $\square$

For $p = 2$ the argument fails at condition 1, and the question becomes the question for 3-folds in characteristic 2, which is also open. For $G = y^3 + x^{10}$ the line $V(x, y)$ has order 3, and its blowup gives $x (y'^3 + x^7)$, of order 4 at the origin of the chart. So the order rises in Phase I, and the theorem still gives termination.

**Proposition 12.63.18 (the vertex $xyz$).** Let $G = x y z$, in any characteristic.

1. Let $y$ be a point where $G = c\, w_1 w_2 w_3$ with $w_1, w_2, w_3$ part of a regular system of parameters and $c$ a unit. In each of the three charts of the blowup of $y$ that meet the strict transforms of two of the $V(w_i)$, the origin is again such a point, with the new exceptional divisor as one of the three. So a rule that blows up such points never stops.
2. The canonical sequence takes 3 steps at the origin: the origin, then the three strict transforms of the axes with label 0, then the three lines of $E_1$ with label 1.

Status: proved here.

Lean: none.

*Proof.* Part 1. In the $w_1$-chart, $w_2 = w_1 w'_2$ and $w_3 = w_1 w'_3$, so $G = c\, w_1^3 w'_2 w'_3$ and $G / w_1^2 = c\, w_1 w'_2 w'_3$. Part 2. $\operatorname{Sing}(G, 2)$ is the union of the three axes, all of label 0, and the class is not regular at the origin. Its canonical resolution blows up the origin, the only singular point of the union. After that the strict transforms of the axes are disjoint, regular, and transversal to $E_1$, and in the $x$-chart $G_1 = w y' z'$ with $E_1 = V(w)$. The singular locus consists of the strict transforms of the axes, with label 0, and the three lines $E_1 \cap V(x')$, $E_1 \cap V(y')$, $E_1 \cap V(z')$, with label 1, which map to the origin and so dominate no component of $Y_0$. The class of label 0 is blown up. The strict transform of the $z$-axis, $V(x', y')$, passes through the point where the lines $E_1 \cap V(x')$ and $E_1 \cap V(y')$ meet, and is transversal to both, so its blowup separates them. Each new exceptional divisor has exponent $1 + 1 - 2 = 0$. Now the class of label 1 is three disjoint regular lines, each the transversal intersection of $E_1$ with a strict transform of a coordinate plane. Their blowup separates these surfaces, with exponent 0 for the new divisors, and the singular locus is empty. $\square$

So the labels matter: they make the curves through a vertex, which are older than the exceptional divisor of the vertex, go first, and the loop of part 1 does not occur.

**Remark 12.63.19 (a toric model for monomials).** For $G = x^a y^b z^c$ the research note ran a toric model of the strategy. The boundary is the set of coordinate planes and all later exceptional divisors, the fan carries the exponents $d_\rho$ of the rays, the singular locus consists of the rays with $d \ge 2$, which are surfaces, and of the 2-dimensional cones whose two rays have $d = 1$, which are curves. No cone of dimension 3 is a component. A blowup of a cone $\sigma$ of dimension 2 or 3 is the star subdivision, with new exponent $\sum_{\rho \in \sigma} d_\rho - 2$, and a blowup of a ray lowers its exponent by 2. The resolution of a class is simplified: the model blows up the strata of the lowest class through the most components first, and among those the smallest. The model ignores the refinement by $O$, and it uses the equal-dimension reading of "dominates", which agrees with the literal one here, since a curve over a blown up point never maps onto a curve.

1. For all $(a, b, c) \in [0, 6]^3$, with all initial labels 0, every run terminates, after at most 19 steps.
2. For 5000 random initial label assignments, with labels from 0 to 3, every run terminates, after at most 34 steps.
3. $(3, 5, 2)$ takes 13 steps, and $(1, 1, 1)$ takes 3, as in Proposition 12.63.18.

Status: computed, in a model that simplifies the strategy. Termination for all exponents is not proved. A candidate invariant is the lexicographically ordered multiset of the pairs (label, exponent) over the components of the singular locus.

Lean: none.

### Phase I

**Example 12.63.20 (a run in characteristic 2).** Let $p = 2$ and $G = x^3 + x^2 z - y^2 z + x^5 + y^5 + z^5$. For $p = 0, 3, 5, 7$ the run takes 4 steps at the origin: $x_0$, the node $P$, the curve $C'$, and then $L$ and $\Gamma$ together (computed). For $p = 2$ the run takes 10 blowups at the origin $x_0$, and it shows three phenomena of Phase I that the examples above do not have.

The first steps can be checked by hand. In the $z$-chart of the blowup of $x_0$,
$$G_1 = z h_1, \qquad h_1 = x^3 + (x + y + z)^2 + z^2 (x^5 + y^5),$$
since $x^2 - y^2 + z^2 = (x + y + z)^2$ at $p = 2$. So the tangent cone $x^3 + z(x + y)^2$ is cuspidal, exactly as for the polynomial of Proposition 12.63.12, and $\operatorname{ord}_P G_1 = 3$ at the origin $P$ of the chart, so $e_P = 3$ and Phase I goes on. In the $x$-chart of the blowup of $P$,
$$G_2 = x z h, \qquad h = x + (1 + y + z)^2 + x^5 z^2 (1 + y^5).$$
Here $V(h)$ is regular near $E_2 = V(x)$ and tangent to $E_2$ along the whole line $\Gamma = V(x, 1 + y + z)$: $E_2 \cap V(h) = 2 \Gamma$. Along $\Gamma$, $\operatorname{in}_2 G = x^2$ times a unit and $N = \{E_2\}$, so (4$_2$) fails along a whole curve. The curve $C' = V(z, x + (1 + y)^2)$ is tangent to $E_2$ at $Q = (0, 1, 0)$, which also lies on $\Gamma$. At $Q$, with $t = 1 + y$, $\operatorname{in}_Q G_2 = x^2 z$, so $\operatorname{ord}_Q G_2 = 3$, $e_Q(X) = 3$ and $e_Q(S) = 1$. In the $t$-chart of the blowup of $Q$, with $x = t x_1$ and $z = t z_1$, and using $1 + (1 + t)^5 = t (1 + t^3 + t^4)$ at $p = 2$,
$$G_3 = t x_1 z_1 k, \qquad k = x_1 + t (1 + z_1)^2 + t^7 x_1^5 z_1^2 (1 + t^3 + t^4).$$
At the origin $O_1$ of this chart $\operatorname{ord} G_3 = 4$, with initial form $t x_1 z_1 (x_1 + t)$. The line $\ell = V(t, x_1)$ lies in $E_3 = V(t)$, $E_2' = V(x_1)$ and $V(k)$, so $\operatorname{ord}_\ell G_3 = 3$ and $e = 3$ along $\ell$.

From step 2 on, $G$ is a monomial in the exceptional divisors times one equation $h$ of a regular surface, so the singular locus consists of the pairwise intersections of these surfaces and of the divisors with exponent at least 2. The centres at $x_0$ are these.

1. $x_0$, with label 0. The point $(1, 0, 1)$ of the global polynomial is also blown up at this step.
2. $P$, to resolve the cusp of $C$, which has label 1.
3. $Q$, since $C'$ is tangent to $E_2$ there and a centre must have normal crossings with all of $B$. On the singular locus $O = \emptyset$, so $N = B$.
4. $O_1$, where $E_1$, $E_2$, $E_3$ and $V(k)$ meet and $\operatorname{ord} G = 4$. In $E_1$ the curves $C''$, $L'$ and $E_3 \cap E_1$ are three concurrent lines. The new divisor $E_4$ has exponent 2, so $E_4$ is a component of dimension 2 of the singular locus, with label 4. At the point $A$ where $\ell$ meets $E_4$, $\operatorname{ord} G = 5$.
5. $C'''$, with label 1, which now has normal crossings.
6. $L$ and $\Gamma$ together, with label 2. Near $R = \Gamma \cap \ell$, $G$ becomes $t x_2 (x_2 + t s)$, of order 3.
7. $\Gamma_2 = E_\Gamma \cap E_2$, which inherits the label 2. After it, along $\ell$ the three surfaces meet pairwise transversally: $G = t x_3 (x_3 + t)$.
8. $\ell$ and $m = E_1 \cap E_3$ together, with label 3. Since $\operatorname{ord}_\ell G = 3$, the divisor $E_\ell$ has exponent 1 and carries three disjoint sections in the singular locus.
9. The three sections, which inherit the label 3. After this step the singular locus is empty near the former $R$.
10. $E_4$, with label 4, a centre of codimension 1 in $W$, which replaces $G$ by $G / w^2$.

After step 10 all pairwise intersections of surfaces with exponent at least 1 are separated, and the singular locus is empty over $x_0$. Both readings of "dominates" give this order. The three new phenomena are these: $\operatorname{ord} G$ reaches 5 at $A$; the singular locus acquires the component $E_4$ of dimension 2, which is outside condition 2 of Remark 12.63.1 and uses the convention of Definition 12.63.5; and the curve $\ell$, with $e = 3$, is born at step 3 and is a centre only at step 8, so it survives the four blowups of steps 4 to 7. All three come from the monomial part of $G$, not from the strict transform of $V(G)$, which has order at most 1 from step 2 on.

Status: $G_1$, $G_2$, $G_3$, the orders and initial forms at $P$, $Q$ and $O_1$, and the failure of (4$_2$) along $\Gamma$ are checked by hand. The rest of the run is computed by machine, with the bookkeeping of labels by hand, by the referee of the research note. The run at $p \ne 2$ is computed.

Lean: none.

The research note attributed the path at $p = 2$ to a node that becomes a tangency through Frobenius, $1 - y^2 = (1 + y)^2$. That is not the mechanism. The tangent cone is already cuspidal at step 1, as for the polynomial of Proposition 12.63.12, and the tangency at $Q$ is the usual tangency of a blown up cusp with the exceptional line. What is particular to this polynomial is the term $z^5$, which makes $V(h_1)$ singular at $P$ and $V(h)$ tangent to $E_2$ along $\Gamma$.

**Remark 12.63.21 (the obstructions in Phase I).** Each item is shown by an example of this section.

1. *The order can rise.* For $y^3 + x^{10}$ it rises from 3 to 4 after a curve blowup (after Theorem 12.63.17). In Example 12.63.20 it rises from 3 to 4 at step 3 and to 5 at step 4. So $\operatorname{ord} G$ is not a decreasing invariant.
2. *The value $e = 3$ can persist.* In Example 12.63.20 the node or cusp $P$ of $C$ has order 3 after the first blowup, and the curve $\ell$ has $e = 3$ for four steps. So points with $e = 3$ need not be isolated or disappear after one blowup.
3. *The centres of Phase I are not permissible for $S$.* A curve $D$ in the singular locus with $\operatorname{ord}_D G = 2$ at its generic point can contain points of order 3. It is permissible for $X$, which has order 2 along it, but $S$ is not normally flat along it, so the theorem of Bennett and Hironaka does not control the order of $S$, and the order can rise as in item 1.
4. *No invariant controls $e = 3$.* On our class $\bar e \le 3$ at every point (Proposition 12.59.9, part 2), so the conclusion of [CJS20, Theorem 2.14] on near points holds in every characteristic (Proposition 12.59.5, Corollary 12.59.6). But the proof of [CJS20, Theorem 5.28] uses (3$_e$) with $e \le 2$ in its invariants (Remark 12.59.10), the near locus of a point with $e = \bar e = 3$ can be any plane curve of degree at least 2 (Proposition 12.59.3), and $\delta$ can rise at near points (Proposition 12.59.14, part 3). No decreasing invariant for $e = 3$ is known.
5. *The polyhedron.* At a point with $e = 3$ the directrix is $V(Y_1, Y_2)$, and the polyhedron $\Delta(F; u; Y)$ of [CJS20] is spanned by the points $\alpha / (2 - |B|)$ for the monomials $u^\alpha Y^B$ of $F = Y_1 Y_2 + G$ with $|B| < 2$. These are the points $\alpha / 2$ for the monomials $u^\alpha$ of $G$, so $\delta(F; u; Y) = \operatorname{ord} G / 2$. A change $Y_i = Y'_i - \varphi_i(u)$ gives $F = Y'_1 Y'_2 - \varphi_2 Y'_1 - \varphi_1 Y'_2 + \varphi_1 \varphi_2 + G$. If some $\varphi_i$ has order less than $\operatorname{ord} G / 2$, the linear term gives a point of size less than $\operatorname{ord} G / 2$. Otherwise $\varphi_1 \varphi_2$ can cancel the initial form of $G$ only if both $\varphi_i$ have order exactly $\operatorname{ord} G / 2$, and then the linear terms give points of size $\operatorname{ord} G / 2$. So no choice of $Y$ raises $\delta$ above $\operatorname{ord} G / 2$, the invariant $\delta$ of the characteristic polyhedron is $\operatorname{ord} G / 2$, and it rises with $\operatorname{ord} G$ in item 1.

Status: items 1 to 3 and 5 are proved by the cited examples, which were computed and partly checked by hand; item 4 is an assessment.

Lean: none.

**Remark 12.63.22 (the examples).** The table lists every example of this section. All counts are numbers of centres over the origin $x_0$, not over the whole polynomial.

| name | $G$ | $p$ | steps at $x_0$ | status |
|---|---|---|---|---|
| Fermat quartic | $x^4 + y^4 + z^4$ | $p \ne 2$ | 2 | Theorem 12.63.15 |
| Fermat quartic | $x^4 + y^4 + z^4 = (x+y+z)^4$ | $2$ | 2 | by hand, outside Theorem 12.63.15 |
| Fermat quintic | $x^5 + y^5 + z^5$ | $p \ne 5$ | 3 | Theorem 12.63.15 |
| Fermat quintic | $x^5 + y^5 + z^5 = (x+y+z)^5$ | $5$ | 2 | by hand, outside Theorem 12.63.15 |
| nodal | $x^3 + x^2 z - y^2 z + z^4$ | $0, 3, 5, 7$ | 4 | computed, Lemma 12.63.13 |
| nodal | $x^3 + x^2 z - y^2 z + z^4$ | $2$ | 9 (cusp) | computed, Lemma 12.63.13 |
| cusp | $y^2 z - x^3 + z^4$ | $0, 2, 3$ | 9 | computed, Lemma 12.63.13 |
| three lines | $xyz + x^4 + y^4 + z^4$ | $0, 2, 3$ | 4 | computed, Lemma 12.63.13 |
| conic and line | $z(xy - z^2) + x^4 + y^4$ | $0, 2, 3$ | 4 | computed, Lemma 12.63.13 |
| nodal5 | $x^3 + x^2 z - y^2 z + x^5 + y^5 + z^5$ | $0, 3, 5, 7$ | 4 | computed |
| nodal5 | same | $2$ | 10 | computed (Example 12.63.20) |
| p3cube | $x^3 + y^4 + z^5$ | $3$ | 9 | computed |
| p2sq | $x^2 + y^3 z + z^7$ | $2$ | 4 | computed |
| p2s2 | $(y^2 + xz)^2 + x^6 + z^6$ | $2$ | resolution of $V(s)$ plus 1 | Theorem 12.63.16 |
| cyl | $y^3 + x^{10}$ | $p \ge 3$ | finite | Theorem 12.63.17 |
| $xyz$ | $xyz$ | all | 3 | Proposition 12.63.18 |
| monomial | $x^a y^b z^c$, $a, b, c \le 6$ | model | at most 19 | computed in a model (Remark 12.63.19) |

For p3cube the centres are $x_0$, the line $V(x, z)$ three times, then an isolated point $P''$ at which $G = x^2 z + x z^2 + y^4$, where two of the three tangent planes are traces of $B$, and then the tail of Lemma 12.63.13 with three concurrent lines. For p2sq the line $L$ in the singular locus has, at its generic point, the initial form $x^2 + z y^2$, which is not a square over $k(z)$; so $e$ is smaller at the generic point of $L$ than at its closed points with $z = 0$. This is the reason why [CJS20] keep both $e_x$ and the geometric $\bar e_x$. It does no harm here. No example gave a run that does not terminate.

Status: a table of the results above. The computed rows were computed by machine with the bookkeeping by hand, and the referee of the research note reran or checked them.

Lean: none.

### The literature

**Remark 12.63.23 (the literature).** No paper that we know proves termination of a canonical strategy for $(G, 2)$ on a regular 3-fold when $\operatorname{ord} G \ge 3$, or of the strategy of [CJS20] on our class. A literature search by the research note and a second search by its referee found none.

1. [CJS20] give a canonical resolution in dimension at most 2, and Theorem 5.28 in every dimension under the conditions of Remark 12.63.1. Condition (3$_e$) needs $e \le 2$, and our points have $e = 3$ in Phase I.
2. [CSch21] give a strictly decreasing invariant for the strategy of [CJS20] in dimension 2. It concerns surfaces.
3. [CP08], [CP09] and [CP19] resolve 3-folds in characteristic $p$, and [Cut09] does so for $p > 5$, following Abhyankar. They prove existence, not termination of a canonical strategy.
4. Benito and Villamayor (Math. Ann. 353 (2012)) resolve 2-dimensional schemes with the maximal-order problem $(I, \max \operatorname{ord} I)$. [KM16] give an algorithm in dimension 3 for idealistic filtrations, in every characteristic including 2, but it works at the local level over $\bar k$, and its global form gives embedded resolution of surfaces in a 3-dimensional ambient space only. [HP24] treat embedded surfaces in a regular 3-fold over an algebraically closed field, with the maximal-order problem.
5. [CPS26, Corollary 2.10] reads: "The idealistic CJS-Algorithm terminates for all idealistic exponents (I, max-ord(I)) on X with locally principal ideal sheaf I if dim(X) <= 3." It covers any maximal order. For our class it covers only Phase II, where $(G, 2)$ is $(G, \max \operatorname{ord} G)$, and nothing in Phase I, where $\operatorname{ord} G \ge 3 > 2$. The idealistic run of [CPS26] starts with its own fresh history, so whether its centres are ours is the question of Remark 12.63.10. [CPS26, Corollary 1.7] gives principalization in dimension at most 3, and so the existence of a resolution of our double points, by descending induction on the maximal order and then combinatorics, not by the strategy for $(G, 2)$. [CPS26] is not refereed.
6. C. Tian, arXiv:2608.20066, claims a canonical resolution over perfect fields in every dimension. It is about 800 pages and not refereed. We have not assessed it.

The key distinction is that $(G, 2)$ with $\operatorname{ord} G \ge 3$ is a marked ideal of order $b = 2$ below the maximal order. The canonical algorithms in characteristic $p$ treat the maximal-order problem $(G, \operatorname{ord} G)$. For our class the tail, Phase II, is a maximal-order problem, and the literature applies to it under the hypotheses of Theorem 12.63.8. Phase I is not covered.

Status: a survey, with the quotation of [CPS26] checked against arXiv:2611.36073 by the referee of the research note. Tian's paper is not assessed.

Lean: none.

### The open problem

**Problem 12.63.24 (Phase I for a monomial times a regular surface).** Let $(Z, W, X)$ be an input of type $Y_1 Y_2 + G$ with boundary $B$, and assume that $G = M h$ on $W$, where $M$ is a monomial, with any exponents, in the components of $B^W$, and $V(h)$ is a regular surface, possibly tangent to components of $B^W$. Prove that the canonical sequence terminates.

1. Start with $h = 1$, the case of Remark 12.63.19 made rigorous. A candidate invariant is the lexicographically ordered multiset of the pairs (label, exponent) over the components of the singular locus. Proposition 12.63.18 shows why the labels are needed.
2. Then treat a regular $V(h)$ tangent to $B$. The tangencies are resolved, as in Lemma 12.63.13, by embedded resolution of the curves $V(h) \cap E_i$ on the regular surfaces $E_i$.
3. A solution isolates what remains of Phase I, outside the hypothesis of the problem: the points where the strict transform of $V(G)$ still has order at least 2. There the maximal-order problem $(h, \operatorname{ord} h)$ is covered by [CPS26, Corollary 2.10], which is not refereed, and by the theorem of Bennett and Hironaka along equimultiple centres. The test case for this half is p3cube, $x^3 + y^4 + z^5$ at $p = 3$, at the point $P''$ where $G = x^2 z + x z^2 + y^4$.

Status: open. This is the step that the referee of the research note proposes next. A solution, with Hypothesis (L), would be a step toward Problem 12.59.16.

Lean: none.

Every example of this section has the shape of Problem 12.63.24 after one blowup: the cusp, the nodal cubic, the three lines and the conic and line after the blowup of $x_0$, and Example 12.63.20 from step 2 on. In Example 12.63.20 the order 5, the component $E_4$ of dimension 2 and the curve $\ell$ with $e = 3$ all come from $M$, not from $h$. The problem is therefore the part of Phase I that every computed example meets. A solution together with (L) and a statement for Phase II without (4$_2$) beyond the shape of Lemma 12.63.13 would decide the question of this section for the inputs that reach this shape.

### Exercises

1. Let $\kappa$ be a field of characteristic 2. Compute $\mathrm{Dir}(Y_1 Y_2 + q)$ and $e$ for $q = x^2$, $q = x^2 + y^2$ and $q = xy$. Hint: $x^2 + y^2 = (x + y)^2$, so the first two give $e = 2$, and $xy$ gives $e = 1$.
2. Check the three charts in the proof of Proposition 12.63.12 for $p = 3$. Hint: the derivatives are formal derivatives of polynomials with integer coefficients, so the argument does not change. For example $\partial h / \partial z_3 = x_3^2 - 1 + 4 y z_3^3 = x_3^2 - 1 + y z_3^3$ at $p = 3$, and it is $-1$ at $x_3 = y = z_3 = 0$.
3. Show that at $p = 2$ the cubic $x^3 + x^2 z - y^2 z$ is $x^3 + z (x + y)^2$, and that the curve $x^3 + (x + y)^2 = 0$ has a cusp at the origin. Hint: put $s = x + y$.
4. Give the number of steps of Theorem 12.63.15 for $d = 7$ and $d = 8$, and list the centres. Hint: $1 + 2 + 1 = 4$ and $1 + 3 + 0 = 4$.
5. Show that $x^5 + y^5 + z^5 = (x + y + z)^5$ at $p = 5$, and that the run takes 2 steps. Hint: the binomial coefficients $\binom{5}{i}$ with $0 < i < 5$ are divisible by 5; then $l^5 \to l^3 \to l$.
6. In the proof of Proposition 12.63.18, write the blowup of the strict transform of the $z$-axis in the two charts, and check that the lines $E_1 \cap V(x')$ and $E_1 \cap V(y')$ become disjoint. Hint: in the chart where $x'$ is the exceptional equation, the strict transform of $V(x')$ is empty.
7. Check the identity $1 + (1 + t)^5 = t (1 + t^3 + t^4)$ at $p = 2$ and derive $G_3 = t x_1 z_1 k$ in Example 12.63.20. Hint: the binomial coefficients of $(1 + t)^5$ modulo 2 are $1, 1, 0, 0, 1, 1$.
8. In Lemma 12.63.13, let $U = \mathbb{A}^3$ with coordinates $(w, y, z)$, let $E = V(w)$ be the only component of the boundary, and let $V = V(w + y^2)$. Compute $\Delta$ and $T$, and follow the run of part 3: which centres are taken, and how many? Hint: $\Delta = 2 c$ with $c = V(w, y)$, and $T = c$ has simple normal crossings, so $c$ is blown up twice.

### What this section does not prove

- It does not solve Problem 12.59.16: it does not prove that the canonical sequence of [CJS20] terminates on double points of type $Y_1 Y_2 + G$, or on any class of 4-dimensional points that contains Phase I in general.
- It does not prove that Phase I ends ($n_0 < \infty$), for any characteristic. Problem 12.63.24 is open.
- It does not prove Hypothesis (L). Theorem 12.63.8 is conditional on it and on (4$_2$).
- It does not treat Phase II when (4$_2$) fails outside the shape of Lemma 12.63.13. We know no point where (4$_2$) fails on two new exceptional divisors without this shape, but we have no statement for that case.
- It does not decide whether the history of the 4-fold and the history of $S$ give different centres on some input (Remark 12.63.10), or whether the centres of [CPS26] are ours in Phase II.
- It does not prove termination for all monomials. Remark 12.63.19 is a computation in a simplified model.
- It does not treat germs of other types with $\bar e = 3$ or $\bar e = 4$, and it does not assess the paper of Tian.
- Nothing in this section is in Lean.

### Status

- Remark 12.63.1: a summary of statements of [CJS20], with the numbering of arXiv:0905.2191v2.
- Proposition 12.63.2: proved here, given the history rule and the restart rule of [CJS20].
- Remark 12.63.3: proved here.
- Proposition 12.63.4: proved here, given [CJS20, Proposition 5.31].
- Definition 12.63.5: definition, with a convention for classes of dimension 2.
- Proposition 12.63.6: proved here, given [Benn70] and [Hir64].
- Hypothesis 12.63.7: a hypothesis, open.
- Theorem 12.63.8: conditional on $n_0 < \infty$, on $\dim \operatorname{Sing} \le 1$ at $n_0$, on (4$_2$) at $n_0$ and on Hypothesis (L); the identification of the two sequences is proved here, given [CJS20, Lemma 4.34(4)].
- Remark 12.63.9: a reading of the proof of [CJS20, Theorem 5.28].
- Remark 12.63.10: an observation; the comparison is open.
- Remark 12.63.11: an assessment, given [Gir75] and [Nar83].
- Proposition 12.63.12: proved here; the step counts are computed.
- Lemma 12.63.13: proved here, given [CJS20, Remark 5.29], the canonical resolution of [CJS20] for curves and the embedded resolution of curves on a regular surface.
- Example 12.63.14: the shape is checked by hand; the step counts are computed.
- Theorem 12.63.15: proved here, given the convention for classes of dimension 2.
- Theorem 12.63.16: proved here, given [CJS20] for surfaces and the convention for classes of dimension 2.
- Theorem 12.63.17: proved here, given [CJS20, Theorem 5.28 and Proposition 5.31], for $p = 0$ and $p \ge 3$.
- Proposition 12.63.18: proved here.
- Remark 12.63.19: computed in a simplified model.
- Example 12.63.20: the first three steps are checked by hand; the run is computed.
- Remark 12.63.21: items 1 to 3 and 5 shown by examples; item 4 an assessment.
- Remark 12.63.22: a table; the computed rows are computed.
- Remark 12.63.23: a survey; [CPS26] and the paper of Tian are not refereed, and the paper of Tian is not assessed.
- Problem 12.63.24: open.
- The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts. While we wrote this section we made these corrections to the note. (1) The note said that $e_x(X) = e_x(S)$ and that transversality for $X$ equals transversality for $S$ at every singular point, and that $\mathrm{Dir}_x(X)$ is $\mathrm{Dir}_x(S)$ plus the directions of $Y$. Both hold only where $\operatorname{ord} G = 2$; where $\operatorname{ord} G \ge 3$, $e_x(X) = 3$, and the directions of $Y$ are cut out (Proposition 12.63.2, part 4, and Remark 12.63.3). (2) For the same reason, at the point $Q$ of Example 12.63.20, $e_Q(X) = 3$ and $e_Q(S) = 1$; the note said $e_Q = 2$. (3) The note derived the equality of the two sequences in Theorem 12.63.8 from [CJS20, Lemma 4.34(1) and (3)], which compare permissibility, not sequences, and cited Lemma 4.34(2) in the wrong direction. The proof here is the direct argument of the referee. (4) The fourth hypothesis of the note's theorem, that the proof of [CJS20, Theorem 5.28] works with inherited labels, is stated as Hypothesis (L), the theorem is stated as conditional on it, and Remark 12.63.9 explains the gap. (5) Lemma T is stated with the hypothesis $G = w h$, $V(h)$ regular, in place of $G = w(w a + g)$ with $a$ a unit, and its termination argument is rewritten with the total curve $T$. The argument does not depend on the order of the centres, so the step from local to global needs no comparison of labels. (6) The note said that $G = x^3 + x^2 z - y^2 z + z^4$ takes 4 steps for $p = 2$. At $p = 2$ its tangent cone is cuspidal, and it takes 9 steps. (7) The note said that the Fermat quartic and quintic fall under Theorem 12.63.15 for all $p$, with 3 steps for the quintic. The quartic falls outside the hypothesis at $p = 2$, and the quintic takes 2 steps at $p = 5$. (8) In the proof of Theorem 12.63.16 the note said that every centre has $\operatorname{ord}_D s = 1$, which is false in general; only the formula for $G'$ is used, and we include the monomial factor. (9) The case $(1, 1, 1)$ of the toric model takes 3 steps, not about 5. (10) The note left the run of Example 12.63.20 incomplete and attributed it to a node that becomes a tangency through Frobenius. The referee completed it: 10 blowups, with the cusp of the tangent cone and the term $z^5$ as the mechanism, the failure of (4$_2$) along the whole curve $\Gamma$, the curve $\ell$ with $e = 3$, the order 5 and the component $E_4$ of dimension 2. (11) All step counts are counts over $x_0$, and Example 12.63.20 has a second singular point $(1, 0, 1)$. (12) [CPS26, Corollary 2.10] covers every maximal order, and for our class only Phase II; its fresh history makes the comparison the question of Remark 12.63.10; its Corollary 1.7 gives existence only. (13) The note's conjecture that Phase I ends and that every failure of (4$_2$) has the shape of Lemma T is not stated as a conjecture; Problem 12.63.24 is the step that the referee proposes. (14) We added that $V(h)$ contains no component of $E$ in Lemma 12.63.13, and we proved that $x_0$ is the first centre in Proposition 12.63.12 and Theorem 12.63.15.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The section studies one class of points of type (a) of Remark 12.56.14: the double points $Y_1 Y_2 + G$, whose directrix has dimension 3. Its main observation is that on this class the strategy of [CJS20] is a strategy for a marked ideal $(G, 2)$ on a regular 3-fold, and that the second phase, once reached, is a surface problem in every characteristic, under (4$_2$) and the label hypothesis (L). So for this class the characteristic 2 enters through Phase I only. The first phase is where the difficulty is: there the order rises, $e = 3$ persists, and the singular locus can have dimension 2. Every example we computed reaches, after one or two blowups, the shape of an exceptional monomial times one regular surface, which is why Problem 12.63.24 comes first. The results are results of this project, not in a journal. A referee of this project checked them, reran the scripts of the research note on a server of this project, and completed Example 12.63.20. These computations are evidence, not part of the proofs.

- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: Invariants and Strategy. Application to Dimension 2, Lecture Notes in Mathematics 2270, Springer, 2020, arXiv:0905.2191. Used, with the numbering of arXiv:0905.2191v2: the history rule (4.11), Definition 4.29, Corollaries 4.28, 5.26 and 5.32, Lemma 4.34(4), Theorem 5.28 and its proof, Remark 5.29, Lemma 5.30 and Proposition 5.31, in Remarks 12.63.1 and 12.63.9, Propositions 12.63.2 and 12.63.4, Theorems 12.63.8, 12.63.16 and 12.63.17, and Lemma 12.63.13; Theorem 2.14 in Remark 12.63.21.
- [CPS26] V. Cossart, O. Piltant and B. Schober, Principalization of ideals using desingularization, preprint, arXiv:2611.36073 (2026), not refereed. Mentioned: Corollaries 1.7 and 2.10 and Proposition 2.9(2), in Remarks 12.63.10 and 12.63.23 and Problem 12.63.24.
- [CSch21] V. Cossart and B. Schober, Characteristic polyhedra of singularities without completion, part II, Collect. Math. 72 (2021), arXiv:1411.2522, and A strictly decreasing invariant for resolution of singularities in dimension two, Publ. Res. Inst. Math. Sci. 56 (2020), arXiv:1411.4452. Mentioned in Remark 12.63.23.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008), 1051-1082. Mentioned in Remark 12.63.23.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009), 1836-1976. Mentioned in Remark 12.63.23.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv:1412.0868. Mentioned in Remark 12.63.23.
- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009), arXiv math/0606530. Mentioned in Remark 12.63.23.
- [KM16] H. Kawanoue and K. Matsuki, Resolution of singularities of an idealistic filtration in dimension 3 after Benito-Villamayor, Adv. Stud. Pure Math. 70 (2016), arXiv:1205.4556. Mentioned in Remark 12.63.23, from its abstract.
- [HP24] H. Hauser and S. Perlega, Publ. Res. Inst. Math. Sci. 60 (2024), and S. Perlega, arXiv:2011.14443, on embedded surfaces in a regular 3-fold over an algebraically closed field, in the maximal-order case. Mentioned in Remark 12.63.23. We did not reread them for this section.
- [Benn70] B. M. Bennett, On the characteristic functions of a local ring, Ann. of Math. 91 (1970). Used: the order does not rise under a permissible blowup, in Proposition 12.63.6.
- [Hir64] H. Hironaka, Resolution of singularities of an algebraic variety over a field of characteristic zero I, II, Ann. of Math. 79 (1964). Used: as for [Benn70], in Proposition 12.63.6.
- [Gir75] J. Giraud, Contact maximal en caractéristique positive, Ann. Sci. École Norm. Sup. 8 (1975). Used: maximal contact for $b < p$, in Remark 12.63.11.
- [Nar83] R. Narasimhan, Hyperplanarity of the equimultiple locus, Proc. Amer. Math. Soc. 87 (1983), 403-408. Used: in Remark 12.63.11.
- [Kol07] J. Kollár, Lectures on Resolution of Singularities, Annals of Mathematics Studies 166, Princeton University Press, 2007. Used: Chapter 1, embedded resolution of curves on surfaces, in Lemma 12.63.13.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge Studies in Advanced Mathematics 8, Cambridge University Press, 1986. Used: Theorem 23.7, in Proposition 12.63.4.
- Section 12.59 states the question of this section as Problem 12.59.16 and proves the normal form (Proposition 12.59.9). The convention for classes of dimension 2 of Definition 12.63.5 was proposed by the referee report behind Section 12.59.
