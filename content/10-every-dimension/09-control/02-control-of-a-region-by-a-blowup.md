---
title: Control of a region by a blowup
nodes: [SG0V100908, SG0V100909, SG0V10090A, SG0V10090B, SG0V10090C]
sources: []
status: drafted
drafted_by: writer
reviewed_by: []
---
## Control of a region by a blowup

A blowup $X_I \to X$ controls an ideal $J$ at a point $w$ of the link if, at the centre of $w$ on $X_I$, no Taylor coefficient of $J$ is larger, measured by $w$, than $J$ itself. Then no further blowup is needed for $J$ near $w$: by the step (Proposition 9.3.5), a log blowup makes $J$ principal there. The definition is pointwise on the link. It has a reformulation through a second point of the link, the Gauss point, which turns statements about Taylor coefficients into an equality of two seminorms on one ideal; the formal properties of control then follow from the multiplicativity of ideal values.

*Setting.* Throughout Sections 9.2 to 9.5, $(X, \pi)$ is a boundary pair (Definition 8.2.1) over an F-finite field $k$ of characteristic $p$ with $\pi$ invertible, and $\mathcal L = \mathcal L(X, \pi)$ is its normalized link (Definition 7.3.2). An *admissible* ideal is a coherent ideal $J$ on $X$ with $\pi \subseteq \sqrt J$. For an admissible $I$ we write $X_I = \operatorname{Bl}^\nu_IX$; it is a model of $(X, \pi)$, and by Theorem 7.3.5 every $w \in \mathcal L$ has a centre $\operatorname{red}_{X_I}(w)$ on $X_I$ and defines a point of $\mathcal L(X_I, \pi\mathcal O_{X_I})$. On the local ring $R$ of this centre, $\lvert\cdot\rvert_w$ is a multiplicative seminorm, bounded by $1$, trivial on $k^\times$, with $\mathfrak m_R = \{f \in R : \lvert f\rvert_w < 1\}$ (Proposition 7.1.5). For a coherent ideal $J$ on $X$ or on $X_I$ we write $\lvert J\rvert_w$ for the value of Proposition 7.1.6, computed at the centre on $X_I$: it is the maximum of $\lvert f_i\rvert_w$ over generators $f_i$ of $J\mathcal O_{X_I}$ at the centre, and it does not depend on $I$, since $\lvert J\rvert_w$ is the supremum of $\lvert f\rvert_w$ over the sections of $J$ near the centre and $w$ is the same point of $X^{\mathrm{an}}$ on every model. If $J$ is admissible, then $\pi^n \subseteq J$ for some $n$, and $\lvert J\rvert_w \ge \lvert\pi\rvert_w^n = e^{-n} > 0$. The ideal $\pi\mathcal O_{X_I}$ is invertible, so whenever we speak of log regularity of a local ring of $X_I$, it is log regularity for $\pi\mathcal O_{X_I}$ in the sense of Definition 9.1.1; since $X$ is of finite type over $k$, Theorem 9.1.4 provides log Taylor maps at every log regular point of $X_I$. In Chapter 11 the same definitions are used for frames, with "admissible" replaced by "stable".

### The Gauss point

**Definition 9.2.1 (Gauss point).** Let $I$ be admissible and $w \in \mathcal L$, and assume that the local ring $R$ of the centre of $w$ on $X_I$ is log regular, with a log Taylor map $\tau \colon R \to R[[N]]$. The *Gauss point* $\eta_I(w)$ is the map
$$R \to [0, 1], \qquad \lvert f\rvert_{\eta_I(w)} = \max_\alpha\,\lvert\partial^{(\alpha)}f\rvert_w,$$
where $\partial^{(\alpha)}f$ is the coefficient of $N^\alpha$ in $\tau(f)$.

Node: SG0V100908 · Lean: `Singularity.gaussValue`

The name comes from the one variable case: for the Tate algebra the norm $\sum c_\alpha T^\alpha \mapsto \max\lvert c_\alpha\rvert$ is the Gauss norm, and it is multiplicative by Gauss's lemma on contents. Here the variables $N$ are the infinitesimal coordinates of a neighbourhood of the centre, and $\eta_I(w)$ is the Gauss norm of the Taylor expansion of $f$ around the centre, with coefficients measured by $w$.

