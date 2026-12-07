---
title: The patching core and a restatement of node N3c
nodes: [SG000000BV, SG0000001J, SG000000CC, SG000000C9]
sources: [Stacks, Har, Mat, CP19, CJS20, Hau10, Nar83, Ber26, CDLL26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The patching core and a restatement of node N3c

Section 12.54 split Target T8, over one function field $K$, into two open nodes: node N2, the pointwise step in blowup form, and node N3c, the finiteness of the regress trees. This section shows that the split is not a reduction. Both nodes, in the form in which Theorem 12.54.14 states them, are equivalent forms of one statement, or necessary conditions for it. That statement is $\mathrm{RelPrinc}^{\rm bl}(K)$, and we call it the *patching core* $P(K)$. The open content of node N3c lies in two sufficient conditions that restrict the choices inside the reductions. We state them as $\mathrm{N3c}^{\rm can}(K)$ and $\mathrm{N3c}^{\rm fix}(K, S)$.

The results are these.

1. *Blowup inputs.* For an input whose model is a blowup of the base, the bad points are the singular points, and a repair is a resolution that changes nothing over the punctured spectrum (Proposition 12.56.1). $\mathrm{RelPrinc}(K)$ holds if and only if every blowup input with function field $K$ has a repair (Proposition 12.56.2).
2. *The core.* $\mathrm{RelPrinc}^{\rm bl}(K)$, $\mathrm{RelPrinc}(K)$, $\mathrm{RelRes}_{4, \rm closed}(K)$, repairs at all blowup inputs, and the conjunction of $\mathrm{SP}^{\rm w}(K)$, $\mathrm{PS}^{\rm bl}(K)$ and $\mathrm{AG}(K)$ are equivalent (Theorem 12.56.3). Under $\mathrm{SP}^{\rm w}(K)$, a blowup input with an isolated non-invertible locus has a repair in blowup form (Proposition 12.56.4).
3. *N3c is a restatement.* $\mathrm{N3c}(K)$ of Theorem 12.54.14 is equivalent to $P(K)$, and it implies $\mathrm{N2}^{\rm bl}(K)$. So the hypothesis $\mathrm{N2}^{\rm bl}(K)$ of Theorem 12.54.14 is redundant (Theorem 12.56.7). Under its standing hypotheses, $\mathrm{N3c}^E(K)$ of Proposition 12.54.13 is equivalent to $\mathrm{AG}(K)$ and to $P(K)$ (Proposition 12.56.9). The proof of Proposition 12.50.24 has a flaw in its height function, and Remark 12.56.8 corrects it.
4. *The axioms.* The axioms (A1) to (A5) of Definition 12.50.22 can be satisfied, with (A3) in the strong form, if and only if $P(K)$ holds (Proposition 12.56.10). So the locality axiom does not give the problem content. What gives content is a restriction on the choices in (A5). Definition 12.56.11 states the two restricted forms.
5. *A sufficient node beside the regress.* If every scheme of Definition 12.36.2 with function field $K$ is resolved by blowups with centres in the singular locus, then $P(K)$ holds (Proposition 12.56.13). Termination of the canonical strategy of Cossart-Jannsen-Saito would give this (Remark 12.56.14).
6. *What $P(K)$ gives.* $P(K)$ gives weak resolution of every projective variety with function field $K$, when $K$ has a regular projective model (Proposition 12.56.15), and the rest of the chain of Theorem 12.54.14 (Corollary 12.56.16).
7. *Local facts.* The bad points of the children $E_t$ lie over bad points of the first model of the pair (Lemma 12.56.18). A regular Cartier divisor forces regularity of the ambient scheme (Lemma 12.56.20). After [CP19] the residual problem of a blowup input sits at finitely many closed points with local rings of dimension 4 (Lemma 12.56.21).

The external inputs are those of Sections 12.50 and 12.54, so in particular Theorem 12.35.1 and through it [CP19, Theorem 1.1], whose clause 2 is proved in [CP19] only by a sketch. We also use standard facts from [Stacks], [Har] and [Mat], and we quote [CJS20], [Hau10], [Nar83], [Ber26] and [CDLL26] in remarks. The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts, with the corrections listed in the Status subsection. Nothing here is in Lean.

### Conventions

We keep the Conventions of Sections 12.50 and 12.54. So inputs $(X, I, s, f \colon Y \to X_s)$, repairs, the blowup form, $\mathrm{Good}$, $\mathrm{Bad}$, $\mathcal{V}_s$, $G(M)$, the facts (F1) to (F3), Construction 12.50.6, the reductions (R0) to (R3) of Definition 12.50.21 and the axioms (A1) to (A5) of Definition 12.50.22 are as there. We fix a field $k$ and a function field $K/k$ of transcendence degree 4. Let $\mathcal{C}$ be the class of inputs over $k$ with function field $K$, and let $\mathcal{C}_0$ be its subclass of good inputs. The statements $\mathrm{SP}^{\rm w}(K)$, $\mathrm{PS}^{\rm bl}(K)$ and $\mathrm{AG}(K)$ are those of Theorem 12.54.12 and Definition 12.54.9. The statements $\mathrm{N2}^{\rm bl}(K)$ and $\mathrm{N3c}(K)$ are those of Theorem 12.54.14, and the strategies $\sigma^E$ and the statement $\mathrm{N3c}^E(K)$ are those of Proposition 12.54.13.

A *blowup input* is an input of the form
$$(X', J, t, Y), \qquad Y = \mathrm{Bl}_J X' \times_{X'} X'_t = \mathrm{Bl}_{J \mathcal{O}_{X'_t}} X'_t,$$
where $X'$ is an integral regular quasi-projective 4-fold over $k$, $J$ is a nonzero coherent ideal on $X'$, $t$ is a closed point of the non-invertible locus of $J$, and $X'_t = \operatorname{Spec} \mathcal{O}_{X', t}$. The second equality is (F3). Near $t$ we write $J = \mathcal{O}(-D) J'$ as in Lemma 12.7.9, so $V(J')$ is the non-invertible locus of $J$. For such data, (H1) holds by Lemma 12.36.1, part 1, and $J \mathcal{O}_Y$ is invertible because $Y$ is a blowup along $J$. So the data form an input if and only if $Y^*$ is regular. By Proposition 12.54.13, part 2, every node below the root of a tree of $\sigma^E$ is a blowup input.

We write $P(K)$ for $\mathrm{RelPrinc}^{\rm bl}(K)$, the statement that every input in $\mathcal{C}$ has a repair in blowup form, and we call it the *patching core*. The statements $\mathrm{RelPrinc}(K)$ and $\mathrm{RelRes}_{4, \rm closed}(K)$ are Definition 12.46.1, part 3, and Definition 12.36.2 read only for inputs and schemes with function field $K$.

### Blowup inputs

The first proposition says what a repair of a blowup input is. The ideal is already invertible, so only regularity is at stake.

**Proposition 12.56.1 (repairs of blowup inputs).** Let $(X', J, t, Y)$ be a blowup input.

1. $\mathrm{Bad}(Y) = \operatorname{Sing}(Y)$, and this set lies in the closed fibre $Y_t$.
2. A projective birational morphism $g \colon Y' \to Y$ is a repair if and only if $Y'$ is integral and regular and $g$ is an isomorphism over $Y^*$.

Status: proved here.

Lean: none.

*Proof.* 1. The ideal $J \mathcal{O}_Y$ is invertible on the blowup $Y$. So a point of $Y$ is good if and only if $Y$ is regular there. By (H2), $Y^*$ is regular, so $\operatorname{Sing}(Y) \subseteq Y \setminus Y^* = Y_t$.

2. A repair has the stated properties by definition. Conversely, let $g$ have them. The ideal $J \mathcal{O}_{Y'}$ is the pullback of the invertible ideal $J \mathcal{O}_Y$. At a point $y' \in Y'$ with image $y$, the ideal $J \mathcal{O}_{Y, y}$ is generated by one nonzero element $a$. The morphism $g$ is dominant and both schemes are integral, so the local map $\mathcal{O}_{Y, y} \to \mathcal{O}_{Y', y'}$ is injective, and the image of $a$ is a nonzero element of a domain. So $J \mathcal{O}_{Y', y'}$ is invertible, and $g$ is a repair. $\square$

The next proposition shows that the blowup inputs already carry the whole of $\mathrm{RelPrinc}(K)$.

**Proposition 12.56.2 (reduction to blowup inputs).** $\mathrm{RelPrinc}(K)$ holds if and only if every blowup input with function field $K$ has a repair.

Status: proved here, given Corollary 12.32.14, Lemma 12.50.1, Lemma 12.36.1 and Proposition 12.36.3.

Lean: none.

*Proof.* A blowup input is an input, so one direction is clear. For the other, let $(X, I, s, f \colon Y \to X_s)$ be an input with function field $K$.

1. By Corollary 12.32.14, $Y = \mathrm{Bl}_{K_Y} X_s$ for a coherent ideal $K_Y$. As in the proof of Proposition 12.36.3, spread $K_Y$ out to a coherent ideal $J_0$ on an affine open neighbourhood $X_0$ of $s$, and put $J = I|_{X_0} \cdot J_0$.
2. By (F1), $Y_1 = \mathrm{Bl}_J X_s \cong \mathrm{Bl}_{I \mathcal{O}_Y} Y$ over $X_s$. Let $q \colon Y_1 \to Y$ be the projection.
3. The point $s$ lies in the non-invertible locus of $J$. Indeed, if $J \mathcal{O}_{X, s} = (I \mathcal{O}_{X, s})(J_0 \mathcal{O}_{X, s})$ were principal and nonzero, then $I \mathcal{O}_{X, s}$ would be principal by Lemma 12.50.1, part 1, and $s \in Z$ says that it is not.
4. So $(X_0, J, s, Y_1)$ is a blowup input. (H1) holds by Lemma 12.36.1, part 1. Over $Y^*$ the ideal $I \mathcal{O}_{Y^*}$ is invertible by (H2), so $q$ is an isomorphism over $Y^*$, again by Lemma 12.36.1, part 1. So $Y_1^* \cong Y^*$ is regular.
5. Let $r \colon R \to Y_1$ be a repair. Then $q r \colon R \to Y$ is projective [Har, Chapter II, Exercise 4.9] and birational, and it is an isomorphism over $Y^*$. $R$ is integral and regular. At each point of $R$ the ideal $(I \mathcal{O}_R)(J_0 \mathcal{O}_R) = J \mathcal{O}_R$ is principal and nonzero, so $I \mathcal{O}_R$ is principal by Lemma 12.50.1, part 1, and it is invertible. So $q r$ is a repair of the input. $\square$

The blowup form does not transfer along this proof: the centre $I \mathcal{O}_Y$ of $q$ can meet $Y^*$ along the divisorial part of $I$, so a repair of $Y_1$ in blowup form need not give one of $Y$. This is not an obstruction, by the next theorem.

**Theorem 12.56.3 (the patching core).** These statements are equivalent.

- (a) $P(K) = \mathrm{RelPrinc}^{\rm bl}(K)$.
- (b) $\mathrm{RelPrinc}(K)$.
- (c) $\mathrm{RelRes}_{4, \rm closed}(K)$.
- (d) Every blowup input with function field $K$ has a repair.
- (e) $\mathrm{SP}^{\rm w}(K)$, $\mathrm{PS}^{\rm bl}(K)$ and $\mathrm{AG}(K)$.

Status: proved here, given Proposition 12.36.3, Proposition 12.50.11, Theorem 12.54.12 and the results that Theorem 12.54.12 cites, among them Theorem 12.54.5 and so Theorem 12.35.1.

Lean: none.

*Proof.* (a) implies (b), because a blowup along a coherent ideal is projective. (b) implies (a): the proof of Theorem 12.54.12, part 2, shows that $\mathrm{RelPrinc}(K)$ gives $\mathrm{SP}^{\rm w}(K)$, through the proof of Theorem 12.50.14, part 1, and the table in the proof of Lemma 12.46.3. Every input over an input $Y \in \mathcal{C}$ has function field $K$, so $\mathrm{SP}^{\rm w}(Y)$ holds, and Proposition 12.50.11, part 2, turns a repair of $Y$ into a repair in blowup form. (b) and (c) are equivalent by Proposition 12.36.3, because both directions of its proof keep the function field. (b) and (d) are equivalent by Proposition 12.56.2. (a) and (e) are equivalent by Theorem 12.54.12, part 2. $\square$

So the patching core has one name and several faces. Form (c) shows that it is a resolution statement: resolve a normal scheme over a regular local ring of dimension 4, regular off the closed fibre, without change off the closed fibre.

The next proposition covers the blowup inputs whose non-invertible locus is a point. It needs strong principalization in its weak form, and it is the only class of blowup inputs that we can treat in general.

**Proposition 12.56.4 (an isolated non-invertible locus).** Assume $\mathrm{SP}^{\rm w}(K)$. Let $(X', J, t, Y)$ be a blowup input with function field $K$, and assume that $J \mathcal{O}_{X', t} = g J'$ with $g \ne 0$ and $J'$ primary to the maximal ideal $\mathfrak{m}_t$. Then the input has a repair in blowup form.

Status: proved here, given Remark 12.32.21, Definition 12.50.3, Lemma 12.50.1, (F1) and (F2).

Lean: none.

*Proof.* 1. The ideal $(g)$ is invertible, so (F1) gives $Y = \mathrm{Bl}_{J'} X'_t$. The ideal $J'$ is the unit ideal on $X'^*_t = X'_t \setminus \{t\}$, so $Y^* \cong X'^*_t$ by Lemma 12.36.1, part 1.

2. Choose an affine open neighbourhood $X'_0$ of $t$, and let $\mathfrak{m}_t$ also denote the ideal sheaf of the reduced point $t$ on $X'_0$. By Remark 12.32.21, part 4, $\mathbf{Y}_0 = (X'_0, \mathfrak{m}_t, t, X'_t)$ is an input, with $f = \mathrm{id}$. It has function field $K$.

3. Let $M = \mathrm{Bl}_t X'_t$. It is an input over $\mathbf{Y}_0$ in blowup form. It is regular, as the blowup of a regular local ring at its maximal ideal, and $\mathfrak{m}_t \mathcal{O}_M = \mathcal{O}_M(-E_M)$ is invertible. So $\mathrm{Good}(M) = M$. Put $L = J' \mathcal{O}_M$. It is nonzero, and $V(L) \subseteq E_M = M_t$, because $J'$ contains a power of $\mathfrak{m}_t$. So $(M, M, L)$ is an SP-datum over $\mathbf{Y}_0$.

4. Every input over $\mathbf{Y}_0$ has function field $K$, so $\mathrm{SP}^{\rm w}(K)$ contains $\mathrm{SP}^{\rm w}(\mathbf{Y}_0)$. It gives a coherent ideal $H$ on $M$ with $V(H) \subseteq V(L') \subseteq E_M$ such that $W = \mathrm{Bl}_H M$ is regular and $L \mathcal{O}_W$ is invertible. Then $J' \mathcal{O}_W$ is invertible, and $W \to X'_t$ factors through $Y = \mathrm{Bl}_{J'} X'_t$ [Har, Chapter II, Proposition 7.14].

5. $W \to X'_t$ is a composite of two blowups, so it is projective, and $Y \to X'_t$ is separated. So $W \to Y$ is projective [Har, Chapter II, Exercises 4.8 and 4.9], and it is birational. The centres $t$ and $V(H)$ lie over $t$, so $W \to X'_t$ is an isomorphism over $X'^*_t$, and so is $Y \to X'_t$. So $W \to Y$ is an isomorphism over $Y^*$. $W$ is integral and regular, and Proposition 12.56.1, part 2, shows that $W$ is a repair.

6. The two blowups are admissible for the open set $X'^*_t$, so by (F2) $W = \mathrm{Bl}_{K_W} X'_t$ with $V(K_W) \subseteq \{t\}$. So $W$ is an input over $\mathbf{Y}_0$ in blowup form, and it dominates the input $Y$ over $\mathbf{Y}_0$. Lemma 12.50.1, part 4, gives $W \cong \mathrm{Bl}_{K_W \mathcal{O}_Y} Y$ with $V(K_W \mathcal{O}_Y) \subseteq Y_t$. So the repair is in blowup form. $\square$

**Remark 12.56.5 (the scope of Proposition 12.56.4).**

1. Proposition 12.56.4 gives leaves only where $\mathrm{SP}^{\rm w}(K)$ is assumed. Inside node N3c, where it is not assumed, Theorem 12.50.13 turns the call of $\mathrm{SP}^{\rm w}$ at $(M, M, L)$ into new descendants $D_t$.
2. Assume $\mathrm{SP}^{\rm w}(K)$ and $\mathrm{PS}^{\rm bl}(K)$. Let $\mathcal{C}_0^m$ consist of the good inputs and the blowup inputs of Proposition 12.56.4, and let $\mathrm{N3c}^E_m(K)$ say that, for some strategy $\sigma^E$, the trees in which the nodes in $\mathcal{C}_0^m$ are leaves are finite. Then $\mathrm{N3c}^E_m(K)$ implies $P(K)$: the proof of Theorem 12.56.7, part 1, applies, with the repairs at the leaves from Proposition 12.56.4. The tree with leaves $\mathcal{C}_0^m$ is the tree of $\sigma^E$ cut at the nodes in $\mathcal{C}_0^m$, so $\mathrm{N3c}^E(K)$ for $\sigma^E$ implies $\mathrm{N3c}^E_m(K)$ for $\sigma^E$. With freely chosen witnesses all three statements are equivalent to $P(K)$, by Proposition 12.56.9. The larger leaf class matters only for a fixed supply of choices (Definition 12.56.11, part 2).
3. The hard blowup inputs are those where $V(J')$ is a curve or a surface through $t$. Example 12.54.11 shows that curves occur. There $Y^*$ is already regular along the punctured germ of the curve or surface, and a repair may change only the fibre over the single point $t$. A point blowup (R1) of the base does not obviously remove this situation, since the strict transform of the curve passes through new closed points and the new inputs have the same shape. We offer this as a heuristic only.

Status: parts 1 and 2 are proved here, given Theorem 12.50.13, Proposition 12.56.4, Theorem 12.56.7 and Proposition 12.56.9. Part 3 is a heuristic, with no claim.

Lean: none.

The example below is a blowup input with an isolated non-invertible locus whose singular locus is a surface. It shows that $\mathrm{Bad}(Y)$ can have points with local rings of dimension 2.

**Example 12.56.6 (a blowup input with a plane of singular points).** Let $X' = \mathbb{A}^4_k$ with coordinates $x, y, z, w$, let $t$ be the origin and $J = (x, y, z, w^2)$. Then $J$ is $\mathfrak{m}_t$-primary, so $V(J') = \{t\}$, $Y^* \cong X'^*_t$ is regular, and $(X', J, t, Y)$ is a blowup input to which Proposition 12.56.4 applies.

*The charts.* $Y$ is covered by four charts, one for each generator of $J$. On the chart where $w^2$ generates, put $x = a w^2$, $y = b w^2$ and $z = c w^2$. The ring is $k[w, a, b, c]$ localized, so this chart is regular. On the chart $T_1$ where $x$ generates, put $y = b x$, $z = c x$ and $w^2 = u x$. The ring of $T_1$ is a quotient of $k[x, w, b, c, u]/(w^2 - x u)$ localized. Both rings are domains of dimension 4: the first because $w^2 - x u$ is irreducible, the second because it is the ring of an affine open set of the integral 4-dimensional scheme $\mathrm{Bl}_J X'$. A surjection between finitely generated $k$-domains of the same dimension is an isomorphism [Mat, Section 5]. So
$$T_1 \cong \operatorname{Spec} k[x, w, u]/(w^2 - x u) \times \mathbb{A}^2_{b, c},$$
localized over $t$. This is the quadric cone in the variables $x, w, u$ times a plane. Its singular locus is $\{x = w = u = 0\}$. The charts where $y$ or $z$ generates are the same after a change of names.

*The singular locus.* The fibre $Y_t$ is $\mathbb{P}^3$ with coordinates $[X : Y_0 : Z : W]$, where $W$ belongs to $w^2$. The computation above shows that $\operatorname{Sing}(Y)$ is the plane $S = \{W = 0\}$ in $Y_t$. By Proposition 12.56.1, $\mathrm{Bad}(Y) = S$. The generic point of $S$ has a local ring of dimension $4 - 2 = 2$, by Lemma 12.56.21, part 1.

*The repair.* Let $\mathcal{S}$ be the reduced ideal of $S$. On $T_1$ the blowup $\mathrm{Bl}_{\mathcal{S}} T_1$ is the blowup of the vertex of the cone times $\mathbb{A}^2$, by (F3) applied to the flat projection to the cone. The blowup of the vertex of $w^2 = x u$ is regular in every characteristic: its three charts are $u_1 = w_1^2$, $x_1 u_1 = 1$ and $x_2 = w_2^2$, all regular. So $\mathrm{Bl}_{\mathcal{S}} Y$ is regular. It is an isomorphism over $Y \setminus S \supseteq Y^*$, and $V(\mathcal{S}) = S \subseteq Y_t$. By Proposition 12.56.1 it is a repair in blowup form. The strategy of Theorem 12.56.7, part 2, takes this repair as its only witness, and the tree of the input is a single node.

Status: proved here, given Proposition 12.56.1, Lemma 12.56.21, (F3) and [Mat, Section 5].

Lean: none.

### Node N3c is a restatement of the core

The reduction (R3) of Theorem 12.50.19 needs $\mathrm{LU}^{\rm rel}_{\rm bl}$ at the closed points of $\mathcal{V}_s$ as a hypothesis. A strategy that uses (R3) at every node therefore carries this hypothesis with it. The following theorem draws the consequence.

**Theorem 12.56.7 (node N3c is equivalent to the core).**

1. $\mathrm{N3c}(K)$ implies $P(K)$.
2. $P(K)$ implies $\mathrm{N3c}(K)$.
3. $\mathrm{N3c}(K)$ implies $\mathrm{N2}^{\rm bl}(K)$, $\mathrm{SP}^{\rm w}(K)$ and $\mathrm{AG}(K)$. So the hypothesis $\mathrm{N2}^{\rm bl}(K)$ of Theorem 12.54.14 is redundant.
4. Let $\mathrm{N3c}'(K)$ be the conditional reading of node N3c: if $\mathrm{N2}^{\rm bl}(K)$ holds and the strategy takes its witnesses of $\mathrm{LU}^{\rm rel}_{\rm bl}$ from it, then there is a strategy as in $\mathrm{N3c}(K)$. Then $\mathrm{N2}^{\rm bl}(K)$ and $\mathrm{N3c}'(K)$ together are equivalent to $P(K)$.

Status: proved here, given Theorems 12.50.5, 12.50.19 and 12.54.12. Part 1 rests on Theorem 12.50.19, so on Theorem 12.54.5, Theorem 12.35.1 and the sketched clause 2 of [CP19, Theorem 1.1].

Lean: none.

*Proof.* 1. Let $\sigma$ be a strategy as in $\mathrm{N3c}(K)$, and let $\mathbf{Y} \in \mathcal{C}$. The tree $T_\sigma(\mathbf{Y})$ is finite. We show by induction from the leaves that every node has a repair in blowup form. A leaf in $\mathcal{C}_0$ is good, and it is its own repair in blowup form, with the unit ideal. A node $\mathbf{Y}'$ outside $\mathcal{C}_0$ has the reduction (R3) of $\sigma$. This reduction exists, so its hypothesis holds: $\mathrm{LU}^{\rm rel}_{\rm bl}$ at the closed points of $\mathcal{V}_s$ for $\mathbf{Y}'$. Its descendants are the children of $\mathbf{Y}'$, which have repairs in blowup form by induction, and (R3) is bl-sound (Theorem 12.50.19). So $\mathbf{Y}'$ has a repair in blowup form. This includes a node outside $\mathcal{C}_0$ whose reduction has no descendants: Theorem 12.50.19 gives its repair directly. The root is a node, so $\mathbf{Y}$ has a repair in blowup form.

2. Let $\mathbf{Y} \in \mathcal{C} \setminus \mathcal{C}_0$, and let $R$ be a repair of $\mathbf{Y}$ in blowup form, given by $P(K)$. By Theorem 12.50.5, part 2, $R$ witnesses $\mathrm{LU}^{\rm rel}_{\rm bl}(\nu, Y)$ for every $\nu \in \mathcal{V}_s$, and $G(R) = \mathcal{V}_s$. Let $\sigma$ choose $M_\nu = R$ for every closed point $\nu$, and the finite subcover $\{R\}$. Then $r = 1$, and the proof of Theorem 12.50.5, part 1, puts $W_1 = R$ and stops. There are no pairs $(W_j, M_{j+1})$, so Construction 12.50.6, Theorem 12.50.8, Corollary 12.54.6 and $\mathrm{SP}^{\rm w}$ are never called. The set $\mathcal{D}(Y)$ of Theorem 12.50.19 lists only the inputs $D_t$ and $E_t$ of the pairs, so it is empty. So every tree of $\sigma$ is a single node, and it is finite.

3. By part 1, $\mathrm{N3c}(K)$ gives $P(K)$, and Theorem 12.54.12, part 2, gives $\mathrm{SP}^{\rm w}(K)$, $\mathrm{PS}^{\rm bl}(K) = \mathrm{N2}^{\rm bl}(K)$ and $\mathrm{AG}(K)$.

4. If $P(K)$ holds, then $\mathrm{N2}^{\rm bl}(K)$ holds by part 3, and the strategy of part 2 takes its witness $R$ from $\mathrm{LU}^{\rm rel}_{\rm bl}$, which is existential (Definition 12.50.3, part 4). So $\mathrm{N3c}'(K)$ holds. Conversely, $\mathrm{N2}^{\rm bl}(K)$ and $\mathrm{N3c}'(K)$ give a strategy as in $\mathrm{N3c}(K)$, and part 1 gives $P(K)$. $\square$

Either way, the decomposition of the core into nodes N2 and N3c is a split of one statement, not a reduction. The strategy of part 2 is legitimate because $\mathrm{LU}^{\rm rel}_{\rm bl}(\nu, Y)$ asks only that some input over $Y$ in blowup form is good at $\nu$, and the phrase "with fixed choices" in Theorem 12.54.14 asks only that the strategy is a function of the input.

**Remark 12.56.8 (the height in the proof of Proposition 12.50.24).** The proof of Proposition 12.50.24, (2) implies (1), says that the height $h(\mathbf{Y})$ of $T(\mathbf{Y})$ is $0$ if and only if $\mathbf{Y} \in \mathcal{C}_0$. This fails at a node outside $\mathcal{C}_0$ whose strategy reduction has no descendants, which is the case of Theorem 12.56.7, part 2. Its tree is a single node, of height 0, so $\iota(\mathbf{Y}) \in \Lambda_0$ while $\mathbf{Y} \notin \mathcal{C}_0$. The fix is to define $h$ by recursion on the finite tree:
$$h(\mathbf{Y}) = 0 \ \text{ for } \mathbf{Y} \in \mathcal{C}_0, \qquad h(\mathbf{Y}) = 1 + \max_j h(\mathbf{Y}_j) \ \text{ for } \mathbf{Y} \notin \mathcal{C}_0,$$
where $\mathbf{Y}_j$ runs over the children and the maximum of the empty set is 0. Then $h(\mathbf{Y}) \ge 1$ off $\mathcal{C}_0$, and $h$ drops strictly from each node to each child. With this $h$ the rest of the proof of Proposition 12.50.24 holds as written. So do Proposition 12.54.13, part 3, and arrow 3 of Theorem 12.54.14, which use it.

Status: proved here.

Lean: none.

The same argument applies to the test case of Section 12.54, once the witnesses are read as free.

**Proposition 12.56.9 (the $E$-branches are equivalent to the core).** Assume $\mathrm{SP}^{\rm w}(K)$ and $\mathrm{PS}^{\rm bl}(K)$. Read a strategy $\sigma^E$ of Proposition 12.54.13 as any fixed choice of witnesses of $\mathrm{LU}^{\rm rel}_{\rm bl}$, of outputs of $\mathrm{SP}^{\rm w}$, of $V_2$ and of $W_1$ that these existential statements allow. Then these are equivalent:

- (a) $\mathrm{N3c}^E(K)$ holds for some strategy $\sigma^E$;
- (b) $\mathrm{AG}(K)$;
- (c) $P(K)$.

So under these hypotheses $\mathrm{N3c}^E(K)$ is equivalent to $\mathrm{RelRes}_{4, \rm closed}(K)$.

Status: proved here, given Proposition 12.54.13, Theorem 12.54.12, Theorem 12.56.3 and Remark 12.56.8.

Lean: none.

*Proof.* (a) implies (c) by Proposition 12.54.13, part 3, with the height of Remark 12.56.8. (b) and (c) are equivalent by Theorem 12.54.12, part 2, since $\mathrm{SP}^{\rm w}(K)$ and $\mathrm{PS}^{\rm bl}(K)$ are assumed. (c) implies (a) by the strategy of Theorem 12.56.7, part 2: the repair $R$ is a witness of $\mathrm{LU}^{\rm rel}_{\rm bl}$, which is all that $\mathrm{PS}^{\rm bl}(K)$ asserts, and with $r = 1$ there are no pairs and no inputs $E_t$. The last claim is Theorem 12.56.3. $\square$

If instead the witnesses must come from one named construction, then $\mathrm{N3c}^E(K)$ is a statement about that construction, and Proposition 12.56.9 does not apply. This is the reading of Definition 12.56.11, part 2.

### The axioms do not carry the content

Remark 12.50.25 placed the content of node N3c in the locality axiom (A3). The next proposition shows that this is not so as long as (A5) is existential.

**Proposition 12.56.10 (the axioms are equivalent to the core).** Let $\tau = \mathrm{bl}$. There are $\Lambda$, $\Lambda_0$ and $\iota$ on $\mathcal{C}$ that satisfy (A1) to (A5), with (A3) in the strong form, in the weak form or omitted, if and only if $P(K)$ holds. For $\tau = \mathrm{proj}$ the same holds, with $\mathrm{RelPrinc}(K)$ in place of $P(K)$, and by Theorem 12.56.3 this is again $P(K)$.

Status: proved here, given Theorem 12.50.23 and Theorem 12.56.3.

Lean: none.

*Proof.* If such an $\iota$ exists, Theorem 12.50.23, part 1, gives a repair of type $\tau$ of every member of $\mathcal{C}$. Conversely, assume $P(K)$. Put $\Lambda = \{0\}$, let $\iota(\mathbf{Y}, y) = 0$ at every bad closed point $y$, and put $\Lambda_0 = \{\bot\}$. If $\mathbf{Y}$ is not good, then $\mathrm{Bad}(Y)$ is a nonempty closed subset of the Noetherian scheme $Y$, so it contains a closed point of $Y$, and $\iota(\mathbf{Y}) = 0$. If $\mathbf{Y}$ is good, $\iota(\mathbf{Y}) = \bot$.

- (A1) and (A2) hold, since $\Lambda$ has one element.
- (A3) holds in the strong form, and so in the weak form, since a constant depends on nothing.
- (A4) holds: $\Lambda_0$ is a down-set that contains $\bot$, and an input with value $\bot$ is good, so it is its own repair in blowup form.
- (A5) holds: let $\mathbf{Y} = (X, I, s, Y)$ have $\iota(\mathbf{Y}) = 0$, and let $R$ be a repair of $\mathbf{Y}$ in blowup form. Then $(X, I, s, R)$ is an input over $Y$ in blowup form, so $\mathbf{Y} \mapsto (X, I, s, R)$ is a reduction (R0). It is bl-sound, its descendant lies in $\mathcal{C}$, and its descendant is good, so it has the value $\bot < 0$. The reduction (R3) with $M_\nu = R$, which has no descendants (Theorem 12.56.7, part 2), works as well.

For $\tau = \mathrm{proj}$ use the reduction (R0') to any repair. $\square$

So the only reduction that the constant invariant cannot use is (R1), the one reduction with no free choice. The content of a resolution invariant does not lie in its locality. It lies in the fact that the invariant determines the reduction: blow up the locus where it is largest, after preparatory steps that it also determines. This corrects the paragraph after Proposition 12.50.24 and Remark 12.50.25. The remark after Definition 12.50.22, that Example 12.50.26 needs the existential freedom in (A5), names the source of the problem.

**Definition 12.56.11 (two restricted forms of node N3c).**

1. $\mathrm{N3c}^{\rm can}(K)$, the *canonical form*, is the statement: there are $\Lambda$, $\Lambda_0$ and $\iota$ on $\mathcal{C}$ with (A1), (A2), (A3) in the strong or the weak form, and (A4) for $\tau = \mathrm{bl}$, and a rule $\rho$ that assigns to each $\mathbf{Y} \in \mathcal{C}$ with $\iota(\mathbf{Y}) \notin \Lambda_0$ one reduction $\rho(\mathbf{Y})$, with these properties.
   - (a) $\rho(\mathbf{Y})$ is a bl-sound reduction built from (R0) to (R3), with all their hypotheses verified, and its descendants lie in $\mathcal{C}$.
   - (b) $\rho(\mathbf{Y})$ is determined by the formal germs at the bad points of $Y$, labelled by the values of $\iota$, and it is compatible with étale localization.
   - (c) Descent: every descendant $\mathbf{Y}_j$ of $\rho(\mathbf{Y})$ has $\iota(\mathbf{Y}_j) < \iota(\mathbf{Y})$.

   A typical rule blows up the locus where $\iota$ is largest, after a bounded number of preparatory blowups that $\iota$ also determines. Example 12.50.26 shows that the preparatory steps are needed.
2. A *supply* $S$ fixes, at each $\mathbf{Y} \in \mathcal{C} \setminus \mathcal{C}_0$, all the choices of the reduction (R3): the witnesses $w(\nu, \mathbf{Y})$ of $\mathrm{LU}^{\rm rel}_{\rm bl}$, the finite subcover, the outputs of $\mathrm{SP}^{\rm w}$ (through the models of Theorem A in Theorem 12.50.13), the models $V_2$ and the outputs $W_1$. A supply is *named* if no choice takes a repair of $\mathbf{Y}$, or of an input over $Y$, as data. Examples of named sources are the proofs of Sections 12.38 and 12.47 for the witnesses, Theorem 12.50.13 for the outputs of $\mathrm{SP}^{\rm w}$, Theorem 12.54.5 with Corollary 12.54.6 for $V_2$, and Theorem 12.50.17 for $W_1$. $\mathrm{N3c}^{\rm fix}(K, S)$, the *fixed-supply form*, is the statement: $S$ is defined at every member of $\mathcal{C} \setminus \mathcal{C}_0$, and every tree of the strategy $\sigma_S$ that $S$ defines is finite. The trees should be read as call trees, in which each child returns the repair that its own subtree builds, and the word "named" cannot be a restriction on the syntax of the data: Section 12.58 gives a supply built from explicit toric rules, which never consults a repair, whose call tree is infinite (Definition 12.58.1, Theorem 12.58.13 and Remark 12.58.22). Section 12.64 shows that a call tree has finitely many nodes exactly when its host models have finitely many exceptional divisors in total (Theorem 12.64.6), so $\mathrm{N3c}^{\rm fix}$ is equivalent to totality together with a divisor budget at every member (Corollary 12.64.12).

Status: definition. Clause (b) of part 1 and the word "named" in part 2 are informal. A precise form is part of Problem 12.56.23.

Lean: none.

A test applies to any proposed node: is it implied by $P(K)$ by a short argument? If so, it is a restatement of the core, and it must be labelled as one. Theorem 12.56.7 and Propositions 12.56.9 and 12.56.10 are such short arguments for $\mathrm{N3c}$, $\mathrm{N3c}^E$ and the existential axioms. We know no short argument for the two forms of Definition 12.56.11.

**Proposition 12.56.12 (the restricted forms are sufficient).** $\mathrm{N3c}^{\rm can}(K)$ implies $P(K)$. For every supply $S$, $\mathrm{N3c}^{\rm fix}(K, S)$ implies $P(K)$. We do not know whether $P(K)$ implies $\mathrm{N3c}^{\rm can}(K)$, or $\mathrm{N3c}^{\rm fix}(K, S)$ for some named supply $S$.

Status: proved here, given Theorem 12.50.23 and Theorem 12.56.7. The converses are open.

Lean: none.

*Proof.* Under $\mathrm{N3c}^{\rm can}(K)$ the axioms (A1), (A2), (A4) and (A5) hold, with the reductions $\rho(\mathbf{Y})$ in (A5), so Theorem 12.50.23, part 1, gives $P(K)$. Under $\mathrm{N3c}^{\rm fix}(K, S)$ the strategy $\sigma_S$ is a strategy as in $\mathrm{N3c}(K)$, so Theorem 12.56.7, part 1, gives $P(K)$. $\square$

### A sufficient node beside the regress

The next statement does not use the regress of Theorem 12.50.19. It asks for a resolution by blowups with centres in the singular locus, and it gives the core through form (c) of Theorem 12.56.3.

**Proposition 12.56.13 (resolution with centres in the singular locus).** Let $\mathrm{Seq}^{\rm Sing}(K)$ be the statement: for every scheme $Y$ of Definition 12.36.2 with function field $K$ there is a finite sequence
$$Y = Y_0 \leftarrow Y_1 \leftarrow \dots \leftarrow Y_n, \qquad Y_{i+1} = \mathrm{Bl}_{\mathcal{C}_i} Y_i,$$
where $\mathcal{C}_i$ is a coherent ideal with $V(\mathcal{C}_i) \subseteq \operatorname{Sing}(Y_i)$, and $Y_n$ is regular. Then $\mathrm{Seq}^{\rm Sing}(K)$ implies $P(K)$.

Status: proved here, given Proposition 12.36.3 and Theorem 12.56.3.

Lean: none.

*Proof.* Each $Y_i$ is of finite type over the excellent ring $\mathcal{O}_{X, s}$, so $\operatorname{Sing}(Y_i)$ is closed. We show by induction on $i$ that $Y_i$ is integral and that $Y_i \to Y$ is projective, birational and an isomorphism over $\operatorname{Reg}(Y)$. For $i = 0$ this is clear. Let it hold for $i$. The generic point of $Y_i$ is regular, so $V(\mathcal{C}_i)$ is nowhere dense, and $Y_{i+1}$ is integral and birational over $Y_i$. The blowup is projective, and a composite of projective morphisms is projective [Stacks, Tag 0C4P]. The preimage of $\operatorname{Reg}(Y)$ in $Y_i$ is isomorphic to $\operatorname{Reg}(Y)$, so it is regular and misses $V(\mathcal{C}_i)$. So $Y_{i+1} \to Y_i$ is an isomorphism over it, by Lemma 12.36.1, part 1. This ends the induction. For $i = n$, $Y_n \to Y$ is projective and birational, $Y_n$ is integral and regular, and $Y_n \to Y$ is an isomorphism over $\operatorname{Reg}(Y) \supseteq Y^*$. This is $\mathrm{RelRes}_{4, \rm closed}(K)$, and Theorem 12.56.3 gives $P(K)$. $\square$

The node $\mathrm{Seq}^{\rm Sing}(K)$ proves the core directly, and it never uses the regress. So it is a sufficient node beside node N3c, not an instance of it. It needs the resolution only on the schemes of Definition 12.36.2, which are regular off one closed fibre.

**Remark 12.56.14 (the canonical strategy of Cossart-Jannsen-Saito).** We cite [CJS20] with the numbering of arXiv:0905.2191v2, which may differ from that of the book.

1. [CJS20, Theorem 0.1] gives a canonical resolution of excellent schemes of dimension 2, functorial for étale localization, with centres in the singular locus. It enters the handbook through Theorem 12.35.1.
2. The canonical resolution sequence of [CJS20, Remark 5.29] is defined in every dimension. The introduction says: "in Remark 5.29, we define these canonical resolution sequences, i.e., an explicit strategy for resolution of singularities for any dimension. It would be interesting to see if this strategy always works." Its centres lie in the singular locus. So termination of this sequence on the schemes of Definition 12.36.2 with function field $K$ gives $\mathrm{Seq}^{\rm Sing}(K)$, and by Proposition 12.56.13 it gives $P(K)$. It is also a candidate for $\mathrm{N3c}^{\rm can}(K)$.
3. Three parts of the proof of [CJS20] are restricted. [CJS20, Theorem 2.14], on the locus of near points, assumes that the residue characteristic is 0 or at least $\dim X / 2 + 1$. For $\dim X = 4$ this excludes exactly $p = 2$. [CJS20, Theorem 5.35] treats fundamental sequences for any $e^O \ge 1$ under the standing hypotheses (F1) to (F3) before [CJS20, Definition 5.34], with [CJS20, Corollary 5.37] its $e = 1$ case. [CJS20, Theorem 5.40] treats chains of fundamental units, which need $e^O = e = \bar e = 2$. Hypothesis (2) $\dim X(\tilde\nu) \le 1$ and hypothesis (3e) $e \le 2$ of [CJS20, Theorem 5.28] are used throughout its proof. [CJS20, Proposition 5.31] makes the canonical sequence functorial for flat morphisms with geometrically regular fibres (Section 12.59). [CJS20, Theorem 15.3] shows that a strictly decreasing sequence of Hilbert functions is finite. Section 14 of arXiv v2 shows that maximal contact does not exist in general for surfaces.
4. So in dimension 4 the proof of [CJS20] does not cover (a) points whose directrix has geometric dimension 3 or 4, and (b) the characteristic $p = 2$. The authors present (a) and (b) as obstructions to their proof according to their understanding, not as known failures of the strategy. A third item, (c) the control of permissible centres of dimension up to 3 inside the maximal stratum, is our assessment and is not in [CJS20]. Section 12.63 refines item (a) for the double points $Y_1 Y_2 + G(u_1, u_2, u_3)$ of Problem 12.59.16: the sequence is a strategy for the marked ideal $(G, 2)$ on a regular 3-fold, and once $\operatorname{ord} G = 2$ on the singular locus it is the surface strategy of [CJS20] in every characteristic, $p = 2$ included, under a condition on the boundary and a hypothesis on labels (Theorem 12.63.8). The first phase, where $\operatorname{ord} G \ge 3$, is open (Problem 12.63.24).
5. The invariant of [CJS20] includes the boundary history, which is not a function of the formal germ of the input. So it satisfies (A3) at best in the weak form. By Proposition 12.56.10 this does not matter. What matters is that the strategy is canonical.

Status: a summary of statements of [CJS20], with the numbering of arXiv:0905.2191v2. The implication in part 2 is Proposition 12.56.13. Item (c) of part 4 is an assessment. Termination of the strategy in dimension 4 is open.

Lean: none.

### What the core gives

The core implies a 4-dimensional statement that is open in characteristic $p$, to our knowledge.

**Proposition 12.56.15 (weak resolution from the kernel K1).** Assume $\mathrm{K1}(K)$, and assume that $K$ has a regular projective model $X$ over $k$. Then every projective variety $V$ over $k$ with function field $K$ has a projective birational morphism $W \to V$ with $W$ regular. If $k$ has characteristic $p > 0$, then $P(K)$ implies $\mathrm{K1}(K)$, so $P(K)$ implies this conclusion. In particular, for $K = k(x_1, \dots, x_4)$ and $X = \mathbb{P}^4_k$, $P(K)$ gives weak resolution of every rational projective 4-fold over $k$.

Status: proved here, given Corollary 12.32.14, Lemma 12.46.3 and Theorem 12.56.3. Weak resolution of rational projective 4-folds in characteristic $p$ is open, to our knowledge [Hau10]. We did not search the literature systematically.

Lean: none.

*Proof.* Let $\Gamma \subseteq X \times_k V$ be the closure of the graph of the birational map $X \dashrightarrow V$. The projection $\Gamma \to X$ is projective and birational, and $X$ is projective, so it has an ample line bundle. By Corollary 12.32.14, $\Gamma \cong \mathrm{Bl}_{\mathcal{J}} X$ for a coherent ideal $\mathcal{J}$. $X$ is a regular quasi-projective 4-fold with function field $K$, so $\mathrm{K1}(K)$ gives a projective birational $W \to X$ with $W$ regular and $\mathcal{J} \mathcal{O}_W$ invertible. By the universal property of the blowup [Har, Chapter II, Proposition 7.14], $W \to X$ factors through $\Gamma$. The projection $\Gamma \to V$ is projective, since $X$ is projective over $k$. So $W \to \Gamma \to V$ is projective [Har, Chapter II, Exercises 4.8 and 4.9] and birational. For the second claim, $P(K)$ gives $\mathrm{RelPrinc}(K)$ (Theorem 12.56.3), and Lemma 12.46.3 gives $\mathrm{K1}(K)$. $\square$

**Corollary 12.56.16 (the chain from the core).** Let $k$ have characteristic $p > 0$. Then $P(K)$ implies $\mathrm{RelPrinc}(K)$, $\mathrm{K1}(K)$, $\mathrm{K2}(K)$ and $\mathrm{Fund}_4(K)$, and every variety $X$ of dimension 4 over $k$ with function field $K$ and with $\mathrm{H}_k(X)$ has a regular modification $X' \to X$ that is projective. If $P(K)$ holds for every function field $K/k$ of transcendence degree 4, then $\mathrm{T8}(k)$ holds.

Status: proved here, given arrows 4 to 9 of the table in the proof of Theorem 12.54.14. Arrow 6 rests on Theorem 12.35.1, so on the sketched clause 2 of [CP19, Theorem 1.1].

Lean: none.

*Proof.* Arrow 3 of Theorem 12.54.14 has the output $\mathrm{RelPrinc}^{\rm bl}(K)$, which is $P(K)$. Arrows 4 to 9 start from it and give the claims. $\square$

So Theorem 12.54.14 can be read with the single hypothesis $P(K)$, and its arrows 4 to 9 keep their value.

**Remark 12.56.17 (the restated proof tree under Target T8).** Over one function field $K$ in characteristic $p > 0$ the tree is now this.

- *The core.* $P(K)$, in any of the equivalent forms of Theorem 12.56.3. By Corollary 12.56.16 the core for every $K$ gives $\mathrm{T8}(k)$.
- *Equivalent forms and necessary conditions.* $\mathrm{N3c}(K)$ is equivalent to $P(K)$ (Theorem 12.56.7). Under $\mathrm{SP}^{\rm w}(K)$ and $\mathrm{PS}^{\rm bl}(K)$, $\mathrm{N3c}^E(K)$ and $\mathrm{AG}(K)$ are equivalent to $P(K)$ (Proposition 12.56.9). The existential axioms are equivalent to $P(K)$ (Proposition 12.56.10). $\mathrm{N2}^{\rm bl}(K)$, $\mathrm{SP}^{\rm w}(K)$ and $\mathrm{AG}(K)$ are necessary conditions (Theorem 12.54.12).
- *Sufficient nodes.* $\mathrm{N3c}^{\rm can}(K)$, $\mathrm{N3c}^{\rm fix}(K, S)$ for a named supply $S$ (Proposition 12.56.12), and $\mathrm{Seq}^{\rm Sing}(K)$ (Proposition 12.56.13). Termination of the canonical strategy of [CJS20] is an instance of the last one.
- *The route through Theorem 12.54.12.* The open leaves N2b, N2d and N2e of node N2, together with $\mathrm{SP}^{\rm w}(K)$ and $\mathrm{AG}(K)$, give the core.
- *Background risk.* Theorems 12.50.19 and 12.54.5, and arrow 6, rest on clause 2 of [CP19, Theorem 1.1], which [CP19] proves only by a sketch.

Status: a summary of Theorems 12.54.12, 12.56.3 and 12.56.7, Propositions 12.56.9, 12.56.10, 12.56.12 and 12.56.13, and Corollary 12.56.16. The sufficient nodes are open.

Lean: none.

### Bad points of the children

The next lemma says where the bad points of the children $E_t$ come from. It holds for every choice of $V_2$ in the wide sense, so for the model $V_2^{\rm bl}$ of Corollary 12.54.6.

**Lemma 12.56.18 (bad points of the children).** Let $M_0, M_1$ be inputs over $Y$ in blowup form, let $V_2$ be a choice in Step 2 in the wide sense, with $\pi \colon V_2 \to M_0$ and $\alpha \colon V_2 \to M_1$, and put $A_1 = \alpha^{-1}(U_1)$.

1. $\mathrm{Bad}(V_2) \subseteq \pi^{-1}(\mathrm{Bad}(M_0))$, and $\mathrm{Bad}(A_1) = \mathrm{Bad}(V_2) \cap A_1 = \operatorname{Sing}(V_2) \cap A_1$.
2. Assume that $F_1$ is a finite set of closed points of $M_1$, and let $t \in F_1$. The model of the input $E_t$ of Theorem 12.50.17 is $A_1 \times_{U_1} \operatorname{Spec} \mathcal{O}_{M_1, t}$. Its bad points are its singular points, and they map into $\operatorname{Sing}(A_1) \subseteq \pi^{-1}(\mathrm{Bad}(M_0))$.

Status: proved here, given Construction 12.50.6, Theorem 12.50.17, Proposition 12.54.13, Proposition 12.56.1 and (F3).

Lean: none.

*Proof.* 1. By the definition of a choice in the wide sense, $\pi^{-1}(U_0) \subseteq \mathrm{Good}(V_2)$, so $\mathrm{Bad}(V_2) \subseteq \pi^{-1}(M_0 \setminus U_0) = \pi^{-1}(\mathrm{Bad}(M_0))$. The set $A_1$ is open, so its good points are the good points of $V_2$ in it. On $A_1$ the ideal $I \mathcal{O}$ is invertible, because it is invertible on $U_1$ and $\alpha$ is a dominant morphism of integral schemes (Step R2 of the proof of Theorem 12.54.5). So a point of $A_1$ is bad if and only if it is singular.

2. In the notation of Theorem 12.50.17, the model of $E_t$ is $A^\circ \times_{U_1^\circ} \operatorname{Spec} \mathcal{O}_{U_1^\circ, t}$, with $A^\circ = \mathrm{Bl}_{\mathcal{K}^\circ} U_1^\circ$. By (F3), $A^\circ \times_{X^\circ} X_s = \mathrm{Bl}_{\mathcal{K}} U_1 = A_1$. The point $t$ lies over $s$, so $\operatorname{Spec} \mathcal{O}_{U_1^\circ, t} \to U_1^\circ$ factors through $U_1$, and $\mathcal{O}_{U_1^\circ, t} = \mathcal{O}_{M_1, t}$. This gives the first claim. The input $E_t$ is a blowup input (Proposition 12.54.13, part 2), so its bad points are its singular points (Proposition 12.56.1). Its local rings are local rings of $A_1$, by flat base change along a localization. So a singular point of the model maps to a singular point of $A_1$, and part 1 ends the proof. $\square$

In the proof of Theorem 12.50.5, part 1, the pairs are $(W_j, M_{j+1})$. So in Construction 12.50.6 the model $M_0 = W_j$ is the model patched so far, and it is a witness of $\mathrm{LU}^{\rm rel}_{\rm bl}$ only at the first pair. Lemma 12.56.18 says that the bad points of the children lie over the bad locus of this first model of the pair.

**Remark 12.56.19 (a heuristic on fixed supplies).** A witness $M_\nu$ of $\mathrm{LU}^{\rm rel}_{\rm bl}$ is good at one valuation, and nothing in its definition controls its bad locus elsewhere. By Lemma 12.56.18 the children inherit this bad locus. So for a fixed supply $S$ we expect that an invariant read off the germs of $Y$, or of a fixed auxiliary model, can drop along $\sigma_S$ only if the witnesses of $S$ come with a bound on their bad points. We do not claim this. For free witnesses the claim is false: the witness $M_\nu = R$ of Theorem 12.56.7, part 2, has $\mathrm{Bad}(R) = \emptyset$, and the constant invariant of Proposition 12.56.10 satisfies the axioms. The converse also fails: in the supply of Construction 12.58.9 each witness has exactly one bad point, of the same type as the bad point of the input, and the tree is infinite (Proposition 12.58.20).

Status: a heuristic, with no claim.

Lean: none.

### Sections and dimension

One may hope to reach a 4-dimensional input through a hypersurface section of dimension 3, where [CP19] applies. Only one direction of such a transfer is easy.

**Lemma 12.56.20 (a regular Cartier divisor forces regularity).** Let $Y$ be a Noetherian scheme, let $D \subseteq Y$ be an effective Cartier divisor, and let $y \in D$. If $D$ is regular at $y$, then $Y$ is regular at $y$.

Status: proved here.

Lean: none.

*Proof.* Put $B = \mathcal{O}_{Y, y}$ with maximal ideal $\mathfrak{m}$, $d = \dim B$, and let $h \in \mathfrak{m}$ be a local equation of $D$. It is a nonzerodivisor, so it lies in no minimal prime of $B$, since the minimal primes are associated primes. Let $\mathfrak{p} \supseteq hB$ be prime. Then $\mathfrak{p}$ is not minimal, so its height is at least 1, and $\dim B / \mathfrak{p} \le d - 1$. So $e = \dim B / hB \le d - 1$. The ring $B / hB = \mathcal{O}_{D, y}$ is regular, so $\mathfrak{m} / hB$ is generated by $e$ elements. Their lifts and $h$ generate $\mathfrak{m}$, so $\mathfrak{m}$ is generated by $e + 1 \le d$ elements. The maximal ideal of a local ring of dimension $d$ needs at least $d$ generators, so it needs exactly $d$, and $B$ is regular. $\square$

The converse transfer fails in three ways. First, a centre that is permissible for a section need not be permissible for $Y$, and the Hilbert-Samuel strata of the two schemes differ. Second, after a blowup, new bad points of $Y$ can lie off the strict transform of the section, where Lemma 12.56.20 gives nothing. Third, a section that sees the singularity, a hypersurface of maximal contact, does not exist in general in characteristic $p$. Narasimhan showed that in characteristic 2 the equimultiple locus of $x^2 + y z^3 + z w^3 + y^7 w$ is not contained in any regular hypersurface [Nar83], and Section 14 of arXiv:0905.2191v2 shows the failure of maximal contact for surfaces [CJS20]. The method of Jung, a finite projection to a regular base, would need an embedded resolution of a 3-dimensional hypersurface in a regular 4-fold and a resolution of a possibly wild cover in dimension 4. Both are open in characteristic $p$. This last sentence is our assessment.

**Lemma 12.56.21 (the residual problem is 4-dimensional).** Let $(X', J, t, Y)$ be a blowup input, with $B = \mathcal{O}_{X', t}$.

1. A point $y \in Y_t$ is a closed point of $Y$ if and only if $\dim \mathcal{O}_{Y, y} = 4$. So every bad point $y$ of $Y$ that is not closed has $\dim \mathcal{O}_{Y, y} \le 3$.
2. Steps R0, R1, R3, R4 and R5 of the proof of Theorem 12.54.5, run with $Y$ in place of $V_2$, with $B$ in place of $A$, and with $A_P = P$, give a projective birational morphism $h \colon Y^+ \to Y$ with $Y^+$ integral and normal, $h$ an isomorphism over $\operatorname{Reg}(Y)$, and $h(\operatorname{Sing} Y^+)$ a finite set of closed points of $Y$. Then $(X', J, t, Y^+)$ is an input over $Y$.
3. If $\operatorname{Sing}(Y^+) \ne \emptyset$, then every projective birational morphism $g \colon Y' \to Y^+$ with $Y'$ integral and regular has a fibre of positive dimension.

Status: part 1 is proved here, given Lemma 12.54.3 and Proposition 12.56.1. Part 2 is proved here, given the proof of Theorem 12.54.5, so it rests on Theorem 12.35.1 and on the sketched clause 2 of [CP19, Theorem 1.1]. Part 3 is proved here, given [Har, Chapter III, Exercise 11.2].

Lean: none.

*Proof.* 1. The ring $B$ is a regular local ring of dimension 4 and a localization of a finitely generated $k$-algebra, and $Y$ is integral of finite type over $\operatorname{Spec} B$ with function field $K$. So Lemma 12.54.3 holds with $B$ in place of $A$: $\dim \mathcal{O}_{Y, y} = 4 - \dim \overline{\{y\}}$, with the closure in $Y_t$. The fibre $Y_t$ is closed in $Y$, so $y$ is closed in $Y$ if and only if it is closed in $Y_t$, that is, if and only if $\dim \overline{\{y\}} = 0$. The bad points lie in $Y_t$ by Proposition 12.56.1.

2. The proof of Theorem 12.54.5 uses about $V_2$ only that it is integral and projective over $\operatorname{Spec} A$, with $V_2^*$ regular, together with the set $A_P$ and its map to $U_1$ in Step R2 and in the last paragraph. With $A_P = P$ we do not need Step R2, because Proposition 12.56.1 already gives $\mathrm{Bad} = \operatorname{Sing}$ on $Y$. Step R5 then shows that $B^+ = h_P(\operatorname{Sing} P^+)$ is a finite set of closed points of $P$, and $h = \rho h_P$ maps $\operatorname{Sing}(Y^+)$ onto the finite set $\rho(B^+)$ of closed points of $Y$. The morphism $h$ is an isomorphism over $\operatorname{Reg}(Y) \supseteq Y^*$, so $Y^+ \to X'_t$ satisfies (H1) and (H2), and $(X', J, t, Y^+)$ is an input over $Y$.

3. Assume that every fibre of $g$ is finite. Then $g$ is proper and quasi-finite, so it is finite [Har, Chapter III, Exercise 11.2]. A finite birational morphism from an integral scheme onto a normal integral scheme is an isomorphism, since the ring of an affine open set of $Y'$ is integral over that of $Y^+$ and has the same fraction field. So $Y^+ \cong Y'$ is regular, which contradicts $\operatorname{Sing}(Y^+) \ne \emptyset$. $\square$

So after [CP19] the residual problem of a blowup input is the resolution of finitely many isolated closed singular points of an excellent scheme of dimension 4, with nothing changed elsewhere, and with exceptional fibres of positive dimension. This is a genuinely 4-dimensional problem.

### Recent literature

**Remark 12.56.22 (recent work on dimension 4 and positive characteristic).**

1. Narasimhan's example [Nar83], quoted after Lemma 12.56.20, rules out hypersurfaces of maximal contact in characteristic 2. With the examples of Moh and of Hauser on the increase of the residual order [Hau10], it shows that the invariant of characteristic 0 fails descent in characteristic $p$.
2. Bérczi [Ber26] uses the search program AlphaEvolve to find lexicographic ranking functions for canonical blowups. He reports a ranking with descent after a bounded delay, in characteristic 3, on a benchmark of 4-dimensional hypersurfaces, and states the result as two conjectures. The work is experimental. A descent after a bounded delay is the shape that Example 12.50.26 asks for, so such a ranking is a candidate input for $\mathrm{N3c}^{\rm can}(K)$.
3. Castillo-Duarte-Leyton-Álvarez-Liendo [CDLL26] show that iterated Nash blowups do not resolve singularities in dimension 4 and higher, over an algebraically closed field of any characteristic. So Nash iteration is not a candidate rule.
4. The preprint arXiv:2608.20066 of Tian, listed only under math.GM, version 1 of 20 August 2026, of 798 pages, claims canonical resolution of singularities over perfect fields of characteristic $p$ in every dimension. It is not refereed. Its abstract presents the realization of its termination certificate only as "formulated". If it were correct, it would bear on Target T8 only for perfect $k$. This section does not use it for any statement or node.

Status: a summary of the cited works. Parts 2 and 4 describe claims that are not refereed and that this section does not use.

Lean: none.

### What remains

**Problem 12.56.23 (the content of node N3c).** Let $k$ be a field of characteristic $p > 0$, and let $K/k$ be a function field of transcendence degree 4.

1. *The canonical form.* Prove $\mathrm{N3c}^{\rm can}(K)$, with a precise form of clause (b) of Definition 12.56.11. Test candidate rules first on Example 12.50.26, on Example 12.54.11 and on Example 12.56.6.
2. *The canonical sequence.* Prove $\mathrm{Seq}^{\rm Sing}(K)$, for instance by proving that the canonical resolution sequence of [CJS20, Remark 5.29] terminates on the schemes of Definition 12.36.2. This needs the cases (a) and (b) of Remark 12.56.14, part 4, and the control of centres in (c). Section 12.63 treats the double points $Y_1 Y_2 + G$ of Problem 12.59.16, a class of case (a), with partial results and an open first phase.
3. *The fixed-supply form.* Give a precise definition of a named supply, and prove $\mathrm{N3c}^{\rm fix}(K, S)$ for one. A smaller first step is a single example of a non-good input with a named supply whose $E$-tree has height at least 2 and is shown to be finite.

Status: open.

Lean: none.

### Exercises

1. In the proof of Proposition 12.56.2, show directly that $s$ lies in the non-invertible locus of $J = I J_0$. Hint: if $J \mathcal{O}_{X, s}$ is principal and nonzero, Lemma 12.50.1, part 1, makes $I \mathcal{O}_{X, s}$ principal, and $s \in Z$.
2. Let $\mathbf{Y} \notin \mathcal{C}_0$ have a strategy reduction with no descendants. Compute $h(\mathbf{Y})$ with the height of the tree and with the function of Remark 12.56.8. Hint: the tree is one node, so its height is 0, while $1 + \max \emptyset = 1$.
3. In Example 12.56.6, write down the chart of $Y$ where $y$ generates $J$, and find its singular locus. Hint: put $x = a y$, $z = c y$ and $w^2 = u y$; the singular locus is $\{y = w = u = 0\}$.
4. Show that the constant invariant of the proof of Proposition 12.56.10 satisfies the weak form of (A3) for every choice of auxiliary model. Hint: a constant is a function of any data.
5. Let $C = V(y^2 - x^3) \subseteq \mathbb{A}^2_k$. Show that $C$ is an effective Cartier divisor in a regular scheme and that $C$ is not regular at the origin. Conclude that the converse of Lemma 12.56.20 fails. Hint: the maximal ideal of $\mathcal{O}_{C, 0}$ needs the two generators $x$ and $y$, and $\dim \mathcal{O}_{C, 0} = 1$.
6. Let $V$ be a projective variety over $k$ with function field $k(x_1, \dots, x_4)$, and let $\Gamma$ be the closure of the graph of a birational map $\mathbb{P}^4_k \dashrightarrow V$. Show that both projections from $\Gamma$ are projective and birational. Hint: $\Gamma$ is closed in $\mathbb{P}^4_k \times_k V$, and the map is an isomorphism on a dense open set.
7. Let $Y$ be a Noetherian scheme and $F \subseteq Y$ a nonempty closed set. Show that $F$ contains a closed point of $Y$. Hint: take a minimal nonempty closed subset $Z \subseteq F$. Every point of $Z$ has closure $Z$, so every point of $Z$ is its generic point, and $Z$ is one point.

### What this section does not prove

- It does not prove $P(K)$, in any of its forms.
- It does not prove $\mathrm{N3c}^{\rm can}(K)$, $\mathrm{N3c}^{\rm fix}(K, S)$ or $\mathrm{Seq}^{\rm Sing}(K)$, and it does not decide whether $P(K)$ implies the first two.
- It does not prove that the canonical strategy of [CJS20] terminates in dimension 4.
- It does not prove that weak resolution of rational projective 4-folds is open in characteristic $p$. That label rests on [Hau10] and our reading.
- It does not prove the heuristics of Remarks 12.56.5, part 3, and 12.56.19.
- It does not remove the dependence of Theorems 12.50.19 and 12.54.5, and of Lemma 12.56.21, part 2, on clause 2 of [CP19, Theorem 1.1].
- It uses nothing from arXiv:2608.20066.
- Nothing in this section is in Lean.

### Status

- Proposition 12.56.1: proved here.
- Proposition 12.56.2: proved here, given Corollary 12.32.14, Lemma 12.50.1, Lemma 12.36.1 and Proposition 12.36.3.
- Theorem 12.56.3: proved here, given Proposition 12.36.3, Proposition 12.50.11 and Theorem 12.54.12, with the results that Theorem 12.54.12 cites.
- Proposition 12.56.4: proved here, given Remark 12.32.21, Definition 12.50.3, Lemma 12.50.1, (F1) and (F2).
- Remark 12.56.5: parts 1 and 2 are proved here; part 3 is a heuristic.
- Example 12.56.6: proved here.
- Theorem 12.56.7: proved here, given Theorems 12.50.5, 12.50.19 and 12.54.12. Part 1 rests on Theorem 12.35.1 through Theorem 12.50.19.
- Remark 12.56.8: proved here. It corrects the proof of Proposition 12.50.24.
- Proposition 12.56.9: proved here, given Proposition 12.54.13 and Theorem 12.54.12.
- Proposition 12.56.10: proved here, given Theorem 12.50.23 and Theorem 12.56.3.
- Definition 12.56.11: definition, with two informal clauses.
- Proposition 12.56.12: proved here; the converses are open.
- Proposition 12.56.13: proved here, given Proposition 12.36.3 and Theorem 12.56.3.
- Remark 12.56.14: a summary of [CJS20], with the numbering of arXiv:0905.2191v2; one item is our assessment.
- Proposition 12.56.15: proved here, given Corollary 12.32.14 and Lemma 12.46.3.
- Corollary 12.56.16: proved here, given Theorem 12.54.14, arrows 4 to 9.
- Remark 12.56.17: a summary.
- Lemma 12.56.18: proved here.
- Remark 12.56.19: a heuristic.
- Lemma 12.56.20: proved here.
- Lemma 12.56.21: parts 1 and 3 are proved here; part 2 is proved here, given the proof of Theorem 12.54.5, so it rests on the sketched clause 2 of [CP19, Theorem 1.1].
- Remark 12.56.22: a summary of cited works.
- Problem 12.56.23: open.
- The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts. While we wrote this section we made these corrections to the note. (1) The direction from $\mathrm{N3c}(K)$ to $P(K)$ is proved by direct induction on the finite tree, and the height function in the proof of Proposition 12.50.24 is corrected (Remark 12.56.8). (2) $\mathrm{N3c}(K)$ alone implies $\mathrm{N2}^{\rm bl}(K)$, so the second hypothesis of Theorem 12.54.14 is redundant. (3) The note said that the axioms with the locality axiom (A3) carry the content of node N3c. They do not, as long as (A5) is existential (Proposition 12.56.10); the content needs restricted choices (Definition 12.56.11). (4) In Lemma 12.56.18 the first model of a pair is the model $W_j$ patched so far, and the lemma holds for every choice in the wide sense, so for $V_2^{\rm bl}$. (5) The proof of Proposition 12.56.4 shows why $W \to Y$ is projective. (6) The items (a) and (b) of Remark 12.56.14 are obstructions to the proof of [CJS20], not known failures; maximal contact is treated in Section 14 of arXiv v2, not in an appendix; item (c) is our assessment. (7) The polynomial of Narasimhan is $x^2 + y z^3 + z w^3 + y^7 w$. (8) A conjectural statement that some strategy $\sigma^E$ has an infinite tree, the converse half of the heuristic of Remark 12.56.19, and a table of sources against the axioms are left out. The first two are now proved in Section 12.58 (Propositions 12.58.19 and 12.58.20).
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

Theorem 12.56.7 and Propositions 12.56.9 and 12.56.10 rest on one observation: the statements $\mathrm{LU}^{\rm rel}_{\rm bl}$, $\mathrm{SP}^{\rm w}$ and (A5) are existential, so a repair can serve as the witness everywhere. Hironaka's proof in characteristic 0 and the canonical strategy of [CJS20] have content because their invariant determines the next blowup. Definition 12.56.11 asks for this property in the setting of Section 12.50.

- [Stacks] The Stacks Project Authors, The Stacks Project. Used: Tag 080L (admissible blowups compose, (F2)) in Proposition 12.56.4, Tag 0805 (blowup and flat base change, (F3)) in the Conventions, Example 12.56.6 and Lemma 12.56.18, and Tag 0C4P (composites of projective morphisms) in Proposition 12.56.13.
- [Har] R. Hartshorne, Algebraic Geometry, Graduate Texts in Mathematics 52, Springer, 1977. Used: Chapter II, Proposition 7.14 (the universal property of the blowup) in Propositions 12.56.4 and 12.56.15, Exercises 4.8 and 4.9 (projective morphisms) in Propositions 12.56.2, 12.56.4 and 12.56.15, and Chapter III, Exercise 11.2 (proper and quasi-finite implies finite) in Lemma 12.56.21.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge Studies in Advanced Mathematics 8, Cambridge University Press, 1986. Used: Section 5 (dimension of finitely generated domains over a field) in Example 12.56.6.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv:1412.0868v2. Used: through Theorem 12.35.1, in Theorem 12.56.7 and Lemma 12.56.21. Clause 2 of Theorem 1.1 is proved there only by a sketch.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: Invariants and Strategy. Application to Dimension 2, Lecture Notes in Mathematics 2270, Springer, 2020, arXiv:0905.2191. Used: Theorem 0.1, Theorem 2.14, Theorem 5.28, Remark 5.29, Proposition 5.31, Theorems 5.35, 5.40 and 15.3, Corollary 5.37, and Section 14, in the numbering of arXiv:0905.2191v2, in Remark 12.56.14 and after Lemma 12.56.20.
- [Hau10] H. Hauser, On the problem of resolution of singularities in positive characteristic (Or: A proof we are still waiting for), Bull. Amer. Math. Soc. 47 (2010), 1-30. Used: for the open status in Proposition 12.56.15 and for the failure of the invariant of characteristic 0 in Remark 12.56.22.
- [Nar83] R. Narasimhan, Hyperplanarity of the equimultiple locus, Proc. Amer. Math. Soc. 87 (1983), 403-408. Used: the example after Lemma 12.56.20.
- [Ber26] G. Bérczi, Evolving ranking functions for canonical blow-ups in positive characteristic, arXiv:2602.06553, 2026. Not refereed. Used: in Remark 12.56.22, as a candidate input only.
- [CDLL26] Castillo-Duarte-Leyton-Álvarez-Liendo, Nash blowup fails to resolve singularities in dimensions four and higher, Ann. of Math. 203 (2026), arXiv:2409.19767. Used: in Remark 12.56.22.
