---
title: The cases of Target T8 that are proved
nodes: [SG0000001J, SG0000001V, SG0000001B, SG0000001D, SG0000001E, SG0000001G, SG0000001K, SG0000001M, SG0000001N, SG00000009, SG000000BV, SG000000BQ, SG000000C9]
sources: [CP19, KK05, Cut20, Tem13, Tem17, dJ96, ILO14, Lip78, Ful93, Mat, Har, EGA4]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The cases of Target T8 that are proved

Target T8 is open for each prime $p$ (Conjecture 12.1.1). Some special cases of it have complete proofs. This section collects them. For each case we give a full proof, or a citation with the theorem number that the handbook records for it. We also test several cases that look like they should be easy, and we say what each of them gives and what it does not give.

The cases fall into four groups. The first group is the class of varieties that already have a regular modification. For such a variety Target T8 holds with no hypothesis. We show that the class contains the toric varieties, the varieties that are smooth over a variety of dimension at most 3, the products of two varieties of dimension at most 3 over a perfect field, and the cones over regular 3-folds. The second group is a statement in codimension at most 3: each integral 4-fold has a proper birational model that is regular over the complement of a finite set of closed points (Theorem 12.10.11). It reduces the global problem to finitely many local problems at closed points, and it does not solve them. The third group is about Abhyankar valuations. Their local uniformization is known, and we prove that a patching theorem for them alone has the full conclusion of Target T8 (Proposition 12.10.16). The fourth group is the inseparable and altered forms of Temkin, de Jong and Gabber. We explain why none of them gives Target T8.

The section ends with a table of the cases of the kernels K1, K2 and K3 that are proved. Section 12.8 proves or cites these cases, and we do not repeat the proofs.

### Conventions

Let $p$ be a prime and let $k$ be a field of characteristic $p$, unless we say otherwise. A *variety* is an integral separated scheme of finite type over $k$. For a variety $X$ we write $\operatorname{Reg} X$ for its regular locus, which is open (Theorem 12.3.6), and $\operatorname{Sing} X$ for its complement. We write $\operatorname{ZR}_X$ for the set of the valuations of $k(X)/k$ with a center on $X$ (Section 12.3). For a variety $X$ and a point $x$ of $X$ we use the dimension formula $\dim \mathcal{O}_{X,x} + \dim \overline{\{x\}} = \dim X$ [Har, Exercise II.3.20]. So a point of a 4-fold is closed if and only if its local ring has dimension 4.

**Definition 12.10.1 (regular modification).** Let $X$ be a variety. A *regular modification* of $X$ is a proper birational morphism $X' \to X$ with $X'$ regular. We write $\mathcal{R}(k)$ for the class of the varieties over $k$ that have a regular modification.

By Remark 12.4.2 we may take $X'$ integral, so $X'$ is a variety. Target T8 asks that each variety of dimension 4 over $k$ whose valuations in $\operatorname{ZR}_X$ have local uniformization lies in $\mathcal{R}(k)$. The statement $\mathrm{Res}_4(k)$ of Definition 12.1.2 says that each variety of dimension 4 over $k$ lies in $\mathcal{R}(k)$.

### Varieties that already have a regular modification

**Proposition 12.10.2 (Target T8 on the class $\mathcal{R}(k)$).** Let $X$ be a variety of dimension 4 over $k$ with a regular modification $X' \to X$. Then the conclusion of Target T8 holds for $X$, with no hypothesis on the valuations. Each $\nu \in \operatorname{ZR}_X$ has a center on $X'$, and this center is a regular point. In particular each $\nu \in \operatorname{ZR}_X$ has local uniformization in the existence form (Definition 12.1.3, part 3).

Lean: this statement is not in Lean.

Status: proved here.

*Proof.* The conclusion of Target T8 is the existence of a regular modification, which we have. Let $\nu \in \operatorname{ZR}_X$. The morphism $X' \to X$ is proper, so $\nu$ has a center on $X'$ (Proposition 12.2.8). Each point of $X'$ is regular. $\square$

The proposition is trivial, but it shows where Target T8 is a real problem: only for varieties that are not known to lie in $\mathcal{R}(k)$. The next lemma gives the first members of the class.

**Lemma 12.10.3 (members of the class).** Let $X$ be a variety over $k$.

1. If $X$ is regular, then $X \in \mathcal{R}(k)$, with the identity.
2. Let $Y \to X$ be a proper birational morphism of varieties. If $Y \in \mathcal{R}(k)$, then $X \in \mathcal{R}(k)$.
3. Let $X^\nu \to X$ be the normalization. Then $X \in \mathcal{R}(k)$ if and only if $X^\nu \in \mathcal{R}(k)$.

Lean: this statement is not in Lean.

Status: proved here.

*Proof.* Part 1 is clear. Part 2: let $Y' \to Y$ be a regular modification. A composite of proper morphisms is proper, and a composite of birational morphisms is birational. So $Y' \to X$ is a regular modification.

Part 3. The normalization $X^\nu \to X$ is finite (Volume 4, Theorem 1.2.2, part 1), so it is proper, and it is birational. So part 2 gives one direction. Conversely, let $X' \to X$ be a regular modification with $X'$ integral. Each local ring of $X'$ is a regular local ring, so it is an integrally closed domain (Volume 1, Theorem 1.3.12). So $X'$ is normal. The morphism $X' \to X$ is dominant, so it factors through $X^\nu$ by the universal property of the normalization [Har, Exercise II.3.8]. The morphism $X' \to X^\nu$ is proper, because $X' \to X$ is proper and $X^\nu \to X$ is separated. It is birational, because both $X'$ and $X^\nu$ are birational over $X$. So $X' \to X^\nu$ is a regular modification. $\square$

The main tool for the next results is a base change of a resolution in dimension at most 3 along a flat morphism. We need a lemma on the irreducibility of such a base change.

**Lemma 12.10.4 (base change along a flat morphism).** Let $f \colon X \to Y$ be a flat morphism of varieties, let $g \colon Y' \to Y$ be a proper morphism with $Y'$ a variety, and let $U \subseteq Y$ be a nonempty open set such that $g$ is an isomorphism over $U$. Put $X' = X \times_Y Y'$, with the projections $g' \colon X' \to X$ and $f' \colon X' \to Y'$.

1. The set $f^{-1}(U)$ is a nonempty open subset of $X$, and $g'$ is proper and an isomorphism over $f^{-1}(U)$.
2. The scheme $X'$ is irreducible, and its generic point lies over $f^{-1}(U)$.
3. If $X'$ is reduced, then $X'$ is a variety and $g'$ is birational.

Lean: this statement is not in Lean.

Status: proved here.

*Proof.* Part 1. A flat morphism has the going down property [Mat, Theorem 9.5]. Let $\xi$ be the generic point of $X$. Each generization of $f(\xi)$ is the image of a generization of $\xi$, and $\xi$ has no generization other than itself. So $f(\xi)$ is the generic point of $Y$, which lies in $U$. So $\xi \in f^{-1}(U)$, and $f^{-1}(U)$ is not empty. The morphism $g'$ is a base change of the proper morphism $g$, so it is proper. Over $f^{-1}(U)$ it is the base change of $g^{-1}(U) \to U$, which is an isomorphism.

Part 2. The morphism $f'$ is a base change of $f$, so it is flat. Let $\zeta$ be the generic point of an irreducible component of $X'$. By going down for $f'$, each generization of $f'(\zeta)$ is the image of a generization of $\zeta$, and $\zeta$ has no generization other than itself. So $f'(\zeta)$ is the generic point of $Y'$. The open set $g^{-1}(U)$ of $Y'$ is not empty, because it is isomorphic to $U$, so it contains the generic point of $Y'$. So $\zeta$ lies in the open set $X'_U = f'^{-1}(g^{-1}(U))$, which is isomorphic to $f^{-1}(U)$ by part 1. The scheme $f^{-1}(U)$ is a nonempty open subscheme of the integral scheme $X$, so it is irreducible. So all the generic points of the irreducible components of $X'$ lie in one irreducible subset $X'_U$. A Noetherian scheme is the union of the closures of these generic points. So $X'$ is the closure of the generic point of $X'_U$, and it is irreducible.

Part 3. An irreducible reduced scheme is integral. The scheme $X'$ is of finite type and separated over $X$, so it is a variety. The morphism $g'$ is an isomorphism over the dense open set $f^{-1}(U)$, so it is birational. $\square$

