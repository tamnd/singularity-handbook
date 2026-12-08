---
title: Valid loci are closed; interiors
nodes: [SG0V10090K, SG0V10090M, SG0V10090N, SG0V10090P, SG0V10090Q]
sources: []
status: drafted
drafted_by: writer
reviewed_by: []
---
## Valid loci are closed; interiors

The patching argument of Chapter 10 needs to know the shape of the set of points at which a given model controls a given ideal. One would like these sets to be open, so that a model that works at a point also works near it. They are not. The centre of a point is the source of the trouble: whether $I$ controls $J$ at $w$ is decided at the centre of $w$ on $X_I$, the condition at the centre is open in the Zariski topology, and by the anticontinuity of reduction (Proposition 7.3.8) the tube of a Zariski open set is closed in the link. This section proves that the valid locus of a model is closed and shows by an example that it need not be open (Proposition 9.4.2). It then gives the criterion for interior points that the later chapters use (Lemma 9.4.4), and shows that the set where $I$ controls $J$ depends only on the function $w \mapsto \lvert J\rvert_w$ on the link (Proposition 9.4.5). This last fact is what allows Chapter 10 to speak of a model seeing a function rather than an ideal. The section ends with a computation on E6 of a visible set and of its interior (Example 9.4.6).

We keep the setting of Section 9.2: $(X, \pi)$ is a boundary pair over an F-finite field $k$ with $\pi$ invertible, $\mathcal L = \mathcal L(X, \pi)$, and for an admissible ideal $I$ we write $X_I = \operatorname{Bl}^\nu_IX$, a model of $(X, \pi)$.

### Valid loci and visible sets

**Definition 9.4.1 (valid locus, visible set).** Let $I$ and $J$ be admissible ideals. The *valid locus* of $I$ and the *visible set* of $J$ from $I$ are
$$\mathrm{Val}(I) = \{w \in \mathcal L : I \rhd_w \mathcal O_X\}, \qquad \mathrm{Vis}_I(J) = \{w \in \mathcal L : I \rhd_w J\}.$$
For a subset $S \subseteq \mathcal L$ we write $S^\circ$ for its interior in $\mathcal L$.

Node: SG0V10090K · Lean: `Singularity.validLocus`

Lean: the valid locus is `Singularity.validLocus` and the visible set is `Singularity.visibleSet`, with $\mathrm{Vis}_I(\mathcal O_X) = \mathrm{Val}(I)$ and $\mathrm{Vis}_I(J) \subseteq \mathrm{Val}(I)$ as `Singularity.visibleSet_top` and `Singularity.visibleSet_subset_validLocus`.

By Proposition 9.2.5(4), $\mathrm{Val}(I)$ is the set of points whose centre on $X_I$ is log regular, and $\mathrm{Val}(I) = \mathrm{Vis}_I(\mathcal O_X)$. By Proposition 9.2.5(5), $\mathrm{Vis}_I(J) \subseteq \mathrm{Val}(I)$ for every admissible $J$: a model sees nothing at a point where it is not log regular. The words come from the patching argument, where a model is "valid" where it can be used at all, and "sees" an ideal where it has done all the work that the ideal needs.

*Example.* On E6, $(X, \pi) = (\mathbb A^2, (xy))$, every point of $\mathbb A^2$ is an snc point for $xy$ (Proposition 6.3.4), so $\mathrm{Val}(\mathcal O) = \mathcal L$. For $J = (x^2, y^3)$ the example at the end of Section 9.3 shows that $\mathcal O \rhd_w J$ for every $w$, so $\mathrm{Vis}_{\mathcal O}(J) = \mathcal L$. For $(X, \pi) = (\mathbb A^2, (x))$ and $J = (x, y)$ we get $\mathrm{Vis}_{\mathcal O}(J) = \{w : \lvert y\rvert_w = 1\}$. At a point $w$ centred at the origin, $\tau(y) = y + Y$ has the coefficient $1$, so $\mathrm{Tc}(J) = R$ and $\lvert\mathrm{Tc}(J)\rvert_w = 1 > \lvert J\rvert_w$, as in the non-example after Definition 9.2.3. At the other points of $\mathcal L$, which are centred on $V(x)$ away from the origin and have $\lvert y\rvert_w = 1$, the ideal $J$ is the unit ideal at the centre and $\mathrm{Tc}(J) = J$.

