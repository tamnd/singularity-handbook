---
title: A repair at the germs of item 9
nodes: [SG000000BV, SG000000C9, SG000000CC, SG0000001J]
sources: [Har, Mat, Stacks, KKMS, EGA2, EGA4]
status: drafted
drafted_by: writer
reviewed_by: []
---
## A repair at the germs of item 9

Example 12.26.48 is the test triple of Lemma 12.26.31 with $V_0$ replaced by the normalized blowup $V_0^{\rm w}$ of the ideal $\mathfrak{a} = (e^3, g^2)$. Remark 12.26.50 makes a choice in Step 2 that resolves $V_2$ along the two singular surfaces over $S^\circ \setminus \{q, q'\}$. After this choice only two points are left: the points $q$ and $q'$, where the surface $S$ has a cone point. Item 9 of Problem 12.26.52 asks for the model $Y'$ of Lemma 12.26.43 over these two points. Example 12.36.21 recast it as the local problem $\mathrm{RelPrinc}_{4, \rm closed}$ (Definition 12.32.20) at the germs over $q$ and $q'$, and Remark 12.36.23 left it open. This section solves it. The solution is explicit: three blowups at centers that we can write down, and then one normalized blowup of a product of three ideals.

The difficulty is that the germ is not toric. Remark 12.26.50 shows that the pair $(U_1, S)$ is not toric at $q$, even formally, because $S$ has an $A_1$ point there. So the toric resolution that works over $S^\circ \setminus \{q, q'\}$ does not extend over $q$ by itself. The idea of the construction is to make the pair toroidal first. The blowup of $S$ gives the cone over a smooth quadric 3-fold, the blowup of its vertex $z$ gives a regular scheme, and one more point blowup at a point $v$ over $q$ makes all the relevant ideals monomial along a simple normal crossings divisor. After that, the rest is a computation with fans. One must choose the last ideal with care. The obvious choices leave a cone that is not simplicial, and a repair must also map to the given model $Y$, which forces a second ideal $M$ to become invertible (Remark 12.39.27).

The main results are these.

1. Theorem 12.39.7. At $q$, the input $f \colon Y \to X_s$ given by $V_2$ has an explicit repair $W \to Y$, in every characteristic and over every field. The model $W$ also repairs the input given by the Step 3 ideal $\mathcal{K}$.
2. Theorem 12.39.23. The same holds at $q'$.
3. Theorem 12.39.24. There is a regular quasi-projective $Y'$ with a projective birational morphism $Y' \to U_1$ that is isomorphic to $A \to U_1$ over $U_1 \setminus \{q, q'\}$.
4. Corollary 12.39.25. Item 9 of Problem 12.26.52 is settled. Under K1, Lemma 12.26.43 or Theorem 12.23.6 gives K2 in the wide sense for the triple $(V_0^{\rm w}, V_1)$ with the choice of Remark 12.26.50.
5. Proposition 12.39.28. The repair is in blowup form if $Y$ is $\mathbb{Q}$-factorial along the closed fibre. We do not know whether this holds (Problem 12.39.30). Section 12.44 proves the blowup form without this hypothesis (Theorem 12.44.10).

The proofs are by hand. Every identity between ideals in this section is a polynomial identity with integer coefficients, so it holds in every characteristic, and the fans are finite computations that we give in full. The results were also checked by computer, as Remark 12.39.29 records. The results come from a research note of this project and from a referee report on it, with verdict "safe with fixes". The fixes are listed in the Status at the end.

For Target T8 nothing new follows. Remark 12.26.50 already handles this triple through $V_1' = \mathrm{Bl}_P V_1$. The point of this section is different. It is the first input of $\mathrm{RelPrinc}_{4, \rm closed}$ from Section 12.26 at which the model $Y$ is not toric, and it is repaired by hand.

### Conventions

We keep the notation of Section 12.26 and of Example 12.26.48. Let $k$ be a field of any characteristic $p \ge 0$, also $p = 2$. In $\mathbb{P}^5$ with coordinates $[x_0 : a : b : c : d : e]$ we have $V_1 = \{a d - b c + e^2 = 0\}$, $P = [1:0:0:0:0:0]$, $g = x_0 (b + c) + c^2$, $S = V_1 \cap \{e = 0\} \cap \{g = 0\}$, $S^\circ = S \setminus \{P\}$, $q = [0:1:0:0:0:0]$ and $q' = [0:0:0:0:1:0]$. Put $U_1 = V_1 \setminus \{P\}$.

The chart at $q$. In the chart $a = 1$ the equation of $V_1$ is $d = b c - e^2$, so $X = V_1 \cap D_+(a)$ is $\mathbb{A}^4$ with coordinates $(x_0, b, c, e)$, and $P \notin X$. Put $x = x_0$ and $y = b + c$. Then $(x, y, c, e)$ are coordinates on $X$, the point $q$ is the origin, and
$$g = x y + c^2, \qquad S \cap X = V(e, g).$$
Let $I = \mathfrak{a} \mathcal{O}_X = (e^3, g^2)$, $A = \mathcal{O}_{X, q} = k[x, y, c, e]_{(x, y, c, e)}$, $\mathfrak{m} = (x, y, c, e)$, $X_s = \operatorname{Spec} A$ and $X_s^* = X_s \setminus \{q\}$. The non-invertible locus of $I$ is $Z = S \cap X$, and $q \in Z$. So $(X, I, q)$ is as in Definition 12.32.20.

The map to the plane. Let $\varphi = (e, g) \colon X \to \mathbb{A}^2 = \operatorname{Spec} k[u, v]$, with $\varphi^* u = e$ and $\varphi^* v = g$. Let $U_\varphi \subseteq X_s$ be the open set where $\varphi$ is smooth. Since $d g = y\, dx + x\, dy + 2 c\, dc$, the complement of $U_\varphi$ is $\{x = y = c = 0\}$ if $p \ne 2$ and $\{x = y = 0\}$ if $p = 2$. On $S$ the equations $x = y = 0$ force $c^2 = 0$, so $S \setminus \{q\} \subseteq U_\varphi$ in every characteristic, and $q \notin U_\varphi$.

Normalized blowups. For an integral normal Noetherian scheme $T$ and a nonzero coherent ideal $\mathfrak{b}$ we write $\mathrm{NBl}_{\mathfrak{b}} T$ for the normalization of $\mathrm{Bl}_{\mathfrak{b}} T$. All blowups and normalized blowups in this section are of finite type over excellent schemes, so the normalizations are finite.

The model $V_2$ and the input. Let $\Sigma$ be the reduced singular locus of $V_0^{\rm w}$ and take the choice $J' = I_\Sigma$ of Remark 12.26.50. Since $V_0^{\rm w}$ dominates $V_1$, we have $\Gamma = V_0^{\rm w}$, and we may take $I = \mathcal{O}$ in Step 1, as in the proof of Proposition 12.26.32, part 1. Lemma 12.23.1, which holds in the wide sense (Definition 12.23.2), then gives
$$V_2 = \mathrm{NBl}_{I_\Sigma} V_0^{\rm w}.$$
We write $\alpha \colon V_2 \to V_1$, $A = \alpha^{-1}(U_1)$ and $Y = V_2 \times_{V_1} X_s$, with $f \colon Y \to X_s$. This is the germ of Example 12.36.21 at $q$.

### The germ of $V_2$ at $q$

**Lemma 12.39.1 (normalized blowups of products).** Let $T$ be an integral normal Noetherian scheme, and let $\mathfrak{b}_1, \mathfrak{b}_2$ be nonzero coherent ideals on $T$.

1. Let $N$ be an integral normal scheme with a proper birational morphism $N \to T$. Then $N \to T$ factors through $\mathrm{NBl}_{\mathfrak{b}_1} T$ if and only if $\mathfrak{b}_1 \mathcal{O}_N$ is invertible, and then the factorization is unique.
2. $\mathrm{NBl}_{\mathfrak{b}_1 \mathfrak{b}_2} T = \mathrm{NBl}_{\mathfrak{b}_2 \mathcal{O}_{T_1}} T_1$ with $T_1 = \mathrm{NBl}_{\mathfrak{b}_1} T$, and also $\mathrm{NBl}_{\mathfrak{b}_2 \mathcal{O}} (\mathrm{Bl}_{\mathfrak{b}_1} T) = \mathrm{NBl}_{\mathfrak{b}_1 \mathfrak{b}_2} T$, over $T$.

Lean: none.

Status: proved here.

*Proof.* (1) If $\mathfrak{b}_1 \mathcal{O}_N$ is invertible, the universal property of the blowup [Har, Chapter II, Proposition 7.14] gives $N \to \mathrm{Bl}_{\mathfrak{b}_1} T$. This morphism is dominant, since both schemes are birational over $T$, and $N$ is normal, so it factors through the normalization [Har, Chapter II, Exercise 3.8]. The converse is clear, because $\mathfrak{b}_1$ becomes invertible on $\mathrm{Bl}_{\mathfrak{b}_1} T$. The factorization is unique, because $T$ is separated and $N$ is reduced, and two factorizations agree on a dense open set.

(2) In a local domain a product of two nonzero ideals is invertible only if both factors are invertible (proof of Lemma 12.23.1, part 1). So for every integral normal $N$, proper and birational over $T$, the ideal $\mathfrak{b}_1 \mathfrak{b}_2 \mathcal{O}_N$ is invertible if and only if $\mathfrak{b}_1 \mathcal{O}_N$ and $\mathfrak{b}_2 \mathcal{O}_N$ are both invertible. By part 1, applied twice, both sides of the first equation are characterized by this condition among such $N$, and both are integral, normal, proper and birational over $T$. By uniqueness the two factorizations are inverse to each other. The second equation is the same argument. $\square$

We use two toric charts of the surface $X_t = \mathrm{NBl}_{(u^3, v^2)} \mathbb{A}^2$ of Example 12.26.48, part 2. Its fan has the rays $(1, 0)$, $(2, 3)$ and $(0, 1)$ in the coordinates $(\mathrm{ord}\, u, \mathrm{ord}\, v)$.

- The cone $\sigma_1 = \mathrm{cone}((1, 0), (2, 3))$. The Hilbert basis of $\sigma_1^\vee$ is $(0, 1)$, $(1, 0)$, $(2, -1)$, $(3, -2)$, that is $v$, $u$, $\omega = u^2 / v$ and $\theta = u^3 / v^2$. The chart ring is $k[\theta, \omega, u, v]$ modulo the $2 \times 2$ minors of the matrix with rows $(\theta, \omega, u)$ and $(\omega, u, v)$, that is $\theta u = \omega^2$, $\theta v = \omega u$ and $\omega v = u^2$. Its singular point $p_1 = \{\theta = \omega = u = v = 0\}$ is of type $\frac{1}{3}(1, 1)$.
- The cone $\sigma_2 = \mathrm{cone}((2, 3), (0, 1))$. The Hilbert basis of $\sigma_2^\vee$ is $(1, 0)$, $(-1, 1)$, $(-3, 2)$, that is $u$, $\eta = v / u$ and $\zeta = v^2 / u^3$. The chart ring is $k[u, \eta, \zeta] / (u \zeta - \eta^2)$, with $v = u \eta$. Its singular point $p_2 = \{u = \eta = \zeta = 0\}$ is an $A_1$ point.

**Lemma 12.39.2 (the germ of $V_0^{\rm w}$).** Over every field $k$,
$$V_0^{\rm w} \times_{V_1} X_s \cong X_s \times_{\mathbb{A}^2} X_t \cong \mathrm{NBl}_I X_s.$$
Its two charts are
$$A[\theta, \omega] / (\theta e - \omega^2, \ \theta g - \omega e, \ \omega g - e^2) \quad \text{over } \sigma_1, \qquad A[\eta, \zeta] / (e \zeta - \eta^2, \ g - e \eta) \quad \text{over } \sigma_2.$$

Lean: none.

Status: proved here.

*Proof.* The point $q$ lies in $U_1$, where $V_1' = V_1$. Normalization and blowup commute with the flat base change $X_s \to V_1$ [Stacks, Tag 0805 and Tag 03GV], so $V_0^{\rm w} \times_{V_1} X_s = \mathrm{NBl}_I X_s$. Since $e, g$ is a regular sequence in the regular local ring $A$, the map $\varphi$ is flat near $q$ [Mat, Theorem 23.1]. So $\mathrm{Bl}_I X_s = X_s \times_{\mathbb{A}^2} \mathrm{Bl}_{(u^3, v^2)} \mathbb{A}^2$, and $N_0 = X_s \times_{\mathbb{A}^2} X_t$ is finite and birational over it. It is enough to show that $N_0$ is normal and integral.

Normal. The morphism $N_0 \to X_t$ is flat, as a base change of $\varphi$. Its fibre over a point $t$ of $X_t$ with image $a \in \mathbb{A}^2$ is $\varphi^{-1}(a) \times_{\kappa(a)} \kappa(t)$. Here $\varphi^{-1}(a)$ is a localization of the $\kappa(a)$-surface $\{e = \lambda, \ x y + c^2 = \mu\}$, where $\lambda, \mu$ are the images of $u, v$. Over an algebraic closure the surface $x y + c^2 = \mu$ has at most one singular point: the origin if $p \ne 2$ and $\mu = 0$, none if $p \ne 2$ and $\mu \ne 0$, and the point $x = y = 0$, $c^2 = \mu$ if $p = 2$. A hypersurface is $S_2$, and a surface with finitely many singular points is $R_1$, so it is normal by Serre's criterion [Mat, Theorem 23.8]. So the fibres of $N_0 \to X_t$ are geometrically normal, $X_t$ is normal, and $N_0$ is normal [Mat, Corollary to Theorem 23.9].

Integral. Every generic point of $N_0$ maps to the generic point of $X_t$, because $N_0 \to X_t$ is flat. The fibre over the generic point of $X_t$ is a localization of the generic fibre of $\varphi$, which is a localization of the domain $A$. So $N_0$ has one generic point, and a normal Noetherian scheme with one generic point is integral.

The chart rings are $A$ tensored over $k[u, v]$ with the chart rings of $\sigma_1$ and $\sigma_2$. $\square$

**Lemma 12.39.3 (the singular locus and its ideal).** Over every field $k$, near the fibre over $q$, the reduced singular locus of $\mathrm{NBl}_I X_s$ is $\Sigma = (S \times \{p_1\}) \cup (S \times \{p_2\}) \cup C_q$, where $C_q \cong \mathbb{P}^1$ is the fibre over $q$. Its ideal is
$$I_\Sigma = (\omega, e, g, \theta x, \theta y, \theta c) = P_1 \cap P_2, \qquad P_1 = (\theta, \omega, e, g), \quad P_2 = (x, y, c, e, \omega),$$
over $\sigma_1$, and
$$I_\Sigma = (e, \eta, \zeta x, \zeta y, \zeta c) = Q_1 \cap Q_2, \qquad Q_1 = (e, \eta, \zeta), \quad Q_2 = (x, y, c, e, \eta),$$
over $\sigma_2$.

Lean: none.

Status: proved here.

*Proof.* Over $X_s \setminus S$ the scheme $N_0 = X_s \times_{\mathbb{A}^2} X_t$ is $X_s$, which is regular. Over $S \setminus \{q\} \subseteq U_\varphi$ the morphism $N_0 \to X_t$ is smooth, so a point is regular if and only if its image in $X_t$ is regular [Mat, Theorem 23.7]. The singular points of $X_t$ are $p_1$ and $p_2$, since the cones $\sigma_1$ and $\sigma_2$ are not regular. This gives $S \times \{p_1\}$ and $S \times \{p_2\}$ away from $q$.

Over $q$, take a point of $C_q$ in the $\sigma_1$ chart with $\theta \ne 0$. There $e = \omega^2 / \theta$ and $g = \omega e / \theta = \omega^3 / \theta^2$. So near the point $N_0$ is the hypersurface $x y + c^2 - \omega^3 \theta^{-2} = 0$ in a localization of the regular 5-dimensional ring $k[x, y, c, \theta^{\pm 1}, \omega]$, and the equation lies in the square of the maximal ideal, because $x, y, c, \omega$ vanish at the point. So the point is singular. The same holds in the $\sigma_2$ chart with $e = \eta^2 / \zeta$ and $g = \eta^3 / \zeta$. The two remaining points of $C_q$ are limits of these, and the singular locus is closed. So $\Sigma$ is as stated, with $V(P_1) = S \times \{p_1\}$, $V(P_2) = C_q \cap \sigma_1$, and similarly over $\sigma_2$.

Let $R$ be the $\sigma_1$ chart ring. The three relations lie in $P_1$, so $R / P_1 = A / (e, g) = \mathcal{O}_S$, which is a domain, since $S$ is integral (Lemma 12.26.31, part 2). Also $R / P_2 = k[\theta]$. So $P_1$ and $P_2$ are prime. The ideal $(\omega, e, g, \theta x, \theta y, \theta c)$ lies in $P_1 \cap P_2$. Conversely, modulo $(\omega, e, g)$ the relations vanish, so $R / (\omega, e, g) = \mathcal{O}_S[\theta]$, in which $P_1$ becomes $(\theta)$ and $P_2$ becomes $\mathfrak{m} \mathcal{O}_S[\theta]$. An element of $(\theta) \cap \mathfrak{m} \mathcal{O}_S[\theta]$ is $\theta h$ with all coefficients of $h$ in $\mathfrak{m} \mathcal{O}_S$, and $\mathfrak{m} \mathcal{O}_S = (x, y, c)$. So the intersection is $(\theta x, \theta y, \theta c)$, and $P_1 \cap P_2 = (\omega, e, g, \theta x, \theta y, \theta c)$. The $\sigma_2$ chart is the same, with $R / (e, \eta) = \mathcal{O}_S[\zeta]$. $\square$

Put
$$M = (e^7, \ e^5 g, \ e^3 g^2 x, \ e^3 g^2 y, \ e^3 g^2 c, \ e^2 g^3, \ e g^4, \ g^5) \subseteq A.$$

**Lemma 12.39.4 (the comparison ideal).** On $\mathrm{NBl}_I X_s$ we have $I \mathcal{O} = (g^2)$ over $\sigma_1$ and $I \mathcal{O} = (e^3)$ over $\sigma_2$, and
$$I_\Sigma \cdot I^2 \mathcal{O} = M \mathcal{O}, \qquad \text{namely} \quad M \mathcal{O} = g^4 I_\Sigma \text{ over } \sigma_1, \quad M \mathcal{O} = e^6 I_\Sigma \text{ over } \sigma_2.$$

Lean: none.

Status: proved here.

*Proof.* Over $\sigma_1$. From $\theta g = \omega e$ and $\omega g = e^2$ we get $\theta g^2 = \omega e g = e^3$, so $I \mathcal{O} = (\theta g^2, g^2) = (g^2)$. Next $g^4 \omega = e^2 g^3$ and $g^4 \theta = e^3 g^2$, so
$$g^4 I_\Sigma = (e^2 g^3, \ e g^4, \ g^5, \ e^3 g^2 x, \ e^3 g^2 y, \ e^3 g^2 c).$$
The two other generators of $M$ lie in it: $e^5 g = g^4 \theta \omega$ and $e^7 = g^4 \theta^2 e$, with $\theta \omega$ and $\theta^2 e$ in $I_\Sigma$. So $M \mathcal{O} = g^4 I_\Sigma = I^2 I_\Sigma \mathcal{O}$.

Over $\sigma_2$. Here $g = e \eta$ and $g^2 = e^2 \eta^2 = e^3 \zeta$, so $I \mathcal{O} = (e^3)$. Next $e^6 \eta = e^5 g$ and $e^6 \zeta = e^3 g^2$, so
$$e^6 I_\Sigma = (e^7, \ e^5 g, \ e^3 g^2 x, \ e^3 g^2 y, \ e^3 g^2 c),$$
and the other generators lie in it: $e^2 g^3 = e^5 \eta^3 = e^6 \eta \zeta$, $e g^4 = e^5 \eta^4 = e^7 \zeta^2$ and $g^5 = e^5 \eta^5 = e^7 \eta \zeta^2$. So $M \mathcal{O} = e^6 I_\Sigma = I^2 I_\Sigma \mathcal{O}$. $\square$

**Corollary 12.39.5 (the model $Y$).** $Y = \mathrm{NBl}_{I M} X_s$. An integral normal scheme $N$ with a proper birational morphism $N \to X_s$ factors through $Y$ if and only if $I \mathcal{O}_N$ and $M \mathcal{O}_N$ are invertible, and then uniquely.

Lean: none.

Status: proved here.

*Proof.* By the Conventions and Lemma 12.39.2, $Y = \mathrm{NBl}_{I_\Sigma} (\mathrm{NBl}_I X_s)$, since normalization and blowup commute with localization. If $N$ factors through $Y$, then $I \mathcal{O}_N$ and $I_\Sigma \mathcal{O}_N$ are invertible, so $M \mathcal{O}_N = (I_\Sigma \mathcal{O}_N)(I \mathcal{O}_N)^2$ is invertible (Lemma 12.39.4). Conversely, if $I \mathcal{O}_N$ and $M \mathcal{O}_N$ are invertible, then $N$ factors through $\mathrm{NBl}_I X_s$ (Lemma 12.39.1, part 1), and $(I_\Sigma \mathcal{O}_N)(I \mathcal{O}_N)^2 = M \mathcal{O}_N$ is invertible, so $I_\Sigma \mathcal{O}_N$ is invertible, and $N$ factors through $Y$. The scheme $\mathrm{NBl}_{IM} X_s$ has the same universal property, by Lemma 12.39.1, so the two agree. $\square$

### The construction and the main theorem

**Definition 12.39.6 (the repair at $q$).** On $X_s$ define the ideals
$$\mathfrak{b}_1 = (e^2, g), \qquad \mathfrak{b}_2 = I = (e^3, g^2), \qquad \mathfrak{b}_3 = (e^4, \ e^2 g\, \mathfrak{m}, \ g^3) = (e^4, \ e^2 g x, \ e^2 g y, \ e^2 g c, \ e^3 g, \ g^3),$$
and $J = \mathfrak{b}_1 \mathfrak{b}_2 \mathfrak{b}_3$. Let

- $W_0 = \mathrm{Bl}_S X_s$, and let $z$ be its point over $q$ described in Lemma 12.39.8 (the vertex of a quadric cone);
- $W_1'' = \mathrm{Bl}_z W_0$;
- $v$ the point of $W_1''$ over $q$ described before Lemma 12.39.10, and $W_1 = \mathrm{Bl}_v W_1''$;
- $W = \mathrm{NBl}_{J \mathcal{O}_{W_1}} W_1$, with structure morphism $\lambda \colon W \to X_s$.

Lean: none.

Status: definition.

The point $z$ is the point $z$ of Lemma 12.26.31, part 4: near $q$ the model $V_0$ of the original triple is $\mathrm{Bl}_S V_1$, and its singular point over $q$ is the vertex of the cone $x y + c^2 - e T = 0$. The three ideals have different roles. The ideal $\mathfrak{b}_2 = I$ must become invertible. The product $\mathfrak{b}_1 \mathfrak{b}_2 \mathfrak{b}_3$ is chosen so that its local fans are regular and make the comparison ideal $M$ principal. Remark 12.39.27 shows that no factor can be left out.

**Theorem 12.39.7 (a repair at $q$).** Let $k$ be any field, of any characteristic.

1. The morphism $f \colon Y \to X_s$ is an input of $\mathrm{RelPrinc}_{4, \rm closed}$ for $(X, I, q)$. That is, $Y$ is integral, $f$ is projective and birational, $f$ is an isomorphism over $X_s \setminus Z$ (H1), and $Y^* = f^{-1}(X_s^*)$ is regular with $I \mathcal{O}_{Y^*}$ invertible (H2).
2. $W$ is integral and regular, and $I \mathcal{O}_W$ and $M \mathcal{O}_W$ are invertible. The morphism $\lambda$ factors as $\lambda = f \circ \rho$, where $\rho \colon W \to Y$ is projective, birational and an isomorphism over $Y^*$. So $\rho$ is a repair of the input.
3. Let $\mathcal{K}$ be an ideal of Step 3 for the choice $J' = I_\Sigma$, so that $V_2 \cong \mathrm{Bl}_{\mathcal{K}} V_1$ (Proposition 12.23.3). Then $f$ is also an input for $(X, \mathcal{K}|_X, q)$, and $\rho$ is also a repair of it.

Lean: none.

Status: proved here. The proof is given after Proposition 12.39.22.

The proof has four steps. First we write $W_1$ as a union of 13 pieces, each an open subset of $\mathbb{A}^4$ or a localization of one (Lemmas 12.39.8 to 12.39.11). Second we show that on each piece every ideal in sight is a nonzero function times a monomial ideal in coordinates (Proposition 12.39.12). Third we compute the local fans and show that they are regular (Proposition 12.39.17), which gives the regularity of $W$. Fourth we compare $W$ and $Y$ over the punctured spectrum (Propositions 12.39.21 and 12.39.22).

### The charts of $W_1$

All formulas in this part are polynomial identities with integer coefficients, so they hold in every characteristic.

**Lemma 12.39.8 (the blowup of $S$).** Since $e, g$ is a regular sequence, $W_0 = \mathrm{Bl}_S X_s$ has two charts.

1. The chart $Q = D(e)$, with $T = g / e$: $Q = \operatorname{Spec} A[T] / (x y + c^2 - e T)$. Here the exceptional divisor of $\mathrm{Bl}_S$ is $V(e)$, and the strict transform of $V(g)$ is $V(T)$.
2. The chart $G = D(g)$, with $\tau = e / g$: $G = \operatorname{Spec} A[\tau] / (e - g \tau)$, a localization of $\mathbb{A}^4$ with coordinates $(x, y, c, \tau)$. Here the exceptional divisor is $V(g)$.

The singular locus of $Q$ is the point $z = \{x = y = c = e = T = 0\}$, in every characteristic. On $G$ we have $I \mathcal{O} = (g^2)$, $\mathfrak{b}_1 \mathcal{O} = (g)$, $\mathfrak{b}_3 \mathcal{O} = (g^3)$, $M \mathcal{O} = (g^5)$ and $J \mathcal{O} = (g^6)$, so all these ideals are invertible on $G$.

Lean: none.

Status: proved here.

*Proof.* The charts are those of the blowup of a complete intersection (proof of Corollary 12.26.46). The partial derivatives of $x y + c^2 - e T$ with respect to $(x, y, c, e, T)$ are $(y, x, 2c, -T, -e)$. Together with the equation they vanish only at the origin: if $p = 2$, then $x = y = e = T = 0$ and the equation gives $c^2 = 0$. On $G$ we have $e = g \tau$, so $I = (g^3 \tau^3, g^2) = (g^2)$ and $\mathfrak{b}_1 = (g^2 \tau^2, g) = (g)$. In $\mathfrak{b}_3$ every generator other than $g^3$ is a multiple of $g^3$: $e^4 = g^4 \tau^4$, $e^2 g x = g^3 \tau^2 x$, $e^3 g = g^4 \tau^3$. In $M$ every generator is a multiple of $g^5$, and $g^5 \in M$. $\square$

So $z$ is the only singular point of $W_0$. Since $T = 0$ at $z$, the point $z$ does not lie in $G$, and nor does anything over it.

**Lemma 12.39.9 (the blowup of $z$).** $\mathrm{Bl}_z Q$ is covered by five charts $R_x$, $R_y$, $R_c$, $R_e$, $R_T$, all regular. In the chart of a coordinate $s \in \{x, y, c, e, T\}$ the other four coordinates are $s$ times new coordinates with index 1.

1. $R_x$: $y = x y_1$, $c = x c_1$, $e = x e_1$, $T = x T_1$, with strict transform $y_1 + c_1^2 = e_1 T_1$. So $y_1 = e_1 T_1 - c_1^2$, and $R_x \cong \mathbb{A}^4$ with coordinates $(x, c_1, e_1, T_1)$.
2. $R_y$: the same with $x$ and $y$ exchanged, with coordinates $(y, c_1, e_1, T_1)$.
3. $R_c$: $x = c x_1$, $y = c y_1$, $e = c e_1$, $T = c T_1$, with $x_1 y_1 + 1 = e_1 T_1$. It is covered by $D(x_1)$, $D(y_1)$ and $D(e_1)$, because $x_1 = y_1 = 0$ forces $e_1 T_1 = 1$. On $D(x_1)$ the coordinates are $(c, x_1, e_1, T_1)$, with $y_1 = (e_1 T_1 - 1) / x_1$. The open set $D(y_1)$ is symmetric. On $D(e_1)$ the coordinates are $(c, x_1, y_1, e_1)$, with $T_1 = (x_1 y_1 + 1) / e_1$.
4. $R_e$: $x = e x_1$, $y = e y_1$, $c = e c_1$, $T = e T_1$, with $T_1 = x_1 y_1 + c_1^2$. So $R_e \cong \mathbb{A}^4$ with coordinates $(e, x_1, y_1, c_1)$.
5. $R_T$: $x = T x_1$, $y = T y_1$, $c = T c_1$, $e = T f$, with $f = x_1 y_1 + c_1^2$. So $R_T \cong \mathbb{A}^4$ with coordinates $(x_1, y_1, c_1, T)$, and $g = e T = T^2 f$.

Lean: none.

Status: proved here. This is Proposition 12.26.34 in coordinates, and it holds in every characteristic.

*Proof.* In the chart of $s$, substituting into $x y + c^2 - e T$ gives $s^2$ times the listed equation, and the listed equation is not divisible by $s$, so it defines the strict transform. In four of the charts the equation is linear with coefficient 1 in one variable, so the chart is a graph over $\mathbb{A}^4$. In $R_c$ the gradient $(y_1, x_1, -T_1, -e_1)$ of $x_1 y_1 + 1 - e_1 T_1$ with respect to $(x_1, y_1, e_1, T_1)$ vanishes only where $x_1 y_1 = e_1 T_1 = 0$, which is not on the chart. So $R_c$ is smooth, and the listed coordinates are coordinates on the three open sets. $\square$

On $W_1''$ let $E_z$ be the exceptional divisor of $\mathrm{Bl}_z$, let $D_S$ be the strict transform of the exceptional divisor $V(e)$ of $\mathrm{Bl}_S$, and let $D_G$ be the strict transform of $V(T)$, which is the strict transform of $V(g)$. In $R_x$ these are $E_z = V(x)$, $D_S = V(e_1)$ and $D_G = V(T_1)$. In $R_T$ they are $E_z = V(T)$ and $D_S = V(f)$, and $D_G$ does not meet $R_T$. On $Q$ we have $I \mathcal{O}_Q = (e^3, e^2 T^2) = e^2 (e, T^2)$. On $R_T$ this becomes $I \mathcal{O} = T^3 f^2 (f, T)$, because $(e, T^2) = (T f, T^2) = T (f, T)$.

The point $v$. Let $v$ be the origin $x_1 = y_1 = c_1 = T = 0$ of $R_T$. Its homogeneous coordinates in the exceptional $\mathbb{P}^4$ of $\mathrm{Bl}_z$ are $[x : y : c : e : T] = [0 : 0 : 0 : 0 : 1]$, so it lies in no other chart. It is intrinsic: $E_z$ is the smooth quadric $\{x y + c^2 = e T\}$ in $\mathbb{P}^4$, and $D_S \cap E_z$ is its hyperplane section $\{e = 0\}$, the quadric cone $\{x y + c^2 = 0\}$ in $\mathbb{P}^3$ with coordinates $[x : y : c : T]$. This cone is singular only at its vertex $[0:0:0:1]$, in every characteristic, because the gradient $(y, x, 2c)$ and the equation vanish together only where $x = y = c = 0$. So $v$ is the unique singular point of the surface $D_S \cap E_z$.

**Lemma 12.39.10 (the blowup of $v$).** $\mathrm{Bl}_v R_T$ is covered by four charts $V_x$, $V_y$, $V_c$, $V_T$, each an open subset of $\mathbb{A}^4$ or covered by such open sets.

1. $V_x$: $y_1 = x_1 y_2$, $c_1 = x_1 c_2$, $T = x_1 T_2$. Put $w = y_2 + c_2^2$. The coordinates are $(x_1, w, c_2, T_2)$, and
$$f = x_1^2 w, \quad e = x_1^3 T_2 w, \quad g = x_1^4 T_2^2 w, \quad (x, y, c) = x_1^2 T_2 \, (1, \ w - c_2^2, \ c_2).$$
2. $V_y$: the same with the roles of $x$ and $y$ exchanged, with coordinates $(y_1, w, c_2, T_2)$.
3. $V_c$: $x_1 = c_1 x_2$, $y_1 = c_1 y_2$, $T = c_1 T_2$. Put $w = x_2 y_2 + 1$. Then
$$f = c_1^2 w, \quad e = c_1^3 T_2 w, \quad g = c_1^4 T_2^2 w, \quad (x, y, c) = c_1^2 T_2 \, (x_2, \ y_2, \ 1).$$
The chart $V_c$ is $\mathbb{A}^4$ with coordinates $(c_1, x_2, y_2, T_2)$, and it is covered by $D(x_2)$, $D(y_2)$ and $D(w)$. On $D(x_2)$ we use the coordinates $(c_1, x_2, w, T_2)$, with $y_2 = (w - 1) / x_2$. The open set $D(y_2)$ is symmetric. On $D(w)$ we keep $(c_1, x_2, y_2, T_2)$, and $w$ is a unit.
4. $V_T$: $x_1 = T x_2$, $y_1 = T y_2$, $c_1 = T c_2$. Put $f_2 = x_2 y_2 + c_2^2$. The coordinates are $(x_2, y_2, c_2, T)$, and
$$f = T^2 f_2, \quad e = T^3 f_2, \quad g = T^4 f_2, \quad (x, y, c) = T^2 \, (x_2, \ y_2, \ c_2).$$

Lean: none.

Status: proved here.

*Proof.* Direct substitution. For example, on $V_x$ we have $f = x_1 \cdot x_1 y_2 + x_1^2 c_2^2 = x_1^2 w$, then $e = T f = x_1^3 T_2 w$ and $g = e T = x_1^4 T_2^2 w$, and $(x, y, c) = T (x_1, y_1, c_1) = x_1 T_2 (x_1, x_1 y_2, x_1 c_2)$. On $V_c$ the three open sets cover, because $x_2 = y_2 = 0$ gives $w = 1$. $\square$

On $W_1$ let $D_v$ be the exceptional divisor of $\mathrm{Bl}_v$, and keep the names $D_S$, $D_G$ and $D_z$ for the strict transforms of $D_S$, $D_G$ and $E_z$. In $V_x$ these are $D_v = V(x_1)$, $D_z = V(T_2)$ and $D_S = V(w)$. Indeed $V(T_2)$ is the strict transform of $E_z = V(T)$, and $V(w)$ is the strict transform of $V(f) = D_S \cap R_T$. In $V_c \cap D(x_2)$ they are $D_v = V(c_1)$, $D_z = V(T_2)$ and $D_S = V(w)$. The divisor $D_G$ does not meet $D_v$, since $D_G$ does not meet $R_T$.

**Lemma 12.39.11 (the 13 pieces).** $W_1$ is integral, regular and projective over $X_s$. It is covered by the 13 pieces of Table 1, each a localization of an open subset of $\mathbb{A}^4$ in the listed coordinates. The last column gives the local equations of the components of $D = D_S + D_G + D_z + D_v$ that we use on the piece. We write $t_S$, $t_G$, $t_z$, $t_v$ for them.

Table 1. The 13 pieces of $W_1$.

| Piece | Coordinates | $t_S$ | $t_G$ | $t_z$ | $t_v$ |
|---|---|---|---|---|---|
| $G$ | $x, y, c, \tau$ | | | | |
| $R_x$ | $x, c_1, e_1, T_1$ | $e_1$ | $T_1$ | $x$ | |
| $R_y$ | $y, c_1, e_1, T_1$ | $e_1$ | $T_1$ | $y$ | |
| $R_c \cap D(x_1)$ | $c, x_1, e_1, T_1$ ($x_1$ a unit) | $e_1$ | $T_1$ | $c$ | |
| $R_c \cap D(y_1)$ | $c, y_1, e_1, T_1$ ($y_1$ a unit) | $e_1$ | $T_1$ | $c$ | |
| $R_c \cap D(e_1)$ | $c, x_1, y_1, e_1$ ($e_1$ a unit) | | | $c$ | |
| $R_e$ | $e, x_1, y_1, c_1$ | | | $e$ | |
| $V_x$ | $x_1, w, c_2, T_2$ | $w$ | | $T_2$ | $x_1$ |
| $V_y$ | $y_1, w, c_2, T_2$ | $w$ | | $T_2$ | $y_1$ |
| $V_c \cap D(x_2)$ | $c_1, x_2, w, T_2$ ($x_2$ a unit) | $w$ | | $T_2$ | $c_1$ |
| $V_c \cap D(y_2)$ | $c_1, y_2, w, T_2$ ($y_2$ a unit) | $w$ | | $T_2$ | $c_1$ |
| $V_c \cap D(w)$ | $c_1, x_2, y_2, T_2$ ($w$ a unit) | | | $T_2$ | $c_1$ |
| $V_T$ | $x_2, y_2, c_2, T$ | | | | $T$ |

Lean: none.

Status: proved here.

*Proof.* $W_1''$ is regular by Lemmas 12.39.8 and 12.39.9, since $W_0$ is regular off $z$. The blowup of a regular scheme at a closed point is regular, and here its charts are given explicitly in Lemma 12.39.10. Blowups of integral schemes are integral and projective, and a composite of projective morphisms to an affine scheme is projective [EGA2, 5.5.5 (ii)]. For the cover: $W_1''$ is the union of $G$ and the five charts of Lemma 12.39.9, since $z \notin G$. The point $v$ lies only in $R_T$, so $W_1$ is the union of $G$, $R_x$, $R_y$, $R_c$, $R_e$ and the four charts of $\mathrm{Bl}_v R_T$. Splitting $R_c$ and $V_c$ into three open sets each gives 13 pieces. $\square$

### The ideals on each piece

**Proposition 12.39.12 (toroidal structure).** On each of the 13 pieces the ideals $I$, $\mathfrak{b}_1$, $\mathfrak{b}_3$, $M$ and $J$ generate the ideals of Table 2 in $\mathcal{O}_{W_1}$. In the table we write $S$, $G$, $z$, $v$ for $t_S$, $t_G$, $t_z$, $t_v$. A factor in parentheses is the ideal generated by the listed monomials.

Table 2. The ideals on the pieces of $W_1$, up to a unit.

| Pieces | $I \mathcal{O}$ | $\mathfrak{b}_1 \mathcal{O}$ | $\mathfrak{b}_3 \mathcal{O}$ | $M \mathcal{O}$ | $J \mathcal{O}$ |
|---|---|---|---|---|---|
| Type 1: $R_x$, $R_y$, $R_c \cap D(x_1)$, $R_c \cap D(y_1)$ | $z^3 S^2 (S, G^2 z)$ | $z^2 S (S, G)$ | $z^4 S^3 (S, G z)$ | $z^7 S^5 (S^2, S G, G^2 z)$ | $z^9 S^6 (S^3, S^2 G, S G^2 z, G^4 z^2)$ |
| Type 2: $V_x$, $V_y$, $V_c \cap D(x_2)$, $V_c \cap D(y_2)$ | $v^8 z^3 S^2 (z, S v)$ | $v^4 z^2 S$ | $v^{12} z^4 S^3 (S, z)$ | $v^{18} z^7 S^5 (z, S v)$ | $v^{24} z^9 S^6 (z^2, S z, S^2 v)$ |
| $V_c \cap D(w)$ | $v^8 z^3 (z, v)$ | $v^4 z^2$ | $v^{12} z^4$ | $v^{18} z^7 (z, v)$ | $v^{24} z^9 (z, v)$ |
| $R_c \cap D(e_1)$ | $c^3$ | $c^2$ | $c^4$ | $c^7$ | $c^9$ |
| $R_e$ | $e^3$ | $e^2$ | $e^4$ | $e^7$ | $e^9$ |
| $V_T$ | $T^8 f_2^2$ | $T^4 f_2$ | $T^{12} f_2^3$ | $T^{18} f_2^5$ | $T^{24} f_2^6$ |
| $G$ | $g^2$ | $g$ | $g^3$ | $g^5$ | $g^6$ |

So on the four pieces $G$, $R_c \cap D(e_1)$, $R_e$ and $V_T$ all five ideals are invertible. On the other nine pieces each ideal is a nonzero function times a monomial ideal in the coordinates $t_S$, $t_G$, $t_z$, $t_v$ of the piece, which are part of a coordinate system of $\mathbb{A}^4$. Also $\mathfrak{b}_3 \mathcal{O}_{W_1} = (e^4, e^2 g x, e^2 g y, e^2 g c, g^3) \mathcal{O}_{W_1}$: the generator $e^3 g$ is redundant on $W_1$.

Lean: none.

Status: proved here.

*Proof.* Substitute the formulas of Lemmas 12.39.9 and 12.39.10. We give the two triple types in full and the others briefly.

$R_x$. Here $e = x e_1$, $T = x T_1$, $g = e T = x^2 e_1 T_1$, and $(x, y, c) \mathcal{O} = (x)$, since $y$ and $c$ are multiples of $x$. So
$$I = (x^3 e_1^3, \ x^4 e_1^2 T_1^2) = x^3 e_1^2 (e_1, x T_1^2), \qquad \mathfrak{b}_1 = (x^2 e_1^2, \ x^2 e_1 T_1) = x^2 e_1 (e_1, T_1).$$
For $\mathfrak{b}_3$ the generators give $e^4 = x^4 e_1^4$, $e^2 g\, (x, y, c) = (x^5 e_1^3 T_1)$, $g^3 = x^6 e_1^3 T_1^3$, and $e^3 g = x^5 e_1^4 T_1$, a multiple of $e^4$. So $\mathfrak{b}_3 = x^4 e_1^3 (e_1, x T_1)$. For $M$: $e^7 = x^7 e_1^7$, $e^5 g = x^7 e_1^6 T_1$, $e^3 g^2 (x, y, c) = (x^8 e_1^5 T_1^2)$, $e^2 g^3 = x^8 e_1^5 T_1^3$, $e g^4 = x^9 e_1^5 T_1^4$ and $g^5 = x^{10} e_1^5 T_1^5$. The minimal ones are $x^7 e_1^7$, $x^7 e_1^6 T_1$ and $x^8 e_1^5 T_1^2$, so $M = x^7 e_1^5 (e_1^2, e_1 T_1, x T_1^2)$. With $t_S = e_1$, $t_G = T_1$, $t_z = x$ these are the entries of Type 1, and $J$ is the product. The other pieces of Type 1 are the same after renaming: on $R_c \cap D(x_1)$, for example, $x = c x_1$ with $x_1$ a unit, so $(x, y, c) \mathcal{O} = (c)$.

$V_x$. Here $e = x_1^3 T_2 w$, $T = x_1 T_2$, $g = x_1^4 T_2^2 w$ and $(x, y, c) \mathcal{O} = (x_1^2 T_2)$. So
$$I = (x_1^9 T_2^3 w^3, \ x_1^8 T_2^4 w^2) = x_1^8 T_2^3 w^2 (x_1 w, T_2), \qquad \mathfrak{b}_1 = (x_1^6 T_2^2 w^2, \ x_1^4 T_2^2 w) = (x_1^4 T_2^2 w).$$
For $\mathfrak{b}_3$: $e^4 = x_1^{12} T_2^4 w^4$, $e^2 g (x, y, c) = (x_1^{12} T_2^5 w^3)$, $g^3 = x_1^{12} T_2^6 w^3$, and $e^3 g = x_1^{13} T_2^5 w^4$, a multiple of $e^4$. So $\mathfrak{b}_3 = x_1^{12} T_2^4 w^3 (w, T_2)$. For $M$: $e^7 = x_1^{21} T_2^7 w^7$, $e^5 g = x_1^{19} T_2^7 w^6$, $e^3 g^2 (x, y, c) = (x_1^{19} T_2^8 w^5)$, $e^2 g^3 = x_1^{18} T_2^8 w^5$, $e g^4 = x_1^{19} T_2^9 w^5$, $g^5 = x_1^{20} T_2^{10} w^5$. The minimal ones are $x_1^{19} T_2^7 w^6$ and $x_1^{18} T_2^8 w^5$, so $M = x_1^{18} T_2^7 w^5 (x_1 w, T_2)$. With $t_S = w$, $t_z = T_2$, $t_v = x_1$ these are the entries of Type 2. On $V_c \cap D(x_2)$ the formulas are the same with $x_1$ replaced by $c_1$, since $(x, y, c) \mathcal{O} = (c_1^2 T_2)$.

$V_c \cap D(w)$. Here $w$ is a unit, so we may drop it, and the computation of $V_x$ with $w = 1$ gives the row.

The pieces with one coordinate $t$. On $R_c \cap D(e_1)$ we have $e = c e_1$ with $e_1$ a unit and $g = c^2 e_1 T_1 = c^2 (x_1 y_1 + 1)$, and $(x, y, c) \mathcal{O} = (c)$. On $R_e$ we have $g = e^2 T_1$ and $(x, y, c) \mathcal{O} = (e)$. In both cases one generator of each ideal divides all the others, and it is the entry of the table times a unit. For example, on $R_e$ we have $I = (e^3, e^4 T_1^2) = (e^3)$ and $\mathfrak{b}_3 = (e^4, \ e^5 T_1 (x_1, y_1, c_1), \ e^5 T_1, \ e^6 T_1^3) = (e^4)$. On $V_T$ we have $e = T^3 f_2$, $g = T^4 f_2$ and $(x, y, c) \mathcal{O} = T^2 (x_2, y_2, c_2)$. So $I = (T^9 f_2^3, T^8 f_2^2) = (T^8 f_2^2)$ and $\mathfrak{b}_1 = (T^6 f_2^2, T^4 f_2) = (T^4 f_2)$. In $\mathfrak{b}_3$ we have $g^3 = T^{12} f_2^3$, while $e^4 = T^{12} f_2^4$, $e^2 g x = T^{12} f_2^3 x_2$ and $e^3 g = T^{13} f_2^4$ are multiples of it, so $\mathfrak{b}_3 = (T^{12} f_2^3)$. In $M$ the generator $e^2 g^3 = T^{18} f_2^5$ divides all the others: $e^7 = T^{21} f_2^7$, $e^5 g = T^{19} f_2^6$, $e^3 g^2 x = T^{19} f_2^5 x_2$, $e g^4 = T^{19} f_2^5$, $g^5 = T^{20} f_2^5$. The piece $G$ is Lemma 12.39.8.

The generator $e^3 g$ is redundant on $W_1$: every piece other than $G$ lies over $Q$, where $e^3 g = e^4 T$ is a multiple of $e^4$, and on $G$ it is a multiple of $g^3$ (Lemma 12.39.8). On the nine pieces the $t$ coordinates are among the coordinates of an affine space, so they are part of a regular system of parameters at each point where they vanish. $\square$

**Remark 12.39.13 (where $D$ is not snc).** The divisor $D$ is not a simple normal crossings divisor everywhere on $W_1$. On $R_e$ the divisor $D_G$ is $V(x_1 y_1 + c_1^2)$, singular along the strict transform of the $e$ axis. On $V_T$ the divisor $D_S$ is $V(f_2)$, singular along the strict transform of the fibre of $\mathrm{Bl}_S$ over $q$. On $R_c \cap D(e_1)$ the divisor $D_G = V(x_1 y_1 + 1)$ is not among the $t$ coordinates. On these pieces all five ideals are invertible, so these singularities play no role.

**Proposition 12.39.14 (why one blows up $v$).**

1. Blowing up the ideal $(f, T)$ of $R_T$, which is the natural next step for $I \mathcal{O} = T^3 f^2 (f, T)$, does not terminate: the chart $f = T U$ of $\mathrm{Bl}_{(f, T)} R_T$ is $\{x_1 y_1 + c_1^2 - T U = 0\}$ in $\mathbb{A}^5$, singular exactly at the origin, which is the same quadric cone as $Q$.
2. The blowup of $v$ makes $(f, T)$ monomial. In $R_T$ the scheme $V(f, T)$ is the cone $\{T = 0, \ x_1 y_1 + c_1^2 = 0\}$, a surface singular exactly at $v$, and $f$ has multiplicity 2 at $v$. After $\mathrm{Bl}_v$ we have $(f, T) = x_1 (x_1 w, T_2)$ on $V_x$, $(f, T) = c_1 (c_1 w, T_2)$ on $V_c$, and $(f, T) = (T)$ on $V_T$. The strict transform $w$ of $f$ is a coordinate, and $V(x_1 w, T_2) = V(x_1, T_2) \cup V(w, T_2)$ is a union of two coordinate planes.

Lean: none.

Status: proved here.

*Proof.* (1) The gradient computation of Lemma 12.39.8. (2) Lemma 12.39.10, and the gradient computation for the cone made before Lemma 12.39.10. For example on $V_x$, $(f, T) = (x_1^2 w, x_1 T_2) = x_1 (x_1 w, T_2)$. $\square$

So the multiplicity of the strict transform of $f$ drops from 2 at $v$ to 1, and this is the drop that makes the rest a computation with fans.

### The toroidal step

The next lemma turns a monomial ideal in part of a regular system of parameters into a toric computation. It works over any field and in any characteristic, because it passes through the completion and uses no resolution.

**Lemma 12.39.15 (the toroidal lemma).** Let $X'$ be an integral regular excellent scheme over a field, let $y \in X'$, and let $t_1, \dots, t_r \in \mathfrak{m}_y$ be part of a regular system of parameters of $\mathcal{O}_{X', y}$. Let $\mathfrak{J}$ be a coherent ideal on $X'$ with $\mathfrak{J}_y = h \cdot (t^m : m \in \mathcal{E})$, where $h \ne 0$ and $\mathcal{E}$ is a finite subset of $\mathbb{N}^r$. Let $\Delta_{\mathcal{E}}$ be the normal fan of the Newton polyhedron $\mathrm{conv}(\mathcal{E}) + \mathbb{R}^r_{\ge 0}$, a fan with support $\mathbb{R}^r_{\ge 0}$. Put $N = \mathrm{NBl}_{\mathfrak{J}} X'$ and $N_y = N \times_{X'} \operatorname{Spec} \mathcal{O}_{X', y}$.

1. If $\Delta_{\mathcal{E}}$ is regular, then $N_y$ is regular.
2. Let $\mathfrak{M}$ be a coherent ideal with $\mathfrak{M}_y = h' \cdot (t^m : m \in \mathcal{E}')$, $h' \ne 0$, $\mathcal{E}'$ finite. If every maximal cone of $\Delta_{\mathcal{E}}$ has an element of $\mathcal{E}'$ that is minimal on all its rays, then $\mathfrak{M} \mathcal{O}_{N_y}$ is invertible.

Lean: none.

Status: proved here, given the standard description of normalized blowups of monomial ideals [KKMS, Chapter I].

*Proof.* Let $O = \mathcal{O}_{X', y}$, let $\hat O$ be its completion, and let $\kappa$ be a coefficient field of $\hat O$. Complete $t$ to a regular system of parameters $t, s_1, \dots, s_n$. By the Cohen structure theorem $\hat O = \kappa[[t_1, \dots, t_r, s_1, \dots, s_n]]$ [Mat, Theorem 29.7]. The map $\kappa[t] \to \hat O$ is regular: it is the composite of the localization at $(t)$, the completion $\kappa[t]_{(t)} \to \kappa[[t]]$ of an excellent ring, and $\kappa[[t]] \to \kappa[[t, s]]$, which is the completion of the smooth $\kappa[[t]]$-algebra $\kappa[[t]][s]$ at a maximal ideal over the excellent ring $\kappa[[t]]$. The map $O \to \hat O$ is regular, because $X'$ is excellent.

Let $P = \mathrm{Bl}_{\mathfrak{J} \hat O} \operatorname{Spec} \hat O$. Since $h$ is a nonzerodivisor, $P = \mathrm{Bl}_{(t^{\mathcal{E}})} \operatorname{Spec} \hat O$, and since blowups commute with flat base change [Stacks, Tag 0805], $P = \mathrm{Bl}_{(t^{\mathcal{E}})} \mathbb{A}^r_\kappa \times_{\mathbb{A}^r_\kappa} \operatorname{Spec} \hat O$. Consider

- $N_1 = N \times_{X'} \operatorname{Spec} \hat O$, and
- $N_2 = X_{\Delta} \times_{\mathbb{A}^r_\kappa} \operatorname{Spec} \hat O$, where $X_\Delta \to \mathbb{A}^r_\kappa$ is the toric variety of $\Delta = \Delta_{\mathcal{E}}$. It is $\mathrm{NBl}_{(t^{\mathcal{E}})} \mathbb{A}^r_\kappa$, over any field [KKMS, Chapter I].

Both are finite over $P$, as base changes of finite morphisms. Both are normal: $N_1 \to N$ and $N_2 \to X_\Delta$ are base changes of regular morphisms by morphisms of finite type, so they are regular [EGA4, 6.8.3], and a regular morphism to a normal scheme has a normal source [Mat, Corollary to Theorem 23.9]. Both are isomorphisms over the open set $P_0 = \operatorname{Spec} \hat O \setminus V(t^{\mathcal{E}})$, because $N \to X'$ and $X_\Delta \to \mathbb{A}^r$ are isomorphisms where the ideal is invertible. The preimage of $P_0$ is dense in $N_i$: $N_i$ is flat over $N$, respectively over $X_\Delta$, so its generic points lie over the generic point, which is not in the zero set of the ideal. So each $N_i$ is normal, with a dense open subset isomorphic to the integral scheme $P_0$, so it is integral, and it is finite and birational over $P$. So both are the normalization of $P$, and $N_1 \cong N_2$ over $P$.

(1) If $\Delta$ is regular, then $X_\Delta$ is regular, and so is $N_2$, because $N_2 \to X_\Delta$ is flat with regular fibres [Mat, Theorem 23.7]. So $N_1$ is regular. The morphism $N_1 \to N_y$ is faithfully flat, as a base change of $O \to \hat O$, so $N_y$ is regular [Mat, Theorem 23.7].

(2) On the chart $U_C$ of a maximal cone $C$ of $\Delta$, let $m_C \in \mathcal{E}'$ be minimal on the rays of $C$. Then $m - m_C \in C^\vee$ for every $m \in \mathcal{E}'$, so each $t^{m - m_C}$ is regular on $U_C$, and $(t^{\mathcal{E}'}) \mathcal{O}_{U_C} = (t^{m_C})$. So $\mathfrak{M} \mathcal{O}_{N_2} = h' (t^{\mathcal{E}'}) \mathcal{O}_{N_2}$ is invertible. Invertibility of an ideal descends along the faithfully flat morphism $N_1 \to N_y$. $\square$

In part 2, if $m_C$ is minimal on the rays of $C$, it is minimal on all of $C$. Indeed the function $\psi(w) = \min_{m \in \mathcal{E}'} \langle m, w \rangle$ is concave, $\psi \le \langle m_C, \cdot \rangle$, and the two agree on the rays, so they agree on their convex hull.

**Lemma 12.39.16 (fans of products and faces).**

1. For two monomials $t^a \ne t^b$ the normal fan of $(t^a, t^b)$ has the single wall $\langle a, w \rangle = \langle b, w \rangle$ in $\mathbb{R}^r_{\ge 0}$.
2. The normal fan of a product of monomial ideals is the common refinement of their normal fans.
3. Let $\mathcal{E} \subseteq \mathbb{N}^r$, and let $\bar{\mathcal{E}} \subseteq \mathbb{N}^{r-1}$ be its image under the projection that forgets the coordinate $i$. Then $\Delta_{\bar{\mathcal{E}}}$ is the restriction of $\Delta_{\mathcal{E}}$ to the face $\{w_i = 0\}$, and its cones are faces of cones of $\Delta_{\mathcal{E}}$.

Lean: none.

Status: proved here.

*Proof.* (1) The support function $\min(\langle a, w \rangle, \langle b, w \rangle)$ is linear on each side of the wall. (2) The Newton polyhedron of a product is the Minkowski sum of the Newton polyhedra, and the normal fan of a Minkowski sum is the common refinement of the normal fans. (3) The support function of $\bar{\mathcal{E}}$ is the support function of $\mathcal{E}$ restricted to $\{w_i = 0\}$. The coordinate $w_i$ is nonnegative on every cone $C$ of $\Delta_{\mathcal{E}}$, so $C \cap \{w_i = 0\}$ is a face of $C$. $\square$

Part 3 is what we use at a point where some of the $t$ coordinates are units: setting $t_i = 1$ projects the exponents.

**Proposition 12.39.17 (the local fans).** Let $y$ be a point of one of the nine pieces of Table 1 that have $t$ coordinates, and let $F$ be the set of $t$ coordinates that vanish at $y$. Let $\mathcal{E}_J$, $\mathcal{E}_M$, $\mathcal{E}_I$ be the exponents of the monomial parts of $J$, $M$, $I$ at $y$, in the variables $t_F$. Then the fan $\Delta_{\mathcal{E}_J}$ is regular, and on each of its maximal cones some element of $\mathcal{E}_M$ and some element of $\mathcal{E}_I$ are minimal on all the rays.

1. The stratum $\{S, G, z\}$, on the pieces of Type 1, in the coordinates $w = (w_S, w_G, w_z)$. Up to the factor $h$ we have $\mathfrak{b}_1 \sim (S, G)$, $I \sim (S, G^2 z)$ and $\mathfrak{b}_3 \sim (S, G z)$, so
$$J \sim (S, G)(S, G^2 z)(S, G z) = (S^3, \ S^2 G, \ S G^2 z, \ G^4 z^2), \qquad M \sim (S^2, S G, G^2 z) = (S, G)(S, G z).$$
The walls are $w_S = w_G$, $w_S = w_G + w_z$ and $w_S = 2 w_G + w_z$. Since $w_G, w_z \ge 0$ they are ordered, $w_G \le w_G + w_z \le 2 w_G + w_z$, and they cut the orthant into the four cones of Table 3.
2. The stratum $\{S, z, v\}$, on the pieces of Type 2, in the coordinates $w = (w_S, w_z, w_v)$. Here $\mathfrak{b}_1$ is invertible, $I \sim (z, S v)$ and $\mathfrak{b}_3 \sim (S, z)$, so
$$J \sim (z, S v)(S, z) = (z^2, \ S z, \ S^2 v), \qquad M \sim (z, S v) = I.$$
The walls are $w_z = w_S + w_v$ and $w_z = w_S$, ordered $w_S \le w_S + w_v$, and they give the three cones of Table 4.
3. The smaller strata. On the pieces of Type 1, the fan of $\{S, G\}$ has the rays $(1, 0)$, $(2, 1)$, $(1, 1)$, $(0, 1)$ in $(w_S, w_G)$, the fan of $\{S, z\}$ has the one added ray $(1, 1)$, and $J$ is invertible on $\{G, z\}$. On the pieces of Type 2, the fans of $\{S, z\}$ and $\{z, v\}$ have the one added ray $(1, 1)$, and $J$ is invertible on $\{S, v\}$. On $V_c \cap D(w)$ we have $J \sim (z, v)$, with the one added ray $(1, 1)$. On strata of dimension at most 1 there is nothing to do.

Table 3. The stratum $\{S, G, z\}$.

| Cone | Region | Rays | det | Minimal generator of $J$, $M$, $I$ |
|---|---|---|---|---|
| $C_1$ | $w_S \le w_G$ | $(0,0,1)$, $(0,1,0)$, $(1,1,0)$ | $-1$ | $S^3$, $S^2$, $S$ |
| $C_2$ | $w_G \le w_S \le w_G + w_z$ | $(0,0,1)$, $(1,0,1)$, $(1,1,0)$ | $1$ | $S^2 G$, $S G$, $S$ |
| $C_3$ | $w_G + w_z \le w_S \le 2 w_G + w_z$ | $(1,0,1)$, $(1,1,0)$, $(2,1,0)$ | $-1$ | $S G^2 z$, $G^2 z$, $S$ |
| $C_4$ | $w_S \ge 2 w_G + w_z$ | $(1,0,0)$, $(1,0,1)$, $(2,1,0)$ | $-1$ | $G^4 z^2$, $G^2 z$, $G^2 z$ |

Table 4. The stratum $\{S, z, v\}$.

| Cone | Region | Rays | det | Minimal generator of $J$, $M = I$ |
|---|---|---|---|---|
| $C_5$ | $w_z \ge w_S + w_v$ | $(0,1,0)$, $(1,1,0)$, $(0,1,1)$ | $-1$ | $S^2 v$, $S v$ |
| $C_6$ | $w_S \le w_z \le w_S + w_v$ | $(0,0,1)$, $(0,1,1)$, $(1,1,0)$ | $-1$ | $S z$, $z$ |
| $C_7$ | $w_z \le w_S$ | $(1,0,0)$, $(0,0,1)$, $(1,1,0)$ | $-1$ | $z^2$, $z$ |

The column det gives the determinant of the three rays in the order listed. Only its absolute value matters.

Lean: none.

Status: proved here.

*Proof.* At $y$ the coordinates $t_i \notin F$ are units, so the monomial parts at $y$ are obtained from Table 2 by setting these $t_i$ equal to 1 (Lemma 12.39.16, part 3). The coordinates in $F$ are part of a regular system of parameters at $y$, since $V(t_F)$ is smooth of codimension $|F|$ in an open subset of $\mathbb{A}^4$.

(1) By Lemma 12.39.16, parts 1 and 2, the fan of $J$ is the common refinement of the fans of its three factors, with the three listed walls. Each region is a simplicial cone. Its three facets are two bounding walls, or one wall and a coordinate plane, and its rays are the pairwise intersections of the facets. For example $C_3 = \{w_S - w_G - w_z \ge 0, \ 2 w_G + w_z - w_S \ge 0, \ w_z \ge 0\}$ has the rays $(1, 0, 1)$ on both walls, $(1, 1, 0)$ on the first wall and on $w_z = 0$, and $(2, 1, 0)$ on the second wall and on $w_z = 0$. Expanding the determinants gives $\pm 1$ in each case. For the minimal generators, evaluate on the rays. On $C_3$ the generators of $J$ take the values $(3, 2, 2, 2)$ at $(1, 0, 1)$, $(3, 3, 3, 4)$ at $(1, 1, 0)$ and $(6, 5, 4, 4)$ at $(2, 1, 0)$, for $S^3$, $S^2 G$, $S G^2 z$, $G^4 z^2$ in this order. So $S G^2 z$ is minimal on all three rays. The other cones are the same check. The four generators of $J$ are distinct, and each is minimal on all of one cone. So each cone lies in the normal cone of one vertex of the Newton polyhedron, and the four cones are exactly the maximal cones of the normal fan, not of a refinement of it.

(2) The same argument. On $C_6$ the generators $z^2$, $S z$, $S^2 v$ of $J$ take the values $(0, 0, 1)$ at $(0, 0, 1)$, $(2, 1, 1)$ at $(0, 1, 1)$ and $(2, 2, 2)$ at $(1, 1, 0)$. So $S z$ is minimal on all three rays.

(3) By Lemma 12.39.16, part 3, the fans of the smaller strata are restrictions of the fans in parts 1 and 2 to coordinate faces, and their cones are faces of regular cones, so they are regular. An exponent that is minimal on a cone is minimal on its faces. The listed rays are the direct computation: for example on $\{S, G\}$ we get $J \sim (S^3, S^2 G, S G^2, G^4) = (S, G)^2 (S, G^2)$, with the walls $w_S = w_G$ and $w_S = 2 w_G$, and the consecutive determinants of $(1, 0)$, $(2, 1)$, $(1, 1)$, $(0, 1)$ are $1$, $1$ and $1$ up to sign.

Finally, $I$ is a factor of $J$, and $M$ is a product of factors of $J$ on $\{S, G, z\}$ and equal to $I$ on $\{S, z, v\}$. So both are principal on every cone of the common refinement, and the tables list the minimal generators. $\square$

**Corollary 12.39.18 (regularity of $W$).** $W$ is integral and regular, and $I \mathcal{O}_W$, $M \mathcal{O}_W$ and $J \mathcal{O}_W$ are invertible.

Lean: none.

Status: proved here.

*Proof.* On $G$, $R_c \cap D(e_1)$, $R_e$ and $V_T$ the ideal $J \mathcal{O}_{W_1}$ is invertible, so $W = W_1$ over them, which is regular, and $I$, $M$ are invertible there (Proposition 12.39.12). At a point $y$ of the other pieces apply Lemma 12.39.15 with the fans of Proposition 12.39.17, with $\mathcal{E}' = \mathcal{E}_M$ and $\mathcal{E}' = \mathcal{E}_I$ in part 2. Every point of $W$ lies over $\operatorname{Spec} \mathcal{O}_{W_1, y}$ for some closed point $y$, since every point of $W_1$ specializes to a closed point. $W$ is integral as the normalization of the integral scheme $\mathrm{Bl}_J W_1$. $\square$

### Comparison with $Y$

Over the smooth locus $U_\varphi$ of $\varphi$ everything is pulled back from the plane, so we first compute in the plane.

**Lemma 12.39.19 (the target fan).** Let $\Sigma_2$ be the fan in $\mathbb{R}^2_{\ge 0}$ with the rays $(1, 0)$, $(1, 1)$, $(2, 3)$, $(1, 2)$, $(0, 1)$, in the coordinates $(\mathrm{ord}\, u, \mathrm{ord}\, v)$.

1. The normal fan of $(u, v)(u^2, v)(u^3, v^2)(u^4, u^2 v, v^3)$ is $\Sigma_2$.
2. The normal fan of $(u^3, v^2)(u^7, u^5 v, u^3 v^2, u^2 v^3, u v^4, v^5)$ is $\Sigma_2$.
3. $\mathrm{NBl}_{\mathfrak{m}_{p_1} \mathfrak{m}_{p_2}} X_t = X_{\Sigma_2}$, and $\Sigma_2$ is regular.

Lean: none.

Status: proved here.

*Proof.* Write $w = (a, b)$. By Lemma 12.39.16, part 2, the normal fan of a product is the common refinement, and the interior rays of the normal fan of one monomial ideal in two variables are the inner normals of the bounded edges of its Newton polygon.

(1) The ideal $(u, v)$ gives the ray $(1, 1)$, $(u^2, v)$ gives $(1, 2)$, and $(u^3, v^2)$ gives $(2, 3)$. For $(u^4, u^2 v, v^3)$ the exponents $(4, 0)$, $(2, 1)$, $(0, 3)$ are all vertices of the lower hull, with slopes $-1/2$ and $-1$, and the edge normals are $(1, 2)$ and $(1, 1)$. So the interior rays of the refinement are $(1, 1)$, $(1, 2)$ and $(2, 3)$.

(2) The first factor gives $(2, 3)$. For the second the exponents are $(7, 0)$, $(5, 1)$, $(3, 2)$, $(2, 3)$, $(1, 4)$, $(0, 5)$. The lower hull has the vertices $(7, 0)$, $(3, 2)$, $(0, 5)$: the point $(5, 1)$ lies on the segment from $(7, 0)$ to $(3, 2)$, and $(2, 3)$, $(1, 4)$ lie on the segment from $(3, 2)$ to $(0, 5)$. The edge normals are $(1, 2)$ and $(1, 1)$.

(3) In the chart $\sigma_1$ the maximal ideal $\mathfrak{m}_{p_1}$ is generated by the monomials $v, u, \omega, \theta$, with exponents $(0, 1)$, $(1, 0)$, $(2, -1)$, $(3, -2)$. Its support function $\min(b, a, 2a - b, 3a - 2b)$ on $\sigma_1$ breaks only at the ray $(1, 1)$, where all four terms equal 1. In $\sigma_2$ the generators $u, \eta, \zeta$ give $\min(a, b - a, 2b - 3a)$, which breaks only at $(1, 2)$. So the blowups add these two rays. The consecutive determinants of $\Sigma_2$ are $1$, $1$, $1$, $1$ up to sign, as in Remark 12.26.50. $\square$

**Lemma 12.39.20 ($W$ and $Y$ over $U_\varphi$).** We have $X_s^* = (X_s \setminus S) \cup U_\varphi$, and over $U_\varphi$
$$W \times_{X_s} U_\varphi \cong U_\varphi \times_{\mathbb{A}^2} X_{\Sigma_2} \cong Y \times_{X_s} U_\varphi.$$

Lean: none.

Status: proved here.

*Proof.* The first claim holds because $S \setminus \{q\} \subseteq U_\varphi$ and $q \notin U_\varphi$ (Conventions). Over $U_\varphi$ the points $z$ and $v$ are absent, since they lie over $q$. So $W \times_{X_s} U_\varphi = \mathrm{NBl}_J (\mathrm{Bl}_{(e, g)} U_\varphi) = \mathrm{NBl}_{(e, g) J} U_\varphi$ (Lemma 12.39.1, part 2). On $U_\varphi$ the ideal $(x, y, c)$ is the unit ideal, because $U_\varphi$ misses $\{x = y = c = 0\}$, and if $p = 2$ it misses $\{x = y = 0\}$. So $\mathfrak{b}_3 = (e^4, e^2 g, g^3)$ there, and
$$(e, g) J = \varphi^{-1}\big((u, v)(u^2, v)(u^3, v^2)(u^4, u^2 v, v^3)\big) \mathcal{O}_{U_\varphi}.$$
Blowups commute with flat base change [Stacks, Tag 0805], and normalization commutes with smooth base change [Stacks, Tag 03GV]. So the normalized blowup of $\varphi^{-1}(\mathfrak{b}) \mathcal{O}$ is $U_\varphi \times_{\mathbb{A}^2} \mathrm{NBl}_{\mathfrak{b}} \mathbb{A}^2$, and by Lemma 12.39.19, part 1, this is $U_\varphi \times_{\mathbb{A}^2} X_{\Sigma_2}$. In the same way $Y \times_{X_s} U_\varphi = \mathrm{NBl}_{IM} U_\varphi$ (Corollary 12.39.5), and $I M \mathcal{O}_{U_\varphi} = \varphi^{-1}\big((u^3, v^2)(u^7, u^5 v, u^3 v^2, u^2 v^3, u v^4, v^5)\big) \mathcal{O}$, so Lemma 12.39.19, part 2, gives the second isomorphism. $\square$

The last step $W \to W_1$ alone is not an isomorphism over $X_s^*$. Over $U_\varphi$ the scheme $W_1$ is $U_\varphi \times_{\mathbb{A}^2} \mathrm{Bl}_0 \mathbb{A}^2$, with the rays $(1, 0)$, $(1, 1)$, $(0, 1)$, and $W \to W_1$ adds the rays $(2, 3)$ and $(1, 2)$ over every point of $S \setminus \{q\}$. What is an isomorphism over $Y^*$ is the induced morphism $W \to Y$.

**Proposition 12.39.21 (the morphism to $Y$).** There is a unique $X_s$-morphism $\rho \colon W \to Y$. It is projective and birational.

Lean: none.

Status: proved here.

*Proof.* $W$ is integral and normal, proper and birational over $X_s$, and $I \mathcal{O}_W$, $M \mathcal{O}_W$ are invertible (Corollary 12.39.18). So Corollary 12.39.5 gives $\rho$, and it is unique by Lemma 12.39.1, part 1. The morphism $\lambda$ is projective: $W_1 \to X_s$ is projective (Lemma 12.39.11), $\mathrm{Bl}_J W_1 \to W_1$ is projective, and the normalization is finite, so the composite is projective over the affine scheme $X_s$ [EGA2, 5.5.5 (ii)]. Since $Y \to X_s$ is separated, $\rho$ is projective [EGA2, 5.5.5 (v)]. It is birational because $W$ and $Y$ are both birational over $X_s$. $\square$

**Proposition 12.39.22 (isomorphism over $Y^*$).** The morphism $\rho$ is an isomorphism over $Y^* = f^{-1}(X_s^*)$. The input $f$ satisfies (H1) and (H2).

Lean: none.

Status: proved here.

*Proof.* Over $X_s \setminus S$. There $I$, $\mathfrak{b}_1$, $\mathfrak{b}_3$, $M$ and $J$ are the unit ideal, since at each point $e$ or $g$ is a unit and each ideal contains a power of $e$ and a power of $g$. The centers $S$, $z$, $v$ lie over $S$. So $W = X_s$ over $X_s \setminus S$. Also $\mathrm{NBl}_I X_s = X_s$ there (Lemma 12.39.2), and $\Sigma$ lies over $S$ (Lemma 12.39.3), so $Y = X_s$ there.

Over $U_\varphi$. By Lemma 12.39.20 there are $U_\varphi$-isomorphisms $\iota_W \colon W \times_{X_s} U_\varphi \to U_\varphi \times_{\mathbb{A}^2} X_{\Sigma_2}$ and $\iota_Y \colon Y \times_{X_s} U_\varphi \to U_\varphi \times_{\mathbb{A}^2} X_{\Sigma_2}$. The morphism $\iota_Y \circ \rho \circ \iota_W^{-1}$ is a $U_\varphi$-endomorphism of $U_\varphi \times_{\mathbb{A}^2} X_{\Sigma_2}$ that is the identity over the dense open set $U_\varphi \setminus S$. The source is reduced and the target is separated, so it is the identity. So $\rho$ is an isomorphism over $U_\varphi$. By Lemma 12.39.20 the two open sets cover $X_s^*$.

(H1): $f$ is an isomorphism over $X_s \setminus S = X_s \setminus Z$, by the first step. (H2): $Y^*$ is covered by $X_s \setminus S$, which is regular with $I$ invertible, and by $U_\varphi \times_{\mathbb{A}^2} X_{\Sigma_2}$, which is smooth over the regular surface $X_{\Sigma_2}$. On the latter $I \mathcal{O}$ is the pullback of $(u^3, v^2) \mathcal{O}_{X_{\Sigma_2}}$, which is invertible, because $\Sigma_2$ refines the fan of $(u^3, v^2)$. $\square$

*Proof of Theorem 12.39.7.* (1) $Y$ is integral, as the normalization of a blowup of the integral scheme $\mathrm{NBl}_I X_s$. The morphism $f$ is projective, as a normalized blowup of a normalized blowup of the affine scheme $X_s$ [EGA2, 5.5.5 (ii)], and it is birational. (H1) and (H2) are Proposition 12.39.22.

(2) $W$ is integral and regular, and $I \mathcal{O}_W$ and $M \mathcal{O}_W$ are invertible (Corollary 12.39.18). The morphism $\rho$ is projective and birational (Proposition 12.39.21) and an isomorphism over $Y^*$ (Proposition 12.39.22). So $\rho$ is a repair in the sense of Definition 12.32.20.

(3) Since $V_2 \cong \mathrm{Bl}_{\mathcal{K}} V_1$ and $X_s \to V_1$ is flat, $Y = \mathrm{Bl}_{\mathcal{K} A} X_s$ [Stacks, Tag 0805]. So $\mathcal{K} \mathcal{O}_Y$ is invertible, and so is $\mathcal{K} \mathcal{O}_W = (\mathcal{K} \mathcal{O}_Y) \mathcal{O}_W$. By Lemma 12.7.9 and Proposition 12.23.3 the non-invertible locus of $\mathcal{K}$ on $U_1$ is $Z_\alpha$, the non-isomorphism locus of $\alpha$. Here $Z_\alpha = S^\circ$: $\alpha$ is an isomorphism over $U_1 \setminus S$, because $V_0^{\rm w} \to V_1$ is one there and $\Sigma$ lies over $S$, and the fibres of $\alpha$ over $S^\circ$ have positive dimension, because they map onto the fibres of $V_0^{\rm w} \to V_1$, which are curves (Lemma 12.39.2). So the non-invertible locus of $\mathcal{K}|_X$ is $Z = S \cap X$, it contains $q$, and (H1) and (H2) for $\mathcal{K}$ are the statements of part 1 together with the invertibility of $\mathcal{K} \mathcal{O}_Y$. The model $W$ is regular and $\rho$ is projective, birational and an isomorphism over $Y^*$, as in part 2. So $\rho$ also repairs the input $(X, \mathcal{K}|_X, q, Y)$. $\square$

The proof works over every field and in every characteristic. It uses polynomial identities over $\mathbb{Z}$, fans, the Cohen structure theorem, and base change properties that hold over every field. Lemmas 12.39.2 and 12.39.3 use the geometric normality of the fibres of $\varphi$ and the regularity criterion [Mat, Theorem 23.7], not the Jacobian criterion.

### The point $q'$ and the global model

**Theorem 12.39.23 (a repair at $q'$).** Theorem 12.39.7 holds with $q'$ in place of $q$, with the chart $d = 1$ in place of $a = 1$, and with the points $z'$ and $v'$ over $q'$ in place of $z$ and $v$.

Lean: none.

Status: proved here.

*Proof.* The linear automorphism $\iota$ of $\mathbb{P}^5$ that exchanges $a$ and $d$ preserves $a d - b c + e^2$, $e$, $g$ and $P$. So it preserves $V_1$, $S$, $\mathfrak{a}$, $V_1' = \mathrm{Bl}_P V_1$, $V_0^{\rm w}$, its singular locus $\Sigma$, the ideal $I_\Sigma$ and $V_2$, and it exchanges $q$ and $q'$ (Lemma 12.26.31, part 2: the chart $d = 1$ is the same with $a$ and $d$ exchanged). It carries $S$, $z$ and the divisors $D_S$, $E_z$ to their analogues over $q'$. The point $v$ is intrinsic: it is the unique singular point of the surface $D_S \cap E_z$ (the paragraph before Lemma 12.39.10). So $\iota$ carries $v$ to the unique singular point $v'$ of the analogous surface over $q'$. It also carries $\mathfrak{m}_q$ to $\mathfrak{m}_{q'}$, so it carries $J$, $W$, $f$ and $\rho$ to their analogues at $q'$. $\square$

**Theorem 12.39.24 (the global model).** Let $A = \alpha^{-1}(U_1)$ for the choice $J' = I_\Sigma$. Over every field $k$ there is a regular quasi-projective variety $Y'$ with a projective birational morphism $Y' \to U_1$ that is isomorphic to $A \to U_1$ over $U_1 \setminus \{q, q'\}$. Also $Y'$ dominates $A$.

Lean: none.

Status: proved here.

*Construction.* On $V_1$ consider the coherent ideals
$$\mathfrak{b}_1 = (e^2, g), \qquad \mathfrak{a} = (e^3, g^2), \qquad \mathfrak{b}_3^{\rm gl} = (e^4, \ e^2 g\, I_{\{q, q'\}}, \ g^3), \qquad J^{\rm gl} = \mathfrak{b}_1 \mathfrak{a} \mathfrak{b}_3^{\rm gl},$$
where $I_{\{q, q'\}}$ is the ideal of the reduced set $\{q, q'\}$. On each standard chart $D_+(l)$ the generators are the forms divided by the power of $l$ of the same degree. A change of chart multiplies each generator by a unit, so the ideals are well defined. Let $S_1 = S \cap U_1$. Its ideal is $(e, g)$, because $S$ is reduced (Lemma 12.26.31, part 2). Put
$$Y' = \mathrm{NBl}_{J^{\rm gl}} \big( \mathrm{Bl}_{\{v, v'\}} \, \mathrm{Bl}_{\{z, z'\}} \, \mathrm{Bl}_{S_1} U_1 \big).$$
Here $\mathrm{Bl}_{S_1} U_1$ is the part of $V_0 = \mathrm{Bl}_{S'} V_1'$ over $U_1$, whose singular points are $z$ and $z'$ (Lemma 12.26.31, part 4), and $v$, $v'$ are the points of Lemma 12.39.10 and Theorem 12.39.23.

*Proof.* $Y'$ is integral and projective and birational over $U_1$: it is a composite of blowups of integral schemes and a finite normalization, over the quasi-projective variety $U_1$ [EGA2, 5.5.5 (ii)]. So $Y'$ is quasi-projective.

Near $q$. Blowups commute with the flat base change $X_s \to U_1$, normalization commutes with localization, the points $z'$ and $v'$ do not lie over $X_s$, and $I_{\{q, q'\}} A = \mathfrak{m}$. So $Y' \times_{U_1} X_s = W$, and the local rings of $Y'$ at the points over $q$ are local rings of $W$. They are regular by Corollary 12.39.18. The same holds at $q'$ by Theorem 12.39.23.

Over $U_1 \setminus \{q, q'\}$. Off $S$ all the ideals are the unit ideal and all the centers are absent, so $Y' = U_1 = A$ there. Let $x \in S^\circ \setminus \{q, q'\}$. By Example 12.26.48, part 1, $\varphi = (e, g)$, written in a chart, is smooth on an open neighbourhood $U$ of $x$, and we may take $U$ to miss $q$ and $q'$. On $U$ the centers $z, z', v, v'$ are absent, $I_{\{q, q'\}} = \mathcal{O}$, and $\mathfrak{b}_3^{\rm gl} = (e^4, e^2 g, g^3)$. So, as in Lemma 12.39.20, $Y' \times_{U_1} U = U \times_{\mathbb{A}^2} X_{\Sigma_2}$, which is regular. On the other side, $A \times_{U_1} U = \mathrm{NBl}_{I_\Sigma} (U \times_{\mathbb{A}^2} X_t)$. Over $U$ the scheme $\Sigma$ is the preimage of the two singular points $p_1$, $p_2$ of $X_t$, and its ideal is the pullback of $\mathfrak{m}_{p_1} \mathfrak{m}_{p_2}$, because the preimage of a reduced subscheme under a smooth morphism is reduced, and $\mathfrak{m}_{p_1} \cap \mathfrak{m}_{p_2} = \mathfrak{m}_{p_1} \mathfrak{m}_{p_2}$. Blowups commute with flat base change and normalization with smooth base change, so $A \times_{U_1} U = U \times_{\mathbb{A}^2} \mathrm{NBl}_{\mathfrak{m}_{p_1} \mathfrak{m}_{p_2}} X_t = U \times_{\mathbb{A}^2} X_{\Sigma_2}$ by Lemma 12.39.19, part 3.

The morphism. The ideal $\mathfrak{a} \mathcal{O}_{Y'}$ is invertible: near $q$ and $q'$ by Corollary 12.39.18, and elsewhere because $\Sigma_2$ refines the fan of $(u^3, v^2)$. So $Y'$ maps to $\mathrm{NBl}_{\mathfrak{a}} U_1 = V_0^{\rm w} \times_{V_1} U_1$ (Lemma 12.39.1). The ideal $I_\Sigma \mathcal{O}_{Y'}$ is invertible: near $q$ and $q'$ by Corollaries 12.39.5 and 12.39.18, and elsewhere because $\mathfrak{m}_{p_i} \mathcal{O}_{X_{\Sigma_2}}$ is invertible (Lemma 12.39.19, part 3). So $Y'$ maps to $A = \mathrm{NBl}_{I_\Sigma} (V_0^{\rm w} \times_{V_1} U_1)$, and the morphism is projective, because $A \to U_1$ is separated. Over $U_1 \setminus S$ and over each open set $U$ as above it is an isomorphism, by the argument of Proposition 12.39.22. So $Y'$ is regular everywhere, and $Y' \to U_1$ is isomorphic to $A \to U_1$ over $U_1 \setminus \{q, q'\}$. $\square$

**Corollary 12.39.25 (item 9 of Problem 12.26.52).** Let $k$ be algebraically closed, as in Section 12.26, and take the choice $J' = I_\Sigma$ of Remark 12.26.50 for the triple $(V_0^{\rm w}, V_1)$ of Example 12.26.48.

1. The set $L$ does not change, $\alpha(L) = \{P\}$, and $Z_\alpha = S^\circ$. Also $\alpha(B) \subseteq \{q, q'\}$.
2. If $S^\circ \cap \alpha(B) \ne \emptyset$, then $Z^{\rm bad} = S^\circ$, $Z^{\rm good} = \emptyset$, $U_a = U_1$ and $A_a = A$. The model $Y'$ of Theorem 12.39.24 satisfies the agreement hypothesis of Lemma 12.26.43 with $F = \{q, q'\}$, and the closure hypothesis holds.
3. Assume K1. Then K2 in the wide sense (Definition 12.23.2) holds for the triple with this choice: by Lemma 12.26.43 in the case of part 2, which also gives (RB$_A^{\rm w}$), and by Theorem 12.23.6 if $S^\circ \cap \alpha(B) = \emptyset$. So K1 gives $\mathrm{Fund}_4$ for the triple, as Definition 12.23.2 says.

Lean: none.

Status: proved here. Part 3 uses K1, exactly as Lemma 12.26.43 and Theorem 12.23.6 do. The construction of $Y'$ does not use K1, and it works over every field.

*Proof.* (1) $J'$ restricts to $\mathcal{O}$ on $U_0 = \mathrm{Reg}\, V_0^{\rm w}$, because $\Sigma = V_0^{\rm w} \setminus U_0$. So $V_2 \to V_0^{\rm w}$ is an isomorphism over $U_0$, and $L = \alpha^{-1}(P) \cap \pi^{-1}(U_0)$ is the set $L$ of Example 12.26.48 for the choice $J = \mathcal{O}$. So $\alpha(L) = \{P\}$, by the paragraph after Example 12.26.48. $Z_\alpha = S^\circ$ was shown in the proof of Theorem 12.39.7, part 3. Since $Y'$ is regular and isomorphic to $A$ over $U_1 \setminus \{q, q'\}$ (Theorem 12.39.24), $A$ is regular there, so $\alpha(B) \subseteq \{q, q'\}$.

(2) $Z_\alpha = S^\circ$ is irreducible, so it is its own connected component. Its closure $S$ in $V_1$ contains $P \in \alpha(L)$. So $S^\circ$ is a bad component if and only if it meets $\alpha(B)$. If it does, $Z^{\rm bad} = S^\circ$ and $Z^{\rm good} = \emptyset$, so $U_a = U_1 \setminus Z^{\rm good} = U_1$ and $A_a = A$. The set $F = \{q, q'\}$ lies in $Z^{\rm bad}$, it is closed in $U_a$, and it contains $\alpha(B^{\rm bad}) \subseteq \alpha(B)$ by part 1. Theorem 12.39.24 gives the agreement hypothesis. $F$ is finite, so it is closed in $V_1$, and the closure hypothesis holds by the paragraph after Lemma 12.26.43.

(3) In the case of part 2, Lemma 12.26.43 applies. If $S^\circ \cap \alpha(B) = \emptyset$, then no connected component of $Z_\alpha$ meets $\alpha(B)$, and Theorem 12.23.6 applies. In both cases the Construction pairs come from a choice in the wide sense, so the conclusion is K2 in the wide sense, which gives $\mathrm{Fund}_4$ under K1 (Definition 12.23.2 and the paragraph after it). $\square$

So item 9 of Problem 12.26.52 is settled, in every characteristic. We do not know which case of part 3 occurs. That depends on whether $Y$ is regular at its points over $q$, and we did not decide this. For Target T8 nothing changes: Remark 12.26.50 already handles this triple through $V_1' = \mathrm{Bl}_P V_1$.

### Remarks on the construction

**Remark 12.39.26 (characteristic 2).** Nothing changes at $p = 2$. The quadratic form $x y + c^2 - e T$ has $c$ in the radical of its bilinear form when $p = 2$, but the projective quadric $\{x y + c^2 = e T\} \subseteq \mathbb{P}^4$ is still smooth, the affine cone is singular only at its vertex, and $\mathrm{Bl}_z$ is regular (Lemmas 12.39.8 and 12.39.9). The fibres $x y + c^2 = \mu$ of $\varphi$ are singular at the point $(0, 0, \sqrt{\mu})$ when $p = 2$, also for $\mu \ne 0$, but they are still normal, and that is all Lemma 12.39.2 uses. The smooth locus $U_\varphi$ is smaller, since it misses the plane $x = y = 0$, but it still contains $S \setminus \{q\}$, and that is all Lemmas 12.39.3 and 12.39.20 use. Every other step is a polynomial identity over $\mathbb{Z}$ or a computation with fans.

**Remark 12.39.27 (why each factor of $J$ is needed).** The obvious finish after $W_1$ is $\mathrm{NBl}_I W_1$. It does not work, for two reasons. First, the fans of $I$ are not regular. On $\{S, G, z\}$ the ideal $I \sim (S, G^2 z)$ has the single wall $w_S = 2 w_G + w_z$, and the region $w_S \le 2 w_G + w_z$ is a cone with the four rays $(0, 1, 0)$, $(0, 0, 1)$, $(1, 0, 1)$, $(2, 1, 0)$. On $\{S, z, v\}$ the ideal $I \sim (z, S v)$ has the wall $w_z = w_S + w_v$, and the region $w_z \le w_S + w_v$ is the conifold cone with the four rays $(1, 0, 0)$, $(0, 0, 1)$, $(1, 1, 0)$, $(0, 1, 1)$. Second, a repair must map to $Y$, so $M$ must become principal as well (Corollary 12.39.5). On $\{S, G, z\}$ the ideal $M \sim (S, G)(S, G z)$ has the walls $w_S = w_G$ and $w_S = w_G + w_z$, which $I$ does not have. Table 5 compares the candidates on the two triple strata. Each entry follows from the walls by Lemma 12.39.16.

Table 5. Candidates for the last blowup.

| Ideal blown up on $W_1$ | $\{S, G, z\}$: regular? $M$ principal? | $\{S, z, v\}$: regular? $M$ principal? |
|---|---|---|
| $I$ | no, no | no (conifold), yes |
| $\mathfrak{b}_1 I$ | no (conifold), no | no (conifold), yes |
| $I \mathfrak{b}_3$ | no, no | yes, yes |
| $I M$ | yes, yes | no (conifold), yes |
| $J = \mathfrak{b}_1 I \mathfrak{b}_3$ | yes, yes | yes, yes |

For example, $\mathfrak{b}_1 I$ on $\{S, G, z\}$ has the walls $w_S = w_G$ and $w_S = 2 w_G + w_z$, and the region between them is a conifold cone with the rays $(1, 1, 0)$, $(2, 1, 0)$, $(0, 0, 1)$, $(1, 0, 1)$. The candidate $I M$ has the same walls as $J$ on $\{S, G, z\}$, but on $\{S, z, v\}$ it is $(z, S v)^2$ up to a factor, which has the same fan as $(z, S v)$. The factor $\mathfrak{b}_3 \sim (S, z)$ adds the wall $w_z = w_S$, which splits the conifold cone into $C_6$ and $C_7$.

The three kinds of generator of $\mathfrak{b}_3 = (e^4, e^2 g\, \mathfrak{m}, g^3)$ do different jobs.

1. Only the generator $e^3 g$ is redundant on $W_1$ (Proposition 12.39.12). The factor $(x, y, c)$ of $\mathfrak{m}$ is essential. With $e^2 g$ in place of $e^2 g\, \mathfrak{m}$, the ideal $(e^4, e^2 g, g^3)$ is invertible on $V_x$: the quotients of $e^4 = x_1^{12} T_2^4 w^4$, $e^2 g = x_1^{10} T_2^4 w^3$ and $g^3 = x_1^{12} T_2^6 w^3$ by $e^2 g$ are $x_1^2 w$, $1$ and $x_1^2 T_2^2$. Then there is no wall $w_z = w_S$, and the conifold cone on $\{S, z, v\}$ survives. We use $\mathfrak{m}$ rather than $(x, y, c)$ only so that the ideal is the restriction of the global ideal $\mathfrak{b}_3^{\rm gl}$.
2. The conifold cone on $\{S, z, v\}$ is removed by the generators $e^2 g\, \mathfrak{m}$. On $V_x$ they give $x_1^{12} T_2^5 w^3$, and together with $e^4$ the factor $x_1^{12} T_2^4 w^3 (w, T_2)$, that is $(S, z)$. The generator $g^3 = x_1^{12} T_2^6 w^3$ is redundant on $V_x$.
3. The generator $g^3$ is needed for the invertibility of $\mathfrak{b}_3$ on two pieces. On $V_T$, without $g^3$ we get $(e^4, e^2 g\, \mathfrak{m}) \mathcal{O} = T^{12} f_2^3 (x_2, y_2, c_2)$, since $e^4 = T^{12} f_2^4$, $e^2 g x = T^{12} f_2^3 x_2$, $e^3 g = T^{13} f_2^4$ and $f_2 \in (x_2, y_2, c_2)$. On $G$, without $g^3$ we get $g^3 \tau^2 (x, y, c)$, since $e^4 = g^3 \tau^2 \cdot g \tau^2$, $e^2 g x = g^3 \tau^2 x$, $e^3 g = g^3 \tau^2 \cdot g \tau$ and $g \in (x, y, c)$. Neither is invertible along $x_2 = y_2 = c_2 = 0$, respectively $x = y = c = 0$. With $g^3$ both become principal, and $W = W_1$ over these pieces.

### The blowup form

A repair in blowup form is $Y' = \mathrm{Bl}_K Y$ with $V(K) \subseteq f^{-1}(q)$ (Definition 12.32.20). Theorem 12.32.22 and Lemma 12.26.43 need only the projective form, so the next result is not needed for item 9. By Corollary 12.32.14 the morphism $\rho$ is the blowup of some coherent ideal of $Y$, but we do not know one with zero set in the closed fibre (Remark 12.32.27). We can prove the blowup form under a hypothesis on $Y$.

**Proposition 12.39.28 (blowup form under $\mathbb{Q}$-factoriality).** Assume that $Y$ is $\mathbb{Q}$-factorial at the points of $f^{-1}(q)$: for every Weil divisor $D$ on $Y$ some multiple $m D$ with $m > 0$ is Cartier near $f^{-1}(q)$. Then there is a coherent ideal $K \subseteq \mathcal{O}_Y$ with $V(K) \subseteq f^{-1}(q)$ and $W \cong \mathrm{Bl}_K Y$ over $Y$.

Lean: none.

Status: proved here, as an implication. The hypothesis is not known.

*Proof.* Step 1: a relatively anti-ample divisor. The morphism $W_1 \to X_s$ is a composite of three blowups, along $(e, g)$, $\mathfrak{m}_z$ and $\mathfrak{m}_v$. For each of them the inverse image of the center is an invertible ideal $\mathcal{O}(-E_i)$ that is ample relative to that blowup. By [EGA2, 4.6.13 (ii)], if $\mathcal{L}$ is ample relative to $X'' \to X'$ and $\mathcal{N}$ is ample relative to $X' \to X$, with $X$ quasi-compact, then $\mathcal{L} \otimes \mathcal{N}^{\otimes n}$ (with $\mathcal{N}$ pulled back) is ample relative to $X'' \to X$ for $n$ large. Applying this twice gives an effective Cartier divisor $H_1$ on $W_1$, a positive combination of the pullbacks of the $E_i$, with $\mathcal{O}(-H_1)$ ample relative to $W_1 \to X_s$. On $\mathrm{Bl}_J W_1$ the ideal $J \mathcal{O}$ is invertible and ample relative to $W_1$, and its pullback to the finite normalization $W$ stays relatively ample [Har, Chapter III, Exercise 5.7 (d)]. So $J \mathcal{O}_W = \mathcal{O}_W(-E_J)$, and by [EGA2, 4.6.13 (ii)] again $H = E_J + n \nu^* H_1$, with $\nu \colon W \to W_1$ and $n$ large, is an effective Cartier divisor with $\mathcal{O}_W(-H)$ ample relative to $\lambda$. All the centers lie over $S$, and $V(J) = S$, so $H$ lies over $S$. A line bundle that is ample relative to $\lambda = f \circ \rho$ is ample relative to $\rho$ [EGA2, 4.6.13 (v)].

Step 2: the divisor $F$. Since $\rho$ is an isomorphism over $Y^*$, the restriction of $H$ to $\rho^{-1}(Y^*)$ is a divisor on $Y^*$. Let $H_Y$ be its closure in $Y$, a Weil divisor on the normal scheme $Y$. It is Cartier on the regular scheme $Y^*$, and by the hypothesis some multiple is Cartier near $f^{-1}(q)$. These open sets cover $Y$, so there is $m > 0$ with $m H_Y$ Cartier. Put $F = m H - \rho^*(m H_Y)$, a Cartier divisor on $W$. Over $Y^*$ it is $0$, so $\mathrm{Supp}\, F \subseteq \rho^{-1}(f^{-1}(q))$. The bundle $\mathcal{O}_W(-F) = \mathcal{O}_W(-mH) \otimes \rho^* \mathcal{O}_Y(m H_Y)$ is ample relative to $\rho$, because the second factor is pulled back from $Y$. As Weil divisors, $\rho_* F = m (\rho_* H - H_Y)$. Every component of $H$ that meets $\rho^{-1}(Y^*)$ maps birationally onto a component of $H_Y$ with the same coefficient, and the other components of $H$ either map to sets of codimension at least 2 or map onto divisors of $Y$ in $f^{-1}(q)$. So $\rho_* F \ge 0$. It need not be $0$, because we do not know that $f^{-1}(q)$ contains no divisor of $Y$.

Step 3: $F \ge 0$. This is the negativity lemma in our setting, and we prove it directly. Suppose not. Since $W$ is regular, $F$ is a Weil divisor, and some prime divisor $E$ of $W$ has $\mathrm{ord}_E F < 0$. Let $U \subseteq Y$ be an affine open set that contains the generic point of $\rho(E)$. Since $\mathcal{O}_W(-F)$ is ample on $\rho^{-1}(U)$, the sheaf $\mathcal{O}_W(-nF)$ is generated by its global sections on $\rho^{-1}(U)$ for $n$ large [Har, Chapter II, Section 7, the definition of an ample sheaf]. So there is a section $\phi$ of $\mathcal{O}_W(-nF)$ on $\rho^{-1}(U)$ that generates it at the generic point of $E$. As a rational function, $\phi$ satisfies $\mathrm{div}_W \phi \ge n F$ on $\rho^{-1}(U)$, with $\mathrm{ord}_E \phi = n\, \mathrm{ord}_E F < 0$. Push forward to $U$. For a rational function, $\mathrm{div}_Y \phi = \rho_* \mathrm{div}_W \phi$, because each prime divisor of $Y$ is the image of exactly one prime divisor of $W$, its strict transform, with the same local ring. So $\mathrm{div}_Y \phi \ge n \rho_* F \ge 0$ on $U$. Since $Y$ is normal, $\phi$ is a regular function on $U$ [Mat, Theorem 11.5]. Then $\rho^* \phi$ is regular on $\rho^{-1}(U)$, so $\mathrm{ord}_E \phi \ge 0$, a contradiction. So $F \ge 0$. The argument uses no hypothesis on the characteristic.

Step 4: the ideal. Since $F \ge 0$, $\mathcal{O}_W(-F) \subseteq \mathcal{O}_W$ is an invertible ideal that is ample relative to $\rho$. Since $Y$ is normal and $\rho$ is proper and birational, $\rho_* \mathcal{O}_W = \mathcal{O}_Y$. Put $K_n = \rho_* \mathcal{O}_W(-nF) \subseteq \mathcal{O}_Y$. As in the proof of [Har, Chapter II, Theorem 7.17], for $n$ large the graded algebra $\bigoplus_d \rho_* \mathcal{O}_W(-ndF)$ is generated in degree 1, so it equals $\bigoplus_d K_n^d$, and $W \cong \operatorname{Proj} \bigoplus_d K_n^d = \mathrm{Bl}_{K_n} Y$. Off the closed set $\rho(\mathrm{Supp}\, F)$ we have $K_n = \mathcal{O}_Y$. So $V(K_n) \subseteq \rho(\mathrm{Supp}\, F) \subseteq f^{-1}(q)$. Put $K = K_n$. $\square$

We do not know whether $Y$ is $\mathbb{Q}$-factorial along $f^{-1}(q)$. This is the only missing input for the blowup form.

**Remark 12.39.29 (computer checks).** The proofs in this section are by hand. They were also checked by computer, in two independent ways. The scripts of the research note (in `plans/scripts/t2-item9` of the project) run $114 + 48 + 359 + 9 + 11 = 541$ checks, over $\mathbb{Q}$ and over $\mathbb{F}_p$ for $p = 2, 3, 5, 7, 11$. They cover the primes and the intersections of Lemma 12.39.3 by elimination, the identities of Lemma 12.39.4, the charts of Lemmas 12.39.8 to 12.39.10, all entries of Table 2 as exact identities over $\mathbb{Z}$, the fans of Proposition 12.39.17 on every stratum of every piece, the covers of $R_c$ and $V_c$, the fans of Lemma 12.39.19, and Table 5. The referee recomputed every chart from the blowups, by substitution and elimination and without the authors' formulas or code, and ran 487 checks over $\mathbb{Q}$, $\mathbb{F}_2$ and $\mathbb{F}_3$. These include the ideal equalities of Table 2 on all 13 pieces, the toric charts of all seven cones of Tables 3 and 4 on the eight pieces of the two triple types, and negative controls: a wrong exponent in Table 2 is rejected, and on $V_x$ the other subdivision of the conifold cone leaves $J$ non-principal. The cover of $W_1$ by the 13 pieces was checked by hand only (Lemma 12.39.11). No Lean was run.

**Problem 12.39.30 (what is open).**

1. Whether the repair $\rho$ can be chosen in blowup form. By Proposition 12.39.28 it is enough that $Y$ is $\mathbb{Q}$-factorial along $f^{-1}(q)$. Solved: Theorem 12.44.10 proves that $\rho$ itself is in blowup form, without this hypothesis.
2. Whether $Y$ is regular at its points over $q$, that is, which case of Corollary 12.39.25, part 3, occurs.
3. Whether the method of this section, a blowup of the surface, point blowups that make the pair toroidal, and one normalized blowup of a product of ideals adapted to both $I$ and the comparison ideal, gives repairs for the germs of item 3 of Problem 12.26.52, where $S$ has a $D_4$, $E_6$ or $E_8$ point. Status: Section 12.43 gives a repair in blowup form for these germs by a toric construction (Theorem 12.43.10 and Corollary 12.43.11), and shows that the method of this section does not work at $E_6$ and $E_8$ (Theorem 12.43.20).

Lean: none.

Status: part 1 is solved in Section 12.44. Part 3 is answered in Section 12.43, for the germs of type $D_4$, $E_6$ and $E_8$ over an algebraically closed field. Part 2 is open.

### Exercises

1. Show that the quadric cone $\{x y + c^2 = 0\} \subseteq \mathbb{P}^3$ is singular only at $[0:0:0:1]$, also in characteristic 2. Hint: in characteristic 2 the gradient is $(y, x, 0, 0)$, and the equation then gives $c^2 = 0$.
2. Check the three entries of $\mathfrak{b}_3$ on $V_x$ in Remark 12.39.27: substitute the charts of Lemmas 12.39.9 and 12.39.10 into $e^4$, $e^2 g x$ and $g^3$. Hint: in $R_T$ we have $e = T f$ and $g = T^2 f$ up to a unit.
3. Find the rays of the normal fan of $(u^2, v)(u^3, v^2)$ and show that it is not regular. Hint: the rays are $(1, 0)$, $(1, 2)$, $(2, 3)$, $(0, 1)$, and the cone $\mathrm{cone}((1, 0), (1, 2))$ has determinant 2.
4. Show that the region $w_S \le 2 w_G + w_z$ of $\mathbb{R}^3_{\ge 0}$ is the cone with the rays $(0, 1, 0)$, $(0, 0, 1)$, $(1, 0, 1)$, $(2, 1, 0)$, and that it is not simplicial. Hint: it has four rays in dimension 3.
5. Let $\rho \colon W \to Y$ be a proper birational morphism of integral schemes with $Y$ normal and Noetherian. Show that $\rho_* \mathcal{O}_W = \mathcal{O}_Y$. Hint: a section of $\rho_* \mathcal{O}_W$ over an affine $U$ is a rational function that is integral over $\mathcal{O}(U)$, because $\rho_* \mathcal{O}_W$ is coherent.
6. In the proof of Theorem 12.39.23, show that the swap $a \leftrightarrow d$ preserves $F$, $e$, $g$ and $P$, and exchanges $q$ and $q'$. Hint: $g = x_0 (b + c) + c^2$ does not involve $a$ or $d$.
7. In Corollary 12.39.25, explain why the closure hypothesis of Lemma 12.26.43 would fail for $F = S^\circ$. Hint: the closure of $S^\circ$ in $V_1$ contains $P$, and see Remark 12.26.50.

### What this section does not prove

- It does not prove $\mathrm{RelPrinc}_{4, \rm closed}(k)$. It repairs two explicit inputs.
- It does not prove that the repair can be chosen in blowup form. Proposition 12.39.28 proves this only under the hypothesis that $Y$ is $\mathbb{Q}$-factorial along $f^{-1}(q)$, which we do not know. Section 12.44 proves the blowup form without this hypothesis.
- It does not decide whether $Y$ is regular at its points over $q$, so it does not decide which case of Corollary 12.39.25, part 3, occurs.
- It does not prove K1, and the conclusion K2 of Corollary 12.39.25 is conditional on K1, as in Lemma 12.26.43.
- It does not treat the germs of item 3 of Problem 12.26.52, where $S$ has a $D_4$, $E_6$ or $E_8$ point.
- It does not prove a general method. The choice of the ideal $J$ was found by trial, and Remark 12.39.27 explains only why it works here.

### Status

- Lemmas 12.39.1 to 12.39.4, Corollary 12.39.5, Lemmas 12.39.8 to 12.39.11, Propositions 12.39.12 and 12.39.14, Lemmas 12.39.15 and 12.39.16, Proposition 12.39.17, Corollary 12.39.18, Lemmas 12.39.19 and 12.39.20, Propositions 12.39.21 and 12.39.22, and Theorems 12.39.7, 12.39.23 and 12.39.24 are proved here by hand, over every field and in every characteristic. Lemma 12.39.15 uses standard facts on completion and on normalized blowups of monomial ideals [KKMS, Chapter I].
- Corollary 12.39.25 is proved here. Part 3 uses K1, as Lemma 12.26.43 and Theorem 12.23.6 do, and $k$ is algebraically closed as in Section 12.26.
- Proposition 12.39.28 is proved here as an implication. Its hypothesis is open. Problem 12.39.30, part 1, is solved in Section 12.44 (Theorem 12.44.10). Part 3 is answered in Section 12.43 for the germs of type $D_4$, $E_6$ and $E_8$ (Corollary 12.43.11). Part 2 is open.
- The computations were checked by computer in two independent ways (Remark 12.39.29). No proof depends on a computer, and no Lean was run.
- The results come from a research note of this project and from a referee report on it, with verdict "safe with fixes". While we wrote this section we made these corrections. (1) We take $I = \mathcal{O}$ in Step 1, as in Proposition 12.26.32, part 1. (2) We prove that $W$ also repairs the input given by the Step 3 ideal $\mathcal{K}$ (Theorem 12.39.7, part 3). (3) We prove that $v$ is intrinsic, so that the swap $a \leftrightarrow d$ carries it to $v'$ (the paragraph before Lemma 12.39.10). (4) The conclusion of Corollary 12.39.25 is K2 in the wide sense, the equality $Z^{\rm bad} = S^\circ$ and $U_a = U_1$ is proved from $\alpha(L) = \{P\}$, and the hypotheses on the field and on K1 are those of Lemma 12.26.43. (5) The note said that the factor $(x, y, c)$ of $\mathfrak{b}_3$ is redundant. Only $e^3 g$ is redundant, the conifold on $\{S, z, v\}$ is removed by the generators $e^2 g\, \mathfrak{m}$ and not by $g^3$, and $g^3$ is needed for invertibility on $V_T$ and on $G$ (Remark 12.39.27). (6) In Proposition 12.39.28 the push-forward satisfies $\rho_* F \ge 0$, not $\rho_* F = 0$. We replace the negativity lemma by a direct proof that works in every characteristic, and we drop a claim that $Y$ is singular along $f^{-1}(q)$. (7) We renamed the factors of $J$ to $\mathfrak{b}_1$, $\mathfrak{b}_3$, to avoid a clash with the kernels K1 and K2.

### Notes and references

The repair is built in the way one resolves a toroidal pair. First one blows up the surface and two points, until the pair is toroidal along the exceptional divisors. Then one normalized blowup of a product of ideals makes everything monomial and regular at once. The only choice is the ideal $J$, and it must serve two ideals: $I$, which must become invertible, and the comparison ideal $M$, which must become invertible so that $W$ maps to $Y$.

- [EGA2] A. Grothendieck, Éléments de géométrie algébrique II, Publ. Math. IHÉS 8 (1961). Used: 4.6.13 (ii) and (v) (relative ampleness under composition), in Proposition 12.39.28, and 5.5.5 (blowups and finite morphisms are projective, and composites of projective morphisms), throughout.
- [EGA4] A. Grothendieck, Éléments de géométrie algébrique IV, Publ. Math. IHÉS 24 (1965). Used: 6.8.3 (regular morphisms and normality), in Lemma 12.39.15.
- [Har] R. Hartshorne, Algebraic Geometry, Springer (1977). Used: Chapter II, Exercise 3.8 (normalization), Section 7 (ample sheaves), Proposition 7.14 and Theorem 7.17 (blowups and the universal property), and Chapter III, Exercise 5.7 (d) (pullback of an ample sheaf by a finite morphism).
- [KKMS] G. Kempf, F. Knudsen, D. Mumford and B. Saint-Donat, Toroidal Embeddings I, Lecture Notes in Mathematics 339, Springer (1973). Used: Chapter I (normalized blowups of monomial ideals are the toric varieties of normal fans), in Lemma 12.39.15.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press (1986). Used: Theorem 11.5 (a normal Noetherian domain is the intersection of its localizations at height 1 primes), Theorems 23.1, 23.7 and 23.8 and the Corollary to Theorem 23.9 (flatness, regularity and normality under flat maps, and Serre's criterion), and Theorem 29.7 (the structure of complete regular local rings).
- [Stacks] The Stacks project. Used: Tag 0805 (blowing up commutes with flat base change) and Tag 03GV (normalization commutes with smooth base change).