**Proposition 12.10.5 (varieties smooth over a variety of dimension at most 3).** Let $f \colon X \to Y$ be a smooth morphism of varieties over any field $k$, with $\dim Y \le 3$. Then:

1. $\operatorname{Reg} X = f^{-1}(\operatorname{Reg} Y)$.
2. There is a regular modification $X' \to X$ that is an isomorphism over $\operatorname{Reg} X$. In particular $X \in \mathcal{R}(k)$.

Lean: this statement is not in Lean.

Status: proved here, given Theorem 2.1.4 (Cossart and Piltant [CP19]).

*Proof.* Part 1. Let $x \in X$ and $y = f(x)$. The map $\mathcal{O}_{Y,y} \to \mathcal{O}_{X,x}$ is a flat local homomorphism, because $f$ is smooth, hence flat. Its closed fibre $\mathcal{O}_{X,x}/\mathfrak{m}_y \mathcal{O}_{X,x}$ is a local ring of the fibre $X_y$. This fibre is smooth over the field $\kappa(y)$, so its local rings are regular (Volume 1, Theorem 1.8.23). If $\mathcal{O}_{Y,y}$ is regular, then $\mathcal{O}_{X,x}$ is regular by [Mat, Theorem 23.7 (ii)]. If $\mathcal{O}_{X,x}$ is regular, then $\mathcal{O}_{Y,y}$ is regular by Volume 1, Theorem 1.9.1.

Part 2. The variety $Y$ is reduced, Noetherian and excellent (Volume 1, Corollary 5.2.9), and its dimension is at most 3. By Theorem 2.1.4 there is a proper birational morphism $g_1 \colon Y_1 \to Y$ with $Y_1$ regular that is an isomorphism over $\operatorname{Reg} Y$. Let $Y'$ be the connected component of $Y_1$ that contains the point over the generic point of $Y$. As in Remark 12.4.2, $Y'$ is integral, open and closed in $Y_1$, and $g \colon Y' \to Y$ is proper. The open set $g_1^{-1}(\operatorname{Reg} Y)$ of $Y_1$ is isomorphic to $\operatorname{Reg} Y$, so it is irreducible, and it contains the point over the generic point. So it lies in $Y'$, and $g$ is an isomorphism over $U = \operatorname{Reg} Y$. This set is not empty, because the generic point of $Y$ is regular.

Put $X' = X \times_Y Y'$. The morphism $f' \colon X' \to Y'$ is smooth, as a base change of $f$, and $Y'$ is regular. By the argument of part 1, applied to $f'$, each local ring of $X'$ is regular. So $X'$ is regular, hence reduced. Lemma 12.10.4 shows that $X'$ is a variety and that $X' \to X$ is proper, birational, and an isomorphism over $f^{-1}(\operatorname{Reg} Y)$. By part 1 this set is $\operatorname{Reg} X$. $\square$

**Corollary 12.10.6 (products over a perfect field).** Let $k$ be a perfect field of characteristic $p$, and let $X_1$, $X_2$ be separated schemes of finite type over $k$ with $\dim X_1 \le 3$ and $\dim X_2 \le 3$. Assume that $X = X_1 \times_k X_2$ is integral. Then $X_1$ and $X_2$ are varieties, and $X \in \mathcal{R}(k)$.

Lean: this statement is not in Lean.

Status: proved here, given Theorem 2.1.4.

*Proof.* The projection $X \to X_1$ is flat and surjective, because it is a base change of $X_2 \to \operatorname{Spec} k$ and $X_2$ is not empty. So $X_1$ is irreducible, as the image of an irreducible space. For affine open sets $\operatorname{Spec} A_1 \subseteq X_1$ and $\operatorname{Spec} A_2 \subseteq X_2$ with $A_2 \ne 0$, the map $A_1 \to A_1 \otimes_k A_2$ is injective, because $A_2$ is a nonzero free $k$-module. A subring of a reduced ring is reduced. So $X_1$ is reduced, and it is a variety. The same holds for $X_2$.

By Theorem 2.1.4 and the argument of Proposition 12.10.5, part 2, each $X_i$ has a regular modification $X_i' \to X_i$ with $X_i'$ a variety, which is an isomorphism over the dense open set $U_i = \operatorname{Reg} X_i$. Since $k$ is perfect, $X_i'$ is smooth over $k$ (Volume 1, Theorem 1.8.25). So $X' = X_1' \times_k X_2'$ is smooth over $k$, and it is regular (Volume 1, Theorem 1.8.23). The morphism $X' \to X$ is proper, as a product of proper morphisms, and it is an isomorphism over the open set $U_1 \times_k U_2$.

We show that $X'$ is irreducible. Let $\zeta$ be the generic point of an irreducible component of $X'$. The projection $X' \to X_2'$ is flat, so by going down [Mat, Theorem 9.5] it maps $\zeta$ to the generic point of $X_2'$, which lies over $U_2$. In the same way $\zeta$ maps to the generic point of $X_1'$, which lies over $U_1$. So $\zeta$ lies in the open set of $X'$ over $U_1 \times_k U_2$. This open set is isomorphic to $U_1 \times_k U_2$, which is a nonempty open subscheme of the integral scheme $X$, so it is irreducible. As in the proof of Lemma 12.10.4, part 2, $X'$ is irreducible. It is regular, so it is integral. The morphism $X' \to X$ is an isomorphism over a dense open set, so it is birational. $\square$

The hypothesis that $k$ is perfect is used only to make $X_1' \times_k X_2'$ regular. Example 12.10.8 shows that this step fails over an imperfect field.

*The product is a resolution.* In Corollary 12.10.6 the morphism $X' \to X$ is a resolution of $X$, that is, an isomorphism over $\operatorname{Reg} X$. Indeed, $\operatorname{Reg} X = \operatorname{Reg} X_1 \times_k \operatorname{Reg} X_2$. Let $x \in X$ lie over $x_1 \in X_1$. The projection $X \to X_1$ is flat, so if $x$ is a regular point of $X$, then $x_1$ is a regular point of $X_1$ (Volume 1, Theorem 1.9.1), and the same holds for $X_2$. Conversely, over the perfect field $k$ the regular schemes $\operatorname{Reg} X_1$ and $\operatorname{Reg} X_2$ are smooth over $k$ (Volume 1, Theorem 1.8.25), so their product is smooth over $k$ and regular (Volume 1, Theorem 1.8.23). So $X' \to X$ is an isomorphism over $\operatorname{Reg} X = U_1 \times_k U_2$, it is proper, and $X'$ is integral and regular. One can also get this resolution from the fibration principle, Proposition 12.17.26, with $Y = X_1' \times_k X_2$, $U = Y$ and $T = X_2$. That route also needs $Y$ to be integral, and the argument is the same going down argument as in the proof above.

**Example 12.10.7 (a purely inseparable hypersurface of dimension 4).** Let $g \in k[x, y, w]$, and assume that $g$ is not a $p$-th power in $k(x, y, w)$. Let $X \subset \mathbb{A}^5_k$ be the hypersurface $z^p + g(x, y, w) = 0$, with coordinates $x, y, w, u, z$. The polynomial $T^p + g$ is irreducible over $k(x, y, w)$, because $-g$ is not a $p$-th power there, and it is monic in $z$. By the lemma of Gauss, $z^p + g$ is irreducible in $k[x, y, w, z]$, so $H = V(z^p + g) \subset \mathbb{A}^4_k$ is a variety of dimension 3. Then $X = H \times_k \mathbb{A}^1_u$, and the projection $X \to H$ is smooth. By Proposition 12.10.5, $X$ has a regular modification that is an isomorphism over $\operatorname{Reg} X = \operatorname{Reg} H \times_k \mathbb{A}^1_u$. So Conjecture 2.3.7 holds for $n = 4$ when $g$ does not depend on one of the four variables. The same holds when $g$ does not depend on one variable after a $k$-automorphism of the polynomial ring $k[x, y, w, u]$. Conjecture 2.3.7 for $n = 4$ and a general $g$ is open (node SG00000009). Example 12.8.8 treats the hypersurfaces $z^p + g$ from the point of view of K1.

**Example 12.10.8 (a product of regular curves that is not regular).** Let $p$ be odd, let $k = \mathbb{F}_p(t)$, and let $C \subset \mathbb{A}^2_k$ be the curve $y^2 = x^p - t$, with ring $A = k[x, y]/(y^2 - x^p + t)$.