*Non-example.* A valid locus is not determined by the centre on $X$. In Example 9.3.4, on $(\mathbb A^2, (x))$ with $I' = (x, y^2)$, the two points with $\lvert x\rvert = e^{-1}$ and $\lvert y\rvert = e^{-3/4}$, respectively $\lvert y\rvert = e^{-1/2}$, are both centred at the origin of $\mathbb A^2$; the first is not in $\mathrm{Val}(I')$ and the second is. Exercise 9.7.6 computes $\mathrm{Val}(I')$.

**Proposition 9.4.2 (valid loci are closed and need not be open).** Let $I$ be admissible, and let $U \subseteq X_I$ be the set of points at which $X_I$ is log regular for $\pi\mathcal O_{X_I}$.

(a) $U$ is open in $X_I$, $\mathrm{Val}(I) = \operatorname{red}_{X_I}^{-1}(U)$, and $\mathrm{Val}(I)$ is closed in $\mathcal L$.

(b) $\mathrm{Val}(I)$ need not be open in $\mathcal L$. For $(X, \pi) = (\mathbb A^2, (xy(x + y)))$ and $I = \mathcal O$, the set $\mathrm{Val}(\mathcal O)$ is the set of points of $\mathcal L$ not centred at the origin, and the point $w_0 = e^{-\operatorname{ord}_x}$, centred at the generic point of the line $V(x)$, lies in $\mathrm{Val}(\mathcal O)$ but not in its interior.

Node: SG0V10090M · Lean: none

Lean: part (a), given `Singularity.KatoChartNear` (Appendix A.3.2) and `Singularity.LogPBasisAt` (Step 2 of the proof of Theorem 9.1.4): $U$ is open, `Singularity.isOpen_logRegularLocus_comap`, $\mathrm{Val}(I) = \operatorname{red}_{X_I}^{-1}(U)$, `Singularity.validLocus_eq_setOf_liesOver`, and $\mathrm{Val}(I)$ is closed, `Singularity.isClosed_validLocus`. Part (b) is not in Lean.

*Proof.* (a) The scheme $X_I$ is normal, integral and of finite type over $k$, so $U$ is open by Proposition 9.1.2(a). By Proposition 9.2.5(4), $w \in \mathrm{Val}(I)$ if and only if the local ring of $\operatorname{red}_{X_I}(w)$ is log regular, that is, $\operatorname{red}_{X_I}(w) \in U$. The tube of the open set $U$ is closed in $\mathcal L$ by Proposition 7.3.8(2), applied to the model $X_I \to X$.

(b) The pair $(\mathbb A^2, (xy(x + y)))$ is a boundary pair, and $\pi$ is invertible. We determine the log regular locus $U$ of $\mathbb A^2$.

*Points other than the origin.* Let $z \in \mathbb A^2$ be a point other than the origin. The three lines $V(x)$, $V(y)$, $V(x + y)$ meet only at the origin, so near $z$ the boundary $V(\pi)$ is empty or one of the three lines, which is regular. So $z$ is an snc point by Proposition 6.3.4, and $z \in U$.

*The origin.* Let $R = k[x, y]_{(x,y)}$ and suppose that $(Q, e)$ is a chart of $R$ for $\pi R$, of rank $r$. The ring $R$ is a unique factorization domain, and $x$, $y$, $x + y$ are pairwise non-associate primes of $R$. For $a \in Q$ the element $e^a$ lies in $R$ and $V(e^a) \subseteq V(\pi R)$ (the remark after Definition 9.1.1), so $e^a = u_a\,x^{\ell_1(a)}y^{\ell_2(a)}(x + y)^{\ell_3(a)}$ with $u_a \in R^\times$ and $\ell_j(a) \ge 0$. Here $\ell_j(a)$ is the order of $e^a$ along the $j$-th line, so $\ell = (\ell_1, \ell_2, \ell_3)$ extends to a group homomorphism $Q^{\mathrm{gp}} \to \mathbb Z^3$. Condition 3 of Definition 9.1.1 says that $e^{a_0}$ and $xy(x + y)$ have the same radical, so $\ell_j(a_0) > 0$ for $j = 1, 2, 3$. By condition 2, $r = \dim R - \dim R/I_Q \in \{0, 1, 2\}$. We rule out each value.

If $r = 0$, then $Q = 0$, $e^{a_0} = 1$, and condition 3 fails, because $\pi R \subseteq \mathfrak m_R$.

If $r = 1$, then $Q$ is a saturated submonoid of $\mathbb Z$ without units and with group $\mathbb Z$, so $Q = \mathbb N$, and $I_Q = (e_1)$ with $e_1 = e^1$. Since $a_0 = n \cdot 1$ for some $n \ge 1$, every $\ell_j(1)$ is positive, so $e_1 \in (xy(x + y)) \subseteq \mathfrak m_R^3$. Then the maximal ideal of $R/(e_1)$ needs $\dim_k\mathfrak m_R/(\mathfrak m_R^2 + e_1R) = 2$ generators, while $R/(e_1)$ has dimension $1$; so $R/(e_1)$ is not regular, against condition 2.

If $r = 2$, then $R/I_Q$ is regular of dimension $0$, a field, and $I_Q = \mathfrak m_R$. The ideal $I_Q$ is generated by the elements $e^{q}$ for generators $q$ of $Q$, so by Nakayama's lemma two of them, $e^b$ and $e^c$, have linearly independent images in the two dimensional space $\mathfrak m_R/\mathfrak m_R^2$. An element $u\,x^{l_1}y^{l_2}(x + y)^{l_3}$ with $u$ a unit lies outside $\mathfrak m_R^2$ only if $l_1 + l_2 + l_3 = 1$, so $e^b$ and $e^c$ are units times two of the three elements $x$, $y$, $x + y$, and they are not units times the same one, because their images are independent. So $\ell(b)$ and $\ell(c)$ are two different standard basis vectors of $\mathbb Z^3$. They are linearly independent, so $b$ and $c$ span $Q^{\mathrm{gp}} \otimes \mathbb Q$, which has dimension $2$, and $\ell(Q^{\mathrm{gp}})$ lies in the span of these two basis vectors. Then one coordinate of $\ell(a_0)$ is zero, against $\ell_j(a_0) > 0$ for all $j$.

So the origin is not log regular, $U = \mathbb A^2 \setminus \{0\}$, and by (a), $\mathrm{Val}(\mathcal O)$ is the set of points of $\mathcal L$ not centred at the origin. By Proposition 7.3.8(1) its complement, the tube of the origin, is $\{w : \lvert x\rvert_w < 1, \lvert y\rvert_w < 1\}$.

*A sequence leaving the valid locus.* For $0 \le b \le 1/3$ let $w_b$ be the monomial point in $(x, y)$ with $\lvert y\rvert = e^{-b}$ and $\lvert x\rvert = e^{-(1 - 2b)}$, that is, $\lvert\sum c_{ij}x^iy^j\rvert_{w_b} = \max\{e^{-(1 - 2b)i - bj} : c_{ij} \ne 0\}$ (Example 7.1.7). Since $b \le 1 - 2b$, the largest monomial of $x + y$ is $y$, so $\lvert x + y\rvert_{w_b} = e^{-b}$, and
$$\lvert xy(x + y)\rvert_{w_b} = e^{-(1 - 2b) - b - b} = e^{-1}.$$
So $w_b \in \mathcal L$. For $b > 0$ both $\lvert x\rvert_{w_b}$ and $\lvert y\rvert_{w_b}$ are less than $1$, so $w_b$ is centred at the origin and $w_b \notin \mathrm{Val}(\mathcal O)$. For $b = 0$ we get $\lvert f\rvert_{w_0} = e^{-\operatorname{ord}_xf}$, with centre $\{f : \lvert f\rvert_{w_0} < 1\} = (x)$, the generic point of $V(x)$, so $w_0 \in \mathrm{Val}(\mathcal O)$. For each polynomial $f$, the map $b \mapsto \lvert f\rvert_{w_b}$ is a maximum of finitely many continuous functions of $b$, hence continuous, so $\lvert f\rvert_{w_b} \to \lvert f\rvert_{w_0}$ as $b \to 0$; by Proposition 7.3.4(1) this means $w_b \to w_0$ in $\mathcal L$. So every neighbourhood of $w_0$ contains points outside $\mathrm{Val}(\mathcal O)$, and $w_0$ is not an interior point. $\square$

The boundary at the origin in (b) consists of three regular branches through a regular point, and the proof shows that no chart can account for them; the non-examples after Definition 9.1.1 show two other ways in which a surface point fails to be log regular, one branch through a singular point and a cusp. Nothing is wrong with the points $w_b$ themselves: the blowup of the origin separates the three lines, and on it every point of the link is centred at an snc point. Proposition 9.4.2 says that this cannot be seen from $\mathcal O$ by looking near $w_0$: the bad points $w_b$ accumulate at a good point.

**Figure 9.4.1 (a valid locus that is not open).** The link of $(\mathbb A^2, xy(x + y))$ drawn as a tripod. The centre of the tripod is the point $e^{-\operatorname{ord}_0/3}$, which is $w_{1/3}$. Three legs leave it, ending at the three points $e^{-\operatorname{ord}_x}$, $e^{-\operatorname{ord}_y}$ and $e^{-\operatorname{ord}_{x+y}}$ centred at the generic points of the three lines; the leg towards $e^{-\operatorname{ord}_x} = w_0$ is the segment $\{w_b : 0 \le b \le 1/3\}$. At each endpoint hangs a broom of segments, one for each closed point of the corresponding line other than the origin, made of the points centred at that closed point. The tube of the origin (the tripod minus its three endpoints, together with all branches attached to it away from the endpoints) is drawn hollow, and $\mathrm{Val}(\mathcal O)$ (the three endpoints and their brooms) solid. Arrows mark the points $w_b$ moving along the leg towards $w_0$ as $b \to 0$.

### The interior criterion

The complement of a valid locus is open, and so are the tubes of closed sets. The latter give the interior points that the patching argument uses.

**Lemma 9.4.3 (tubes of closed sets are open).** Let $I$ be admissible, $Z \subseteq X_I$ a closed subset, and $I_Z$ a coherent ideal on $X_I$ with $V(I_Z) = Z$. Then
$$\operatorname{red}_{X_I}^{-1}(Z) = \{w \in \mathcal L : \lvert I_Z\rvert_w < 1\},$$
where $\lvert I_Z\rvert_w$ is computed on $X_I$, and this set is open in $\mathcal L$.

Node: SG0V10090N · Lean: `Singularity.isOpen_setOf_liesOver_idealNorm_lt_one`

Lean: `Singularity.isOpen_setOf_liesOver_idealNorm_lt_one`, with the equality $\operatorname{red}_{X_I}^{-1}(Z) = \{w : \lvert I_Z\rvert_w < 1\}$ as `Singularity.setOf_liesOver_centre_mem_support_eq` and the openness of the tube of a closed set as `Singularity.isOpen_setOf_liesOver_centre_mem_of_isNormalizedBlowup`.

*Proof.* This is Proposition 7.3.8(1) for the model $X_I \to X$. $\square$

**Lemma 9.4.4 (interior criterion).** Let $I$ and $J$ be admissible, and let $Z \subseteq X_I$ be a closed subset such that, at every point $z \in Z$, the local ring $\mathcal O_{X_I,z}$ is log regular and $J\mathcal O_{X_I,z}$ is generated by boundary sections. Then
$$\operatorname{red}_{X_I}^{-1}(Z) \subseteq \mathrm{Vis}_I(J)^\circ.$$

Node: SG0V10090P · Lean: `Singularity.setOf_liesOver_centre_mem_subset_interior_visibleSet`

Lean: `Singularity.setOf_liesOver_centre_mem_subset_interior_visibleSet`, given `Singularity.KatoBoundarySections` and `Singularity.LogPBasisAt`, which are not proved, without $J$ admissible.

*Proof.* Let $w \in \operatorname{red}_{X_I}^{-1}(Z)$, and let $R$ be the local ring of its centre $z \in Z$. Then $R$ is log regular and $JR$ is generated by boundary sections, so $I \rhd_w J$ by Lemma 9.3.1(i). Hence the tube of $Z$ lies in $\mathrm{Vis}_I(J)$. It is open by Lemma 9.4.3, so it lies in the interior. $\square$

The typical use takes for $Z$ the closure of the centre $x$ of a point $w$ on $X_I$. If $x$ is a closed point, the hypothesis is a condition at $x$ alone. If not, it is a condition at every specialization of $x$, and it can fail even though it holds at $x$: in Proposition 9.4.2(b), $\mathcal O$ is log regular at the generic point of $V(x)$, which is the centre of $w_0$, but not at the origin, which lies in its closure, and $w_0$ is not an interior point of $\mathrm{Val}(\mathcal O)$.

The set $U_J$ of points $z$ of $X_I$ at which $X_I$ is log regular and $J$ is generated by boundary sections is open in $X_I$. Indeed, let $x \in U_J$ with a chart $(Q, e)$, and let $J\mathcal O_{X_I,x}$ be generated by $e^{q_1}, \dots, e^{q_n}$ with $q_i \in Q$ (units can be dropped from generators). Near $x$, the $e^{q_i}$ are sections of $J\mathcal O_{X_I}$ that generate it, by coherence, and $V(e^{q_i}) \subseteq V(\pi\mathcal O_{X_I})$ because $e^{q_i}$ divides a power of $e^{a_0}$; by Proposition 9.1.2(a) the points near $x$ are log regular, and by Lemma 9.1.8 each $e^{q_i}$ is a boundary section there. The tube of $U_J$ is contained in $\mathrm{Vis}_I(J)$ by Lemma 9.3.1(i), but it is closed by Proposition 7.3.8(2), not open. Lemma 9.4.4 asks instead for a closed set inside $U_J$.

The criterion is sufficient and not necessary. In Example 9.4.6 below, the points of $\mathrm{Vis}_{\mathcal O}(J)^\circ$ centred at the origin form a nonempty set, although $J$ is not generated by boundary sections at the origin.

### Control depends only on values on the link

**Proposition 9.4.5 (control depends only on the norm function).** Let $I$, $J$ and $J'$ be admissible ideals with $\lvert J\rvert_w = \lvert J'\rvert_w$ for every $w \in \mathcal L$. Then $\mathrm{Vis}_I(J) = \mathrm{Vis}_I(J')$.

Node: SG0V10090Q · Lean: `Singularity.GaussPointOnLink.visibleSet_eq_of_idealNorm_eq`

Lean: for the Gauss point on the link, `Singularity.GaussPointOnLink.visibleSet_eq_of_idealNorm_eq`, without $J$ and $J'$ admissible. `Singularity.GaussPointOnLink.ofLogPBasisAt` constructs the Gauss point from `Singularity.KatoBoundarySections` and `Singularity.LogPBasisAt`, which are not proved. The visible sets of functions are `Singularity.GaussPointOnLink.visibleSet_pow`, `Singularity.GaussPointOnLink.visibleSet_eq_of_idealNorm_pow_eq`, `Singularity.GaussPointOnLink.visibleSet_mul` and `Singularity.GaussPointOnLink.visibleSet_inter_subset_sup`.

*Proof.* Let $w \in \mathrm{Vis}_I(J)$. By Proposition 9.2.4 the centre of $w$ on $X_I$ is log regular and $\lvert J\rvert_{\eta_I(w)} = \lvert J\rvert_w$. The Gauss point $\eta_I(w)$ is a point of $\mathcal L$ by Proposition 9.2.2(3), so the hypothesis applies at $\eta_I(w)$ as well as at $w$, and
$$\lvert J'\rvert_{\eta_I(w)} = \lvert J\rvert_{\eta_I(w)} = \lvert J\rvert_w = \lvert J'\rvert_w.$$
By Proposition 9.2.4 again, $w \in \mathrm{Vis}_I(J')$. By symmetry the two sets are equal. $\square$

The proof uses the hypothesis at two points only, $w$ and $\eta_I(w)$. The second is in general a different point of the link (Example 9.2.6), and it is the reason why the hypothesis is on the whole of $\mathcal L$: control of $J$ at $w$ is not determined by $\lvert J\rvert_w$ alone (Example 9.5.4).

*Remark (integral closure).* For admissible $J$ and $J'$, the hypothesis of Proposition 9.4.5 holds if and only if $J$ and $J'$ have the same integral closure. If $f \in \bar J$, with $f^N + a_1f^{N-1} + \dots + a_N = 0$ and $a_i \in J^i$ (Definition 6.2.1), then for every $w$ some term satisfies $\lvert f\rvert_w^N \le \lvert a_i\rvert_w\lvert f\rvert_w^{N-i} \le \lvert J\rvert_w^i\lvert f\rvert_w^{N-i}$, so $\lvert f\rvert_w \le \lvert J\rvert_w$ and $\lvert\bar J\rvert_w = \lvert J\rvert_w$; so ideals with the same integral closure have the same values. Conversely, let $v$ be a discrete valuation of $K$ that dominates the local ring of a point $x \in X$. If $x \notin V(\pi)$, then $J_x = J'_x = \mathcal O_{X,x}$, since $V(J) \cup V(J') \subseteq V(\pi)$, and $v(J_x) = v(J'_x) = 0$. If $x \in V(\pi)$, then $v(\pi_x) > 0$, and $f \mapsto e^{-v(f)/v(\pi_x)}$ is a point $w$ of $X^\beth$ centred at $x$ with $\lvert\pi\rvert_w = e^{-1}$ (Proposition 7.1.4), so $w \in \mathcal L$, and $\lvert J\rvert_w = \lvert J'\rvert_w$ gives $v(J_x) = v(J'_x)$. By Corollary 6.2.7, $\bar J = \bar J'$. Proposition 9.4.5 can therefore be read as $\mathrm{Vis}_I(J) = \mathrm{Vis}_I(\bar J)$. The proof above does not need this.

*Visible sets of functions.* Proposition 9.4.5 lets us attach visible sets to functions on the link. For an admissible $J$ write $\lambda_J = \log\lvert J\rvert$, a continuous function $\mathcal L \to (-\infty, 0]$ (Proposition 7.3.4(3)), and for a positive rational number $q = m/n$ put
$$\mathrm{Vis}_I(q\lambda_J) = \mathrm{Vis}_I(J^m) = \mathrm{Vis}_I(J).$$
The second equality is Proposition 9.2.5(3), and the definition does not depend on the choices: if $q\lambda_J = q'\lambda_{J'}$ with $q = m/n$ and $q' = m'/n'$, then $\lambda_{J^{mn'}} = \lambda_{J'^{m'n}}$, so $\mathrm{Vis}_I(J^{mn'}) = \mathrm{Vis}_I(J'^{m'n})$ by Proposition 9.4.5, and both sides equal the visible sets of $J$ and $J'$ by Proposition 9.2.5(3). Since $\lambda_{JJ'} = \lambda_J + \lambda_{J'}$ and $\lambda_{J + J'} = \max(\lambda_J, \lambda_{J'})$ (Proposition 7.1.6), Proposition 9.2.5(1) to (3) become
$$\mathrm{Vis}_I(\lambda + \mu) = \mathrm{Vis}_I(\lambda) \cap \mathrm{Vis}_I(\mu), \qquad \mathrm{Vis}_I(q\lambda) = \mathrm{Vis}_I(\lambda), \qquad \mathrm{Vis}_I(\lambda) \cap \mathrm{Vis}_I(\mu) \subseteq \mathrm{Vis}_I(\max(\lambda, \mu))$$
for functions $\lambda = q\lambda_J$, $\mu = q'\lambda_{J'}$: for the first, write $\lambda + \mu = \frac{1}{nn'}\lambda_{J^{mn'}J'^{m'n}}$; for the third, $\max(\lambda, \mu) = \frac{1}{nn'}\lambda_{J^{mn'} + J'^{m'n}}$. In this form the visible sets are the visibility relation of the patching systems of Chapter 10, and $\mathrm{Val}(I) = \mathrm{Vis}_I(0)$.

