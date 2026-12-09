---
title: The one blowup form of resolution
nodes: [SG0000000V, SG0V100801, SG0V100802, SG0V100803, SG0V100804, SG0V100805, SG00000004, SG0V100806, SG0V100807, SG0V100808]
sources: [Hir64, Har, Kol07, EGA2, EGA4, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The one blowup form of resolution

The classical statements of resolution describe a sequence of blowups with regular centres, chosen one at a time by an invariant that drops at each step. The method of this book does not produce such a sequence. It produces one coherent ideal, found all at once from data on a compact space, whose blowup is regular and turns the bad locus into a simple normal crossings divisor. This section fixes that form of the theorem, proves that it gives resolution, log resolution and monomial principalization of ideals, and says what it does not give. Everything in this section holds over an arbitrary field $k$; from Section 8.3 on, $k$ is F-finite of characteristic $p$.

We identify a closed subset of a scheme with the reduced closed subscheme on it, and write $\mathcal I_D$ for its ideal sheaf. A scheme of finite type means a scheme of finite type over $k$.

The boundary of a resolution should look, near each of its points, like a union of coordinate hyperplanes. We ask this at the level of stalks, where it is easiest to check, and show in Lemma 8.1.2 that the condition then holds on a neighbourhood.

**Definition 8.1.1 (simple normal crossings divisor).** Let $W$ be a regular Noetherian scheme and $D \subseteq W$ a closed subset. We say that $D$ is *snc at* a point $x \in W$ if $x \notin D$, or if there are a regular system of parameters $z_1, \dots, z_d$ of $\mathcal O_{W,x}$ and an integer $1 \le r \le d$ with $\mathcal I_{D,x} = (z_1 \cdots z_r)\mathcal O_{W,x}$. We say that $D$ is a *simple normal crossings divisor*, or an *snc divisor*, if it is snc at every point of $W$. The empty set is an snc divisor.

Node: SG0000000V · Lean: `Singularity.IsSncDivisor`

The word *simple* refers to the components. Suppose that $D$ is snc at $x \in D$ with $z_1, \dots, z_d$ and $r$ as in the definition. Each ring $\mathcal O_{W,x}/(z_i)$ is a regular local ring, hence a domain, so each $z_i$ is a prime element, and the $z_i$ are pairwise not associate because their images in $\mathfrak m_x/\mathfrak m_x^2$ are linearly independent. The minimal primes of $(z_1 \cdots z_r)$ are therefore exactly the ideals $(z_i)$. So exactly $r$ irreducible components of $D$ pass through $x$, the $i$-th has local equation $z_i$, and each of them is regular at $x$. For a divisor with normal crossings in the weaker sense one asks only that the completion of $\mathcal O_{W,x}$ sees such a product, and then a single component may cross itself.

*Example.* Let $W = \mathbb A^2_k$ and $D = V(xy)$. At the origin take $z_1 = x$, $z_2 = y$ and $r = 2$. At a point $(0, c)$ with $c \ne 0$ the function $y$ is a unit, so $\mathcal I_{D} = (x)$ there; take the regular system of parameters $x, y - c$ and $r = 1$. At a point $(c, 0)$ with $c \ne 0$ proceed in the same way, and at the remaining points of $D$, which are not rational over $k$, the same argument applies with $y - c$ replaced by a generator of the maximal ideal of the point in $k[y]$. So $D$ is an snc divisor.

*Non-examples.* Let $W = \mathbb A^2_k$ and $R = k[x,y]_{(x,y)}$, a unique factorization domain.

1. The cusp $D = V(y^2 - x^3)$. The polynomial $f = y^2 - x^3$ is irreducible in $k[x,y]$, so it is a prime element of $R$. If $(f) = (z_1 \cdots z_r)$ with $r \ge 2$, then $f$ is the product of two non-units, which a prime element is not. If $r = 1$, then $f$ is associate to $z_1$, an element of a regular system of parameters, so $f \notin \mathfrak m^2$; but $f \in \mathfrak m^2$. So $D$ is not snc at the origin.
2. The union $D = V(x(x - y^2))$ of a line and a parabola. Both components are regular. If $(x(x - y^2)) = (z_1 \cdots z_r)$, unique factorization forces $r = 2$ and $\{z_1, z_2\}$ to be associate to $\{x, x - y^2\}$. The two elements $x$ and $x - y^2$ have the same image in $\mathfrak m/\mathfrak m^2$, so they are not part of one regular system of parameters. The components are tangent, and $D$ is not snc at the origin.
3. The nodal cubic $D = V(y^2 - x^2(x + 1))$. The polynomial is irreducible, since a factorization $(y - a)(y - b)$ with $a, b \in k[x]$ would give $a^2 = x^2(x + 1)$ in every characteristic. As in the first case $D$ is not snc at the origin. For $p \ne 2$ the completion of $R$ sees two transversal branches $y = \pm x\sqrt{1 + x}$, so $D$ has normal crossings in the weaker sense, but its single component is singular at the origin. For $p = 2$ the equation is $(y + x)^2 + x^3$, a cusp in the coordinates $x, y + x$.

**Lemma 8.1.2 (snc divisors near a point; monomial generators).** Let $W$ be a regular scheme of finite type over $k$, let $D \subseteq W$ be closed, and let $x \in D$ be a point at which $D$ is snc, with $z_1, \dots, z_d$ and $r$ as in Definition 8.1.1.

1. There is an open neighbourhood $U$ of $x$ on which $z_1, \dots, z_r$ are regular functions, such that $\mathcal I_D|_U = (z_1 \cdots z_r)\mathcal O_U$ and, for every $y \in U$, those $z_i$ that vanish at $y$ are part of a regular system of parameters of $\mathcal O_{W,y}$. In particular $D$ is snc at every point of $U$, the set of points at which $D$ is snc is open, and the irreducible components of $D \cap U$ are regular.
2. Let $\mathfrak g \subseteq \mathcal O_W$ be a coherent ideal that is invertible at $x$ and satisfies $V(\mathfrak g) \subseteq D$ near $x$. Then $\mathfrak g_x = (z_1^{e_1} \cdots z_r^{e_r})$ for unique integers $e_1, \dots, e_r \ge 0$.

Node: SG0V100801 · Lean: none

Lean: part 1 on a scheme locally of finite type over a field. For the given $z_1,\dots,z_r$ there are sections near $x$ with these germs and an open neighbourhood $U$ of $x$ on which they give the snc condition at every point, `Singularity.exists_forall_isRegularSystemOfParameters_of_eq_span_prod`, with `Singularity.exists_forall_isRegularSystemOfParameters_of_isSncAt` and `Singularity.exists_isOpen_forall_isSncAt`. One open neighbourhood $U$ of $x$ with $\mathcal I_D|_U = (z_1 \cdots z_r)\mathcal O_U$, on which $D$ is an snc divisor with regular components, is `Singularity.exists_isOpen_isSncDivisor_of_eq_span_prod`; that statement does not keep the claim that at every $y \in U$ the $z_i$ that vanish at $y$ are part of a regular system of parameters, which the first statement gives on an open set not shown to be the same $U$. The set of points where $D$ is snc is open, `Singularity.isOpen_setOf_isSncAt`, $D$ is an snc divisor on $U$, `Singularity.isSncDivisor_comap_ι`, and its components are regular, `Singularity.exists_isOpen_isRegularScheme_subscheme`, through `Singularity.isRegularScheme_subscheme_of_isSncDivisor`. Part 2 is `Singularity.existsUnique_span_prod_pow_of_isSncAt`, below.

Node: SG0V100802 · Lean: `Singularity.existsUnique_span_prod_pow_of_isSncAt`

Lean: part 2 is `Singularity.existsUnique_span_prod_pow_of_isSncAt`, on a locally Noetherian $W$. The inclusion $V(\mathfrak g) \subseteq D$ near $x$ puts $z_1 \cdots z_r$ in the radical of $\mathfrak g_x$ by `Singularity.stalkIdeal_le_radical_of_support_inter_subset`, and the exponents are unique by `Singularity.IsRegularSystemOfParameters.eq_of_span_prod_pow_eq`.

*Proof.* Idea of the proof: the conditions in Definition 8.1.1 are statements about finitely many coherent sheaves and finitely many closed subschemes at one point, and each of them spreads to a neighbourhood. The only point that needs care is that the $z_i$ stay part of a regular system of parameters at nearby points, which we get from a dimension count. Part 2 is unique factorization.

We prove part 1 in five steps.

Step 1. Choose an affine open neighbourhood of $x$ on which $z_1, \dots, z_d$ are regular functions. The sheaves $\mathcal I_D$ and $(z_1 \cdots z_r)\mathcal O_W$ are coherent ideals with the same stalk at $x$. The quotients of their sum by each of them are coherent sheaves with zero stalk at $x$, so their supports are closed sets not containing $x$, and after removing them the two ideals agree. Since $W$ is regular, its local rings are domains, so only one irreducible component of $W$ passes through $x$; we remove the others. We call the resulting open set $U$. It is irreducible and reduced, hence integral, and every smaller open neighbourhood of $x$ has the same properties.

Step 2. For a nonempty subset $S \subseteq \{1, \dots, r\}$ let $Z_S \subseteq U$ be the closed subscheme defined by the $z_i$ with $i \in S$. Its local ring at $x$ is $\mathcal O_{W,x}/(z_i : i \in S)$, which is regular of dimension $d - |S|$ because the $z_i$ are part of a regular system of parameters. In particular it is a domain. Hence exactly one irreducible component of $Z_S$ passes through $x$, and the nilradical of $\mathcal O_{Z_S}$, a coherent ideal, has zero stalk at $x$. We shrink $U$ by removing, for each of the finitely many $S$, the other components of $Z_S$ and the support of its nilradical. Then every $Z_S$ is integral.

Step 3. The regular locus of a scheme of finite type over a field is open [EGA4, Scholie 7.8.3]. The regular locus of each $Z_S$ contains $x$, and we shrink $U$ once more so that every $Z_S$ is regular.

Step 4. Let $y \in U$ and let $S$ be the set of $i \le r$ with $z_i(y) = 0$. If $S$ is empty, then $z_1 \cdots z_r$ is a unit at $y$ and $y \notin D$. Otherwise $y \in Z_S$. For an integral scheme $Y$ of finite type over $k$ and a point $y \in Y$ we have $\dim \mathcal O_{Y,y} = \dim Y - \dim \overline{\{y\}}$ [Har, Exercise II.3.20]. Applying this to $U$ and to $Z_S$ at the point $x$ gives $\dim U = d + \dim \overline{\{x\}}$ and $\dim Z_S = d - |S| + \dim \overline{\{x\}}$, so $\dim Z_S = \dim U - |S|$. Applying it at $y$ gives $\dim \mathcal O_{Z_S,y} = \dim \mathcal O_{W,y} - |S|$.

Step 5. Let $(R, \mathfrak m)$ be a regular local ring of dimension $e$ and $f_1, \dots, f_s \in \mathfrak m$ such that $R/(f_1, \dots, f_s)$ is regular of dimension $e - s$. The cotangent space of $R/(f)$ is $\mathfrak m/(\mathfrak m^2 + (f))$, of dimension $e - s$, so the images of $f_1, \dots, f_s$ in $\mathfrak m/\mathfrak m^2$ span a space of dimension $s$ and are linearly independent. Extend them to a basis by elements $u_{s+1}, \dots, u_e$ of $\mathfrak m$. By Nakayama's lemma $f_1, \dots, f_s, u_{s+1}, \dots, u_e$ generate $\mathfrak m$, so they form a regular system of parameters. We apply this to $R = \mathcal O_{W,y}$ and the $z_i$ with $i \in S$, using Steps 3 and 4: those $z_i$ are part of a regular system of parameters of $\mathcal O_{W,y}$. Since the other $z_i$ are units at $y$, we have $\mathcal I_{D,y} = (\prod_{i \in S} z_i)$, and $D$ is snc at $y$.

The remaining claims of part 1 follow: $D \cap U$ is the union of the integral regular subschemes $Z_{\{i\}}$, $i \le r$, which are pairwise distinct because they are distinct at $x$, so they are the irreducible components of $D \cap U$.

For part 2, the ring $\mathcal O_{W,x}$ is a regular local ring, hence a unique factorization domain (Auslander and Buchsbaum [Mat, Theorem 20.3]). Let $g$ generate $\mathfrak g_x$; it is nonzero because $\mathfrak g$ is invertible at $x$. The inclusion $V(\mathfrak g) \subseteq D$ near $x$ says that $z_1 \cdots z_r$ lies in the radical of $(g)$, so $g$ divides $(z_1 \cdots z_r)^N$ for some $N$. Every prime factor of $g$ therefore divides some $z_i$, and is associate to it because $z_i$ is prime. Hence $g = u\, z_1^{e_1} \cdots z_r^{e_r}$ with $u$ a unit, and the exponents are unique because the $z_i$ are pairwise not associate. $\square$

Part 2 is Proposition 6.3.6. We have repeated it with its proof because Corollary 8.1.7 and the proof of Theorem 12.3.1 (where it is Lemma 12.3.3) use it in exactly this form.

The next definition is the form of resolution that the book proves. The data are a scheme and a closed set that contains its singular locus and may contain more: a divisor that one wants to make snc, or the cosupport of an ideal one wants to make monomial. The centre of the blowup may be any closed set inside it, and need not be regular.

**Definition 8.1.3 (pairs, strong resolutions, the assertion $\mathrm{OB}_n(k)$).** A *pair* $(X, B)$ over $k$ is a reduced separated scheme $X$ of finite type over $k$ together with a closed nowhere dense subset $B \subseteq X$ that contains the singular locus $\operatorname{Sing} X$. A *strong resolution* of the pair is a coherent ideal $J \subseteq \mathcal O_X$ such that, with $\sigma \colon W = \operatorname{Bl}_J X \to X$ the blowup:

- (a) $V(J) \subseteq B$;
- (b) $W$ is regular;
- (c) $\sigma^{-1}(B)$ is an snc divisor on $W$.

For $n \ge 0$, $\mathrm{OB}_n(k)$ is the assertion that every pair $(X, B)$ over $k$ with $\dim X \le n$ has a strong resolution.

Node: SG0V100803 · Lean: `Singularity.IsStrongResolutionOfPair`

Node: SG0V100804 · Lean: `Singularity.OneBlowupInDim`

A pair in this sense gives a pair $(X, \mathcal I_B)$ in the sense of Definition 7.3.1, with boundary ideal $\mathcal I_B$. In this section we keep the letter $\sigma$ for the blowup map, because from Section 8.2 on the letter $\pi$ denotes a boundary ideal, as in Chapter 7.

*Example.* Let $X$ be the cusp $y^2 = x^3$ (E1) and $B = \{0\}$. Off the origin $X$ is smooth by the Jacobian criterion, in every characteristic, and at the origin it is not regular because $y^2 - x^3 \in (x,y)^2$; so $\operatorname{Sing} X = B$. Example 8.1.11 shows that $J = (x,y)$ is a strong resolution: $W = \mathbb A^1$ and $\sigma^{-1}(B)$ is one reduced point.

*Non-example.* Let $X = \mathbb A^2_k$, let $B$ be the cusp $V(y^2 - x^3)$ and $J = (x, y)$. Conditions (a) and (b) hold. In the chart $y = xy_1$ of the blowup, $\sigma^{-1}(B) = V(x(y_1^2 - x))$, the union of the exceptional curve and the strict transform of the cusp, and $x$ and $y_1^2 - x$ have dependent images in the cotangent space at the origin of the chart. So (c) fails, and $(x,y)$ is not a strong resolution of $(\mathbb A^2, B)$. The classical embedded resolution of the cusp needs three point blowups; Example 8.1.12 shows how two point blowups become one blowup.

**Proposition 8.1.4 (first properties of a strong resolution).** Let $(X, B)$ be a pair, $J$ a strong resolution and $\sigma \colon W = \operatorname{Bl}_J X \to X$.

1. $\sigma$ is projective over every affine open subset of $X$ (Proposition 6.1.4(1)), in particular proper, and an isomorphism over $X \smallsetminus V(J)$, in particular over $X \smallsetminus B$.
2. $\sigma^{-1}(X \smallsetminus B)$ is dense in $W$.
3. $\operatorname{Sing} X \subseteq V(J)$.
4. If $X$ is integral, then $W$ is integral and $\sigma$ is birational.

Node: SG0V100805 · Lean: in parts, below

Lean: parts 1 to 4 without the projectivity over affine open subsets and the birationality are `Singularity.IsStrongResolutionOfPair.consequences`, for a boundary $B$ with empty interior; the projectivity over affine open subsets is Proposition 6.1.4(1), `Singularity.IsBlowup.isLocallyProjective`; and the birationality is `Singularity.IsStrongResolutionOfPair.birationalOver`, which does not need $X$ integral.

*Proof.* Part 1 is Proposition 6.1.4; properness is local on the target. We do not claim that $\sigma$ is projective over all of $X$, which need not be quasi-projective; only properness is used later. For part 2, the ideal $J\mathcal O_W$ is invertible (Theorem 6.1.3), so near each point it is generated by a nonzerodivisor $g$. In a Noetherian ring the minimal primes consist of zerodivisors [Mat, Theorem 6.1], so $g$ lies in no minimal prime, $V(J\mathcal O_W)$ contains no generic point of $W$, and its complement $W'$ is dense in $W$. By part 1, $\sigma$ maps $W'$ isomorphically onto $X \smallsetminus V(J)$. The open set $X \smallsetminus B$ is dense in $X$, because $B$ is closed and nowhere dense, and it is contained in $X \smallsetminus V(J)$, so it is dense there. Its preimage is therefore dense in $W'$, hence in $W$. For part 3, $X \smallsetminus V(J)$ is isomorphic to the open subset $W'$ of the regular scheme $W$. Part 4 is Proposition 6.1.4, since $V(J) \subseteq B$ is nowhere dense. $\square$

Part 3 shows that the centre of a strong resolution always contains the singular locus, even though Definition 8.1.3 asks only that it lie in $B$.

A resolution should change nothing where the scheme is already regular, and it should not add components that lie over the singular locus. The definition asks for both, the first so that an alteration, such as a finite cover of degree greater than one, does not count as a resolution, and the second by a density condition.

**Definition 8.1.5 (resolution).** Let $X$ be a reduced separated scheme of finite type over $k$. A *resolution* of $X$ is a proper morphism $f \colon Y \to X$ with $Y$ regular, together with an open set $U \subseteq X$ that contains the regular locus of $X$, such that $f$ restricts to an isomorphism $f^{-1}(U) \to U$ and $f^{-1}(U)$ is dense in $Y$.

Node: SG00000004 · Lean: `Singularity.IsResolution`

*Example.* The normalization $\mathbb A^1 \to X$ of the cusp, with $U = X \smallsetminus \{0\}$ (Example 8.1.11).

*Non-example.* Let $Y = \mathbb A^1 \sqcup \operatorname{Spec} k$, mapping to the cusp by the normalization on the first part and to the origin on the second. The map is finite, hence proper, $Y$ is regular, and $f$ is an isomorphism over the regular locus $U = X \smallsetminus \{0\}$, but $f^{-1}(U)$ is not dense in $Y$: it misses the isolated point. A second non-example is the map $\mathbb A^1 \to \mathbb A^1$, $t \mapsto t^2$, in any characteristic: it is finite and $\mathbb A^1$ is regular, but it is an isomorphism over no nonempty open set, since it has degree $2$.

**Corollary 8.1.6 (resolution by one blowup).** Assume $\mathrm{OB}_n(k)$. Let $X$ be a reduced separated scheme of finite type over $k$ with $\dim X \le n$. Then $\operatorname{Sing} X$ is closed and nowhere dense in $X$, and there is a coherent ideal $J$ with $V(J) = \operatorname{Sing} X$ such that $\sigma \colon \operatorname{Bl}_J X \to X$ is a resolution of $X$ that is an isomorphism over $X \smallsetminus \operatorname{Sing} X$, and $\sigma^{-1}(\operatorname{Sing} X)$ is an snc divisor.

Node: SG0V100806 · Lean: `Singularity.OneBlowupInDim.exists_resolution`

*Proof.* The regular locus of $X$ is open [EGA4, Scholie 7.8.3], so $\operatorname{Sing} X$ is closed. The local ring of $X$ at a generic point is a reduced Artinian local ring, that is, a field, so every generic point is regular. An open set that contains every generic point is dense, so $\operatorname{Sing} X$ is nowhere dense, and $(X, \operatorname{Sing} X)$ is a pair. Let $J$ be a strong resolution of it. Then $V(J) \subseteq \operatorname{Sing} X$ by (a) and $\operatorname{Sing} X \subseteq V(J)$ by Proposition 8.1.4(3). The map $\sigma$ is proper by Proposition 8.1.4(1), $W$ is regular, and Proposition 8.1.4 with $U = X \smallsetminus \operatorname{Sing} X$ gives the conditions of Definition 8.1.5. $\square$

Resolution of a pair also makes any ideal cosupported in $B$ monomial. The proof first makes the ideal invertible by blowing it up, resolves the result, and then uses Proposition 6.1.7 to see the two steps as one blowup.

**Corollary 8.1.7 (monomial principalization).** Assume $\mathrm{OB}_n(k)$. Let $(X, B)$ be a pair over $k$ with $\dim X \le n$, and let $I \subseteq \mathcal O_X$ be a coherent ideal with $V(I) \subseteq B$. Then there is a strong resolution $J'$ of $(X, B)$ such that, with $\sigma \colon W = \operatorname{Bl}_{J'} X \to X$, the ideal $I\mathcal O_W$ is invertible and is generated at every point $w \in W$ by a monomial in local equations of the components of $\sigma^{-1}(B)$ through $w$.