1. *$C$ is regular.* The partial derivatives of $F = y^2 - x^p + t$ are $\partial F/\partial x = 0$ and $\partial F/\partial y = 2y$. By Volume 1, Corollary 1.8.22, $C$ is regular, and even smooth over $k$, at each point where $y$ does not vanish. A point where $y$ vanishes also satisfies $x^p - t = 0$. The polynomial $x^p - t$ is irreducible over $k$, so there is one such point, the maximal ideal $P = (y, x^p - t)$. In $A_P$ we have $x^p - t = y^2$, so $\mathfrak{m}_P = (y)$. A local domain of dimension 1 with a principal maximal ideal is a discrete valuation ring, so $A_P$ is regular. The point $P$ is not a smooth point, because both partial derivatives vanish there.
2. *$C \times_k C$ is integral.* Write $A \otimes_k A = k[x_1, x_2, y_1, y_2]/(y_1^2 - a_1, y_2^2 - a_2)$ with $a_i = x_i^p - t$. This ring is a free $k[x_1, x_2]$-module with basis $1, y_1, y_2, y_1 y_2$, so it embeds in $A \otimes_k A \otimes_{k[x_1, x_2]} k(x_1, x_2) = L$, where $L = k(x_1, x_2)[y_1, y_2]/(y_1^2 - a_1, y_2^2 - a_2)$. The elements $a_1$, $a_2$ and $a_1 a_2$ are not squares in $k(x_1, x_2)$, because $a_1$ and $a_2$ are distinct prime elements of $k[x_1, x_2]$. Since $p$ is odd, the characteristic is not 2, so $L$ is a field of degree 4 over $k(x_1, x_2)$. So $A \otimes_k A$ is a domain.
3. *$C \times_k C$ is not regular.* Let $Q$ be a point of $C \times_k C$ over $(P, P)$. In $k[x_1, x_2]/(a_1, a_2)$ we have $x_2^p - x_1^p = a_2 - a_1 = 0$, so $(x_2 - x_1)^p = 0$. So $Q$ is the maximal ideal $(y_1, y_2, x_1^p - t, x_2 - x_1)$ of $A \otimes_k A$, which equals $(y_1, y_2, x_2 - x_1)$, because $x_1^p - t = y_1^2$. Let $R$ be the localization of $k[x_1, x_2, y_1, y_2]$ at $M = (x_1^p - t, x_2 - x_1, y_1, y_2)$. It is a regular local ring of dimension 4, and $\pi = x_1^p - t$, $\delta = x_2 - x_1$, $y_1$, $y_2$ is a regular system of parameters. The two equations are $y_1^2 - \pi$ and $y_2^2 - \pi - \delta^p$. Both have the class $-\pi$ in $M/M^2$. So the ideal of $C \times_k C$ has an image of dimension 1 in $M/M^2$, and the maximal ideal of the local ring at $Q$ needs $4 - 1 = 3$ generators. The local ring has dimension 2. So it is not regular.

So over an imperfect field a product of two regular varieties need not be regular. The 4-fold $X = C \times_k C \times_k \mathbb{A}^2_k$ is integral and not regular. It still lies in $\mathcal{R}(k)$: the projection $X \to C \times_k C$ is smooth, and Proposition 12.10.5 applies to it. For the surface $C \times_k C$ one can use the theorem of Lipman [Lip78] (Volume 4, Theorem 2.2.1) in place of Theorem 2.1.4. The method of Corollary 12.10.6 does not apply to products of two regular factors that are not smooth over an imperfect field, and this section does not treat them.

**Example 12.10.9 (cones over regular 3-folds).** Let $V \subset \mathbb{P}^N_k$ be a closed subvariety of dimension 3 that is regular, with homogeneous prime ideal $I_V \subset k[x_0, \dots, x_N]$. Let $X = \operatorname{Spec} k[x_0, \dots, x_N]/I_V \subset \mathbb{A}^{N+1}_k$ be its affine cone, a variety of dimension 4 with vertex $o$. Let $\beta \colon B \to \mathbb{A}^{N+1}_k$ be the blowup of the origin, and let $\tilde X \subset B$ be the closure of $\beta^{-1}(X \setminus \{o\})$, with its reduced structure. On the chart $x_i \ne 0$ of $B$, with coordinates $x_i$ and $u_j = x_j / x_i$ for $j \ne i$, a homogeneous $F \in I_V$ of degree $d$ satisfies $F(x) = x_i^d F(u)$, with $u_i = 1$. So $\beta^{-1}(X \setminus \{o\})$ is $(V \cap D_+(x_i)) \times \mathbb{G}_m$ on this chart, and its closure is $(V \cap D_+(x_i)) \times \mathbb{A}^1_{x_i}$. This is smooth over the regular scheme $V \cap D_+(x_i)$, so it is regular by the argument of Proposition 12.10.5, part 1. So $\tilde X$ is regular. The morphism $\tilde X \to X$ is proper, because $\tilde X$ is closed in $B$ and $\beta$ is proper, and it is an isomorphism over $X \setminus \{o\}$. So $X \in \mathcal{R}(k)$.

Here is an instance with an isolated singularity of the type of Conjecture 2.3.7. Let $k$ have characteristic 2, and let $V \subset \mathbb{P}^4_k$ be the quadric $z^2 + xy + wu = 0$. The polynomial is irreducible, because it has degree 1 in $x$ with the coefficient $y$, and $y$ does not divide $z^2 + wu$. On the chart $x \ne 0$ the equation is $z^2 + y + wu = 0$, and its derivative in $y$ is 1. The charts $y \ne 0$, $w \ne 0$ and $u \ne 0$ are the same. On the chart $z \ne 0$ the equation is $1 + xy + wu = 0$, and its partial derivatives $y, x, u, w$ do not vanish together on it. By Volume 1, Corollary 1.8.22, $V$ is regular. So the 4-fold $z^2 + xy + wu = 0$ in $\mathbb{A}^5_k$ lies in $\mathcal{R}(k)$, and one blowup of the origin gives a regular modification. Its only singular point is the origin, so Theorem 12.10.11 below gives nothing for it.

### Toric varieties

**Proposition 12.10.10 (toric 4-folds).** Let $N \cong \mathbb{Z}^4$ be a lattice, let $\Sigma$ be a fan in $N_{\mathbb{R}}$, and let $X_\Sigma$ be the toric variety of $\Sigma$ over a field $k$. Then $X_\Sigma$ has a toric regular modification that is an isomorphism over the union of the open sets $X_\sigma$ for the regular cones $\sigma \in \Sigma$.

Lean: this statement is not in Lean.

Status: proved here, given two cited facts of toric geometry.