*Example.* Let $k$ be perfect, $X = \mathbb A^2$, $\pi = (x)$, $I = \mathcal O$, and let $w$ be the monomial point with $\lvert x\rvert_w = e^{-1}$ and $\lvert y\rvert_w = e^{-t}$ for some $t > 0$, that is, $\lvert\sum c_{ij}x^iy^j\rvert_w = \max\{e^{-i - tj} : c_{ij} \neq 0\}$. Its centre is the origin. With $\tau(f) = f(x(1 + X), y + Y)$ we get $\lvert y\rvert_{\eta} = \max(\lvert y\rvert_w, \lvert 1\rvert_w) = 1$ and $\lvert x\rvert_\eta = \max(\lvert x\rvert_w, \lvert x\rvert_w) = e^{-1}$. The Gauss point forgets how small $y$ is at $w$, but it keeps the size of the boundary section $x$. Example 9.2.6 computes $\eta$ completely.

*Non-example.* If the centre of $w$ is not log regular, the definition does not apply, and nothing like it does: at the vertex of the quadric cone $z^2 = xy$ with $\pi = (x)$ (the non-example after Definition 9.1.1), there are no log coordinates in which to expand, and the vertex has to be blown up before one can measure anything there.

**Proposition 9.2.2 (the Gauss point is a point of the link).** In the situation of Definition 9.2.1, put $\eta = \eta_I(w)$.

1. The maximum in Definition 9.2.1 exists, and $\eta$ is a multiplicative seminorm on $R$, bounded by $1$, trivial on $k^\times$, with $\lvert f\rvert_\eta \ge \lvert f\rvert_w$ for all $f \in R$.
2. $\eta$ does not depend on the choices made in $\tau$.
3. $\lvert m\rvert_\eta = \lvert m\rvert_w$ for every boundary section $m$ of $R$, and $\lvert\pi\rvert_\eta = e^{-1}$. Hence $\eta$ defines a point of $\mathcal L$, whose centre on $X_I$ is a generization of the centre of $w$.
4. $\lvert J\rvert_\eta = \lvert\mathrm{Tc}_R(J)\rvert_w \ge \lvert J\rvert_w$ for every ideal $J$ of $R$, in particular for every admissible ideal.

Node: SG0V100909 · Lean: none

Lean: part (1), the seminorm `Singularity.taylorGaussSeminorm`, part (4), `Singularity.gaussIdealValue_eq` with `Singularity.seminormIdeal_le_gaussIdealValue`, and for a choice of data `Singularity.GaussChoice.idealNorm_gaussBeth`. Of part (2) only the values of ideals, given `Singularity.KatoBoundarySections` and `Singularity.LogPBasisAt`, `Singularity.norm_taylorCoeffIdeal_eq_of_liesOver`. Part (3) for $\pi$ with principal stalks, given `Singularity.KatoBoundarySections`, is `Singularity.GaussChoice.idealNorm_gaussBeth_eq` with `Singularity.GaussChoice.gaussLink`.