Node: SG0V100807 · Lean: `Singularity.OneBlowupInDim.exists_monomialPrincipalization`

Lean: `Singularity.OneBlowupInDim.exists_monomialPrincipalization`, from $\mathrm{OB}_n(k)$, `Singularity.OneBlowupInDim`, with no other hypotheses. It follows the proof below, with a blowup of a variety again a variety, `Singularity.IsBlowup.isVariety`, of no larger dimension, `Singularity.IsBlowup.topologicalKrullDim_le`.

*Proof.* Idea of the proof: blow up $I$, apply $\mathrm{OB}_n(k)$ to the result with the preimage of $B$, and read off the monomial form from Lemma 8.1.2(2). We give the steps.

Step 1. Let $\rho \colon X_1 = \operatorname{Bl}_I X \to X$. Since $V(I) \subseteq B$ is nowhere dense, $X_1$ is reduced (Proposition 6.1.4), and it is separated and of finite type because $\rho$ is projective over every affine open subset of $X$ (Proposition 6.1.4(1)), hence proper. As in the proof of Proposition 8.1.4(2), the open set $U_1 = X_1 \smallsetminus V(I\mathcal O_{X_1})$ is dense and $\rho$ maps it isomorphically onto $X \smallsetminus V(I)$. Every irreducible component of $X_1$ therefore meets $U_1$, and its function field is that of a component of $X$, so $\dim X_1 \le \dim X \le n$ (for integral schemes of finite type, the dimension is the transcendence degree of the function field).