*Proof.* The toric resolution theorem (Cox, Little and Schenck, Toric Varieties, Chapter 11; see [Ful93, Section 2.6]) gives a refinement $\Sigma'$ of $\Sigma$ by star subdivisions with $|\Sigma'| = |\Sigma|$, in which each cone is regular and each regular cone of $\Sigma$ stays a cone. The toric morphism $X_{\Sigma'} \to X_\Sigma$ is proper because the supports agree (Cox, Little and Schenck, Chapter 3; see [Ful93, Section 2.4]). Both varieties contain the torus as a dense open set, and the morphism is the identity on it, so it is birational. It is an isomorphism over $X_\sigma$ for each cone $\sigma$ of $\Sigma$ that is a cone of $\Sigma'$, in particular for each regular cone.

It remains to show that $X_{\Sigma'}$ is regular. Let $\sigma \in \Sigma'$ be a cone of dimension $r$. It is regular, so its rays are spanned by a part $e_1, \dots, e_r$ of a basis $e_1, \dots, e_4$ of $N$. In the dual basis, $\sigma^\vee \cap M = \mathbb{N}^r \times \mathbb{Z}^{4 - r}$. So $X_\sigma = \operatorname{Spec} k[\sigma^\vee \cap M] \cong \mathbb{A}^r_k \times_k \mathbb{G}_m^{4 - r}$, which is smooth over $k$, hence regular (Volume 1, Theorem 1.8.23). The open sets $X_\sigma$ cover $X_{\Sigma'}$. $\square$

The two cited books work over $\mathbb{C}$. The toric resolution is a statement on fans, and Proposition 12.8.25, part 4, uses it over each field in the same way. We did not check the properness criterion over a field other than $\mathbb{C}$ in the sources, and we record this as a doubt. For a toric variety that is not normal, Exercise 2 reduces the question to the normal case through Lemma 12.10.3, part 3. Proposition 12.8.25, part 4, gives the stronger statement $\mathrm{Fund}_4$ for two projective toric models with the same torus.

### Resolution away from finitely many closed points

Theorem 2.1.4 resolves each reduced quasi-excellent Noetherian scheme of dimension at most 3. The local ring of a 4-fold at a point that is not closed has dimension at most 3. The next theorem uses this to resolve a 4-fold over all its points that are not closed, with one model. The proof is a Noetherian induction, and each step spreads out a resolution of a scheme of dimension at most 3.

**Theorem 12.10.11 (resolution away from finitely many closed points).** Let $k$ be any field, and let $X$ be a variety of dimension 4 over $k$. Then there are a proper birational morphism $\pi \colon Z \to X$, with $Z$ a variety, and a finite set $S \subseteq \operatorname{Sing} X$ of closed points, such that:

1. $\pi$ is an isomorphism over $\operatorname{Reg} X$;
2. $Z$ is regular at each point $z$ with $\pi(z) \notin S$.

In particular $Z$ is regular at each point over a point $x$ of $X$ with $\dim \mathcal{O}_{X,x} \le 3$.

Lean: this statement is not in Lean.

Status: proved here, given Theorem 2.1.4 (Cossart and Piltant [CP19]) and the spreading out of [EGA4].

*Proof.* Consider the pairs $(Z, \pi)$ with $Z$ a variety and $\pi \colon Z \to X$ proper, birational, and an isomorphism over $\operatorname{Reg} X$. The pair $(X, \mathrm{id})$ is one of them. For such a pair put $B(Z) = \pi(\operatorname{Sing} Z)$. It is closed in $X$, because $\operatorname{Sing} Z$ is closed (Theorem 12.3.6) and $\pi$ is proper. It lies in $\operatorname{Sing} X$, because $\pi$ is an isomorphism over $\operatorname{Reg} X$. The closed subsets of the Noetherian space $X$ satisfy the descending chain condition. So it is enough to prove the following claim. If $B(Z)$ contains a point that is not closed, then there is a pair $(Z_1, \pi_1)$ with $B(Z_1) \subsetneq B(Z)$. When $B(Z)$ contains no point that is not closed, it is a closed set of closed points, so it is finite, and $S = B(Z)$ has the properties of the theorem.

Assume that $B(Z)$ contains a point that is not closed. Then an irreducible component of $B(Z)$ has positive dimension. Let $b$ be its generic point. Then $\dim \mathcal{O}_{X,b} \le 3$, and $b$ is not the generic point of $X$, because $b \in \operatorname{Sing} X$. Let $\overline{b}$ denote the closure of $\{b\}$.

Step 1 (the local scheme). Put $Z_b = Z \times_X \operatorname{Spec} \mathcal{O}_{X,b}$. Its points are the points $z$ of $Z$ such that $\pi(z)$ is a generization of $b$, and its local rings are the local rings of $Z$ at these points. Each affine open set of $Z_b$ is the spectrum of a localization of a domain of finite type over $k$, so $Z_b$ is integral, Noetherian and excellent (Volume 1, Corollary 5.2.9). Let $z \in Z_b$ and $e = \pi(z)$. The morphism $\pi$ maps $\overline{\{z\}}$ onto $\overline{\{e\}}$, so the function field of $\overline{\{e\}}$ embeds in that of $\overline{\{z\}}$, and $\dim \overline{\{z\}} \ge \dim \overline{\{e\}} \ge \dim \overline{b}$. By the dimension formula of the conventions, $\dim \mathcal{O}_{Z,z} \le \dim \mathcal{O}_{X,b} \le 3$. So $\dim Z_b \le 3$.

Let $z \in Z_b$ with $e = \pi(z) \ne b$. Then $e$ is a generization of $b$ with $e \ne b$. If $e$ lay in $B(Z)$, then $\overline{\{e\}}$ would be an irreducible closed subset of $B(Z)$ that contains the component $\overline{b}$ and is larger than it. This is not possible. So $z \notin \operatorname{Sing} Z$. Thus the singular points of $Z_b$ lie over $b$. In other words, $Z_b$ is regular over the open set $\operatorname{Spec} \mathcal{O}_{X,b} \setminus \{b\}$. A generization $e \ne b$ of $b$ does not lie in $\overline{b}$. So this open set is $\operatorname{Spec} \mathcal{O}_{X,b} \times_X (X \setminus \overline{b})$.

Step 2 (resolution of the local scheme). By Theorem 2.1.4 there is a proper birational morphism $Y_1 \to Z_b$ with $Y_1$ regular that is an isomorphism over $\operatorname{Reg} Z_b$. As in the proof of Proposition 12.10.5, part 2, the connected component $Y$ of $Y_1$ that contains the point over the generic point is integral, and $Y \to Z_b$ is proper, birational, and an isomorphism over $\operatorname{Reg} Z_b$. By Step 1 it is an isomorphism over $Z_b \times_X (X \setminus \overline{b})$.

Step 3 (spreading out). The scheme $Z_b$ is the limit of the schemes $Z_V = \pi^{-1}(V)$, where $V$ runs over the affine open neighborhoods of $b$ in $X$, and the transition maps are affine. The morphism $Y \to Z_b$ is of finite presentation. By [EGA4, 8.8.2] there are such a $V$ and a morphism of finite type $Y_V \to Z_V$ whose base change to $Z_b$ is $Y \to Z_b$. By [EGA4, 8.10.5], after we shrink $V$, the morphism $Y_V \to Z_V$ is proper, and it is an isomorphism over $Z_V \times_X (X \setminus \overline{b})$. For the second claim we apply [EGA4, 8.10.5] to the limit of the schemes $V \setminus \overline{b}$, which is $\operatorname{Spec} \mathcal{O}_{X,b} \times_X (X \setminus \overline{b})$.

We make $Y_V$ regular and integral. The points of $Y_V$ over $\operatorname{Spec} \mathcal{O}_{X,b}$ are the points of $Y$, with the same local rings. So none of them is singular. The image $D$ of $\operatorname{Sing} Y_V$ in $V$ is closed, because $\operatorname{Sing} Y_V$ is closed and $Y_V \to V$ is proper, and $b \notin D$. Replace $V$ by an affine open neighborhood of $b$ in $V \setminus D$. Then $Y_V$ is regular. So its connected components are integral, open and closed (Remark 12.4.2), and there are finitely many of them. A component whose image in $V$ does not contain $b$ has a closed image, and we remove this image from $V$. A component whose image contains $b$ meets $Y$ in a nonempty open and closed subset. The scheme $Y$ is connected, so there is only one such component. After these changes $Y_V$ is connected and regular, hence integral.

Step 4 (gluing). Put $X^\circ = V \cup (X \setminus \overline{b})$, an open subset of $X$. The open sets $Z_V$ and $Z_{X \setminus \overline{b}}$ cover $Z_{X^\circ} = \pi^{-1}(X^\circ)$, and they meet in $Z_{V \setminus \overline{b}}$. Over this intersection $Y_V \to Z_V$ is an isomorphism. So we can glue $Y_V$ and $Z_{X \setminus \overline{b}}$ along it, and we get a scheme $Z^\circ$ with a morphism $Z^\circ \to Z_{X^\circ}$. Its restriction over $Z_V$ is $Y_V$, which is proper over $Z_V$. Its restriction over $Z_{X \setminus \overline{b}}$ is the identity. Properness is local on the target, so $Z^\circ \to Z_{X^\circ}$ is proper. The scheme $Z^\circ$ is covered by the integral open subschemes $Y_V$ and $Z_{X \setminus \overline{b}}$, which meet in a nonempty open set, so $Z^\circ$ is integral.

Step 5 (compactification). The scheme $Z^\circ$ is separated and of finite type over $k$. By the compactification theorem of Nagata there is an open immersion $Z^\circ \to \overline{Z^\circ}$ with $\overline{Z^\circ}$ proper over $k$. Let $j \colon Z^\circ \to \overline{Z^\circ} \times_k Z$ be the morphism with these two components, where the second one is $Z^\circ \to Z_{X^\circ} \subseteq Z$. Let $Z_1$ be the closure of $j(Z^\circ)$ with its reduced structure, and $\pi_1 \colon Z_1 \to X$ the composite with the projection to $Z$ and with $\pi$.

The morphism $j$ factors through the open set $O = \overline{Z^\circ} \times_k Z_{X^\circ}$. The map $Z^\circ \to O$ is the composite of the graph $Z^\circ \to Z^\circ \times_k Z_{X^\circ}$, which is a closed immersion because $Z_{X^\circ}$ is separated, and the open immersion $Z^\circ \times_k Z_{X^\circ} \to O$. So it is an immersion. It is also proper, because its composite with the separated projection $O \to Z_{X^\circ}$ is the proper map $Z^\circ \to Z_{X^\circ}$. A proper immersion is a closed immersion. So $j(Z^\circ)$ is closed in $O$, and $Z_1 \cap O = j(Z^\circ)$, because the closure of a subset of $O$ meets $O$ in its closure in $O$. Both $Z^\circ$ and $Z_1$ are reduced, so $Z_1 \times_X X^\circ \cong Z^\circ$.

Step 6 (the new pair). The scheme $Z_1$ is integral, as the closure of the image of an integral scheme. The morphism $Z_1 \to Z$ is proper, because $Z_1$ is closed in $\overline{Z^\circ} \times_k Z$ and $\overline{Z^\circ}$ is proper over $k$. So $\pi_1$ is proper. Over $X \setminus \overline{b}$ the morphism $Z_1 \to Z$ is an isomorphism, by Steps 4 and 5. The set $\overline{b}$ lies in $\operatorname{Sing} X$, because $b \in \operatorname{Sing} X$ and $\operatorname{Sing} X$ is closed. So $\pi_1$ is an isomorphism over $\operatorname{Reg} X$, and it is birational. Thus $(Z_1, \pi_1)$ is a pair.

We compute $B(Z_1)$. Over $V$ the scheme $Z_1$ is $Y_V$, which is regular. Over $X \setminus \overline{b}$ it is $Z$. So $B(Z_1) \subseteq (X \setminus X^\circ) \cup (B(Z) \setminus \overline{b})$. Here $X \setminus X^\circ = \overline{b} \setminus V$, which lies in $B(Z)$, because $B(Z)$ is closed and contains $b$. So $B(Z_1) \subseteq B(Z)$. The point $b$ lies in $V$ and in $\overline{b}$, so $b \notin B(Z_1)$. Thus $B(Z_1) \subsetneq B(Z)$, and the claim is proved. $\square$

The proof does not use local uniformization. The proof gives a model $Z$ that is proper over $X$. We do not know whether $Z$ can be taken projective over $X$, because Step 5 uses the compactification theorem of Nagata. The theorem is the form of Theorem 12.8.6, part 5, for resolution instead of principalization: Section 12.8 proves that statement for one point that is not closed at a time, and here the Noetherian induction gives one model for all such points. At the closed points of $S$ the induction stops, because the local ring has dimension 4 and Theorem 2.1.4 does not apply.

**Corollary 12.10.12 (valuations with a center that is not closed).** Let $X$, $Z$ and $S$ be as in Theorem 12.10.11. Then each $\nu \in \operatorname{ZR}_X$ whose center on $X$ is not in $S$ has a regular center on $Z$. In particular each $\nu \in \operatorname{ZR}_X$ whose center on $X$ is not a closed point has a regular center on the one model $Z$.

Lean: this statement is not in Lean.

Status: proved here, given Theorem 12.10.11.

*Proof.* The morphism $\pi$ is proper, so $\nu$ has a center $z$ on $Z$ (Proposition 12.2.8), and $\pi(z)$ is the center of $\nu$ on $X$ (Proposition 12.2.13). It is not in $S$, so $Z$ is regular at $z$. A point of $S$ is closed. $\square$

This complements Proposition 12.7.18, which gives one model for a finite set of divisorial valuations, and it gives one model for an infinite set of valuations. It does not use the hypothesis of Target T8. So in Target T8 the hypothesis matters only for the valuations whose center on $X$ is a point of the finite set $S$.

**Corollary 12.10.13 (the problem is local at finitely many points).** Let $X$, $Z$ and $S$ be as in Theorem 12.10.11. Assume that for each $s \in S$ there is a proper birational morphism $W_s \to Z$ that is an isomorphism over $Z \setminus \pi^{-1}(s)$, such that $W_s$ is regular at each point over $s$. Then $X$ has a regular modification that is an isomorphism over $\operatorname{Reg} X$.

Lean: this statement is not in Lean.

Status: proved here.

*Proof.* If $S$ is empty, $Z$ is a regular modification. Otherwise write $S = \{s_1, \dots, s_m\}$, and put $X_0 = X \setminus S$ and $X_j = X \setminus (S \setminus \{s_j\})$ for $1 \le j \le m$. These sets are open, because $S$ is a finite set of closed points. The sets $Z_{X_j}$ cover $Z$, and $X_i \cap X_j = X_0$ for $i \ne j$. Let $W_j = W_{s_j} \times_X X_j$. Over $X_0$ the morphism $W_j \to Z_{X_j}$ is an isomorphism, so each $W_j$ contains a copy of $Z_{X_0}$. Glue the $W_j$ along these copies. All the identifications are the identity of $Z_{X_0}$, so the cocycle condition holds. We get $W \to Z$ whose restriction over $Z_{X_j}$ is $W_j \to Z_{X_j}$, which is proper. So $W \to Z$ is proper. It is an isomorphism over the dense open set $Z_{X_0}$. The scheme $W$ is regular over $X_0$, where it is $Z_{X_0}$, and at the points over $s_j$, by the hypothesis on $W_{s_j}$. So $W$ is regular. The composite $W \to X$ is proper and an isomorphism over $\operatorname{Reg} X$, because $S \subseteq \operatorname{Sing} X$. By Remark 12.4.2 we may replace $W$ by the connected component that contains the point over the generic point of $X$. $\square$

The hypothesis of Corollary 12.10.13 is a local resolution problem near a closed point, in dimension 4. We know no proof of it in characteristic $p$ for a general $X$, and it is not easier in an evident way than resolution of 4-folds with isolated singular points. The introduction of [CP19] says that resolution of varieties of dimension at least 4 over a field remains open. Example 12.10.9 shows that some isolated singular points have a simple solution.

### Abhyankar valuations

A valuation $\nu$ of $k(X)/k$ satisfies the Abhyankar inequality $\operatorname{rr} \nu + \operatorname{trdeg}(\kappa_\nu / k) \le 4$ (Volume 3, Theorem 2.1.5). It is an *Abhyankar valuation* if equality holds, and a *divisorial valuation* if it is an Abhyankar valuation of rational rank 1 (Volume 3, Definition 2.2.3).

**Proposition 12.10.14 (Abhyankar valuations in Target T8).** Let $X$ be a variety of dimension 4 over $k$.

1. Each Abhyankar valuation $\nu \in \operatorname{ZR}_X$ has local uniformization.
2. In Target T8 for $X$ it is enough to assume local uniformization for the valuations $\nu \in \operatorname{ZR}_X$ of rank one with $\kappa_\nu$ algebraic over $k$ and $\operatorname{rr} \nu \le 3$. These valuations are not Abhyankar valuations.
3. Let $G \subseteq \operatorname{ZR}_X$ be the set of the valuations that have a regular center on some variety $Y$ with a proper birational morphism $Y \to X$. Then $G$ is open in $\operatorname{ZR}_X$, and it contains each Abhyankar valuation in $\operatorname{ZR}_X$.

Lean: this statement is not in Lean.

Status: part 1 is cited, and parts 2 and 3 are proved here from part 1.

*Proof.* Part 1. If $\nu$ has rank at least 2, or if $\kappa_\nu$ has transcendence degree at least 1 over $k$, then $\nu$ has local uniformization by Corollary 3.43.10, as in the proof of Proposition 12.4.12. Otherwise $\nu$ has rank one and $\operatorname{trdeg}(\kappa_\nu/k) = 0$, so $\operatorname{rr} \nu = 4$, and $\nu$ lies in the cell $(4, 0)$ of Definition 13.1.4. Theorem 13.7.8, part 2, which is [Cut20, Theorem 1.1], gives local uniformization. When $\kappa_\nu/k$ is separable, Theorem 13.7.8, part 1, which is [KK05, Theorem 1.1], gives it too. Proposition 14.4.1 records the same result as the cell $(4, 0)$.

Part 2. By Proposition 12.4.12 it is enough to assume local uniformization for the valuations of rank one in $\operatorname{ZR}_X$ with $\kappa_\nu$ algebraic over $k$. For such a valuation, $\operatorname{rr} \nu = 4$ means that $\nu$ is an Abhyankar valuation, and part 1 covers it. The others have $\operatorname{rr} \nu \le 3$ and $\operatorname{trdeg}(\kappa_\nu/k) = 0$, so the Abhyankar inequality is strict.

Part 3. For each such $Y$, the set of the valuations with a regular center on $Y$ is open in $\operatorname{ZR}(k(X)/k)$ (Corollary 12.3.7). The set $G$ is the union of these open sets over all $Y$, so it is open. Let $\nu \in \operatorname{ZR}_X$ be an Abhyankar valuation. By part 1, in the plain form of Definition 12.1.3, applied to the model $X$, there is a proper birational $Y \to X$ such that the center of $\nu$ on $Y$ is regular. So $\nu \in G$. $\square$

So the Abhyankar valuations never obstruct the hypothesis of Target T8. The next two results show that they also give nothing for its conclusion. The reason is that the divisorial valuations already detect each singular point of a model.

**Lemma 12.10.15 (each point is the center of a divisorial valuation).** Let $Z$ be a variety of dimension $n \ge 1$ over a field $k$, and let $z \in Z$ be a point that is not the generic point. Then there is a divisorial valuation of $k(Z)/k$ whose center on $Z$ is $z$.

Lean: this statement is not in Lean.

Status: proved here.

*Proof.* Let $T = \overline{\{z\}}$ with its reduced structure, and let $\beta \colon B \to Z$ be the blowup of $Z$ along $T$. Since $T \ne Z$, the scheme $B$ is a variety, $\beta$ is projective and birational, and $E = \beta^{-1}(T)$ is an effective Cartier divisor on $B$. The morphism $\beta$ is proper and dominant, so it is surjective, and $E \to T$ is surjective. The scheme $E$ has finitely many irreducible components $E_1, \dots, E_m$. Their images are closed and irreducible, and their union is $T$. So $\beta(E_j) = T$ for some $j$. Let $\zeta$ be the generic point of $E_j$. Then $\beta(\zeta)$ is the generic point of $\beta(E_j) = T$, that is, $\beta(\zeta) = z$.

The divisor $E$ is locally defined by one nonzerodivisor, so by the principal ideal theorem of Krull, $\dim \mathcal{O}_{B, \zeta} = 1$. The local ring $\mathcal{O}_{B,\zeta}$ is excellent (Volume 1, Corollary 5.2.9), so its normalization is finite (Volume 4, Theorem 1.2.2, part 2). It is a semilocal Noetherian normal domain of dimension 1. Let $R$ be its localization at one maximal ideal. Then $R$ is a discrete valuation ring with fraction field $k(Z)$, and it dominates $\mathcal{O}_{B,\zeta}$, because each maximal ideal of a finite extension lies over the maximal ideal. Let $\nu$ be the valuation of $R$. Its center on $B$ is $\zeta$, and its center on $Z$ is $\beta(\zeta) = z$ (Proposition 12.2.13).

The residue field of $R$ is finite over $\kappa(\zeta)$. By the dimension formula, $\operatorname{trdeg}(\kappa(\zeta)/k) = \dim E_j = n - 1$. So $\operatorname{trdeg}(\kappa_\nu/k) = n - 1$. The value group is $\mathbb{Z}$, so $\operatorname{rr} \nu = 1$, and $1 + (n - 1) = n$. So $\nu$ is a divisorial valuation. $\square$

**Proposition 12.10.16 (divisorial valuations detect regularity).** Let $X$ be a variety of dimension 4 over $k$, and let $X' \to X$ be a proper birational morphism with $X'$ a variety. Then $X'$ is regular if and only if each divisorial valuation $\nu \in \operatorname{ZR}_X$ has a regular center on $X'$.

Lean: this statement is not in Lean.

Status: proved here.

*Proof.* If $X'$ is regular, each center on $X'$ is a regular point. Conversely, assume the condition, and let $x' \in X'$. If $x'$ is the generic point, its local ring is the field $k(X)$, which is regular. Otherwise Lemma 12.10.15 gives a divisorial valuation $\nu$ of $k(X)/k$ with center $x'$ on $X'$. Its center on $X$ is the image of $x'$ (Proposition 12.2.13), so $\nu \in \operatorname{ZR}_X$. By the condition, $x'$ is a regular point. $\square$

**Remark 12.10.17 (what [KK05] and [Cut20] give for patching).** Proposition 12.10.16 has a sharp consequence. Consider the statement "there is a proper birational $X' \to X$ on which each Abhyankar valuation in $\operatorname{ZR}_X$ has a regular center". Each divisorial valuation is an Abhyankar valuation, so this statement implies that $X'$ is regular. So a patching theorem for the Abhyankar valuations alone, or even for the divisorial valuations alone, has the full conclusion of Target T8. The hypothesis of such a theorem holds for each $X$, by Proposition 12.10.14, part 1. So it would prove $\mathrm{Res}_4(k)$. The theorems of Knaf and Kuhlmann and of Cutkosky give local uniformization of each Abhyankar valuation, one valuation at a time. They remove these valuations from the hypothesis of Target T8, and they give nothing for its conclusion. For one finite set of divisorial valuations, Proposition 12.7.18 gives a common model with regular centers. For all of them at once this is resolution. The set $G$ of Proposition 12.10.14, part 3, is open and contains the Abhyankar valuations, and Target T8 asks that it be all of $\operatorname{ZR}_X$. Theorem 12.3.9 then gives finitely many models, and the patching of these models is the open part.

### Finite sets of valuations

**Remark 12.10.18 (finite sets).** Let $N_0 \subseteq \operatorname{ZR}_X$ be a finite set of valuations, each with local uniformization. We ask for one proper birational $X' \to X$ on which each $\nu \in N_0$ has a regular center. The known cases are these.

1. If each $\nu \in N_0$ is divisorial, the proof of Proposition 12.7.18 gives a normal projective model $W$ that dominates a given normal projective model $V_0$, with $\mathcal{O}_{W, c_W(\nu)} = \mathcal{O}_\nu$ for each $\nu \in N_0$. The proof does not use that the centers on $V_0$ are regular. By the compactification theorem of Nagata, $X$ is a dense open subset of a variety $\overline{X}$ that is proper over $k$. By Chow's lemma and the finiteness of the normalization there is a normal projective model $V_0$ with a proper birational morphism $V_0 \to \overline{X}$. Let $W'$ be the preimage of $X$ in $W$. Then $W' \to X$ is proper and birational, because it is a base change of $W \to \overline{X}$. Each $\nu \in N_0$ has its center on $W'$, because its center on $\overline{X}$ lies in $X$, and the local ring there is still $\mathcal{O}_\nu$. We do not repeat the proof.
2. If the center on $X$ of each $\nu \in N_0$ is not a closed point, Corollary 12.10.12 gives the model $Z$ of Theorem 12.10.11, with no hypothesis on the valuations. More generally it suffices that no center lies in the finite set $S$.
3. If $N_0 = \{\nu\}$, the plain form of local uniformization gives the answer, by definition.

For two valuations that are not divisorial and whose centers are closed points of $S$, the question is open. Take regular centers of $\nu_1$ on $Y_1$ and of $\nu_2$ on $Y_2$. The join of $Y_1$ and $Y_2$ dominates both. But the center of $\nu_1$ on the join need not be regular, even over a regular point of $Y_1$ (Example 12.2.22). The plain form of Definition 12.1.3 has no clause on the locus where $Y_1 \to X$ is an isomorphism, so a modification that makes $\nu_2$ regular can destroy the regular center of $\nu_1$. Remark 12.7.19 shows how two valuations already break the method of the fundamental theorem. For normal projective models, Section 12.18 proves more cases: finitely many valuations of rank 1 and rational rank 4 (Theorem 12.18.27), and one valuation with local uniformization together with finitely many Abhyankar valuations of rank 1 (Theorem 12.18.45). The second case uses a modification that is an isomorphism outside the closure of the center (Theorem 12.18.43), so it does not destroy the other regular centers.

### The inseparable and the altered forms

The forms of local uniformization and of resolution that are known in each dimension in characteristic $p$ allow an inseparable extension of the function field, or a finite extension of it. We show by an example why such forms carry no information on the singular points of $X$.

**Example 12.10.19 (a regular purely inseparable cover of a singular variety).** Let $k$ be a field of characteristic $p$, and let $R = k[x^p, y^p, xy] \subseteq k[x, y]$. Put $a = x^p$, $b = y^p$ and $c = xy$. Then $c^p = ab$, and the map $k[a, b, c]/(c^p - ab) \to R$ is surjective. The polynomial $c^p - ab$ is irreducible, because it has degree 1 in $a$ and $b$ does not divide $c^p$. Both rings are domains of dimension 2, so the kernel is zero, and $R \cong k[a, b, c]/(c^p - ab)$. Since $c^p - ab$ lies in the square of the maximal ideal $(a, b, c)$, the origin is a singular point of $\operatorname{Spec} R$.

The ring $k[x, y]$ is finite over $R$, because $x^p, y^p \in R$. The field $k(x, y)$ has degree $p^2$ over $k(x^p, y^p)$, and $xy$ has degree $p$ over $k(x^p, y^p)$. So $[k(x, y) : \operatorname{Frac} R] = p$. Each $f \in k(x, y)$ satisfies $f^p \in k(x^p, y^p) \subseteq \operatorname{Frac} R$, so the extension is purely inseparable. Thus $\mathbb{A}^2_k \to \operatorname{Spec} R$ is finite, surjective and purely inseparable of degree $p$, its source is regular, and its target is singular. Taking the product with $\mathbb{A}^2_k$ gives the same situation in dimension 4.

**Remark 12.10.20 (the inseparable form of Temkin).** Temkin proves local uniformization after a finite purely inseparable extension (Volume 5, Theorem 4.1.1, which is [Tem13, Theorem 1.3.2]; node SG0000001G). For a valuation ring of $K/k$ and an affine model, it gives finite purely inseparable extensions $l/k$ and $L/lK$ and a model on which the extension of the valuation to $L$ is centered on a smooth point of the normalization. Temkin also deduces a global form [Tem13, Corollary 1.3.3], quoted in Volume 5, Section 4.1: each variety $X$ has a covering by finitely many integral regular schemes $Y_i$, such that each extension $k(Y_i)/k(X)$ is finite and purely inseparable. This does not give Target T8, for three reasons.

1. It is a statement on valuations of purely inseparable extensions of $k(X)$ and of $k$. Target T8 is a statement on one model of $k(X)$ over $k$ itself.
2. The $Y_i$ are several schemes, and they are not birational to $X$ when the extensions are not trivial. The plain form has no clause on the locus where the modification is an isomorphism, so there is no way to glue them.
3. A regular purely inseparable cover gives no information on the singular points of $X$. Example 12.10.19 shows a singular variety with such a cover of degree $p$. Volume 8, Example 1.3.5, makes a related point: over a perfect field the Frobenius is a finite purely inseparable alteration of each variety, but its source is $X$ itself, so it is regular only when $X$ is regular.

To pass from the $Y_i$ to $X$ one would need a descent of regularity along purely inseparable morphisms, and Example 12.10.19 shows that no such descent holds in general. We know no theorem that gives one regular modification of $X$ from the inseparable form in dimension 4. Proposition 13.11.9 shows that a general descent along purely inseparable extensions is as hard as local uniformization.

**Remark 12.10.21 (alterations).** A regular alteration of $X$ is a proper, surjective and generically finite morphism $Y \to X$ with $Y$ regular. Its degree is $[k(Y) : k(X)]$. A regular alteration of degree 1 is a regular modification, so Target T8 asks for an alteration of degree 1. Regular alterations exist for each variety (Theorem 2.3.8, de Jong [dJ96]). For each prime $\ell \ne p$ there is one of degree prime to $\ell$ (Theorem 2.3.9, Gabber [ILO14]). Over a perfect field there is one whose degree is a power of $p$ (Theorem 2.3.10, Temkin [Tem17]). So over a perfect field no prime $\ell \ne p$ divides the degrees of all the regular alterations of $X$, and their greatest common divisor is a power of $p$. We do not know that it is 1, because none of these theorems gives a regular alteration of degree prime to $p$. Even a greatest common divisor of 1 would not give an alteration of degree 1, because the degrees belong to different alterations, and no known method combines two alterations into one of smaller degree. A Galois alteration $Y \to X$ with group $H$ makes $X$ birational to $Y/H$, but a quotient of a regular scheme by a finite group need not be regular (Example 14.5.22, the quadric cone). For the purely inseparable part, Example 12.10.19 applies. Section 12.8 lists the alterations of de Jong among the methods that stop because they are not birational.

### The proved cases of the kernels

The table collects the cases of the kernels K1, K2 and K3 of Section 12.8 that are proved, and the cases of Target T8 of this section. The column "status" says whether the case is proved here or in Section 12.7 or 12.8 (proved), or cited from the literature (cited).

| statement | case | reference | status |
|---|---|---|---|
| K1, $\mathrm{Princ}_4^{\rm w}$ | $I' = \mathcal{O}_U$ | Theorem 12.8.6, part 1 | proved |
| K1 | characteristic 0 | Theorem 12.8.6, part 2 [Hir64] | cited |
| K1 | monomial ideals in coordinates; binomial ideals | Theorem 12.8.6, parts 3 and 4 | cited, with the isomorphism clause for monomial ideals as Exercise 5 of Section 12.8 |
| K1 | near one point that is not closed | Theorem 12.8.6, part 5 | proved, given [CP19, Proposition 4.4] |
| K1 | ambient dimension at most 3 | Theorem 12.8.6, part 6 | cited |
| K2, (A$^{\rm w}$) | $B = \emptyset$; no component of $\Phi$ meets $L$; $V_1$ regular | Proposition 12.8.20, parts 1 and 2 | proved, and in Lean |
| K2 | $V_0$ regular, under K1 | Proposition 12.8.20, part 3 | proved |
| K2 | toric pairs, weak reading | Theorem 12.8.22, part 1 | cited from Section 3.26 |
| K3, $\mathrm{Fund}_4$ | characteristic 0 | Proposition 12.8.25, part 1 | cited |
| K3 | dimension at most 3 | Proposition 12.8.25, part 2 | proved in Sections 12.5 and 12.6, given Lipman and principalization on a regular 3-fold |
| K3 | $V_0$ or $V_1$ regular, under K1 | Proposition 12.8.25, part 3 | proved |
| K3 | projective toric pairs over each field | Proposition 12.8.25, part 4 | proved, given toric resolution |
| K3 | a finite set of divisorial valuations | Proposition 12.7.18 | proved |
| Target T8 | $X$ has a regular modification | Proposition 12.10.2 | proved |
| Target T8 | toric $X$ | Proposition 12.10.10 | proved, given two toric facts |
| Target T8 | $X$ smooth over a variety of dimension at most 3 | Proposition 12.10.5 | proved, given Theorem 2.1.4 |
| Target T8 | $X = X_1 \times_k X_2$, $\dim X_i \le 3$, $k$ perfect | Corollary 12.10.6 | proved, given Theorem 2.1.4 |
| Target T8 | cones over regular 3-folds | Example 12.10.9 | proved |
| Target T8 | the centers outside a finite set $S$ of closed points | Theorem 12.10.11, Corollary 12.10.12 | proved, given Theorem 2.1.4 |
| Target T8 | the Abhyankar valuations in the hypothesis | Proposition 12.10.14 | cited [KK05, Cut20] |

Three statements that one might expect are false. A product of two regular varieties over an imperfect field need not be regular (Example 12.10.8). A variety with a regular purely inseparable cover need not be regular (Example 12.10.19). A patching theorem for the Abhyankar valuations alone is not weaker than resolution (Remark 12.10.17).

### Exercises

1. Prove that a regular modification $X' \to X$ with $X'$ connected has $X'$ integral, without Remark 12.4.2. Hint: a regular local ring is a domain, so two irreducible components of $X'$ do not meet.
2. Let $S \subseteq M \cong \mathbb{Z}^4$ be a finitely generated monoid that generates $M$ as a group, and let $S^{\rm sat} = \{m \in M : d m \in S \text{ for some } d \ge 1\}$. Show that $k[S^{\rm sat}]$ is the normalization of $k[S]$, and deduce from Lemma 12.10.3, part 3, and Proposition 12.10.10 that $\operatorname{Spec} k[S]$ lies in $\mathcal{R}(k)$. Hint: $S^{\rm sat} = C \cap M$ for the rational polyhedral cone $C$ spanned by $S$, and $k[C \cap M]$ is normal (Cox, Little and Schenck, Chapter 1). For $m \in S^{\rm sat}$ with $d m \in S$, the element $\chi^m$ is a root of $T^d - \chi^{dm}$, so it is integral over $k[S]$.
3. In Example 12.10.8, check that $C$ is geometrically integral, and give a second proof that $C \times_k C$ is integral. Hint: over an algebraic closure, $y^2 = (x - t^{1/p})^p$, and $y^2 - u^p$ is irreducible because $2$ and $p$ are coprime.
4. In Example 12.10.8, show that the point $Q$ is the only singular point of $C \times_k C$. Hint: at a point where one factor is smooth over $k$, the projection to the other factor is smooth, and Proposition 12.10.5, part 1, applies.
5. Let $k$ have characteristic 2. Show that the hypersurface $z^2 + xy + wu = 0$ in $\mathbb{A}^5_k$ is regular outside the origin and singular at the origin. Compute the exceptional divisor of the blowup of Example 12.10.9. Hint: it is the quadric $V \subset \mathbb{P}^4_k$.
6. Assume that the vertex $o$ of the cone $X$ of Example 12.10.9 is a singular point. Show that the proof of Theorem 12.10.11 stops at once, with $S = \{o\}$, and that the hypothesis of Corollary 12.10.13 holds with $W_o = \tilde X$.
7. Carry out Lemma 12.10.15 for the quadric cone $z^2 = xy$ and its vertex, and compare the result with Example 12.1.5. Hint: the blowup of the vertex has one exceptional curve, and its generic point gives the valuation of $k[x, u]_{(x)}$.
8. Show that the ring $R$ of Example 12.10.19 is normal, and that $k[x, y]$ is not its normalization. Hint: $\operatorname{Spec} R$ is a hypersurface, so it satisfies the condition $S_2$, and it is regular outside the origin. The normalization is birational, and $k(x, y) \ne \operatorname{Frac} R$.
9. Prove Proposition 12.10.5 for $\dim Y \le 2$ with the theorem of Lipman (Volume 4, Theorem 2.2.1) in place of Theorem 2.1.4.
10. (Open.) Let $k$ be an algebraically closed field of characteristic $p$. Decide whether each variety of dimension 4 over $k$ with one singular point has a regular modification. By Corollary 12.10.13 this is the local problem left by Theorem 12.10.11. The strong form, a resolution that is an isomorphism over $\operatorname{Reg} X$, is $\mathrm{C1}^{\rm iso}$ (Definition 12.17.19). Together with Q it is equivalent to $\mathrm{Res}_4^{\rm iso}$ (Theorem 12.17.22). For one singular point, the gap between the two forms is Remark 12.17.18.
11. (Open here.) Let $k$ be an imperfect field, and let $X_1$, $X_2$ be regular varieties with $\dim X_1 + \dim X_2 = 4$ such that $X_1 \times_k X_2$ is integral. Decide whether $X_1 \times_k X_2$ lies in $\mathcal{R}(k)$. Hint for a partial answer: the singular points lie over the points where neither factor is smooth over $k$.

### What this section does not prove

- It does not prove Target T8 for any class of varieties that is not known to lie in $\mathcal{R}(k)$. Each case of Target T8 that it proves is a case where a regular modification exists without the hypothesis of Target T8.
- It does not prove local uniformization or resolution of singularities in dimension 4 in characteristic $p$.
- It does not solve the local problem of Corollary 12.10.13 at the points of $S$. It does not prove that the model $Z$ of Theorem 12.10.11 can be taken projective over $X$.
- It does not prove the cited results: Theorem 2.1.4 [CP19], the theorem of Lipman [Lip78], the theorems of Knaf and Kuhlmann [KK05] and of Cutkosky [Cut20], Corollary 3.43.10, the toric resolution theorem and the properness criterion for toric morphisms, the spreading out of [EGA4], and the compactification theorem of Nagata.
- It does not treat products of two regular factors that are not smooth over an imperfect field (Exercise 11).
- It does not give one model on which two valuations that are not divisorial, with centers at closed points, have regular centers.
- It does not give a descent of regularity from the inseparable form of Temkin or from alterations. Example 12.10.19 and Remark 12.10.21 show why the known forms do not give one.
- It does not prove again the cases of K1, K2 and K3 in the table. Sections 12.7 and 12.8 prove or cite them.

### Status

- Definition 12.10.1 names the class $\mathcal{R}(k)$. Proposition 12.10.2 and Lemmas 12.10.3 and 12.10.4 are proved here.
- Proposition 12.10.5 and Corollary 12.10.6 are proved here, given Theorem 2.1.4. The paragraph after Corollary 12.10.6, which shows that the product is a resolution, is proved here. Examples 12.10.7, 12.10.8 and 12.10.9 are proved here; Example 12.10.8 uses the theorem of Lipman for one claim.
- Proposition 12.10.10 is proved here, given the toric resolution theorem and the properness criterion, which are cited.
- Theorem 12.10.11 and Corollaries 12.10.12 and 12.10.13 are proved here, given Theorem 2.1.4, [EGA4, 8.8.2 and 8.10.5] and the compactification theorem of Nagata. As far as we know they are not in the earlier parts of the handbook.
- Proposition 12.10.14: part 1 is cited from [KK05] and [Cut20] through Theorem 13.7.8 and from Corollary 3.43.10, and parts 2 and 3 are proved here. Lemma 12.10.15 and Proposition 12.10.16 are proved here.
- Remarks 12.10.17, 12.10.18, 12.10.20 and 12.10.21 and Example 12.10.19 are proved here, with the cited theorems as stated.
- No statement of this section is in Lean.

### Notes and references

The class $\mathcal{R}(k)$ and the base change of Proposition 12.10.5 are standard. Theorem 12.10.11 uses the resolution of quasi-excellent schemes of dimension at most 3 of Cossart and Piltant in the same way as Theorem 12.8.6, part 5, uses their principalization. The cone of Example 12.10.9 is a classical example. Example 12.10.19 is a standard example of a quotient by a purely inseparable extension. The toric resolution theorem that we use is in Cox, Little and Schenck, Toric Varieties (Graduate Studies in Mathematics 124, 2011), Chapter 11, and the properness criterion is in Chapter 3 of that book. The key [Ful93] of the map covers Fulton and this book together. We did not check the theorem numbers in these chapters, so we cite them by chapter and by section.

- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), arXiv 1412.0868. Used through Theorem 2.1.4 and Corollary 3.43.10, and for the sentence of the introduction on dimension at least 4.
- [KK05] H. Knaf and F.-V. Kuhlmann, Ann. Sci. ENS 38 (2005). Used: Theorem 1.1, through Theorem 13.7.8, part 1.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022), arXiv 2003.06374. Used: Theorem 1.1, through Theorem 13.7.8, part 2.
- [Tem13] M. Temkin, J. Algebra 373 (2013). Used: Theorem 1.3.2 and Corollary 1.3.3, through Volume 5, Section 4.1.
- [Tem17] M. Temkin, Ann. of Math. 186 (2017). Cited through Theorem 2.3.10.
- [dJ96] A. J. de Jong, Publ. Math. IHES 83 (1996). Cited through Theorem 2.3.8.
- [ILO14] L. Illusie, Y. Laszlo and F. Orgogozo (eds.), Astérisque 363-364 (2014). Cited through Theorem 2.3.9.
- [Lip78] J. Lipman, Desingularization of two-dimensional schemes, Ann. of Math. 107 (1978). Used through Volume 4, Theorem 2.2.1.
- [Ful93] W. Fulton, Introduction to Toric Varieties (1993). Used: Sections 2.4 and 2.6, on properness and on toric resolution, together with Cox, Little and Schenck.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge 1986. Used: Theorem 9.5 (going down for flat maps) and Theorem 23.7 (regularity along a flat local homomorphism).
- [Har] R. Hartshorne, Algebraic Geometry (1977). Used: Chapter II, Exercise 3.8 (the universal property of the normalization) and Exercise 3.20 (the dimension formula).
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV, Publ. Math. IHES. Used: 8.8.2 (morphisms of finite presentation over a limit) and 8.10.5 (properness and isomorphisms over a limit).