*Proof.* (1) Fix $f \in R$. The ideal of $R$ generated by all $\partial^{(\alpha)}f$ is generated by finitely many of them, say $\partial^{(\alpha_1)}f, \dots, \partial^{(\alpha_n)}f$, since $R$ is Noetherian. Every $\partial^{(\alpha)}f$ is an $R$-combination of these, and $\lvert\cdot\rvert_w \le 1$ on $R$, so $\lvert\partial^{(\alpha)}f\rvert_w \le \max_j\lvert\partial^{(\alpha_j)}f\rvert_w$. Thus the supremum over $\alpha$ is attained. Since $\tau$ is a ring homomorphism, $\tau(1) = 1$ and $\lvert 1\rvert_\eta = 1$; the coefficients of $\tau(f + g)$ are the sums of those of $\tau(f)$ and $\tau(g)$, so $\lvert f + g\rvert_\eta \le \max(\lvert f\rvert_\eta, \lvert g\rvert_\eta)$. The coefficients lie in $R$, so $\lvert f\rvert_\eta \le 1$, and the constant coefficient of $\tau(f)$ is $f$, so $\lvert f\rvert_\eta \ge \lvert f\rvert_w$. For multiplicativity, the coefficient of $N^\gamma$ in $\tau(fg)$ is $\sum_{\alpha + \beta = \gamma}\partial^{(\alpha)}f\,\partial^{(\beta)}g$, so $\lvert fg\rvert_\eta \le \lvert f\rvert_\eta\lvert g\rvert_\eta$. For the converse we may assume $\lvert f\rvert_\eta$ and $\lvert g\rvert_\eta$ positive. Fix a total order $\prec$ on the multi-indices that is compatible with addition (for example, the degree followed by the lexicographic order). Let $\alpha_0$ be the $\prec$-smallest multi-index with $\lvert\partial^{(\alpha_0)}f\rvert_w = \lvert f\rvert_\eta$, and $\beta_0$ the $\prec$-smallest with $\lvert\partial^{(\beta_0)}g\rvert_w = \lvert g\rvert_\eta$; they exist because $\prec$ is a well order. In the coefficient of $N^{\alpha_0 + \beta_0}$ in $\tau(fg)$, the term with $\alpha = \alpha_0$ has value $\lvert f\rvert_\eta\lvert g\rvert_\eta$. For every other term, either $\alpha \prec \alpha_0$, and then $\lvert\partial^{(\alpha)}f\rvert_w < \lvert f\rvert_\eta$, or $\alpha_0 \prec \alpha$, and then $\beta \prec \beta_0$ and $\lvert\partial^{(\beta)}g\rvert_w < \lvert g\rvert_\eta$; in both cases the term has value less than $\lvert f\rvert_\eta\lvert g\rvert_\eta$. By the ultrametric inequality the coefficient has value exactly $\lvert f\rvert_\eta\lvert g\rvert_\eta$, so $\lvert fg\rvert_\eta \ge \lvert f\rvert_\eta\lvert g\rvert_\eta$. Finally, for $c \in k^\times$ we have $\lvert c\rvert_\eta \le 1$ and $\lvert c^{-1}\rvert_\eta \le 1$, with product $1$, so $\lvert c\rvert_\eta = 1$. (If $k$ is not perfect, $\tau$ need not fix the elements of $k$, because a $p$-basis of the residue field may involve a $p$-basis of $k$; the argument does not need it to.)

(2) Let $\tau'$ be the log Taylor map for other choices. By Lemma 9.1.6(1), $\tau' = \sigma \circ \tau$ for a continuous $R$-algebra homomorphism $\sigma$, and each coefficient of $\tau'(f)$ is a finite $R$-combination of coefficients of $\tau(f)$. So the maximum for $\tau'$ is at most the maximum for $\tau$, and by symmetry they are equal.

(3) Let $m = u\,e^a$ with $u \in R^\times$ and $a \in Q$. Then $\tau(m) = e^a\cdot\tau(u)\prod_i(1 + X_i)^{a_i}$, and the second factor has coefficients in $R$. So every coefficient of $\tau(m)$ lies in $e^aR$ and has value at most $\lvert e^a\rvert_w$, while the constant coefficient $m$ has value $\lvert u\rvert_w\lvert e^a\rvert_w = \lvert e^a\rvert_w$, because $\lvert u\rvert_w \le 1$ and $\lvert u^{-1}\rvert_w \le 1$. Hence $\lvert m\rvert_\eta = \lvert m\rvert_w$. The ideal $\pi R$ is invertible, hence principal, and by Lemma 9.1.8 it is generated by a boundary section $e^{a_1}$; so $\lvert\pi\rvert_\eta = \lvert e^{a_1}\rvert_\eta = \lvert e^{a_1}\rvert_w = \lvert\pi\rvert_w = e^{-1}$. Let $\operatorname{Spec}A \subseteq X_I$ be an affine open neighbourhood of the centre $x$ of $w$. By part 1 the restriction of $\eta$ to $A$ is a bounded multiplicative seminorm, trivial on $k^\times$, so by Proposition 7.1.3 it is a point of $(\operatorname{Spec}A)^\beth \subseteq X_I^\beth$, whose centre is the prime $\mathfrak q = \{f \in A : \lvert f\rvert_\eta < 1\}$ (Proposition 7.1.5). Since $\lvert f\rvert_\eta \ge \lvert f\rvert_w$, the prime $\mathfrak q$ is contained in the prime of $x$, so the centre of $\eta$ is a generization of $x$, and $\eta$ extends the seminorm of this point from $A$ to $R$, which is a ring of fractions of $A$ with denominators of value $1$. As $\lvert\pi\rvert_\eta = e^{-1}$, this point lies in $\mathcal L(X_I, \pi\mathcal O_{X_I})$, which Theorem 7.3.5 identifies with $\mathcal L$.