### A visible set on E6 and its interior

**Example 9.4.6 (interiors on E6).** Let $(X, \pi) = (\mathbb A^2, (xy))$, $I = \mathcal O$ and
$$J = (x + y) + (x, y)^2 = (x + y, x^2),$$
where the second form holds because $xy = x(x + y) - x^2$ and $y^2 = y(x + y) - xy$. It contains $xy$, so it is admissible, and $V(J)$ is the origin. Every point of $\mathbb A^2$ is an snc point for $xy$. We compute $\mathrm{Vis}_{\mathcal O}(J)$ and its interior. For $w \in \mathcal L$ put $a = -\log\lvert x\rvert_w$ and $b = -\log\lvert y\rvert_w$, so that $a, b \ge 0$ and $a + b = 1$. Let $w_a$ denote the points of the skeleton segment of Example 7.3.9.

*The Taylor ideal at the origin.* Let $R = k[x, y]_{(x,y)}$. We claim that $\mathrm{Tc}_R(J) = \mathfrak m_R = (x, y)$. By Lemma 9.1.6(3), $\mathrm{Tc}_R(J)$ is generated by boundary sections, which at the origin are units times monomials $x^iy^j$; so $\mathrm{Tc}_R(J) = M$ is generated by finitely many monomials $m_1, \dots, m_r$. In the completion $k[[x, y]]$, a power series $\sum_lh_lm_l$ has every term divisible by some $m_l$. Since $x + y \in J \subseteq M$ (Lemma 9.1.5), the monomial $x$ is divisible by some $m_l$, so $x \in M$; in the same way $y \in M$. Conversely, $\tau(x)$ and $\tau(y)$ have all their coefficients in $xR$ and $yR$ (the proof of Proposition 9.2.2(3)), and $\tau$ is a ring homomorphism, so every coefficient of $\tau(f)$ lies in $\mathfrak m_R$ for $f \in \mathfrak m_R$; hence $M \subseteq \mathfrak m_R$. This holds for every F-finite $k$. When $k$ is perfect one sees it directly: $\tau(x + y) = x(1 + X_1) + y(1 + X_2)$, with the coefficients $x$ of $X_1$ and $y$ of $X_2$.

