---
title: Honest blowups and descent to the scheme
nodes: [SG0V101205, SG0V101206, SG0V101207, SG0V101208, SG0V101209]
sources: [HS, EGA2, EGA4, ZS2, Lip69]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Honest blowups and descent to the scheme

Proposition 12.1.4 produces a normalized blowup of the normalization $\tilde X$. The one blowup theorem asks for an honest blowup of $X$ itself, along an ideal with zero set $B$. Three elementary lemmas close the gap. The normalized blowup of an ideal $J$ is the blowup of the integral closure of a suitable power of $J$ (Lemma 12.2.2). An ideal of $\tilde X$ that lies in the conductor is an ideal of $X$ with the same blowup (Lemma 12.2.4). And the centre may be multiplied by an ideal that is already invertible on the blowup (Lemma 12.2.5), which is how the centre is pushed into the conductor. Proposition 12.2.6 puts them together, and the proof of Proposition 8.1.10 follows.

None of the results of this section uses a hypothesis on the base field beyond the finiteness of normalization, which holds for schemes of finite type over any field. We state them over an arbitrary field $k$.

### The conductor

Let $X$ be a reduced scheme of finite type over a field and $\nu \colon \tilde X \to X$ its normalization. By Theorem 6.2.4 the morphism $\nu$ is finite: a reduced algebra of finite type over a field has finite integral closure in its total ring of fractions [EGA4, Scholie 7.8.3]. The *conductor* of $X$ is the ideal
$$\mathfrak e = \mathcal Ann_{\mathcal O_X}(\nu_*\mathcal O_{\tilde X}/\mathcal O_X) = \{c \in \mathcal O_X : c\,\nu_*\mathcal O_{\tilde X} \subseteq \mathcal O_X\}.$$

**Lemma 12.2.1 (normalization and conductor).** Let $X$ be a reduced separated scheme of finite type over a field and $\nu \colon \tilde X \to X$ its normalization, with conductor $\mathfrak e$. Then $\mathfrak e$ is a coherent ideal of $\mathcal O_X$ which is also an ideal of $\nu_*\mathcal O_{\tilde X}$, it is the largest ideal of $\nu_*\mathcal O_{\tilde X}$ contained in $\mathcal O_X$, and $V(\mathfrak e)$ is the non-normal locus of $X$. In particular $V(\mathfrak e) \subseteq \operatorname{Sing} X$, and for every pair $(X, B)$ there is an integer $N \ge 0$ with $\mathcal I_B^N \subseteq \mathfrak e$.

Node: SG0V101205 · Lean: in parts, below

Lean: the conductor is coherent, by `Singularity.OneBlowup.conductor_eq_map_conductor` and `Singularity.OneBlowup.ideal_conductorSheaf`, and for $\nu$ finite it is the largest ideal of $\nu_*\mathcal O_{\tilde X}$ contained in $\mathcal O_X$, by `Singularity.OneBlowup.le_comap_conductorSheaf_iff`. The inclusion of the conductor support in B is `Singularity.OneBlowup.support_conductorSheaf_subset`, and a power of B in the conductor is `Singularity.OneBlowup.exists_pow_le_conductorSheaf`. For $X$ reduced, $V(\mathfrak e)$ is the non-normal locus of $X$, by `Singularity.OneBlowup.mem_support_conductorSheaf_iff`. The lemma is proved for $X$ reduced and locally Noetherian, which covers the schemes of the book.

*Proof.* The question is local, so let $X = \operatorname{Spec} A_0$ and $\tilde X = \operatorname{Spec}\tilde A$, with $\tilde A$ the integral closure of $A_0$ in its total ring of fractions, a finite $A_0$-module. The quotient $\tilde A/A_0$ is a finite $A_0$-module, so its annihilator $\mathfrak e$ is an ideal of $A_0$ whose formation commutes with localization: if $\tilde A = \sum_{i=1}^r A_0 o_i$, then $\mathfrak e = \bigcap_i (A_0 : o_i)$, a finite intersection of colon ideals, and colon ideals by elements commute with localization because $A_0 \to S^{-1}A_0$ is flat. Sheafifying gives a coherent ideal. If $c \in \mathfrak e$ and $o \in \tilde A$, then $(co)\tilde A \subseteq c\tilde A \subseteq A_0$, so $co \in \mathfrak e$: the conductor is an ideal of $\tilde A$. Conversely an ideal $\mathfrak c$ of $\tilde A$ with $\mathfrak c \subseteq A_0$ satisfies $\mathfrak c\tilde A = \mathfrak c \subseteq A_0$, so $\mathfrak c \subseteq \mathfrak e$. For a prime $\mathfrak p$ of $A_0$, normalization commutes with localization, so $\tilde A_{\mathfrak p}$ is the normalization of $(A_0)_{\mathfrak p}$, and $\mathfrak e_{\mathfrak p}$ is the annihilator of $\tilde A_{\mathfrak p}/(A_0)_{\mathfrak p}$. Hence $\mathfrak e_{\mathfrak p} = (A_0)_{\mathfrak p}$ if and only if $\tilde A_{\mathfrak p} = (A_0)_{\mathfrak p}$, that is, if and only if $(A_0)_{\mathfrak p}$ is normal. So $V(\mathfrak e)$ is the non-normal locus. A regular local ring is normal, so $V(\mathfrak e) \subseteq \operatorname{Sing} X$. For a pair, $\operatorname{Sing} X \subseteq B$, so $V(\mathfrak e) \subseteq B = V(\mathcal I_B)$ and $\mathcal I_B \subseteq \sqrt{\mathfrak e}$. On an affine open set $\mathcal I_B$ is finitely generated, so a power of it lies in $\mathfrak e$; $X$ is quasi-compact, and the maximum of the exponents over a finite affine cover is the required $N$. $\square$