(4) By Proposition 7.1.6, $\lvert J\rvert_\eta = \sup_{f \in J}\lvert f\rvert_\eta = \sup_{f \in J}\max_\alpha\lvert\partial^{(\alpha)}f\rvert_w$. The elements $\partial^{(\alpha)}f$, $f \in J$, generate $\mathrm{Tc}_R(J)$, so this supremum is $\lvert\mathrm{Tc}_R(J)\rvert_w$, again by Proposition 7.1.6. It is at least $\lvert J\rvert_w$, because $J \subseteq \mathrm{Tc}_R(J)$ (Lemma 9.1.5). $\square$

### Control

**Definition 9.2.3 (control).** Let $I$ and $J$ be admissible ideals and $w \in \mathcal L$, and let $R$ be the local ring of the centre of $w$ on $X_I$. We say that $I$ *controls* $J$ at $w$, and write $I \rhd_w J$, if $R$ is log regular and
$$\lvert\mathrm{Tc}_R(J)\rvert_w \le \lvert J\rvert_w.$$
We say that $I$ is *good* at $w$ if $I \rhd_w \mathcal O_X$, and that $I$ and $I'$ are *equivalent* at $w$, written $I \sim_w I'$, if $I \rhd_w I'$ and $I' \rhd_w I$. For a subset $C \subseteq \mathcal L$, $I$ controls $J$ on $C$ if $I \rhd_w J$ for every $w \in C$.

Node: SG0V10090A · Lean: `Singularity.ControlsAt`

Since $J \subseteq \mathrm{Tc}_R(J)$, the inequality is an equality whenever it holds. The ideal $\mathrm{Tc}_R(J)$ is independent of choices by Lemma 9.1.6(1), so control is well defined. The definition is what one needs in order to say "$X_I$ has done all the work that $J$ needs near $w$": it is a pointwise condition, it is stable under products and sums (Proposition 9.2.5), and its formal properties are those that the abstract patching of Chapter 10 reads off as axioms.

*Example.* Let $X = \mathbb A^2$, $\pi = (xy)$ and $J = (x^2, y^2)$. At the origin, which is an snc point with $e_1 = x$, $e_2 = y$ and $c = s = 0$ when $k$ is perfect, $\tau(x^2) = x^2(1 + X_1)^2$ and $\tau(y^2) = y^2(1 + X_2)^2$, whose coefficients are integer multiples of $x^2$ and $y^2$. So $\mathrm{Tc}(J) = J$, and $\mathcal O$ controls $J$ at every point of $\mathcal L$ centred at the origin, although $J$ is not principal there (Example 9.5.3). More generally, if $J$ is generated at $R$ by boundary sections, then $\mathrm{Tc}_R(J) = J$ by the computation in the proof of Proposition 9.2.2(3), and conversely $\mathrm{Tc}_R(J) = J$ implies that $J$ is generated by boundary sections by Lemma 9.1.6(3). So $I$ controls $J$ at every point of the tube over a log regular point where $J$ is generated by boundary sections.

*Non-example.* Let $X = \mathbb A^2$, $\pi = (x)$, $J = (x, y)$, and let $w$ be the monomial point with $\lvert x\rvert_w = \lvert y\rvert_w = e^{-1}$. Then $\lvert J\rvert_w = e^{-1} = \lvert x\rvert_w$ is the value of a boundary section, but $\tau(y) = y + Y$ has the coefficient $1$, so $\mathrm{Tc}(J) = R$ and $\lvert\mathrm{Tc}(J)\rvert_w = 1 > e^{-1}$. So $\mathcal O$ does not control $J$ at $w$ (Example 9.5.2). Equality of values with a boundary section at one point is not enough; control asks that $J$ look like a boundary ideal to every Taylor coefficient.

**Proposition 9.2.4 (control through the Gauss point).** Let $I$ and $J$ be admissible and $w \in \mathcal L$. Then $I \rhd_w J$ if and only if the centre of $w$ on $X_I$ is log regular and $\lvert J\rvert_{\eta_I(w)} = \lvert J\rvert_w$.

Node: SG0V10090B · Lean: none

