---
title: Order reduction and principalization
nodes: [SG0000001P, SG0000001Q, SG00000048, SG00000049, SG00000042]
sources: [Kol07, Vil89, BM97, EH02, Wlo05, ATW24, McQ20]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Order reduction and principalization

This section assembles the induction. We prove that order reduction for marked ideals in dimension $n - 1$ gives order reduction for ideals of maximal order $m$ in dimension $n$, when there is a global hypersurface of maximal contact. We state the passage to the general case, which needs the uniqueness results of Remark 3.2.12 and a gluing theorem of Kollár. Then we prove that order reduction for ideals gives order reduction for marked ideals, and that the mark 1 gives principalization.

The idea of the induction is simple, and the difficulties are in the bookkeeping. Near a point of maximal order $m$, all points of order $m$ lie on a hypersurface of maximal contact $H$, by Theorem 2.3.3. So the problem in dimension $n$ is a problem on $H$, of dimension $n - 1$, once we know which data on $H$ to resolve. The coefficient ideal of Section 3.2 is this data, and Theorem 3.2.4 lifts its order reduction to $X$. Two things remain. First, $H$ exists only locally, and the exceptional divisors need not be transversal to it. Lemma 3.3.4 and Step A of Theorem 3.3.5 move the cosupport off the old divisors, and Corollary 3.2.11 makes the local choices glue. Second, the induction needs order reduction for marked ideals, in which the mark is less than the maximal order and the ideal has a monomial part. Theorem 3.3.10 reduces this case to ideals with the invariant $s$, and Theorem 3.3.8 treats the monomial part by a combinatorial rule. The last subsection before the notes runs the whole algorithm on one example.

### The two statements

All varieties are smooth over a field $k$ of characteristic 0, but not necessarily connected. A divisor $E$ always has simple normal crossings and an ordered index set (Definition 2.2.1), and a blowup sequence for $(X, I, E)$ has centers with simple normal crossings with the transforms $E_i$, the new exceptional divisor being put last.

**Definition 3.3.1 (order reduction).** Let $n \ge 0$.

1. *Order reduction for ideals in dimension $n$*, or $(\mathrm{O}_n)$, is the statement: for each $m \ge 1$ and each triple $(X, I, E)$ with $\dim X = n$ and $\operatorname{max\text{-}ord} I \le m$, there is a blowup sequence of order $m$ for $(I, m)$ with $\operatorname{max\text{-}ord} I_r < m$.
2. *Order reduction for marked ideals in dimension $n$*, or $(\mathrm{M}_n)$, is the statement: for each $m \ge 1$ and each $(X, I, m, E)$ with $\dim X = n$ and $I$ nonzero on each irreducible component of $X$, there is a blowup sequence of order at least $m$ for $(I, m)$ with $\operatorname{cosupp}(I_r, m) = \emptyset$.

The hypothesis $\operatorname{max\text{-}ord} I \le m$ implies that $I$ is nonzero on each component. In (M$_n$) this hypothesis is needed: if $I$ vanishes on a component, that component lies in $\operatorname{cosupp}(I_i, m)$ for all $i$. Kollár proves the functorial forms of both statements: the sequences are given by rules that commute with smooth morphisms and with change of fields [Kol07, Chapter 3], Sections "Order reduction for ideals" and "Order reduction for marked ideals". We prove existence and we indicate where functoriality enters.

The statement (M$_0$) holds: a smooth variety of dimension 0 is a finite disjoint union of spectra of fields, so an ideal that is nonzero on each component is the unit ideal, and its cosupport is empty.

**Lemma 3.3.2 (localization).** Let $U \subseteq X$ be an open set that contains $\operatorname{cosupp}(I, m)$. Then each blowup sequence of order at least $m$ for $(I|_U, m, E|_U)$ extends uniquely to a blowup sequence of order at least $m$ for $(I, m, E)$ that is an isomorphism over $X \setminus U$, and the cosupports of the transforms agree.

Lean: `Singularity.map_markedTransform` (for one ring map). The open cover is not in Lean yet.

*Proof.* Let $U_i \subseteq X_i$ be the inverse image of $U$. We show by induction on $i$ that $\operatorname{cosupp}(I_i, m) \subseteq U_i$. For $i = 0$ this is the hypothesis, and Lemma 2.2.4 (4) gives the step. The center $Z_i$ is closed in $U_i$ and lies in $\operatorname{cosupp}(I_i, m) \cap U_i = \operatorname{cosupp}(I_i, m)$, which is closed in $X_i$. So $Z_i$ is closed in $X_i$, and we blow it up in $X_i$. Smoothness and simple normal crossings are local conditions at the points of $Z_i$. $\square$

**Lemma 3.3.3 (restriction of simple normal crossings).** Let $S \subseteq X$ be a smooth hypersurface and $E = \sum_i E^i$ a divisor, with no $E^i$ containing a component of $S$, such that $S + E$ has simple normal crossings. Let $E|_S = \sum_i E^i|_S$, a divisor with simple normal crossings on $S$.

