---
title: "What arcs cannot reach"
nodes: []
sources: [IR15, Kap42, KK05, KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## What arcs cannot reach

The tools of Sections 11.1 to 11.3 see a variety through its arcs $\operatorname{Spec} K[[t]] \to X$. This section proves that the valuations given by such arcs are exactly the discrete valuations of rank one, and so they never lie in the open parts of Layer I (Definition 4.4.1). The divisorial valuations, which the cylinders reach (Corollary 11.3.4), already have local uniformization. So arcs over fields give invariants and tests, and they give no new case of local uniformization. Then we state the two open targets of the plan that try to go past this limit: G11.6, uniform approximation, and G11.2, a jet distance that drops. Remark 11.4.4 and the implication in Problem 11.4.5 are [U]. Problem 11.4.6 is the statement of an open target and nothing more.

### Setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$, $X$ is a variety over $k$ of dimension $m \ge 1$, and $F = k(X)$. A valuation of $F/k$ is a valuation of $F$ that is trivial on $k$. We keep the notation of Chapter 4: $\Gamma$ is the value group, $\kappa_\nu$ the residue field, $d = \operatorname{trdeg}_k \kappa_\nu$, and $r$ the rational rank. The *center* of a valuation $\nu$ on $X$ is the point $\xi \in X$, if it exists, such that $\mathcal{O}_{X, \xi} \subseteq R_\nu$ and $\mathfrak{m}_\xi = \mathfrak{m}_\nu \cap \mathcal{O}_{X, \xi}$.

### Arc valuations

**Definition 11.4.1 (arc valuations).** Let $K \supseteq k$ be a field and let $\gamma \colon \operatorname{Spec} K[[t]] \to X$ be an arc. The arc is *fat* if the generic point of $\operatorname{Spec} K[[t]]$ maps to the generic point of $X$. For a fat arc with center $\xi = \gamma(0)$, the map $\gamma^* \colon \mathcal{O}_{X, \xi} \to K[[t]]$ is injective, so it extends to $F \to K((t))$, and we put $\nu_\gamma = \operatorname{ord}_t \circ \gamma^* \colon F^\times \to \mathbb{Z}$. A valuation of $F/k$ is an *arc valuation* on $X$ if it is $\nu_\gamma$ for a fat arc $\gamma$ whose center is not the generic point of $X$.

Status: a definition. An arc is fat if and only if it lies in no $Z_\infty$ for a proper closed subset $Z \subsetneq X$. So the generic point of an irreducible cylinder that is not thin is a fat arc, since $Z_\infty$ is closed (Definition 11.1.5 and Lemma 11.1.9).

**Proposition 11.4.2 (arc valuations are the discrete valuations).** Let $\nu$ be a nontrivial valuation of $F/k$.

1. If $\nu = \nu_\gamma$ for a fat arc $\gamma$ over $K$ with center $\xi$, then $\nu$ has the center $\xi$ on $X$, $\Gamma \cong \mathbb{Z}$, so $\nu$ has rank one and rational rank one, and $\kappa_\nu$ embeds in $K$ over $k$.
2. If $\Gamma \cong \mathbb{Z}$ and $\nu$ has a center $\xi$ on $X$, then $\nu = \nu_\gamma$ for a fat arc $\gamma$ over $K = \kappa_\nu$ with center $\xi$.

So the arc valuations on $X$ are the valuations of $F/k$ with value group $\mathbb{Z}$ and a center on $X$.

Status: proved here, elementary. Part 2 uses the theorem of Cohen on coefficient fields (cited). The project notes call part 1 [U, elementary]. The proof below removes the [U].

Lean: not in Lean.

*Proof.* 1. Let $\mathfrak{p} = \ker \gamma^*$, a prime of $\mathcal{O}_{X, \xi}$. The generic point of $\operatorname{Spec} K[[t]]$ maps to the point $\mathfrak{p}$, and $\gamma$ is fat, so $\mathfrak{p}$ is the generic point and $\mathfrak{p} = 0$. So $\gamma^*$ extends to a field map $F \to K((t))$ over $k$, and $\nu = \operatorname{ord}_t \circ \gamma^*$ is a valuation of $F$, trivial on $k$, with $R_\nu = (\gamma^*)^{-1}(K[[t]])$ and $\mathfrak{m}_\nu = (\gamma^*)^{-1}(t K[[t]])$. Since $\gamma^*(\mathcal{O}_{X, \xi}) \subseteq K[[t]]$, we have $\mathcal{O}_{X, \xi} \subseteq R_\nu$. Since $\gamma$ maps the closed point to $\xi$, we have $(\gamma^*)^{-1}(t K[[t]]) \cap \mathcal{O}_{X, \xi} = \mathfrak{m}_\xi$, so $\xi$ is the center. The value group $\Gamma$ is a subgroup of $\mathbb{Z}$. It is not zero: since $\xi$ is not the generic point, there is $0 \ne g \in \mathfrak{m}_\xi$, and $\nu(g) \ge 1$. So $\Gamma \cong \mathbb{Z}$. The map $\gamma^*$ induces an injective map $R_\nu / \mathfrak{m}_\nu \to K[[t]]/(t) = K$ over $k$.

2. Let $\widehat{R}$ be the completion of $R_\nu$. It is a complete discrete valuation ring that contains $k$, with residue field $\kappa_\nu$. Since $k$ is perfect, $\kappa_\nu$ is separable over $k$, so $\widehat{R}$ has a coefficient field that contains $k$, by the theorem of Cohen (Matsumura, Commutative Ring Theory, Theorem 28.3). With a uniformizer $t$ this gives $\widehat{R} \cong \kappa_\nu[[t]]$ over $k$. Let $\gamma^*$ be the composite $\mathcal{O}_{X, \xi} \subseteq R_\nu \to \widehat{R} \cong \kappa_\nu[[t]]$. It is injective, so the arc $\gamma$ is fat. It maps $\mathfrak{m}_\xi$ into $t \kappa_\nu[[t]]$, so its center is $\xi$. The valuation $\operatorname{ord}_t$ on $\widehat{R}$ restricts to $\nu$ on $R_\nu$ (both are normalized with value $1$ at a uniformizer of $R_\nu$, and $R_\nu$ is dense in $\widehat{R}$), so $\nu_\gamma = \nu$. Since $\nu$ is nontrivial and has center $\xi$, $\xi$ is not the generic point. $\square$

The residue field of an arc valuation can have each transcendence degree $d$ with $0 \le d \le m - 1$. For $d = m - 1$ the valuation is divisorial: by a theorem of Zariski, the valuations of $F/k$ with $\Gamma \cong \mathbb{Z}$ and $d = m - 1$ are the divisorial valuations, for example the valuation $q \operatorname{val}_E$ of the generic arc of a maximal divisorial set (Corollary 11.3.4). For $d = 0$ and $m = 2$, take $X = \mathbb{A}^2$ and the arc $x = t$, $y = \sum_{n \ge 1} t^{n!}$ over $K = k$. The series $y(t)$ is transcendental over $k(t)$, so the arc is fat, and its valuation has $\Gamma = \mathbb{Z}$ and $\kappa_\nu = k$ (Exercise 1).

**Corollary 11.4.3 (arc valuations miss the open parts).** Let $\nu$ be an arc valuation on $X$, and let $m \ge 2$.

1. If $d = 0$, then $\nu$ lies in the cell $(1, m - 1)$, and $(F, \nu)$ is in the complete case. For $m \ge 3$ it is in the complete part of $(1, m - 1)$, and for $m = 2$ it is in the finitely generated part of $(1, 1)$.
2. $\nu$ is in none of the parts $\mathrm{Z}(r, s)$ and $\mathrm{N}(r, s)$ of any cell. In particular it is in no open part of Definition 4.4.1.
3. If $d = 0$ or $d = m - 1$, then $\nu$ has local uniformization.

Status: proved here, elementary given Proposition 11.4.2 and Chapters 3 and 4. Part 3 is cited: it is Theorem 4.3.8 [KK09, Theorem 1.5] for $d = 0$, and Theorem 3.3.1 [KK05] for $d = m - 1$.

Lean: not in Lean.

*Proof.* By Proposition 11.4.2, part 1, $\nu$ has rank one, $r = 1$ and $\Gamma \cong \mathbb{Z}$.

1. With $d = 0$, $\nu$ is in the cell $(1, m - 1)$ by Definition 4.1.1. By Proposition 4.1.6, part 2, $(F, \nu)$ is in the complete case. For $m \ge 3$ we have $s = m - 1 \ge 2$, so this is the complete part by Definition 4.1.7, part 3. For $m = 2$ we have $s = 1$, and $\Gamma$ is finitely generated, so this is the finitely generated part by Definition 4.1.7, part 2.

2. A valuation in $\mathrm{N}(r, s)$ has a value group that is not finitely generated, and $\mathbb{Z}$ is finitely generated. A valuation in $\mathrm{Z}(r, s)$ with $r \ge 2$ has rational rank $r \ge 2$, and $\nu$ has rational rank $1$. The part $\mathrm{Z}(1, m - 1)$ is empty by Theorem 4.1.8, part 3. If $d > 0$, then $\nu$ is in no cell at all, by Definition 4.1.1.

3. For $d = 0$ this is Theorem 4.3.8 with part 1. For $d = m - 1$ we have $r + d = m$, so $\nu$ is an Abhyankar valuation, and Theorem 3.3.1 applies. $\square$

The arc valuations with $1 \le d \le m - 2$ are not in a cell. The plan treats the valuations with $d > 0$ through the ground field step (target G7, Chapter 7), and we do not discuss them here. The proof of part 2 uses only $r = 1$ and $\Gamma \cong \mathbb{Z}$. The same holds for the arcs over $K[[t^{1/N}]]$ and over $K[[t]]$ with a finite base change, since their value groups lie in $\frac{1}{N}\mathbb{Z}$.

### Limits of arcs

**Remark 11.4.4 (Hahn arcs, [U]).** Let $\nu$ be a valuation of $F/k$ of rank one with $\kappa_\nu = k$, centered at $\xi$, with value group $\Gamma \subseteq \mathbb{R}$, and let $\mathbb{Q}\Gamma$ be its divisible hull. The algebraic closure $\overline{F}$, with an extension of $\nu$, has value group $\mathbb{Q}\Gamma$ and residue field $k$. The residue field $k$ is algebraically closed and $\mathbb{Q}\Gamma$ is divisible, so the hypothesis A of Kaplansky holds for $\overline{F}$. By the theorem of Kaplansky on maximal immediate extensions [Kap42], $\overline{F}$, and with it $F$, then embeds over $k$ in the Hahn field $k((t^{\mathbb{Q}\Gamma}))$, compatibly with the valuations. So $\nu = \operatorname{ord}_t \circ \gamma^*$ for a *Hahn arc* $\gamma^* \colon \mathcal{O}_{X, \xi} \to k[[t^{\Gamma_{\ge 0}}]]$, a map to the ring of the series with well ordered support in the nonnegative part of $\mathbb{Q}\Gamma$. This is [U] for the exact form: we did not check the hypotheses of [Kap42] in this form. If $\nu$ is in an open part, the supports of the series $\gamma^*(g)$ are not in any $\frac{1}{N}\mathbb{Z}$ (part $\mathrm{Z}$ with $r \ge 2$, or part $\mathrm{N}$), and for a valuation with defect they can have limit points. A Hahn arc of this kind is not a point of $X_\infty$, and it has no first jet level at which its valuation is fixed. So the arc space reaches the open parts only through limits: sequences of divisorial valuations, inverse systems of cylinders, or Hahn arcs.

The next target asks for the limits to behave well. Let $\nu$ be a valuation of $F/k$ centered at $\xi \in X$. A sequence of divisorial valuations $v_i$ centered at $\xi$ *converges* to $\nu$ if, after a normalization of each $v_i$ by a positive real factor, $v_i(g) \to \nu(g)$ for each $g \in \mathcal{O}_{X, \xi}$. The *center sequence* of a valuation $v$ is the sequence of blowups of $X$ at the successive centers of $v$, each followed by normalization.

**Problem 11.4.5 (G11.6, uniform approximation).** Let $\nu$ be a valuation in a cell $(r, s)$ of $F/k$, centered at $\xi \in X$, and let $v_i \to \nu$ be divisorial valuations centered at $\xi$. Suppose that there is $B$ such that for each $i$ the center sequence of $v_i$ reaches a regular center of $v_i$ within $B$ steps. Then $\nu$ has local uniformization. The arc form of the hypothesis: the maximal divisorial sets $C_X(v_i)$ (Definition 11.3.2) are determined at a jet level $N$ that does not depend on $i$.

Status: open. The project notes call the implication elementary, and the hypothesis is open for the open parts, where it seems to be as hard as $\mathrm{K3}_m(p)$. The implication is [U]. The sketch in the notes says: for $i$ large, the first $B$ centers of $v_i$ and of $\nu$ agree, because $v \mapsto v(g)$ is continuous. This step is not proved. The center of a valuation on a blowup is fixed by conditions $v(g) \ge 0$ and $v(g) > 0$ on finitely many $g$. A strict inequality $\nu(g) > 0$ passes to $v_i$ for $i$ large. A condition $\nu(g) = 0$ does not pass to the limit, so the center of $v_i$ can be a specialization of the center of $\nu$. A proof must control this, for example with a bound that is uniform in the sense of Theorem 11.3.11 (the conjecture $U_d$ of Ishii bounds the number of point blowups for the divisors that compute $\mathrm{mld}_{MJ}$, and it is a statement of the same kind).

### A jet distance that drops

Corollary 11.2.8 gives, for $X = \{z^p = f\}$ over a perfect field, the jet profile $E(f) = (e_m(f))_{m \ge 1}$, with $\mathrm{mld}_{MJ}(0; X) = n - \sup_m e_m(f)$. Section 11.3 shows that $\sup_m e_m(f)$ is defined in every characteristic, with no resolution, and that it is $0$ exactly at regular points. Examples 11.2.10 and 11.2.11 show that it is coarse: it is $1$ for $z^p = xy$, whose singular locus is one point, and for the pinch point, whose singular locus is a line. The plan asks for the full profile to drop.

**Problem 11.4.6 (G11.2, jet distance for the degree $p$ step).** Let $k$ be a perfect field of characteristic $p$, and let $X = \{z^p = f\}$ with $f \in k[x_1, \dots, x_n]$. Is there a bound $N(n, p, \deg f)$ with this property: the truncated jet profile $(e_m(f))_{1 \le m \le N}$ drops in the lexicographic order under one blowup with a regular center in $\mathrm{Sing}\,X$ given by the maximal locus of $E$, and the transform at each point over the center is again of the form $z'^p = f'$ or is regular?

Status: open, a new target of the plan [U]. It is target G11.2 (G_arc2 of the project notes). This handbook states it and claims nothing about it. Section 11.2 gives the dictionary G11.3(a) that turns the integral arcs of $X$ into the arcs of $\mathbb{A}^n$ on which $d f / dt$ vanishes, and the jet fibres G11.3(b) for hypersurfaces (Theorem 11.2.6 and Proposition 11.2.7). The plan calls G11.2 with G11.3 the arc form G5.7 of the degree $p$ step (Chapter 5). A positive answer to Problem 11.4.6, with the general form of G11.3, would give the degree $p$ step G5, and with G5 the theorem of Temkin gives local uniformization on the cells (Chapter 5). This chain is [U], as the plan says.

### Exercises

1. Let $X = \mathbb{A}^2$ and let $\gamma$ be the arc $x = t$, $y = \sum_{n \ge 1} t^{n!}$ over $k$. Show that $y(t)$ is not algebraic over $k(t)$. Hint: if $P(t, y(t)) = 0$ for a nonzero polynomial $P$, compare $y$ with its truncations $y_N = \sum_{n \le N} t^{n!}$, and use that $\operatorname{ord}_t(y - y_N) = (N + 1)!$ grows faster than each linear function of $N!$. Conclude that $\gamma$ is fat, that $\nu_\gamma$ has $\Gamma = \mathbb{Z}$ and $\kappa_\nu = k$, and that $\nu_\gamma$ is in the finitely generated part of the cell $(1, 1)$.
2. Let $\nu$ be the monomial valuation of $k(x, y)$ with $\nu(x) = 1$ and $\nu(y) = \sqrt{2}$. Show that $\nu$ is in the cell $(2, 0)$ and that it is not an arc valuation on $\mathbb{A}^2$. Find divisorial valuations $v_i$ with $v_i \to \nu$.
3. In Exercise 2, take $v_i$ the monomial valuations with $v_i(x) = 1$ and $v_i(y) = p_i / q_i$, for the convergents $p_i / q_i$ of the continued fraction of $\sqrt{2}$. Show that for each $B$ the first $B$ centers of $v_i$ and of $\nu$ in the sequence of point blowups agree for $i$ large. Why does this not prove the implication of Problem 11.4.5 in general?
4. Let $K \supseteq k$ and let $\gamma$ be a fat arc over $K[[t^{1/N}]]$. Show that $\operatorname{ord}_t \circ \gamma^*$ has value group isomorphic to $\mathbb{Z}$, so Corollary 11.4.3 holds for it.
5. Let $\nu$ be a valuation in $\mathrm{N}(1, m - 1)$, with $\Gamma \subseteq \mathbb{Q}$ not finitely generated. Show that for each $N$ there is $g \in \mathcal{O}_{X, \xi}$ with $\nu(g) \notin \frac{1}{N}\mathbb{Z}$, so $\nu$ is not the valuation of an arc over $K[[t^{1/N}]]$ for any $N$.
6. Let $N \ge 1$. Show that the lexicographic order on $\mathbb{Z}_{\ge 0}^N$ is a well order. Conclude that if the truncated profile of Problem 11.4.6 drops at each blowup and the transforms stay of the form $z'^p = f'$ with the same bound $N$, then each sequence of such blowups is finite.

### Status

- Definition 11.4.1 is a definition. Proposition 11.4.2 and Corollary 11.4.3 are proved here, elementary, given the theorem of Cohen and the cited Theorems 3.3.1 and 4.3.8. They are not in Lean.
- Remark 11.4.4 is [U] for the exact form of the embedding.
- Problem 11.4.5 (G11.6) is open. Its implication is [U]: the sketch in the project notes has a gap at the step on centers.
- Problem 11.4.6 (G11.2) is open, a new target [U]. The chain G11.2 and G11.3 to G5 to local uniformization on the cells is [U].

### Notes and references

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942). Used: the embedding of a valued field in a Hahn field, Remark 11.4.4, [U] for the exact form.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS 38 (2005). Used through Theorem 3.3.1.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009). Used through Theorem 4.3.8.
- [IR15] S. Ishii and A. J. Reguera, arXiv:1510.05210. Used: Corollary 3.16, through Corollary 11.3.4.
- The theorem of Cohen on coefficient fields is in H. Matsumura, Commutative Ring Theory, Theorem 28.3.
- The project notes (note 11, Section 3.3) say that motivic measure does not see the valuations of the open parts, since the arcs whose valuation is not divisorial form a set of measure zero. We did not check this, and we do not use it.