Lean: the form with some log Taylor map in place of the Gauss point is `Singularity.controls_iff_gaussIdealValue`, and one direction for a choice of data is `Singularity.GaussChoice.controlsAt_of_idealNorm_eq`. The proposition for the Gauss point on the link is a field of the named input `Singularity.GaussPointOnLink`, which is not proved.

*Proof.* If the centre is log regular, Proposition 9.2.2(4) gives $\lvert J\rvert_{\eta_I(w)} = \lvert\mathrm{Tc}_R(J)\rvert_w \ge \lvert J\rvert_w$, so the inequality of Definition 9.2.3 holds if and only if $\lvert J\rvert_{\eta_I(w)} = \lvert J\rvert_w$. $\square$

**Proposition 9.2.5 (operations).** Let $s$, $a$, $b$ be admissible ideals, $w \in \mathcal L$ and $n \ge 1$.

1. $s \rhd_w ab$ if and only if $s \rhd_w a$ and $s \rhd_w b$.
2. If $s \rhd_w a$ and $s \rhd_w b$, then $s \rhd_w a + b$.
3. $s \rhd_w a^n$ if and only if $s \rhd_w a$.
4. $s \rhd_w \mathcal O_X$ if and only if the centre of $w$ on $X_s$ is log regular.
5. If $s \rhd_w a$, then $s \rhd_w \mathcal O_X$, $s \rhd_w s$ and $s \rhd_w \pi$.

Node: SG0V10090C · Lean: none

Lean: only part (2) and the unit ideal case of part (4), for one seminorm and one Taylor map, `Singularity.taylorControls_sup` and `Singularity.taylorControls_top`. Part (5) for the Gauss point on the link is a field of the named input `Singularity.GaussPointOnLink`, which is not proved. Part (5) with $a = \mathcal O_X$, from `Singularity.KatoBoundarySections`, is `Singularity.controlsAt_self_of_isGoodAt`.

*Proof.* Each statement requires, on both sides, that the centre of $w$ on $X_s$ be log regular; so we assume this and put $\eta = \eta_s(w)$. By Proposition 9.2.2(3), $\eta$ is a point of $\mathcal L$, so Proposition 7.1.6 applies to the values at $\eta$ as well as at $w$: values of ideals are multiplicative, $\lvert a + b\rvert = \max(\lvert a\rvert, \lvert b\rvert)$ and $\lvert\mathcal O\rvert = 1$. By Proposition 9.2.4, $s \rhd_w J$ means $\lvert J\rvert_\eta = \lvert J\rvert_w$.

(1) We have $\lvert a\rvert_\eta \ge \lvert a\rvert_w > 0$ and $\lvert b\rvert_\eta \ge \lvert b\rvert_w > 0$ by Proposition 9.2.2(4) and admissibility. So $\lvert ab\rvert_\eta = \lvert a\rvert_\eta\lvert b\rvert_\eta$ equals $\lvert ab\rvert_w = \lvert a\rvert_w\lvert b\rvert_w$ if and only if both factors agree.

(2) If $\lvert a\rvert_\eta = \lvert a\rvert_w$ and $\lvert b\rvert_\eta = \lvert b\rvert_w$, then $\lvert a + b\rvert_\eta = \max(\lvert a\rvert_\eta, \lvert b\rvert_\eta) = \max(\lvert a\rvert_w, \lvert b\rvert_w) = \lvert a + b\rvert_w$.

(3) $\lvert a^n\rvert_\eta = \lvert a\rvert_\eta^n$ and $\lvert a^n\rvert_w = \lvert a\rvert_w^n$, and $t \mapsto t^n$ is injective on $[0, \infty)$.

(4) $\lvert\mathcal O\rvert_\eta = 1 = \lvert\mathcal O\rvert_w$, so the condition of Proposition 9.2.4 reduces to log regularity.

(5) If $s \rhd_w a$, the centre is log regular, so $s \rhd_w \mathcal O_X$ by (4). The ideal $s\mathcal O_{X_s}$ is invertible, since the blowup makes $s$ invertible and the pullback of an invertible ideal to the normalization is invertible; and $V(s\mathcal O_{X_s}) \subseteq V(\pi\mathcal O_{X_s})$ because $\pi \subseteq \sqrt s$. By Lemma 9.1.8, $sR$ is generated by a boundary section, and by Proposition 9.2.2(3) its values at $\eta$ and at $w$ agree. So $s \rhd_w s$. The same argument applies to the invertible ideal $\pi R$ and gives $s \rhd_w \pi$. $\square$

