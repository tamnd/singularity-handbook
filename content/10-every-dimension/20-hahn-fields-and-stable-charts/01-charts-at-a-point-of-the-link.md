---
title: Charts at a point of the link
nodes: [SG0V101302, SG0V101303, SG0V102003, SG0V102004, SG0V102005, SG0V102006, SG0V102007, SG0V102008, SG0V102009]
sources: [Zar40, Abh56, KK05, KK09, Mat, EP, HSDer, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Charts at a point of the link

A point of the link is a rank one valuation of the function field of $X$ centred on the exceptional locus (Section 7.3). The local conclusion that the method needs at such a point is a statement about one regular local ring at the centre of the valuation on some model, together with a coordinate system in it: a chart. Chapter 13 introduced monomial charts to state and prove local monomialization. Statement C asks for more. Its charts must be compared with the charts of other fields, they must be preserved by symmetries, and they must carry translations along their coordinates whose size can be measured. This section fixes the vocabulary: affine models, monomial charts, adapted monomials and monomial denominators, local monomialization at all embeddings, domination and fullness, and regular local charts with their coordinate translations, caps and radii. Most of the notions of Definitions 20.1.1 to 20.1.5 are those of Section 13.1, written in the notation of Section 8.3. The new ones are fullness and the coordinate translations, and the section ends with a point of corank one at which a translation has a radius that is not attained.

### Conventions

Throughout the chapter $k$ is an F-finite field of characteristic $p$ (Section 3.4); where we need $k$ to be perfect, we say so. A *valued function field* is a field $L$ finitely generated over $k$ together with a real absolute value $|\cdot|$ on $L$ that is trivial on $k$; the absolute value may be trivial on $L$. We write $\mathcal O_L$, $\mathfrak m_L$, $\kappa_L$ and $|L^\times|$ for its valuation ring, maximal ideal, residue field and value group, and
$$\operatorname{rr}(L) = \dim_{\mathbb Q}(|L^\times| \otimes \mathbb Q), \qquad s(L) = \operatorname{trdeg}_k\kappa_L, \qquad \operatorname{cork}(L) = \operatorname{trdeg}_kL - \operatorname{rr}(L) - s(L)$$
for its rational rank, residue transcendence degree and corank (Definition 13.1.1); the corank is a nonnegative integer by Abhyankar's inequality (Section 4.3). For a local ring $R$ we write $\mathfrak m_R$ for its maximal ideal and $\kappa(R)$ for its residue field. We write $n = \operatorname{trdeg}_kL$.

The book writes the points of the link as $x$, so the monomial coordinates of a chart are called $z$ here, while Chapter 13 calls them $x$; the residue coordinates are called $w$ here and $W$ there. Otherwise the definitions below agree with those of Section 13.1 word for word, and the results of Chapter 13 apply to them. In the running examples the variables of the function field keep their names: E4 is $k(x, y)$ with the monomial absolute value $|\sum c_{ij}x^iy^j| = \max\{e^{-(i + j\sqrt2)} : c_{ij} \ne 0\}$, and in its charts $x$ and $y$ are monomial coordinates.

### Affine models and monomial charts

A valuation is seen by an algebraic model through its centre, and coordinates live in the local ring at the centre. An affine model is the algebraic form of a model on which the valuation has a centre: a finitely generated algebra on which the absolute value is bounded by $1$.

**Definition 20.1.1 (affine model, centre, local ring at the centre).** Let $L$ be a valued function field. An *affine model* of $L$ is a finitely generated $k$-subalgebra $A \subseteq L$ with $\operatorname{Frac}A = L$ and $|a| \le 1$ for all $a \in A$. Its *centre* is $\mathfrak p_A = \{a \in A : |a| < 1\}$, and its *local ring at the centre* is
$$R_A = A_{\mathfrak p_A} = \{g/h : g, h \in A,\ |h| = 1\}.$$

Node: SG0V101302 · Lean: `Singularity.Charts.IsAffineModelIn`

This is Definition 13.1.3. The centre is the prime ideal $\mathfrak m_L \cap A$, and $R_A$ is a local ring, essentially of finite type over $k$, with fraction field $L$; an element $f = g/h$ of $R_A$ with $|h| = 1$ has $|f| = |g|$, so $\mathfrak m_{R_A} = \{f \in R_A : |f| < 1\}$.

*Examples.* For E4, $A = k[x, y]$ is an affine model, since $|x^iy^j| \le 1$ for $i, j \ge 0$ and the absolute value of a polynomial is the largest absolute value of its terms. Its centre contains $x$ and $y$, and it is a proper ideal containing the maximal ideal $(x, y)$, so it is $(x, y)$, and $R_A = k[x, y]_{(x, y)}$. For the point of corank one of Example 18.3.9, with $x = t$ and $y = \sum_{m \ge 1}t^{q_m}$ in $\kappa((t^{\mathbb R}))$, the same algebra $k[x, y]$ is an affine model with the same centre $(x, y)$, because $|x| = e^{-1}$ and $|y| = e^{-q_1}$ are less than $1$. When the absolute value is trivial on $L$, every affine model has centre $0$ and local ring $L$.

*Non-examples.* In $k(x)$ with $|x| = e^{-1}$, the algebra $k[x, x^{-1}]$ has fraction field $k(x)$ but is not an affine model, because $|x^{-1}| = e > 1$. For E4, $k[x, y/x^2]$ is not an affine model, since $|y/x^2| = e^{2 - \sqrt2} > 1$.

In a regular local ring dominated by the valuation, the values of the parameters carry most of the information. A parameter whose value is independent of the values of the others cannot be removed. A parameter whose value is a product of powers of the others carries no new value, and if its residue is new it should be counted as a residue coordinate. A monomial chart is a local ring at the centre of an affine model with a regular system of parameters split according to this.

**Definition 20.1.2 (monomial chart).** Let $L$ be a valued function field. A *monomial chart* of $L$ is a tuple
$$C = (R;\ z_1, \dots, z_r;\ y_1, \dots, y_c;\ w_1, \dots, w_s)$$
with $R = R_A$ for an affine model $A$ of $L$ and $z_i, y_j, w_l \in R$, such that:

(C1) the maximal ideal of $R$ is $\mathfrak m_R = (z_1, \dots, z_r, y_1, \dots, y_c)$;

(C2) $|z_1|, \dots, |z_r|$ are multiplicatively independent, and $r = \operatorname{rr}(L)$;

(C3) the residues $\bar w_1, \dots, \bar w_s \in \kappa(R)$ are algebraically independent over $k$, $s = s(L)$, and $\kappa(R)$ is separable algebraic over $k(\bar w)$;

(C4) $r + c + s = \operatorname{trdeg}_kL$.

The $z_i$ are the *monomial coordinates*, the $y_j$ the *non-monomial coordinates* and the $w_l$ the *residue coordinates* of $C$. We write $R_C$ for $R$.

Node: SG0V101303 · Lean: `Singularity.Charts.IsMonomialChart`

This is Definition 13.1.4 in the present notation; the $y_j$ are the corank coordinates of Chapter 13. We write $\xi = (\xi_1, \dots, \xi_n) = (z, y, w)$ for the list of all coordinates, and for each $l$ we put $n_l = \xi_l$ if $\xi_l$ is a monomial coordinate and $n_l = 1$ otherwise. The element $n_l$ is the natural unit of size for a change of $\xi_l$: a monomial coordinate is changed multiplicatively, $z_i \mapsto z_i(1 + \epsilon)$, and the other coordinates additively, $\xi_l \mapsto \xi_l + \epsilon$.

*Examples.* For E4, $C = (k[x, y]_{(x, y)};\ x, y;\ ;\ )$ is a monomial chart: the maximal ideal is $(x, y)$; the values $e^{-1}$ and $e^{-\sqrt2}$ are multiplicatively independent because $\sqrt2$ is irrational, and $\operatorname{rr} = 2$; the residue field is $k$ and $s = 0$ (Example 4.1.6); and $2 + 0 + 0 = 2$. Here $n_1 = x$ and $n_2 = y$. For a trivially valued $L$, $(L;\ ;\ ;\ w)$ is a monomial chart for every separating transcendence basis $w$ of $L/k$, and these are all its monomial charts (Proposition 20.4.2); such bases exist when $k$ is perfect, or more generally when $L/k$ is separable.

*Non-examples.* For the point of corank one of Example 18.3.9, the tuple $(k[x, y]_{(x, y)};\ x, y;\ ;\ )$ is not a monomial chart. Its values satisfy $|y| = e^{-q_1} = |x|^{q_1}$ with $q_1 = 1 - 1/\ell_1$ rational, so $|y|^{\ell_1} = |x|^{\ell_1 - 1}$ and (C2) fails; in fact $\operatorname{rr}(L) = 1$ there. Example 20.1.10 below gives the correct chart. Over an imperfect field the separability part of (C3) is a real condition: Exercise 13.7.12 gives a valued function field over $k = \mathbb F_p(\lambda)$ with $s = 0$ whose residue field $k(\lambda^{1/p})$ is not separable over $k$.

The next lemma collects what the four conditions say about the ring and the coordinates. Part (c) is what makes derivations along the coordinates available; the proof uses only (C1), the residue condition of (C3) and the count (C4), and Lemma 20.1.8 applies it to the regular local charts of Definition 20.1.7.

**Lemma 20.1.3 (charts are regular, and the non-monomial coordinates count the corank).** Let $C = (R; z; y; w)$ be a monomial chart of a valued function field $L$, with $\xi = (z, y, w)$ and $n = \operatorname{trdeg}_kL$.

(a) The number $c$ of non-monomial coordinates is $\operatorname{cork}(L)$.

(b) $R$ is a regular local ring of dimension $r + c$, with regular system of parameters $z_1, \dots, z_r, y_1, \dots, y_c$; in particular it is factorial, and $R^\times = \{f \in R : |f| = 1\}$.

(c) Let $B_k$ be a $p$-basis of $k$; it is finite, since $k$ is F-finite. Then $B_k \cup \{\xi_1, \dots, \xi_n\}$ is a $p$-basis of $L$ with $\lvert B_k\rvert + n$ elements, $L/k$ is separable, and $\xi_1, \dots, \xi_n$ is a separating transcendence basis of $L/k$. Consequently there are unique derivations $\partial_1, \dots, \partial_n$ of $L$ with $\partial_l(\xi_m) = 1$ for $l = m$, $\partial_l(\xi_m) = 0$ for $l \ne m$, and $\partial_l(b) = 0$ for $b \in B_k$. They vanish on $k$, they are the only $k$-derivations of $L$ with these values on $\xi$, so they do not depend on the choice of $B_k$, they form a basis of $\operatorname{Der}_k(L)$, the differentials $d\xi_1, \dots, d\xi_n$ form a basis of $\Omega_{L/k}$, and $df = \sum_l\partial_l(f)\,d\xi_l$ in $\Omega_{L/k}$ for every $f \in L$. If $k$ is perfect, then $B_k$ is empty, $\xi$ is a $p$-basis of $L$, $\operatorname{Der}_k(L) = \operatorname{Der}(L)$ and $\Omega_{L/k} = \Omega_L$.

Node: SG0V102003 · Lean: `Singularity.Charts.IsMonomialChart.isRegularLocalRing`

Lean: part (a) is `Singularity.Charts.IsMonomialChart.card_y_eq_cork`; part (b) is `Singularity.Charts.IsMonomialChart.isRegularLocalRing`, `Singularity.Charts.IsMonomialChart.ringKrullDim_ring`, `Singularity.Charts.IsMonomialChart.isRegularSystemOfParameters`, `Singularity.Charts.IsMonomialChart.uniqueFactorizationMonoid` and `Singularity.Charts.IsMonomialChart.isUnit_iff`; part (c), for every regular local chart, is `Singularity.Charts.IsRegularLocalChart.isPBasis_union_coord`, `Singularity.derivation_algebraMap_eq_zero_of_isPBasis` and `Singularity.Charts.IsRegularLocalChart.existsUnique_derivation_dual`, with the separating transcendence basis of Lemma 13.3.3(a), `Singularity.Monomialization.IsRegularLocalChart.isTranscendenceBasis_coord`, and the expansion of a $k$-derivation in the dual derivations of Lemma 13.3.6, `Singularity.Monomialization.IsRegularLocalChart.derivation_eq_sum_logDual`.

*Proof.* (a) By (C2) and (C3), $r = \operatorname{rr}(L)$ and $s = s(L)$, so (C4) gives $c = \operatorname{trdeg}_kL - \operatorname{rr}(L) - s(L) = \operatorname{cork}(L)$.

(b) This is Lemma 13.1.8 (a) and (b); its proof uses (C1), (C4) and the fact from (C3) that $\kappa(R)$ is algebraic over $k(\bar w)$ with $\bar w$ algebraically independent.

(c) Put $\delta = \lvert B_k\rvert$. We first note that a derivation $D$ of $L$ with $D(b) = 0$ for all $b \in B_k$ vanishes on $k$. Indeed, by Theorem 3.2.3 (c) applied to $k$, every $c \in k$ is a finite sum $\sum_\alpha c_\alpha^pb^\alpha$ with $c_\alpha \in k$ and $b^\alpha$ monomials in the elements of $B_k$; and $D$ kills $p$-th powers, since $D(d^p) = pd^{p-1}D(d) = 0$, and it kills the elements of $B_k$, so $D(c) = 0$ by the Leibniz rule. When $k$ is perfect, $B_k$ is empty and this says that every derivation of $L$ vanishes on $k$.

By Theorem 3.2.4 (c), $\operatorname{pdeg}L = n + \delta$, and by Theorem 3.3.4 (a), $\dim_L\Omega_L = n + \delta$. The family consisting of the $db$, $b \in B_k$, and of $d\xi_1, \dots, d\xi_n$ has $n + \delta$ members by (C4). We show that it spans $\Omega_L$. It is then a basis, so its members are distinct, and $B_k \cup \{\xi_1, \dots, \xi_n\}$ is a $p$-basis of $L$ with $n + \delta$ elements by Theorem 3.3.4 (b).

Suppose that the family spans a proper subspace of $\Omega_L$. Then there is a nonzero $L$-linear map $\phi \colon \Omega_L \to L$ that vanishes on every $d\xi_l$ and on every $db$, $b \in B_k$, and $D = \phi \circ d$ is a derivation of $L$ with $D(\xi_l) = 0$ for all $l$ and $D(b) = 0$ for all $b \in B_k$. It is nonzero, because the $df$ span $\Omega_L$, and it vanishes on $k$ by the first paragraph.

*Step 1: a derivation of $R$.* Let $A = k[b_1, \dots, b_N]$ be an affine model with $R = R_A$. Since $\operatorname{Frac}A = L$, there is $h \in A \smallsetminus \{0\}$ with $hD(b_i) \in A$ for all $i$. By the Leibniz rule and $D(k) = 0$, $D(g)$ is an $A$-linear combination of the $D(b_i)$ for every $g \in A$, so $hD(A) \subseteq A$. For $f = g/u \in R$ with $g, u \in A$ and $|u| = 1$ we have $hD(f) = (u\,hD(g) - g\,hD(u))/u^2 \in R$. So $E = hD$ is a derivation of $R$ into $R$, with $E(\xi_l) = 0$ for all $l$. It is nonzero: a derivation that vanishes on $A$ vanishes on $\operatorname{Frac}A = L$, by the quotient rule.

*Step 2: the order of $E$.* The ring $R$ is a Noetherian local ring, so $\bigcap_{j \ge 0}\mathfrak m_R^j = 0$ by Krull's intersection theorem [Mat, Theorem 8.10]. Since $E(R) \ne 0$, there is a largest $j \ge 0$ with $E(R) \subseteq \mathfrak m_R^j$. Let $V = \mathfrak m_R^j/\mathfrak m_R^{j + 1}$, an $R$-module killed by $\mathfrak m_R$, that is, a $\kappa(R)$-vector space, and let $\delta \colon R \to V$ be $E$ followed by the projection. Then $\delta$ is a derivation of $R$ into $V$, and $\delta \ne 0$ by the choice of $j$.

*Step 3: $\delta$ kills $\mathfrak m_R$.* By (C1) every $f \in \mathfrak m_R$ is $\sum_ia_iz_i + \sum_jb_jy_j$ with $a_i, b_j \in R$, and
$$\delta(f) = \sum_i\bigl(a_i\delta(z_i) + z_i\delta(a_i)\bigr) + \sum_j\bigl(b_j\delta(y_j) + y_j\delta(b_j)\bigr) = 0,$$
because $\delta(z_i) = \delta(y_j) = 0$ and the elements $z_i, y_j \in \mathfrak m_R$ annihilate $V$. Hence $\delta$ is constant on the cosets of $\mathfrak m_R$ and induces an additive map $\bar\delta \colon \kappa(R) \to V$, $\bar\delta(\bar f) = \delta(f)$, which is a derivation of the field $\kappa(R)$ into the $\kappa(R)$-vector space $V$.

*Step 4: $\bar\delta = 0$.* The derivation $\bar\delta$ vanishes on the image of $k$, because $D(k) = 0$, and on the $\bar w_l$, because $E(w_l) = 0$; by the quotient rule it vanishes on $k(\bar w)$. Let $\beta \in \kappa(R)$ and let $F \in k(\bar w)[Z]$ be its minimal polynomial, which is separable by (C3). Applying $\bar\delta$ to $F(\beta) = 0$ and using that $\bar\delta$ kills the coefficients of $F$ gives $F'(\beta)\bar\delta(\beta) = 0$, and $F'(\beta) \ne 0$, so $\bar\delta(\beta) = 0$. Hence $\bar\delta = 0$, so $\delta = 0$, which contradicts Step 2. Therefore the family spans $\Omega_L$, and $B_k \cup \{\xi_1, \dots, \xi_n\}$ is a $p$-basis of $L$.

*Step 5: separability and a separating transcendence basis.* This step uses only that $B_k \cup \{\xi_1, \dots, \xi_n\}$ is a $p$-basis of $L$ and that $n = \operatorname{trdeg}_kL$. The subset $B_k$ of this $p$-basis is $p$-independent in $L$, so $L/k$ is separable by Theorem 3.2.7. Let $E = k(\xi_1, \dots, \xi_n)$ and $e = \operatorname{trdeg}_kE \le n$. By Theorem 3.2.4 (c), $E$ has a $p$-basis $B_E$ with $e + \delta$ elements, and $E = E^p(B_E)$. Since
$$L = L^p(B_k \cup \{\xi_1, \dots, \xi_n\}) \subseteq L^p(E) = L^p(E^p(B_E)) = L^p(B_E),$$
the $p^{e + \delta}$ monomials in $B_E$ with exponents less than $p$ span $L$ over $L^p$, while $[L : L^p] = p^{n + \delta}$ by Theorem 3.2.3 (c). Hence $e = n$: the $\xi_l$ are algebraically independent over $k$, and $L/E$ is algebraic and, being finitely generated, finite. From $L = L^p(E)$ the argument at the end of the proof of Proposition 3.2.5 gives $L = L^{p^f}(E)$ for every $f \ge 1$; choosing $f$ with $L^{p^f}$ contained in the separable closure $E_s$ of $E$ in $L$, which exists because $L/E_s$ is finite and purely inseparable, we get $L = E_s$. So $L/E$ is separable algebraic, and $\xi$ is a separating transcendence basis of $L/k$.

For the last sentences: by Theorem 3.3.4 (a) applied to the $p$-basis $B_k \cup \{\xi_1, \dots, \xi_n\}$ there are unique derivations $\partial_l$ with the stated values, and they vanish on $k$ by the first paragraph. A derivation of $L$ vanishes on $k$ if and only if it vanishes on $B_k$: one direction because $B_k \subseteq k$, the other by the first paragraph. So $\operatorname{Der}_k(L)$ is the set of derivations that vanish on $B_k$, and by the uniqueness in Theorem 3.3.4 (a) each of them equals $\sum_lD(\xi_l)\partial_l$. Hence the $\partial_l$ form a basis of $\operatorname{Der}_k(L)$ and are the only $k$-derivations with the stated values on $\xi$, a description that does not mention $B_k$. For $b \in B_k$ let $\partial_b$ be the derivation of $L$ with $\partial_b(b) = 1$ that vanishes on $\xi$ and on $B_k \smallsetminus \{b\}$. The maps $f \mapsto df$ and $f \mapsto \sum_l\partial_l(f)\,d\xi_l + \sum_{b \in B_k}\partial_b(f)\,db$ are derivations of $L$ into $\Omega_L$ with the same values on the $p$-basis, so they are equal by Theorem 3.3.4 (a). By Theorem 3.3.4 (c), $\Omega_{L/k}$ is the quotient of $\Omega_L$ by the span of the $dc$, $c \in k$, and this span is the span of the $db$, $b \in B_k$, by the expansion of $c$ in the first paragraph. So the $d\xi_l$ form a basis of $\Omega_{L/k}$, and $df = \sum_l\partial_l(f)\,d\xi_l$ there. If $k$ is perfect, then $B_k = \emptyset$ by Proposition 3.2.5, every derivation is a $k$-derivation, and no $dc$ has to be divided out. $\square$

Regularity of $R$ was not used in (c), nor was (C2). Over an imperfect field $k$ the coordinates alone are not a $p$-basis of $L$, since $\operatorname{pdeg}L = n + \operatorname{pdeg}k$ (Theorem 3.2.4 (c)), and a derivation of $L$ need not vanish on $k$. Part (c) says that a $p$-basis of $k$ completes the coordinates to an absolute $p$-basis of $L$, and that the derivations dual to the coordinates in this absolute $p$-basis are the $k$-derivations dual to the coordinates. No hypothesis of geometric regularity enters: the separability in (C3) is enough, and it forces $L/k$ to be separable. This is a real restriction. Exercise 13.7.12 and Worked example 20.3.8 give valued function fields over $\mathbb F_p(s)$ with an inseparable residue field, and the example after Proposition 20.4.2 gives a trivially valued field that is not separable over $k$; none of them has a monomial chart. The converse fails for nontrivial absolute values: the field of Worked example 20.3.8 is purely transcendental over $k$, hence separable over $k$, and has no monomial chart. *Example.* For E4 and the chart $(k[x, y]_{(x, y)}; x, y;\,;)$, the derivations of (c) are the partial derivatives $\partial_x$ and $\partial_y$ of $k(x, y)$. For a trivially valued field and the chart $(L;\,;\,;w)$, part (c) says that $w$ is a separating transcendence basis, which is how the chart was chosen in Proposition 13.1.9.

### Monomials and monomial denominators

The point of a monomial chart is that some elements become monomials in it, and the point of an affine model is that the chart must be reachable from it by a monomial blowup. The first condition is made precise by adapted monomials: a monomial of absolute value less than $1$ should be divisible by every monomial coordinate, so that it vanishes on the whole boundary of the chart. The second is monomial denominators: every element of the chart is a quotient of an element of the model by a monomial in the model.

**Definition 20.1.4 (monomials, adapted monomials, monomial denominators).** Let $C = (R; z; y; w)$ be a monomial chart of a valued function field $L$.

(a) A *monomial* of $C$ is an element $f = ez^m = ez_1^{m_1}\cdots z_r^{m_r}$ with $e \in R^\times$ and $m \in \mathbb Z^r$.

(b) A monomial $f$ is *adapted* if $f \in R$ when $|f| \le 1$, and $f/(z_1\cdots z_r) \in R$ when $|f| < 1$.

(c) The chart $C$ has *monomial denominators over* a subring $A \subseteq L$ if $A \subseteq R$ and every $f \in R$ has a monomial $b$ of $C$ with $b \in A$ and $fb \in A$.

Node: SG0V102004 · Lean: `Singularity.Charts.IsMonomial`

These are Definitions 13.1.5 and 13.1.6. By Lemma 13.1.8 (e), a monomial $ez^m$ lies in $R$ exactly when $m \ge 0$, so it is adapted exactly when $m = 0$, or all $m_i \ge 1$, or $|ez^m| > 1$. Monomials are units times Laurent monomials in the monomial coordinates alone: the non-monomial and residue coordinates never occur.

*Examples.* In the E4 chart $C = (k[x, y]_{(x, y)}; x, y;\,;)$ the element $x^2y$ is an adapted monomial: it lies in $R$, and $x^2y/(xy) = x \in R$. The chart has monomial denominators over $A = k[x, y]$: every $f \in R$ is $g/h$ with $g, h \in A$ and $h(0, 0) \ne 0$, and $b = h$ is a unit of $R$, hence a monomial, with $b \in A$ and $fb = g \in A$.

*Non-examples.* In the same chart, $y^2/x^2$ is a monomial of absolute value $e^{2 - 2\sqrt2} < 1$ that does not lie in $R$, since $R$ is factorial and $x$ does not divide $y^2$; so it is not adapted. The element $x$ lies in $R$ and has absolute value less than $1$, but $x/(xy) = 1/y \notin R$, so $x$ is not adapted either. For the second condition, let $L = k(s, t)$ with $|\sum c_{ij}s^it^j| = \max\{e^{-(i + j\sqrt2)} : c_{ij} \ne 0\}$, a copy of E4, and let $A = k[s, t, t^2/s]$, an affine model since $|t^2/s| = e^{1 - 2\sqrt2} < 1$. The chart $(k[s, t]_{(s, t)}; s, t;\,;)$ satisfies the denominator condition for every $f \in R$ by the argument above, since $k[s, t] \subseteq A$; but $t^2/s \notin k[s, t]_{(s, t)}$, so $A \not\subseteq R$. The inclusion $A \subseteq R$ is therefore a separate requirement. It is the one that turns a chart into a chart of a blowup of $\operatorname{Spec}A$ (Section 13.1).

### Local monomialization at all embeddings

Local monomialization asks that every finite set of functions can be made adapted monomials in a chart reachable from every model. Statement C needs it not only for one field but for all its images under embeddings into a fixed big field, and these images carry different absolute values.

**Definition 20.1.5 (local monomialization; at all embeddings).** (a) A valued function field $L$ has *local monomialization*, or *LM*, if for every affine model $A$ of $L$ and every finite set $\Psi \subseteq L^\times$ there is a monomial chart of $L$ with monomial denominators over $A$ in which every element of $\Psi$ is an adapted monomial.

(b) Let $\Omega$ be a field containing $k$ with a real absolute value trivial on $k$, and let $L_0$ be a field finitely generated over $k$. Then $L_0$ has *LM at all embeddings into $\Omega$* if for every $k$-embedding $Q \colon L_0 \to \Omega$, isometric or not, the field $Q(L_0)$ with the absolute value restricted from $\Omega$ has LM. The restricted absolute value may be trivial.

Node: SG0V102005 · Lean: `Singularity.Charts.HasLMAtAllEmbeddings`

Part (a) is Definition 13.1.7. In part (b) the field $L_0$ need not carry an absolute value, and when it does, the embeddings $Q$ need not respect it. From Section 20.2 on, $\Omega$ is the Hahn field $\hat\Omega$ of Definition 20.2.1, and we say "LM at all embeddings" without naming it. Remark 21.1.4 explains why embeddings that are not isometric occur in the proof outlined in Chapter 21.

*Examples.* Let $k$ be perfect. A trivially valued function field has LM (Proposition 13.1.9), a valued function field of corank $0$ has LM (Theorem 13.4.5), and so does every valued function field of transcendence degree at most $1$ (Corollary 14.4.3). Hence every field $L_0$ with $\operatorname{trdeg}_kL_0 \le 1$ has LM at all embeddings into any $\Omega$: each image $Q(L_0)$ has transcendence degree at most $1$ over $k$ and an absolute value trivial on $k$, trivial or not. [In the same way every field $L_0$ with $\operatorname{trdeg}_kL_0 \le 2$ has LM at all embeddings, since every valued function field of transcendence degree at most $2$ has LM by Proposition 22.3.4, which cites the resolution of surfaces.]{.unproved latex-cmd="hbwarn"} For E4 the images are of several kinds. The embedding $x \mapsto t$, $y \mapsto t^{\sqrt2}$ into $\kappa((t^{\mathbb R}))$ is isometric. The embedding $x \mapsto t$, $y \mapsto \omega$, with $\omega \in \kappa$ transcendental over $k$, gives the absolute value with $|x| = e^{-1}$ and $|y| = 1$ with transcendental residue, of corank $0$. The embedding $x \mapsto \omega_1$, $y \mapsto \omega_2$, with $\omega_1, \omega_2 \in \kappa$ algebraically independent over $k$, gives the trivial absolute value. All three images have LM.

*Non-example.* Over a perfect field no valued function field is known to fail LM; Corollary 17.4.2 gives LM from Statement X, which is proved in Lean over perfect fields, and [Statement T]{.unproved latex-cmd="hbwarn"}, and Proposition 20.4.5 gives it at all embeddings under the same hypotheses. Statement M alone is not known to give LM. Over an imperfect field LM can fail for a simple reason: for $k = \mathbb F_p(s)$ the field $k(y)$ with $y = s^{1/p} + t^{1/p}$ has an inseparable residue field and no monomial chart (Worked example 20.3.8). What can fail is a given chart: the E4 chart above does not make $x^3 - y^2$ a monomial, since $|x^3 - y^2| = e^{-2\sqrt2} = |y^2|$, so a monomial expression would have to be $x^3 - y^2 = ey^2$ with $e \in R^\times$, while $y$ does not divide $x^3 - y^2$ in the factorial ring $R$. Section 13.2 finds a chart that does.

### Domination and fullness

A chart controls a translation along its coordinates only if the coordinates of the charts that refine it do not degenerate without bound. We measure the degeneration by a logarithmic Jacobian. The natural basis of the differentials attached to a chart is logarithmic in the monomial coordinates: $dz_i/z_i$ for the monomial coordinates, and $dy_j$, $dw_l$ for the others, that is, $d\xi_l/n_l$ in the notation after Definition 20.1.2. By Lemma 20.1.3 (c) these form a basis of $\Omega_{L/k}$, which is $\Omega_L$ when $k$ is perfect, and the dual basis of $\operatorname{Der}_k(L)$ consists of the *logarithmic derivations* $D_l = n_l\partial_l$ of the chart; for E4 these are $x\partial_x$ and $y\partial_y$.

**Definition 20.1.6 (domination, logarithmic Jacobian, full).** Let $L$ be a valued function field, and let $C$ and $C'$ be monomial charts of $L$ with coordinates $\xi$ and $\xi'$ and units of size $n_l$ and $n'_m$.

(a) $C'$ *dominates* $C$ if $C'$ has monomial denominators over $R_C$ and every monomial coordinate of $C$ is a monomial of $C'$.

(b) The *logarithmic Jacobian* of $C$ with respect to $C'$ is
$$\operatorname{logJac}(C, C') = \det\Bigl(\frac{n'_m\,\partial'_m(\xi_l)}{n_l}\Bigr)_{1 \le l, m \le n},$$
where $\partial'_1, \dots, \partial'_n$ are the derivations of Lemma 20.1.3 (c) for $C'$, that is, the $k$-derivations of $L$ dual to the coordinates of $C'$. It is defined up to sign, by the order of the coordinates.

(c) $L$ is *full* if it has a monomial chart $C$ such that
$$\inf\{\lvert\operatorname{logJac}(C, C')\rvert : C' \text{ a monomial chart of } L \text{ dominating } C\} > 0.$$

Node: SG0V102006 · Lean: `Singularity.Charts.IsFull`

Lean: `Singularity.Charts.IsFull` takes $\operatorname{logJac}(C, C')$ as the determinant of the matrix `Singularity.Charts.IsLogJacobianMatrix` that expresses the logarithmic differentials of the coordinates of $C$ in those of $C'$ in $\Omega_{L/k}$; `Singularity.Charts.isLogJacobianMatrix_logDual` and `Singularity.Charts.IsLogJacobianMatrix.eq_logDual` identify it with the matrix of (b), and `Singularity.Charts.isFull_iff_logDual` gives fullness in the form of (c) with that matrix. `Singularity.Charts.IsFull` asks for an $\varepsilon > 0$ with $\lvert\operatorname{logJac}(C, C')\rvert \ge \varepsilon$ for every dominating $C'$. This is the infimum of (c) because the set of values is not empty: $C$ dominates itself, with the denominator $1$, and $\operatorname{logJac}(C, C) = \pm1$ (`Singularity.Charts.Chart.dominates_self`, `Singularity.Charts.isLogJacobianMatrix_refl`, `Singularity.Charts.one_mem_logJacValues`); the form with the infimum is `Singularity.Charts.isFull_iff_sInf_pos`.

By Lemma 20.1.3 (c) for $C'$, $d\xi_l/n_l = \sum_m\bigl(n'_m\partial'_m(\xi_l)/n_l\bigr)\,d\xi'_m/n'_m$ in $\Omega_{L/k}$, so $\operatorname{logJac}(C, C')$ is the determinant of the matrix that expresses the logarithmic basis of $C$ in the logarithmic basis of $C'$, both bases of $\Omega_{L/k}$. In particular it is nonzero, $\operatorname{logJac}(C, C) = \pm1$, and $\operatorname{logJac}(C, C'') = \pm\operatorname{logJac}(C, C')\operatorname{logJac}(C', C'')$.

Over an F-finite field that is not perfect the definition can also be read with absolute $p$-bases. Fix a $p$-basis $B_k$ of $k$. By Lemma 20.1.3 (c), for every monomial chart $C'$ the set $B_k$ together with the coordinates of $C'$ is a $p$-basis of $L$, and the derivations of $L$ dual to the coordinates of $C'$ in this absolute $p$-basis, that is, those that vanish on $B_k$, are exactly the $k$-derivations $\partial'_m$ used in (b). So no chart has to be excluded, the logarithmic Jacobian does not depend on $B_k$, and fullness is the same whether it is defined with $k$-derivations, as in Section 8.3, or with the derivations dual to an absolute $p$-basis $B_k \cup \xi'$ that vanish on $B_k$. For perfect $k$, $B_k$ is empty (Proposition 3.2.5) and both readings are the one with all derivations of $L$.

The direction in (b) matters. Over a perfect field, Proposition 20.4.7 shows that $\lvert\operatorname{logJac}(C, C')\rvert \le 1$ whenever $C'$ dominates $C$: the logarithmic derivations of $C'$ map $R_{C'}$ into itself, and the coordinates of $C$ lie in $R_{C'}$. So the infimum in (c) is a real condition: it says that the logarithmic Jacobians of the dominating charts do not tend to $0$. The inverse determinant, of the coordinates of $C'$ with respect to those of $C$, has absolute value at least $1$ for every dominating chart, and the same condition on it would hold for every field.

Fullness excludes points at which the charts that refine a given chart degenerate without bound; at such a point the translations along coordinates cannot all be controlled in one chart. Clause (H2) of Statement C assumes it.

*Example (domination at E4).* Let $C = (k[x, y]_{(x, y)}; x, y;\,;)$ and $C' = (R';\ y/x, x;\ ;\ )$ with $R' = k[x, y/x]_{(x, y/x)}$. Since $|y/x| = e^{1 - \sqrt2} < 1$, $k[x, y/x]$ is an affine model, with centre $(x, y/x)$ by the argument of the examples after Definition 20.1.1, and $C'$ is a monomial chart: the values $e^{1 - \sqrt2}$ and $e^{-1}$ are multiplicatively independent, the residue field is $k$, and $2 + 0 + 0 = 2$. It dominates $C$. The monomial coordinates of $C$ are $x = z'_2$ and $y = z'_1z'_2$, monomials of $C'$. Further $R_C \subseteq R'$, because $x, y \in R'$ and a polynomial $h$ with $h(0, 0) \ne 0$ becomes $h(x, xz'_1)$, a unit of $R'$. And an element $f = g(x, y/x)/h(x, y/x)$ of $R'$ with $h(0, 0) \ne 0$ has the monomial denominator $b = x^Mh(x, y/x)$ for $M$ at least the degrees of $g$ and $h$: $b$ is a unit of $R'$ times $(z'_2)^M$, it lies in $k[x, y] \subseteq R_C$, and $fb = x^Mg(x, y/x) \in k[x, y]$. The logarithmic derivations of $C'$ are $D'_1 = z'_1\partial'_1$ and $D'_2 = z'_2\partial'_2$, where $\partial'_1, \partial'_2$ are dual to $z'_1 = y/x$ and $z'_2 = x$. From $x = z'_2$ and $y = z'_1z'_2$ we get $D'_1(x)/x = 0$, $D'_2(x)/x = 1$, $D'_1(y)/y = 1$ and $D'_2(y)/y = 1$, so
$$\operatorname{logJac}(C, C') = \det\begin{pmatrix}0 & 1\\ 1 & 1\end{pmatrix} = -1.$$
For a change of monomial coordinates by a matrix of exponents, the logarithmic Jacobian is the determinant of that matrix; this is why the logarithmic form is the right one.

*Example (trivial absolute values).* Let $L$ be trivially valued and separable over $k$, for instance $k$ perfect. Every monomial chart is $(L;\,;\,;w)$ with $w$ a separating transcendence basis (Proposition 20.4.2), each dominates every other, and $\operatorname{logJac}(C, C') = \det(\partial'_m(w_l))$ is the determinant of the matrix that expresses $(dw_l)$ in the basis $(dw'_m)$, which is nonzero. Its absolute value is $1$. So $L$ is full.

*Non-example (a chart that does not dominate).* For E4, $C'' = (k[x, y]_{(x, y)};\ x, y + x^2;\ ;\ )$ is a monomial chart: $\mathfrak m_R = (x, y + x^2)$, and $|y + x^2| = e^{-\sqrt2}$, so the values are still independent. It does not dominate $C$. If $y = ex^a(y + x^2)^b$ with $e \in R^\times$, comparing values gives $a + b\sqrt2 = \sqrt2$, so $a = 0$ and $b = 1$, and $y/(y + x^2)$ would be a unit of the factorial ring $R$; but $y$ and $y + x^2$ are prime elements generating different ideals, since $x^2 \notin yR$. So $y$ is not a monomial of $C''$.

*Example (a logarithmic Jacobian of absolute value less than $1$).* Let $L = k(x, y)$ be the corank one point of Example 20.1.10, with $\ell = \ell_1$ and $C = (k[x, y]_{(x, y)};\ x;\ y;\ )$. Put $z = x/y$ and $\varepsilon = y^\ell/x^{\ell - 1}$. Then $\varepsilon z^\ell = x$ and $\varepsilon z^{\ell - 1} = y$, so $L = k(z, \varepsilon)$. The values are $|z| = e^{-1 + q_1} = e^{-1/\ell}$ and $|\varepsilon| = e^{-\ell q_1 + \ell - 1} = 1$, and $\varepsilon - 1 = P_1(y)/x^{\ell - 1}$ with $P_1 = Y^\ell - x^{\ell - 1}$; by Example 20.1.10 (4), $|P_1(y)| = e^{-q_2}\,|\ell y^{\ell - 1}| = e^{-q_2 - (\ell - 1)q_1}$, so $|\varepsilon - 1| = e^{-q_2 + q_1} < 1$. The algebra $k[z, \varepsilon]$ is an affine model, and its centre is the maximal ideal $(z, \varepsilon - 1)$, since it lies in the centre and the centre is a proper ideal. So $C' = (k[z, \varepsilon]_{(z, \varepsilon - 1)};\ z;\ \varepsilon - 1;\ )$ is a monomial chart, with $r = c = 1$, $s = 0$ and residue field $k$. It dominates $C$: $x = \varepsilon z^\ell$ is a monomial of $C'$, $y = \varepsilon z^{\ell - 1}$ lies in $R'$, so $k[x, y] \subseteq R'$, and a polynomial $h$ with $h(0, 0) \ne 0$ has $|h(x, y)| = 1$, hence is a unit of $R'$ by Lemma 20.1.3 (b); and for $f = g(z, \varepsilon)/h(z, \varepsilon) \in R'$ with $h(0, 1) \ne 0$, the element $b = (xy)^Nh(z, \varepsilon)$ is, for $N$ at least $\ell$ times the degrees of $g$ and $h$, a polynomial in $x, y$ (since $z^i\varepsilon^j = x^{i - j(\ell - 1)}y^{j\ell - i}$), a unit of $R'$ times $z^{N(2\ell - 1)}$, and $fb = (xy)^Ng(z, \varepsilon) \in k[x, y]$. The logarithmic derivations of $C'$ are $D'_1 = z\partial_z$ and $D'_2 = \partial_\varepsilon$, in the coordinates $z$ and $\varepsilon - 1$. From $x = \varepsilon z^\ell$ and $y = \varepsilon z^{\ell - 1}$,
$$\operatorname{logJac}(C, C') = \det\begin{pmatrix}D'_1(x)/x & D'_2(x)/x\\ D'_1(y) & D'_2(y)\end{pmatrix} = \det\begin{pmatrix}\ell & \varepsilon^{-1}\\ (\ell - 1)y & z^{\ell - 1}\end{pmatrix} = \ell z^{\ell - 1} - (\ell - 1)z^{\ell - 1} = z^{\ell - 1},$$
of absolute value $e^{-(\ell - 1)/\ell} = |y| < 1$. The inverse determinant has absolute value $1/|y| > 1$.

Over a perfect field, valued function fields of corank $0$ are full (Proposition 20.4.7). We do not know a field that is not full; the natural candidate, $k(x, y)$ with $x = t$ and $y = \sum_{j \ge 1}t^{j!}$, has translations of radius $0$ (Section 21.1), and we do not know whether it is full.

### Regular local charts and coordinate translations

The translations that Statement C must control come from the frames of Chapter 11 and are written in coordinates that need not be monomial in the strict sense of (C2): the values of the parameters may be dependent. So we relax (C2) and keep the rest.

**Definition 20.1.7 (regular local chart, coordinate translation, cap, radius, tight).** Let $L$ be a valued function field.

(a) A *regular local chart* of $L$ is a tuple $\sigma = (R; z_1, \dots, z_r; y_1, \dots, y_c; w_1, \dots, w_s)$ with $R = R_A$ for an affine model $A$ and $z_i, y_j, w_l \in R$, such that (C1) holds, $z_i \ne 0$ and $|z_i| < 1$ for all $i$, $|y_j| < 1$ for all $j$, the residues $\bar w_l$ are algebraically independent over $k$ with $\kappa(R)$ separable algebraic over $k(\bar w)$, and $r + c + s = \operatorname{trdeg}_kL$. The coordinates $\xi$ and the elements $n_l$ are defined as after Definition 20.1.2.

(b) A *coordinate translation* along the coordinate $\xi_l$ of $\sigma$ is a Hasse-Schmidt map $\alpha \colon L \to L[[X]]$ in one variable $X$ (Definition 18.2.1) with
$$\alpha(\xi_l) = \xi_l + n_lX, \qquad \alpha(\xi_m) = \xi_m \ (m \ne l), \qquad \alpha(c) = c \ (c \in k),$$
together with a number $\operatorname{cap}(\alpha) \in (0, 1)$, its *cap*. We write $\operatorname{coeff}_e\alpha(f)$ for the coefficient of $X^e$ in $\alpha(f)$.

(c) For $\rho > 0$, $\alpha$ is *norm-nonincreasing at* $\rho$ if $|\operatorname{coeff}_e\alpha(f)|\rho^e \le |f|$ for all $f \in L$ and $e \ge 0$. The *radius* of $\alpha$ is $r(\alpha) = \sup\{\rho > 0 : \alpha \text{ is norm-nonincreasing at } \rho\}$, with $\sup\emptyset = 0$; it is the radius of the Hasse-Schmidt map $\alpha$ in the sense of Definition 18.3.2.

(d) $\alpha$ is *tight at* $\rho$ if it is norm-nonincreasing at $\rho$ and $|\operatorname{coeff}_e\alpha(f)|\rho^e = |f|$ for some $f \ne 0$ and some $e \ge 1$.

Node: SG0V102007 · Lean: `Singularity.Charts.IsRegularLocalChart`

Lean: `Singularity.Charts.IsRegularLocalChart`, with the coordinate translations `Singularity.Charts.IsCoordinateTranslation`, their radius `Singularity.Charts.IsCoordinateTranslation.radius` and tightness `Singularity.Charts.IsTightAt`.

Sections 8.3 and 21.1 write $s$ for the number $\rho$; here $s$ is the number of residue coordinates. Every monomial chart is a regular local chart: (C1) puts the $z_i$ and $y_j$ into $\mathfrak m_R$, so their absolute values are less than $1$, and $z_i \ne 0$ because $|z_i|$ is part of a multiplicatively independent family. The cap plays no role in this chapter; Statement C uses it to bound the radii of new variables. In terms of the Gauss norm of Definition 18.3.1, $\alpha$ is norm-nonincreasing at $\rho$ exactly when $\lVert\alpha(f)\rVert_\rho \le |f|$ for all $f \in L$, and then $\lVert\alpha(f)\rVert_\rho = |f|$, since the constant term of $\alpha(f)$ is $f$.

*Examples.* For E4, the translation along the monomial coordinate $x$ of $C = (k[x, y]_{(x, y)}; x, y;\,;)$ is $\alpha(x) = x(1 + X)$, $\alpha(y) = y$; on a polynomial, $\alpha(f)(X) = f(x(1 + X), y)$. The same ring with $x$ monomial and $y$ non-monomial, $\sigma = (k[x, y]_{(x, y)}; x; y;)$, is a regular local chart of E4 that is not a monomial chart, since $\operatorname{rr} = 2$; its translation along $y$ is $\alpha(x) = x$, $\alpha(y) = y + X$, while the translation along $y$ in $C$ is $\alpha(y) = y(1 + X)$. The radius depends on this choice: we compute it after Lemma 20.1.9.

*Non-examples.* The tuple $(k[x, y]_{(x, y)}; x; ;)$ is not a regular local chart of E4: (C1) fails and $1 \ne 2$. The ring map of $k(x, y)$ that fixes $x$ and sends $y$ to $y + xX$ is a Hasse-Schmidt map, but not a coordinate translation of either chart above, because the coefficient $x$ of $X$ in the image of $y$ is neither $1$ nor $y$, the coefficients for the two charts.

Over every F-finite field the coordinate translations exist and are unique, and they are exact flows. Over an imperfect field this uses the condition $\alpha(c) = c$ of Definition 20.1.7 (b): the values on the coordinates alone do not determine a Hasse-Schmidt map, which may still move a $p$-basis of $k$.

**Lemma 20.1.8 (coordinates of a regular local chart).** Let $\sigma = (R; z; y; w)$ be a regular local chart of a valued function field $L$, with coordinates $\xi$, and let $B_k$ be a $p$-basis of $k$.

(a) $B_k \cup \{\xi_1, \dots, \xi_n\}$ is a $p$-basis of $L$ with $\lvert B_k\rvert + n$ elements, $L/k$ is separable, and $\xi$ is a separating transcendence basis of $L/k$. If $k$ is perfect, $\xi$ is a $p$-basis of $L$.

(b) For each $l$ there is exactly one Hasse-Schmidt map $\alpha$ of $L$ in one variable with $\alpha(\xi_l) = \xi_l + n_lX$, $\alpha(\xi_m) = \xi_m$ for $m \ne l$, and $\alpha(b) = b$ for $b \in B_k$. It fixes $k$, and it is the only Hasse-Schmidt map with these values on $\xi$ that fixes $k$. So it is the coordinate translation along $\xi_l$ up to the choice of a cap, and it is the translation $\theta_{\xi_l, n_l}$ of Definition 18.2.5 along the finite $p$-basis $B_k \cup \{\xi_1, \dots, \xi_n\}$, with $X$ in place of $t$. For a Hasse-Schmidt map of $L$ that fixes the $\xi_m$ with $m \ne l$, fixing $k$ and fixing $B_k$ are equivalent. If $k$ is perfect, every Hasse-Schmidt map fixes $k$, and $\alpha$ is the only Hasse-Schmidt map with the stated values on $\xi$.

(c) If $\xi_l$ is a non-monomial or residue coordinate, $\alpha$ is iterative: $\alpha^{(Y)} \circ \alpha^{(X)} = \alpha^{(X + Y)}$. If $\xi_l$ is a monomial coordinate, $\alpha$ has the multiplicative law: $\alpha^{(Y)} \circ \alpha^{(X)} = \alpha^{(X + Y + XY)}$.

Here $\alpha^{(Y)} \circ \alpha^{(X)}$ means $\alpha$ followed by $\alpha$ with variable $Y$ applied coefficientwise, and $\alpha^{(X + Y + XY)}(f)$ is $\alpha(f)$ with $X + Y + XY$ substituted for $X$, as in Definition 18.2.2.

Node: SG0V102008 · Lean: `Singularity.Charts.IsRegularLocalChart.existsUnique_isCoordinateTranslation`

Lean: part (a) is `Singularity.Charts.IsRegularLocalChart.isPBasis_union_coord`, with the separating transcendence basis of Lemma 13.3.3(a), `Singularity.Monomialization.IsRegularLocalChart.isTranscendenceBasis_coord`; part (b) is `Singularity.Charts.IsRegularLocalChart.existsUnique_isCoordinateTranslation`, with `Singularity.map_algebraMap_eq_C_of_isPBasis` (a map that fixes $B_k$ fixes $k$); part (c) is `Singularity.Charts.IsCoordinateTranslation.isIterative` for non-monomial and residue coordinates and `Singularity.Charts.IsCoordinateTranslation.extendCoeffwise_eq_subst` for monomial coordinates.

*Proof.* (a) The proof of Lemma 20.1.3 (c) used only (C1), the residue condition of (C3) and the count (C4), and all of these hold for $\sigma$. If $k$ is perfect, $B_k$ is empty.

(b) By (a), $B = B_k \cup \{\xi_1, \dots, \xi_n\}$ is a finite $p$-basis of $L$. Theorem 18.2.4, with one variable and $P_{\xi_l} = \xi_l + n_lX$, $P_{\xi_m} = \xi_m$ for $m \ne l$ and $P_b = b$ for $b \in B_k$, gives exactly one ring homomorphism $\alpha \colon L \to L[[X]]$ with constant term the identity and these values. By Definition 18.2.5 it is $\theta_{\xi_l, n_l}$.

It fixes $k$. Let $c \in k$ and $e \ge 1$. By Theorem 3.2.3 (c) applied to $k$, $c = \sum_\beta c_\beta^{p^e}b^\beta$, a finite sum with $c_\beta \in k$ and $b^\beta$ monomials in the elements of $B_k$. Write $\alpha(c_\beta) = c_\beta + \mu_\beta$ with $\mu_\beta \in XL[[X]]$. Since $\alpha$ is a ring homomorphism that fixes $B_k$,
$$\alpha(c) = \sum_\beta\bigl(c_\beta + \mu_\beta\bigr)^{p^e}b^\beta = c + \sum_\beta\mu_\beta^{p^e}b^\beta \in c + X^{p^e}L[[X]].$$
As $e$ is arbitrary, $\alpha(c) = c$. This is the argument of Lemma 11.1.11, part 1.

Conversely, a Hasse-Schmidt map that fixes $k$ fixes $B_k \subseteq k$, and one that fixes $B_k$ and the $\xi_m$ with $m \ne l$ fixes $k$ by the argument just given, which used only these values. So a Hasse-Schmidt map with the stated values on $\xi$ fixes $k$ if and only if it fixes $B_k$, and then it is $\alpha$ by the uniqueness in Theorem 18.2.4. If $k$ is perfect, $B_k$ is empty, so the condition is empty; this is also Lemma 18.2.3.

(c) Both $\alpha^{(Y)} \circ \alpha^{(X)}$ and the substituted map are ring homomorphisms $L \to L[[X, Y]]$ with constant term the identity, and both fix $\xi_m$ for $m \ne l$ and every $b \in B_k$. On $\xi_l$, if $n_l = 1$, the first gives $\alpha^{(Y)}(\xi_l + X) = \xi_l + Y + X$, which is $\alpha^{(X + Y)}(\xi_l)$. If $n_l = \xi_l$, it gives $\alpha^{(Y)}(\xi_l(1 + X)) = \xi_l(1 + Y)(1 + X) = \xi_l(1 + (X + Y + XY))$, which is $\alpha^{(X + Y + XY)}(\xi_l)$. By the uniqueness in Theorem 18.2.4 with two variables, the two maps agree. $\square$

For non-monomial and residue coordinates, part (c) is also Corollary 18.2.6 (b) with $\lambda = 1$, applied to the $p$-basis $B_k \cup \{\xi_1, \dots, \xi_n\}$. Over an imperfect $k$ the condition on $k$ in (b) cannot be dropped. Let $k = \mathbb F_p(s)$ and $L = k(x)$ with $|x| = e^{-1}$, and take the regular local chart $(k[x]_{(x)};\,;\,x;\,)$, with the single non-monomial coordinate $x$ and $n_1 = 1$. By Theorem 3.2.4 (a), $\{s, x\}$ is a $p$-basis of $L$, and Theorem 18.2.4 gives a Hasse-Schmidt map $\gamma$ with $\gamma(x) = x + X$ and $\gamma(s) = s + X$. It has the values of (b) on the coordinate and moves $s$, so it is not a coordinate translation; the coordinate translation is the map with $\alpha(x) = x + X$ and $\alpha(s) = s$, which is $f \mapsto f(x + X)$ on $k(x)$. The maps of the theory that may move $k$ are the generic flows, which are only near the identity on $k$ (Definition 20.3.6).

The radius is controlled by two facts: the values at which $\alpha$ is norm-nonincreasing form an interval, and it is enough to test elements of a subring that generates $L$.

**Lemma 20.1.9 (the radius).** Let $\alpha$ be a coordinate translation along the coordinate $\xi_l$ of a regular local chart $\sigma$ of a valued function field $L$.

(a) The set of $\rho > 0$ at which $\alpha$ is norm-nonincreasing is empty or the interval $(0, r(\alpha)]$, and
$$r(\alpha) \le |\xi_l|/|n_l| \le 1.$$
In particular $r(\alpha) = 1$ is possible only for a monomial or residue coordinate, $r(\alpha) \le |y_j| < 1$ for a non-monomial coordinate $y_j$, and $\alpha$ is tight at $\rho$ only if $\rho = r(\alpha)$.

(b) Let $D \subseteq L$ be a subring with $\operatorname{Frac}D = L$, and $\rho > 0$. If $|\operatorname{coeff}_e\alpha(f)|\rho^e \le |f|$ for all $f \in D$ and $e \ge 0$, then $\alpha$ is norm-nonincreasing at $\rho$.

Node: SG0V102009 · Lean: `Singularity.Charts.IsCoordinateTranslation.isNormNonincreasingAt_iff`

Lean: (a) is `Singularity.Charts.IsCoordinateTranslation.isNormNonincreasingAt_iff` and `Singularity.Charts.IsCoordinateTranslation.radius_le`, with the clause on tightness `Singularity.Charts.IsCoordinateTranslation.radius_eq_of_isTightAt`, and (b) is `Singularity.Charts.IsCoordinateTranslation.isNormNonincreasingAt_of_isFractionRing`.

*Proof.* (a) The coordinate $\xi_l$ is nonzero: otherwise $\alpha(\xi_l) = \alpha(0) = 0$, while $\xi_l + n_lX$ has the nonzero coefficient $n_l$ at $X$ (for a monomial coordinate $n_l = z_l \ne 0$). So $\alpha$ is not the identity. By Lemma 18.3.3 the set in question is empty, or $(0, \infty)$, or $(0, \sigma(\alpha)^{-1}]$, and the second case happens only for the identity. If $\alpha$ is norm-nonincreasing at $\rho$, the element $f = \xi_l$ and $e = 1$ give $|n_l|\rho \le |\xi_l|$. So the set is bounded by $|\xi_l|/|n_l|$, and when it is nonempty it equals $(0, r(\alpha)]$. The bound is $|z_l|/|z_l| = 1$ for a monomial coordinate, $|y_j| < 1$ for a non-monomial coordinate, and $|w_l| = 1$ for a residue coordinate, whose residue is transcendental and so nonzero. If $\alpha$ is tight at $\rho$ with witnesses $f \ne 0$ and $e \ge 1$, then $\operatorname{coeff}_e\alpha(f) \ne 0$, and for every $\rho' > \rho$ we get $|\operatorname{coeff}_e\alpha(f)|\rho'^e > |f|$; so $\alpha$ is not norm-nonincreasing at any $\rho' > \rho$, and $\rho = r(\alpha)$.

(b) For a series $h = \sum_eh_eX^e \in L[[X]]$ let $\lVert h\rVert_\rho = \sup_e|h_e|\rho^e$ (Definition 18.3.1). The coefficient of $X^e$ in $gh$ is $\sum_{i + j = e}g_ih_j$, so $\lVert gh\rVert_\rho \le \lVert g\rVert_\rho\lVert h\rVert_\rho$ by the ultrametric inequality. Let $f = a/b$ with $a, b \in D$ and $b \ne 0$. Then $\alpha(b) = b(1 + G)$ with $G \in XL[[X]]$ and $\lVert G\rVert_\rho = \lVert\alpha(b)\rVert_\rho/|b| \le 1$, using the hypothesis for $b$ (the constant term $1$ of $1 + G$ does not count in $G$). The series $\sum_{m \ge 0}(-G)^m$ converges $X$-adically, since $G^m \in X^mL[[X]]$, so each of its coefficients is a finite sum of coefficients of the $G^m$, each with $\lVert G^m\rVert_\rho \le 1$; hence $(1 + G)^{-1} = \sum_m(-G)^m$ has $\lVert(1 + G)^{-1}\rVert_\rho \le 1$. Since $\alpha$ is a ring homomorphism, $\alpha(f) = \alpha(a)\,b^{-1}(1 + G)^{-1}$, and
$$\lVert\alpha(f)\rVert_\rho \le \lVert\alpha(a)\rVert_\rho\,|b|^{-1} \le |a|/|b| = |f|.$$
This is the claim. $\square$

Part (b) appears again as Lemma 21.1.8 (a). Part (a) gives $r(\alpha) < \infty$ for every coordinate translation, and shows that the radius of a translation along a non-monomial coordinate is strictly less than $1$.

*Example (the radius at E4).* Let $\alpha$ be the translation along $x$ of the E4 chart $C = (k[x, y]_{(x, y)}; x, y;\,;)$. For $f = \sum_{i, j}f_{ij}x^iy^j \in k[x, y]$,
$$\alpha(f) = \sum_{i, j}f_{ij}x^i(1 + X)^iy^j, \qquad \operatorname{coeff}_e\alpha(f) = \sum_{i, j}\binom{i}{e}f_{ij}x^iy^j.$$
Each binomial coefficient is $0$ or a unit of the prime field, and the absolute value of a polynomial is the largest absolute value of its terms, so $|\operatorname{coeff}_e\alpha(f)| \le \max\{|x^iy^j| : f_{ij} \ne 0\} = |f|$. By Lemma 20.1.9 (b) with $D = k[x, y]$ and $\rho = 1$, $\alpha$ is norm-nonincreasing at $1$, and by (a), $r(\alpha) = 1$. It is tight at $1$: $f = x$ and $e = 1$ give $|\operatorname{coeff}_1\alpha(x)| = |x|$. In the regular local chart $\sigma = (k[x, y]_{(x, y)}; x; y;)$ the translation along $y$, $y \mapsto y + X$, is norm-nonincreasing at $|y| = e^{-\sqrt2}$ by the same computation, since $|\operatorname{coeff}_e\alpha(f)| \le \max|f_{ij}x^iy^{j - e}| \le |f||y|^{-e}$, and by (a) its radius is $|y|$, tight with $f = y$.

### A point of corank one

The point of Example 18.3.9 is the simplest valuation that is neither Abhyankar nor divisorial. We now write down its chart and compute the radius of the translation along its non-monomial coordinate. In contrast with E4, the radius is not attained, and the bounds that approach it come from a sequence of polynomials, one for each prime $\ell_m \ne p$.

**Example 20.1.10 (a chart at the corank one point).** Let $\ell_1 < \ell_2 < \cdots$ be the primes different from $p$, $q_m = 1 - 1/\ell_m$, and in $\kappa((t^{\mathbb R}))$ let $x = t$ and $y = \sum_{m \ge 1}t^{q_m}$. Let $L = k(x, y)$ with the restricted absolute value, as in Example 18.3.9, which calls the variable of the Hahn field $x$ instead of $t$ and the variable of Hasse-Schmidt maps $t$ instead of $X$. Then:

1. $C = (k[x, y]_{(x, y)};\ x;\ y;\ )$ is a monomial chart of $L$, with $r = 1$, $c = 1$ and $s = 0$;
2. the coordinate translation $\alpha$ along the non-monomial coordinate $y$ is $\alpha(f)(X) = f(x, y + X)$, it is iterative, and $r(\alpha) = e^{-1} = |x|$;
3. $\alpha$ is tight at no $\rho > 0$;
4. let $P_0 = Y$ and, for $m \ge 1$, let $P_m \in k(x)[Y]$ be the minimal polynomial of $c_m = \sum_{i \le m}t^{q_i}$ over $k(x)$, so that $P_1 = Y^{\ell_1} - x^{\ell_1 - 1}$; then for every $m \ge 0$
$$\Bigl|\frac{P_m(y)}{P'_m(y)}\Bigr| = e^{-q_{m + 1}} = |x|^{q_{m + 1}},$$
and these numbers decrease to $|x|$.

*Proof.* (1) By Example 18.3.9 (1), $y$ is transcendental over $k(x)$, so $\operatorname{trdeg}_kL = 2$. The algebra $k[x, y]$ is an affine model with centre $(x, y)$ (the examples after Definition 20.1.1), so $R = k[x, y]_{(x, y)}$ and (C1) holds. The field $L$ lies in the Hahn field $k((t^{\mathbb Q}))$, whose value group is $e^{\mathbb Q}$ and whose residue field is $k$; so $\operatorname{rr}(L) = 1$ and $s(L) = 0$, as computed after Example 18.3.9. Hence (C2) holds with $r = 1$, since $|x| = e^{-1} \ne 1$; (C3) holds with $s = 0$, since $\kappa(R) = k$; and $1 + 1 + 0 = 2$ is (C4).

(2) The translation fixes $k$ and $x$, so it fixes $k[x]$ and, being a ring homomorphism, $k(x)$. By Example 18.3.9 (2) there is exactly one Hasse-Schmidt map of $L$ that is the identity on $k(x)$ and sends $y$ to $y + X$, namely $f \mapsto f(x, y + X)$, and it is iterative. This holds for every F-finite $k$, perfect or not. By Example 18.3.9 (3) and (4), $\alpha$ satisfies (F1) and (F3) at $e^{-1}$, so by Lemma 18.3.5, $r(\alpha) = e^{-1}$.

(3) By Lemma 20.1.9 (a), $\alpha$ could be tight only at $r(\alpha) = e^{-1}$. Tightness at $e^{-1}$ means that some $f \ne 0$ and $e \ge 1$ have $(|\operatorname{coeff}_e\alpha(f)|/|f|)^{1/e} = e = r(\alpha)^{-1}$, that is, that the supremum $\sigma(\alpha)$ of Lemma 18.3.3 is attained; Lemma 18.3.5 excludes this.

(4) For $m = 0$, $|P_0(y)/P'_0(y)| = |y| = e^{-q_1}$. For $m \ge 1$, $P_m$ is the polynomial $G_m$ of Step 4 of the proof of Example 18.3.9, and that step shows $|\operatorname{coeff}_1\alpha(P_m(y))| = |P'_m(y)| = e^{q_{m + 1}}|P_m(y)|$, which is the claim. The element $c_1 = t^{(\ell_1 - 1)/\ell_1}$ generates $k(x^{1/\ell_1})$ over $k(x)$, because $\ell_1 - 1$ is prime to $\ell_1$, so its minimal polynomial has degree $\ell_1$ and is $Y^{\ell_1} - x^{\ell_1 - 1}$. The numbers $q_m$ increase to $1$, so the $e^{-q_{m+1}}$ decrease to $e^{-1}$. $\square$

Lean: part (1) is `Singularity.Charts.CorankOnePoint.isMonomialChart_corankOne`. Part (2) is `Singularity.Charts.CorankOnePoint.radius_eq_absVal_x` and part (3) is `Singularity.Charts.CorankOnePoint.not_isTightAt`. Both go through the map $g(Y) \mapsto g(y)$ of $k(x)(Y)$ onto $k(x, y)$, `Singularity.Charts.CorankOnePoint.evL`, which carries the translation of $k(x)(Y)$ in Example 18.3.9 to the translation along $y$, `Singularity.Charts.CorankOnePoint.comp_evL`, so that the two radii agree, `Singularity.Charts.CorankOnePoint.radius_eq_translation_radius`, by `Singularity.HasseSchmidtMap.radius_eq_of_ringEquiv`. Part (4) is not in Lean.

*The first ratio directly.* Write $\ell = \ell_1$ and $y = x^{q_1}(1 + \delta)$ with $\delta = \sum_{m \ge 2}t^{q_m - q_1}$, so $|\delta| = e^{-(q_2 - q_1)}$. Since $\ell q_1 = \ell - 1$,
$$P_1(y) = x^{\ell - 1}\bigl((1 + \delta)^\ell - 1\bigr) = x^{\ell - 1}\Bigl(\ell\delta + \binom{\ell}{2}\delta^2 + \dots + \delta^\ell\Bigr).$$
As $\ell \ne p$, the integer $\ell$ is a unit of the prime field, so $|\ell\delta| = |\delta|$, and the other terms are smaller; hence $|P_1(y)| = e^{-(\ell - 1) - (q_2 - q_1)}$. Also $P'_1(y) = \ell y^{\ell - 1}$ has absolute value $e^{-(\ell - 1)q_1}$. The ratio is $e^{-q_2 + q_1 - (\ell - 1)(1 - q_1)}$, and $(\ell - 1)(1 - q_1) = (\ell - 1)/\ell = q_1$, so the ratio is $e^{-q_2}$.

Each $P_m$ gives the bound $r(\alpha) \le |P_m(y)|/|P'_m(y)| = e^{-q_{m+1}}$, by the element $f = P_m(y)$ and $e = 1$, since $\operatorname{coeff}_1\alpha(P_m(y)) = P'_m(y)$. The bounds decrease to the radius but never reach it, and Example 18.3.9 (3) shows that no other element reaches it either. The polynomials $P_m$ are the key polynomials of the valuation (Section 20.5); Worked example 20.4.6 uses them to choose a chart after a new variable of a given radius is adjoined, one level for each interval $(e^{-q_{m+1}}, e^{-q_m})$. The monomial coordinate behaves differently: the translation along $x$ in $C$ has $\operatorname{coeff}_1\alpha(x) = x$, so its radius is at most $1$, and Exercise 20.6.4 computes the translation along $x$ in the chart of $k(x)$ in which $x$ is regarded as non-monomial.

The section has fixed the charts at a point of the link and the translations along their coordinates. A chart is a regular local ring at the centre with a regular system of parameters split into monomial and non-monomial coordinates, completed by residue coordinates; together with a $p$-basis of $k$ its coordinates are a $p$-basis of $L$, and each of them carries a unique exact translation that fixes $k$, additive or multiplicative. The radius of a translation is at most $1$, and at most the value of the coordinate for a non-monomial one. At an Abhyankar point it can be attained, as at E4, and at a point of positive corank it can be a limit that is not attained, as at the point of Example 20.1.10. Section 20.2 places all these fields in one Hahn field, where the symmetries that the charts must respect become automorphisms.
