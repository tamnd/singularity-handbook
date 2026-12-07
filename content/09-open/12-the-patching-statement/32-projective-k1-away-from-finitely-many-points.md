---
title: Projective K1 away from finitely many points
nodes: [SG000000BV, SG000000CC, SG000000CD, SG000000CE, SG0000001J]
sources: [CP19, CPS26, CJS20, Lip78, Har, Mat, Stacks, EGA4]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Projective K1 away from finitely many points

Corollary 12.16.4 proves K1 away from finitely many closed points, but with a proper morphism. Its proof uses the compactification theorem of Nagata, and K1 asks for a projective morphism. Corollary 12.16.35 reduces K1 to two inputs: a projective model $W_0$ with $I \mathcal{O}_{W_0}$ invertible and $\operatorname{Sing} W_0$ finite, and a formal resolution of the isolated singular points of $W_0$. The first input is open, and Remark 12.16.35 (2) explains why Corollary 12.16.4 does not give it: the fibre of the model over a bad point can have positive dimension.

In this section we prove the projective form of Corollary 12.16.4 and use it to put the whole open content of K1 at finitely many closed points. The main results are these.

1. Theorem 12.32.17 (Theorem A). Let $X$ be an integral regular quasi-projective 4-fold over any field. Then there is a projective birational $\sigma \colon W \to X$, an isomorphism over the invertible locus of $I$, with $I \mathcal{O}_W$ invertible and $W$ regular over the complement of a finite set $F$ of closed points of the non-invertible locus $Z$.
2. Theorem 12.32.15 (Theorem R, the regular replay). A given global model that is good away from a closed set $B$ of dimension at most 1 can be changed over $B$ only, so that the new model is good away from a finite subset of $B \cap Z$.
3. Lemma 12.32.13 (Lemma B, the relative projective extension). A projective repair over a semilocal scheme extends to a projective repair of a global model, without a change over a given open set.
4. Theorem 12.32.22 (Theorem C). K1 follows from a local problem at closed points, $\mathrm{RelPrinc}_{4,\rm closed}$ (Definition 12.32.20).

The idea is simple. A model that is good over the generic points of the 2-dimensional components of $Z$ is good away from a set $B$ of dimension at most 1. Over the generic points $\eta_i$ of the curves in $B$ we have a regular semilocal scheme $S$ of dimension 3. There the theorem of Cossart and Piltant [CP19, Proposition 4.4] gives a principalization. But we must not change the model over the punctured scheme $S^* = S \setminus \{\eta_i\}$, where it is already good. The replay lemma (Lemma 12.32.11) shows that the procedure of [CP19] reproduces the given model over $S^*$ exactly. This is possible because over $S^*$ the model is a sequence of blowups of reduced closed points of local dimension 2 (Corollary 12.32.9), and [CP19] puts its centers in the locus where the ideal is not principal. Lemma B then spreads the repair over $S$ to a global projective model. What is left is a finite set of closed points.

The second half of the section has three parts. First, we turn the toric procedures of Sections 12.25 to 12.28 into inputs of Theorem R (Proposition 12.32.29), and we assemble chart procedures without any condition on the overlaps (Proposition 12.32.31). Second, we study the snc clause of Conjecture 12.16.37: the first step keeps it (Proposition 12.32.37), the replay with [CP19] keeps it only off the bad curves (Proposition 12.32.38), and the missing statement is Question 12.32.40. Third, we compare Theorem C with Corollary 12.16.35 (Remark 12.32.46).

We say which parts are proved and which parts use citations. All the proofs in this section are by hand, and no item depends on a computer. The external inputs are [CP19, Proposition 4.4], through Theorem 12.21.2 (the direct quotation is Theorem 12.21.2; Proposition 12.16.9 uses it), the resolution of excellent surfaces of Lipman, through Theorem 12.5.7, the factorization of birational morphisms of regular surfaces [Stacks, Tag 0C5R], and standard facts from [Har], [Mat], [EGA4] and [Stacks]. Lemma 12.32.42, Theorem 12.32.43, Theorem 12.32.44 and Corollary 12.32.45 are conditional on the unrefereed preprint [CPS26] (see Remark 12.29.27). They are in a separate subsection with this title, and no other result depends on them.

### Conventions