When $X$ is normal, $\mathfrak e = \mathcal O_X$ and $N = 0$. Three examples on curves show the sizes involved.

*The cusp curve.* Let $A_0 = k[t^2, t^3] = k[x, y]/(y^2 - x^3)$ with $x = t^2$, $y = t^3$, so $\tilde A = k[t]$. The ring $A_0$ contains every $t^m$ with $m \ne 1$. The ideal $t^2k[t]$ is spanned by the $t^m$ with $m \ge 2$, so it lies in $A_0$, and it is the largest ideal of $k[t]$ with this property, since an ideal of $k[t]$ containing an element of order $0$ or $1$ contains $1$ or $t$. So $\mathfrak e = t^2k[t] = (x, y)A_0$, the maximal ideal of the origin, and $N = 1$.

*A conductor that is not radical.* Let $A_0 = k[t^2, t^5] = k[x, y]/(y^2 - x^5)$ with $x = t^2$, $y = t^5$. The semigroup $\langle 2, 5\rangle$ contains $0$, $2$ and every integer $m \ge 4$, but not $1$ or $3$. The ideals of $k[t]$ are the $t^ck[t]$, and $t^ck[t] \subseteq A_0$ exactly when $c \ge 4$. So $\mathfrak e = t^4k[t]$. Since $t^4 = x^2$, $t^5 = y$, $t^6 = x^3$ and $t^7 = xy$, and every $t^m$ with $m \ge 4$ is a monomial multiple of one of these, $\mathfrak e = (x^2, y)A_0$. With $B$ the origin, $\mathcal I_B = (x, y)$ is not contained in $\mathfrak e$, since $x = t^2$, while $\mathcal I_B^2 = (t^4, t^7, t^{10})A_0 \subseteq \mathfrak e$. So $N = 2$. Here $\sqrt{\mathfrak e} = (x, y) \ne \mathfrak e$: the conductor defines the non-normal locus as a set, but not with its reduced structure.

*The running example E2.* For $X_0 = \operatorname{Spec} A_0$ with $A_0 = k[x, y, z]/(z^2 - x^3y^3)$ in characteristic $2$, Example 8.2.5 computes $\tilde A = k[x, y, w]/(w^2 - xy)$ with $w = z/(xy)$, and $\mathfrak e = (xy, z)A_0 = xy\tilde A$. This is the ideal of $\operatorname{Sing} X_0 = V(z, xy)$, so $N = 1$.

### Normalized blowups are honest blowups

For a coherent ideal $J$ on a normal integral scheme $Y$ we write $\overline J$ for its integral closure, computed on affine open sets. Integral closure commutes with localization, so $\overline J$ is a quasi-coherent ideal, and it is coherent by the finiteness statement in the proof below.

**Lemma 12.2.2 (normalized blowups are honest blowups).** Let $Y$ be a normal integral scheme of finite type over a field and $J \ne 0$ a coherent ideal on $Y$. There is an integer $d_0 \ge 1$ such that for every $d \ge d_0$
$$\operatorname{Bl}_{\overline{J^d}} Y = \operatorname{Bl}^\nu_J Y \quad\text{over } Y.$$

Node: SG0V101206 · Lean: `Singularity.IsNormalizedBlowup.exists_isBlowup_integralClosurePowSheaf`

The idea is that the normalized blowup is the Proj of the integral closure of the Rees algebra, which is $\bigoplus_m \overline{J^m}$. This algebra is finite over the Rees algebra, so it is generated in bounded degrees, and a high Veronese subalgebra of it is the Rees algebra of the single ideal $\overline{J^d}$. Proj does not see Veronese subalgebras.