The hypothesis of admissibility is used only in (1), through the positivity of $\lvert a\rvert_w$ and $\lvert b\rvert_w$. Without it, (1) fails trivially: if $\lvert b\rvert_w = 0$, then $\lvert ab\rvert_w = 0$, and one could have $s \rhd_w ab$ by accident without $s \rhd_w a$.

**Example 9.2.6 (Gauss point of the boundary line).** Let $k$ be perfect, $(X, \pi) = (\mathbb A^2, (x))$ and $I = \mathcal O$. The origin is an snc point with $e_1 = x$, $y_1 = y$, $s = 0$, and $\tau(f) = f(x(1 + X), y + Y)$. Let $f = \sum_{i,j}c_{ij}x^iy^j \in k[x, y]$ be nonzero, let $i_0 = \operatorname{ord}_xf$ be the least $i$ with $c_{ij} \neq 0$ for some $j$, and let $j_0$ be the largest $j$ with $c_{i_0j} \neq 0$. The coefficient of $X^{i'}Y^{j'}$ in $\tau(f)$ is
$$\partial^{(i',j')}f = \sum_{i \ge i',\, j \ge j'}\binom{i}{i'}\binom{j}{j'}c_{ij}\,x^iy^{j - j'},$$
which is divisible by $x^{i_0}$. For $(i', j') = (0, j_0)$, the terms with $i = i_0$ reduce to the single term $c_{i_0j_0}x^{i_0}$, because $c_{i_0j} = 0$ for $j > j_0$; so $\partial^{(0,j_0)}f = x^{i_0}(c_{i_0j_0} + xh)$ with $h \in k[x, y]$, and $c_{i_0j_0} + xh$ is a unit of $R = k[x, y]_{(x,y)}$. Hence $\mathrm{Tc}_R((f)) = (x^{i_0})$. Every element of $R$ is $f/g$ with $g(0) \neq 0$, and $(f/g) = (f)$; so for every $f \in R$, $\mathrm{Tc}_R((f)) = (x^{\operatorname{ord}_xf})$, where $\operatorname{ord}_x$ is the order of vanishing along the line $V(x)$. By Proposition 9.2.2(4), for every $w \in \mathcal L$ centred at the origin,
$$\lvert f\rvert_{\eta(w)} = \lvert x\rvert_w^{\operatorname{ord}_xf} = e^{-\operatorname{ord}_xf}.$$
So $\eta(w)$ is the divisorial point of the line $x = 0$, with centre the generic point of $V(x)$, and it is the same point for every $w$ centred at the origin. For instance, for the monomial point $w$ with $\lvert x\rvert_w = e^{-1}$ and $\lvert y\rvert_w = e^{-t}$, the value $\lvert f\rvert_w = \max\{e^{-i - tj} : c_{ij} \neq 0\}$ depends on $t$, but $\lvert f\rvert_{\eta(w)} = e^{-i_0}$ does not; the coefficient $\partial^{(0,j_0)}f$ is the one that realizes the maximum. The whole part of the link centred at the origin is sent to one point, which is the skeleton of the snc pair $(\mathbb A^2, V(x))$ near the origin. Consequently, for an admissible ideal $J$, $\mathcal O$ controls $J$ at $w$ if and only if $\lvert J\rvert_w = e^{-\operatorname{ord}_xJ}$, where $\operatorname{ord}_xJ$ is the least order along $V(x)$ of an element of $J$. Since $\lvert J\rvert_w = \lvert J\rvert_{\eta(w)} = \lvert\mathrm{Tc}_R(J)\rvert_w$ and $\mathrm{Tc}_R(J) = (x^{\operatorname{ord}_xJ})$, this happens exactly when $J$ and $x^{\operatorname{ord}_xJ}$ have the same value at $w$; for $J = (x^2(1 + y))$ it holds at every $w$ centred at the origin, and for $J = (x, y)$ at none.

The section reduces control to an equality of two points of the link on one ideal. The next section shows what control buys: a log blowup that makes the ideal principal near $w$, and the transitivity that the patching of Chapter 10 needs.
