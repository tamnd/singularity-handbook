---
title: An infinite regress for a fixed toric supply
nodes: [SG000000BV, SG0000001J, SG000000CC, SG000000C9]
sources: [Stacks, Har, CLS, KKMS, Ful93, CP19, Hir64]
status: drafted
drafted_by: writer
reviewed_by: []
---
## An infinite regress for a fixed toric supply

Section 12.56 left the fixed-supply form $\mathrm{N3c}^{\rm fix}(K, S)$ as one of two open forms of node N3c. It asks that one fixed supply of choices gives finite regress trees. This section tests that form on one explicit input. The input is a weighted blowup of $\mathbb{A}^4$ with one singular point. The supply is given by toric rules, and it never consults a repair or the statement $P(K)$. Its regress tree is infinite. The input has a repair, so the failure is a property of the supply and not of the input. The example also shows how the node must be stated: with call trees, with a named class of inputs, and with the totality of the supply split off as an instance of node N2.

The results are these.

1. *Call trees.* A supply fixes every choice of the reduction of Theorem 12.50.19. Its tree is a tree of calls, in which a node returns the repair that its own subtree builds (Definition 12.58.1). A finite call tree returns a repair in blowup form (Proposition 12.58.4). The static descendant sets of Theorem 12.50.19 need repairs as data, so Definition 12.56.11, part 2, must be read with call trees (Remark 12.58.2).
2. *The example.* The input $Q'$ is $\mathbb{A}^4$ with the ideal $(a, b, c)^2 + (d)$ at the origin. The supply $S_{\rm 2pt}$ uses two toric witnesses, each with one singular point (Construction 12.58.9). Its call tree at $Q'$ is an infinite path, under the regular Theorem A rule and under the construction in the proof of Theorem 12.32.17 (Theorem 12.58.13). Along the path the base cones are $B^n(\mathbb{R}^4_{\ge 0})$ for a matrix $B$ with characteristic polynomial $x^4 - x^3 - x^2 - x - 1$, and the only valuation that dominates every base ring is an Abhyankar monomial valuation of rank 1 and rational rank 4 (Theorem 12.58.15).
3. *Consequences.* $\mathrm{N3c}^{\rm fix}(K, S_{\rm 2pt}, \mathcal{C}_{Q'})$ is false, while every input of the class $\mathcal{C}_{Q'}$ has a repair. If $\mathrm{N2}^{\rm bl}(K)$ holds, for example in characteristic 0, then the statement that every total supply has finite trees is false (Corollary 12.58.18). Under $\mathrm{SP}^{\rm w}(K)$ and $\mathrm{PS}^{\rm bl}(K)$ some strategy $\sigma^E$ of Proposition 12.54.13 has an infinite tree, and this holds with no hypothesis in characteristic 0, and for a partial strategy on $\mathcal{C}_{Q'}$ (Proposition 12.58.19).
4. *Tame witnesses are not enough.* The witnesses of $S_{\rm 2pt}$ have one bad point each, of the same type as the bad point of the input. So the converse of the heuristic of Remark 12.56.19 fails (Proposition 12.58.20).
5. *The node.* We state $\mathrm{N3c}^{\rm fix}(K, S, \mathcal{C}')$ for an explicit supply on a class closed under the descendants it calls, and split it into totality $\mathrm{N2}^S$ and termination $\mathrm{Term}(S)$. Only $\mathrm{Term}(S)$ is new content (Definition 12.58.24, Proposition 12.58.25).

The external inputs are those of Sections 12.50, 12.54 and 12.56, so in particular Theorem 12.35.1 and through it [CP19, Theorem 1.1], whose clause 2 is proved in [CP19] only by a sketch. The example itself does not use that clause, because the steps of Theorem 12.54.5 that need it do not occur. We use standard facts on toric varieties from [CLS], [KKMS] and [Ful93], and resolution in characteristic 0 [Hir64] through Volume 2. The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts, with the corrections listed in the Status subsection. Nothing here is in Lean.

### Conventions

We keep the Conventions of Sections 12.50, 12.54 and 12.56. So inputs $(X, I, s, f \colon Y \to X_s)$, repairs, the blowup form, $\mathrm{Good}$, $\mathrm{Bad}$, $\mathcal{V}_s$, $G(M)$, the centers $c_M(\nu)$, the facts (F1) to (F3), Construction 12.50.6, the inputs $D_t$ of Theorem 12.50.13 and $E_t$ of Theorem 12.50.17, the class $\mathcal{C}$ and its subclass $\mathcal{C}_0$, and the statements $P(K)$, $\mathrm{SP}^{\rm w}(K)$, $\mathrm{PS}^{\rm bl}(K)$, $\mathrm{AG}(K)$ and $\mathrm{N2}^{\rm bl}(K)$ are as there. We fix a field $k$ and a function field $K/k$ of transcendence degree 4. From Construction 12.58.9 on, $K = k(x_1, x_2, x_3, x_4)$.

*Toric notation.* Let $N = \mathbb{Z}^4$ with basis $e_1, \dots, e_4$, let $M$ be the dual lattice, and write $x^m$ for $m \in M$, so that $k[M] = k[x_1^{\pm 1}, \dots, x_4^{\pm 1}] \subseteq K$. Let $\sigma_0 = \mathbb{R}^4_{\ge 0}$, so $U_{\sigma_0} = \mathbb{A}^4$. For a fan $\Sigma$ with support $\sigma_0$ let $X_\Sigma$ be its toric variety, with the proper birational toric morphism $X_\Sigma \to \mathbb{A}^4$, and put $Y_\Sigma = X_\Sigma \times_{\mathbb{A}^4} X_s$ with $s = 0$. For a cone $\sigma$ let $U_\sigma = \operatorname{Spec} k[\sigma^\vee \cap M]$, and for a cone of dimension 4 let $x_\sigma$ be its fixed point. The *index* of a simplicial cone of dimension 4 is the absolute value of the determinant of its primitive generators. If $\sigma = \operatorname{cone}(g_1, \dots, g_4)$ is a cone of $\Sigma$ of dimension 4 and $v$ lies in its interior, the *star* of $\Sigma$ at $v$ replaces $\sigma$ by the four cones obtained by replacing one $g_i$ by $v$.

*Weight ideals.* For an ordered basis $G = (g_1, \dots, g_4)$ of $N$ put
$$w_G = g_1 + g_2 + g_3 + 2 g_4, \qquad u_G = g_1 + g_2 + g_3 + g_4,$$
let $y_i = x^{g_i^*}$ be the coordinates of $U_{\operatorname{cone}(G)} \cong \mathbb{A}^4$ dual to $G$, and let $\mathfrak{J}_G = (y_1, y_2, y_3)^2 + (y_4)$, the *weight ideal* of $G$. For the standard basis $E = (e_1, \dots, e_4)$ we write $\mathfrak{J}_E = (a, b, c)^2 + (d)$ with $a, b, c, d$ the coordinates $x_1, \dots, x_4$.

*Monomial valuations.* For $v \in \sigma_0$ with positive coordinates, $\nu_v$ is the valuation of $K/k$ with $\nu_v(\sum c_m x^m) = \min \{ \langle m, v \rangle : c_m \ne 0 \}$ on $k[M]$. It is centered at $s$.

We use these standard facts. They are statements about lattices, and their proofs hold over any field [KKMS, Chapter I], [Ful93, Section 2.1].

- (T1) $X_\Sigma$ is regular exactly along the orbits of the cones generated by part of a basis of $N$ [CLS, Theorems 3.1.19 and 3.2.6]. So if a cone $\tau$ of dimension 4 has index greater than 1 and all its proper faces are regular, and all other cones are regular, then $\operatorname{Sing}(X_\Sigma) = \{x_\tau\}$.
- (T2) The star of $\Sigma$ at a point $v$ in the interior of a cone $\sigma$ of dimension 4 gives a projective toric morphism that is an isomorphism over $X_\Sigma \setminus \{x_\sigma\}$, because every proper face of $\sigma$ and every other cone of $\Sigma$ stays a cone.
- (T3) For a refinement $\Sigma'$ of $\Sigma$, the orbit of $\sigma' \in \Sigma'$ maps into the orbit of the smallest cone of $\Sigma$ that contains $\sigma'$ [CLS, Lemma 3.3.21]. In particular, if the relative interior of $\sigma'$ lies in the interior of a cone $\sigma$ of dimension 4, then the orbit of $\sigma'$ maps to $x_\sigma$. The center of $\nu_v$ on $X_\Sigma$ is the orbit of the smallest cone that contains $v$, so for $v$ in the interior of a cone $\sigma$ of dimension 4 it is $x_\sigma$.
- (T4) If $\mathfrak{a}$ is a monomial ideal on $U_\sigma$ all of whose powers are integrally closed, then $\mathrm{Bl}_{\mathfrak{a}} U_\sigma$ is the toric variety of the normal fan of the Newton polyhedron of $\mathfrak{a}$ [KKMS, Chapter I, Section 2]. A monomial ideal becomes invertible on $X_\Sigma$ exactly when $\Sigma$ refines this normal fan.

On every fan in this section the ideal $\mathfrak{J}_E$ is invertible, so the good points of $Y_\Sigma$ are its regular points.

### Supplies and call trees

The reduction of Theorem 12.50.19 makes many choices, and some of them are made after earlier calls have returned. A fixed supply must make all of them, and its tree must record the order of the calls.

**Definition 12.58.1 (supplies and call trees).** Let $\mathcal{C}'$ be a class of inputs with function field $K$, possibly with extra data attached to each input. A *supply* $S$ on $\mathcal{C}'$ fixes, at each member $\mathbf{Y} = (X, I, s, Y)$ of $\mathcal{C}'$ that is not good, the following choices of the reduction of Theorem 12.50.19.

- (a) For each closed point $\nu$ of $\mathcal{V}_s$, a witness $w(\nu, \mathbf{Y}) = \mathrm{Bl}_{K_\nu} Y$ of $\mathrm{LU}^{\rm rel}_{\rm bl}(\nu, Y)$, with its ideal $K_\nu$.
- (b) A finite subcover $M_1, \dots, M_r$ of the open sets $G(w(\nu, \mathbf{Y}))$, with an order.
- (c) At each SP-datum of the run, the spreading out $U^\circ$, $L^\circ$ of Lemma 12.50.12 over a fixed $X^\circ$.
- (d) At each SP-datum, an output $(W_A = \mathrm{Bl}_{J_A} U^\circ, F)$ of Theorem 12.32.17 for $(U^\circ, L^\circ)$, and the gluing ideal of Remark 12.32.23(b) as a function of the repairs returned at the points of $F$.
- (e) The extensions $H^\sharp$ of Lemma 12.50.1, part 5.
- (f) The choices in the proof of Theorem 12.54.5, and the ideal $\mathfrak{K}$ of Corollary 12.54.6.
- (g) The ideal $\mathcal{K}$ of Step 3 of Construction 12.50.6 with $V_2 = \mathrm{Bl}_{\mathcal{K}} M_1$.
- (h) $W_1$ by Theorem 12.50.17 from the repairs returned at the inputs $E_t$, and the open set $\tilde U_2$.
- (i) The data of Step 5 and the join of Step 6, and the order of the pairs in the proof of Theorem 12.50.5, part 1.
- (j) The order of the calls. In each pair: the $D$-children of the Step 2 call of $\mathrm{SP}^{\rm w}$, then those of the call in Corollary 12.54.6, then the inputs $E_t$ for $t \in F_1$ in a fixed order, then the $D$-children of the Step 5 call.

The *run* of $S$ at $\mathbf{Y}$ is this. If $\mathbf{Y}$ is good, it returns $Y$. If $r = 1$, it returns $M_1$, which is good by Lemma 12.50.2, part 4. Otherwise it follows the proof of Theorem 12.50.19 with the choices of $S$. It creates the children in the order (j), one at a time. A child is created only after every earlier child has returned, and a child returns the repair that its own run builds. The *call tree* $T_S(\mathbf{Y})$ is the rooted tree of all nodes that are ever created, so it is the union of its finite stages. A node is *stuck* if its run needs a choice that $S$ does not define, or creates a child outside $\mathcal{C}'$. A child whose subtree is infinite never returns, and then no later sibling is created. We say $T_S(\mathbf{Y})$ is *finite* if it has finitely many nodes and no stuck node. The supply is *total* on $\mathcal{C}'$ if no node of any call tree is stuck.

Status: definition.

Lean: none.

**Remark 12.58.2 (static descendant sets and call trees).** In Theorem 12.50.19 and Proposition 12.50.24 the descendants of a node form a set fixed in advance. For $r \ge 3$, or whenever $D$-children occur, later descendants depend on the repairs that earlier ones return. The output $W_0$ of Step 2 is glued from repairs of the inputs $D_t$, then $V_2$ depends on $W_0$, and $F_1$ and the inputs $E_t$ depend on $V_2$. A static descendant set therefore needs these repairs as data. A supply that is named in the sense of Definition 12.56.11, part 2, may not take repairs as data. Call trees remove the problem: the repair that a child returns is the one that its own subtree builds. So Definition 12.56.11, part 2, should be read with call trees. For the strategies $\sigma^E$ of Proposition 12.54.13 every call of $\mathrm{SP}^{\rm w}$ is answered by hypothesis, and the static reading is correct there.

**Lemma 12.58.3 (finite branching).** Every node of a call tree has finitely many children. So a call tree has finitely many nodes if and only if it has no infinite path.

Status: proved here.

Lean: none.

*Proof.* A node runs $r - 1$ pairs, and each pair has finitely many $D$-children by Theorem 12.50.13 and finitely many $E$-children by Theorem 12.50.17, since $F$ and $F_1$ are finite. The second claim is König's lemma. $\square$

**Proposition 12.58.4 (a finite call tree returns a repair).** If $T_S(\mathbf{Y})$ is finite, then every node of it returns a repair in blowup form of its input. In particular $\mathbf{Y}$ has a repair in blowup form.

Status: proved here, given Theorem 12.50.19 and the results it cites.

Lean: none.

*Proof.* Induction on the height of the finite tree. A good node returns $Y$, which is its own repair, and a node with $r = 1$ returns the good model $M_1 = \mathrm{Bl}_{K} Y$ with $V(K) \subseteq Y_s$, which is a repair in blowup form. At any other node, no node is stuck, so every choice is defined, and by induction every child returns a repair in blowup form. The proof of Theorem 12.50.19, with Theorems 12.50.13 and 12.50.17 at each call and Theorem 12.50.8 at each pair, then builds a repair in blowup form from these repairs. $\square$

The proposition has the content of Proposition 12.56.12. Its proof is more careful, because it follows the order in which the repairs are built.

### Two toric lemmas

The example uses two kinds of blowup: the blowup of a weight ideal, which creates one singular point of index 2, and the blowup of that point, which resolves it.

**Lemma 12.58.5 (weight ideals).** Let $G = (g_1, \dots, g_4)$ be a basis of $N$, and work on $U = U_{\operatorname{cone}(G)} = \operatorname{Spec} k[y_1, \dots, y_4]$.

1. For $n \ge 1$, $\mathfrak{J}_G^n$ is spanned by the monomials $y^m$ with $m_1 + m_2 + m_3 + 2 m_4 \ge 2n$, and it is integrally closed.
2. $\mathrm{Bl}_{\mathfrak{J}_G} U$ is the toric variety of the star of $\operatorname{cone}(G)$ at $w_G$. Its four cones are $\operatorname{cone}(G)$ with $g_i$ replaced by $w_G$, and their indices are $1, 1, 1, 2$.
3. The cone $\tau_G = \operatorname{cone}(g_1, g_2, g_3, w_G)$ has all its proper faces regular, and $N$ is generated by $g_1, g_2, g_3, w_G$ and $u_G = \frac12 (g_1 + g_2 + g_3 + w_G)$.

So $\mathrm{Bl}_{\mathfrak{J}_G} U$ has exactly one singular point, $x_{\tau_G}$, and it lies over the origin of $U$.

Status: proved here, given (T1) to (T4).

Lean: none.

*Proof.* Put $\ell(m) = m_1 + m_2 + m_3 + 2 m_4$. The generators $y_i y_j$ with $i, j \le 3$ and $y_4$ have $\ell = 2$, so every monomial of $\mathfrak{J}_G^n$ has $\ell \ge 2n$. Conversely, let $\ell(m) \ge 2n$. If $m_4 \ge n$, then $y_4^n$ divides $y^m$. Otherwise $m_1 + m_2 + m_3 \ge 2(n - m_4)$, so $y_1^{m_1} y_2^{m_2} y_3^{m_3}$ is divisible by a monomial of degree $2(n - m_4)$ in $y_1, y_2, y_3$, which is a product of $n - m_4$ quadratic monomials. Multiply by $y_4^{m_4}$. So $y^m \in \mathfrak{J}_G^n$. The integral closure of a monomial ideal is spanned by the monomials whose exponents lie in its Newton polyhedron. The Newton polyhedron of $\mathfrak{J}_G^n$ lies in $\{ m \ge 0 : \ell(m) \ge 2n \}$, whose lattice points are already in $\mathfrak{J}_G^n$. This proves part 1.

The Newton polyhedron $\{ m \ge 0 : \ell(m) \ge 2 \}$ has the facets $m_i = 0$, with inner normals $g_i$, and $\ell = 2$, with inner normal $w_G$, because $\langle m, w_G \rangle = \ell(m)$ in the dual basis. Its vertices are $2 g_1^*$, $2 g_2^*$, $2 g_3^*$ and $g_4^*$. The facets through $2 g_i^*$ with $i \le 3$ are $m_j = 0$ for $j \ne i$ and $\ell = 2$, and the facets through $g_4^*$ are $m_1 = m_2 = m_3 = 0$ and $\ell = 2$. So the normal cone at the vertex for $g_i$ is $\operatorname{cone}(G)$ with $g_i$ replaced by $w_G$, and the normal fan is the star at $w_G$. Replacing $g_i$ by $w_G$ multiplies the determinant by the coefficient of $g_i$ in $w_G$, which is $1, 1, 1, 2$. Part 2 follows from part 1 and (T4).

For part 3, three of the vectors $g_1, g_2, g_3, w_G$ together with $g_4$ form a basis of $N$: this is clear for $g_1, g_2, g_3$, and for $g_i, g_j, w_G$ with $\{i, j, h\} = \{1, 2, 3\}$ the determinant with $g_4$ is the coefficient $\pm 1$ of $g_h$ in $w_G$. So every face of dimension 3, and every smaller face, is regular. Further $g_1 + g_2 + g_3 + w_G = 2 u_G$, and $g_4 = u_G - g_1 - g_2 - g_3$, which gives the generators of $N$. The last sentence follows from (T1) and (T3), since the interior of $\tau_G$ lies in the interior of $\operatorname{cone}(G)$. $\square$

**Lemma 12.58.6 (the point of index 2).** Let $v_1, \dots, v_4 \in N$ be linearly independent with $N = \sum \mathbb{Z} v_i + \mathbb{Z} u$, where $u = \frac12 (v_1 + \dots + v_4)$, and let $\tau = \operatorname{cone}(v_1, \dots, v_4)$.

1. $U_\tau \cong \operatorname{Spec} k[z_1, \dots, z_4]^{(2)}$, the spectrum of the second Veronese subring, with $x_\tau$ the origin.
2. Let $\mathfrak{n}$ be the ideal of $U_\tau$ spanned by the monomials of degree 2. Then $\mathfrak{n}^n$ is spanned by the monomials of even degree at least $2n$, and it is integrally closed.
3. $\mathrm{Bl}_{\mathfrak{n}} U_\tau$ is the toric variety of the star of $\tau$ at $u$. Its four cones are regular, and it is an isomorphism over $U_\tau \setminus \{x_\tau\}$.

Status: proved here, given (T2) and (T4).

Lean: none.

*Proof.* In the coordinates of $N_{\mathbb{Q}}$ with respect to $v_1, \dots, v_4$ we have $N = \mathbb{Z}^4 + \mathbb{Z}(\frac12, \frac12, \frac12, \frac12)$, so $M = \{ m \in \mathbb{Z}^4 : m_1 + \dots + m_4 \text{ even} \}$, and $\tau^\vee \cap M$ is the set of $m \ge 0$ of even degree. This is part 1, with $z^m$ for these $m$. A monomial of even degree $2j$ is a product of $j$ monomials of degree 2, which gives the first claim of part 2. The Newton polyhedron of $\mathfrak{n}^n$ is $\{ m \ge 0 : \sum m_i \ge 2n \}$, and its points in $M$ are the monomials of even degree at least $2n$, so $\mathfrak{n}^n$ is integrally closed. The Newton polyhedron of $\mathfrak{n}$ has the vertices $2 e_i^*$ and the facets $m_i = 0$ and $\sum m_i = 2$, whose inner normal $(1, 1, 1, 1)$ spans the ray of $u$. So its normal fan is the star at $u$, with the cones $\operatorname{cone}(v_j \ (j \ne i), u)$. Such a cone has determinant $\pm \frac12$ in the coordinates of the $v_i$, and $N$ has covolume $\frac12$ there, so its index is 1. The last claim is (T2). $\square$

### The root, the repair and the class

**Lemma 12.58.7 (the root and its repair).** Let $Q' = (\mathbb{A}^4, \mathfrak{J}_E, 0, Y)$ with $Y = \mathrm{Bl}_{\mathfrak{J}_E \mathcal{O}_{X_s}} X_s$ and $X_s = \operatorname{Spec} \mathcal{O}_{\mathbb{A}^4, 0}$.

1. $Y = Y_{\Sigma_Y}$, where $\Sigma_Y$ is the star of $\sigma_0$ at $w = w_E = (1, 1, 1, 2)$. Its cones are $\sigma_i = \operatorname{cone}(e_j \ (j \ne i), w)$ for $i = 1, \dots, 4$, of indices $1, 1, 1, 2$. Put $\tau = \sigma_4$.
2. $Q'$ is a blowup input with function field $k(x_1, \dots, x_4)$, and $\mathrm{Bad}(Y) = \operatorname{Sing}(Y) = \{x_\tau\}$. So $Q'$ is not good.
3. Let $\mathfrak{n}$ be the ideal of Lemma 12.58.6 on $U_\tau$, extended by $\mathcal{O}$ to $Y$. Then $R = \mathrm{Bl}_{\mathfrak{n}} Y = Y_{\Sigma_R}$, where $\Sigma_R$ is the star of $\Sigma_Y$ at $u = u_E = (1, 1, 1, 1)$. It has 7 cones, all regular, and $R$ is a repair of $Q'$ in blowup form.

Status: proved here, given Lemmas 12.58.5 and 12.58.6.

Lean: none.

*Proof.* Part 1 is Lemma 12.58.5 with $G = E$ and (F3). The ideal $\mathfrak{J}_E$ is primary to the maximal ideal at the origin, so its non-invertible locus is $\{0\}$. By Lemma 12.58.5 the only singular point of $Y$ is $x_\tau$, and it lies over $0$. So $Y^*$ is regular, $\mathfrak{J}_E \mathcal{O}_Y$ is invertible, and $Q'$ is a blowup input with $\mathrm{Bad}(Y) = \operatorname{Sing}(Y) = \{x_\tau\}$ by Proposition 12.56.1. For part 3, Lemma 12.58.5, part 3, puts $\tau$ in the setting of Lemma 12.58.6 with $(v_i) = (e_1, e_2, e_3, w)$ and $u = u_E$. The ideal $\mathfrak{n}$ is cosupported at the closed point $x_\tau$, so its extension by $\mathcal{O}$ is coherent. By Lemma 12.58.6, $\mathrm{Bl}_{\mathfrak{n}} Y$ is the star at $u$, its new cones are regular, and the three cones $\sigma_1, \sigma_2, \sigma_3$ are regular. So $R$ is regular, $\mathfrak{J}_E \mathcal{O}_R$ is invertible, $R \to Y$ is projective and birational, and it is an isomorphism over $Y^*$ because $V(\mathfrak{n}) = \{x_\tau\} \subseteq Y_s$. $\square$

Proposition 12.38.26 also gives a repair of $Q'$, since $Q'$ is a toric input.

A supply is a function of the input, and the construction below uses a toric chart and an ordered basis that an abstract input does not carry. So we attach a chart.

**Definition 12.58.8 (the class $\mathcal{C}_{Q'}$).** A *decorated input of type $Q'$* is an input $(X, I, s, Y)$ with an open immersion $j \colon \mathbb{A}^4 \to X$ such that $j(0) = s$, $j^* I = \mathfrak{J}_E$ and $Y = \mathrm{Bl}_{I \mathcal{O}_{X_s}} X_s$. Let $\mathcal{C}_{Q'}$ be the class of decorated inputs of type $Q'$. The root $Q'$, with $j = \mathrm{id}$, is a member.

The decoration $j$ identifies $X_s$ with $\operatorname{Spec} \mathcal{O}_{\mathbb{A}^4, 0}$, the ideal $I$ with $\mathfrak{J}_E$ and $Y$ with the model of $Q'$. Every construction at $Q'$ transports along this identification, with the spreading out taken over $X^\circ = j(\mathbb{A}^4)$. If one prefers inputs without extra data, one can instead fix one decoration for each input that has one. The arguments below work in both settings.

### The supply

We name the cones and points that the supply uses. In $\Sigma_R$ let
$$\sigma' = \operatorname{cone}(u, e_1, e_2, e_3), \quad G' = (u, e_1, e_2, e_3), \quad t' = x_{\sigma'},$$
$$\sigma'' = \sigma_1 = \operatorname{cone}(e_2, e_3, e_4, w), \quad G'' = (e_2, e_3, e_4, w), \quad t'' = x_{\sigma''}.$$
Both cones are regular, so $G'$ and $G''$ are bases of $N$. Since $u$ lies in the interior of $\tau$, we have $\sigma' \subseteq \tau$, and $t'$ lies over the bad point $x_\tau$ of $Y$. The cone $\sigma''$ is a regular cone of $\Sigma_Y$, so $t''$ is a good point of $Y$, over the origin of $\mathbb{A}^4$. We compute
$$w_{G'} = (2, 2, 3, 1), \quad u_{G'} = (2, 2, 2, 1), \quad w_{G''} = (2, 3, 3, 5), \quad u_{G''} = (1, 2, 2, 3).$$

**Construction 12.58.9 (the supply $S_{\rm 2pt}$).** We define $S_{\rm 2pt}$ at $Q'$. At a member of $\mathcal{C}_{Q'}$ it is the transport along the decoration.

- (a) *Witnesses.* Let $K'$ be the ideal $\mathfrak{J}_{G'}$ on $U_{\sigma'} \subseteq R$, extended by $\mathcal{O}$, and let $K''$ be the ideal $\mathfrak{J}_{G''}$ on $U_{\sigma''} \subseteq Y$, extended by $\mathcal{O}$. Put
$$M_a = \mathrm{Bl}_{K'} R, \qquad M_b = \mathrm{Bl}_{K'' \mathcal{O}_R} R.$$
By (F1), $M_b = \mathrm{Bl}_{K_b} Y$ with $K_b = \mathfrak{n} K''$. By (F2), applied with the open set $Y \setminus \{x_\tau\}$, $M_a = \mathrm{Bl}_{K_a} Y$ for an ideal $K_a$ with $V(K_a) \subseteq \{x_\tau\}$, and we fix one. The witness at a closed point $\nu$ of $\mathcal{V}_s$ is $M_a$ if $c_R(\nu) \ne t'$, and $M_b$ if $c_R(\nu) = t'$.
- (b) *Cover.* $(M_0, M_1) = (M_a, M_b)$, so $r = 2$ and there is one pair.
- (c) *Spreading out.* $X^\circ = \mathbb{A}^4$. Every model is $Y_\Sigma$ for a fan $\Sigma$, every open set $U$ in an SP-datum is $Y_\Sigma$ minus finitely many closed points over $0$, and every ideal is the restriction of a monomial ideal on $X_\Sigma$ that is $\mathcal{O}$ off the fibre over $0$. We take $U^\circ = X_\Sigma$ minus the same points, and $L^\circ$ the restriction of that monomial ideal.
- (d) *Theorem A rule.* One of two rules, fixed once.
   - The *regular rule*. If $L^\circ$ is invertible, take $W_A = U^\circ$ and $F = \emptyset$. If the non-invertible locus of $L^\circ$ is one point $x_\sigma$ at which $L^\circ$ is an invertible ideal times $\mathfrak{J}_G$ for the basis $G$ of a regular cone $\sigma$, take for $W_A$ the star of $U^\circ$ at $w_G$, then at $u_G$, and $F = \emptyset$. At any other SP-datum, take a fixed output of Theorem 12.32.17.
   - The *named rule*. The construction in the proof of Theorem 12.32.17.
- (e) $H^\sharp$ is $H$ extended by $\mathcal{O}$. This is possible when $V(H)$ is a finite set of closed points, which is the case at every SP-datum that the run reaches.
- (f) $V_2$ by Step 2 of Construction 12.50.6, then Theorem 12.54.5 with the normalization as its only choice when no component of dimension 1 or 2 occurs, then Corollary 12.54.6 with $\mathfrak{K}$ any fixed ideal with $\mathrm{Bl}_{\mathfrak{K}} Y = V_2^+$ when $V_2^+$ is in blowup form.
- (g) $\mathcal{K} = \mathcal{K}' \mathcal{K}''$, where $\mathcal{K}'$ is $\mathfrak{J}_{G'}$ on $U_{\sigma'} \subseteq M_b$ extended by $\mathcal{O}$, and $\mathcal{K}''$ is the ideal of the reduced point $q''$ of Lemma 12.58.10 below.
- (h), (i) As in Theorems 12.50.17 and 12.50.8, with a fixed choice at each step.
- (j) The order of Definition 12.58.1.

**Lemma 12.58.10 (the witnesses).**

1. $M_a$ and $M_b$ are inputs over $Y$ in blowup form. $M_a = Y_{\Sigma_a}$ and $M_b = Y_{\Sigma_b}$, where $\Sigma_a$ and $\Sigma_b$ are the stars of $\Sigma_R$ at $w_{G'}$ and at $w_{G''}$. Each has 10 cones.
2. The only singular cone of $\Sigma_a$ is $\tau_a = \operatorname{cone}(u, e_1, e_2, w_{G'})$, of index 2, and its point $q' = x_{\tau_a}$ maps to $t'$. The only singular cone of $\Sigma_b$ is $\tau_b = \operatorname{cone}(e_2, e_3, e_4, w_{G''})$, of index 2, and its point $q'' = x_{\tau_b}$ maps to $t''$.
3. The witness of (a) at $\nu$ is good at $\nu$.
4. Neither $M_a$ nor $M_b$ is good, so the cover needs both. The valuation $\nu_v$ with $v = (4, 4, 4, 2)$ is bad on $M_a$ and good on $M_b$, and $v = (2, 4, 4, 6)$ does the reverse.

Status: proved here, given Lemmas 12.58.5 and 12.58.7 and (T1) to (T3).

Lean: none.

*Proof.* By Lemma 12.58.5 in the bases $G'$ and $G''$, $\mathrm{Bl}_{K'} R$ and $\mathrm{Bl}_{K'' \mathcal{O}_R} R$ are the stars at $w_{G'}$ and $w_{G''}$, since $R$ is regular and the ideals are $\mathcal{O}$ off $t'$ and $t''$. Each star replaces one of the 7 cones of $\Sigma_R$ by 4, which gives 10 cones. The singular cone is $\operatorname{cone}(G)$ with $g_4$ replaced by $w_G$, of index 2 with regular proper faces, so (T1) gives part 2, and (T3) gives the images of $q'$ and $q''$. The models are blowups of $Y$ along ideals cosupported over $0$, so they are inputs over $Y$ in blowup form.

For part 3, let $c_R(\nu) \ne t'$. By (T2), $M_a \to R$ is an isomorphism over $R \setminus \{t'\}$, so $c_{M_a}(\nu)$ does not lie over $t'$, it is not $q'$, and $M_a$ is regular there. If $c_R(\nu) = t'$, then $M_b \to R$ is an isomorphism near $t'$, since $t' \ne t''$, and $R$ is regular at $t'$.

For part 4, each model has a singular point over $0$, so it is not good, and $G(M) \ne \mathcal{V}_s$ by Lemma 12.50.2, part 4. Further $(4, 4, 4, 2) = u + e_1 + e_2 + w_{G'}$ lies in the interior of $\tau_a \subseteq \sigma'$, and $\sigma'$ is a regular cone of $\Sigma_b$. By (T3) the center of $\nu_v$ is $q'$ on $M_a$ and the regular point $t'$ on $M_b$. In the same way $(2, 4, 4, 6) = e_2 + e_3 + e_4 + w_{G''}$ lies in the interior of $\tau_b \subseteq \sigma''$, and $\sigma''$ is a regular cone of $\Sigma_a$. $\square$

### The run at the root

**Lemma 12.58.11 (Step 2).** Run Construction 12.50.6 at $Q'$ with $(M_0, M_1) = (M_a, M_b)$. Put $U_0 = \mathrm{Good}(M_a) = M_a \setminus \{q'\}$ and $L = K_b \mathcal{O}_{U_0}$.

1. The non-invertible locus of $L$ is $\{t''\}$, and near $t''$, $L = \mathfrak{J}_{G''}$.
2. Under the regular rule, $W_A$ is the star of $U_0^\circ = X_{\Sigma_a} \setminus \{q'\}$ at $w_{G''}$ and then at $u_{G''}$, and $F = \emptyset$. The Step 2 call has no $D$-children. $V_2 = Y_{\Sigma_2}$, where $\Sigma_2$ is the star of $\Sigma_a$ at $w_{G''}$ and then at $u_{G''}$. It has 16 cones, its only singular cone is $\tau_a$, and it refines $\Sigma_b$.
3. Under the named rule, $F = \{t''\}$, and the first child of $Q'$ is $D_{t''}$. With the decoration $j''$ given by the chart $U_{\sigma''}$ and the coordinates dual to $G''$, it is a member of $\mathcal{C}_{Q'}$.

Status: proved here, given Theorems 12.32.17 and 12.50.13, Lemmas 12.58.5 and 12.58.6, (F1) to (F3) and (T2).

Lean: none.

*Proof.* $M_a$ dominates $R$, so $\mathfrak{n} \mathcal{O}_{M_a}$ is invertible. By (T2), $M_a \to Y$ is an isomorphism off $x_\tau$, so near $t''$ the model $M_a$ is $Y$, and $K'' \mathcal{O}_{M_a} = \mathfrak{J}_{G''}$ there, while $K'' = \mathcal{O}$ elsewhere. This gives part 1. By Lemma 12.50.12, $L^\circ$ is $\mathcal{O}$ off the fibre over $0$ and restricts to $L$, so its non-invertible locus is also $\{t''\}$.

Part 2. We check parts 1 to 4 of Theorem 12.32.17 for $W_A$. Both stars are at points of the interior of $\sigma''$, so by (T2) they are isomorphisms off $t''$. By Lemma 12.58.5 the first star is $\mathrm{Bl}_{\mathfrak{J}_{G''}}$ near $t''$, so $L^\circ \mathcal{O}_{W_A}$ is invertible, and its only new singular cone is $\operatorname{cone}(e_2, e_3, e_4, w_{G''})$. By Lemmas 12.58.5, part 3, and 12.58.6 the second star blows up the ideal of that point and makes everything regular. The rest of $U_0^\circ$ is regular by (T1), since $q'$ was removed. So $W_A$ is regular and $F = \emptyset$. Both centers lie over $t''$, so by (F2) with the open set $U_0^\circ \setminus \{t''\}$, $W_A = \mathrm{Bl}_{J_A} U_0^\circ$ with $V(J_A) \subseteq \{t''\}$. Theorem 12.50.13 with $F = \emptyset$ creates no child and gives the output $W_0 = \mathrm{Bl}_H U_0$ with $H = J_A|_{U_0}$. The ideal $H$ is cosupported at the closed point $t''$, so $H_0^\sharp$ is $H$ extended by $\mathcal{O}$, and this extension is forced, because $U_0$ and $M_a \setminus \{t''\}$ cover $M_a$. Now $V_2 = \mathrm{Bl}_{H_0^\sharp K_b \mathcal{O}} M_a$. Over $U_0$ it is $\mathrm{Bl}_{K_b \mathcal{O}} W_0 = W_0$ by (F1) and (F3). Near $q'$ both factors are invertible, so $V_2 = M_a$ there. This is the fan $\Sigma_2$. Each star adds 3 cones, so $\Sigma_2$ has 16. The stars at $w_{G'}$ and at $w_{G''}$, $u_{G''}$ act inside the different cones $\sigma'$ and $\sigma''$ of $\Sigma_R$, so they commute, and $\Sigma_2$ is also the star of $\Sigma_b$ at $w_{G'}$ and at $u_{G''}$. So $\Sigma_2$ refines $\Sigma_b$.

Part 3. The set $V(L^{\circ\prime}) = \{t''\}$ has no component of dimension 2, so the model of Proposition 12.32.5 is $U_0^\circ$ itself, with bad image $B = \{t''\}$. The set $B$ has no component of dimension 1, so the proof of Theorem 12.32.15 takes $W = U_0^\circ$ and $F = B = \{t''\}$. The final blowup gives $W_A = \mathrm{Bl}_{L^\circ} U_0^\circ$, which near $t''$ is the star at $w_{G''}$, with its singular point of index 2 over $t''$. Theorem 12.50.13 gives $D_{t''} = (U_0^\circ, L^\circ, t'', W_A \times_{U_0^\circ} \operatorname{Spec} \mathcal{O}_{U_0^\circ, t''})$. The chart $U_{\sigma''} \subseteq U_0^\circ$ misses $x_\tau$, so $\mathfrak{n}^\circ = \mathcal{O}$ on it, and $j''^* L^\circ = \mathfrak{J}_E$. By (F3) the model of $D_{t''}$ is $\mathrm{Bl}_{L^\circ}$ of the local scheme at $t''$. In the order (j), $D_{t''}$ is the first child. $\square$

**Lemma 12.58.12 (the bad image and the child $E_{t'}$).** Under the regular rule:

1. $V_2^+ = V_2$ in Theorem 12.54.5.
2. In Corollary 12.54.6, the call of $\mathrm{SP}^{\rm w}$ has no $D$-children, and $V_2^{\rm bl} = V_2$.
3. $\mathrm{Bl}_{\mathcal{K}} M_b = V_2$, with $\mathcal{K}$ as in (g).
4. $F_1 = \{t'\}$.
5. With $U_1 = M_b \setminus \{q''\}$, the child $E_{t'}$ of Theorem 12.50.17 is $(U_1^\circ, \mathcal{K}^\circ, t', \mathrm{Bl}_{\mathcal{K}^\circ} U_1^\circ \times_{U_1^\circ} \operatorname{Spec} \mathcal{O}_{U_1^\circ, t'})$ with $U_1^\circ = X_{\Sigma_b} \setminus \{q''\}$. With the decoration $j'$ given by the chart $U_{\sigma'}$ and the coordinates dual to $G'$, it is a member of $\mathcal{C}_{Q'}$.

The calls of the root, in order, are the Step 2 call and the call of Corollary 12.54.6, which create no node, and then $E_{t'}$.

Status: proved here, given Theorem 12.54.5, Corollary 12.54.6, Theorem 12.50.17, Lemma 12.50.12 and Lemmas 12.58.5 and 12.58.6. The steps of Theorem 12.54.5 that use [CP19] do not occur.

Lean: none.

*Proof.* Part 1. $V_2$ is toric, so it is normal, and Step R1 of the proof of Theorem 12.54.5 changes nothing. Its singular locus is $\{q'\}$, and $q'$ maps to $t' \in U_1$, so $B_P = \{q'\}$. It has no component of dimension 2 or 1, so Steps R3 and R4 change nothing, and $V_2^+ = V_2$.

Part 2. $V_2$ is in blowup form over $Y$ by (F2), so we may take $\mathfrak{K}$ with $\mathrm{Bl}_{\mathfrak{K}} Y = V_2$. Then $\mathfrak{K} \mathcal{O}_{V_2}$ is invertible. By Lemma 12.50.12 its spreading out is invertible at the points over $0$, which lie in the good locus, and it is $\mathcal{O}$ off the fibre. So the datum has $Z = \emptyset$. Under either rule, $W_A = U^\circ$ and $F = \emptyset$, and $J_A = \mathcal{O}$, $H = H^\sharp = \mathcal{O}$. The model of Proposition 12.50.11 is $\mathrm{Bl}_{H^\sharp \mathfrak{K} \mathcal{O}} V_2 = V_2$.

Part 3. The cosupports $\{t'\}$ and $\{q''\}$ of $\mathcal{K}'$ and $\mathcal{K}''$ are disjoint, so $\mathrm{Bl}_{\mathcal{K}} M_b$ is $\mathrm{Bl}_{\mathcal{K}'}$ near $t'$ and $\mathrm{Bl}_{\mathcal{K}''}$ near $q''$. By Lemma 12.58.5 the first is the star at $w_{G'}$. By Lemmas 12.58.5, part 3, and 12.58.6 the second is the star at $u_{G''}$. So $\mathrm{Bl}_{\mathcal{K}} M_b$ has the fan $\Sigma_2$ of Lemma 12.58.11.

Part 4. The bad points of $V_2$ over $U_1$ are its singular points there, and $\operatorname{Sing}(V_2) = \{q'\}$. The point $q'$ maps to $t'$ on $R$, and $M_b \cong R$ near $t'$, so $\alpha(q') = t' \in U_1$. So $F_1 = \{t'\}$, a closed point of $M_b$.

Part 5. The ideal $\mathcal{K}''$ is $\mathcal{O}$ on $U_1$, so $\mathcal{K}|_{U_1} = \mathcal{K}'|_{U_1}$, and its spreading out is $\mathfrak{J}_{G'}$ on $U_{\sigma'}$, extended by $\mathcal{O}$. So $j'^* \mathcal{K}^\circ = \mathfrak{J}_E$ and $j'(0) = t'$. By (F3) the model of $E_{t'}$ is $\mathrm{Bl}_{\mathcal{K}^\circ}$ of the local scheme at $t'$. The order of the calls is (j): the first two calls have $F = \emptyset$ and return at once, and $W_1$ in Step 3 needs the repair of $E_{t'}$, so $E_{t'}$ is called before Step 5. $\square$

### The infinite path

For a member of $\mathcal{C}_{Q'}$ at depth $n$ of a path, its chart is a chart $U_{\sigma_n}$ of a toric variety with the torus of $\mathbb{A}^4$, and its base ring is $\mathcal{O}_n = k[\sigma_n^\vee \cap M]_{\mathfrak{m}_n}$, the local ring at the fixed point, as a subring of $K$. The decoration of $E_{t'}$ sends the standard basis to $G'$, which is the matrix
$$B = [u, e_1, e_2, e_3], \qquad B v = (v_1 + v_2, \ v_1 + v_3, \ v_1 + v_4, \ v_1).$$
The decoration of $D_{t''}$ sends it to $G''$, which is the matrix
$$C = [e_2, e_3, e_4, w], \qquad C v = (v_4, \ v_1 + v_4, \ v_2 + v_4, \ v_3 + 2 v_4).$$

**Theorem 12.58.13 (an infinite regress).** Let $S_{\rm 2pt}$ have either Theorem A rule. Then $S_{\rm 2pt}$ is total on $\mathcal{C}_{Q'}$, the class $\mathcal{C}_{Q'}$ is closed under the descendants that it calls, and the call tree $T_{S_{\rm 2pt}}(Q')$ is an infinite path $Q' = N_0, N_1, N_2, \dots$. Every node creates exactly one child, and no node returns.

1. Under the regular rule, $N_{n+1}$ is the child $E_{t'}$ of $N_n$, and $\sigma_n = B^n(\sigma_0)$.
2. Under the named rule, $N_{n+1}$ is the child $D_{t''}$ of $N_n$, and $\sigma_n = C^n(\sigma_0)$.

Status: proved here, given Theorems 12.50.13, 12.50.17 and 12.54.5 and Corollary 12.54.6, with the lattice facts proved in Lemmas 12.58.5 to 12.58.12. The fans were also computed by machine, independently by the note and by the referee.

Lean: none.

*Proof.* At $Q'$, Lemmas 12.58.11 and 12.58.12 show that the first child is $E_{t'}$ under the regular rule and $D_{t''}$ under the named rule, that no earlier call creates a node, and that this child is a member of $\mathcal{C}_{Q'}$. Every choice that the run needs before this child is defined. At a member $(X, I, s, Y; j)$ of $\mathcal{C}_{Q'}$ the supply is the transport along $j$, so the same holds there, and the child is the transport of the child of $Q'$, decorated by the composite of the two charts. So by induction each $N_n$ is a member of $\mathcal{C}_{Q'}$ whose first child $N_{n+1}$ is created, and this child is again a member. The chart of $N_1$ in the coordinates of $Q'$ is $U_{B(\sigma_0)}$ or $U_{C(\sigma_0)}$, since the columns of $B$ and $C$ generate $\sigma'$ and $\sigma''$. Transport by the linear map of the decoration gives $\sigma_{n+1} = B \sigma_n$ or $C \sigma_n$.

The path is infinite, so the subtree of each $N_{n+1}$ is infinite, and $N_{n+1}$ never returns. By Definition 12.58.1 no later sibling of $N_{n+1}$ is created. So the tree is exactly the path. No node on it is stuck, and the only nodes ever created are members of $\mathcal{C}_{Q'}$. So the supply is total on $\mathcal{C}_{Q'}$ and the class is closed under the descendants called. $\square$

So the base rings form the strict chain $\mathcal{O}_0 \subsetneq \mathcal{O}_1 \subsetneq \dots$ of Remark 12.50.20, part 1, and the tree is infinite because this chain is.

**Lemma 12.58.14 (the matrix $B$).**

1. $B \in \mathrm{GL}_4(\mathbb{Z})$, with $\det B = -1$ and characteristic polynomial $p(x) = x^4 - x^3 - x^2 - x - 1$, which is irreducible over $\mathbb{Q}$.
2. $p$ has one positive root $l$, with $1.927 < l < 1.928$ and $l > \frac{1 + \sqrt 5}{2}$. Every other root has modulus less than $l$, and the roots are simple.
3. The vector $\rho = (1, \ l - 1, \ l^2 - l - 1, \ l^{-1})$ has positive coordinates and $B \rho = l \rho$. Its coordinates are linearly independent over $\mathbb{Q}$. The vector $y = (l^3, l^2, l, 1)$ has $y^T B = l y^T$.
4. $l^{-n} B^n$ converges to $\rho y^T / (y^T \rho)$.
5. Put $\sigma_n = B^n(\sigma_0)$. Then $\rho$ lies in the interior of every $\sigma_n$, and $\bigcup_n (\sigma_n^\vee \cap M \setminus \{0\}) = \{ m \in M : \langle m, \rho \rangle > 0 \}$.

Status: proved here. The bounds on $l$, and the facts that $p$ has discriminant $-563$ and that $B^4$ is the first power of $B$ with positive entries, were also computed.

Lean: none.

*Proof.* Part 1. $B e_4 = e_3$, $B e_3 = e_2$, $B e_2 = e_1$ and $B e_1 = u = e_1 + e_2 + e_3 + e_4$. So $e_4$ is a cyclic vector, and $B^4 e_4 = B^3 e_4 + B^2 e_4 + B e_4 + e_4$, which gives $p$. Then $\det B = p(0) = -1$. Modulo 2, $p$ is $x^4 + x^3 + x^2 + x + 1$. It has no root in $\mathbb{F}_2$, and the only irreducible quadratic over $\mathbb{F}_2$ is $x^2 + x + 1$, whose square $x^4 + x^2 + 1$ is different. So $p$ is irreducible modulo 2, and since it is monic, it is irreducible over $\mathbb{Q}$ by Gauss's lemma.

Part 2. The coefficients of $p$ change sign once, so $p$ has one positive root by the rule of signs of Descartes, and $p(1.927) < 0 < p(1.928)$. For $\varphi = \frac{1 + \sqrt 5}{2}$ we have $\varphi^2 = \varphi + 1$, $\varphi^3 = 2\varphi + 1$ and $\varphi^4 = 3 \varphi + 2$, so $p(\varphi) = -\varphi - 1 < 0$ and $l > \varphi$. A root $\lambda$ satisfies $1 = z + z^2 + z^3 + z^4$ with $z = \lambda^{-1}$, and $z_0 = l^{-1}$ is the positive solution. If $|z| \le z_0$, then $1 \le \sum |z|^i \le \sum z_0^i = 1$, so equality holds throughout, all $z^i$ are positive reals, and $z = z_0$. So every other root has $|\lambda| < l$. The roots are simple because $p$ is irreducible over a field of characteristic 0.

Part 3. Positivity: $l > 1$, $l^2 - l - 1 > 0$ because $l > \varphi$, and $l^{-1} > 0$. The identity $l^4 = l^3 + l^2 + l + 1$ gives $l^{-1} = l^3 - l^2 - l - 1$. Now $B \rho = (l, \ l^2 - l, \ l^3 - l^2 - l, \ 1)$, and the last entry is $l \cdot l^{-1}$, so $B \rho = l \rho$. In the basis $1, l, l^2, l^3$ the coordinates of $\rho$ have the rows $(1, 0, 0, 0)$, $(-1, 1, 0, 0)$, $(-1, -1, 1, 0)$ and $(-1, -1, -1, 1)$, a matrix of determinant 1. Since $p$ is irreducible of degree 4, $1, l, l^2, l^3$ are linearly independent over $\mathbb{Q}$, and so are the coordinates of $\rho$. For $y$, the first entry of $y^T B$ is $y \cdot u = l^3 + l^2 + l + 1 = l^4$, and the others are $y_1, y_2, y_3 = l^3, l^2, l$.

Part 4. The roots are distinct, so $B$ is diagonalizable over $\mathbb{C}$, and by part 2 the other eigenvalues have modulus less than $l$. So $l^{-n} B^n$ converges to the projection onto $\mathbb{R} \rho$ along the kernel of $y^T$.

Part 5. $B^{-n} \rho = l^{-n} \rho$ has positive coordinates, so $\rho = B^n(l^{-n} \rho)$ lies in the interior of $\sigma_n$. If $m \in \sigma_n^\vee \cap M$ is nonzero, then $\langle m, \rho \rangle > 0$, because $\rho$ is interior. Conversely let $\langle m, \rho \rangle > 0$. The generators of $\sigma_n$ are $B^n e_i$, and by part 4, $l^{-n} \langle m, B^n e_i \rangle \to \langle m, \rho \rangle y_i / (y^T \rho) > 0$, since $y$ has positive coordinates. So $m \in \sigma_n^\vee$ for large $n$. $\square$

**Theorem 12.58.15 (the limit valuation).** Under the regular rule, let $\nu$ be a valuation of $K/k$ that dominates the base ring $\mathcal{O}_n$ of every node $N_n$. Then $\nu$ is equivalent to $\nu_\rho$, the monomial valuation with $\nu_\rho(\sum c_m x^m) = \min \{ \langle m, \rho \rangle : c_m \ne 0 \}$. Conversely, $\nu_\rho$ dominates every $\mathcal{O}_n$. It is an Abhyankar valuation of rank 1, rational rank 4 and residue field $k$, so it is a closed point of $\mathcal{V}_s$. Its center on $R$ is $t'$, so $R$ is good at $\nu_\rho$, and $\mathrm{LU}^{\rm rel}_{\rm bl}(\nu_\rho, Y)$ holds with the witness $M_b$.

Status: proved here, given Lemma 12.58.14. If $k$ is algebraically closed, Corollary 12.38.17 also gives $\mathrm{LU}^{\rm rel}(\nu_\rho, Y')$ in blowup form for every input $Y'$; over other fields that corollary needs (C).

Lean: none.

*Proof.* Put $\varphi(m) = \nu(x^m)$ for $m \in M$. It is a homomorphism to the value group. The maximal ideal of $\mathcal{O}_n$ is generated by the monomials $x^m$ with $m \in \sigma_n^\vee \cap M$ nonzero, because $\sigma_n$ has dimension 4. So $\nu$ dominates $\mathcal{O}_n$ if and only if $\varphi \ge 0$ on $\sigma_n^\vee \cap M$ and $\varphi > 0$ on its nonzero elements. By Lemma 12.58.14, part 5, $\varphi(m) > 0$ whenever $\langle m, \rho \rangle > 0$. Since $\langle \cdot, \rho \rangle$ is injective on $M$, by Lemma 12.58.14, part 3, $\varphi(m) > \varphi(m')$ if and only if $\langle m, \rho \rangle > \langle m', \rho \rangle$. So the monomials of a nonzero $f \in k[M]$ have distinct values, $\nu$ is trivial on $k$, and $\nu(f) = \varphi(m_f)$, where $m_f$ is the exponent of $f$ with the least value of $\langle \cdot, \rho \rangle$. Hence for $f, g \in k[M]$, $\nu(f) \ge \nu(g)$ if and only if $\nu_\rho(f) \ge \nu_\rho(g)$. Every element of $K$ is a quotient $f/g$, so $\mathcal{O}_\nu = \mathcal{O}_{\nu_\rho}$.

Conversely, $\langle m, \rho \rangle > 0$ on the nonzero elements of $\sigma_n^\vee \cap M$, so $\nu_\rho$ dominates $\mathcal{O}_n$. Its value group is $\mathbb{Z} + \mathbb{Z} l + \mathbb{Z} l^2 + \mathbb{Z} l^3 \subseteq \mathbb{R}$, of rank 1 and rational rank 4. If $\nu_\rho(f/g) = 0$, then $m_f = m_g$, say with coefficients $c$ and $d$, and $\nu_\rho(f/g - c/d) = \nu_\rho(d f - c g) - \nu_\rho(d g) > 0$, so the residue of $f/g$ is $c/d \in k$. So the residue field is $k$, and rational rank plus residue transcendence degree is $4 = \operatorname{trdeg}_k K$. A valuation with residue field $k$ has no proper specialization in $\mathcal{V}_s$, so it is a closed point. Since $\rho$ lies in the interior of $\sigma' = \sigma_1$, the center of $\nu_\rho$ on $R$ is $t'$ by (T3). $\square$

This makes Remark 12.50.20, part 2, concrete. The union of the base rings is dominated by one valuation, local uniformization holds there with the witness $M_b$, and the branch does not stop.

**Remark 12.58.16 (the $D$-path).** Under the named rule the same argument applies to $C$. Here $e_1$ is a cyclic vector, and $C^4 e_1 = C e_4 = w$ gives the characteristic polynomial $q(x) = x^4 - 2x^3 - x^2 - x - 1$, with $\det C = -1$. It is irreducible, since modulo 3 it is $x^4 + x^3 + 2x^2 + 2x + 2$, which has no root and no quadratic factor (Exercise 4). It has one positive root $\mu$ with $2.592 < \mu < 2.593$, and every other root has smaller modulus, by the argument of Lemma 12.58.14 with $1 = 2z + z^2 + z^3 + z^4$. The vector $\rho_C = (1, \ 1 + \mu^{-1}, \ 1 + \mu^{-1} + \mu^{-2}, \ \mu)$ is a positive eigenvector, and $(1, \mu, \mu^2, \mu^3)$ is a positive left eigenvector. Multiplied by $\mu^2$, the coordinates of $\rho_C$ are $\mu^2$, $\mu^2 + \mu$, $\mu^2 + \mu + 1$ and $\mu^3$, a unimodular change from $1, \mu, \mu^2, \mu^3$, so they are linearly independent over $\mathbb{Q}$. So the $D$-path also has a unique dominating valuation, the Abhyankar monomial valuation $\nu_{\rho_C}$. The computed discriminant of $q$ is $-1423$, and $C^4$ is the first power with positive entries.

### Consequences

**Lemma 12.58.17 (characteristic 0).** If $k$ has characteristic 0, then $\mathrm{SP}^{\rm w}(K)$, $\mathrm{PS}^{\rm bl}(K)$ and $\mathrm{AG}(K)$ hold, so in particular $\mathrm{N2}^{\rm bl}(K)$ holds.

Status: proved here, given Volume 2, Theorem 1.1.3, Remark 12.32.21 and Theorem 12.56.3.

Lean: none.

*Proof.* We prove $\mathrm{RelRes}_{4, \rm closed}(K)$, form (c) of Theorem 12.56.3. Let $X$, $s$ and $f \colon Y \to X_s$ be as in Definition 12.36.2. Spread $Y$ out to a projective birational $Y^\circ \to X^\circ$ over an open neighbourhood $X^\circ$ of $s$, as in Remark 12.32.21, part 3. Then $Y^\circ$ is an integral quasi-projective variety. Volume 2, Theorem 1.1.3 [Hir64] gives a projective birational $Y'^\circ \to Y^\circ$ with $Y'^\circ$ smooth, so regular, which is an isomorphism over $\operatorname{Reg}(Y^\circ)$. Put $Y' = Y'^\circ \times_{X^\circ} X_s$. It is regular, projective and birational over $Y$, and it is an isomorphism over $Y^*$, because the local rings of $Y$ at the points of $Y^*$ are local rings of $Y^\circ$ and are regular. Theorem 12.56.3 gives form (e). $\square$

**Corollary 12.58.18 (the fixed-supply form fails for $S_{\rm 2pt}$).** Let $K = k(x_1, \dots, x_4)$.

1. Every member of $\mathcal{C}_{Q'}$ has a repair in blowup form.
2. $S_{\rm 2pt}$ is total on $\mathcal{C}_{Q'}$, the class is closed under the descendants called, and $\mathrm{N3c}^{\rm fix}(K, S_{\rm 2pt}, \mathcal{C}_{Q'})$ of Definition 12.58.24 is false. So the fixed-supply form fails for $S_{\rm 2pt}$, while every input of its class has a repair.
3. Fix one decoration for each input that has one. Every supply on a class that contains the underlying inputs of $\mathcal{C}_{Q'}$, and that agrees there with $S_{\rm 2pt}$ transported along the fixed decorations, has an infinite call tree at $Q'$.
4. Assume Theorem 12.54.5 for the other choices. A total supply on $\mathcal{C}$ as in part 3 exists if and only if $\mathrm{N2}^{\rm bl}(K)$ holds. So if $\mathrm{N2}^{\rm bl}(K)$ holds, for example if $k$ has characteristic 0, then the statement that every total supply $S$ on $\mathcal{C}$ satisfies $\mathrm{N3c}^{\rm fix}(K, S, \mathcal{C})$ is false.

Status: proved here, given Theorem 12.58.13, Lemma 12.58.17 and, in part 4, Theorem 12.54.5, Lemmas 12.50.2 and 12.54.4.

Lean: none.

*Proof.* Part 1: transport the repair $R$ of Lemma 12.58.7 along the decoration. Part 2 is Theorem 12.58.13. Part 3: at every input on the path, the supply is the transport of $S_{\rm 2pt}$ by some decoration, so the proof of Theorem 12.58.13 applies node by node, and every node creates a child of type $Q'$ that never returns.

Part 4. If a total supply on $\mathcal{C}$ exists, its witnesses give $\mathrm{LU}^{\rm rel}_{\rm bl}(\nu, Y)$ at every closed point $\nu$ of $\mathcal{V}_s$ of every input that is not good, and at good inputs $Y$ itself is a witness. A closed valuation $v$ of $K/k$ has a residue field algebraic over $k$, so it has no proper specialization, and it is a closed point of $\mathcal{V}_s$ for every input centered at its center. This gives $\mathrm{PS}^{\rm bl}(K) = \mathrm{N2}^{\rm bl}(K)$. Conversely, assume $\mathrm{N2}^{\rm bl}(K)$. At an input outside the fixed decorations, a closed point $\nu$ of $\mathcal{V}_s$ is a closed valuation with the regular closed center $(X, s)$ by Lemma 12.54.4, so $\mathrm{PS}^{\rm bl}(K)$ gives a witness. Every point of $\mathcal{V}_s$ specializes to a closed point (Lemma 12.50.2, part 3), and each $G(M)$ is open, so it is closed under generization. So the sets $G(w(\nu))$ cover $\mathcal{V}_s$, and by quasi-compactness a finite subcover exists. The other choices exist by Theorems 12.32.17, 12.54.5 and 12.35.2, Lemma 12.50.1 and Theorem 12.50.17. By part 3 this total supply has an infinite tree at $Q'$. The last claim follows with Lemma 12.58.17. $\square$

So in characteristic 0, where $P(K)$ holds, some total supply still has an infinite tree. Part 4 is the only sense in which the universal form is false: without $\mathrm{N2}^{\rm bl}(K)$ no total supply on $\mathcal{C}$ is known, and the universal statement could be empty.

**Proposition 12.58.19 (an infinite $E$-tree).** Let $K = k(x_1, \dots, x_4)$.

1. Assume $\mathrm{SP}^{\rm w}(K)$ and $\mathrm{PS}^{\rm bl}(K)$. Then some strategy $\sigma^E$ of Proposition 12.54.13, read as in Proposition 12.56.9 as a fixed choice that the existential statements allow, has an infinite tree at $Q'$.
2. If $k$ has characteristic 0, the conclusion of part 1 holds with no hypothesis.
3. Over every field, the partial strategy given by $S_{\rm 2pt}$ with the regular rule on $\mathcal{C}_{Q'}$ has an infinite $E$-tree at $Q'$.

Status: proved here, given Proposition 12.54.13, Proposition 12.56.9, Theorem 12.58.13 and Lemma 12.58.17.

Lean: none.

*Proof.* Part 1. Choose $\sigma^E$ to agree with $S_{\rm 2pt}$ with the regular rule at the members of $\mathcal{C}_{Q'}$, with fixed decorations as in Corollary 12.58.18, part 3. These choices are allowed. The witnesses are witnesses of $\mathrm{LU}^{\rm rel}_{\rm bl}$ (Lemma 12.58.10). The output $W_0$ of Step 2 satisfies parts 1 to 4 of Theorem 12.32.17 and is a valid output of $\mathrm{SP}^{\rm w}$ (Lemma 12.58.11). $V_2$ is chosen by Step 2, Theorem 12.54.5 and Corollary 12.54.6 (Lemma 12.58.12). In $\sigma^E$ the descendants of a node are its inputs $E_t$, and at $Q'$ this is the single input $E_{t'}$, again of type $Q'$. So the tree contains the path of Theorem 12.58.13, part 1. Part 2 follows from part 1 and Lemma 12.58.17. Part 3 is Theorem 12.58.13. $\square$

This was left out of Section 12.56 as a conjectural statement (Status of Section 12.56, item (8)).

**Proposition 12.58.20 (tame witnesses).** In $S_{\rm 2pt}$:

1. $M_a$ and $M_b$ each have exactly one bad point, $q'$ and $q''$. The charts $U_{\tau_a}$ and $U_{\tau_b}$ are isomorphic to the chart $U_\tau$ of the bad point of $Y$: each is the spectrum of the second Veronese subring of a polynomial ring in four variables.
2. $M_a \to Y$ is an isomorphism over $\mathrm{Good}(Y)$, and $q'$ lies over the bad point $x_\tau$ of $Y$.
3. $M_b \to Y$ is not an isomorphism over $\mathrm{Good}(Y)$: $q''$ lies over the good point $t''$ of $Y$.
4. The bad point of $V_2$ over $U_1$ is $q'$, a point of $V_2$ over $\mathrm{Bad}(M_0) = \{q'\}$, as Lemma 12.56.18 says.

So the converse of the heuristic of Remark 12.56.19 fails: a bound on the number and on the type of the bad points of the witnesses does not give finite trees. The example does not rule out the condition that every witness is an isomorphism over $\mathrm{Good}(Y)$.

Status: proved here, given Lemmas 12.58.5 to 12.58.12.

Lean: none.

*Proof.* Part 1 is Lemma 12.58.10, part 2, with Lemma 12.58.5, part 3, and Lemma 12.58.6, part 1, which apply to $\tau$, $\tau_a$ and $\tau_b$ in the bases $E$, $G'$ and $G''$. Part 2: $M_a$ is the star of $\Sigma_Y$ at $u$ and then at $w_{G'}$, both in the interior of $\tau$, so by (T2) it is an isomorphism over $Y \setminus \{x_\tau\} = \mathrm{Good}(Y)$. Part 3: $M_b \to R$ changes the regular chart $U_{\sigma''}$ at $t''$, and $R \to Y$ is an isomorphism there. Part 4 is Lemma 12.58.12, part 4, with $V_2 = M_a$ near $q'$. $\square$

### Other supplies, truncations and heuristics

**Remark 12.58.21 (the same root under other supplies).** The tree depends on the supply, not on the input.

1. The supply with the single witness $R$ has $r = 1$ at $Q'$, so its tree is one node. This is the free supply of Theorem 12.56.7, part 2.
2. The construction in the proof of Proposition 12.56.4 also gives height 0. On $\mathrm{Bl}_0 \mathbb{A}^4$, in the chart with $b = a b'$, $c = a c'$ and $d = a d'$, we get $\mathfrak{J}_E \mathcal{O} = a (a, d')$, and in the chart of $d$ the ideal is $(d)$. So the non-invertible locus is the plane $S = \{d = 0\}$ in the exceptional divisor $\mathbb{P}^3$, which is regular. Then $\mathrm{Bl}_S \mathrm{Bl}_0 \mathbb{A}^4$ is regular, $\mathfrak{J}_E$ is invertible on it, and it is an isomorphism off $0$. So it is a repair in blowup form by (F2), and as a single witness it gives $r = 1$.

**Remark 12.58.22 (named supplies and truncations).**

1. $S_{\rm 2pt}$ builds $M_a$ and $M_b$ through $R$, which is a repair of $Q'$. It can also be written without $R$: $M_a$ is the star of $\Sigma_Y$ at $u$ and then at $w_{G'}$, and $M_b$ is the star at $u$ and then at $w_{G''}$. So whether $S_{\rm 2pt}$ is named in the sense of Definition 12.56.11, part 2, depends on how one reads its informal clause. Theorem 12.58.13 shows that a supply given by explicit toric rules, which never consults a repair or $P(K)$, can have an infinite tree. So the word "named" cannot be a restriction on the syntax of the data.
2. Along the path of Theorem 12.58.13 the decoration of $N_n$ is the toric chart of the matrix $B^n$: the coordinates $x_1, \dots, x_4$ of the root are monomials in the coordinates of the decoration, with exponents given by $B^n$. So a supply on decorated inputs can read the depth $n$ of a node on the path from its decoration. Let $S^{(n)}$ agree with $S_{\rm 2pt}$ at depth less than $n$, and use the single transported witness $R$ at depth $n$. Then its $E$-descendants, as in Proposition 12.54.13, form a path with $n + 1$ nodes, of height $n$. So the smaller first step of Problem 12.54.15, part 2, an $E$-tree of height at least 2 that is shown to be finite, is trivial for a free supply. $S^{(n)}$ takes a repair as a witness at depth $n$, so it is not named, and it does not meet Problem 12.56.23, part 3.

Status: part 1 is proved here; part 2 is proved here, with decorated inputs.

**Remark 12.58.23 (heuristics).** We record three heuristics with no claim attached.

1. *Other dimensions.* The referee checked by machine that the lattice facts of the example hold in dimensions 2, 3 and 5: the two witnesses and $V_2$ have one singular cone of index 2 each, $F_1$ is the fixed point of $\sigma'$, and the child fan equals the fan of $Y$. But inputs, Theorem 12.32.17, Theorem 12.54.5 and Theorem 12.50.19 are stated for dimension 4, so this is an analogy and not a statement about the regress.
2. *Adversarial Theorem A rules.* Theorem 12.32.17 controls only the regular locus and the isomorphism locus of its output. A rule that blows up a regular output further, at a point over $V(L')$ and along a non-reduced ideal, could create a new singular point and so a $D$-child of the same kind. This is not worked out. Theorem 12.58.13 shows that naming the construction in the proof of Theorem 12.32.17 does not exclude infinite trees in any case.
3. *Witnesses of Theorem 12.38.16.* The witness of Theorem 12.38.16 is good at its valuation and is not controlled away from its center. For a monomial valuation with weights linearly independent over $\mathbb{Q}$ and close to $\rho$, one may expect witnesses with singular points at nearby fixed points, as for $M_a$ and $M_b$. Then a supply built from Theorem 12.38.16 could follow the path of Theorem 12.58.13. This was not computed, because Theorem 12.38.16 leaves its choices free.

### The fixed-supply node

**Definition 12.58.24 (the fixed-supply node).** Let $S$ be a supply on a class $\mathcal{C}'$ of inputs with function field $K$, concrete or decorated, such that $\mathcal{C}'$ is closed under the descendants that $S$ calls. Trees are call trees in the sense of Definition 12.58.1.

1. $\mathrm{N3c}^{\rm fix}(K, S, \mathcal{C}')$ is the statement: $S$ is total on $\mathcal{C}'$, and every call tree $T_S(\mathbf{Y})$ with $\mathbf{Y} \in \mathcal{C}'$ is finite.
2. $\mathrm{N2}^S(\mathcal{C}')$ is the statement that $S$ is total on $\mathcal{C}'$.
3. $\mathrm{Term}(S, \mathcal{C}')$ is the statement that every call tree $T_S(\mathbf{Y})$ with $\mathbf{Y} \in \mathcal{C}'$ has finitely many nodes.

For the proof tree we ask for $S$ built from named constructions, for example witnesses from Theorem 12.38.16, Theorem 14.42.4 and Sections 12.47 and 12.53, with the Theorem A rule either the construction in the proof of Theorem 12.32.17 or a fixed output, and with every choice of Definition 12.58.1 fixed. For $\mathcal{C}' = \mathcal{C}$ we write $\mathrm{N2}^S(K)$ and $\mathrm{Term}(S)$.

Status: definition. The word "named" stays informal (Remark 12.58.22, part 1).

Lean: none.

**Proposition 12.58.25 (the node is sufficient and is not a restatement).**

1. $\mathrm{N3c}^{\rm fix}(K, S, \mathcal{C}')$ implies that every member of $\mathcal{C}'$ has a repair in blowup form. For $\mathcal{C}' = \mathcal{C}$ it implies $P(K)$.
2. It is not implied by repairs on $\mathcal{C}'$ uniformly in $S$: on $\mathcal{C}_{Q'}$ every input has a repair, and $\mathrm{N3c}^{\rm fix}(K, S_{\rm 2pt}, \mathcal{C}_{Q'})$ is false.
3. $\mathrm{N3c}^{\rm fix}(K, S, \mathcal{C}')$ holds if and only if $\mathrm{N2}^S(\mathcal{C}')$ and $\mathrm{Term}(S, \mathcal{C}')$ hold.
4. $\mathrm{N2}^S(K)$ implies $\mathrm{N2}^{\rm bl}(K)$.

So $\mathrm{N2}^S(K)$ is an instance of node N2 with the witnesses of $S$, and only $\mathrm{Term}(S)$ is new content.

Status: proved here, given Proposition 12.58.4, Corollary 12.58.18 and Theorem 12.56.3.

Lean: none.

*Proof.* Part 1 is Proposition 12.58.4, and for $\mathcal{C}' = \mathcal{C}$ the definition of $P(K)$. Part 2 is Corollary 12.58.18, parts 1 and 2. Part 3: when $S$ is total, no node is stuck, so a call tree is finite exactly when it has finitely many nodes. Part 4 is the first half of the proof of Corollary 12.58.18, part 4. $\square$

### What remains

**Problem 12.58.26 (termination for a named supply).** Let $k$ be a field of characteristic $p > 0$, and let $K/k$ be a function field of transcendence degree 4.

1. *A witness condition on toric inputs.* Find a property (W) of toric witnesses such that every supply on the toric inputs of Proposition 12.38.26 whose witnesses have (W) has finite call trees. Proposition 12.58.20 rules out a bound on the number or the type of the bad points. Candidates are: every witness is an isomorphism over $\mathrm{Good}(Y)$; no witness has a singular cone inside a cone that another witness of the cover keeps regular; a fan invariant, such as the multiset of the indices of the singular cones, drops along every pair.
2. *Witnesses near $\rho$.* Compute the witnesses of Theorem 12.38.16, with explicit choices, for monomial valuations with weights linearly independent over $\mathbb{Q}$ and close to $\rho$, and decide whether a supply built from them follows the path of Theorem 12.58.13.
3. *Termination.* Prove $\mathrm{Term}(S)$ for a named supply $S$ built from Sections 12.38 and 12.47, first on the toric inputs of Proposition 12.38.26.

Status: open.

Lean: none.

Section 12.64 takes up this problem. A call tree of a supply has finitely many nodes exactly when the supply respects a finite set of exceptional valuations of $K$ fixed at the root (Theorem 12.64.11), and a property of nodes that is invariant under lattice isomorphisms and forces finite trees must fail at $Q'$ for $S_{\rm 2pt}$ (Proposition 12.64.15). For part 2, the witnesses of Theorem 12.38.16 with explicit toric choices do not follow the path of Theorem 12.58.13 at depth 1 (Example 12.64.23).

### Exercises

1. Check that $w_{G'} = (2, 2, 3, 1)$, $u_{G'} = (2, 2, 2, 1)$, $w_{G''} = (2, 3, 3, 5)$ and $u_{G''} = (1, 2, 2, 3)$. Hint: $w_G = u_G + g_4$, and $u = (1, 1, 1, 1)$, $w = (1, 1, 1, 2)$.
2. Show that the four new cones of $\Sigma_R$ are regular by computing $\det(u, e_1, e_2, w)$. Hint: the rows of $e_1$ and $e_2$ reduce it to the $2 \times 2$ determinant of $(1, 1)$ and $(1, 2)$.
3. In Remark 12.58.21, part 2, write $\mathfrak{J}_E \mathcal{O}$ in the chart of $b$ of $\mathrm{Bl}_0 \mathbb{A}^4$. Hint: put $a = b a'$, $c = b c'$ and $d = b d'$; then $(a, b, c)^2 = (b^2)$ and the ideal is $b (b, d')$.
4. Show that $x^4 + x^3 + 2x^2 + 2x + 2$ is irreducible over $\mathbb{F}_3$. Hint: its values at $0, 1, 2$ are $2$. For a factorization $(x^2 + \alpha x + \beta)(x^2 + \gamma x + \delta)$ we need $\beta \delta = 2$, so $\beta + \delta = 0$; then $\alpha + \gamma = 1$ and $\alpha \gamma = 2$, so $\alpha$ is a root of $t^2 - t + 2$, whose discriminant $-7 \equiv 2$ is not a square modulo 3.
5. Show that $\nu_\rho$ has center $x_\tau$ on $Y$. Hint: $\rho$ lies in the interior of $\sigma' \subseteq \tau$; use (T3).
6. Show that $M_a$ is good at every valuation whose center on $Y$ is not $x_\tau$, while $M_b$ is not good at $\nu_v$ for $v = (2, 4, 4, 6)$, whose center on $Y$ is the good point $t''$. Hint: Proposition 12.58.20, parts 2 and 3.
7. Let $S$ be a supply on $\mathcal{C}'$ such that every node of every call tree has $r = 1$ or is good. Show that $\mathrm{N3c}^{\rm fix}(K, S, \mathcal{C}')$ holds. Hint: every tree is one node.

### What this section does not prove

- It does not prove $P(K)$, $\mathrm{N2}^{\rm bl}(K)$ or $\mathrm{Term}(S)$ for any named supply $S$, in characteristic $p > 0$.
- It does not prove that the statement "every total supply has finite trees" is false in characteristic $p$; that needs $\mathrm{N2}^{\rm bl}(K)$.
- It does not find a witness condition (W), and it does not decide whether a supply built from Theorem 12.38.16 follows the path of Theorem 12.58.13.
- It does not prove the heuristics of Remark 12.58.23.
- It makes no claim on the computability of a supply.
- It does not treat tower supplies, in which all witnesses come from one sequence of modifications.
- Theorem 12.58.13 does not use clause 2 of [CP19, Theorem 1.1]. Corollary 12.58.18, part 4, and Proposition 12.58.19, part 1, use Theorem 12.54.5 at other inputs, so they rest on it.
- Nothing in this section is in Lean.

### Status

- Definition 12.58.1: definition.
- Remark 12.58.2: proved here; it changes the reading of Definition 12.56.11, part 2.
- Lemma 12.58.3: proved here.
- Proposition 12.58.4: proved here, given Theorem 12.50.19.
- Lemmas 12.58.5 and 12.58.6: proved here, given standard toric facts.
- Lemma 12.58.7: proved here.
- Definition 12.58.8 and Construction 12.58.9: definitions.
- Lemmas 12.58.10 to 12.58.12: proved here, given Theorems 12.32.17, 12.50.13, 12.50.17 and 12.54.5 and Corollary 12.54.6.
- Theorem 12.58.13: proved here, given the same results; the fans were also computed by machine.
- Lemma 12.58.14: proved here; the discriminant and the first positive power were computed.
- Theorem 12.58.15: proved here. The use of Corollary 12.38.17 needs $k$ algebraically closed or (C).
- Remark 12.58.16: proved here, with the same computations.
- Lemma 12.58.17: proved here, given Volume 2, Theorem 1.1.3, and Theorem 12.56.3.
- Corollary 12.58.18: proved here; part 4 is given Theorem 12.54.5.
- Proposition 12.58.19: proved here; part 1 under $\mathrm{SP}^{\rm w}(K)$ and $\mathrm{PS}^{\rm bl}(K)$.
- Proposition 12.58.20: proved here.
- Remark 12.58.21: proved here.
- Remark 12.58.22: proved here, with decorated inputs in part 2.
- Remark 12.58.23: heuristics.
- Definition 12.58.24: definition, with one informal word.
- Proposition 12.58.25: proved here.
- Problem 12.58.26: open.
- The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts. While we wrote this section we made these corrections to the note. (1) Call trees: a node at which a choice is undefined is stuck, a child with an infinite subtree never returns, and no later sibling is created. (2) The note claimed that the universal form of the fixed-supply node is false. Only $\mathrm{N3c}^{\rm fix}(K, S_{\rm 2pt}, \mathcal{C}_{Q'})$ is false; the universal form is false if $\mathrm{N2}^{\rm bl}(K)$ holds, for example in characteristic 0 (Corollary 12.58.18). (3) A theorem of the note that no uniform proof exists reduces to the statement that the fixed-supply form fails for $S_{\rm 2pt}$, and only that is kept. (4) The claim that the minimal supply is computable by unbounded search is dropped. (5) The class $\mathcal{C}_{Q'}$ of decorated inputs replaces a toric class of the note that confused $X$ with its local scheme. (6) The ideal $\mathcal{K}''$ is cosupported at the singular point $q''$ of $M_b$, not at $t''$, which is not a point of $M_b$. (7) Under the construction in the proof of Theorem 12.32.17 the first child is $D_{t''}$, governed by $C$; the note's sentence that the only child is $E_{t'}$ holds only for the regular rule. (8) The referee report says that both witnesses are isomorphisms over $\mathrm{Good}(Y)$. This is true for $M_a$ only: the bad point $q''$ of $M_b$ lies over the good point $t''$ of $Y$ (Proposition 12.58.20). (9) Corollary 12.38.17 needs $k$ algebraically closed or (C). (10) The proof that the limit valuation is $\nu_\rho$ works for valuations of any rank. (11) The claim about other dimensions, the second mechanism through adversarial Theorem A rules, and the expectation about the witnesses of Theorem 12.38.16 are heuristics (Remark 12.58.23). (12) The note's proposition on tower supplies is left out, and its claim that the fixed-supply form does not imply the canonical form is replaced by: no implication is known.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The example is a weighted blowup of $\mathbb{A}^4$ with one point of type $\mathbb{A}^4 / \pm 1$. Each witness of $S_{\rm 2pt}$ repeats the weighted blowup at one regular point, and the patching of the two witnesses hands the same problem to a child in new coordinates. The coordinates change by the matrix $B$, and the branch converges to the irrational ray of its Perron-Frobenius eigenvector. This is the toric form of Example 12.19.15 and Remark 12.50.20: local uniformization holds at the limit valuation, but patching is global, and the regress does not stop.

- [Stacks] The Stacks Project Authors, The Stacks Project. Used: Tag 080L (admissible blowups compose, (F2)) in Construction 12.58.9 and Lemmas 12.58.11 and 12.58.12, and Tag 0805 (blowup and flat base change, (F3)) in Lemmas 12.58.7, 12.58.11 and 12.58.12.
- [Har] R. Hartshorne, Algebraic Geometry, Graduate Texts in Mathematics 52, Springer, 1977. Used: Chapter II, Propositions 7.13 and 7.14 (blowups are projective, and the universal property) throughout.
- [CLS] D. A. Cox, J. B. Little and H. K. Schenck, Toric Varieties, Graduate Studies in Mathematics 124, American Mathematical Society (2011). Used: Theorems 3.1.19 and 3.2.6 (smooth cones and the orbit-cone correspondence) for (T1), Lemma 3.3.21 (orbits under toric morphisms) for (T3), and Section 11.1 (star subdivisions) for (T2). The proofs used are lattice arguments that hold over any field.
- [KKMS] G. Kempf, F. Knudsen, D. Mumford and B. Saint-Donat, Toroidal Embeddings I, Lecture Notes in Mathematics 339, Springer (1973). Used: Chapter I, Section 2 (blowups of monomial ideals and normal fans) for (T4), over any field.
- [Ful93] W. Fulton, Introduction to Toric Varieties, Annals of Mathematics Studies 131, Princeton University Press (1993). Used: Section 2.1 (local properties of toric varieties) for (T1).
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv:1412.0868v2. Used: through Theorem 12.54.5, in Corollary 12.58.18, part 4, and Proposition 12.58.19, part 1. Clause 2 of Theorem 1.1 is proved there only by a sketch. Theorem 12.58.13 does not use it.
- [Hir64] H. Hironaka, Resolution of singularities of an algebraic variety over a field of characteristic zero, Ann. of Math. 79 (1964), 109-326. Used: through Volume 2, Theorem 1.1.3, in Lemma 12.58.17.