1. If $Z \subseteq S$ is a smooth closed subvariety that has simple normal crossings with $E|_S$, then $Z$ has simple normal crossings with $S + E$.
2. If also $Z$ contains no component of $S$, and $\pi$ is the blowup of $Z$, then $S' + E'$ has simple normal crossings, where $E'$ is the transform of $E$, and $E'|_{S'}$ is the transform of $E|_S$ under the blowup $\pi_S$ of $S$ along $Z$.
3. If $Z \subseteq S$ is a smooth closed subvariety and $x \in Z$ is a closed point such that $Z$ has simple normal crossings with $E$ near $x$, then $Z$ has simple normal crossings with $S + E$ near $x$.

Lean: `Singularity.centerChartTransformIdeal_span_X_of_mem`, `Singularity.centerChartTransformIdeal_span_X_of_not_mem`, `Singularity.centerChartTransformIdeal_span_X_self` (the chart computation of part 2). Parts 1 and 3 are not in Lean yet.

*Proof.* (1) Let $x \in Z$. Choose local coordinates $z_2, \dots, z_n$ on $S$ at $x$ such that each $E^i|_S$ through $x$ is some $(z_l = 0)$ and $Z$ is a coordinate subspace. If $e_i$ is a local equation of $E^i$, then $e_i|_S$ is a unit times $z_l$, and we may replace $z_l$ by $e_i|_S$. Let $h$ be a local equation of $S$. Lift the other $z_l$ to functions on $X$, and take the $e_i$ as lifts of the $z_l = e_i|_S$. The differentials at $x$ of the lifts restrict to a basis of the cotangent space of $S$, and the differential of $h$ spans the kernel of the restriction map. So $h$ and the lifts are local coordinates on $X$ at $x$. In them $S$ and the $E^i$ are coordinate hyperplanes, and $Z$ is the coordinate subspace given by $h$ and the $z_l$ that define $Z$ in $S$.

(2) Use the coordinates of (1), with $x_1 = h$, and write $Z = (x_1 = x_{l_1} = \dots = x_{l_c} = 0)$ with $c \ge 1$. The transform $S'$ lies in the charts $U_{l_k}$ of Lemma 2.2.2, and there $S' = (y_1 = 0)$. In the chart $U_{l_k}$ the exceptional divisor is $(y_{l_k} = 0)$, and the birational transform of each $E^i = (x_l = 0)$ through $x$ is $(y_l = 0)$ if $l \ne l_k$ and does not meet the chart if $l = l_k$. So all components of $S' + E'$ are coordinate hyperplanes. Restricting to $S' = (y_1 = 0)$ gives exactly the chart description of the blowup of $S$ along $Z = (x_{l_1} = \dots = x_{l_c} = 0)$, with the same exceptional divisor and the same birational transforms. If $c = 1$, the blowup of $S$ is the identity. Both descriptions then remove $Z$ from $E|_S$ if $Z$ is a component of some $E^i|_S$, and both add $Z$ as the new divisor $F_S$.

(3) Let $V = \mathfrak{m}_x / \mathfrak{m}_x^2$, and let $N \subseteq V$ be the image of the ideal of $Z$. Since $Z$ is smooth, $\dim N$ is the codimension $c$ of $Z$ at $x$. For a function $g \in \mathfrak{m}_x$ let $\bar g$ be its class in $V$. We first prove a criterion. Let $D$ be a divisor with simple normal crossings, and let $d_1, \dots, d_t$ be local equations of the components of $D$ through $x$. Let $A$ be the set of $i$ with $d_i$ in the ideal of $Z$, and let $B$ be the other indices. Then $Z$ has simple normal crossings with $D$ near $x$ if and only if the classes $\bar d_1, \dots, \bar d_t$ are linearly independent and $N \cap \operatorname{span}(\bar d_i : i \in B) = 0$.

If there are parameters as in Definition 1.1.2, then their classes form a basis of $V$, the $\bar d_i$ are multiples of distinct basis vectors by units, and $N$ is spanned by the basis vectors of the parameters that define $Z$. For $i \in B$ the parameter of $d_i$ is not one of these, so both conditions hold. Conversely, assume the two conditions. For $i \in A$ we have $\bar d_i \in N$. Extend the classes $\bar d_i$ with $i \in A$ to a basis of $N$ by classes $\bar g_1, \dots, \bar g_u$ of elements $g_k$ of the ideal of $Z$. The second condition says that the sum $N + \operatorname{span}(\bar d_i : i \in B)$ is direct. So the classes $\bar d_i$ ($i \in A$), $\bar g_k$ and $\bar d_i$ ($i \in B$) are linearly independent. Extend them to a basis of $V$ by classes of further functions. These functions form a regular system of parameters at $x$, and as in the proof of Lemma 2.3.2 they are local coordinates near $x$. The functions $d_i$ ($i \in A$) and $g_k$ are $c$ of these coordinates, so they define a smooth subvariety of codimension $c$ near $x$. It contains $Z$, and $Z$ is smooth of the same codimension, so the two agree near $x$. Thus the coordinates satisfy Definition 1.1.2 for $Z$ and $D$.

Now let $h$ be a local equation of $S$, and apply the criterion to $D = S + E$. Since $S + E$ has simple normal crossings, $\bar h$ and the classes of the local equations of the $E^i$ through $x$ are linearly independent. Since $Z \subseteq S$, the function $h$ lies in the ideal of $Z$. So the set $B$ for $S + E$ is the same as the set $B$ for $E$. The second condition for $S + E$ is the second condition for $E$, and it holds because $Z$ has simple normal crossings with $E$ near $x$. $\square$

### Ideals in dimension n

The main step moves the points of order $m$ away from one divisor.

**Lemma 3.3.4 (moving the cosupport off a divisor).** Assume (M$_{n-1}$). Let $(X, I, E)$ be a triple with $\dim X = n$, let $m \ge 1$, and let $E^j$ be one of the divisors of $E$. Then there is a blowup sequence of order at least $m$ for $(I, m, E)$ such that the birational transform $E^j_r$ of $E^j$ is disjoint from $\operatorname{cosupp}(I_r, m)$.

Lean: `Singularity.centerChartTransformIdeal_singleton` (the first blowup only).

*Proof.* Let $Z_{-1}$ be the union of the irreducible components of $E^j$ that lie in $\operatorname{cosupp}(I, m)$. It is a union of connected components of the smooth divisor $E^j$, so it is a smooth center of codimension 1 with simple normal crossings with $E$. Its blowup is the identity of $X$; the transform of $(I, m)$ is $I_0 = \mathcal{O}_X(m Z_{-1}) \cdot I$, and $Z_{-1}$ becomes the last divisor, while the birational transform of $E^j$ is the union $S$ of the other components. The divisor $S$ is disjoint from $Z_{-1}$, so $I_0 = I$ near $S$, and no component of $S$ lies in $\operatorname{cosupp}(I_0, m)$.

Let $E_S$ be the restriction to $S$ of the divisors of $E_0$ other than $S$, in the same order. Since $S + (E_0 - S) = E_0$ has simple normal crossings, $E_S$ is a divisor with simple normal crossings on $S$. The ideal $C_S(I_0)$ is nonzero on each component of $S$, by the last part of the proof of Theorem 3.2.4. Apply (M$_{n-1}$) to $(S, C_S(I_0), m!, E_S)$. We get a blowup sequence $S_r \to \dots \to S_0 = S$ of order at least $m!$ with $\operatorname{cosupp}(C_{S, r}, m!) = \emptyset$. Blow up the same centers $Z_i \subseteq S_i$ in $X_i$, so that $S_{i+1}$ is the birational transform of $S_i$.

By Theorem 3.2.4, this is a blowup sequence of order at least $m$ for $(I_0, m)$, each $Z_i$ contains no component of $S_i$, and
$$S_r \cap \operatorname{cosupp}(I_r, m) = \operatorname{cosupp}(C_{S, r}, m!) = \emptyset.$$
It remains to check the conditions on the divisors. By induction on $i$, Lemma 3.3.3 (2) shows that $E_i$ has simple normal crossings and that the restriction to $S_i$ of the divisors of $E_i$ other than $S_i$ is the transform $E_{S, i}$ of $E_S$. The center $Z_i$ has simple normal crossings with $E_{S, i}$, so by Lemma 3.3.3 (1) it has simple normal crossings with $E_i$. $\square$

The centers of this sequence are chosen by the rule of (M$_{n-1}$) on $S$. If that rule commutes with smooth morphisms, so does the sequence of the lemma, because restriction to $E^j$ commutes with smooth morphisms [Kol07, Chapter 3], Section "Order reduction for ideals".

**Theorem 3.3.5 (order reduction with a global hypersurface of maximal contact).** Assume (M$_{n-1}$). Let $(X, I, E)$ be a triple with $\dim X = n$ and $\operatorname{max\text{-}ord} I = m \ge 1$, and assume that there is a hypersurface of maximal contact $H \subseteq X$ for $I$. Then there is a blowup sequence of order $m$ for $(I, m, E)$ with $\operatorname{max\text{-}ord} I_r < m$.

Lean: `Singularity.centerChartTransformIdeal_singleton_eq_top`, `Singularity.idealOrd_centerChartTransformIdeal_singleton_lt` (for $H = V(x_h)$ with $x_h^m \in I$). The theorem is not in Lean yet.

*Proof.* Throughout, if the maximal order drops below $m$ we stop. While it is $m$, Theorem 2.3.3 shows that the centers lie in the transforms $H_i$ and that $H_i$ is a hypersurface of maximal contact for $I_i$.

Step A. Apply Lemma 3.3.4 to the divisor $E^1$, then to the transform of $E^2$, and so on up to the transform of $E^s$. When the transform of $E^l$ is disjoint from the cosupport, it stays disjoint in the later steps, because by Lemma 2.2.4 (4) the cosupport of a transform lies over the old cosupport. At the end, the transforms of $E^1, \dots, E^s$ are disjoint from $\operatorname{cosupp}(I_r, m)$. So near $\operatorname{cosupp}(I_r, m)$ the divisor $E_r$ consists of exceptional divisors of Step A. Kollár observes that these divisors are transversal to the transforms of $H$, because the center of each blowup lies in the transform of $H$ [Kol07, Chapter 3], Section "Order reduction for ideals". We prove the precise form we need. Number the blowups of Step A as one sequence $X_r \to \dots \to X_0 = X$, with the centers $Z_i$ and the exceptional divisors $F_i$. Let $G_i$ be the sum of the birational transforms in $X_i$ of $F_0, \dots, F_{i-1}$. We show by induction on $i$:

(P$_i$) there is an open set $V_i \supseteq H_i$ such that $H_i + G_i$ is a divisor with simple normal crossings on $V_i$, and no component of $H_i$ is a component of $G_i$.

For $i = 0$ we have $G_0 = 0$, and $H$ is smooth. Assume (P$_i$). By Theorem 2.3.3 (2), $Z_i \subseteq \operatorname{cosupp}(I_i, m) \subseteq H_i \subseteq V_i$. First let $Z_i$ have codimension 1 in $X_i$. This happens only in the first blowup of an application of Lemma 3.3.4, and then $Z_i$ is a union of components of a divisor of $E_i$ that lie in $H_i$. A component of $Z_i$ is an irreducible smooth hypersurface in $H_i$, so it is a component of $H_i$. The blowup is the identity, $G_{i+1} = G_i + Z_i$, and $H_{i+1}$ is the union of the other components of $H_i$. Since $H_i$ is smooth, its components are disjoint, so $Z_i$ does not meet $H_{i+1}$. Then $V_{i+1} = V_i \setminus Z_i$ works. Now let $Z_i$ have codimension at least 2. The divisors of $G_i$ are among the divisors of $E_i$, and $Z_i$ has simple normal crossings with $E_i$. So by Lemma 3.3.3 (3), applied on $V_i$ with $S = H_i$ and with $G_i$ in the role of $E$, the center $Z_i$ has simple normal crossings with $H_i + G_i$. By the charts of Lemma 2.2.2 and the paragraph after it, the birational transform of $H_i + G_i$ plus $F_i$ has simple normal crossings on $\pi_i^{-1}(V_i)$. This divisor is $H_{i+1} + G_{i+1}$, and $V_{i+1} = \pi_i^{-1}(V_i)$ contains $H_{i+1}$. No component of $H_{i+1}$ is $F_i$, since $Z_i$ contains no component of $H_i$. This proves (P$_{i+1}$).

By (P$_r$) and $\operatorname{cosupp}(I_r, m) \subseteq H_r$, the divisor $H_r + G_r$ has simple normal crossings near $\operatorname{cosupp}(I_r, m)$. Near this set the divisors of $E_r$ are components of $G_r$, so $H_r + E_r$ has simple normal crossings near $\operatorname{cosupp}(I_r, m)$.

Step B. Simple normal crossings is an open condition, so there is an open set $U \supseteq \operatorname{cosupp}(I_r, m)$ on which $H_r + E_r$ has simple normal crossings. On $U$ consider the divisor $(H_r, E_r^1, E_r^2, \dots)$, with $H_r$ put first. Apply Lemma 3.3.4 to it and to its first divisor $H_r$. By Lemma 3.3.2 the resulting sequence extends to $X$. Its centers have simple normal crossings with the transforms of $H_r + E_r$, so in particular with the transforms of $E_r$. At the end, the transform of $H$ is disjoint from the cosupport of the last transform of $(I, m)$. But this cosupport lies in the transform of $H$, by Theorem 2.3.3 (2). This holds also for the first blowup of Lemma 3.3.4, whose center is a union of components of $H_r$, since the proof of Theorem 2.3.3 allows such centers. So the cosupport is empty, and the maximal order is less than $m$. $\square$

In general there is no global hypersurface of maximal contact. Kollár deals with this in two steps.

**Theorem 3.3.6 (order reduction for ideals).** Assume (M$_{n-1}$), in the functorial form. Then (O$_n$) holds, in the functorial form.

Node: SG00000048 · Lean: `Singularity.centerChartTransformIdeal_span_monomial`, `Singularity.principal_monomial_orderReduction` (for a principal monomial ideal and one blowup). The theorem is not in Lean yet.

*Proof sketch.* We follow [Kol07, Chapter 3], Section "Order reduction for ideals". Let $\operatorname{max\text{-}ord} I \le m$; if it is less than $m$ there is nothing to do.

1. By Remark 3.2.12, we may replace $(I, m)$ by $(W_s(I), s)$ for a suitable $s$, so we may assume that $I$ is MC-invariant.
2. By Lemma 2.3.2, $X$ is covered by open sets $X^{(l)}$ with hypersurfaces of maximal contact $H^{(l)}$; on $X \setminus \operatorname{cosupp}(I, m)$ we have $MC(I) = \mathcal{O}$, and the empty hypersurface works. The disjoint union $X^* = \coprod_l X^{(l)}$ has the global hypersurface of maximal contact $H^* = \coprod_l H^{(l)}$, and the map $g \colon X^* \to X$ is étale and surjective.
3. The proof of Theorem 3.3.5 gives a sequence on $X^*$. It is built from (M$_{n-1}$) by restriction to divisors, so it commutes with smooth morphisms that respect the hypersurface. By Corollary 3.2.11 and its étale form, two hypersurfaces of maximal contact $H$ and $H'$ with $H + E$ and $H' + E$ of simple normal crossings give étale equivalent data, and Kollár proves that equivalent blowup sequences of order $m$ for an MC-invariant ideal are equal (Section "Uniqueness of maximal contact"). Since the ideals $I_i$ are not MC-invariant in general, Kollár applies the tuning again at the start of Step B. So the sequence of Theorem 3.3.5 does not depend on the choice of $H$.
4. Hence the two pullbacks of the sequence on $X^*$ to $X^* \times_X X^*$ agree, and Kollár's globalization theorem, for a class of smooth morphisms closed under fiber products and coproducts, descends the sequence to $X$ (Section "Order reduction for ideals").

We do not reproduce the details of steps 3 and 4. $\square$

### Marked ideals in dimension n

The second step of the induction removes the condition on the maximal order. The new problem is that the transforms of a marked ideal $(I, m)$ with $m$ less than the maximal order contain the exceptional divisors with high multiplicity. We split off this part.

**Lemma 3.3.7 (monomial part).** Let $(X, I, E)$ be a triple with $I$ nonzero on each component of $X$. For each irreducible component $D$ of the divisors $E^l$, let $c_D$ be the largest integer $c$ with $I \subseteq \mathcal{O}_X(-cD)$.

1. Let $M(I) = \mathcal{O}_X(-\sum_D c_D D)$ and $N(I) = \mathcal{O}_X(\sum_D c_D D) \cdot I$. Then $I = M(I) \cdot N(I)$, $N(I)$ is an ideal sheaf, and $N(I) \not\subseteq \mathcal{O}_X(-D)$ for each $D$. This decomposition with $M(I)$ monomial is unique.
2. If $G$ is a divisor with integer coefficients supported on $E$, and $B$ and $\mathcal{O}_X(-G) \cdot B$ are both ideal sheaves, then $N(\mathcal{O}_X(-G) \cdot B) = N(B)$.
3. $B \subseteq N(B)$, so $\operatorname{ord}_x N(B) \le \operatorname{ord}_x B$ for each closed point $x$.

We call $M(I)$ the *monomial part* and $N(I)$ the *nonmonomial part* of $I$.

Lean: `Singularity.monoPart_mul_nonmonoPart`, `Singularity.eq_nonmonoPart_of_mul`, `Singularity.divOrd_span_pow_mul`, `Singularity.idealOrd_nonmonoPart_le` (the local form at one component $D$, with $t$ a local equation of $D$), and `Singularity.familyMonoPart_mul_familyNonmonoPart`, `Singularity.eq_familyNonmonoPart_of_mul`, `Singularity.familyNonmonoPart_eq_of_span_prod_pow_mul_eq` (the local form at all components at once, with prime local equations $t_D$ that do not divide each other, and part 2 for integer coefficients). The sheaf form on $X$, with $c_D$ as the order of $I$ at the generic point of $D$, is not in Lean yet.

*Proof.* Let $t$ be a local equation of $D$ at a point of $D$. The condition $B \subseteq \mathcal{O}_X(-cD)$ says that $t^{-c} B$ is regular. Since $X$ is normal, this holds if it holds at the generic points of the codimension 1 subvarieties, and away from $D$ it is automatic. So $c_D(B) = \operatorname{ord}_D B$, the order of $B$ at the generic point of $D$, whose local ring is a discrete valuation ring. Different components $D$ have different generic points, and the equations of the other components are units at the generic point of $D$. So $\operatorname{ord}_D$ is additive, and $\operatorname{ord}_D(\mathcal{O}(-G) B) = g_D + \operatorname{ord}_D B$, where $g_D$ is the coefficient of $D$ in $G$. This gives (2), since then $N(\mathcal{O}(-G) B) = \mathcal{O}(\sum_D (g_D + c_D) D) \, \mathcal{O}(-G) \, B = N(B)$. For (1), $N(I)$ is an ideal because $\operatorname{ord}_D(\mathcal{O}(c_D D) I) = 0$ for each $D$ and the other generic points of codimension 1 are not affected; the same equality gives $N(I) \not\subseteq \mathcal{O}(-D)$. If $I = \mathcal{O}(-\sum a_D D) \cdot N'$ with $N'$ an ideal not contained in any $\mathcal{O}(-D)$, then $a_D = \operatorname{ord}_D I = c_D$. (3) holds because $\mathcal{O}(\sum c_D D) \supseteq \mathcal{O}_X$. $\square$

We allow different coefficients on the components of one divisor $E^l$; then part (2) holds for all divisors $G$ supported on $E$. The monomial case is treated by an explicit combinatorial rule. For a set $A$ of indices of divisors with $E^A = \bigcap_{l \in A} E^l$ nonempty, and a point $y \in E^A$, let $a_A(y) = \sum_{l \in A} a_l(y)$, where $a_l(y)$ is the coefficient of the component of $E^l$ through $y$. This number is locally constant on $E^A$. Since $E$ has simple normal crossings, $E^A$ is smooth of codimension $|A|$, and no $E^l$ with $l \notin A$ contains a component of $E^A$.

**Theorem 3.3.8 (order reduction for monomial ideals).** Let $I = \mathcal{O}_X(-\sum_D a_D D)$ be a monomial ideal for $E$, with $D$ running over the components of the $E^l$, and let $m \ge 1$. Then there is a blowup sequence of order at least $m$ for $(I, m, E)$ whose centers are intersections of components of the transforms of $E$, with $\operatorname{cosupp}(I_r, m) = \emptyset$.

Node: SG00000049 · Lean: `Singularity.monomialStep_lt_mu`, `Singularity.monomialStep_lt_mark` (the two inequalities of the proof). The blowups, the transforms and the termination are not in Lean yet.

*Proof.* The transforms of $I$ stay monomial: if $Z$ is a connected component of some $E^B$ and $\pi$ is its blowup, then $\pi^* \mathcal{O}(-D)$ is $\mathcal{O}(-D' - F)$ if $Z \subseteq D$ and $\mathcal{O}(-D')$ otherwise, where $D'$ is the birational transform. So if $Z \subseteq \operatorname{cosupp}(I, m)$, the transform of $(I, m)$ is monomial, with the old coefficients on the transforms $D'$ and the coefficient $a_B(Z) - m$ on the new divisor $F$ over $Z$; by the remark above, no other divisor contains $Z$. Also $\operatorname{ord}_y I = a_{A(y)}(y)$, where $A(y)$ is the set of all $l$ with $y \in E^l$. So a union of connected components of $E^B$ on which $a_B \ge m$ lies in $\operatorname{cosupp}(I, m)$ and is an allowed center.

We run Steps $r = 1, \dots, n$. Before Step $r$ we have the property
$$(\ast_s) \qquad a_A(y) < m \quad \text{for all } A \text{ with } |A| = s \text{ and all } y \in E^A$$
for all $s < r$. In Step $r$, let $\mu$ be the maximum of $a_B(y)$ over all $B$ with $|B| = r$ and $y \in E^B$. If $\mu < m$, then $(\ast_r)$ holds and we go to Step $r + 1$. Otherwise, let $B$ be the lexicographically smallest set of $r$ indices for which the value $\mu$ is attained, and blow up the union $Z$ of the connected components of $E^B$ on which $a_B = \mu$. The new divisor $F$ is put last, with coefficient $\mu - m$ on each of its components.

Consider the new intersections. The intersections not involving $F$ are birational transforms of old ones, or empty, with the same values of $a$; the transforms of $E^l$, $l \in B$, no longer meet over $Z$. Let $A$ be a set of old indices with $F \cap E'^A \ne \emptyset$, and let $y \in Z \cap E^A$ be the image of a point of the intersection. Then:

- If $|A| = r - 1$, the new value is $\mu - m + a_A(y) < \mu$, because $a_A(y) < m$ by $(\ast_{r-1})$, or trivially if $r = 1$.
- If $|A| = s - 1$ with $s < r$, choose $l \in B \setminus A$, which exists since $|B| > |A|$, and let $P = A \cup \{l\}$ and $Q = B \setminus \{l\}$. Then $y \in E^P \cap E^Q$, $|P| = s$ and $|Q| = r - 1$, so $a_A(y) + \mu = a_P(y) + a_Q(y) < 2m$ by $(\ast_s)$ and $(\ast_{r-1})$. Hence the new value $\mu - m + a_A(y)$ is less than $m$, and $(\ast_s)$ still holds.

So the properties $(\ast_s)$, $s < r$, are kept, and the pair consisting of $\mu$ and of the number of sets $B$ with $|B| = r$ that attain $\mu$ decreases in the lexicographic order. After finitely many blowups $\mu < m$, and Step $r$ ends. After Step $n$ all the $(\ast_s)$ hold, and intersections of more than $n$ divisors are empty. So $\operatorname{ord}_y I_r = a_{A(y)}(y) < m$ for every $y$, and $\operatorname{cosupp}(I_r, m) = \emptyset$. $\square$

The order of the divisors is used to choose $B$. Without a rule of this kind the obvious method fails.

**Example 3.3.9 (Fibonacci numbers).** Let $X$ be a smooth surface, $E^1$ and $E^2$ smooth curves that meet transversally at one point $p$, and $I = \mathcal{O}_X(-(m+1)(E^1 + E^2))$. The locus of maximal order is $p$, of order $2m + 2$. Blow up $p$: the new divisor $E^3$ gets the coefficient $2(m+1) - m = m + 2$. Now the points $E^1 \cap E^3$ and $E^2 \cap E^3$ have order $2m + 3$, which is larger than before. Blow up $E^2 \cap E^3$; the new divisor $E^4$ gets $m + 3$, and $E^3 \cap E^4$ has order $2m + 5$. Continuing with the intersection of the last two divisors, the coefficients are $m + p_i$ with $p_i$ the Fibonacci numbers $1, 1, 2, 3, 5, \dots$, and the maximal order grows without bound [Kol07, Chapter 3], Section "Order reduction for marked ideals". The rule of Theorem 3.3.8 does better. We follow it. In Step 1 the maximum of the single coefficients is $\mu = m + 1 \ge m$, and it is attained first by $E^1$. So we blow up the curve $E^1$. This blowup is the identity of $X$. The birational transform of $E^1$ is empty, and the curve comes back as the new last divisor $E^3$, with the coefficient $\mu - m = 1$. In the same way we blow up $E^2$, and the curve comes back as $E^4$ with the coefficient 1. The surface does not change, but the ideal does: the transform of $(I, m)$ is now $\mathcal{O}_X(-E^3 - E^4)$. If $m = 1$, Step 1 continues, and the blowups of $E^3$ and $E^4$ give the coefficients 0 and the unit ideal. Let $m \ge 2$. Then all single coefficients are $1 < m$, and Step 2 starts. The only pair is $\{3, 4\}$, at the point $p$, with $\mu = 2$. If $m \ge 3$, then $\mu < m$, and the cosupport is already empty: the order is 2 at $p$ and at most 1 elsewhere. If $m = 2$, we blow up $p$. The new divisor $E^5$ gets the coefficient $\mu - m = 0$, and the new pairs $\{3, 5\}$ and $\{4, 5\}$ have the value $1 + 0 = 1 < 2$. So in all cases the rule ends after at most four blowups, while the method of blowing up the locus of maximal order never ends. The difference is that the rule first lowers the coefficients of single divisors below $m$, and only then looks at their intersections.

Lean: `Singularity.naiveCoeff_eq`, `Singularity.exists_lt_naiveCoeff_add` (the arithmetic of the coefficients, not the blowups)

**Theorem 3.3.10 (order reduction for marked ideals).** Assume (O$_n$). Then (M$_n$) holds.

Node: SG00000049 · Lean: `Singularity.le_idealOrd_sup_pow_iff`, `Singularity.centerChartTransformIdeal_sup_pow`. The order drop along a sequence is not in Lean yet.

*Proof.* Let $(X, I, m, E)$ be given, with $I$ nonzero on each component. Write $I = M(I) \cdot N(I)$ as in Lemma 3.3.7. If $\operatorname{cosupp}(I, m) = \emptyset$ we stop. Otherwise let
$$s = \max \{ \operatorname{ord}_x N(I) : x \in \operatorname{cosupp}(I, m) \}.$$

Case $s \ge 1$. Let $J = N(I)^m + I^s$, with the mark $ms$. By Lemma 3.2.2 (1), $\operatorname{ord}_x J \ge ms$ if and only if $\operatorname{ord}_x N(I) \ge s$ and $\operatorname{ord}_x I \ge m$. Also $\operatorname{max\text{-}ord} J \le ms$: at a point of $\operatorname{cosupp}(I, m)$ the ideal $N(I)^m$ has order at most $ms$, and at other points $I^s$ has order less than $ms$. Apply (O$_n$) to $(X, J, E)$ with the mark $ms$. Each center lies in $\operatorname{cosupp}(J_i, ms)$, and by Lemma 3.2.2 (2) we have $J_i = N_i^m + I_i^s$, where $N_i$ is the transform of $(N(I), s)$ and $I_i$ that of $(I, m)$. So the sequence is a blowup sequence of order at least $m$ for $(I, m)$, and at the end $\operatorname{cosupp}(I_r, m) \cap \operatorname{cosupp}(N_r, s) = \emptyset$. By induction on $i$, $I_i = \mathcal{O}(-G_i) N_i$ with $G_0$ the divisor of $M(I)$ and $G_{i+1} = \pi_i^* G_i + (s - m) F_i$, a divisor supported on $E_{i+1}$. By Lemma 3.3.7 (2) and (3), $N(I_r) = N(N_r) \supseteq N_r$. So $N(I_r)$ has order less than $s$ at each point of $\operatorname{cosupp}(I_r, m)$, and the number $s$ for $(I_r, m)$ is smaller. Repeat.

Case $s = 0$. Then $\operatorname{cosupp}(I, m)$ does not meet the zero set of $N(I)$. On the open set $U = X \setminus V(N(I))$ the ideal $I$ equals $M(I)$, which is monomial. Apply Theorem 3.3.8 on $U$ and extend the sequence to $X$ by Lemma 3.3.2.

Since $s$ decreases in each round of the first case, we reach the second case, and at its end the cosupport is empty. $\square$

Kollár first applies order reduction to $N(I)$ until its maximal order is less than $m$, and only then lowers $s$ [Kol07, Chapter 3], Section "Order reduction for marked ideals". The argument above does not need this preliminary step. Each step is given by a rule from (O$_n$) or from Theorem 3.3.8, and Kollár checks that the composite rule commutes with smooth morphisms.

### Principalization

**Theorem 3.3.11 (principalization).** Assume (M$_n$). Let $X$ be a smooth variety of dimension $n$, $I$ an ideal sheaf nonzero on each component, and $E$ a divisor with simple normal crossings and ordered index set. Then there is a blowup sequence $\Pi \colon X_r \to \dots \to X_0 = X$ with smooth centers that have simple normal crossings with the transforms of $E$, each lying over $V(I)$, such that $\Pi^* I = \mathcal{O}_{X_r}(-G)$ for a divisor $G \ge 0$ supported on the exceptional divisors, which are part of the divisor $E_r$ with simple normal crossings.

Node: SG00000042 · Lean: `Singularity.exists_map_chartSeqMap_eq_span_monomial` (in the chart model). The global divisor is not in Lean yet.

*Proof.* Apply (M$_n$) with $m = 1$. A blowup sequence of order at least 1 is a sequence whose centers lie in $V(I_i)$, and $\operatorname{cosupp}(I_r, 1) = \emptyset$ means $I_r = \mathcal{O}_{X_r}$. Since $I_{i+1} = \mathcal{O}(F_i) \cdot \pi_i^* I_i$, we get $\Pi^* I = \mathcal{O}(-G) \cdot I_r = \mathcal{O}(-G)$, with $G$ the sum of the pullbacks to $X_r$ of the exceptional divisors $F_i$. By induction, $\Pi_i^* I = \mathcal{O}(-G_i) \cdot I_i \subseteq I_i$, where $\Pi_i \colon X_i \to X$, so $Z_i \subseteq V(I_i) \subseteq \Pi_i^{-1}(V(I))$. $\square$

With (M$_0$) and Theorems 3.3.6 and 3.3.10, induction on $n$ gives (M$_n$) for all $n$. Theorem 3.3.6 needs (M$_{n-1}$) in the functorial form, and our proof of Theorem 3.3.10 gives only existence, so this induction uses the functorial form of Theorem 3.3.10 from [Kol07, Chapter 3]. So Theorem 3.3.11 proves Theorem 1.1.6, with $E = \emptyset$, and Theorem 1.1.7, after we order the index set of $E$ in any way. The functorial forms of the steps give Theorem 1.1.8 [Kol07, Chapter 3]. For an unordered divisor $E$, Kollár first blows up the intersections of the components of $E$ to make them disjoint; these centers need not lie over $V(I)$.

### The map of the induction

The proof has the following structure. Each arrow is a theorem of this volume; the steps marked "cited" use results of [Kol07, Chapter 3] that we state without proof.

1. (M$_0$) holds, since the ideals are unit ideals.
2. (M$_{n-1}$) gives Lemma 3.3.4, by the going-up theorem (Theorem 3.2.4, which rests on the restriction theorem, Theorem 3.1.3, and on Theorem 2.2.7) and Lemma 3.3.3.
3. Lemma 3.3.4, Lemma 3.3.3 (3) and maximal contact (Theorem 2.3.3) give Theorem 3.3.5.
4. Theorem 3.3.5, tuning (Remark 3.2.12, cited), uniqueness of maximal contact (Corollary 3.2.11, with the étale form cited) and globalization (cited) give (O$_n$), Theorem 3.3.6.
5. (O$_n$), Lemma 3.3.7 and Theorem 3.3.8 give (M$_n$), Theorem 3.3.10. Step 4 in dimension $n + 1$ needs the functorial form of (M$_n$), which is cited.
6. (M$_n$) with the mark 1 gives principalization, Theorem 3.3.11, and so Theorems 1.1.6 and 1.1.7; Theorem 1.2.1 then gives resolution.

The characteristic is used in step 2, through Lemma 2.1.4 and the division by $k!$ in Theorem 3.1.3, in step 3, through Theorem 2.3.3, and in step 4, through Proposition 3.2.10. Section 2.4 explains why each of these fails in characteristic $p$.

### The invariant

Kollár explains the role of an invariant as follows [Kol07, Chapter 3]. The inductive proof gives resolutions only locally. The best way to patch them would be an invariant $\operatorname{inv}(x, X)$ of the points, with values in an ordered set, that is upper semicontinuous and such that each step of the resolution blows up the locus where it is maximal. With some modification this is done in [Vil89], [BM97] and [EH02], but the known invariants are complicated. Informally, they record the order of $I$ at $x$, then the order of the coefficient ideal on a hypersurface of maximal contact, then the same data in the next dimension, together with the exceptional divisors through $x$. Kollár's proof does not define an invariant. The uniqueness of Corollary 3.2.11 and the globalization theorem take its place, following a suggestion of Włodarczyk [Wlo05].

A different approach blows up weighted centers. Abramovich, Temkin and Włodarczyk [ATW24] and McQuillan [McQ20] attach to each point a simpler invariant, and a single weighted blowup at the locus of its maximal value makes it drop. Volume 9, Section 2.2, explains why this invariant does not extend to positive characteristic.

Node: SG0000001Q · Lean: `Singularity.weightedBlowup_invariant_lt` (planned, no Lean statement yet)

### A complete run

We follow the proofs of this section on the ideal $I = (x^2, y^3)$ on $X = \mathbb{A}^2$, with $E = \emptyset$, as in the example of Section 1.3. The aim is principalization, so by Theorem 3.3.11 we run (M$_2$) with the mark 1. At each step we choose the hypersurface of maximal contact by hand. The run therefore follows the existence proofs. We do not check that the functorial rule of [Kol07, Chapter 3] makes the same choices, although the centers that we get are the natural ones.

*Round 1.* We apply Theorem 3.3.10 to $(I, 1)$. Since $E = \emptyset$, Lemma 3.3.7 gives $M(I) = \mathcal{O}$ and $N(I) = I$. The cosupport of $(I, 1)$ is the origin, so $s = \operatorname{ord}_0 I = 2$, and $J = N(I) + I^2 = I$, with the mark 2. This is the maximal order of $I$, so we apply Theorem 3.3.5. By the example for this ideal at the end of Section 2.1, $MC(I) = D(I) = (x, y^2)$, and $H = (x = 0)$ is a global hypersurface of maximal contact. Step A is empty, since $E = \emptyset$. In Step B we apply Lemma 3.3.4 to the divisor $H$. No component of $H$ lies in $\operatorname{cosupp}(I, 2)$, which is the origin, so $Z_{-1} = \emptyset$. With $m = 2$ the coefficient ideal is
$$C_H(I) = (I|_H) + (D(I)|_H)^2 = (y^3) + (y^4) = (y^3),$$
with the mark $2! = 2$. Now we apply (M$_1$) to $(H, (y^3), 2)$. On the curve $H$ we have $N = (y^3)$, $s = 3$ and $J' = (y^6) + (y^9) = (y^6)$ with the mark 6. Order reduction in dimension 1 blows up the point $y = 0$ and gives the unit ideal. By Theorem 3.2.4 this point is also the center in $X$. So the first center is the origin $Z_0 = \{0\}$.

Let $E_1$ be the exceptional curve. In the chart $x = x_1 y$ we have $E_1 = (y = 0)$ and
$$\pi^* I = (x_1^2 y^2, y^3) = y^2 (x_1^2, y).$$
So the transform of $(I, 2)$ is $(x_1^2, y)$, of maximal order 1, and Theorem 3.3.5 ends after one blowup. In the chart $y = y_1 x$ we get $\pi^* I = x^2 (1, x y_1^3)$, and the transform is the unit ideal. The transform of $(I, 1)$ is $I_1 = \mathcal{O}(-E_1) \cdot (x_1^2, y)$, in agreement with the formula $G_1 = (s - m) E_1 = E_1$ of the proof of Theorem 3.3.10.

*Round 2.* Now $E = (E_1)$, $M(I_1) = \mathcal{O}(-E_1)$ and $N(I_1) = (x_1^2, y)$. The cosupport of $(I_1, 1)$ is all of $E_1$. The ideal $N(I_1)$ is the unit ideal off the point $P$ given by $x_1 = y = 0$, and it has the order 1 at $P$. So $s = 1$ and $J = N(I_1) + I_1 = (x_1^2, y)$, with the mark 1. The curve $E_1 = (y = 0)$ is a global hypersurface of maximal contact, since $y \in J$. In Step A of Theorem 3.3.5 we apply Lemma 3.3.4 to the divisor $E_1 = (y = 0)$. Again $Z_{-1} = \emptyset$, since $\operatorname{cosupp}(J, 1) = \{P\}$. With $m = 1$ the coefficient ideal is $C_{E_1}(J) = J|_{E_1} = (x_1^2)$, with the mark 1, and the restriction of $E$ to $E_1$ is empty. On the curve $E_1$, Theorem 3.3.10 gives $s = 2$ and the marked ideal $(x_1^2)$ with the mark 2. Its order reduction blows up the point $P$ of $E_1$. After it, the transform of $((x_1^2), 1)$ on $E_1$ is $(t)$, where $t$ is a coordinate at the new divisor point, and this is a monomial ideal with the coefficient 1. Theorem 3.3.8 blows up this point once more, and the coefficient becomes 0. Lifted to $X_1$ by Theorem 3.2.4, the two centers are $P$ and then the point $P'$ where the birational transform of $E_1$ meets the new curve $E_2$.

We check this in coordinates. Blow up $P$. In the chart $x_1 = u$, $y = u v$ we have $E_2 = (u = 0)$, the transform of $E_1$ is $(v = 0)$, and
$$J_2 = u^{-1} (u^2, u v) = (u, v).$$
In the other chart, $y = w$ and $x_1 = w t$, the transform is $w^{-1} (w^2 t^2, w) = \mathcal{O}$. So $\operatorname{cosupp}(J_2, 1)$ is the point $P' = E_1 \cap E_2$. The blowup of $P'$ gives $J_3 = \mathcal{O}$ in both charts. So Step A already empties the cosupport, and Step B is empty. Since the mark of $N(I_1)$ is $s = m = 1$, the formula $G_{i+1} = \pi_i^* G_i + (s - m) F_i$ adds nothing new, and
$$I_3 = \mathcal{O}(-G_3), \qquad G_3 = E_1 + E_2 + 2 E_3,$$
where we write $E_1, E_2$ for the birational transforms. So $N(I_3) = \mathcal{O}$ and the next value of $s$ is 0.

*Round 3.* Now Theorem 3.3.8 applies to $I_3 = \mathcal{O}(-E_1 - E_2 - 2E_3)$ with $m = 1$ and the divisors in the order $E_1, E_2, E_3$. In Step 1 the maximal single coefficient is $\mu = 2$, attained by $E_3$. We blow up the curve $E_3$. This is the identity of the surface, and the curve comes back as the last divisor $E_4$ with the coefficient $\mu - m = 1$. Now $\mu = 1$, attained first by $E_1$, then by $E_2$ and by $E_4$. Three more blowups of curves give the coefficient 0 to each new divisor. All single coefficients are then $0 < 1$, all pairs have the value $0$, and the transform of $(I, 1)$ is the unit ideal.

The following table lists the seven blowups. The column "order" gives the order of the ideal that the current step reduces, at the center.

| Step | Round | Center in the surface | Ideal reduced | Mark | Order |
|---|---|---|---|---|---|
| 1 | 1 | origin | $I = (x^2, y^3)$ | 2 | 2 |
| 2 | 2 | $P = E_1 \cap (x_1 = 0)$ | $J = (x_1^2, y)$ | 1 | 1 |
| 3 | 2 | $P' = E_1 \cap E_2$ | $J_2 = (u, v)$ | 1 | 1 |
| 4 | 3 | curve $E_3$ | $\mathcal{O}(-E_1 - E_2 - 2E_3)$ | 1 | 2 |
| 5 | 3 | curve $E_1$ | $\mathcal{O}(-E_1 - E_2 - E_4)$ | 1 | 1 |
| 6 | 3 | curve $E_2$ | $\mathcal{O}(-E_2 - E_4)$ | 1 | 1 |
| 7 | 3 | curve $E_4$ | $\mathcal{O}(-E_4)$ | 1 | 1 |

Only the first three steps change the surface. They are the three point blowups of the example in Section 1.3, and the total transform is
$$\Pi^* I = \mathcal{O}(-2E_1 - 3E_2 - 6E_3).$$
We check this directly. The pullback of $I$ under the first blowup is $\mathcal{O}(-2E_1) \cdot (x_1^2, y)$. The point $P$ lies on $E_1$ and $(x_1^2, y)$ has the order 1 there, so after the second blowup we get $\mathcal{O}(-2E_1 - 3E_2) \cdot (u, v)$. The point $P'$ lies on $E_1$ and $E_2$, and $(u, v)$ has the order 1 there, so the coefficient of $E_3$ is $2 + 3 + 1 = 6$. The four blowups of curves do not change the surface or $\Pi^* I$. They only change the transform of the marked ideal, and they record that the problem is solved.

### A marked ideal with a monomial part

The complete run starts with $E = \emptyset$, so the monomial part appears only after the first blowup. The next example starts with a monomial part and shows both cases of the proof of Theorem 3.3.10.

**Example 3.3.12 (the two cases of Theorem 3.3.10).** Let $X = \mathbb{A}^2$ with the coordinates $x, y$, let $E = (E^1)$ with $E^1 = (x = 0)$, and let
$$I = (x^2 y, \; x^3) = (x^2) \cdot (x, y), \qquad m = 2.$$
By Lemma 3.3.7, $M(I) = \mathcal{O}(-2E^1)$ and $N(I) = (x, y)$. The order of $I$ at a point of $E^1$ is $2 + \operatorname{ord} N(I)$, which is 3 at the origin and 2 elsewhere, and off $E^1$ the ideal $I$ is the unit ideal. So $\operatorname{cosupp}(I, 2) = E^1$. The ideal $N(I)$ has the order 1 at the origin and 0 at the other points of $E^1$, so $s = 1$.

*Case $s \ge 1$.* The ideal of the proof is $J = N(I)^2 + I = (x, y)^2$, with the mark $ms = 2$. Its maximal order is 2, attained at the origin only, and the blowup of the origin is an order reduction for $(J, 2)$: in the chart $y = y_1 x$ the transform is $x^{-2} (x^2, x^2 y_1, x^2 y_1^2) = \mathcal{O}$, and the other chart is the same. The origin is a point of the smooth curve $E^1$, so the center has simple normal crossings with $E$. Let $F$ be the exceptional curve, the second divisor. In the chart $x = x_1 y$ we have $F = (y = 0)$, the birational transform $E^1_1 = (x_1 = 0)$, and
$$\pi^* I = (x_1^2 y^3, \; x_1^3 y^3) = (x_1^2 y^3), \qquad I_1 = y^{-2} (x_1^2 y^3) = (x_1^2 y).$$
In the chart $y = y_1 x$ the curve $E^1_1$ does not appear, $F = (x = 0)$, and $I_1 = x^{-2} (x^3 y_1, x^3) = (x)$. So $I_1 = \mathcal{O}(-2E^1_1 - F)$. This agrees with the formula of the proof: the transform of $(N(I), 1)$ is $N_1 = \mathcal{O}$, and
$$G_1 = \pi^* G_0 + (s - m) F = 2 (E^1_1 + F) - F = 2E^1_1 + F.$$
Now $N(I_1) = \mathcal{O}$, so the next value of $s$ is 0.

*Case $s = 0$.* Now $I_1$ is monomial, and Theorem 3.3.8 applies with the divisors in the order $E^1_1, F$ and the coefficients 2 and 1. In Step 1 the maximum is $\mu = 2 \ge m$, attained by $E^1_1$. We blow up the curve $E^1_1$. This is the identity of the surface, and the curve comes back as the last divisor $E^3$ with the coefficient $\mu - m = 0$. Now the coefficients are 1 on $F$ and 0 on $E^3$, so $\mu = 1 < 2$ and Step 1 ends. In Step 2 the only pair is $\{F, E^3\}$, with the value $1 + 0 = 1 < 2$. So the cosupport is empty, and the transform of $(I, 2)$ is $\mathcal{O}(-F)$, of maximal order 1.

The run has two blowups: a point and then a curve. The rule is not the shortest one. By Exercise 3 below, the blowup of the curve $E^1$ alone is an order reduction for $(I, 2)$. The rule of Theorem 3.3.10 lowers $s$ first because this works for every marked ideal, and because each step is given by a rule that commutes with smooth morphisms.

### Exercises

1. (Theorem 3.3.5 for the cusp.) Let $I = (y^2 - x^3)$ on $\mathbb{A}^2$, with $m = 2$ and $E = \emptyset$. Run the proof of Theorem 3.3.5 with $H = (y = 0)$, and show that it blows up the origin once. Hint: by Example 2.3.7, $C_H(I) = (x^3)$ with the mark 2. On the curve $H$, Theorem 3.3.10 gives $N = (x^3)$, $s = 3$ and $J' = (x^6) + (x^9) = (x^6)$ with the mark 6, and the blowup of the point gives the unit ideal. In $X$ the transform is $(y_1^2 - x)$, of order 1, as in Example 2.2.5.
2. (The monomial rule.) Let $E^1 = (x = 0)$ and $E^2 = (y = 0)$ on $\mathbb{A}^2$, and let $I = (x^2 y^3) = \mathcal{O}(-2E^1 - 3E^2)$ with the mark 2. Run the rule of Theorem 3.3.8. Hint: Step 1 blows up the curve $E^2$, which comes back as $E^3$ with the coefficient 1, and then the curve $E^1$, which comes back as $E^4$ with the coefficient 0. In Step 2 the pair $\{3, 4\}$ has the value $1 < 2$. The final transform is $\mathcal{O}(-E^3)$.
3. (A shorter sequence.) In Example 3.3.12, blow up the curve $E^1$ instead of the origin. Show that the transform of $(I, 2)$ is $(x, y)$, of maximal order 1. Hint: the blowup of a curve on a surface is the identity, and the transform is $\mathcal{O}(2E^1) \cdot I$.
4. (Another hypersurface of maximal contact.) In the complete run, show that $H' = (x = y^2)$ is also a hypersurface of maximal contact for $I = (x^2, y^3)$, and that $C_{H'}(I) = (y^3)$ in the coordinate $y$ on $H'$, as for $H$. Hint: $x - y^2 \in MC(I) = (x, y^2)$. On $H'$ we have $I|_{H'} = (y^4, y^3)$ and $D(I)|_{H'} = (y^2, y^2)$.