*Proof.* Step 1 (reduction to the affine case). $Y$ is quasi-compact. Suppose the lemma holds on each set of a finite affine open cover $Y = \bigcup U_i$, with bounds $d_i$. Both sides of the equality are formed compatibly with restriction to open sets, and the isomorphisms over each $U_i$ are isomorphisms over $U_i$ of schemes over $U_i$, hence unique, so they agree on overlaps and glue. Then $d_0 = \max_i d_i$ works on $Y$. So let $Y = \operatorname{Spec} R$ with $R$ a normal domain of finite type over a field, and $J \ne 0$ an ideal.

Step 2 (the integral closure of the Rees algebra). The polynomial ring $R[t]$ is normal. Indeed, $R$ is a Krull domain, $R = \bigcap_{\mathfrak p} R_{\mathfrak p}$ over its primes of height one, each $R_{\mathfrak p}$ is a discrete valuation ring, so $R_{\mathfrak p}[t]$ is factorial, hence normal, and $R[t] = \bigcap_{\mathfrak p} R_{\mathfrak p}[t]$, as one sees coefficient by coefficient. The Rees algebra $\mathcal R = R[Jt] = \bigoplus_{m \ge 0} J^mt^m$ is a graded subring of $R[t]$ with the same fraction field $K(t)$, $K = \operatorname{Frac} R$, because $J \ne 0$. So the integral closure $\bar{\mathcal R}$ of $\mathcal R$ lies in $R[t]$, and it is the graded ring
$$\bar{\mathcal R} = \bigoplus_{m \ge 0}\overline{J^m}\,t^m$$
[HS, Theorem 2.3.2 and Proposition 5.2.1]: the integral closure of a graded subring in a graded ring is graded (A.1.15), and $at^m$ is integral over $\mathcal R$ if and only if $a \in \overline{J^m}$.

Step 3 (finiteness). $\mathcal R$ is a domain of finite type over the base field, so by Theorem 6.2.4 its integral closure $\bar{\mathcal R}$ is a finite $\mathcal R$-module. In particular each $\overline{J^m}$ is a finite $R$-module, so each $\overline{J^m}$ is coherent. A finite graded module is generated by finitely many homogeneous elements, of degrees at most some $m_0$. For $m \ge m_0$, every element of $\overline{J^{m+1}}t^{m+1}$ is then a sum of products of a generator of degree $l \le m_0$ with an element of $\mathcal R$ of degree $m + 1 - l$, that is, of $\overline{J^l}J^{m+1-l}$, and $\overline{J^l}J^{m+1-l} = J\cdot\overline{J^l}J^{m-l} \subseteq J\,\overline{J^m}$. With the reverse inclusion, which holds for all $m$, we get
$$\overline{J^{m+1}} = J\,\overline{J^m} \qquad (m \ge m_0). \tag{12.2.1}$$

Step 4 (Veronese). Let $d_0 = \max(m_0, 1)$ and $d \ge d_0$. For $m \ge 1$ we have $dm \ge m_0$, and applying (12.2.1) $d$ times gives
$$\overline{J^{d(m+1)}} = J^d\,\overline{J^{dm}} \subseteq \overline{J^d}\cdot\overline{J^{dm}} \subseteq \overline{J^{d(m+1)}},$$
the last inclusion because a product of integral elements over two ideals is integral over their product. So $\overline{J^{d(m+1)}} = \overline{J^d}\,\overline{J^{dm}}$, and by induction $\overline{J^{dm}} = (\overline{J^d})^m$ for every $m \ge 1$. Hence the $d$-th Veronese subring $\bar{\mathcal R}^{(d)} = \bigoplus_m \overline{J^{dm}}t^{dm}$ is the Rees algebra of the ideal $\overline{J^d}$, and $\operatorname{Proj}\bar{\mathcal R}^{(d)} = \operatorname{Bl}_{\overline{J^d}} Y$.

Step 5 (Proj). A graded ring and its Veronese subrings have the same Proj [EGA2, 2.4.7], so $\operatorname{Bl}_{\overline{J^d}} Y = \operatorname{Proj}\bar{\mathcal R}$ over $Y$. It remains to identify $\operatorname{Proj}\bar{\mathcal R}$ with $\operatorname{Bl}^\nu_J Y$, the normalization of $\operatorname{Bl}_J Y = \operatorname{Proj}\mathcal R$ (Definition 6.2.2). The scheme $\operatorname{Proj}\bar{\mathcal R}$ is covered by the spectra of the rings $\bar{\mathcal R}_{(f)}$, the degree zero parts of $\bar{\mathcal R}_f$ for $f$ homogeneous of positive degree. Each is normal. Indeed $\bar{\mathcal R}_f$ is normal; let $z$ be an element of the fraction field of $\bar{\mathcal R}_{(f)}$ integral over $\bar{\mathcal R}_{(f)}$. Then $z \in \bar{\mathcal R}_f$, and writing $z = a/b$ with $a, b \in \bar{\mathcal R}_{(f)}$, $b \ne 0$, the equation $bz = a$ in the graded domain $\bar{\mathcal R}_f$ shows that the homogeneous components of $z$ of nonzero degree vanish, so $z \in \bar{\mathcal R}_{(f)}$. Since $\bar{\mathcal R}$ is finite over $\mathcal R$, the morphism $\operatorname{Proj}\bar{\mathcal R} \to \operatorname{Proj}\mathcal R$ is finite, and it is birational because both rings have the same graded fraction field. A finite birational morphism from a normal integral scheme to an integral scheme is its normalization. So $\operatorname{Proj}\bar{\mathcal R} = \operatorname{Bl}^\nu_J Y$ over $Y$. $\square$