*The visible set.* If the centre of $w$ is not the origin, then $J$ is the unit ideal at the centre, $\mathrm{Tc}(J) = J$, and $\mathcal O \rhd_w J$. If the centre is the origin, then $a, b > 0$, and $\mathcal O \rhd_w J$ means $\lvert J\rvert_w = \lvert\mathfrak m\rvert_w = e^{-\min(a,b)}$. We have
$$\lvert J\rvert_w = \max(\lvert x + y\rvert_w, \lvert x\rvert_w^2, \lvert xy\rvert_w, \lvert y\rvert_w^2) = \max(\lvert x + y\rvert_w, e^{-2a}, e^{-1}, e^{-2b}).$$
If $a < b$, then $\lvert x + y\rvert_w = \lvert x\rvert_w = e^{-a}$ by the strict ultrametric inequality, and $\lvert J\rvert_w = e^{-a}$; so control holds, and in the same way if $b < a$. If $a = b = 1/2$, then $\lvert x + y\rvert_w \le e^{-1/2}$ and the other three terms equal $e^{-1}$, so control holds if and only if $\lvert x + y\rvert_w = e^{-1/2}$. A point with $\lvert x + y\rvert_w < e^{-1/2}$ is centred at the origin (a point centred elsewhere on $V(xy)$ has $\lvert x\rvert_w = 1$ or $\lvert y\rvert_w = 1$, and then $\lvert x + y\rvert_w = 1$) and has $a = b$ (otherwise $\lvert x + y\rvert_w = e^{-\min(a,b)} > e^{-1/2}$). So
$$\mathrm{Vis}_{\mathcal O}(J) = \{w \in \mathcal L : \lvert x + y\rvert_w \ge e^{-1/2}\}, \qquad B = \mathcal L \setminus \mathrm{Vis}_{\mathcal O}(J) = \{w : \lvert x + y\rvert_w < e^{-1/2}\}.$$
The visible set is closed and $B$ is open, by the continuity of $w \mapsto \lvert x + y\rvert_w$ (Proposition 7.3.4(1)). The set $B$ is a tube. Let $W = \operatorname{Bl}_0\mathbb A^2$, which is normal, so $W = X_{(x,y)}$, with exceptional line $E$, and let $P$ be the point $x = 0$, $y_1 = -1$ in the chart $y = xy_1$, which corresponds to the direction of the line $x + y = 0$. If $w \in B$, then $\lvert y\rvert_w = \lvert x\rvert_w$, so $\lvert y_1\rvert_w = 1$, $w$ is bounded on $k[x, y_1]$ and centred in this chart (Proposition 7.1.5), and $\lvert x\rvert_w < 1$ and $\lvert 1 + y_1\rvert_w = \lvert x + y\rvert_w/\lvert x\rvert_w < 1$, so the centre is $P$. Conversely, a point centred at $P$ has $\lvert x\rvert_w < 1$ and $\lvert 1 + y_1\rvert_w < 1$, hence $\lvert y_1\rvert_w = 1$, $\lvert y\rvert_w = \lvert x\rvert_w = e^{-1/2}$ and $\lvert x + y\rvert_w = \lvert x\rvert_w\lvert 1 + y_1\rvert_w < e^{-1/2}$. So $B = \operatorname{red}_W^{-1}(P)$, which is open by Lemma 9.4.3.