Step 2. Put $B_1 = \rho^{-1}(B)$. It contains $\operatorname{Sing} X_1$, because $X_1 \smallsetminus B_1$ is isomorphic to $X \smallsetminus B$, which is regular. It is nowhere dense: $B_1 \subseteq V(I\mathcal O_{X_1}) \cup \overline{B_1 \cap U_1}$, the first set is a Cartier divisor defined by a nonzerodivisor and so contains no generic point, and if the second contained a nonempty open set $V$, then $V \cap U_1$ would be a nonempty open subset of $B_1 \cap U_1$, which is impossible because $B_1 \cap U_1$ corresponds to $B \smallsetminus V(I)$, nowhere dense in $X \smallsetminus V(I)$. So $(X_1, B_1)$ is a pair.

Step 3. By $\mathrm{OB}_n(k)$ there is a strong resolution $J_1$ of $(X_1, B_1)$. Let $\sigma_1 \colon W = \operatorname{Bl}_{J_1} X_1 \to X_1$. Then $W$ is regular and $\sigma_1^{-1}(B_1)$ is an snc divisor.

Step 4. The ideal $I\mathcal O_{X_1}$ is invertible, generated near each point by one element $h$, so $I\mathcal O_W$ is generated near each point $w$ by the image of $h$. The local ring $\mathcal O_{W,w}$ is a domain. If the image of $h$ were zero there, the generic point of the component of $W$ through $w$ would lie in $V(I\mathcal O_W) \subseteq \sigma_1^{-1}(B_1)$, which is impossible by Proposition 8.1.4(2) applied to $(X_1, B_1)$. So $I\mathcal O_W$ is invertible, and $V(I\mathcal O_W) \subseteq \sigma_1^{-1}(B_1)$. Lemma 8.1.2(2), applied to the snc divisor $\sigma_1^{-1}(B_1)$, gives the monomial form at every point.