Normality of $Y$ is used in Step 2, to place $\bar{\mathcal R}$ inside $R[t]$, and the finiteness of normalization in Step 3. The next example shows that both the integral closure and, in general, the power are needed.

**Example 12.2.3 (the power and the closure).** Let $Y = \mathbb A^2 = \operatorname{Spec} k[x, y]$ and $J = (x^2, y^2)$. In the chart of $\operatorname{Bl}_J Y$ where $x^2$ generates, the coordinate ring is $k[x, y, t]/(y^2 - x^2t)$ with $t = y^2/x^2$. The polynomial $y^2 - x^2t$ is irreducible, and the partial derivatives $-2x t$, $2y$, $-x^2$ all vanish along $x = y = 0$, so the chart is singular along the line $x = y = 0$ in every characteristic. It is not normal: $y/x$ is integral over it, since $(y/x)^2 = t$, but it is not in it. To see this, note that the ring is the monoid algebra of the monoid generated by the exponents $(1, 0)$, $(0, 1)$, $(-2, 2)$, and $(-1, 1)$ is not a sum of these. The integral closures are $\overline J = (x, y)^2$ and $\overline{J^m} = (x, y)^{2m}$. We have $\overline J \ne J$, while $J\,\overline J = (x^2, y^2)(x, y)^2 = (x, y)^4 = \overline{J^2}$, so the integer $m_0$ of Step 3 is $1$ and $d_0 = 1$. Thus $\operatorname{Bl}^\nu_J\mathbb A^2 = \operatorname{Bl}_{(x, y)^2}\mathbb A^2 = \operatorname{Bl}_{(x, y)}\mathbb A^2$, the last equality by Proposition 6.1.6. The integral closure is needed; the power is not.

[On a regular surface, and more generally on a normal surface with rational singularities, products of integrally closed ideals are integrally closed]{.unproved latex-cmd="hbwarn"}: this is Zariski's theorem on complete (integrally closed) ideals [ZS2, Appendix 5] (A.1.17) and its extension by Lipman [Lip69, Theorem 7.1]. Then $\overline{J}^m$ is integrally closed and contains $J^m$, so $\overline{J^m} = \overline J^m$ for all $m$, and $d_0 = 1$ for every ideal. In dimension three and higher $d_0 > 1$ occurs (Exercise 12.6.6).

### Descent along the normalization

**Lemma 12.2.4 (conductor lemma).** Let $X$ be a reduced separated scheme of finite type over a field, $\nu \colon \tilde X \to X$ its normalization with conductor $\mathfrak e$, and $\mathfrak b \subseteq \mathcal O_{\tilde X}$ a coherent ideal with $\nu_*\mathfrak b \subseteq \mathfrak e$. Let $\mathfrak a$ be $\nu_*\mathfrak b$, viewed as an ideal of $\mathcal O_X$. Then $\operatorname{Bl}_{\mathfrak a} X \cong \operatorname{Bl}_{\mathfrak b}\tilde X$ over $X$, and $V(\mathfrak a) = \nu(V(\mathfrak b))$.

Node: SG0V101207 · Lean: `Singularity.IsNormalization.isBlowup_comp_map`

Lean: for a normalization $\nu$ of a reduced scheme $X$, both statements are `Singularity.IsNormalization.isBlowup_comp_map`. It comes from the form for a proper, affine and scheme theoretically dominant map, `Singularity.OneBlowup.isBlowup_comp_map`, with the support part `Singularity.OneBlowup.support_map_of_isProper`. For a reduced variety the normalization exists as the disjoint union of the normalizations of the irreducible components, by `Singularity.exists_isNormalization_sigmaDesc`.

*Proof.* Step 1 ($\mathfrak a$ is a coherent ideal of $\mathcal O_X$). We have $\nu_*\mathfrak b \subseteq \mathfrak e \subseteq \mathcal O_X$, and $\nu_*\mathfrak b$ is stable under multiplication by $\nu_*\mathcal O_{\tilde X} \supseteq \mathcal O_X$. It is a coherent $\mathcal O_X$-module because $\nu$ is finite.