Throughout, $k$ is a field, $X$ is an integral regular quasi-projective scheme of dimension 4 over $k$, and $I \subseteq \mathcal{O}_X$ is a nonzero coherent ideal. Write $I = \mathcal{O}_X(-D) I'$ as in Lemma 12.7.9. The proof of Lemma 12.7.9 uses only that the local rings of $X$ are factorial, so it holds over any field [Mat, Theorem 20.3]. We put $U = \operatorname{Inv}(I) = X \setminus V(I')$, the locus where $I$ is invertible, and $Z = V(I') = X \setminus U$. A point of height $h$ is a point $x$ with $\dim \mathcal{O}_{X, x} = h$. By K1 for $(X, I)$ we mean the conclusion of Definition 12.7.10, part 1, over the field $k$: a projective birational $\sigma \colon W \to X$ with $W$ regular, $\sigma$ an isomorphism over $U$, and $I \mathcal{O}_W$ invertible. Definition 12.7.10 is stated for an algebraically closed field. Most results of this section hold over any field, and we say so in each statement.

A model of $X$ is a projective birational morphism $\pi \colon Y \to X$ with $Y$ integral. Every model is of finite type over $k$, so it is excellent. A morphism is *projective* in the sense of Hartshorne: it is a closed immersion into some $\mathbb{P}^m_Y$ followed by the projection, as in Section 12.7. Blowup commutes with flat base change, and in particular with localization [Stacks, Tag 0805]. For a point $x \in X$ we put $X_x = \operatorname{Spec} \mathcal{O}_{X, x}$ and $Y_x = Y \times_X X_x$.

**Definition 12.32.1 (good points and the bad image).** Let $\pi \colon Y \to X$ be a model. The model is *good at* a point $y \in Y$ if $Y$ is regular at $y$ and $I \mathcal{O}_{Y, y}$ is principal. It is *good over* a point $x \in X$ if it is good at every point of $\pi^{-1}(x)$, and good over a set if it is good over each point of the set. The *bad image* of $Y$ is
$$B(Y) = \pi\bigl(\operatorname{Sing} Y \cup (Y \setminus \operatorname{Inv}(I \mathcal{O}_Y))\bigr). \tag{12.32.1}$$

**Lemma 12.32.2 (basic facts).** Let $\pi \colon Y \to X$ be a model.

1. $Z$ contains no point of height at most 1. So $\dim Z \le 2$, and $Z$ has codimension at least 2.
2. $B(Y)$ is closed in $X$, and $Y$ is good over $X \setminus B(Y)$. If $\pi$ is an isomorphism over $U$, then $B(Y) \subseteq Z$.
3. (Dimension formula.) Let $y \in Y$ and $x = \pi(y)$. Then $\operatorname{ht}(y) + \operatorname{trdeg}_{\kappa(x)} \kappa(y) = \operatorname{ht}(x)$. In particular $\operatorname{ht}(y) \le \operatorname{ht}(x)$, with equality if $y$ is a closed point of the fibre over $x$.

Lean: none.

Status: proved here.

*Proof.* Part 1. At a point of height 0 or 1 the local ring of $X$ is a field or a discrete valuation ring, so every nonzero ideal is principal there.

Part 2. The scheme $Y$ is excellent, so $\operatorname{Sing} Y$ is closed. The set where a coherent ideal is not invertible is closed. The morphism $\pi$ is proper, so the image of a closed set is closed. If $\pi$ is an isomorphism over $U$, then over $U$ the model is $U$, which is regular, and $I$ is invertible there. So $B(Y) \cap U = \emptyset$.

Part 3. The ring $\mathcal{O}_{X, x}$ is regular, so it is universally catenary, and the local map $\mathcal{O}_{X, x} \to \mathcal{O}_{Y, y}$ is essentially of finite type and induces an isomorphism of fraction fields. The dimension formula holds with equality [Stacks, Tag 02JU]. A closed point of the fibre has $\operatorname{trdeg}_{\kappa(x)} \kappa(y) = 0$. $\square$

We use the theorem of Cossart and Piltant in the strong form that Theorem 12.21.2 quotes from [CP19, Proposition 4.4]: on a regular, Noetherian, irreducible, excellent scheme $M$ of dimension 3 and for a nonzero ideal $K$ on $M$, there is a finite sequence of blowups along regular integral centers, each in the locus where the total transform of $K$ is not locally principal, after which the total transform of $K$ is locally principal. Each intermediate scheme is a blowup of a regular scheme along a regular center, so it is regular. We call such a sequence a *CP sequence for $K$*. We use the numbering of the arXiv version [CP19, arXiv:1412.0868v2], and we did not check it against the printed version.

**Lemma 12.32.3 (CP sequences do not move the principal locus).** Let $M$ be as above, let $K$ be a nonzero ideal on $M$, and let $O \subseteq M$ be an open set on which $K$ is invertible. Then every CP sequence for $K$ is an isomorphism over $O$.

Lean: none.

Status: proved here, given Theorem 12.21.2.

*Proof.* Induction along the sequence. Assume that the first $j$ blowups are isomorphisms over $O$. Then the total transform of $K$ on the preimage of $O$ is $K|_O$, which is invertible. The next center lies in the locus where the total transform is not locally principal, so it does not meet the preimage of $O$, and the next blowup is an isomorphism over $O$. $\square$

### The first step: a model good off a curve

The first step works at the generic points of the 2-dimensional components of $Z$. There the local rings of $X$ are regular of dimension 2, and principalization in dimension 2 is classical. We need it in a form where each center is a closed point in the locus where the transform is not principal.

**Lemma 12.32.4 (principalization on a regular local scheme of dimension 2).** Let $A$ be an excellent regular local ring of dimension 2, and let $K \subseteq A$ be a nonzero ideal. Put $T_0 = \operatorname{Spec} A$. Then there is a finite sequence $T_n \to \dots \to T_0$, where $T_{j+1}$ is the blowup of $T_j$ along the finite set $N_j$ of points of $T_j$ at which $K \mathcal{O}_{T_j}$ is not principal, with its reduced structure, such that $K \mathcal{O}_{T_n}$ is invertible. Each $T_j$ is regular of dimension 2, and each point of $N_j$ is a closed point of $T_j$ over the closed point of $T_0$.

Lean: none.

Status: proved here, given Theorem 12.5.7 and [Stacks, Tag 0C5R].

*Proof.* Step 1 (a dominating regular model). The blowup $\operatorname{Bl}_K T_0$ is integral, excellent and of dimension 2. By Theorem 12.5.7 (Lipman) it has a resolution, that is, a proper birational morphism $T' \to \operatorname{Bl}_K T_0$ with $T'$ regular. Then $K \mathcal{O}_{T'}$ is invertible, because $K \mathcal{O}_{\operatorname{Bl}_K T_0}$ is invertible and $T'$ is integral.

Step 2 (the sets $N_j$). Assume that $T_j$ is regular of dimension 2, that $T_j \to T_0$ is a composite of blowups of closed points over the closed point of $T_0$, and that $T' \to T_0$ factors through a proper birational morphism $T' \to T_j$. The points of $T_j$ of height at most 1 have a field or a discrete valuation ring as local ring, so $N_j$ consists of points of height 2, which are closed points. The morphism $T_j \to T_0$ is an isomorphism over the punctured spectrum, where $K$ is principal, so $N_j$ lies over the closed point of $T_0$. The set $N_j$ is closed, because the locus where a coherent ideal is not invertible is closed. A closed subset of a Noetherian scheme whose points are all closed is finite, because its irreducible components are points. So $N_j$ is finite, and $T_{j+1} = \operatorname{Bl}_{N_j} T_j$ is regular of dimension 2, as the blowup of a regular scheme along a finite set of closed points, which is a regular center.

Step 3 (the factorization). By [Stacks, Tag 0C5R], the proper birational morphism $T' \to T_j$ of regular schemes of dimension 2 is a composite of blowups of closed points. Let $q \in N_j$. The morphism $T' \to T_j$ is not an isomorphism over $q$, because $K$ is principal on $T'$ and not at $q$. So some center of the factorization lies over $q$. The first such center is $q$ itself, because a point over $q$ other than $q$ appears only after $q$ has been blown up. Blowups of distinct closed points commute, so $T' \to T_j$ factors through $T_{j+1}$, and the number of blowups in the factorization of $T' \to T_{j+1}$ is the number for $T' \to T_j$ minus $|N_j|$. (This number is the number of exceptional prime divisors of $T' \to T_j$, so it does not depend on the factorization.)

Step 4 (the end). By Step 3 the number of exceptional prime divisors of $T' \to T_j$ drops by at least 1 at each step while $N_j \ne \emptyset$. So $N_n = \emptyset$ for some $n$, that is, $K \mathcal{O}_{T_n}$ is invertible. $\square$

We do not use Theorem 12.5.5 here, because it is stated for models of function fields of transcendence degree 2, and $\mathcal{O}_{X, \xi}$ is not of this kind.

**Proposition 12.32.5 (the first step).** Let $\xi_1, \dots, \xi_m$ be the generic points of the 2-dimensional components of $Z$. There is a model $\pi \colon Y \to X$ with these properties.

1. $Y = Y_N \to Y_{N-1} \to \dots \to Y_0 = X$ is a composite of blowups $Y_{j+1} = \operatorname{Bl}_{Z_j} Y_j$ along integral closed subschemes $Z_j$ of codimension 2.
2. Each $Z_j$ lies in the locus where $I \mathcal{O}_{Y_j}$ is not invertible, and its image in $X$ is the closure $D_a$ of one $\xi_a$.
3. $\pi$ is projective, and it is an isomorphism over $U$.
4. $Y$ is good over each $\xi_a$.
5. The bad image $B = B(Y)$ lies in $Z$ and contains no point of height at most 2. So $\dim B \le 1$.

Lean: none.

Status: proved here, given Lemma 12.32.4.

*Proof.* Each $\mathcal{O}_{X, \xi_a}$ is an excellent regular local ring of dimension 2, because $\xi_a$ has height 2. Lemma 12.32.4 gives a sequence of blowups of finite sets of closed points of $X_{\xi_a}$. We write it as a sequence of blowups of single closed points: blowups of distinct closed points commute, so we can blow up the points of $N_j$ one at a time.

Assume that $Y_j \to X$ is built, and that for each $a$ the scheme $Y_j \times_X X_{\xi_a}$ is a stage of the local sequence at $\xi_a$. Let $q$ be the next local center, a closed point of $Y_j \times_X X_{\xi_a}$ for one $a$. Let $Z_j$ be the closure of $q$ in $Y_j$, with its reduced structure. It is integral.

(i) $Z_j \times_X X_{\xi_a} = \{q\}$ as reduced schemes. The image of $Z_j$ in $X$ lies in $D_a$, because $q$ lies over $\xi_a$ and the image is closed. The only point of $D_a$ in $X_{\xi_a}$ is $\xi_a$. So $Z_j \times_X X_{\xi_a}$ is the closure of $q$ in the fibre over $\xi_a$, which is $\{q\}$, because $q$ is closed there. A localization of a reduced scheme is reduced. So the image of $Z_j$ is $D_a$, and $Z_j$ has codimension 2 in $Y_j$, by Lemma 12.32.2, part 3, applied to $q$.

(ii) $Z_j$ does not meet $Y_j \times_X X_{\xi_b}$ for $b \ne a$, because $\xi_b \notin D_a$.

(iii) The set where $I \mathcal{O}_{Y_j}$ is not invertible is closed and contains $q$, so it contains $Z_j$. In particular $Z_j$ lies over $Z$.

By [Stacks, Tag 0805], $Y_{j+1} \times_X X_{\xi_a}$ is the next stage of the local sequence at $\xi_a$, and nothing changes over $X_{\xi_b}$ for $b \ne a$. We do this for every local center at every $\xi_a$. The result is the model of parts 1 and 2. A blowup of a coherent ideal on a quasi-projective scheme is projective [Har, Chapter II, Proposition 7.16], and a composite of projective morphisms to a quasi-projective scheme is projective [Har, Chapter II, Exercise 4.9]. Each center lies over $Z$, so each step is an isomorphism over $U$. This gives part 3.

Part 4. A point of $Y$ over $\xi_a$ lies in $Y \times_X X_{\xi_a} = T_n$, which is regular with $I \mathcal{O}_{T_n}$ invertible.

Part 5. By part 3 and Lemma 12.32.2, part 2, $B$ is closed and lies in $Z$. A point of $Z$ of height 2 is one of the $\xi_a$, by Lemma 12.32.2, part 1, and $Y$ is good over it by part 4. So $B$ contains no point of height at most 2, and $\dim B \le 4 - 3 = 1$. $\square$

**Example 12.32.6 (a model from the first step).** Let $X = \mathbb{A}^4_k$ with coordinates $x, y, z, w$, and let $I = (x, \ y^2 - z^3)$. The ring $k[x, y, z, w] / I = k[y, z, w] / (y^2 - z^3)$ is a domain, so $Z = \Sigma := V(x, y^2 - z^3)$ is an integral surface, with generic point $\xi$, and $I_\xi$ is the maximal ideal of $\mathcal{O}_{X, \xi}$. Lemma 12.32.4 blows up the closed point of $X_\xi$ once, and the first step gives $Y = \operatorname{Bl}_\Sigma X = \operatorname{Bl}_I X$, on which $I$ is invertible. The surface $\Sigma$ is singular along the $w$-axis. The blowup has two charts. In the chart where $y^2 - z^3$ generates, $x = (y^2 - z^3) s$, and the chart is the graph of a function, so it is smooth. In the chart where $x$ generates, $Y$ is the hypersurface $y^2 - z^3 = x t$ in $\mathbb{A}^5$ with coordinates $x, y, z, w, t$. Its partial derivatives are $-t$, $2 y$, $-3 z^2$, $0$ and $-x$. They vanish with the equation exactly on the line $x = y = z = t = 0$, in every characteristic: in characteristic 2 the equation gives $y = 0$, and in characteristic 3 it gives $z = 0$. So $\operatorname{Sing} Y$ is a line over the $w$-axis, $I \mathcal{O}_Y$ is invertible, and $B(Y)$ is the $w$-axis. The center $\Sigma$ is integral but not regular, and the bad image still has dimension 1, as Proposition 12.32.5 says.

### Centers over the punctured semilocal 3-fold

Let $B \subseteq X$ be closed with $\dim B \le 1$. Let $C_1, \dots, C_r$ be the 1-dimensional irreducible components of $B$, with generic points $\eta_1, \dots, \eta_r$. Finitely many points of the quasi-projective scheme $X$ lie in one affine open set, so the semilocalization
$$S = \operatorname{Spec} \mathcal{O}_{X, \{\eta_1, \dots, \eta_r\}} \tag{12.32.2}$$
exists. It is the intersection of the open sets that contain all the $\eta_i$, it is affine, and its points are the generalizations of the $\eta_i$. Put $S^* = S \setminus \{\eta_1, \dots, \eta_r\}$, an open subscheme of $S$.

**Lemma 12.32.7 (the semilocal 3-fold).** In this setting:

1. $S$ is regular, excellent, integral and of dimension 3, and its closed points are the $\eta_i$.
2. Every point of $S^*$ has height at most 2 in $X$, and a point of $S^*$ of height 2 is closed in $S^*$.
3. $S \times_X (X \setminus B) = S^*$.

Lean: none.

Status: proved here.

*Proof.* Part 1. $S$ is a localization of a regular excellent integral scheme. Each $\eta_i$ has height 3, because $C_i$ is a curve in a 4-fold of finite type over $k$, and no $\eta_i$ is a generalization of another, because the $C_i$ are distinct components.

Part 2. A point of $S$ is a generalization of some $\eta_i$, so its height is at most 3, with equality only for $\eta_i$. The closure in $S$ of a point of height 2 consists of the point and of points of height 3, which are among the $\eta_i$.

Part 3. Let $x \in S$ lie in $B$. Then $x$ is a generalization of some $\eta_i$, and the closure of $x$ is an irreducible closed subset of $B$ that contains $C_i$. Since $C_i$ is a component of $B$, the closure is $C_i$ and $x = \eta_i$. So $S \cap B = \{\eta_1, \dots, \eta_r\}$. $\square$

**Lemma 12.32.8 (centers over $S^*$).** Let $Y_0 = X$ and $Y_{j+1} = \operatorname{Bl}_{Z_j} Y_j$ for $j < n$, where $Z_j \subsetneq Y_j$ is an integral closed subscheme with generic point $\zeta_j$. Let $f_j \colon Y_j \to X$ be the composite. Let $y \in Z_j$ with $\operatorname{ht}(f_j(y)) \le 2$.

1. If $Z_j$ has codimension at least 3 in $Y_j$, this cannot happen.
2. If $Z_j$ has codimension 2, then $y = \zeta_j$, $\operatorname{ht} f_j(\zeta_j) = 2$, and $\kappa(\zeta_j)$ is finite over $\kappa(f_j(\zeta_j))$.

So if $Z_j$ has codimension at least 2, then $Z_j \times_X S^*$ is empty or the reduced point $\operatorname{Spec} \kappa(\zeta_j)$. In the second case $\zeta_j$ is a closed point of $Y_j \times_X S^*$ and $\dim \mathcal{O}_{Y_j, \zeta_j} = 2$.

Lean: none.

Status: proved here.

*Proof.* The scheme $Y_j$ is of finite type over a field, so $\operatorname{ht}(y) \ge \operatorname{ht}(\zeta_j) = \operatorname{codim} Z_j$, with equality only for $y = \zeta_j$. By Lemma 12.32.2, part 3, $\operatorname{ht}(y) \le \operatorname{ht} f_j(y) \le 2$. This excludes codimension at least 3. For codimension 2 it forces $y = \zeta_j$, $\operatorname{ht}(\zeta_j) = 2 = \operatorname{ht} f_j(\zeta_j)$ and $\operatorname{trdeg} = 0$. The field $\kappa(\zeta_j)$ is finitely generated over $\kappa(f_j(\zeta_j))$, so it is finite over it.

The scheme $Z_j \times_X S$ is a localization of the integral scheme $Z_j$, so it is integral, and its local rings are local rings of $Z_j$. By Lemma 12.32.7, part 2, and what we proved, its only possible point over $S^*$ is $\zeta_j$, and $\mathcal{O}_{Z_j, \zeta_j} = \kappa(\zeta_j)$. The point $\zeta_j$ is closed in $Y_j \times_X S^*$, because $Z_j \times_X S^*$ is closed there and has one point. $\square$

**Corollary 12.32.9 (the shape over $S^*$).** In the setting of Lemma 12.32.8, for each $j$ the scheme $Y_j \times_X S^*$ is regular, and $Y_{j+1} \times_X S^* \to Y_j \times_X S^*$ is an isomorphism or the blowup of one reduced closed point of local dimension 2. Centers of codimension 1 are allowed, and they give isomorphisms over $S^*$. The same holds over $X_x$ for every point $x$ of height at most 2.

Lean: none.

Status: proved here.

*Proof.* Induction on $j$. Blowup commutes with the flat base change $S^* \to X$ [Stacks, Tag 0805]. If $Z_j$ has codimension at least 2, Lemma 12.32.8 applies, and the blowup of a regular scheme along a reduced closed point, which is a regular center, is regular. If $Z_j$ has codimension 1, then $Z_j \times_X S^*$ is empty or an integral closed subscheme of codimension 1 of the regular scheme $Y_j \times_X S^*$. The local rings of a regular scheme are factorial [Mat, Theorem 20.3], so it is an effective Cartier divisor, and the blowup is an isomorphism. The proof over $X_x$ is the same. $\square$

So for a composite of blowups along integral centers, only points of height 3 and 4 can lie under singular points of the model. The hypothesis that the centers are integral is necessary, as the next example shows.

**Example 12.32.10 (a non-reduced center).** On $\mathbb{A}^4_k$ with coordinates $x, y, z, w$, blow up the non-reduced subscheme $V(x^2, y)$, whose support is the plane $V(x, y)$. In the chart where $y$ generates, $x^2 = y u$, and this chart is singular along the surface $x = y = u = 0$, which lies over the whole plane $V(x, y)$. So the image of the singular locus has dimension 2. Over the generic point of $V(x, y)$ the model has a singular point of type $A_1$, which no sequence of blowups of reduced points produces.

### The replay

Over $S^*$ a composite of blowups along integral centers is a sequence of blowups of reduced closed points of local dimension 2 (Corollary 12.32.9). The next lemma shows that a CP sequence reproduces one such blowup exactly over the open set where it is defined, and changes nothing else there. This uses the strong form of [CP19, Proposition 4.4]: the centers lie in the locus where the total transform is not principal.

**Lemma 12.32.11 (exact replay of one point).** Let $P$ be a regular, Noetherian, integral, excellent scheme of dimension 3, let $O \subseteq P$ be open, and let $q$ be a closed point of $O$ with $\dim \mathcal{O}_{P, q} = 2$. Let $K$ be a nonzero ideal on $P$ such that $K|_O$ is the ideal of the reduced point $q$. Let $P' \to P$ be a CP sequence for $K$. Then $P' \times_P O \cong \operatorname{Bl}_q O$ over $O$.

Lean: none.

Status: proved here, given Theorem 12.21.2.

*Proof.* The ideal $K|_O$ is the unit ideal off $q$. At $q$ it is the maximal ideal of a regular local ring of dimension 2, which is not principal. So the locus where $K|_O$ is not principal is $\{q\}$. If no center of the sequence meets the preimage of $O$, then $K$ stays non-principal at $q$ to the end, which is false. Let $C$ be the first center that meets the preimage of $O$. Before it, the preimage of $O$ is $O$, and the total transform of $K$ there is $K|_O$. The center lies in the locus where the total transform is not principal, so $C \cap O \subseteq \{q\}$. The set $C \cap O$ is a nonempty open subset of the irreducible set $C$, so $q$ is the generic point of $C$, and $C \cap O$ with its reduced structure is $\operatorname{Spec} \kappa(q) = V(K|_O)$. So this blowup restricts over $O$ to $\operatorname{Bl}_q O$. There the total transform of $K$ is the ideal of the exceptional curve, which is invertible. By Lemma 12.32.3, applied to the rest of the sequence, no later center meets the preimage of $O$. $\square$

**Lemma 12.32.12 (replay and repair over $S$).** Let $B$, $S$ and $S^*$ be as in Lemma 12.32.7. Let $\pi \colon Y \to X$ be a model that is a composite of blowups $Y_{j+1} = \operatorname{Bl}_{Z_j} Y_j$, $0 \le j < N$, along integral closed subschemes $Z_j \subsetneq Y_j$, with $Y_0 = X$. Assume that $Y$ is good over $X \setminus B$. Put $Y_{j, S} = Y_j \times_X S$ and $Y_{j, S^*} = Y_j \times_X S^*$. Then there are a regular integral scheme $Q$ and a projective birational morphism $f \colon Q \to Y_S$ that is an isomorphism over $Y_{S^*}$, such that $I \mathcal{O}_Q$ is invertible.

Lean: none.

Status: proved here, given Theorem 12.21.2.

*Proof.* Step 1 (the dimension of the intermediate schemes). Let $P$ be an integral scheme with a projective birational morphism $P \to S$. Then $P$ is Noetherian and excellent, because it is of finite type over $S$. We check that $\dim P = 3$, so that [CP19, Proposition 4.4] applies to $P$ when $P$ is regular. The morphism $P \to S$ is proper and dominant, so it is surjective. Let $y$ be a closed point of $P$. Its image is closed, because $P \to S$ is closed, so it is some $\eta_i$, and $y$ is a closed point of the fibre over $\eta_i$. The ring $\mathcal{O}_S$ is regular, so it is universally catenary, and the dimension formula [Stacks, Tag 02JU] gives $\operatorname{ht}(y) = \operatorname{ht}(\eta_i) - \operatorname{trdeg}_{\kappa(\eta_i)} \kappa(y) = 3$. Every point of $P$ has height at most the height of its image, so at most 3. So $\dim P = 3$. Every scheme in the construction below is of this kind.

Step 2 (the replay). We build regular integral schemes $P_j$ with projective birational morphisms $h_j \colon P_j \to Y_{j, S}$ that are isomorphisms over $S^*$. Put $P_0 = S$ and $h_0 = \mathrm{id}$. Assume that $P_j$ and $h_j$ are built, and identify $O_j = P_j \times_S S^*$ with $Y_{j, S^*}$ by $h_j$. Let $K_j = (I_{Z_j} \mathcal{O}_{Y_{j, S}}) \mathcal{O}_{P_j}$, the inverse image of the ideal of $Z_j$. It is nonzero, because $h_j$ is dominant and $Z_j \ne Y_j$. Let $P_{j+1} \to P_j$ be a CP sequence for $K_j$. By Lemma 12.32.8 and Corollary 12.32.9 there are three cases over $S^*$. (a) $Z_j \times_X S^* = \emptyset$. Then $K_j|_{O_j}$ is the unit ideal. (b) $Z_j$ has codimension 1. Then $K_j|_{O_j}$ is the ideal of an effective Cartier divisor or the unit ideal. (c) $Z_j$ has codimension at least 2 and $Z_j \times_X S^*$ is the reduced point $\zeta_j$, a closed point of $O_j$ of local dimension 2. In cases (a) and (b), $K_j|_{O_j}$ is invertible, and Lemma 12.32.3 shows that $P_{j+1} \to P_j$ is an isomorphism over $O_j$. In case (c), Lemma 12.32.11 shows that $P_{j+1} \times_S S^* \cong \operatorname{Bl}_{\zeta_j} O_j$. In each case $P_{j+1} \times_S S^* \cong \operatorname{Bl}_{Z_j \times_X S^*} Y_{j, S^*} = Y_{j+1, S^*}$ over $Y_{j, S^*}$.

The scheme $P_{j+1}$ is regular and integral, and $K_j \mathcal{O}_{P_{j+1}}$ is invertible. By the universal property of blowing up, $P_{j+1} \to P_j \to Y_{j, S}$ lifts uniquely to $h_{j+1} \colon P_{j+1} \to \operatorname{Bl}_{Z_j \times_X S} Y_{j, S}$, and the target is $Y_{j+1, S}$ [Stacks, Tag 0805]. Over $S^*$ the isomorphism of the last paragraph is also such a lift, so by uniqueness $h_{j+1}$ is an isomorphism over $S^*$.

The morphism $h_{j+1}$ is projective. The scheme $S$ is affine, and $P_{j+1} \to S$ is a composite of blowups of coherent ideals, so it is projective [Har, Chapter II, Proposition 7.16 and Exercise 4.9], and $P_{j+1}$ is closed in some $\mathbb{P}^m_S$. The scheme $Y_{j+1, S}$ is separated over $S$, so the graph $P_{j+1} \to P_{j+1} \times_S Y_{j+1, S}$ is a closed immersion, and $P_{j+1}$ is closed in $\mathbb{P}^m_{Y_{j+1, S}}$. The morphism is birational, because it is an isomorphism over the dense open set $Y_{j+1, S^*}$.

Step 3 (the principalization). After $N$ steps we have $h_N \colon P_N \to Y_S$, projective and birational, an isomorphism over $Y_{S^*}$. By Lemma 12.32.7, part 3, $S^* \subseteq X \setminus B$, so $Y$ is good over $S^*$, and $L = I \mathcal{O}_{P_N}$ is invertible on $P_N \times_S S^*$. Let $b \colon Q \to P_N$ be a CP sequence for $L$. By Lemma 12.32.3 it is an isomorphism over $S^*$. The scheme $Q$ is regular and integral, and $I \mathcal{O}_Q$ is invertible. Put $f = h_N \circ b$. It is projective by the graph argument of Step 2, it is birational, and it is an isomorphism over $Y_{S^*}$. $\square$

The replay uses only that the centers of $Y$ are integral. They need not be regular (Example 12.32.6), and they need not have codimension at least 2.

### The relative projective extension

The repair of Lemma 12.32.12 lives over the semilocal scheme $S$. The next lemma spreads it to a global model, without a change over a given open set. It is the step that makes all the constructions of this section projective.

**Lemma 12.32.13 (Lemma B, relative projective extension).** Let $X$ be an integral quasi-projective scheme over $k$, and let $\pi \colon Y \to X$ be projective and birational with $Y$ integral. Let $G \subseteq X$ be open with $Y_G = Y \times_X G$ regular. Let $p_1, \dots, p_m$ be points of $X \setminus G$, let $S$ be the semilocalization of $X$ at them, and put $Y_S = Y \times_X S$. Let $f \colon Q \to Y_S$ be projective and birational, with $Q$ integral, and an isomorphism over $Y_S \times_X G$. Then there is a coherent ideal $\mathcal{H}_{\rm int} \subseteq \mathcal{O}_Y$ such that $W = \operatorname{Bl}_{\mathcal{H}_{\rm int}} Y$ satisfies $W \times_X S \cong Q$ over $Y_S$ and $W \times_X G \cong Y_G$ over $Y_G$. The morphism $W \to Y$ is projective and birational, and $W$ is integral.

Lean: none.

Status: proved here.

*Proof.* Let $K$ be the function field of $X$. It is also the function field of $Y$ and of $Q$. We view fractional ideals as coherent subsheaves of the constant sheaf $K$, and for a coherent fractional ideal $\mathcal{H}$ we put $\operatorname{Bl}_{\mathcal{H}} Y = \operatorname{Proj} \bigoplus_n \mathcal{H}^n$.

Step 1 ($Q$ is a fractional blowup). Fix a closed immersion $Q \to \mathbb{P}^m_{Y_S}$ over $Y_S$. The generic point of $Q$ lies over the generic point of $Y_S$, and its image is a $K$-point $[f_0 : \dots : f_m]$ of $\mathbb{P}^m_K$. Put $\mathcal{H}_S = \sum_i f_i \mathcal{O}_{Y_S}$, a coherent fractional ideal. The Rees algebra $\bigoplus_n \mathcal{H}_S^n t^n \subseteq K[t]$ is a domain, and it is the quotient of $\mathcal{O}_{Y_S}[T_0, \dots, T_m]$ by $T_i \mapsto f_i t$. So $\operatorname{Bl}_{\mathcal{H}_S} Y_S$ is an integral closed subscheme of $\mathbb{P}^m_{Y_S}$ with the generic point $[f_0 : \dots : f_m]$. The scheme $Q$ is another integral closed subscheme with the same generic point. They have the same underlying set, the closure of this point, and both are reduced. So $Q = \operatorname{Bl}_{\mathcal{H}_S} Y_S$.

Step 2 (a first extension). Put $\mathcal{H}_0 = \sum_i f_i \mathcal{O}_Y$. It is a coherent fractional ideal on $Y$, and its restriction to $Y_S$ is $\mathcal{H}_S$.

Step 3. The fractional ideal $\mathcal{H}_S \mathcal{O}_Q$ is invertible, and $f$ is an isomorphism over $Y_S \times_X G$. So $\mathcal{H}_S$ is invertible on $Y_S \times_X G$.

Step 4 (an open set $V$ that contains $S$). Let $N$ be the set of points of $Y_G$ at which $\mathcal{H}_0$ is not invertible. It is closed in $Y_G$, and its image $\pi(N)$ in $X$ is constructible, by the theorem of Chevalley. By Step 3 no point of $N$ lies over $S$. Assume that some $p_l$ lies in the closure of $\pi(N)$. A point in the closure of a constructible subset of a Noetherian space is a specialization of a point of the subset. So some generalization of $p_l$ lies in $\pi(N)$. Every generalization of $p_l$ lies in $S$, so a point of $N$ lies over $S$, which is false. So $V = X \setminus \overline{\pi(N)}$ is an open set that contains all the $p_l$. It contains $S$, because $S$ consists of generalizations of the $p_l$. The fractional ideal $\mathcal{H}_0$ is invertible on $Y_{V \cap G}$.

Step 5 (a divisor on $Y_G$). On $Y_{V \cap G}$ we have $\mathcal{H}_0 = \mathcal{O}(-A)$ for a Cartier divisor $A$. Let $\bar A$ be the closure in $Y_G$ of the Weil divisor of $A$, with the same multiplicities. The scheme $Y_G$ is regular, so its local rings are factorial [Mat, Theorem 20.3], and $\bar A$ is a Cartier divisor. On a normal scheme an invertible fractional ideal is determined by its Weil divisor, so $\mathcal{O}_{Y_G}(-\bar A)$ restricts to $\mathcal{O}(-A)$ on $Y_{V \cap G}$. Glue $\mathcal{H}_0|_{Y_V}$ and $\mathcal{O}_{Y_G}(-\bar A)$ along $Y_{V \cap G}$. This gives a coherent fractional ideal $\mathcal{H}'$ on $Y_{V \cup G}$.

Step 6 (extension to $Y$). By [Har, Chapter II, Exercise 5.15] there is a coherent subsheaf $\mathcal{H}$ of $K$ on $Y$ with $\mathcal{H}|_{Y_{V \cup G}} = \mathcal{H}'$. Then $\mathcal{H}|_{Y_S} = \mathcal{H}_S$, because $Y_S \subseteq Y_V$, and $\mathcal{H}|_{Y_G}$ is invertible.

Step 7 (an integral ideal). The scheme $Y$ is quasi-projective over $k$, so it has an ample line bundle $\mathcal{L}$. The conductor $\mathcal{D} = (\mathcal{O}_Y : \mathcal{H})$ is a nonzero coherent ideal. For $n$ large, $\mathcal{D} \otimes \mathcal{L}^n$ is generated by global sections, so it has a nonzero global section. It gives a map $\mathcal{L}^{-n} \to \mathcal{D}$, which is injective because $Y$ is integral. Its image $\mathcal{A} \subseteq \mathcal{D}$ is an invertible ideal. Put $\mathcal{H}_{\rm int} = \mathcal{A} \mathcal{H} \subseteq \mathcal{O}_Y$. The Rees algebra of $\mathcal{H}_{\rm int}$ is the Rees algebra of $\mathcal{H}$ twisted by the invertible sheaf $\mathcal{A}$, so $\operatorname{Bl}_{\mathcal{H}_{\rm int}} Y \cong \operatorname{Bl}_{\mathcal{H}} Y$ over $Y$ [Har, Chapter II, Lemma 7.9].

Step 8 (the end). Blowup commutes with the flat morphism $Y_S \to Y$ [Stacks, Tag 0805]. So $W \times_X S = \operatorname{Bl}_{\mathcal{H}_S} Y_S = Q$, by Steps 6, 7 and 1. On $Y_G$ the ideal $\mathcal{H}_{\rm int}$ is invertible, so $W \times_X G = Y_G$. The ideal $\mathcal{H}_{\rm int}$ is nonzero and $Y$ is integral, so $W$ is integral and $W \to Y$ is birational. It is projective [Har, Chapter II, Proposition 7.16]. $\square$

The lemma controls nothing over $X \setminus (V \cup G)$. In the applications below this set is harmless. In Theorem 12.32.15 it is a closed subset of $B$ that misses the $\eta_i$, so it is finite. In Theorem 12.32.22 we do not need to know it.

**Corollary 12.32.14 (projective modifications are blowups).** Let $Y$ be an integral Noetherian scheme with an ample line bundle, and let $f \colon Q \to Y$ be projective and birational with $Q$ integral. Then $Q \cong \operatorname{Bl}_{\mathcal{H}} Y$ over $Y$ for a coherent ideal $\mathcal{H} \subseteq \mathcal{O}_Y$. In particular [Har, Chapter II, Theorem 7.17] holds over any field, and so does Lemma 12.7.6.

Lean: none.

Status: proved here.

*Proof.* Steps 1 and 7 of the proof of Lemma 12.32.13, with $Y$ in place of $Y_S$, give the first claim. The proof of Lemma 12.7.6 uses the field only through [Har, Chapter II, Theorem 7.17] and uses the factorial local rings of $X$ [Mat, Theorem 20.3], which hold over any field. $\square$

### Theorem R: the regular replay

**Theorem 12.32.15 (Theorem R, the regular replay).** Let $k$ be a field, $X$ an integral regular quasi-projective 4-fold over $k$, $I \subseteq \mathcal{O}_X$ a nonzero coherent ideal, $U = \operatorname{Inv}(I)$ and $Z = X \setminus U$. Let $\pi \colon Y \to X$ be a model that is an isomorphism over $U$ and a composite of blowups along integral closed subschemes. Let $B \subseteq X$ be closed with $\dim B \le 1$, such that $Y$ is good over $X \setminus B$. Then there are a projective birational morphism $\rho \colon W \to Y$ with $W$ integral and a finite set $F \subseteq B \cap Z$ of closed points such that:

1. $\rho$ is an isomorphism over $X \setminus (B \cap Z)$, so over $X \setminus B$ and over $U$;
2. $W$ is good over $X \setminus F$.

Lean: none.

Status: proved here, given Theorem 12.21.2.

*Proof.* We first replace $B$ by $B \cap Z$. The model $Y$ is an isomorphism over $U$, where $X$ is regular and $I$ is invertible, so $Y$ is good over $U$. It is good over $X \setminus B$ by hypothesis. So it is good over $(X \setminus B) \cup U = X \setminus (B \cap Z)$. The set $B \cap Z$ is closed of dimension at most 1. From now on $B$ stands for $B \cap Z$, so $B \subseteq Z$.

If $B$ has no component of dimension 1, then $B$ is a finite set of closed points, and we take $W = Y$ and $F = B$. Otherwise let $C_1, \dots, C_r$ be the curves among the components of $B$, with generic points $\eta_i$, and let $S$ and $S^*$ be as in Lemma 12.32.7. Put $G = X \setminus B$. Lemma 12.32.12 gives $f \colon Q \to Y_S$, projective and birational, an isomorphism over $Y_{S^*}$, with $Q$ regular and integral and $I \mathcal{O}_Q$ invertible. By Lemma 12.32.7, part 3, $Y_{S^*} = Y_S \times_X G$. The scheme $Y_G$ is regular, and the $\eta_i$ are points of $X \setminus G$. So Lemma 12.32.13 applies, and it gives a projective birational $\rho \colon W \to Y$ with $W$ integral, $W \times_X S \cong Q$ and $W \times_X G \cong Y_G$.

Let $F = B(W)$, the bad image of $W \to X$. It is closed by Lemma 12.32.2, part 2. It misses $G$, because $W \times_X G \cong Y_G$ and $Y$ is good over $G$. It misses each $\eta_i$. Indeed a point $w$ of $W$ over $\eta_i$ lies in $W \times_X S \cong Q$, and $\mathcal{O}_{W, w}$ is the local ring of a point of $Q$, which is regular, with $I$ principal. So $F \subseteq B$, and $F \cap C_i$ is a proper closed subset of the irreducible curve $C_i$, so it is finite. The set $F$ lies in the union of these finite sets and of the components of $B$ of dimension 0. So $F$ is a finite closed set, and its points are closed. We have $F \subseteq B \cap Z$ for the original $B$. Part 1 holds because $W \times_X G \cong Y_G$ and $U \subseteq G$. $\square$

The theorem keeps the given model off $B \cap Z$ and moves the bad set into a finite subset of $B \cap Z$. It does not say where in $B \cap Z$ the set $F$ lies, because CP sequences are not canonical. The morphism $\rho$ is a single blowup of a coherent ideal (Lemma 12.32.13), whose center need not be regular. So Theorem R gives the projective form of K1 off $F$, not the strong form $\mathrm{Princ}_4$. We state Theorem R only for composites of blowups along integral centers. For a general model $Y$ that is good off a curve, the same proof works if every proper birational morphism over $S^*$ from a regular scheme factors into blowups of points, but we did not check the exact citation for this over a semilocal base, so we do not state it.

**Example 12.32.16 (Example 12.32.6, continued).** In Example 12.32.6 the model $Y = \operatorname{Bl}_\Sigma \mathbb{A}^4$ is good off the $w$-axis $B$, and $B \subseteq Z = \Sigma$. Let $\eta$ be the generic point of $B$. Then $S = \operatorname{Spec} \mathcal{O}_{\mathbb{A}^4, \eta}$ is regular of dimension 3 with residue field $k(w)$. The point $\xi$ is the only point of $\Sigma$ in $S^*$, and it is closed in $S^*$ of local dimension 2, as Lemma 12.32.8 says. So $Y_{S^*} = \operatorname{Bl}_\xi S^*$. Step 2 of Lemma 12.32.12 runs a CP sequence for the ideal $(x, y^2 - z^3) \mathcal{O}_S$. Its first center that meets $S^*$ meets it in $\xi$, and no later center meets the preimage of $S^*$. Theorem 12.32.15 gives a model $W$ that is equal to $Y$ off the $w$-axis and good off finitely many closed points of the $w$-axis.

### Theorem A: projective K1 away from finitely many points

**Theorem 12.32.17 (Theorem A).** Let $k$ be any field, let $X$ be an integral regular quasi-projective 4-fold over $k$, and let $I \subseteq \mathcal{O}_X$ be a nonzero coherent ideal with invertible locus $U$ and non-invertible locus $Z = V(I')$. Then there are a projective birational morphism $\sigma \colon W \to X$ with $W$ integral and a finite set $F \subseteq Z$ of closed points such that:

1. $\sigma$ is an isomorphism over $U$;
2. $I \mathcal{O}_W$ is invertible;
3. $W$ is regular at every point over $X \setminus F$;
4. $W \cong \operatorname{Bl}_J X$ over $X$ for a coherent ideal $J$ with $V(J) \subseteq Z$.

Lean: none.

Status: proved here, given Theorem 12.21.2 ([CP19, Proposition 4.4]), Theorem 12.5.7 and [Stacks, Tag 0C5R].

*Proof.* Proposition 12.32.5 gives a model $Y \to X$ that is a composite of blowups along integral closed subschemes, an isomorphism over $U$, and good off its bad image $B$, with $\dim B \le 1$ and $B \subseteq Z$. Theorem 12.32.15 gives $\rho \colon W_1 \to Y$ and a finite set $F \subseteq B \cap Z$ of closed points such that $\sigma_1 \colon W_1 \to X$ is projective and birational, an isomorphism over $U$, and good over $X \setminus F$.

The final blowup. Put $W = \operatorname{Bl}_{I \mathcal{O}_{W_1}} W_1$. The ideal $I \mathcal{O}_{W_1}$ is invertible on $\sigma_1^{-1}(X \setminus F)$, so $W \to W_1$ is an isomorphism over $X \setminus F$. Hence $W$ is regular at every point over $X \setminus F$, and $\sigma \colon W \to X$ is an isomorphism over $U$, because $U \subseteq X \setminus F$. The ideal $I \mathcal{O}_W$ is invertible, because a blowup makes its ideal invertible. The scheme $W$ is integral, because $I \mathcal{O}_{W_1}$ is nonzero. The morphism $W \to W_1$ is projective [Har, Chapter II, Proposition 7.16], and so is $\sigma$, because $X$ is quasi-projective [Har, Chapter II, Exercise 4.9]. This gives parts 1 to 3.

Part 4. The set $Z$ has codimension at least 2 by Lemma 12.32.2, part 1. The scheme $W$ is a variety, and $\sigma$ is projective, birational, and an isomorphism over $X \setminus Z$. Lemma 12.7.6, which holds over any field by Corollary 12.32.14, gives $W \cong \operatorname{Bl}_J X$ with $V(J) \subseteq Z$. $\square$

**Remark 12.32.18 (comparison with Corollary 12.16.4).** Corollary 12.16.4 gives, for a regular 4-fold $U$ over any field, a proper birational $\sigma \colon Z \to U$, an isomorphism over $U^\circ = U \setminus V(I')$, with $I \mathcal{O}_Z$ invertible and $Z$ regular over the complement of a finite set $S \subseteq V(I')$ of closed points. For quasi-projective $X$, Theorem 12.32.17 has each of these properties: the isomorphism clause is over the same set $U = X \setminus V(I')$, the ideal is invertible everywhere, and the model is regular over the complement of a finite set $F \subseteq V(I')$ of closed points. In addition, $\sigma$ is projective, and it is a blowup of an ideal $J$ with $V(J) \subseteq Z$. So Theorem 12.32.17 dominates Corollary 12.16.4 in every clause for quasi-projective $X$, and it adds projectivity. The isomorphism clause is not better than that of Corollary 12.16.4. Without the final blowup the theorem would be weaker than Corollary 12.16.4 on invertibility, because $I \mathcal{O}_{W_1}$ is invertible only over $X \setminus F$. Corollary 12.16.4 also applies to a 4-fold that is not quasi-projective, and Theorem 12.32.17 does not.

**Remark 12.32.19 (what kind of model Theorem A gives).** The centers of Proposition 12.32.5 are integral surfaces in the locus where the transform of $I$ is not invertible. They are regular over the complement of $B$, but they can be singular over $B$ (Example 12.32.6). The centers of the CP sequences over $S$ are regular and integral. The centers of Step 2 of Lemma 12.32.12 lie in the locus where the ideal of a center $Z_j$ is not principal, not necessarily in the locus where $I$ is not principal. Over $S^*$ they are the centers of the first step. Globally, $W_1 \to Y$ is one blowup of a coherent ideal, and its center is in general not regular. So $W \to X$ is not known to be a composite of blowups along regular centers. It is one blowup $\operatorname{Bl}_J X$ with $V(J) \subseteq Z$. This is the projective form of K1 off $F$, and not $\mathrm{Princ}_4^{\rm bl}$.

### The local problem at a closed point

Theorem A leaves finitely many closed points. At such a point $s$ the model is given over the punctured spectrum of $\mathcal{O}_{X, s}$, and it is good there. The local problem asks to repair the model over $s$ without a change over the punctured spectrum.

**Definition 12.32.20 ($\mathrm{RelPrinc}_{4, \rm closed}$).** Let $k$ be a field. An *input* over $k$ consists of these data.

- An integral regular quasi-projective 4-fold $X$ over $k$, a nonzero coherent ideal $I \subseteq \mathcal{O}_X$ with non-invertible locus $Z$, a closed point $s \in Z$, the ring $A = \mathcal{O}_{X, s}$, the scheme $X_s = \operatorname{Spec} A$ and the punctured spectrum $X_s^* = X_s \setminus \{s\}$.
- A projective birational morphism $f \colon Y \to X_s$ with $Y$ integral, such that (H1) $f$ is an isomorphism over $X_s \setminus Z$, and (H2) $Y^* = f^{-1}(X_s^*)$ is regular and $I \mathcal{O}_{Y^*}$ is invertible.

A *repair* of the input is a projective birational morphism $g \colon Y' \to Y$ with $Y'$ integral and regular, $g$ an isomorphism over $Y^*$, and $I \mathcal{O}_{Y'}$ invertible. A repair is in *blowup form* if $Y' = \operatorname{Bl}_K Y$ for a coherent ideal $K$ with $V(K) \subseteq f^{-1}(s)$. The statement $\mathrm{RelPrinc}_{4, \rm closed}(k)$ says that every input over $k$ has a repair.

**Remark 12.32.21 (on the definition).**

1. The model $Y$ is in general not $X_s$ over $X_s^*$: it is already changed along $Z \cap X_s^*$. A repair must keep it there. So $\mathrm{RelPrinc}_{4, \rm closed}$ is not local K1. The model over the punctured spectrum is a boundary condition, and this boundary condition is the gluing problem in local form. Proposition 12.16.36 says that a principalization of $X$ itself cannot be an isomorphism off one point of $Z$. It says nothing about a repair of $Y$, so there is no conflict.
2. Hypothesis (H1) only restricts the inputs, so it makes the statement weaker. It holds for the models of Theorem A.
3. Every input spreads out. The scheme $Y$ is of finite type over $A$, so it is the localization of a projective birational model over a neighbourhood of $s$ [EGA4, 8.8.2 and 8.10.5]. The proof of Theorem 12.32.22 shows that the localization at $s$ of a model of Theorem A is an input.
4. The local problem is more than principalization, even with (H1). Let $I$ be the ideal of the reduced point $s$. Then $Z = \{s\}$, (H1) says that $f$ is an isomorphism over $X_s^*$, and (H2) holds. So every blowup $\operatorname{Bl}_K X_s$ of an $\mathfrak{m}_s$-primary ideal $K$ is an input, and a repair is a resolution of its singularities by a modification over the closed fibre, on which in addition $\mathfrak{m}_s$ becomes invertible. Without (H1) the inputs would include every model $Y$ that is regular over $X_s^*$, so the problem would only grow.

**Theorem 12.32.22 (Theorem C).** Let $k$ be a field, and assume $\mathrm{RelPrinc}_{4, \rm closed}(k)$. Let $X$ be an integral regular quasi-projective 4-fold over $k$, and let $I \subseteq \mathcal{O}_X$ be a nonzero coherent ideal with invertible locus $U$ and non-invertible locus $Z$. Then there is a projective birational morphism $\sigma \colon W \to X$ with $W$ regular and integral, $\sigma$ an isomorphism over $U$, and $I \mathcal{O}_W$ invertible. Also, $W \cong \operatorname{Bl}_J X$ with $V(J) \subseteq Z$. In particular $\mathrm{K1}(k)$ (Definition 12.13.15, part 2) holds, and if $k$ is algebraically closed, this is K1 (Definition 12.7.10, part 1).

Lean: none.

Status: proved here, given Theorem 12.32.17.

*Proof.* Consider models $\sigma \colon W \to X$ that are isomorphisms over $U$ and whose bad image $B(W)$ is a finite set of closed points. By Lemma 12.32.2, part 2, $B(W) \subseteq Z$. Theorem 12.32.17 gives such a model, with $B(W) \subseteq F$. We use induction on the number of points of $B(W)$. If $B(W) = \emptyset$, then $W$ is regular and $I \mathcal{O}_W$ is invertible, and we are done.

Let $s \in B(W)$, and put $G = X \setminus B(W)$. It is open, and it contains $U$. Put $Y = W \times_X X_s$, with $f \colon Y \to X_s$. Then $f$ is projective and birational, and $Y$ is integral, because it is a localization of $W$. (H1) holds, because $\sigma$ is an isomorphism over $U$ and $X_s \cap U = X_s \setminus Z$. The points of $X_s^*$ are proper generalizations of $s$, so they are not closed points of $X$, and they are not in $B(W)$. So $X_s^* \subseteq G$, and $W$ is good over $X_s^*$. The local rings of $Y$ are local rings of $W$, so (H2) holds. By $\mathrm{RelPrinc}_{4, \rm closed}(k)$ there is a repair $g \colon Y' \to Y$.

Apply Lemma 12.32.13 to $W \to X$, the open set $G$, over which $W$ is regular, the semilocalization $X_s$ at the single point $s \in X \setminus G$, and $g$. Since $X_s \cap G = X_s^*$, the morphism $g$ is an isomorphism over $Y \times_X G = Y^*$. The lemma gives a projective birational $W' \to W$ with $W'$ integral, $W' \times_X X_s \cong Y'$ and $W' \times_X G \cong W \times_X G$. The set $B(W')$ is closed. It misses $G$, because $W$ is good over $G$. It misses $s$, because every point of $W'$ over $s$ lies in $W' \times_X X_s \cong Y'$, where the local rings are regular and $I$ is principal. So $B(W') \subseteq B(W) \setminus \{s\}$. The composite $W' \to X$ is projective [Har, Chapter II, Exercise 4.9] and birational, and it is an isomorphism over $U \subseteq G$. This completes the induction.

The final model is a variety, projective and birational over $X$ and an isomorphism over $X \setminus Z$. Corollary 12.32.14 and Lemma 12.7.6 give $W \cong \operatorname{Bl}_J X$ with $V(J) \subseteq Z$. $\square$

Lemma 12.32.13 gives no control of $W'$ over the other points of $B(W)$, and none is needed: the next step localizes the new model $W'$. No compatibility between the repairs at different points is used.

**Remark 12.32.23 (pointwise and semilocal forms).** Let $W \to X$ be a model as in the proof of Theorem 12.32.22, with finite bad image $F$. Let $S_F$ be the semilocalization of $X$ at $F$ and $S_F^* = S_F \setminus F$. The *semilocal problem for $(W, F)$* asks for a projective birational $Q \to W \times_X S_F$, an isomorphism over $W \times_X S_F^*$, with $Q$ regular and integral and $I \mathcal{O}_Q$ invertible.

(a) If $\mathrm{RelPrinc}_{4, \rm closed}(k)$ holds for all inputs, then the semilocal problem has a solution for every $(W, F)$. Indeed, the induction of Theorem 12.32.22, started at $W$, gives a model $W''$ that is good everywhere. Each step is an isomorphism over $X \setminus F$, so $W'' \cong W$ over $X \setminus F$. Put $Q = W'' \times_X S_F$. Since $S_F^* \subseteq X \setminus F$, it solves the semilocal problem. Conversely, a solution of the semilocal problem for $(W, F)$ restricts to a repair of $W \times_X X_s$ for each $s \in F$, because $X_s \subseteq S_F$ and $X_s^* \subseteq S_F^*$. For a fixed $(W, F)$ we do not claim that repairs of $W \times_X X_s$ at all $s \in F$ give a solution of the semilocal problem. Lemma 12.32.13, applied at one point, changes $W$ over the other points of $F$ in a way we do not control.

(b) For repairs in blowup form the fixed-$(W, F)$ equivalence holds, by Lemma 12.16.34, part 4, and its proof, with $W \times_X X_s$ in place of $\operatorname{Spec} \mathcal{O}_{X, q_j}$. We give the argument. For each $s \in F$ let $\operatorname{Bl}_{K_s}(W \times_X X_s)$ be a repair with $V(K_s) \subseteq \sigma^{-1}(s)$. The fibre $\sigma^{-1}(s)$ is $V(\mathfrak{m}_s \mathcal{O})$, and $W \times_X X_s$ is Noetherian, so $K_s \supseteq \mathfrak{m}_s^n \mathcal{O}$ for some $n$. The closed subscheme $W_n = W \times_X \operatorname{Spec}(A / \mathfrak{m}_s^n)$ is the same for $W$ and for $W \times_X X_s$. Let $\mathcal{K}_s \subseteq \mathcal{O}_W$ be the kernel of $\mathcal{O}_W \to \mathcal{O}_{W_n} / K_s \mathcal{O}_{W_n}$. It is a coherent ideal, equal to $\mathcal{O}_W$ off $\sigma^{-1}(s)$, and its restriction to $W \times_X X_s$ is $K_s$. Put $\mathcal{K} = \prod_{s \in F} \mathcal{K}_s$ and $W'' = \operatorname{Bl}_{\mathcal{K}} W$. By [Stacks, Tag 0805], $W'' \times_X X_s$ is the given repair for each $s$, because $\mathcal{K}_{s'}$ is the unit ideal on $W \times_X X_s$ for $s' \ne s$. The morphism $W'' \to W$ is an isomorphism off $\sigma^{-1}(F)$. So $W''$ is good everywhere, and $W'' \times_X S_F$ solves the semilocal problem in blowup form. A composite of blowups with centers over the closed point is in blowup form [Stacks, Tag 080L], as in the proof of Lemma 12.16.34, part 1.

### Passage to the completion

A local problem is often easier over the completion. In blowup form, $\mathrm{RelPrinc}_{4, \rm closed}$ can be posed over $\hat A$ without loss.

For the log form we need snc with labels. Let $T$ be a regular scheme, let $t \in T$, and let $(H_1, \dots, H_e)$ be a finite family of effective divisors on $T$. The family is *snc at $t$ with these labels* if each $H_l$ through $t$ is regular at $t$ and the local equations of the $H_l$ through $t$ are part of a regular system of parameters of $\mathcal{O}_{T, t}$. This depends only on the completion of $\mathcal{O}_{T, t}$ and the images of the local equations. For a morphism $T' \to T$ we use the pulled back divisors with the same labels.

**Lemma 12.32.24 (base change to the completion).** Let $f \colon Y_A \to X_s$ be an input of Definition 12.32.20, let $\hat A$ be the completion of $A$ with maximal ideal $\hat{\mathfrak{m}}$, and put $\hat Y = Y_A \times_A \operatorname{Spec} \hat A$.

1. $\hat Y$ is integral, $\hat Y \to \operatorname{Spec} \hat A$ is projective and birational, and $\hat Y$ is regular with $I \mathcal{O}_{\hat Y}$ invertible at each point over the punctured spectrum of $\hat A$.
2. The map $K \mapsto K \mathcal{O}_{\hat Y}$ is a bijection from the coherent ideals of $\mathcal{O}_{Y_A}$ that contain $\mathfrak{m}^n \mathcal{O}_{Y_A}$ for some $n$ to the coherent ideals of $\mathcal{O}_{\hat Y}$ that contain $\hat{\mathfrak{m}}^n \mathcal{O}_{\hat Y}$ for some $n$. These are the ideals whose zero set lies in the closed fibre.
3. For such $K$, put $Y'_A = \operatorname{Bl}_K Y_A$ and $\hat Y' = \operatorname{Bl}_{K \mathcal{O}_{\hat Y}} \hat Y$. Then $\hat Y' = Y'_A \times_A \operatorname{Spec} \hat A$. Over each point $y$ of the closed fibre of $Y'_A$ there is exactly one point $\hat y$ of $\hat Y'$, and $\hat{\mathcal{O}}_{Y'_A, y} \cong \hat{\mathcal{O}}_{\hat Y', \hat y}$.

Lean: none.

Status: proved here.

*Proof.* Part 1. The ring $A$ is excellent, so $A \to \hat A$ is a regular homomorphism, and its base change $\hat Y \to Y_A$ by a morphism of finite type is a regular morphism [EGA4, 6.8.3]. So $\hat Y$ is reduced, because $Y_A$ is reduced. A flat morphism maps generic points to generic points, so every generic point of $\hat Y$ lies over the generic point of $Y_A$. The fibre there is $\operatorname{Spec}$ of $\operatorname{Frac}(A) \otimes_A \hat A$, because $Y_A \to X_s$ is birational, and this ring is a localization of the domain $\hat A$. So $\hat Y$ has one generic point, and it is integral. Projectivity and birationality are preserved by the flat base change. Let $\hat y \in \hat Y$ lie over the punctured spectrum, with image $y \in Y^*$. The map $\mathcal{O}_{Y_A, y} \to \mathcal{O}_{\hat Y, \hat y}$ is flat and local with regular closed fibre, and its source is regular, so its target is regular [Mat, Theorem 23.7]. The pullback of an invertible ideal is invertible.

Part 2. Let $\hat K$ be a coherent ideal with $V(\hat K)$ in the closed fibre $V(\hat{\mathfrak{m}} \mathcal{O}_{\hat Y})$. Since $\hat Y$ is Noetherian, $\hat K \supseteq \hat{\mathfrak{m}}^n \mathcal{O}_{\hat Y}$ for some $n$. Since $A / \mathfrak{m}^n = \hat A / \hat{\mathfrak{m}}^n$, the closed subschemes $Y_A \times_A A / \mathfrak{m}^n$ and $\hat Y \times_{\hat A} \hat A / \hat{\mathfrak{m}}^n$ are equal. Ideals that contain $\mathfrak{m}^n$ correspond to ideals of this common closed subscheme, on both sides.

Part 3. The first claim is [Stacks, Tag 0805]. Let $y$ be a point of the closed fibre of $Y'_A$. The fibre of $\hat Y' \to Y'_A$ over $y$ is $\operatorname{Spec}(\kappa(y) \otimes_A \hat A) = \operatorname{Spec}(\kappa(y) \otimes_{A / \mathfrak{m}} \hat A / \hat{\mathfrak{m}}) = \operatorname{Spec} \kappa(y)$. So there is one point $\hat y$ over $y$, the map $\mathcal{O}_y = \mathcal{O}_{Y'_A, y} \to \mathcal{O}_{\hat y} = \mathcal{O}_{\hat Y', \hat y}$ is flat and local, $\mathfrak{m}_y \mathcal{O}_{\hat y} = \mathfrak{m}_{\hat y}$, and the residue fields agree. For each $n$ the map $\mathcal{O}_y / \mathfrak{m}_y^n \to \mathcal{O}_{\hat y} / \mathfrak{m}_{\hat y}^n$ is injective, by faithful flatness. Both sides have the same length, because length is multiplicative along a flat local map and the closed fibre has length 1. So it is an isomorphism, and the completions agree. $\square$

**Proposition 12.32.25 (Proposition D, completion).** Let $f \colon Y_A \to X_s$ be an input, and let $\hat Y$ be as in Lemma 12.32.24. Then $Y_A$ has a repair in blowup form if and only if $\hat Y$ has a repair in blowup form, that is, a blowup $\operatorname{Bl}_{\hat K} \hat Y$ with $V(\hat K)$ in the closed fibre that is regular and on which $I$ is invertible. The same holds for the log form, if snc on $\hat Y$ and its blowups is read as snc with the labels pulled back from $Y_A$.

Lean: none.

Status: proved here.

*Proof.* By Lemma 12.32.24, part 2, the blowups with center in the closed fibre on the two sides correspond, by $K \mapsto K \mathcal{O}_{\hat Y}$. Fix such a $K$, and let $Y'_A$ and $\hat Y'$ be as in part 3. Points of $Y'_A$ off the closed fibre lie over $Y^*$, where $Y'_A = Y_A$ is good by (H2). Points of $\hat Y'$ off the closed fibre lie over the punctured spectrum, where $\hat Y' = \hat Y$ is good by Lemma 12.32.24, part 1. At a point $y$ of the closed fibre and the point $\hat y$ over it, the completed local rings agree. A Noetherian local ring is regular if and only if its completion is regular. The ideal $I$ is principal at $y$ if and only if it is principal at $\hat y$, by Lemma 12.16.8, because the map is flat and local. Snc with labels is a property of the completed local ring and the images of the local equations. So $Y'_A$ is good, or log good, if and only if $\hat Y'$ is. Both blowups are integral, projective and birational, and isomorphisms off the closed fibre. $\square$

**Example 12.32.26 (labels are needed).** Let $k$ be any field, $T = \mathbb{A}^2_k$ with coordinates $x, y$, $t$ the origin, and $f = x y + x^3 + y^3$. The curve $E = V(f)$ is irreducible over every field. Indeed, assume $f = g h$ with $g$ and $h$ of positive degree. Since $\deg f = 3$, we can take $g$ of degree 1. If $g(t) = 0$, then $g$ is a linear form, and $g$ times the lowest form of $h$ is $x y$. So $g$ is a multiple of $x$ or of $y$, and $f$ vanishes on the line $x = 0$ or on the line $y = 0$. This is false, because $f(0, y) = y^3$ and $f(x, 0) = x^3$. If $g(t) = c \ne 0$, then $c$ times the lowest form of $h$ is $x y$. Since $\deg h = 2$, we get $h = x y / c$, so $x y$ divides $f$, which is false for the same reason. The tangent cone $x y$ is a product of two distinct lines in every characteristic, so $t$ is a node of $E$. By Hensel's lemma, applied to the factorization of the leading form into the coprime factors $x$ and $y$, we have $f = g h$ in $k[[x, y]]$ with $g \equiv x$ and $h \equiv y$ modulo $(x, y)^2$. So over the completion $E$ splits into two regular branches $V(g)$ and $V(h)$ that meet transversally. The completed curve is snc for its own components, but $E$ is not snc at $t$, because its only component is singular there. With the label $E$, the pulled back divisor $V(f)$ is not regular at the closed point, so it is not snc with labels, and the two sides agree. The curve $y^2 = x^2 (x + 1)$ would not serve as an example in characteristic 2, where it has a cusp.

**Remark 12.32.27 (projective form and blowup form).** A repair in blowup form is projective, because $Y$ is projective over the affine scheme $X_s$. So the blowup form of $\mathrm{RelPrinc}_{4, \rm closed}(k)$ also implies K1, by Theorem 12.32.22. A projective repair $Y' \to Y$ is the blowup of some coherent ideal, by Corollary 12.32.14. We do not know whether this ideal can be chosen with its zero set in the closed fibre. The open set $Y^*$ is not the complement of a set of codimension at least 2 in a factorial scheme, so the argument of Lemma 12.7.6 does not apply. The theorem of Raynaud and Gruson (see the text after Step 5 of the proof of Theorem 12.7.13, and [Stacks, Tag 080L] for composites) gives only that a modification that is an isomorphism over $Y^*$ is dominated by a blowup with center off $Y^*$, and the dominating blowup need not be regular. So we pose $\mathrm{RelPrinc}_{4, \rm closed}$ in the projective form for the reduction, Theorem 12.32.22, and in the blowup form for the passage to the completion, Proposition 12.32.25. Section 12.50 shows that the two forms are equivalent as statements over $k$, given Theorem 12.35.2 (Theorem 12.50.14). Whether one input with a projective repair has a repair in blowup form stays open (Remark 12.50.15).

### Applications: control of the model

Theorem A is an existence statement. In the test cases of this chapter we already have a global step: a toric procedure that is good off a curve, or off finitely many points. Theorem R keeps this step off the bad curve and repairs the curve. In this subsection we turn the procedures of the handbook into inputs of Theorem R, and we assemble several chart procedures into one model. Everything here is about the weak target, a projective model good off finitely many closed points. It says nothing new about the strong form $\mathrm{Princ}_4$.

**Lemma 12.32.28 (extension by closures).** Let $T$ be a Noetherian integral scheme, let $T' \subseteq T$ be a nonempty open set, and let $T'_n \to \dots \to T'_0 = T'$ be a composite of blowups $T'_{j+1} = \operatorname{Bl}_{C'_j} T'_j$ along integral closed subschemes $C'_j \subsetneq T'_j$. Let $N' \subseteq T'$ be the union of the images of the $C'_j$, and let $N$ be its closure in $T$. Put $T_0 = T$. Assume that $T_j$ is built with an identification of $T_j \times_T T'$ with $T'_j$, let $C_j$ be the closure of $C'_j$ in $T_j$ with its reduced structure, and put $T_{j+1} = \operatorname{Bl}_{C_j} T_j$. Then:

1. each $C_j$ is an integral closed subscheme of $T_j$ with $C_j \times_T T' = C'_j$, so $T_{j+1} \times_T T' \cong T'_{j+1}$ over $T'_j$;
2. $T_n \to T$ is a composite of blowups along integral closed subschemes, and it is an isomorphism over $T \setminus N$.

Lean: none.

Status: proved here.

*Proof.* Part 1. The closure of an irreducible set is irreducible, and the reduced structure on it is integral. The set $T_j \times_T T'$ is open in $T_j$, and $C'_j$ is closed in it, so $C_j \cap (T_j \times_T T') = C'_j$ as sets. Both are reduced, and the reduced structure on a locally closed set is unique, so $C_j \times_T T' = C'_j$ as schemes. Blowing up commutes with restriction to an open set [Stacks, Tag 0805], which gives the second claim.

Part 2. The first claim is part 1. For the second we use induction on $j$, and we show that $T_j \to T$ is an isomorphism over $T \setminus N$ and that $C_j$ lies over $N$. The image of $C_j$ in $T$ is contained in the closure of the image of $C'_j$, because $C'_j$ is dense in $C_j$ and the map is continuous. The image of $C'_j$ lies in $N'$, so the image of $C_j$ lies in $N$. So $C_j$ does not meet the preimage of $T \setminus N$, and the blowup along $C_j$ is an isomorphism over this open set. $\square$

If $T$ is quasi-projective over $k$, then each $T_j \to T$ is projective, as in the proof of Proposition 12.32.5.

The next proposition turns a sequence of Lemma 12.16.68 into an input of Theorem R. It is the form in which the toric procedures of Sections 12.25 to 12.28 enter.

**Proposition 12.32.29 (from a two-sided sequence).** Let $X$ be an integral regular quasi-projective 4-fold over a field $k$, let $D$ and $G$ be effective divisors on $X$ with no common component, and put $J = \mathcal{O}_X(-D) + \mathcal{O}_X(-G)$ and $Z = \operatorname{Supp} D \cap \operatorname{Supp} G$. Let $\Pi \colon X_N \to X$ be a sequence of Lemma 12.16.68, with composite $\rho_N$. Let $B' \subseteq X$ be closed, and assume that $D_N$ is regular at each point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ that does not lie over $B'$. Put $B = B' \cap Z$. Then there is a model $Y \to X$ with these properties.

1. $Y \to X$ factors as $Y \to X_N \to X$, and it is a composite of blowups along integral closed subschemes.
2. $Y \to X$ is an isomorphism over $X \setminus Z$, and $Y \times_X (X \setminus B)$ is the output of a finish by Theorem 12.16.14 on $\rho_N^{-1}(X \setminus B)$.
3. $Y$ is good over $X \setminus B$ for the ideal $J$.

If also $\dim B \le 1$, then Theorem 12.32.15 gives a projective birational $W \to Y$, an isomorphism over $X \setminus B$, and a finite set $F \subseteq B$ of closed points such that $W$ is good over $X \setminus F$.

Lean: none.

Status: proved here, given Theorem 12.16.14, and given Theorem 12.21.2 for the last claim.

*Proof.* The ideal $J$ has no divisorial part, because $D$ and $G$ have no common component. So its non-invertible locus is $Z$, by Lemma 12.16.68, part 3, with $i = 0$, and its invertible locus is $X \setminus Z$.

The centers of $\Pi$ are irreducible regular closed subschemes, so they are integral. By Lemma 12.16.68, parts 1 and 3, $X_N$ is regular, and $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ lies in $\rho_N^{-1}(Z)$. Let $V = X_N \setminus \rho_N^{-1}(B)$. It is open, and $V = \rho_N^{-1}(X \setminus B)$. Let $u$ be a point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ in $V$. Then $\rho_N(u) \in Z \setminus B$, so $\rho_N(u) \notin B'$, and $D_N$ is regular at $u$. The scheme $D_N$ is of finite type over $k$, so its regular locus is open. So there is an open set $V' \subseteq V$ that contains $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N \cap V$ such that $D_N|_{V'}$ is regular.

Apply Theorem 12.16.14 to the regular variety $V$, the divisors $D_N|_V$ and $G_N|_V$, which have no common component by Lemma 12.16.68, part 1, and the open set $V'$. It gives a finite sequence of blowups of $V$ along regular centers, each in the preimage of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$, after which $\mathcal{O}(-D_N) + \mathcal{O}(-G_N)$ is invertible. By Lemma 12.16.68, part 2, $J \mathcal{O}_{X_N} = \mathcal{O}(-M_N) \cdot (\mathcal{O}(-D_N) + \mathcal{O}(-G_N))$, so $J$ becomes invertible as well. A regular Noetherian scheme is the disjoint union of its connected components, and each of them is integral. So each regular center is a finite disjoint union of integral regular closed subschemes, and we blow them up one at a time. This writes the finish on $V$ as a composite of blowups along integral closed subschemes.

Lemma 12.32.28, with $T = X_N$ and $T' = V$, extends the finish to a composite of blowups $Y \to X_N$ along integral closed subschemes, with $Y \times_{X_N} V$ equal to the output of the finish. The centers of the finish lie in $\rho_N^{-1}(Z)$, which is closed, so the closure $N$ of their images lies in $\rho_N^{-1}(Z)$, and $Y \to X_N$ is an isomorphism over $X_N \setminus \rho_N^{-1}(Z)$. The sequence $\Pi$ is an isomorphism over $X \setminus Z$, because its centers lie over $Z$ (Lemma 12.16.68, part 3). This gives parts 1 and 2.

Part 3. Let $x \in X \setminus B$. The points of $Y$ over $x$ lie in $Y \times_{X_N} V$, because $\rho_N^{-1}(x) \subseteq V$. This scheme is the output of the finish, which is regular with $J$ invertible. So $Y$ is good over $x$.

The last claim is Theorem 12.32.15 applied to $Y \to X$, the ideal $J$ and the set $B$. Its hypotheses hold by parts 1 to 3, because the invertible locus of $J$ is $X \setminus Z$. $\square$

**Remark 12.32.30 (use $B' \cap Z$, not $B'$).** The handbook states the exceptions of its procedures as the points over a set $B_{\rm exc}$ or $B_H$. Since $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ lies over $Z$, the set that matters is $B_{\rm exc} \cap Z$. This can be much smaller. In Lemma 12.28.18, part 3, $B_{\rm exc} = C_1$ is a curve, but $C_1 \cap Z = \{0\}$.

Several chart procedures can be combined without any compatibility on the overlaps, if we only ask for a model good off a set of dimension at most 1. The idea is to run the procedures one after the other, each on the part of its chart that the earlier ones have not touched, and to extend each by closures.

**Proposition 12.32.31 (sequential assembly).** Let $X_1, \dots, X_L \subseteq X$ be open. For each $l$ let $\Pi_l \colon Y_l \to X_l$ be a composite of blowups along integral closed subschemes whose images lie in $Z \cap X_l$, and assume that $Y_l$ is good over $X_l \setminus B_l$, where $B_l \subseteq X_l$ is closed with $\dim B_l \le 1$. Put $R = Z \setminus (X_1 \cup \dots \cup X_L)$. Then there are a model $Y \to X$ that is a composite of blowups along integral closed subschemes and an isomorphism over $U$, and a closed set $T \subseteq X$ with $\dim T \le 1$, such that $B(Y) \subseteq R \cup T$.

Lean: none.

Status: proved here.

*Proof.* Put $Y^{(0)} = X$ and $M_0 = \emptyset$. Assume that $Y^{(l-1)} \to X$ is built, that it is a composite of blowups along integral closed subschemes, and that it is an isomorphism over $X \setminus M_{l-1}$, with $M_{l-1} \subseteq Z$ closed.

Step $l$. Put $X'_l = X_l \setminus M_{l-1}$. The restriction of $\Pi_l$ to $X'_l$ is a composite of blowups along the restrictions of its centers [Stacks, Tag 0805]. Each restriction is integral or empty, and a blowup along the empty set is the identity. The morphism $Y_l \to X_l$ and its intermediate morphisms are proper, so the image of each center is closed in $X_l$. Let $N'_l \subseteq Z \cap X'_l$ be the union of the images of the restricted centers. It is closed in $X'_l$. Let $C_l$ be its closure in $X$. Then $C_l \subseteq Z$. Over $X'_l$ the model $Y^{(l-1)}$ is $X'_l$. Lemma 12.32.28, applied to $T = Y^{(l-1)}$ and the open set $T' = Y^{(l-1)} \times_X X'_l \cong X'_l$, gives $Y^{(l)} \to Y^{(l-1)}$, a composite of blowups along integral closed subschemes, equal to the restriction of $\Pi_l$ over $X'_l$. The closure in $Y^{(l-1)}$ of the union of the images of the centers maps into $C_l$, so $Y^{(l)} \to Y^{(l-1)}$ is an isomorphism over $X \setminus C_l$. Put $M_l = M_{l-1} \cup C_l$.

The set $T$. Each irreducible component of $C_l$ is the closure of an irreducible component of $N'_l$, so it meets $X'_l$ in a dense open subset. By Lemma 12.32.2, part 1, $\dim C_l \le \dim Z \le 2$. So $C_l \setminus X'_l$ is a closed set of dimension at most 1, because a proper closed subset of an irreducible variety has smaller dimension. The closure $\bar B_l$ of $B_l$ in $X$ has dimension at most 1. Let $T$ be the union of the sets $\bar B_l$ and $C_l \setminus X'_l$ for $l = 1, \dots, L$. It is closed, and $\dim T \le 1$.

Put $Y = Y^{(L)}$. Each $C_l$ lies in $Z$, so $Y \to X$ is an isomorphism over $X \setminus Z = U$. In particular $B(Y) \subseteq Z$ by Lemma 12.32.2, part 2. Let $x \in Z \setminus (R \cup T)$. We show that $Y$ is good over $x$.

First, $x$ lies in some $C_i$. Indeed $x \notin R$, so $x \in X_j$ for some $j$. If $x \in M_{j-1}$, then $x$ lies in some $C_i$ with $i < j$. Otherwise $x \in X'_j$. If $x \notin N'_j$, then the restriction of $\Pi_j$ is an isomorphism over the open neighbourhood $X'_j \setminus N'_j$ of $x$, and $Y_j$ is good over $x$, because $x \notin B_j$. So $I \mathcal{O}_{X, x}$ is principal and nonzero, so invertible, and $x \notin Z$, which is false. So $x \in N'_j \subseteq C_j$.

Let $i$ be the largest index with $x \in C_i$. Since $x \notin T$, we have $x \notin C_i \setminus X'_i$, so $x \in X'_i$. Over $X'_i$ the model $Y^{(i)}$ is the restriction of $Y_i$, which is good over $x$, because $x \notin B_i$. The later steps are isomorphisms over the open set $X \setminus (C_{i+1} \cup \dots \cup C_L)$, which contains $x$. So $Y$ is good over $x$. $\square$

**Corollary 12.32.32 (one chart).** In Proposition 12.32.31, assume that $X_1$ contains the generic point of every 2-dimensional component of $Z$. Then $\dim B(Y) \le 1$, and Theorem 12.32.15 gives a projective model $W \to X$, an isomorphism over $U$, that is good over $X \setminus F$ for a finite set $F \subseteq B(Y)$ of closed points.

Lean: none.

Status: proved here, given Theorem 12.21.2.

*Proof.* The set $R = Z \setminus X_1$ is closed in $Z$, and it contains no generic point of a 2-dimensional component of $Z$. So each irreducible component of $R$ is a proper closed subset of a component of $Z$ of dimension 2, or lies in a component of dimension at most 1. So $\dim R \le 1$, and $\dim B(Y) \le \dim (R \cup T) \le 1$. Theorem 12.32.15 applies to $Y$ with $B = B(Y)$, which lies in $Z$. $\square$

Corollary 12.32.32 shows how weak the target "good off finitely many points" is. It needs one procedure near the generic points of the surfaces of $Z$, and Proposition 12.32.5 is such a procedure. What the corollary adds to Theorem A is control: the model is the chosen procedure on its chart, away from a set of dimension at most 1.

**Example 12.32.33 (the trinomial instance).** Let $k$ be algebraically closed of characteristic $p \ge 7$, let $a, b \ge 0$ with $a + b \ge 1$, let $F = z^p + (w^2 - y^3 - x^6)^2 + w^5$, $D = \operatorname{div} F$ and $G = aX + bY$ on $\mathbb{A}^4_k$, as in Theorem 12.28.19. Section 12.28 has two procedures, and each is a sequence of Lemma 12.16.68.

- Procedure 1, the sequence $\Pi_H$ of Corollary 12.28.16, has $B' = B_H = \{R_2\}$. The point $R_2$ lies in $Z$ (Lemma 12.28.13), so $B = \{R_2\}$. Proposition 12.32.29 gives a model good off $R_2$, with no replay.
- Procedure 2, the sequence of Theorem 12.27.13 for $F_2$ (Lemma 12.28.18), has $B' = B_{\rm exc} = C_1$, a curve. But $B = C_1 \cap Z = \{0\}$. Again Proposition 12.32.29 gives a model good off one point, with no replay.

Theorem 12.28.19 does better than either. The centers of procedure 1 map to $\{0\}$ and those of procedure 2 map to $\{R_2\}$, so Section 12.28 runs both before any finish, by disjointness, and it gets the strong form. Theorem R is not needed for this instance. The route "procedure 1, then the finish, then a repair at $R_2$" is different. Near $R_2$ procedure 1 changes nothing, and $J$ is not invertible at the points of $Z \setminus \{R_2\}$ near $R_2$, so the finish blows up over points of $Z$ arbitrarily close to $R_2$. After the finish, the model over a punctured neighbourhood of $R_2$ is no longer $\mathbb{A}^4$, so it is not the toric situation in which procedure 2 is defined. The remaining problem at $R_2$ is then $\mathrm{RelPrinc}_{4, \rm closed}$ for this model, and procedure 2 does not solve it as it stands. This is why Section 12.28 patches before the finish.

**Example 12.32.34 (case (S) and the curve $L_2$).** Let $k$ be algebraically closed of characteristic $p \ge 7$, let $a \ge 1$ and $b \ge 0$, let $F_S = z^p + (w^2 - y^3)^2 + w^5$, $D = \operatorname{div} F_S$ and $G = aX + bY$, so that $Z = V(F_S, x^a y^b)$, as in Theorem 12.27.21. Let $L_1 = \{y = w = z = 0\}$ and $L_2 = \{y = 0, \ w = w_0, \ z = z_1\}$ with $w_0 = -4/5$ and $z_1^p = -(w_0^4 + w_0^5)$. Here $w_0 \ne 0$, and $z_1^p = -w_0^4 (1 + w_0) = -w_0^4 / 5 \ne 0$, so $z_1 \ne 0$ and $L_2 \subseteq \{w z \ne 0\}$. On $L_2$ we have $F_S = z_1^p + w_0^4 + w_0^5 = 0$. So $L_2 \subseteq Z$ if $b \ge 1$, and $L_2 \cap Z = L_2 \cap \{x = 0\}$ is one point if $b = 0$.

- Procedure 1 is the sequence of Theorem 12.27.13 with Lemmas 12.27.18 and 12.27.19. It has $B' = B_{\rm exc} = L_2$ (Lemma 12.27.18, part 4). If $b = 0$, then $B = L_2 \cap Z$ is one point, and Proposition 12.32.29 gives a model good off it, with no replay. Let $b \ge 1$. Then $B = L_2$, a curve. The centers of Stage M lie over $L_1 \cap Z$, and the centers of Stage $\beta$ lie over $Z \cap \{w z = 0\}$ (Lemma 12.27.19, part 4). This set does not meet $L_2$. So procedure 1 is an isomorphism over a neighbourhood of $L_2$.
- The replay along $L_2$ for $b \ge 1$. Let $\eta$ be the generic point of $L_2$. Then $S = \operatorname{Spec} \mathcal{O}_{\mathbb{A}^4, \eta}$ is regular of dimension 3, with residue field $k(x)$. Near $\eta$ the function $x$ is a unit, so $Z$ is the surface $\Sigma = \{y = 0, \ z^p + w^4 + w^5 = 0\}$ there, with its reduced structure. Since $\partial_w (w^4 + w^5) = w^3 (4 + 5 w)$ and $\partial_z z^p = 0$, the plane curve $z^p + w^4 + w^5 = 0$ is singular exactly at $(w, z) = (0, 0)$ and $(w_0, z_1)$. So $\Sigma$ is singular exactly along $L_1$ and $L_2$. The finish of Proposition 12.32.29 runs on the complement of the preimage of $L_2$, and its centers lie over $Z$. Their closures may pass through $L_2$, and such a closure can be singular there, as in Example 12.32.6. We do not know whether this happens. Either way, Proposition 12.32.29 and Theorem 12.32.15 give a model $W$, equal off $L_2$ to procedure 1 followed by the finish, and good off a finite set $F \subseteq L_2$. Where $F$ lies on $L_2$ is not determined, because CP sequences are not canonical.
- Procedure 2 is the sequence of Theorem 12.27.13 for $F_2$ (Lemma 12.27.20). It has $B' = L_1$, and its centers map into $Z \cap L_2$. Since $F_S = 0$ on $L_1$, we get $B = L_1$ if $b \ge 1$, and $B = \{0\}$ if $b = 0$. For $b \ge 1$ the same replay applies along $L_1$.

Theorem 12.27.21 and Corollary 12.28.21, part 3, get the strong form by patching the two procedures over disjoint sets, and this needs procedure 2 along all of $L_2$. For the weaker conclusion of this example, Theorem R needs procedure 1 only.

**Example 12.32.35 (case (R) on a regular 4-fold).** Let $k$ be algebraically closed of characteristic $p \ge 7$, let $a, b \ge 0$ with $a + b \ge 1$, and let $(D^0, G^0)$ be the case (R) pair on $\mathbb{A}^4_k$, with $F_R = z^p + (w^2 - y^3)^2 + x w^5$, $D^0 = \operatorname{div} F_R$ and $G^0 = aX + bY$. Corollary 12.28.22, and Theorem 12.25.18 when $a, b \ge 1$, give the strong form on $\mathbb{A}^4_k$: a composite $\Pi^0 \colon W^0 \to \mathbb{A}^4_k$ of blowups along regular centers over $Z^0 = \operatorname{Supp} D^0 \cap \operatorname{Supp} G^0$, with $W^0$ regular and $J^0 \mathcal{O}_{W^0}$ invertible. So $B = \emptyset$ there.

Now let $X$ be an integral regular quasi-projective 4-fold over $k$ with effective divisors $D$ and $G$ without common component, and let $X_1, \dots, X_L \subseteq X$ be open sets with étale morphisms $c_l \colon X_l \to \mathbb{A}^4_k$ such that $D|_{X_l} = c_l^* D^0$ and $G|_{X_l} = c_l^* G^0$. Then $J|_{X_l} = c_l^* J^0$ and $Z \cap X_l = c_l^{-1}(Z^0)$. Put $Y_l = X_l \times_{\mathbb{A}^4} W^0$. By [Stacks, Tag 0805], $Y_l \to X_l$ is the composite of the blowups along the pullbacks of the centers of $\Pi^0$. Each pullback is regular, because $c_l$ is étale, so it is a finite disjoint union of integral regular closed subschemes, and we blow them up one at a time. The images lie in $c_l^{-1}(Z^0) = Z \cap X_l$. The scheme $Y_l$ is étale over $W^0$, so it is regular, and $J \mathcal{O}_{Y_l}$ is the pullback of an invertible ideal, so it is invertible. So $Y_l$ is good over $X_l$, with $B_l = \emptyset$. Proposition 12.32.31 gives a model $Y \to X$ with $B(Y) \subseteq R \cup T$, where $R = Z \setminus (X_1 \cup \dots \cup X_L)$ and $T$ is the union of the sets $C_l \setminus X'_l$. If $\dim R \le 1$, Theorem 12.32.15 gives a projective model good off finitely many closed points.

No condition on the overlaps $X_l \cap X_{l'}$ is used. A chart procedure may modify $X_l$ along a curve that leaves $X_l$. In Proposition 12.32.31 this costs only the set $C_l \setminus X'_l$, and the contribution of an irreducible curve $C$ to it is the finite set $\bar C \setminus X'_l$. The existence of such étale charts for a general pair is a different question, and this example does not touch it.

**Remark 12.32.36 (what the replay adds, and for which target).** As an existence statement, a projective model good off finitely many closed points is Theorem 12.32.17, and it needs no procedure of the handbook. What Theorem R adds is control of the model: over $X \setminus B$ it is the chosen global step, and the bad set $F$ lies in $B \cap Z$. All claims of this subsection are about this weak target. For the reduction of K1 to finitely many points, a global step good off a curve is enough (Proposition 12.32.29), and no procedure along the curve, canonical or not, is needed. For K1 itself the curve is not removed but moved: it is replaced by $\mathrm{RelPrinc}_{4, \rm closed}$ at the finitely many points of $F$, on the replayed model (Theorem 12.32.22). We do not know whether these points are easier than the curve. Theorem 12.32.22 shows that $\mathrm{RelPrinc}_{4, \rm closed}$ is sufficient for K1. It does not show that it is necessary. Global procedures in the strong form, such as Theorem 12.28.19, Theorem 12.27.21 and Theorem 12.25.18, reach K1 for their instances without it. Only a route that first reduces to finitely many points must pass through a local problem of this kind.

### The snc clause

Conjecture 12.16.37 asks in addition that the reduced preimage of a boundary divisor is snc. In this subsection we ask how much of Theorem A survives with this clause. The first step keeps it. The replay with [CP19] keeps it only off the bad curves, because [CP19] has no boundary clause.

Fix a field $k$. By *log data* over $k$ we mean $(X, E, D, G)$, where $X$ is an integral regular quasi-projective 4-fold over $k$, $E$ is a reduced divisor on $X$ with simple normal crossings, and $D$ and $G$ are effective divisors with no common component and $\operatorname{Supp} D \subseteq E$. We put $I = J = \mathcal{O}(-D) + \mathcal{O}(-G)$, so that $Z = \operatorname{Supp} D \cap \operatorname{Supp} G \subseteq E$ and $U = X \setminus Z$. For a model $\sigma \colon W \to X$ the *boundary* is $\sigma^{-1}(E)_{\rm red}$. The model is *log good* at $w \in W$ if it is good at $w$ and the boundary is snc at $w$. The *log bad image* $B^{\log}(W)$ is the image of the set of points where $W$ is not log good. It contains $B(W)$. Log goodness at $w$ depends only on $\mathcal{O}_{W, w}$, on $J \mathcal{O}_{W, w}$ and on the ideal of the boundary in $\mathcal{O}_{W, w}$, so it is compatible with localization and with the isomorphisms of Lemma 12.32.13.

The log bad image is closed. Indeed the good locus is open (Lemma 12.32.2), it lies in the regular locus $\operatorname{Reg} W$, which is a regular variety, and the snc locus of the boundary on $\operatorname{Reg} W$ is open by Lemma 12.29.3. So the log good locus is open, and $\sigma$ is proper.

**Proposition 12.32.37 (the first step keeps the boundary snc).** Let $(X, E, D, G)$ be log data over $k$, and let $\pi \colon Y \to X$ be the model of Proposition 12.32.5 for $I = J$. Then $B^{\log}(Y)$ is closed, lies in $Z$, and contains no point of height at most 2. So $\dim B^{\log}(Y) \le 1$.

Lean: none.

Status: proved here, given Proposition 12.32.5 and [CJS20, Lemma 3.2].

*Proof.* Over $X \setminus Z$ the model is $X$, which is regular with $J$ invertible, and $E$ is snc. So $B^{\log}(Y) \subseteq Z$, and it is closed by the paragraph above. By Lemma 12.32.2, part 1, a point of $Z$ of height at most 2 is one of the $\xi_a$. Over $X_{\xi_a}$ the model is the sequence of Lemma 12.32.4 for the regular local scheme $X_{\xi_a}$ of dimension 2, and $E \times_X X_{\xi_a}$ is snc, as a localization of an snc divisor. Each center is a closed point $q$ of a regular scheme of dimension 2. If the boundary is snc at $q$, then there is a regular system of parameters $(u, v)$ at $q$ such that the components of the boundary through $q$ are among $V(u)$ and $V(v)$, and $\{q\} = V(u, v)$. So the center has normal crossings with the boundary, and by [CJS20, Lemma 3.2] the reduced total transform of the boundary together with the exceptional divisor is snc. The center lies over $Z \subseteq E$, so the exceptional divisor lies in the preimage of $E$, and this union is the new boundary. By induction the boundary of $Y \times_X X_{\xi_a}$ is snc. By Proposition 12.32.5, part 4, $Y$ is good over $\xi_a$. So $Y$ is log good over each $\xi_a$, and $B^{\log}(Y)$ has no point of height at most 2. A closed subset of $X$ without points of height at most 2 has dimension at most 1. $\square$

**Proposition 12.32.38 (the snc clause off the bad curves).** Let $(X, E, D, G)$ be log data over $k$. Let $Y$ be the model of Proposition 12.32.5 and $B = B^{\log}(Y)$. Let $W_1 \to Y$ and $F \subseteq B$ be given by Theorem 12.32.15 for this $B$, and let $W$ be the final blowup $\operatorname{Bl}_{J \mathcal{O}_{W_1}} W_1$ of the proof of Theorem 12.32.17. Then $W$ satisfies parts 1 to 4 of Theorem 12.32.17, and it is log good over $X \setminus B$.

Lean: none.

Status: proved here, given Theorem 12.21.2 and [CJS20, Lemma 3.2].

*Proof.* The set $B$ is closed, lies in $Z$, and has dimension at most 1 by Proposition 12.32.37, and $Y$ is good over $X \setminus B$. So Theorem 12.32.15 applies, and the proof of Theorem 12.32.17 goes through with this $B$. The morphism $W \to Y$ is an isomorphism over $X \setminus B$, and $Y$ is log good there. $\square$

Over the generic points $\eta_i$ of the curves $C_i$ in $B$, nothing controls the boundary of $W$, because [CP19, Proposition 4.4] has no boundary clause. So the log bad image of $W$ is a closed subset of $B$ that may contain the curves $C_i$. Theorem 12.32.22 repairs points, not curves, so this is not enough for $\mathrm{K1}^{\log}$. What is missing is a repair of the boundary over the closed points of $S$. Let $Q \to Y_S$ be the output of Lemma 12.32.12 and $B_Q$ the reduced preimage of $E$ on $Q$. Then $Q$ is regular of dimension 3, and $B_Q$ is snc over $S^*$.

**Remark 12.32.39 (what does not repair the boundary).** We list the tools we checked, and why each fails over $S$.

1. [CJS20, Corollary 0.4] with $B_Q$ as the scheme to resolve gives an isomorphism only over the complement of $\operatorname{Sing} B_Q$. The double curves of $B_Q$ over $S^*$ lie in $\operatorname{Sing} B_Q$, and they do not lie over the closed points of $S$.
2. [CJS20, Theorems 0.3 and 5.9] with one component of $B_Q$ as the scheme and the others as the boundary need an snc boundary, and the other components need not be snc near the closed fibre. They also protect only the points that are regular in the sense of the boundary, not transversal crossings. The whole of $B_Q$ cannot be the boundary, because it is not snc.
3. [CJS20] applied to the closed fibre of $Q$ makes the reduced preimage of the closed fibre snc. It says nothing about the strict transforms of the components of $B_Q$ that dominate $S$.
4. [CP19, Proposition 4.3] gives an isomorphism only off the preimage of the singular locus. It has the defect of item 1.
5. Proposition 12.21.18 needs an algebraically closed field, a quasi-projective 4-fold and a regular hypersurface. It does not apply over $S$, whose residue fields $\kappa(\eta_i)$ are function fields of curves.
6. [CPS26, Corollary 1.7] applied to the ideal of $B_Q$ puts its centers in the zero set of the weak transform, which is $B_Q$, and in the locus of maximal order. This locus can meet the preimage of $S^*$, for example along the double curves of $B_Q$ when the maximal order is 2.

**Question 12.32.40 ($\mathrm{SNC}_3^{\rm iso}$).** Let $T$ be a regular, excellent, integral semilocal scheme of dimension 3 with closed points $t_1, \dots, t_r$, and put $T^* = T \setminus \{t_1, \dots, t_r\}$. Let $Q \to T$ be a projective birational morphism with $Q$ regular and integral, and let $B_Q$ be a reduced divisor on $Q$ that contains the fibre over $\{t_1, \dots, t_r\}$ and is snc over $T^*$. Is there a finite sequence of blowups of $Q$ along regular centers that lie over $\{t_1, \dots, t_r\}$, after which the reduced preimage of $B_Q$ is snc?

We know no reference for a positive answer. The question asks for an embedded resolution of a surface in a regular 3-fold with an isomorphism clause over the locus where it is already snc. It is close to the embedded resolution with an isomorphism clause in Remark (2) after Theorem 12.16.38. The referee suggested checking whether a variant of [CJS20] with a different initial history, with other old and new components, protects the snc points. We did not check this.

**Proposition 12.32.41 (Theorem $\mathrm{A}^{\log}$ given $\mathrm{SNC}_3^{\rm iso}$).** Assume that Question 12.32.40 has a positive answer. Let $(X, E, D, G)$ be log data over $k$. Then there are a projective birational $\sigma \colon W \to X$ with $W$ integral and a finite set $F \subseteq Z$ of closed points such that $\sigma$ is an isomorphism over $U$, $J \mathcal{O}_W$ is invertible, and $W$ is log good over $X \setminus F$. Also, over $X \setminus F$ the ideal $J \mathcal{O}_W$ is $\mathcal{O}_W(-M)$ for an effective divisor $M$ supported in the boundary.

Lean: none.

Status: proved here, given a positive answer to Question 12.32.40, Theorem 12.21.2 and [CJS20, Lemma 3.2].

*Proof.* Stage 1. Let $Y$ be the model of Proposition 12.32.5, and put $B = B^{\log}(Y)$ and $G_0 = X \setminus B$. By Proposition 12.32.37, $B \subseteq Z$ is closed with $\dim B \le 1$, and $Y$ is log good over $G_0$. If $B$ is finite, put $W_1 = Y$ and $F = B$, and go to the final blowup in Stage 3. Otherwise let $\eta_1, \dots, \eta_r$ be the generic points of the curves in $B$, and let $S$ and $S^*$ be as in Lemma 12.32.7.

Stage 2. Lemma 12.32.12 gives $f \colon Q \to Y_S$, projective and birational, an isomorphism over $Y_{S^*}$, with $Q$ regular and integral and $J \mathcal{O}_Q$ invertible. Let $B_Q$ be the reduced preimage of $E$ on $Q$. Over $S^*$ it is the boundary of $Y$, which is snc, because $S^* \subseteq G_0$. The fibre of $Q$ over the closed points $\eta_i$ of $S$ lies in the preimage of $E$, because $\eta_i \in B \subseteq Z \subseteq E$. So Question 12.32.40 applies, with $T = S$. It gives $Q' \to Q$, a composite of blowups along regular centers over the $\eta_i$, with $Q'$ regular and the reduced preimage of $B_Q$ snc. The centers lie in the preimage of $E$, so the reduced preimage of $B_Q$ is the reduced preimage of $E$ on $Q'$. The ideal $J \mathcal{O}_{Q'}$ is invertible, as the pullback of an invertible ideal to an integral scheme. The morphism $Q' \to Y_S$ is projective by the graph argument of Lemma 12.32.12, and it is an isomorphism over $Y_{S^*}$.

Stage 3. Lemma 12.32.13 gives $W_1 \to Y$, projective and birational, with $W_1 \times_X S \cong Q'$ and $W_1 \times_X G_0 \cong Y_{G_0}$. Let $F = B^{\log}(W_1)$. It is closed. It misses $G_0$, and it misses each $\eta_i$, because the local rings of $W_1$ over $\eta_i$ are local rings of $Q'$, with the same ideals of $J$ and of the boundary. As in the proof of Theorem 12.32.15, $F$ is a finite set of closed points of $Z$. Put $W = \operatorname{Bl}_{J \mathcal{O}_{W_1}} W_1$. As in the proof of Theorem 12.32.17, $W \to W_1$ is an isomorphism over $X \setminus F$, $J \mathcal{O}_W$ is invertible, $W$ is integral, and $\sigma \colon W \to X$ is projective and an isomorphism over $U$. So $W$ is log good over $X \setminus F$.

The ideal. Let $w \in W$ over $X \setminus F$. The local ring $\mathcal{O}_{W, w}$ is regular, so factorial [Mat, Theorem 20.3]. Let $A$ be the minimum of $\sigma^* D$ and $\sigma^* G$, coefficient by coefficient, near $w$. As in the Consequences after Proposition 12.16.36, $J \mathcal{O}_{W, w} = \mathcal{O}(-A) \cdot (\mathcal{O}(-D') + \mathcal{O}(-G'))$ with $D' = \sigma^* D - A$ and $G' = \sigma^* G - A$ without common component. In a factorial local ring the ideal generated by two elements without common prime factor is principal only if it is the unit ideal. So $J \mathcal{O}_{W, w} = \mathcal{O}(-A)$. The support of $A$ lies in $\operatorname{Supp} \sigma^* D \subseteq \sigma^{-1}(E)$. These local divisors $A$ agree on overlaps, so they define $M$. $\square$

### Conditional on [CPS26]

Everything in this subsection is conditional on the preprint [CPS26] of Cossart, Piltant and Schober. It is version 1, and it has not been refereed (Remark 12.29.27). We use only its Corollary 1.7, in the form of Remark 12.29.27, item 4: on a regular excellent Noetherian scheme of dimension at most 3 with an snc boundary, and for a nonzero ideal $K \ne (1)$, there is a finite sequence of blowups along regular centers such that each center lies in the zero set of the weak transform $K_i$ and in the locus of maximal order of $K_i$, each center has simple normal crossings with the exceptional divisor and the reduced preimage of the boundary, and at the end the total transform of $K$ is locally principal and the reduced total transform of $K$ together with the reduced preimage of the boundary is snc. Here the weak transform is the total transform divided by the power of the exceptional divisor given by the maximal order. We call such a sequence a *CPS sequence for $K$*. No result outside this subsection depends on it.

A CPS sequence is not a CP sequence. Its centers lie in the zero set of the weak transform, and they can lie where the total transform is already principal (Remark 12.29.27, item 5). So Lemma 12.32.3 does not hold for CPS sequences. The replay needs less than Lemma 12.32.3, and the next lemma shows that CPS sequences give this much.

**Lemma 12.32.42 (exact replay with CPS, conditional).** Let $P$ be a regular, Noetherian, integral, excellent scheme of dimension 3 with an snc divisor $D_P$, let $O \subseteq P$ be open, and let $K \ne (1)$ be a nonzero ideal on $P$. Assume that $K|_O$ is the unit ideal, or the ideal of one reduced closed point $q$ of $O$ with $\dim \mathcal{O}_{P, q} = 2$. Let $P' \to P$ be a CPS sequence for $(K, D_P)$. Then $P' \times_P O \cong O$ in the first case, and $P' \times_P O \cong \operatorname{Bl}_q O$ over $O$ in the second case.

Lean: none.

Status: conditional on [CPS26, Corollary 1.7], as quoted in Remark 12.29.27, item 4.

*Proof.* The zero set of each weak transform lies in the preimage of the zero set of the one before, because the total transform is the weak transform times a power of the exceptional ideal. So every center lies over $V(K)$.

In the first case $V(K)$ does not meet $O$, so no center meets the preimage of $O$.

In the second case, as long as no center meets the preimage of $O$, this preimage is $O$, and the weak transform restricted to $O$ is $K|_O$, because the exceptional divisors do not meet $O$. Its zero set in $O$ is $\{q\}$, and its order at $q$ is 1, because the maximal ideal of a regular local ring has order 1. Let $C$ be the first center that meets $O$. It lies in the zero set of the weak transform, so $C \cap O = \{q\}$ as sets, and $q$ is the generic point of $C$, because $C \cap O$ is a nonempty open subset of the irreducible set $C$. The center is regular, so $C \cap O$ is the reduced point $q$. The center lies in the locus of maximal order, and $q$ has order 1, so the maximal order is 1 at this step. After the blowup the total transform of $K$ over the preimage $O'$ of $O$ is $\mathfrak{m}_q \mathcal{O}_{O'} = \mathcal{O}(-H)$, where $H$ is the exceptional divisor, and the weak transform is the total transform divided by $\mathcal{O}(-H)^1$. So it is the unit ideal over $O'$, and no later center meets $O'$. So $P' \times_P O \cong \operatorname{Bl}_q O$. If no center met $O$, the total transform of $K$ would still be $\mathfrak{m}_q$ at $q$, which is not principal, against the final property of the sequence. $\square$

This agrees with Remark 12.29.27, item 5. [CPS26] does not give the strong form, but over an open set where the ideal is the maximal ideal of one point of local dimension 2, it blows up exactly this point and nothing else.

**Theorem 12.32.43 (Theorem $\mathrm{A}^{\log}$, conditional).** Let $(X, E, D, G)$ be log data over a field $k$. Then the conclusion of Proposition 12.32.41 holds: there are a projective birational $\sigma \colon W \to X$ with $W$ integral and a finite set $F \subseteq Z$ of closed points such that $\sigma$ is an isomorphism over $U$, $J \mathcal{O}_W$ is invertible, $W$ is log good over $X \setminus F$, and $J \mathcal{O}_W$ is a monomial in the components of the boundary over $X \setminus F$.

Lean: none.

Status: conditional on [CPS26, Corollary 1.7], as quoted in Remark 12.29.27, item 4. Otherwise proved here, given [CJS20, Lemma 3.2].

*Proof.* Stage 1 is as in the proof of Proposition 12.32.41: $Y$ is the model of Proposition 12.32.5, $B = B^{\log}(Y)$, $G_0 = X \setminus B$, and we may assume that $B$ contains curves, with generic points $\eta_i$, and that $S$ and $S^*$ are as in Lemma 12.32.7.

Stage 2. We repeat Lemma 12.32.12, with CPS sequences in place of CP sequences, and we carry the boundary $D_j$, the reduced preimage of $E$ on $P_j$. At the start $P_0 = S$, and $D_0 = E \times_X S$ is snc, as a localization of an snc divisor. Each scheme $P_j$ is regular, integral, excellent and of dimension 3, by Step 1 of Lemma 12.32.12.

The replay. The centers $Z_j$ of $Y$ have codimension 2 (Proposition 12.32.5, part 1), so over $S^*$ only cases (a) and (c) of Step 2 of Lemma 12.32.12 occur: $K_j|_{O_j}$ is the unit ideal, or the ideal of a reduced closed point of $O_j$ of local dimension 2. If $K_j = (1)$, put $P_{j+1} = P_j$. Otherwise let $P_{j+1} \to P_j$ be a CPS sequence for $(K_j, D_j)$. By Lemma 12.32.42, $P_{j+1} \times_S S^* \cong Y_{j+1, S^*}$ over $Y_{j, S^*}$. The total transform of $K_j$ on $P_{j+1}$ is locally principal and nonzero, so invertible, and the universal property gives $h_{j+1}$ as in Lemma 12.32.12, projective, birational, and an isomorphism over $S^*$. The centers lie over $V(K_j)$, so over $Z_j$, so over $Z \subseteq E$. So each exceptional divisor lies in the preimage of $E$, and the divisor with which each center has simple normal crossings is the current reduced preimage of $E$. By [CJS20, Lemma 3.2] this preimage stays snc after each blowup. So $D_{j+1}$ is snc.

The principalization. On the regular scheme $P_N$ write $L = J \mathcal{O}_{P_N} = \mathcal{O}(-A) L'$ as in the Conventions, with $V(L')$ the locus where $L$ is not invertible. It does not meet the preimage of $S^*$, because $Y$ is good over $S^*$. If $L' = \mathcal{O}$, put $Q = P_N$. Otherwise let $Q \to P_N$ be a CPS sequence for $(L', D_N)$. Its centers lie over $V(L')$, so they miss the preimage of $S^*$, and they lie over the $\eta_i \in Z \subseteq E$. At the end $L' \mathcal{O}_Q$ is invertible, so $J \mathcal{O}_Q = \mathcal{O}(-A) \mathcal{O}_Q \cdot L' \mathcal{O}_Q$ is invertible. The scheme $Q$ is regular, $Q \cong P_N$ over $S^*$, and by [CJS20, Lemma 3.2] the reduced preimage of $E$ on $Q$ is snc. We apply the sequence to $L'$ and not to $L$. A CPS sequence for $L$ could blow up over $S^*$, for example to make $V(L)_{\rm red}$ snc, and this would destroy the isomorphism over $S^*$.

Stage 3 is as in the proof of Proposition 12.32.41, with $Q$ in place of $Q'$. The monomial clause is proved there. $\square$

**Theorem 12.32.44 (Theorem C (2), conditional).** Let $k$ be a field. An *input for $\mathrm{RelPrinc}^{\log}_{4, \rm closed}(k)$* consists of log data $(X, E, D, G)$ over $k$, a closed point $s \in Z$ with $X_s$ and $X_s^*$ as in Definition 12.32.20, and a projective birational $f \colon Y \to X_s$ with $Y$ integral, such that (H1) holds and (H2$^{\log}$) $Y^* = f^{-1}(X_s^*)$ is regular, $J \mathcal{O}_{Y^*}$ is invertible, and $f^{-1}(E)_{\rm red}$ is snc on $Y^*$. A *repair* is a repair $g \colon Y' \to Y$ in the sense of Definition 12.32.20 such that $(f g)^{-1}(E)_{\rm red}$ is snc. Assume that every such input has a repair. Then for all log data $(X, E, D, G)$ over $k$ there is a projective birational $\sigma \colon W \to X$ with $W$ regular and integral, $\sigma$ an isomorphism over $X \setminus Z$, $J \mathcal{O}_W$ invertible, and $\sigma^{-1}(E)_{\rm red}$ snc.

Lean: none.

Status: proved here, given Theorem 12.32.43, so conditional on [CPS26]. With Proposition 12.32.41 in place of Theorem 12.32.43, it holds given a positive answer to Question 12.32.40 instead.

*Proof.* Theorem 12.32.43 gives a model $W$, an isomorphism over $U$, whose log bad image is a finite set of closed points. Run the induction of the proof of Theorem 12.32.22 with "log good" in place of "good". At a point $s$ of the log bad image, $W \times_X X_s$ is an input: (H1) holds as before, and (H2$^{\log}$) holds because the points of $X_s^*$ are not closed in $X$, so $W$ is log good over them. Lemma 12.32.13 glues a repair, and the new log bad image misses $s$, because log goodness depends only on the local rings with the ideals of $J$ and of the boundary. $\square$

**Corollary 12.32.45 (K1 from the log local problem, conditional).** Let $k$ be algebraically closed of characteristic $p > 0$, and assume that every input for $\mathrm{RelPrinc}^{\log}_{4, \rm closed}(k)$ has a repair. Then Conjecture 12.16.37 and K1 hold over $k$.

Lean: none.

Status: proved here, given Theorem 12.32.44 and Theorem 12.16.38, so conditional on [CPS26].

*Proof.* The data of Conjecture 12.16.37 are log data in our sense, and the conclusion of Theorem 12.32.44 is the conclusion of the conjecture, with the isomorphism over $U \setminus (\operatorname{Supp} D \cap \operatorname{Supp} G) = X \setminus Z$. Theorem 12.16.38 gives K1. $\square$

Theorem 12.32.22 needs neither [CPS26] nor Question 12.32.40: K1 follows from $\mathrm{RelPrinc}_{4, \rm closed}$ unconditionally, given Theorem 12.21.2.

### Comparison with Corollary 12.16.35

**Remark 12.32.46 (two reductions of K1).** Corollary 12.16.35 reduces K1 to two inputs:

- (G) a projective model $W_0 \to X$, an isomorphism over $U$, with $I \mathcal{O}_{W_0}$ invertible and $\operatorname{Sing} W_0$ finite;
- (L) a formal resolution, by blowups over the closed point, of the isolated singular points of $W_0$.

Theorem 12.32.22 reduces K1 to Theorem 12.32.17, which is proved, and to $\mathrm{RelPrinc}_{4, \rm closed}$.

1. The global input. Theorem 12.32.17 gives (G'): a projective model, an isomorphism over $U$, with $I$ invertible, that is regular over the complement of a finite set $F$ of closed points of $X$. (G) implies (G'), because the image of a finite set is finite. The converse fails in general, because the fibres over $F$ can have positive dimension. So (G') is weaker than (G), and it is proved, while (G) is open.
2. The local input. $\mathrm{RelPrinc}_{4, \rm closed}$ must repair a whole fibre $\sigma^{-1}(s)$, which can be a surface on which $I$ is not invertible and along which $W$ is singular. (L) only resolves an isolated singular point at which $I$ is already invertible. So $\mathrm{RelPrinc}_{4, \rm closed}$ is a harder local statement than (L). We do not know whether (L) implies it. Nor do we know whether it implies (L), since (L) is stated for isolated singular points that need not come from inputs with (H1) and (H2).
3. Neither reduction is known to imply the other. Theorem 12.32.22 trades an open global input for a harder local one, and its global half is proved. So the whole open content of K1 now sits at finitely many closed points, in the form $\mathrm{RelPrinc}_{4, \rm closed}$.
4. Remark (3) after Corollary 12.16.35 suggests localizing the remaining problem at finitely many closed points of $U$. Theorem 12.32.22 makes this precise. The gluing is by Lemma 12.32.13, a blowup of a coherent ideal that agrees with the given model over an open set. It needs no formal patching and no approximation, because $\mathrm{RelPrinc}_{4, \rm closed}$ is posed over the algebraic local scheme $\operatorname{Spec} \mathcal{O}_{X, s}$. Proposition 12.32.25 passes to the completion when this is useful.
5. Section 12.31 glues chart procedures under a hypothesis of equal integral closures on an atlas; the reduction of Theorem 12.32.22 needs no atlas with equal integral closures, because it glues one closed point at a time to one global model.
6. We do not know whether K1 implies $\mathrm{RelPrinc}_{4, \rm closed}$. Given a resolution $W' \to X$, a repair of a given input needs a resolution that dominates $Y$ and is an isomorphism over the good locus of $Y$. This is a strong form of K1 relative to a given model.

**Problem 12.32.47 (open problems).**

1. Prove $\mathrm{RelPrinc}_{4, \rm closed}(k)$, in general or for the models of Examples 12.32.33 to 12.32.35. By Theorem 12.32.22 this is the whole remaining content of K1.
2. Answer Question 12.32.40.
3. In Example 12.32.34 with $b \ge 1$, find where the finite set $F$ lies on $L_2$, for some choice of the CP sequences.
4. Prove Theorem 12.32.15 for a model $Y$ that is not a composite of blowups along integral centers, for a proper model $Y$, and for a set $B$ of dimension 2.
5. Decide whether an input that has a projective repair has a repair in blowup form (Remark 12.32.27). The global forms of $\mathrm{RelPrinc}_{4, \rm closed}(k)$ are equivalent, given Theorem 12.35.2 (Theorem 12.50.14).
6. Choose the global step $W$ so that $\mathrm{RelPrinc}_{4, \rm closed}$ at the points of $F$ becomes a toric problem. For instance, assume that the output of a local toric procedure at $s$ and the model $W$ agree over the punctured spectrum of $\mathcal{O}_{X, s}$. Does the procedure then give a repair of $W \times_X X_s$? For a general input in place of $W \times_X X_s$ the answer is no (Example 12.40.16), and Theorem 12.40.11 gives a repair when the ideal that defines the input is a log ideal on the output near the closed fibre, but for the models $W$ themselves this is open. An isomorphism over the punctured spectrum gives only a birational map from the output of the procedure to $W \times_X X_s$, and we do not know that it extends to a morphism over $s$.

### Exercises

1. Let $T$ be a regular Noetherian scheme. Show that its connected components are open and integral, and that a regular closed subscheme of $T$ is a finite disjoint union of integral regular closed subschemes. Hint: a regular local ring is a domain, so two irreducible components cannot meet.
2. In Lemma 12.32.28, give an example where $C'_j$ is regular but its closure $C_j$ is singular. Hint: take $T = \mathbb{A}^2_k$, $T'$ the complement of the origin, and $C'_0$ the cusp $y^2 = x^3$ with the origin removed.
3. Show that the surface $\Sigma = \{y = 0, \ z^p + w^4 + w^5 = 0\}$ of Example 12.32.34 is singular exactly along $L_1$ and $L_2$, in every characteristic $p \ge 7$. Hint: $\partial_z z^p = 0$, and $5$ is a unit.
4. In Example 12.32.33, check that $R_2 \in Z$ for all $a, b \ge 0$ with $a + b \ge 1$. Hint: $R_2$ has $x = y = 0$, and $F(R_2) = z_1^p + w_0^4 + w_0^5$.
5. Let $A$ be a factorial local ring, and let $f, g \in A$ be nonzero without common prime factor. Show that $(f, g)$ is principal only if it is the unit ideal. Hint: if $(f, g) = (h)$, then $h$ divides $f$ and $g$.
6. Let $C$ be an integral closed subscheme of a Noetherian scheme $T$, and let $T' \subseteq T$ be open. Show that $\operatorname{Bl}_C T \times_T T' = \operatorname{Bl}_{C \cap T'} T'$, and that this is $T'$ if $C \cap T' = \emptyset$. Hint: [Stacks, Tag 0805], and the blowup along the unit ideal is the identity.
7. Prove that a closed subset of $X$ without points of height at most 2 has dimension at most 1. Hint: use [Har, Chapter II, Exercise 3.20].
8. Show that the hypothesis (H1) in Definition 12.32.20 holds for $W \times_X X_s$ when $W$ is a model from Theorem 12.32.17 and $s \in F$. Hint: $X_s \cap U = X_s \setminus Z$.

### What this section does not prove

- K1 for any new instance. Theorem 12.32.17 gives a projective model that is good off finitely many closed points, not a resolution.
- The strong form $\mathrm{Princ}_4$, or a model that is a composite of blowups along regular centers. The models of Theorems 12.32.15 and 12.32.17 are blowups of coherent ideals whose centers are in general not regular.
- Where the finite set $F$ lies, beyond $F \subseteq B \cap Z$ in Theorem 12.32.15 and $F \subseteq R \cup T$ in Proposition 12.32.31.
- $\mathrm{RelPrinc}_{4, \rm closed}$, in any case.
- That $\mathrm{RelPrinc}_{4, \rm closed}$ is necessary for K1, or that it follows from K1.
- The snc clause of Theorem A without [CPS26] or a positive answer to Question 12.32.40. Lemma 12.32.42, Theorem 12.32.43, Theorem 12.32.44 and Corollary 12.32.45 are conditional on the unrefereed preprint [CPS26].
- Theorem R for a model that is not a composite of blowups along integral centers, or for a bad set of dimension 2.
- The existence of étale charts as in Example 12.32.35 for a general pair.

### Status

- Theorem 12.32.17 (Theorem A), Theorem 12.32.15 (Theorem R), Lemma 12.32.13 (Lemma B) and Theorem 12.32.22 (Theorem C) are proved here, given Theorem 12.21.2, that is [CP19, Proposition 4.4], Theorem 12.5.7 and [Stacks, Tag 0C5R].
- Propositions 12.32.29 and 12.32.31 and Corollary 12.32.32 are proved here, and the last two claims of Proposition 12.32.29 and Corollary 12.32.32 use Theorem 12.32.15.
- Propositions 12.32.37, 12.32.38 and 12.32.41 are proved here. Proposition 12.32.41 assumes a positive answer to Question 12.32.40, which is open.
- Lemma 12.32.42, Theorem 12.32.43, Theorem 12.32.44 and Corollary 12.32.45 are conditional on [CPS26, Corollary 1.7]. The preprint has not been refereed.
- $\mathrm{RelPrinc}_{4, \rm closed}$ and Question 12.32.40 are open.
- No result of this section is formalized in Lean.

The results come from a research note of this project and a referee report. While we checked the note, we corrected these points. (1) Theorem A has the final blowup $W = \operatorname{Bl}_{I \mathcal{O}_{W_1}} W_1$, so that $I \mathcal{O}_W$ is invertible everywhere. With it Theorem A dominates Corollary 12.16.4 in every clause for quasi-projective $X$ and adds projectivity; its isomorphism clause is the same, not better (Remark 12.32.18). (2) The equivalence of the pointwise and semilocal forms of the local problem holds in the form "for all inputs" (Remark 12.32.23 (a)). For a fixed model it holds for repairs in blowup form, by Lemma 12.16.34, part 4 (Remark 12.32.23 (b)). (3) Example 12.32.26 uses the curve $x y + x^3 + y^3 = 0$, which is nodal in every characteristic, and not $y^2 = x^2 (x + 1)$, which is a cusp in characteristic 2. (4) In Remark 12.32.21, item 4, the ideal is the ideal of the point $s$, so that $s \in Z$. (5) [CP19, Proposition 4.4] is cited through Theorem 12.21.2. The direct quotation is Theorem 12.21.2; Proposition 12.16.9 uses it. (6) The results that use [CPS26] are marked as conditional on an unrefereed preprint. (7) Lemma 12.32.12, Step 1, checks that every intermediate scheme has dimension exactly 3, so that [CP19] applies. (8) The numbering of [CP19] is that of arXiv:1412.0868v2, and we did not check it against the printed version. (9) Theorem R replaces $B$ by $B \cap Z$ and concludes $F \subseteq B \cap Z$. (10) In Example 12.32.34 the centers of Stage $\beta$ lie over $Z \cap \{w z = 0\}$ (Lemma 12.27.19, part 4), which does not meet $L_2$, and $p \ge 7$. (11) Example 12.32.35 makes no claim about the case $a = 0$ beyond Corollary 12.28.22. (12) Example 12.32.33 does not use Proposition 12.16.36. The reason why procedure 2 cannot run after the finish is that the model is then no longer the toric situation of procedure 2. (13) The claim that a toric procedure that agrees with the model over a punctured neighbourhood solves the local problem was a gap. It is stated as open in Problem 12.32.47, item 6. (14) The claims of Remark 12.32.36 hold for the weak target only, and $\mathrm{RelPrinc}_{4, \rm closed}$ is shown to be sufficient for K1, not necessary. (15) Section 12.31 is mentioned only for its gluing approach (Remark 12.32.46, item 5).

### Notes and references

The reduction of K1 to finitely many closed points follows Remark (3) after Corollary 12.16.35, and the replay makes it work with the procedure of Cossart and Piltant over a semilocal base. The relative projective extension is a blowup of a coherent ideal, in the style of Lemma 12.16.34. The log clause follows the boundary bookkeeping of Section 12.29. The cited results are these.

- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535, arXiv:1412.0868v2. We use the numbering of the arXiv version, and we did not check it against the journal. Used: Proposition 4.4, through Theorem 12.21.2, for the CP sequences; Proposition 4.3 in Remark 12.32.39.
- [CPS26] V. Cossart, O. Piltant and B. Schober, Principalization of ideals using desingularization, preprint, arXiv:2611.36073v1 (2026), not refereed. Used: Corollary 1.7, through Remark 12.29.27, in Lemma 12.32.42, Theorem 12.32.43, Theorem 12.32.44, Corollary 12.32.45 and Remark 12.32.39.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Mathematics 2270, Springer, 2020. Used: Lemma 3.2 for the snc clause; Theorem 0.3, Corollary 0.4 and Theorem 5.9 in Remark 12.32.39.
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978), 151-207. Used: resolution of excellent surfaces, through Theorem 12.5.7, in Lemma 12.32.4.
- [Har] R. Hartshorne, Algebraic Geometry, Springer, 1977. Used: Chapter II, Exercise 3.20, Exercise 4.9, Exercise 5.15, Lemma 7.9, Proposition 7.16 and Theorem 7.17.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Theorem 20.3 (regular local rings are factorial) and Theorem 23.7.
- [Stacks] The Stacks Project. Used: Tag 0805 (blowup and flat base change), Tag 080L (composites of blowups), Tag 02JU (the dimension formula) and Tag 0C5R (factorization of birational morphisms of regular surfaces).
- [EGA4] A. Grothendieck and J. Dieudonné, Éléments de géométrie algébrique IV, Publ. Math. IHÉS 20, 24, 28, 32 (1964-1967). Used: 6.8.3, 8.8.2 and 8.10.5.