Step 5. By Proposition 6.1.7 there is a coherent ideal $J'$ on $X$ with $W \cong \operatorname{Bl}_{J'} X$ over $X$ and $V(J') \subseteq V(I) \cup \rho(V(J_1)) \subseteq B \cup \rho(B_1) = B$. Under this isomorphism $\sigma = \rho \circ \sigma_1$, so $\sigma^{-1}(B) = \sigma_1^{-1}(B_1)$ is an snc divisor, and $J'$ is a strong resolution of $(X, B)$ with the required property. $\square$

**Remark 8.1.8 (log resolution).** Let $X$ be a reduced separated scheme of finite type with $\dim X \le n$, and $E \subseteq X$ a closed nowhere dense subset. If $\mathrm{OB}_n(k)$ holds, a strong resolution $J$ of the pair $(X, \operatorname{Sing} X \cup E)$ gives a blowup $\sigma \colon W \to X$ with $W$ regular, an isomorphism over $X \smallsetminus (\operatorname{Sing} X \cup E)$, such that $\sigma^{-1}(V(J)) \cup \sigma^{-1}(E)$ is an snc divisor. Indeed $\operatorname{Sing} X \subseteq V(J)$ by Proposition 8.1.4(3), so this set is $\sigma^{-1}(\operatorname{Sing} X \cup E)$. This is a log resolution of $(X, E)$ in the usual sense, obtained by one blowup.

**Remark 8.1.9 (embedded resolution is not claimed).** Let $X$ be a closed subscheme of a regular scheme $M$ of finite type. Embedded resolution asks for a modification of $M$, an isomorphism off the singular locus of $X$, after which $M$ is regular and the strict transform of $X$ is regular and has simple normal crossings with the exceptional divisor. The one blowup form does not give this by a short argument. Applying $\mathrm{OB}_n(k)$ to the pair $(M, X)$ fails when $X$ has codimension at least $2$ in $M$: condition (c) makes $\sigma^{-1}(X)$ a divisor, while over $M \smallsetminus V(J)$ it is isomorphic to $X \smallsetminus V(J)$, of codimension at least $2$; so $X \subseteq V(J)$ and the strict transform of $X$ is empty. When $X$ is a divisor, Definition 8.1.3 still allows $V(J)$ to contain components of $X$, whose strict transforms then disappear. Applying $\mathrm{OB}_n(k)$ to $X$ itself resolves $X$, but a blowup of $X$ is the strict transform of $X$ in a blowup of $M$ that need not be regular. The book does not claim embedded resolution. Section 22.2 returns to the question.

The proof of the one blowup theorem works on normal integral schemes with an invertible boundary ideal. The next proposition says that this suffices. Its proof uses the normalization and the conductor, and is given in Section 12.2, where the conductor is studied. We state it here because it fixes what Chapters 9 to 12 must prove.

**Proposition 8.1.10 (descent from the normalization).** Let $k$ be an F-finite field and $n \ge 0$. Assume that every pair $(Y, C)$ over $k$ with $Y$ normal and integral and $\dim Y \le n$ has a strong resolution. Then $\mathrm{OB}_n(k)$ holds.

Node: SG0V100808 · Lean: `Singularity.NormalOneBlowupInDim.oneBlowupInDim`

Lean: over any field, with the hypothesis `Singularity.NormalOneBlowupInDim`. Steps 1 to 3 on a component of the normalization are `Singularity.NormalOneBlowupInDim.exists_isBlowup_of_isIntegral`, glued by `Singularity.exists_isBlowup_sigma`, and Step 4 is `Singularity.OneBlowup.strongResolution_of_resolution_X1`.

*Outline of the proof.* The complete proof is Proposition 12.2.6 with the argument after it. Let $(X, B)$ be a pair with $\dim X \le n$. Proposition 8.2.2 gives the normalization $\nu \colon \tilde X \to X$, the ideal $\pi = \mathcal I_B\mathcal O_{\tilde X}$, and the normalized blowup $X_1 = \operatorname{Bl}^\nu_\pi \tilde X$, whose connected components $Y$ are normal and integral, with $\pi\mathcal O_Y$ invertible and $Y \smallsetminus V(\pi\mathcal O_Y)$ regular. A strong resolution of each pair $(Y, V(\pi\mathcal O_Y))$ gives a regular $W$ over $X_1$ in which the preimage of $B$ is an snc divisor. The map $X_1 \to \tilde X$ is an honest blowup (Proposition 6.2.9), so $W \to \tilde X$ is one blowup $\operatorname{Bl}_K \tilde X$ by Proposition 6.1.7, with $V(K) \subseteq \nu^{-1}(B)$. The conductor $\mathfrak c$ of $\nu$ is an ideal of both $\mathcal O_X$ and $\nu_*\mathcal O_{\tilde X}$, cosupported in the non-normal locus, which lies in $B$; hence $\pi^s \subseteq \mathfrak c\mathcal O_{\tilde X}$ for some $s$. Replace $K$ by $K\pi^s$. Since $\pi\mathcal O_W$ is invertible, Proposition 6.1.6 shows that this does not change the blowup, and now $K\pi^s \subseteq \mathfrak c$ is also an ideal $\mathfrak a$ of $\mathcal O_X$, with $\mathfrak a^m = (K\pi^s)^m$ for all $m \ge 1$, so that $\operatorname{Bl}_{\mathfrak a} X = W$. This is the reason for passing through $X_1$: on $\tilde X$ the ideal $\pi$ need not be invertible, and multiplying the centre by $\pi^s$ would change the blowup.

The rest of the section computes two examples: the cusp, where one blowup is the whole story, and two point blowups of the plane, which show what the one blowup form forgets.

**Example 8.1.11 (E1: the cusp is resolved by blowing up its singular point).** Let $X = \operatorname{Spec} A$ with $A = k[x,y]/(y^2 - x^3)$, and $J = \mathfrak m = (x, y)$. The map $x \mapsto t^2$, $y \mapsto t^3$ identifies $A$ with $k[t^2, t^3] \subseteq k[t]$. The blowup is covered by two charts. In the chart $A[\mathfrak m/x]$ we adjoin $y/x = t$, and get $k[t^2, t^3, t] = k[t]$; there $\mathfrak m\mathcal O = (t^2)$, so the preimage of the origin is the point $t = 0$, with its reduced structure. In the chart $A[\mathfrak m/y]$ we adjoin $x/y = t^{-1}$, and get $k[t^2, t^3, t^{-1}] = k[t, t^{-1}]$, since $t = t^2 \cdot t^{-1}$; there $y = t^3$ is a unit, so this chart does not meet the preimage of the origin and lies in the first. Hence $\operatorname{Bl}_{\mathfrak m} X \cong \mathbb A^1$, the normalization of $X$, in every characteristic. The preimage of $B = \{0\}$ is one reduced point of the regular curve $\mathbb A^1$, an snc divisor, so $\mathfrak m$ is a strong resolution of $(X, \{0\})$. The exceptional divisor $V(\mathfrak m\mathcal O)$, with its scheme structure, is the double point $t^2 = 0$; Definition 8.1.3 asks only that the reduced preimage is snc.

**Example 8.1.12 (what one blowup forgets).** Let $X = \mathbb A^2_k$ and $X_1 = \operatorname{Bl}_{(x,y)} X$ with the charts $U_1 = \operatorname{Spec} k[x, y_1]$, $y = xy_1$, and $U_2 = \operatorname{Spec} k[x_1, y]$, $x = x_1 y$. Let $q$ be the origin of $U_1$: the point of the exceptional curve on the strict transform $V(y_1)$ of the line $\{y = 0\}$; it does not lie on $U_2$. Let $X_2 = \operatorname{Bl}_q X_1$. Example 6.1.10 shows that $X_2 \cong \operatorname{Bl}_K X$ with $K = (x^3, xy, y^2)$. We check this directly. The blowup of $K$ has the three charts
$$
A[K/x^3] = k[x, y/x^2], \qquad A[K/xy] = k[x^2/y,\ y/x], \qquad A[K/y^2] = k[x/y,\ y],
$$
where $A = k[x,y]$. For the first, $y = x^2 \cdot (y/x^2)$ and $y^2/x^3 = x\,(y/x^2)^2$; for the second, $x = (x^2/y)(y/x)$ and $y = (x^2/y)(y/x)^2$; for the third, $x = (x/y)\,y$ and $x^3/y^2 = (x/y)^3 y$. The blowup of $q = (x, y_1)$ in $U_1$ has the charts $k[x, y_1/x] = k[x, y/x^2]$ and $k[x/y_1, y_1] = k[x^2/y, y/x]$, and $X_2$ is covered by these two together with $U_2 = \operatorname{Spec} k[x/y, y]$. So the two schemes are covered by affine open sets with the same coordinate rings inside $k(x, y)$. In a separated integral scheme the intersection of two affine open sets $\operatorname{Spec} R$ and $\operatorname{Spec} R'$ is affine with coordinate ring $RR'$, the subring generated by both, so the two schemes are glued in the same way and the identity of $k(x,y)$ gives the isomorphism.

In the language of Section 6.4 the three charts are the cones of the fan with rays $(1,0)$, $(1,1)$, $(1,2)$, $(0,1)$; consecutive rays have determinant $1$, so the fan is regular. In the middle chart, with $s = x^2/y$ and $y_1 = y/x$, we have $x = s y_1$ and $y = s y_1^2$; the curve $s = 0$ is the divisor of the ray $(1,1)$, the strict transform of the first exceptional curve, and $y_1 = 0$ is the divisor of the ray $(1,2)$, the second exceptional curve. They meet transversally at the origin of the chart.

The ideal $K$ is not radical and is not a power of $(x,y)$, although $V(K)$ is the origin. Its blowup remembers the regular scheme $X_2$ and nothing else: neither the order in which the two exceptional curves were made, nor the fact that each step had a regular centre. The ideal is not unique either, since $\operatorname{Bl}_{KL} X = \operatorname{Bl}_K X$ for every invertible ideal $L$ (Proposition 6.1.6), and $\operatorname{Bl}_{\overline{K^m}} X = \operatorname{Bl}_K X$ for large $m$ because $X_2$ is normal (Proposition 6.2.9). This loss of structure is the price of the one blowup form; Section 8.6 comments on it.