Step 2 (equal powers). For $m \ge 1$, $\mathfrak a^m = \nu_*(\mathfrak b^m)$ as subsheaves of $\nu_*\mathcal O_{\tilde X}$, where $\mathfrak a^m$ is the power in $\mathcal O_X$ and $\mathfrak b^m$ the power in $\mathcal O_{\tilde X}$. Work on an affine open set, with $X = \operatorname{Spec} A_0$ and $\tilde X = \operatorname{Spec}\tilde A$. The inclusion $\mathfrak a^m \subseteq \mathfrak b^m$ is clear. Conversely, $\mathfrak b^m$ is spanned over $A_0$ by the elements $o\,b_1 \cdots b_m$ with $o \in \tilde A$ and $b_i \in \mathfrak b$, and $o\,b_1 \cdots b_m = (ob_1)b_2 \cdots b_m$ with $ob_1 \in \mathfrak b = \mathfrak a$. So the Rees algebras $\mathcal S = \bigoplus_{m \ge 0}\mathfrak a^m$ over $\mathcal O_X$ and $\mathcal S' = \nu_*\bigoplus_{m \ge 0}\mathfrak b^m$ agree in every positive degree; in degree $0$ they are $\mathcal O_X$ and $\nu_*\mathcal O_{\tilde X}$.

Step 3 (Proj sees only positive degrees). Since $\nu$ is affine, $\operatorname{Bl}_{\mathfrak b}\tilde X$ is the relative Proj over $X$ of the graded $\mathcal O_X$-algebra $\mathcal S'$. Let $f$ be homogeneous of degree $e > 0$ in $\mathcal S$, equivalently in $\mathcal S'$. The degree zero part of the localization at $f$ consists of the fractions $g/f^l$ with $g$ homogeneous of degree $le$. For $l \ge 1$ the numerator lies in the common positive part. For $l = 0$, an element $g$ of degree $0$ equals $gf/f$ with $gf$ of degree $e$, and $gf \in \mathcal S$ when $g \in \nu_*\mathcal O_{\tilde X}$, because $\mathcal S$ and $\mathcal S'$ have the same degree $e$ part. So $\mathcal S_{(f)} = \mathcal S'_{(f)}$, these charts cover both Proj, and the inclusion $\mathcal S \subseteq \mathcal S'$ induces an isomorphism $\operatorname{Bl}_{\mathfrak b}\tilde X \to \operatorname{Bl}_{\mathfrak a} X$ over $X$.

Step 4 (the centre). Off $V(\mathfrak e)$, $X$ is normal by Lemma 12.2.1, $\nu$ is an isomorphism and $\mathfrak a = \mathfrak b$, so $V(\mathfrak a)$ and $\nu(V(\mathfrak b))$ have the same points off $V(\mathfrak e)$. On $V(\mathfrak e)$: from $\mathfrak a \subseteq \mathfrak e$ we get $V(\mathfrak e) \subseteq V(\mathfrak a)$. From $\mathfrak b \subseteq \mathfrak e\mathcal O_{\tilde X}$, which holds because $\mathfrak e$ is an ideal of $\nu_*\mathcal O_{\tilde X}$, we get $\nu^{-1}(V(\mathfrak e)) = V(\mathfrak e\mathcal O_{\tilde X}) \subseteq V(\mathfrak b)$, and since $\nu$ is surjective, $V(\mathfrak e) \subseteq \nu(V(\mathfrak b))$. So both sets contain $V(\mathfrak e)$ and agree off it: $V(\mathfrak a) = \nu(V(\mathfrak b))$. $\square$

The condition $\mathfrak b \subseteq \mathfrak e$ is used three times: to make $\mathfrak a$ an ideal of $\mathcal O_X$, to identify the powers, and to locate the centre. Finiteness of $\nu$ gives coherence and surjectivity.

### Twisting by an invertible ideal

**Lemma 12.2.5 (twisting by an ideal invertible on the blowup).** Let $Y$ be a Noetherian scheme, $\mathfrak c$ and $\mathfrak d$ coherent ideals on $Y$, and $W = \operatorname{Bl}_{\mathfrak d} Y$. If $\mathfrak c\mathcal O_W$ is invertible, then $\operatorname{Bl}_{\mathfrak c\mathfrak d} Y = W$ over $Y$.

Node: SG0V101208 · Lean: `Singularity.IsBlowup.of_mul`

Lean: for every scheme $Y$, with the blowup `Singularity.IsUniversalBlowup` of Proposition 6.1.4, the lemma is `Singularity.IsUniversalBlowup.of_mul`.

Here an ideal is *invertible* if it is locally generated by one nonzerodivisor. The lemma is a case of Proposition 6.1.6, since $\operatorname{Bl}_{\mathfrak c\mathfrak d} Y = \operatorname{Bl}_{\mathfrak c\mathcal O_W} W$ and the blowup of an invertible ideal is the identity. We give the direct argument from the universal property (Theorem 6.1.3), which uses no integrality.