*The skeleton point is not interior.* The point $w_{1/2} = e^{-\operatorname{ord}_0/2}$ lies in the visible set, since $\lvert x + y\rvert_{w_{1/2}} = e^{-1/2}$. For $t > 0$ let $w'_t$ be the monomial point in the regular system of parameters $(x, z)$, $z = x + y$, of $R$, with $\lvert x\rvert = e^{-1/2}$ and $\lvert z\rvert = e^{-1/2 - t}$. Then $\lvert y\rvert_{w'_t} = \lvert z - x\rvert_{w'_t} = e^{-1/2}$, so $w'_t \in \mathcal L$, and $\lvert x + y\rvert_{w'_t} < e^{-1/2}$, so $w'_t \in B$. For a polynomial $f$, the expansion of $f(x, z - x)$ in $x$ and $z$ is finite, so $t \mapsto \lvert f\rvert_{w'_t}$ is continuous on $[0, \infty)$, and its value at $t = 0$ is the value of the monomial point with equal weights $1/2$, which is $e^{-\operatorname{ord}_0f/2}$ (Example 7.3.9). By Proposition 7.3.4(1), $w'_t \to w_{1/2}$ as $t \to 0$. So $w_{1/2}$ is a limit of points of $B$ and is not an interior point of the visible set.

*Every other point is interior.* Let $w \in \mathrm{Vis}_{\mathcal O}(J)$ with $w \ne w_{1/2}$. If $\lvert x + y\rvert_w > e^{-1/2}$, then the open set $\{\lvert x + y\rvert > e^{-1/2}\}$ contains $w$ and lies in the visible set. Otherwise $\lvert x + y\rvert_w = e^{-1/2}$, and the argument above shows that $w$ is centred at the origin with $\lvert x\rvert_w = \lvert y\rvert_w = e^{-1/2}$. Then $\lvert y_1\rvert_w = \lvert 1 + y_1\rvert_w = 1$ and $\lvert x\rvert_w < 1$, so the centre of $w$ on $W$ is a point of $E$ in the chart $y = xy_1$ at which $y_1$ and $1 + y_1$ are units. If it is the generic point of $E$, then $w$ is bounded on the discrete valuation ring $\mathcal O_{W,E}$, which has uniformizer $x$ and valuation $\operatorname{ord}_0$, and units have value $1$; so $\lvert f\rvert_w = \lvert x\rvert_w^{\operatorname{ord}_0f} = e^{-\operatorname{ord}_0f/2}$, and $w = w_{1/2}$, which we have excluded. So the centre is a closed point $P' \in E$ at which $y_1$ and $1 + y_1$ are units. Every point $w''$ of the tube of $P'$ has $\lvert x\rvert_{w''} < 1$ and $\lvert y_1\rvert_{w''} = \lvert 1 + y_1\rvert_{w''} = 1$, hence $\lvert x\rvert_{w''} = \lvert y\rvert_{w''} = \lvert x + y\rvert_{w''} = e^{-1/2}$, and so $w''$ lies in the visible set. The tube of $P'$ is open by Lemma 9.4.3, and it contains $w$. So
$$\mathrm{Vis}_{\mathcal O}(J)^\circ = \mathrm{Vis}_{\mathcal O}(J) \setminus \{w_{1/2}\}.$$
The interior contains many points centred at the origin: the points with $\lvert x\rvert_w \ne \lvert y\rvert_w$, and the tubes of the closed points $P'$ of $E$ other than the three points $y_1 = 0$, $y_1 = -1$, $y_1 = \infty$, which correspond to the lines $y = 0$, $x + y = 0$ and $x = 0$. They lie in the interior although $J$ is not generated by boundary sections at the origin, which is their centre on $X$ (Example 9.5.4). In terms of the retraction of Example 9.5.1, $\mathcal O \rhd_w J$ if and only if $\lvert J\rvert_w = \lvert J\rvert_{w_{a(w)}}$, where $a(w) = -\log\lvert x\rvert_w$.

**Figure 9.4.2 (a visible set and its interior).** The link of E6 drawn as a tree. A horizontal segment from $w_0$ to $w_1$ carries the skeleton points $w_a$, with $w_{1/2}$ marked in the middle. At $w_{1/2}$ several short branches leave the segment, one for each closed point $P'$ of the exceptional line $E$ other than the directions of $y = 0$ and $x = 0$; one of them, the branch towards the point $y_1 = -1$ in the direction of the line $x + y = 0$, is the open set $B$, drawn dashed and labelled "$\mathcal O$ does not control $J$". All other points of the tree, including the branches at $w_0$ and $w_1$ of Figure 7.4.1, are drawn solid: they form the closed set $\mathrm{Vis}_{\mathcal O}(J)$. The point $w_{1/2}$ is drawn as a solid dot with a ring around it, marking that it belongs to the visible set but not to its interior, because the dashed branch accumulates at it.

What we have reached is a description of the sets on which control holds: they are closed, their interiors contain the tubes of closed sets on which the model is log regular and the ideal is generated by boundary sections, and they depend on the ideal only through its values on the link. Chapter 10 takes these properties as axioms.