*Remark (positive characteristic).* Two steps of the induction fail in characteristic $p$. Maximal contact fails by Example 2.4.2, and with it Theorem 3.3.5. The restriction theorem, Theorem 3.1.3, fails because it divides by $k!$. The combinatorial parts survive. Lemma 3.3.7, Theorem 3.3.8 and the passage from (O$_n$) to (M$_n$) in Theorem 3.3.10 use only orders of ideals and blowups, with no derivatives and no division. So in positive characteristic the open problem is order reduction for ideals, (O$_n$), and not the reduction of marked ideals to it.

### Notes and references

The structure of the induction, Lemma 3.3.4, Theorems 3.3.5, 3.3.6 and 3.3.10, and Example 3.3.9 are from [Kol07, Chapter 3], Sections "Plan of the proof", "Order reduction for ideals" and "Order reduction for marked ideals". The monomial case, Theorem 3.3.8, follows Kollár's Step 3 with the coefficients attached to the components. Włodarczyk's proof [Wlo05] has the same shape, with a homogenized coefficient ideal in place of $W_s(I)$. In the preprint arXiv:math/0508332, order reduction for ideals, (O$_n$), is Theorem 68, order reduction for marked ideals, (M$_n$), is Theorem 69, and the main inductive steps are item 70. Lemma 3.3.4 corresponds to Lemma 102, Theorem 3.3.6 to Theorem 103, Theorem 3.3.5 to item 104 (Step 2, the maximal contact case), and the globalization theorem is Theorem 105. Theorem 3.3.10 corresponds to Theorem 107, with the plan of the proof in item 109 and the proof, which writes $I = M(I) \cdot N(I)$, in item 111. Example 3.3.9 is Example 112. The Lean library does not state principalization; Chapter 4 explains what it states instead (node SG0000001P).