*Proof.* Step 1. Locally on $W$ we have $\mathfrak c\mathcal O_W = (g)$ and $\mathfrak d\mathcal O_W = (h)$ with $g$, $h$ nonzerodivisors, so $\mathfrak c\mathfrak d\mathcal O_W = (gh)$ with $gh$ a nonzerodivisor: it is invertible. By the universal property of $W' = \operatorname{Bl}_{\mathfrak c\mathfrak d} Y$ there is a unique morphism $\alpha \colon W \to W'$ over $Y$.

Step 2. On $W'$ the ideal $\mathfrak c\mathfrak d\mathcal O_{W'}$ is invertible. We claim that $\mathfrak d\mathcal O_{W'}$ is invertible. Let $R$ be a local ring of $W'$, and write $\mathfrak a_1 = \mathfrak d R$, $\mathfrak a_2 = \mathfrak c R$, so that $\mathfrak a_1\mathfrak a_2 = (g)$ with $g$ a nonzerodivisor. In the total ring of fractions of $R$, the $R$-module $g^{-1}\mathfrak a_2$ satisfies $\mathfrak a_1 \cdot g^{-1}\mathfrak a_2 = R$. Write $1 = \sum_i a_ib_i$ with $a_i \in \mathfrak a_1$ and $b_i \in g^{-1}\mathfrak a_2$. Each $a_ib_i$ lies in $R$, and since $R$ is local one of them, say $a_1b_1$, is a unit. Then $a_1$ is a nonzerodivisor, as $a_1b_1$ is, and for $a \in \mathfrak a_1$ we have $a = a_1 \cdot (ab_1)(a_1b_1)^{-1}$ with $ab_1 \in R$, so $\mathfrak a_1 = (a_1)$. So $\mathfrak d\mathcal O_{W'}$ is invertible, and the universal property of $W$ gives a unique morphism $\beta \colon W' \to W$ over $Y$.

Step 3. The composite $\beta\alpha \colon W \to W$ is a morphism over $Y$, as is the identity, and $\mathfrak d\mathcal O_W$ is invertible, so by the uniqueness in the universal property of $W$, $\beta\alpha = \mathrm{id}$. In the same way $\alpha\beta = \mathrm{id}$. $\square$

The hypothesis is on $\mathfrak c\mathcal O_W$, not on $\mathfrak c$. Two examples on $Y = \mathbb A^2$. With $\mathfrak d = (x, y)$ and $\mathfrak c = (x)$, the ideal $\mathfrak c\mathcal O_W$ is invertible on $W = \operatorname{Bl}_{(x, y)}\mathbb A^2$, as the pullback of a principal ideal generated by a nonzerodivisor on an integral scheme, so $\operatorname{Bl}_{(x^2, xy)}\mathbb A^2 = \operatorname{Bl}_{(x, y)}\mathbb A^2$. With the roles exchanged, $\mathfrak d = (x)$ and $\mathfrak c = (x, y)$, we have $W = \mathbb A^2$, on which $(x, y)$ is not invertible, and indeed $\operatorname{Bl}_{(x^2, xy)}\mathbb A^2 = \operatorname{Bl}_{(x, y)}\mathbb A^2 \ne W$. The word *invertible* cannot be weakened to *locally principal* (Exercise 12.6.13).

### Descent of a resolution of the model

We return to a pair $(X, B)$ and the notation $\nu \colon \tilde X \to X$, $\pi = \mathcal I_B\mathcal O_{\tilde X}$, $X_1 = \operatorname{Bl}^\nu_\pi\tilde X$ of Proposition 8.2.2, with the conductor $\mathfrak e$ and the integer $N$ of Lemma 12.2.1.

**Proposition 12.2.6 (descent of a resolution of the model).** Let $(X, B)$ be a pair over a field $k$, and let $\tilde X$, $\pi$, $X_1$ be as above. Let $J$ be a coherent ideal on $\tilde X$ with $V(J) \subseteq V(\pi)$ such that $W = \operatorname{Bl}^\nu_J\tilde X$ is regular, $W \to \tilde X$ factors through $X_1$, and $V(\pi\mathcal O_W)$, with its reduced structure, is an snc divisor. Then there is a coherent ideal $\mathfrak a \subseteq \mathcal O_X$ with $V(\mathfrak a) = B$ and $\operatorname{Bl}_{\mathfrak a} X \cong W$ over $X$. In particular $\mathfrak a$ is a strong resolution of $(X, B)$ by one blowup (Definition 8.1.3).

Node: SG0V101209 · Lean: `Singularity.OneBlowup.exists_isStrongResolutionOfPair_of_isNormalizedBlowup`

Lean: Step 1 is Lemma 12.2.2 on the normalization, `Singularity.IsNormalizedBlowup.exists_isBlowup_integralClosurePowSheaf_of_isDomain`, glued over an open cover by `Singularity.isBlowup_of_iSup_eq_top`, and the rest of the proof is `Singularity.OneBlowup.strongResolution_of_resolution_X1`.

*Proof.* Step 1 (an honest blowup on $\tilde X$). The scheme $\tilde X$ is the disjoint union of finitely many normal integral schemes (Proposition 8.2.2). On each of them $J$ is nonzero, because $V(J) \subseteq V(\pi) = \nu^{-1}(B)$ and $\nu^{-1}(B)$ contains no generic point of $\tilde X$: $\nu$ maps generic points to generic points, and $B$ is nowhere dense. Lemma 12.2.2 on each component, with $d$ at least the largest of the bounds $d_0$, gives $W = \operatorname{Bl}_{\overline{J^d}}\tilde X$ over $\tilde X$.

Step 2 (the twist). The ideal $\pi\mathcal O_W$ is invertible, because $W \to \tilde X$ factors through $X_1$, on which $\pi$ is invertible, and the pullback of an invertible ideal along a dominant morphism of integral schemes is invertible. Let $s \ge \max(N, 1)$. Then $\pi^s\mathcal O_W$ is invertible, and Lemma 12.2.5 with $\mathfrak c = \pi^s$ and $\mathfrak d = \overline{J^d}$ gives $W = \operatorname{Bl}_{\mathfrak b}\tilde X$ for $\mathfrak b = \pi^s\,\overline{J^d}$.

Step 3 (into the conductor). Since $s \ge N$, we have $\mathcal I_B^s \subseteq \mathfrak e$, and since $\mathfrak e$ is an ideal of $\nu_*\mathcal O_{\tilde X}$,
$$\mathfrak b \subseteq \pi^s = \mathcal I_B^s\mathcal O_{\tilde X} \subseteq \mathfrak e\,\mathcal O_{\tilde X} = \mathfrak e.$$

Step 4 (descent). Lemma 12.2.4 gives the ideal $\mathfrak a = \nu_*\mathfrak b$ of $\mathcal O_X$ with $\operatorname{Bl}_{\mathfrak a} X \cong \operatorname{Bl}_{\mathfrak b}\tilde X = W$ over $X$ and $V(\mathfrak a) = \nu(V(\mathfrak b))$. Since $s \ge 1$ and $V(\overline{J^d}) = V(J) \subseteq V(\pi)$, we have $V(\mathfrak b) = V(\pi) \cup V(J) = V(\pi) = \nu^{-1}(B)$, and $\nu$ is surjective, so $V(\mathfrak a) = B$.

Step 5 (strong resolution). Condition (a) of Definition 8.1.3 holds because $V(\mathfrak a) = B$, and (b) is the regularity of $W$. For (c), the preimage of $B$ in $W$ is the preimage of $\nu^{-1}(B) = V(\pi)$, that is, $V(\pi\mathcal O_W)$, which is an snc divisor by hypothesis. $\square$

The hypotheses are used as follows: the factorization through $X_1$ in Step 2, the bound $s \ge N$ in Step 3, the bound $s \ge 1$ and the condition $V(J) \subseteq V(\pi)$ in Step 4. No hypothesis on the field is used: Lemmas 12.2.1 and 12.2.2 need only finiteness of normalization.

### The proof of Proposition 8.1.10

Recall Proposition 8.1.10: if every pair $(X', B')$ over $k$ with $X'$ normal and integral and $\dim X' \le n$ has a strong resolution by one blowup, then every pair over $k$ of dimension at most $n$ has one, that is, $\mathrm{OB}_n(k)$ holds. Chapter 8 states it over an F-finite field. The proof below uses no hypothesis on $k$.

*Proof of Proposition 8.1.10.* Let $(X, B)$ be a pair with $\dim X \le n$, and let $\tilde X$, $\pi$ and $X_1$ be as in Proposition 8.2.2, with connected components $X_{1,1}, \dots, X_{1,m}$ of $X_1$.

Step 1 (the components of $X_1$ are pairs). Each $X_{1,i}$ is a normal integral scheme, separated and of finite type over $k$, and $\dim X_{1,i} \le \dim\tilde X = \dim X \le n$. Let $B_i = V(\pi\mathcal O_{X_{1,i}})$. It is nowhere dense, because $\pi\mathcal O_{X_{1,i}}$ is invertible on an integral scheme, and it contains $\operatorname{Sing} X_{1,i}$, because $X_1 \smallsetminus V(\pi\mathcal O_{X_1})$ is regular (Proposition 8.2.2). So $(X_{1,i}, B_i)$ is a pair with $X_{1,i}$ normal and integral.

Step 2 (resolve the components). By hypothesis there is a coherent ideal $J_i$ on $X_{1,i}$ which is a strong resolution of $(X_{1,i}, B_i)$ by one blowup: $V(J_i) \subseteq B_i$, $W_i = \operatorname{Bl}_{J_i}X_{1,i}$ is regular, and the preimage of $B_i$ in $W_i$ is an snc divisor. The ideal $J_i$ is nonzero, since $B_i \ne X_{1,i}$, so $W_i$ is integral, and being regular it is normal. Hence $W_i = \operatorname{Bl}^\nu_{J_i}X_{1,i}$.

Step 3 (compose). Let $I$ be the ideal on $X_1$ equal to $J_i$ on $X_{1,i}$, so that $V(I) \subseteq V(\pi\mathcal O_{X_1})$ and $\operatorname{Bl}^\nu_I X_1 = \bigsqcup_i W_i$. By Proposition 6.2.10 applied to $\tilde X$, the ideal $\pi$ and the ideal $I$ on $X_1 = \operatorname{Bl}^\nu_\pi\tilde X$, there is a coherent ideal $J = p_*(\pi^dI)$ on $\tilde X$, for $d$ large, where $p \colon X_1 \to \tilde X$ is the projection, with $\operatorname{Bl}^\nu_J\tilde X = \bigsqcup_i W_i$ over $\tilde X$, and $V(J) \subseteq V(\pi) \cup p(V(I)) = V(\pi)$ by (12.1.1). The morphism $W = \bigsqcup_i W_i \to \tilde X$ factors through $X_1$ by construction.

Step 4 (descend). $W$ is regular, and $V(\pi\mathcal O_W)$ is the union of the preimages of the $B_i$, an snc divisor by Step 2. Proposition 12.2.6 gives an ideal $\mathfrak a$ on $X$ with $V(\mathfrak a) = B$ and $\operatorname{Bl}_{\mathfrak a} X \cong W$: a strong resolution of $(X, B)$ by one blowup. $\square$

The passage through $X_1$ is not a convenience. A strong resolution of the pair $(\tilde X, \nu^{-1}(B))$ itself need not make $\pi$ invertible, and then Step 2 of Proposition 12.2.6 fails: on $\tilde X = \mathbb A^2$ with $\pi = (x^2, xy)$, the identity is a strong resolution of $(\mathbb A^2, V(x))$, but no power of $\pi$ can be used to twist it (Exercise 12.6.7).

### Why the exponent must reach the conductor

**Worked example 12.2.7 (why $s \ge N$).** Let $X = \operatorname{Spec} A_0$ with $A_0 = k[t^2, t^5] = k[x, y]/(y^2 - x^5)$, and let $B$ be the origin, so that $\mathcal I_B = (x, y)$. By the computation after Lemma 12.2.1, $\mathfrak e = t^4k[t] = (x^2, y)A_0$ and $N = 2$.

Step 1 (the normalization and the model). $\tilde X = \mathbb A^1 = \operatorname{Spec} k[t]$, and $\pi = (t^2, t^5)k[t] = (t^2)$ is already invertible, so $X_1 = \tilde X$. It is regular, and $V(\pi)$ is a point, an snc divisor. So the hypotheses of Proposition 12.2.6 hold with $J = \mathcal O$, $W = \mathbb A^1$ and $d = 1$.

Step 2 (the exponent $s = N = 2$). Here $\mathfrak b = \pi^2 = t^4k[t] = \mathfrak e$, and $\mathfrak a = (x^2, y)A_0$. Lemma 12.2.4 gives $\operatorname{Bl}_{\mathfrak a} X = \operatorname{Bl}_{(t^4)}\mathbb A^1 = \mathbb A^1$. We can see this directly: in the chart where $x^2 = t^4$ generates, the coordinate ring is $A_0[y/x^2] = A_0[t] = k[t]$, and in the chart where $y = t^5$ generates it is $A_0[x^2/y] = A_0[t^{-1}]$, which contains $t = t^2 \cdot t^{-1}$ and $t^{-1}$ and so equals $k[t, t^{-1}]$, an open subset of the first chart. So one blowup of the cuspidal curve along the non-radical ideal $(x^2, y)$ is its normalization, which is the strong resolution.

Step 3 (the exponent $s = 1$). Now $\mathfrak b = \pi = t^2k[t]$, which is not contained in $A_0$, because $t^3 \in \mathfrak b$ and $t^3 \notin A_0$. Lemma 12.2.4 does not apply. The natural candidate for $\mathfrak a$ is $\mathcal I_B = (t^2, t^5)A_0$ itself. In the chart where $x = t^2$ generates, the coordinate ring is $A_0[y/x] = A_0[t^3] = k[t^2, t^3, t^5] = k[t^2, t^3]$, and the chart where $y$ generates is again $k[t, t^{-1}]$, which lies over the complement of the origin. So $\operatorname{Bl}_{\mathcal I_B}X$ is the cusp $\operatorname{Spec} k[t^2, t^3]$, which is not regular. The bound $s \ge N$ is used.
