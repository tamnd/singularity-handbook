---
title: The forms of the problem
nodes: [SG0000000V, SG0V100103, SG0V100104, SG0V100105, SG0V100106, SG0V100107, SG0V100108]
sources: [Har, Mat, Blow, SNC, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The forms of the problem

A regular model is rarely enough for the applications. Birational geometry needs to know what the exceptional locus looks like, and wants it to be a divisor whose components meet like coordinate hyperplanes. The study of a subvariety of a fixed regular ambient space needs a resolution of the subvariety inside a modification of the ambient space. The study of ideals and linear systems needs ideals that become monomials. Each need gives a form of the problem: log resolution, embedded resolution, principalization. This book works with a further form, in which one blowup of one ideal resolves, and proves it [under the hypotheses of the main theorem (Theorem 1.6.4)]{.unproved latex-cmd="hbwarn"}; the reader should see before the proof starts what that form gives and what it does not give. This section defines the forms, proves the implications between them that hold and need no machinery, and computes the cusp in each form.

### Simple normal crossings

The exceptional locus of a good resolution should look, near each of its points, like a union of coordinate hyperplanes in affine space. In a regular local ring the role of coordinates is played by a regular system of parameters: elements $z_1, \dots, z_d$ of the maximal ideal, with $d$ the dimension, whose classes form a basis of $\mathfrak m/\mathfrak m^2$.

**Definition 1.2.1 (simple normal crossings divisor).** Let $W$ be a regular Noetherian scheme and $D \subseteq W$ a closed subset. Then $D$ is a *simple normal crossings divisor*, or *snc divisor*, if

1. for every $y \in D$ there are a regular system of parameters $z_1, \dots, z_d$ of $\mathcal O_{W,y}$ and an integer $1 \le r \le d$ such that the ideal of $D$ in $\mathcal O_{W,y}$, with its reduced structure, is $(z_1 z_2 \cdots z_r)$, and
2. every irreducible component of $D$ is regular.

The empty set is an snc divisor.

Node: SG0000000V · Lean: `Singularity.IsSncDivisor`

Near $y$, then, $D$ is the union of the hypersurfaces $V(z_1), \dots, V(z_r)$; each is regular, since the quotient of a regular local ring by a member of a regular system of parameters is regular [Mat, Theorem 14.2], and they meet as transversally as possible. Condition 2 is what the word *simple* adds: it forbids a single component from crossing itself. The full theory, including the fact that the parameters at $y$ extend to a neighbourhood, is in Section 6.3; see also [SNC].

For example $D = V(xy) \subseteq \mathbb A^2_k$ is an snc divisor: at the origin take $z_1 = x$, $z_2 = y$; at the other points of $D$ one of $x, y$ is a unit and the other is a parameter. There are three typical non-examples in $\mathbb A^2_k$.

- The cusp $D = V(y^2 - x^3)$ is not an snc divisor, because it is irreducible and not regular at the origin (Section 1.1), so condition 2 fails.
- The nodal cubic $D = V(y^2 - x^2(x + 1))$ in characteristic different from $2$ has, near the origin, two branches meeting transversally; in the completed local ring it is $V(z_1 z_2)$. But it is irreducible and its only component is not regular, so condition 2 fails. This is the difference between normal crossings and simple normal crossings.
- The tangent pair $D = V(x(x - y^2))$ satisfies condition 2, since both components $V(x)$ and $V(x - y^2)$ are regular, but not condition 1 at the origin. Suppose that $(x(x - y^2)) = (z_1 z_2)$ in $R = k[x, y]_{(x,y)}$ for a regular system of parameters $z_1, z_2$ (the number of factors must be $2$, because $x(x - y^2)$ has two non-associate prime factors and a parameter is prime). The ring $R$ is a unique factorization domain, so up to units and order $z_1 = x$ and $z_2 = x - y^2$. Their classes in $\mathfrak m/\mathfrak m^2$ are equal, so they are not part of one regular system of parameters, a contradiction. The two components are tangent.

### Log resolution, embedded resolution, principalization

**Definition 1.2.2 (log resolution).** Let $X$ be a reduced Noetherian scheme. A *log resolution* of $X$ is a resolution $\pi \colon Y \to X$ (Definition 1.1.3) such that $\pi^{-1}(\operatorname{Sing} X)$ is an snc divisor on $Y$.

Node: SG0V100103 · Lean: none

The resolution $\nu \colon \mathbb A^1_k \to X$ of the cusp is a log resolution: $\nu^{-1}(0)$ is the reduced point $t = 0$, and on a regular curve every finite set of closed points is an snc divisor, since a regular local ring of dimension one has a regular system of parameters with one element. For a non-example take the union $X = V(x, y) \cup V(z, w)$ of two planes in $\mathbb A^4_k$ that meet only at the origin. Each plane is regular, and the origin is singular, because a regular local ring is a domain and $\mathcal O_{X,0}$ has two minimal primes. The normalization $\mathbb A^2_k \sqcup \mathbb A^2_k \to X$ is a resolution in the sense of Definition 1.1.3: it is finite, hence proper; it is an isomorphism over $X \setminus \{0\}$, where the two planes are disjoint; and the preimage of $X \setminus \{0\}$ is dense. The preimage of $\operatorname{Sing} X$ is two points, which have codimension $2$ in the planes. So it is not a divisor, and the normalization is not a log resolution.

The next form is relative to a regular ambient scheme. If $\pi \colon M' \to M$ is a proper morphism that is an isomorphism over a dense open $U \subseteq M$, the *strict transform* of a closed subset $X \subseteq M$ is the closure of $\pi^{-1}(X \cap U)$ in $M'$.

**Definition 1.2.3 (embedded resolution).** Let $M$ be a regular Noetherian scheme and $X \subseteq M$ a reduced closed subscheme whose singular locus is closed (this holds when $M$ is excellent, Section 1.1). An *embedded resolution* of $X \subseteq M$ is a proper morphism $\pi \colon M' \to M$ such that

1. $M'$ is regular, $\pi$ is an isomorphism over $M \setminus \operatorname{Sing} X$, and $\pi^{-1}(M \setminus \operatorname{Sing} X)$ is dense in $M'$;
2. the strict transform $X'$ of $X$ is regular;
3. $E = \pi^{-1}(\operatorname{Sing} X)$ is an snc divisor, and $X'$ has normal crossings with $E$: every $y \in M'$ has a regular system of parameters $z_1, \dots, z_d$ of $\mathcal O_{M',y}$ such that, near $y$, $X' = V(z_1, \dots, z_c)$ and $E = V(z_{c+1} \cdots z_{c+r})$ for some $c, r \ge 0$.

Node: SG0V100104 · Lean: none

When $X$ is a hypersurface, condition 3 says that $X' \cup E$ is an snc divisor. In every codimension the restriction $\pi|_{X'} \colon X' \to X$ is then a resolution of $X$ (Exercise 1.9.4). For the plane cusp $X = V(y^2 - x^3) \subseteq \mathbb A^2_k$, Example 1.2.11 shows that three point blowups give an embedded resolution, and that the first blowup alone does not: there $X'$ is regular, but it is tangent to the exceptional curve.

**Definition 1.2.4 (principalization).** Let $M$ be a regular Noetherian scheme and $I \subseteq \mathcal O_M$ a coherent ideal such that $V(I)$ is nowhere dense in $M$. A *principalization* of $I$ is a proper morphism $\pi \colon M' \to M$ such that

1. $M'$ is regular, $\pi$ is an isomorphism over $M \setminus V(I)$, and $\pi^{-1}(M \setminus V(I))$ is dense in $M'$;
2. the ideal $I \mathcal O_{M'}$ is invertible, and $\pi^{-1}(V(I))$ is an snc divisor on $M'$.

Node: SG0V100105 · Lean: `Singularity.IsPrincipalization`

Proposition 1.2.10 shows that condition 2 makes $I\mathcal O_{M'}$, at each point, a monomial $z_1^{a_1} \cdots z_r^{a_r}$ in part of a regular system of parameters, which is how principalization is usually stated. The blowup of the origin principalizes $I = (x, y)$ on $\mathbb A^2_k$: in the chart $y = x y_1$ we get $I\mathcal O = (x, x y_1) = (x)$, and symmetrically in the other chart. The same blowup does not principalize $(y^2 - x^3)$: in the chart $y = x y_1$ the transform is $(x^2(y_1^2 - x))$, which is invertible, but its zero set $V(x) \cup V(y_1^2 - x)$ is the tangent pair from the non-examples above, with $y_1$ in place of $y$.

### The one blowup form

A resolution built as a long sequence of blowups at chosen centres is hard to globalize: at each step the centre must be chosen so that local choices agree. It is also hard to compare two such resolutions. A blowup of one coherent ideal is a single algebraic object. Ideals can be added, multiplied and compared, and they are determined by local data, so a global ideal can be assembled from ideals defined on pieces. This is the form in which the book proves resolution, [under the hypotheses of Theorem 1.6.4]{.unproved latex-cmd="hbwarn"}.

We recall the blowup of a coherent ideal $J$ on a Noetherian scheme $X$: $\operatorname{Bl}_J X = \operatorname{Proj}_X \bigoplus_{d \ge 0} J^d$, with its projection $\pi$ to $X$ [Har, Section II.7], [Blow]. It is projective over every affine open subset of $X$, hence proper [Har, Theorem II.4.9], since properness is local on the target; it is projective over all of $X$ when $X$ has an ample invertible sheaf [Har, Proposition II.7.10(b)], for instance when $X$ is quasi-projective over a field. The ideal $J\mathcal O_{\operatorname{Bl}_J X}$ is invertible, and $\pi$ is an isomorphism over $X \setminus V(J)$ [Har, Proposition II.7.13]. If $X = \operatorname{Spec} A$ and $J$ is generated by $g_1, \dots, g_m$, then $\operatorname{Bl}_J X$ is covered by the charts $\operatorname{Spec} A[J/g_i]$, where $A[J/g_i]$ is the subring of the localization $A_{g_i}$ generated by the image of $A$ and the fractions $g_j/g_i$; on this chart $J$ becomes the principal ideal generated by $g_i$ [Blow]. Section 6.1 develops this.

**Definition 1.2.5 (strong resolution by one blowup).** Let $X$ be a reduced Noetherian scheme. A *strong resolution* of $X$ is a coherent ideal $J \subseteq \mathcal O_X$ such that, with $\pi \colon W = \operatorname{Bl}_J X \to X$,

$$\text{(a) } V(J) \subseteq \operatorname{Sing} X; \qquad \text{(b) } W \text{ is regular}; \qquad \text{(c) } \pi^{-1}(V(J)) \text{ is an snc divisor on } W.$$

We also call the morphism $\pi$ a strong resolution of $X$.

Node: SG0V100106 · Lean: none

The definition asks nothing of $\pi$ directly: it is proper, and Proposition 1.2.8 shows that it is a resolution. Condition (c) is about the closed set $\pi^{-1}(V(J))$, with its reduced structure. The ideal $J\mathcal O_W$ itself is usually not reduced (in Example 1.2.11 it is $(y_1^2)$), and asking that it be radical would make the definition useless.

**Remark 1.2.6 (the degenerate ideals).** Let $X \ne \emptyset$. Every generic point $\eta$ of $X$ is regular, because $\mathcal O_{X,\eta}$ is a reduced Noetherian local ring of dimension zero, hence a field. So condition (a) forces $V(J)$ to contain no generic point of $X$. In particular $J = 0$, whose blowup is empty, is excluded by (a). The ideal $J = \mathcal O_X$ satisfies (a) and (c), and its blowup is $X$ itself; so (b) allows it exactly when $X$ is regular. On a regular scheme, (a) forces $V(J) = \emptyset$, so the unit ideal is the only strong resolution, and its blowup is the identity.

**Example 1.2.7 (the node by one blowup).** Let $X = V(xy) \subseteq \mathbb A^2_k$, so $X = \operatorname{Spec} A$ with $A = k[x, y]/(xy)$, and let $J = (x, y)A$. The origin is the only singular point: away from it one of $x, y$ is a unit and $X$ is locally a coordinate line, while $\mathcal O_{X,0}$ is not a domain. We compute $W = \operatorname{Bl}_J X$. In $A_x$ we have $y = x^{-1} \cdot xy = 0$, so $A_x = k[x, x^{-1}]$, the image of $A$ in $A_x$ is $k[x]$, and $y/x = 0$ in $A_x$. Hence $A[J/x] = k[x]$, and the chart $\operatorname{Spec} A[J/x]$ is the line $V(y)$. Symmetrically $A[J/y] = k[y]$ is the line $V(x)$. The two charts meet in the locus of $\operatorname{Spec} A[J/x]$ where $y/x$ is invertible, and $y/x = 0$ there, so they are disjoint. So $W = \mathbb A^1_k \sqcup \mathbb A^1_k$, the two branches pulled apart, which is regular. On the first chart $J\mathcal O_W = (x, 0) = (x)$, and $\pi^{-1}(V(J))$ is the reduced point $x = 0$; similarly on the second. Two reduced points on a regular curve form an snc divisor. So $J$ is a strong resolution of $X$, and $\pi$ is the normalization.

### What the strong form gives

**Proposition 1.2.8 (a strong resolution is a log resolution).** Let $X$ be a reduced Noetherian scheme and $J$ a strong resolution of $X$, with $\pi \colon W = \operatorname{Bl}_J X \to X$. Then:

1. $\pi$ is proper and is an isomorphism over $X \setminus V(J)$;
2. $\pi^{-1}(X \setminus V(J))$ is dense in $W$;
3. $V(J) = \operatorname{Sing} X$ as sets;
4. $\pi$ is a resolution of $X$ and a log resolution of $X$.

Node: SG0V100107 · Lean: in parts, below

Lean: for every locally Noetherian scheme $X$, reduced or not. Part (1) is the field `Singularity.IsStrongResolution.proper` with `Singularity.IsBlowup.isIso_restrict_supportCompl`, part (2) is `Singularity.IsBlowup.dense_preimage_supportCompl`, part (3) is `Singularity.IsStrongResolution.support_eq_compl_regularLocus`, and part (4) is `Singularity.IsStrongResolution.isResolution` with `Singularity.IsStrongResolution.exists_isSncDivisor_preimage_singularLocus`.

*Proof.* (1) This is the recollection before Definition 1.2.5.

(2) The ideal $J\mathcal O_W$ is invertible, so every point of $W$ has an affine neighbourhood $\operatorname{Spec} B$ on which $J\mathcal O_W = gB$ for some $g \in B$. Since $gB$ is a free $B$-module of rank one, $g$ is a nonzerodivisor of $B$. In a Noetherian ring the set of zerodivisors is the union of the associated primes, and every minimal prime is associated [Mat, Theorems 6.1 and 6.5], so $g$ lies in no minimal prime of $B$. Hence the closed set $V(g) = \pi^{-1}(V(J)) \cap \operatorname{Spec} B$ contains no generic point of $\operatorname{Spec} B$. So the open set $W \setminus \pi^{-1}(V(J)) = \pi^{-1}(X \setminus V(J))$ contains every generic point of the Noetherian scheme $W$, and is dense.

(3) By (1), $X \setminus V(J)$ is isomorphic to the open subscheme $\pi^{-1}(X \setminus V(J))$ of $W$, which is regular by (b). So $X \setminus V(J) \subseteq \operatorname{Reg} X$, that is, $\operatorname{Sing} X \subseteq V(J)$. The reverse inclusion is (a).

(4) By (3), $\operatorname{Reg} X = X \setminus V(J)$. So (1) and (2) say that $\pi$ is proper, is an isomorphism over $\operatorname{Reg} X$, and that $\pi^{-1}(\operatorname{Reg} X)$ is dense in $W$; and $W$ is regular by (b). So $\pi$ is a resolution. By (3), $\pi^{-1}(\operatorname{Sing} X) = \pi^{-1}(V(J))$, which is an snc divisor by (c). So $\pi$ is a log resolution. $\square$

So the forms that hold for every strong resolution are

$$\text{strong resolution} \Longrightarrow \text{log resolution} \Longrightarrow \text{resolution},$$

where the second implication is the definition. Later chapters use statement (3) often: the centre of a strong resolution is the singular locus, as a set.

**Remark 1.2.9 (pairs, principalization and embedded resolution).** The book proves the one blowup form, [under the hypotheses of Theorem 1.6.4]{.unproved latex-cmd="hbwarn"}, for *pairs* $(X, B)$, where $B \subseteq X$ is a closed nowhere dense subset containing $\operatorname{Sing} X$: a strong resolution of the pair is a coherent $J$ with $V(J) \subseteq B$, $\operatorname{Bl}_J X$ regular and $\pi^{-1}(B)$ an snc divisor (Section 8.1). The proof gives in addition a monomial clause: [a given coherent ideal $\mathcal I$ with $V(\mathcal I) \subseteq B$ can be made, after the blowup, a monomial in local equations of the components of $\pi^{-1}(B)$]{.unproved latex-cmd="hbwarn"} (Theorem 1.6.4 (3)). For a regular $M$ and the pair $(M, V(I))$, [this gives a principalization of $I$ by one blowup]{.unproved latex-cmd="hbwarn"} (Section 8.1). Embedded resolution is a different matter. If $X \subseteq M$ has codimension at least $2$, then a principalization of the ideal $I_X$ of $X$ is an isomorphism only over $M \setminus X$, so the strict transform of $X$ is the closure of the empty set: principalization of $I_X$ makes $X$ disappear. For a hypersurface the pair $(M, X)$ makes the total transform of $X$ an snc divisor, but it gives no control of where $\pi$ is an isomorphism along the regular part of $X$. The book does not claim that the one blowup form implies embedded resolution; Remark 8.1.9 explains what is missing, and Section 22.2 returns to it.

The last implication we prove here is the reason why condition 2 of Definition 1.2.4 is the right one.

**Proposition 1.2.10 (an invertible ideal with snc support is monomial).** Let $W$ be a regular Noetherian scheme and $L \subseteq \mathcal O_W$ an invertible ideal such that $V(L)$ is an snc divisor. Let $y \in V(L)$, and let $z_1, \dots, z_d$ and $r$ be as in Definition 1.2.1 at $y$. Then there are integers $a_1, \dots, a_r \ge 1$ and a unit $u$ of $\mathcal O_{W,y}$ with

$$L_y = (u\, z_1^{a_1} \cdots z_r^{a_r}) = (z_1^{a_1} \cdots z_r^{a_r}).$$

Node: SG0V100108 · Lean: `Singularity.OneBlowup.exists_eq_unit_mul_prod_pow_of_radical_eq`

Lean: the statement at $y$, for $R = \mathcal O_{W,y}$ regular local with $z_1, \dots, z_d$ a regular system of parameters and $L_y = gR$ with $\sqrt{gR} = (z_1 \cdots z_r)$, is `Singularity.OneBlowup.exists_eq_unit_mul_prod_pow_of_radical_eq`. That $z_i$ does not divide $z_j$ for $i \ne j$ is `Singularity.IsRegularSystemOfParameters.not_dvd_of_ne`.

*Proof.* Let $R = \mathcal O_{W,y}$, a regular local ring. Then $R$ is a unique factorization domain [Mat, Theorem 20.3]. Each $z_i$ is a prime element, because $R/z_iR$ is a regular local ring [Mat, Theorem 14.2], hence a domain. For $i \ne j$ the elements $z_i$ and $z_j$ are not associate, since their classes in $\mathfrak m/\mathfrak m^2$ are linearly independent. Since $L$ is invertible, $L_y = gR$ for some $g \ne 0$. The ideal of $V(L)$ at $y$, with its reduced structure, is the radical of $gR$, so $\sqrt{gR} = (z_1 \cdots z_r)$. Write $g = u q_1^{b_1} \cdots q_s^{b_s}$ with $u$ a unit, $q_j$ pairwise non-associate primes and $b_j \ge 1$. Then $\sqrt{gR} = (q_1 \cdots q_s)$, because a product of pairwise non-associate primes generates a radical ideal in a unique factorization domain. So $(q_1 \cdots q_s) = (z_1 \cdots z_r)$, and by unique factorization $s = r$ and, after renumbering, $q_i$ is associate to $z_i$. Absorbing the units into $u$ gives $g = u z_1^{a_1} \cdots z_r^{a_r}$ with $a_i \ge 1$. $\square$

### The cusp in every form

**Example 1.2.11 (the cusp: embedded resolution, principalization, and one blowup).** Let $f = y^2 - x^3$ on $M = \mathbb A^2_k$, over any field $k$. No step below divides by an integer, so the computation is the same in every characteristic.

*Blowup 1.* Blow up the origin. In the chart $y = x y_1$ we get $f = x^2(y_1^2 - x)$. The exceptional curve is $E_1 = V(x)$, it appears with multiplicity $2$, and the strict transform $C_1 = V(y_1^2 - x)$ is regular and is tangent to $E_1$ at $(x, y_1) = (0, 0)$: the two curves have the same tangent line $x = 0$. In the chart $x = x_1 y$ we get $f = y^2(1 - x_1^3 y)$; here $E_1 = V(y)$ does not meet the strict transform $V(1 - x_1^3 y)$. So after one blowup the total transform is snc except at one point, the origin of the first chart.

*Blowup 2.* Blow up that point, in the coordinates $x, y_1$. In the chart $x = y_1 x_2$,
$$f = y_1^2 x_2^2 (y_1^2 - y_1 x_2) = y_1^3 x_2^2 (y_1 - x_2).$$
Here $E_2 = V(y_1)$ has multiplicity $3$, the strict transform of $E_1$ is $V(x_2)$, and the strict transform of the curve is $C_2 = V(y_1 - x_2)$. They are three regular curves through the origin of a regular surface, pairwise transverse. That is not snc: three members of a regular system of parameters of a local ring of dimension $2$ cannot exist. Away from the origin of this chart at most one of the three curves passes through each point. In the chart $y_1 = x y_2$ we get $f = x^2(x^2 y_2^2 - x) = x^3(x y_2^2 - 1)$, and the strict transform $V(x y_2^2 - 1)$ does not meet $E_2 = V(x)$.

*Blowup 3.* Blow up the origin of the chart with coordinates $y_1, x_2$. In the chart $x_2 = y_1 x_3$,
$$f = y_1^3 \, y_1^2 x_3^2 \, (y_1 - y_1 x_3) = y_1^6 x_3^2 (1 - x_3),$$
so $E_3 = V(y_1)$ has multiplicity $6$, $E_1 = V(x_3)$ and $C' = V(1 - x_3)$ are disjoint, and each meets $E_3$ transversally. In the chart $y_1 = x_2 y_3$,
$$f = x_2^3 y_3^3 \, x_2^2 \, (x_2 y_3 - x_2) = x_2^6 y_3^3 (y_3 - 1),$$
so $E_3 = V(x_2)$, $E_2 = V(y_3)$ and $C' = V(y_3 - 1)$, again snc. The total transform of $f$ is
$$2E_1 + 3E_2 + 6E_3 + C',$$
and its support is an snc divisor. So the composite $\pi \colon M' \to \mathbb A^2_k$ of the three blowups principalizes $(f)$ (Definition 1.2.4), and it is an embedded resolution of $V(f) \subseteq \mathbb A^2_k$ (Definition 1.2.3): the strict transform $C'$ is regular and crosses $E_1 + E_2 + E_3$ transversally at one point of $E_3$.

*One blowup of the curve.* Now let $X = V(f)$ itself, $X = \operatorname{Spec} A$ with $A = k[x, y]/(y^2 - x^3)$, and $J = (x, y)A$, so $V(J) = \operatorname{Sing} X$ by Example 1.1.7. In the chart $A[J/x]$, put $y_1 = y/x$. In $A_x$ we have $y_1^2 = y^2/x^2 = x$, so $x = y_1^2$ and $y = x y_1 = y_1^3$, and $A[J/x] = k[y_1]$, a line; this is the computation of the normalization in Example 1.1.7, with $y_1 = t$. In the chart $A[J/y]$, put $x_1 = x/y$; in $A_y$ we have $x_1^3 y = x^3/y^2 = 1$, so $y$ is a unit and $J$ generates the unit ideal on this chart, which contains no point over the origin. So $W = \operatorname{Bl}_J X = \operatorname{Spec} k[y_1]$, which is regular, and
$$J\mathcal O_W = (x, y) = (y_1^2, y_1^3) = (y_1^2).$$
The set $\pi^{-1}(V(J)) = V(y_1)$ is one reduced point of the regular curve $W$, an snc divisor. So $J = (x, y)$ is a strong resolution of the cusp, and $\pi$ is its normalization. The ideal $J\mathcal O_W$ is not reduced, which is why Definition 1.2.5 (c) is about the set $\pi^{-1}(V(J))$.

The three point blowups of the plane are, as a morphism, the blowup of a single ideal of $k[x, y]$ supported at the origin, because a composite of blowups is a blowup (for varieties over an algebraically closed field this is a case of [Har, Theorem II.7.17]). That ideal is not radical, since the blowup of a radical ideal supported at the origin is the blowup of the origin. Section 6.1 explains the general construction, and Exercise 1.9.13 asks the reader to prove the statement in this case.
