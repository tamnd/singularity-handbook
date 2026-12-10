---
title: Characteristic zero
nodes: [SG0V100109, SG0V10010A, SG0V10010C, SG0V10010B]
sources: [Hir64, Kol07, BM97, Vil89, EV98, EH02, Wlo05, Mat, Har, RegSm]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Characteristic zero

Over a field of characteristic zero [every reduced separated scheme of finite type has a resolution in every form of Section 1.2]{.unproved latex-cmd="hbwarn"}. This is Hironaka's theorem, which the book cites (Theorem 1.3.5). The reader should know how it is proved, for one reason above all: the method of this book does not follow Hironaka's induction, because the tool on which that induction rests does not exist in characteristic $p$. This section explains the tool, the hypersurface of maximal contact, proves the part of its existence that is elementary, computes one example, and outlines the induction at the level of a sketch.

### Order and Hasse derivatives

The basic invariant of a singular point of a hypersurface is its multiplicity, the order of the equation.

**Definition 1.3.1 (order of an ideal; Hasse derivatives).** Let $(R, \mathfrak m)$ be a Noetherian local ring and $I \subseteq R$ an ideal. The *order* of $I$ is $\operatorname{ord} I = \max\{d \ge 0 : I \subseteq \mathfrak m^d\}$, with $\operatorname{ord} 0 = \infty$. For a point $a$ of a scheme $M$ and a coherent ideal $I \subseteq \mathcal O_M$ we write $\operatorname{ord}_a I$ for the order of $I_a$ in $\mathcal O_{M,a}$, and $\operatorname{ord}_a f = \operatorname{ord}_a (f)$. On a polynomial ring $k[x_1, \dots, x_n]$ the *Hasse derivatives* $D^{(\alpha)}$, $\alpha \in \mathbb N^n$, are the $k$-linear maps defined by the identity
$$f(x + T) = \sum_{\alpha \in \mathbb N^n} D^{(\alpha)} f(x)\, T^\alpha \quad \text{in } k[x_1, \dots, x_n, T_1, \dots, T_n].$$

Node: SG0V100109 · Lean: none

For a $k$-rational point $a \in k^n$, substituting $x = a$ in the identity gives Taylor's formula $f(a + T) = \sum_\alpha D^{(\alpha)} f(a) T^\alpha$, so
$$\operatorname{ord}_a f = \min\{|\alpha| : D^{(\alpha)} f(a) \ne 0\}.$$
For example $\operatorname{ord}_0(y^2 - x^3) = 2$, and $\operatorname{ord}_0 I = 1$ for every ideal $I \subseteq \mathfrak m_0$ containing a member of a regular system of parameters, such as $I = (x, y)$. On monomials, $D^{(\alpha)} x^\beta = \binom{\beta}{\alpha} x^{\beta - \alpha}$, with $\binom{\beta}{\alpha} = \prod_i \binom{\beta_i}{\alpha_i}$. In characteristic zero $D^{(\alpha)} = \frac{1}{\alpha!}\partial^\alpha$, where $\partial^\alpha$ is the iterated partial derivative. In characteristic $p$ the iterated partial derivatives lose information that the Hasse derivatives keep: $\partial^p x^p/\partial x^p = p! = 0$, while $D^{(p)} x^p = \binom{p}{p} = 1$. Every partial derivative of $x^p$ vanishes, yet $x^p$ has order $p$ and not infinite order at the origin; the Hasse derivatives see this. We use the following elementary fact repeatedly: if $\partial$ is a $k$-derivation of $k[x_1, \dots, x_n]$ and $\mathfrak p$ is a prime ideal, then $\partial(\mathfrak p^e) \subseteq \mathfrak p^{e-1}$ for $e \ge 1$, by the Leibniz rule applied to a product of $e$ elements of $\mathfrak p$. So a derivation lowers the order at any point by at most one.

### Maximal contact

Let $f$ define a hypersurface in a regular variety and let $d$ be the largest order of $f$ near a point. The points of order $d$ form a closed set, the locus where the singularity is worst. The idea of Hironaka's induction is to find, locally, a regular hypersurface $H$ that contains this locus and keeps containing it after the blowups that the resolution performs. On $H$ the problem lives in one dimension less.

**Definition 1.3.2 (hypersurface of maximal contact).** Let $M$ be a regular scheme, $f \in \mathcal O(M)$, $a \in M$, and let $d = \operatorname{ord}_a f \ge 1$ be the maximal order of $f$ on a neighbourhood $U$ of $a$. A regular hypersurface $H \subseteq U$ through $a$ is a *hypersurface of maximal contact* for $f$ at $a$ if

1. every point of $U$ at which $f$ has order $d$ lies in $H$, and
2. the same holds after every finite sequence of blowups $U_m \to \cdots \to U_1 \to U_0 = U$ whose centres are regular and lie in the locus of order $d$ of the current transform of $f$: the points of order $d$ of the strict transform of $f$ on $U_m$ lie in the strict transform of $H$.

Node: SG0V10010A · Lean: `Singularity.IsMaximalContact`

Lean: the sequences of blowups of condition 2 are `Singularity.IsOrderBlowupSequence`, with the locus of order $d$ of the strict transform of $f$ as `Singularity.transformOrderLocus`.

In this definition the transform of $f$ on $U_{i+1}$ is $f$ divided by the $d$-th power of a local equation of the new exceptional divisor; this is well defined because the centre lies in the locus of order $d$. The first condition alone is easy to satisfy in many examples. The second condition is what makes $H$ useful, and it is what fails in characteristic $p$: Section 1.4 gives an $f$ in characteristic $2$ for which no regular hypersurface satisfies even condition 1 near the origin.

**Proposition 1.3.3 (maximal contact exists in characteristic zero).** Let $k$ be a field of characteristic zero, $f \in k[x_1, \dots, x_{n-1}, z]$ with $\operatorname{ord}_0 f = d \ge 1$, and assume that $h = \partial^d f/\partial z^d$ does not vanish at the origin. Let $U = \{h \ne 0\} \subseteq \mathbb A^n_k$, $g = \partial^{d-1} f/\partial z^{d-1}$ and $H = V(g) \cap U$. Then:

1. the order of $f$ at every point of $U$ is at most $d$;
2. $H$ is a regular hypersurface through the origin;
3. every point of $U$ at which $f$ has order $d$ lies in $H$;
4. $H$ is a hypersurface of maximal contact for $f$ at the origin.

Node: SG0V10010C · Lean: `Singularity.maximalContact_of_charZero`

Lean: parts (1) to (3), in every characteristic. Part (1) is `Singularity.notMem_pow_succ_of_iterate_pderiv_notMem` and part (3) is `Singularity.iterate_pred_pderiv_mem_of_mem_pow`, over every commutative ring. For part (2), $H$ passes through the origin by `Singularity.eval_iterate_pred_pderiv_eq_zero`, $g$ is not a constant by `Singularity.iterate_pred_pderiv_ne_C`, and $V(g)$ is regular at every point of $H$, closed or not, by `Singularity.isRegularLocalRing_maximalContact`, without the Jacobian criterion. In the form of the book, with the order of $f$ taken in the local ring of each point of $U$, parts (1) and (3) are `Singularity.notMem_localization_pow_succ_of_iterate_pderiv_notMem` and `Singularity.iterate_pred_pderiv_mem_of_mem_localization_pow`, and parts (1) to (4) together are `Singularity.maximalContact_of_charZero`, with $H$ of maximal contact in the sense of `Singularity.IsMaximalContact`. Part (4), which the book cites, is stated as `Singularity.MaximalContactCharZero` and proved as `Singularity.maximalContactCharZero`, so `Singularity.maximalContact_of_charZero` has no named input. On $U$ the conditions of maximal contact other than condition 2 hold by `Singularity.isMaximalContact_of_contact`, and condition 2 is Giraud's lemma, started with the derivation $\partial/\partial z$ by `Singularity.Giraud.isGiraudInvariant_of_iterate` and carried along every sequence of blowups of Definition 1.3.2 by `Singularity.Giraud.IsGiraudInvariant.blowup` and `Singularity.IsOrderBlowupSequence.transformOrderLocus_subset`.

*Proof of (1) to (3).* (1) If $f$ had order at least $d + 1$ at a point $a \in U$ with prime ideal $\mathfrak p_a$, then $f \in \mathfrak p_a^{d+1}$, and applying the derivation $\partial/\partial z$ $d$ times would give $h \in \mathfrak p_a$, that is, $h(a) = 0$, contradicting $a \in U$.

(2) Since $f \in \mathfrak m_0^d$, the same argument gives $g \in \mathfrak m_0$, so $0 \in H$. At every point $a \in H$ we have $\partial g/\partial z = h$, and $h(a) \ne 0$. By the Jacobian criterion $H$ is smooth over $k$ at $a$, hence regular [RegSm], and it has codimension one in $\mathbb A^n_k$ because $g$ is not a constant.

(3) If $f$ has order $d$ at $a$, then $f \in \mathfrak p_a^d$, so $g \in \mathfrak p_a$, that is, $a \in H$. $\square$

Assertion (4) is the substance of the proposition. The text does not prove it and refers to [Kol07, Chapter 3] and [Wlo05]; Lean proves it, as the paragraph after the statement says. It says that condition 2 of Definition 1.3.2 holds: after a blowup with a regular centre inside the locus of order $d$, the strict transform of $H$ is again given, near the points of order $d$, by the $(d-1)$-st $z$-derivative of the transform of $f$ in suitable coordinates. Characteristic zero enters in two places. First, the hypothesis that $\partial^d f/\partial z^d$ does not vanish at the origin can always be arranged in characteristic zero: after a linear change of coordinates the form of degree $d$ of $f$ contains $z^d$ with a nonzero coefficient $c$, and then $\partial^d f/\partial z^d(0) = d!\,c \ne 0$. In characteristic $p \le d$ the factor $d!$ vanishes, and the hypothesis can fail in every system of coordinates. Second, the proof of (4) completes the $d$-th power in $z$, substituting $z - c_{d-1}/d$ for $z$, where $c_{d-1}$ is the coefficient of $z^{d-1}$ (the Tschirnhausen transformation), and this needs $d$ to be invertible.

**Example 1.3.4 (a surface in characteristic zero).** Let $k = \mathbb C$ and $f = z^2 + x^3 + y^5 \in \mathbb C[x, y, z]$. The order at the origin is $2$, and $\partial^2 f/\partial z^2 = 2$ is a unit, so Proposition 1.3.3 applies with $g = \partial f/\partial z = 2z$ and $H = V(z)$. The points of order $2$ of $f$ are the points where $f$ and its first partials $3x^2$, $5y^4$, $2z$ vanish: only the origin, which lies in $H$. Blow up the origin.

*The $x$ chart*, $y = x y_1$, $z = x z_1$:
$$f = x^2 z_1^2 + x^3 + x^5 y_1^5 = x^2\big(z_1^2 + x(1 + x^2 y_1^5)\big).$$
The strict transform $f_1 = z_1^2 + x(1 + x^2 y_1^5)$ has partials $\partial_x f_1 = 1 + 3x^2 y_1^5$, $\partial_{y_1} f_1 = 5x^3 y_1^4$, $\partial_{z_1} f_1 = 2z_1$. If the last two vanish, then $z_1 = 0$ and $x y_1 = 0$, so $x^2 y_1^5 = 0$ and $\partial_x f_1 = 1$. So $V(f_1)$ is smooth in this chart, and there are no points of order $2$. The strict transform of $H$ is $V(z_1)$.

*The $y$ chart*, $x = y x_1$, $z = y z_1$:
$$f = y^2 z_1^2 + y^3 x_1^3 + y^5 = y^2\big(z_1^2 + y(x_1^3 + y^2)\big).$$
The strict transform is $f_1 = z_1^2 + y x_1^3 + y^3$, with partials $2z_1$, $x_1^3 + 3y^2$ and $3y x_1^2$. They vanish together only where $z_1 = 0$ and $x_1 = y = 0$: the origin of the chart, where $f_1$ has order $2$. It lies in the strict transform $V(z_1)$ of $H$, as maximal contact predicts, and the induction continues on $V(z_1)$ with the curve $y(x_1^3 + y^2)$.

*The $z$ chart*, $x = z x_2$, $y = z y_2$:
$$f = z^2\big(1 + z x_2^3 + z^3 y_2^5\big),$$
and the strict transform equals $1$ on the exceptional divisor $V(z)$, so it does not meet it.

Now let $k$ have characteristic $2$. The same $f = z^2 + x^3 + y^5$ has order $2$ at the origin, but $\partial f/\partial z = 2z = 0$ and $\partial^2 f/\partial z^2 = 0$, so the recipe of Proposition 1.3.3 produces nothing. The Hasse derivative $D_z^{(2)} f = 1$ shows that the order is $2$, but no derivative of $f$ is a regular function of order one that cuts out the points of order $2$. For this particular $f$ the plane $V(z)$ still contains the points of order $2$ near the origin, but Section 1.4 shows that in general no hypersurface works.

### Hironaka's theorem

**Theorem 1.3.5 (Hironaka [Hir64]).** Let $k$ be a field of characteristic zero.

1. Every reduced separated scheme of finite type over $k$ has a strong resolution by one blowup (Definition 1.2.5), and so a log resolution and a resolution.
2. Every reduced closed subscheme $X$ of a regular scheme $M$ of finite type over $k$ has an embedded resolution (Definition 1.2.3).
3. Every coherent ideal $I$ on a regular scheme $M$ of finite type over $k$ with $V(I)$ nowhere dense has a principalization (Definition 1.2.4).

In each case the morphism can be taken to be a composite of blowups with regular centres, chosen by an algorithm that is compatible with smooth morphisms and field extensions [Vil89], [BM97], [EV98], [EH02], [Wlo05], [Kol07, Chapter 3].

Node: SG0V10010B · Lean: `Singularity.strongResolution_charZero`

Lean: cited, stated as `Singularity.strongResolution_charZero` (1), `Singularity.embeddedResolution_charZero` (2) and `Singularity.principalization_charZero` (3), with `Singularity.IsPrincipalization` for Definition 1.2.4; the weaker form `Singularity.resolutionInDim_charZero` is proved in the base package. The composite of blowups chosen by an algorithm is not stated.

Hironaka proved the existence of resolution, embedded resolution and principalization as sequences of blowups [Hir64]. The algorithmic proofs cited make the centres canonical, so the construction is global without any gluing; [this gives forms (2) and (3) and a resolution $\pi \colon W \to X$ that is a composite of blowups of regular centres lying over $\operatorname{Sing} X$, with $W$ regular and $\pi^{-1}(\operatorname{Sing} X)$ an snc divisor]{.unproved latex-cmd="hbwarn"}. Form (1) then follows from Remark 1.3.7.

**Remark 1.3.6 (the induction in outline).** We describe the proof of (3) in five steps. The other forms are deduced from it. The description is a sketch, not a proof; Kollár's book [Kol07, Chapter 3] gives the complete argument.

1. *Reduction to ideals.* Embedded resolution of $X \subseteq M$ reduces to principalization of ideals on regular schemes, and principalization of $I$ reduces to lowering the maximal order of $I$. One works with *marked ideals* $(I, d)$, where $d$ is the order to be lowered, and allows only blowups of regular centres contained in the locus where $\operatorname{ord} I \ge d$.
2. *Maximal contact.* Near a point where $I$ has its maximal order $d$, choose a hypersurface $H$ of maximal contact (Proposition 1.3.3). The locus of order $d$ lies in $H$ and stays in the strict transforms of $H$.
3. *Coefficient ideal.* Form on $H$ the *coefficient ideal* $C(I, H)$, built from the restrictions to $H$ of the derivatives of $I$ of order less than $d$, with suitable weights. Its marked ideal on $H$ has the same locus of maximal order as $(I, d)$, and the two transform in the same way under the permitted blowups.
4. *Induction on dimension.* Resolve the marked coefficient ideal on $H$, which has dimension one less. The local choices of $H$ are not unique, but the centres they produce are: the invariant that chooses the centre does not depend on $H$. Different proofs show this in different ways (by homogenization [Wlo05], or by a resolution invariant [BM97], [Vil89]).
5. *Induction on the order.* After the resolution of step 4, the order of the transform of $I$ is less than $d$ everywhere. Induction on $d$ finishes.

Step 2 is the step that fails in characteristic $p$: Section 1.4 shows a hypersurface whose locus of maximal order is not contained in any regular hypersurface, even formally. Step 4 also fails, in a different way: the natural invariants that replace the coefficient ideal can increase after a permitted blowup, at the so-called kangaroo points of Section 1.4.

**Remark 1.3.7 (the one blowup form in characteristic zero).** A composite of blowups along coherent ideals of a Noetherian scheme $X$, each centre lying over a closed subset $Z \subseteq X$, is itself the blowup of one coherent ideal $J$ of $\mathcal O_X$ with $V(J) \subseteq Z$. For varieties over an algebraically closed field this is a case of [Har, Theorem II.7.17]; the general statement, with a construction of $J$, is in Section 6.1. Applied to the algorithmic resolution of Theorem 1.3.5, with $Z = \operatorname{Sing} X$, [it gives a strong resolution by one blowup]{.unproved latex-cmd="hbwarn"}. This observation is what makes the one blowup form natural: in characteristic zero it costs nothing beyond the sequence of blowups. In characteristic $p$ no sequence of blowups is known in general, and the method of this book constructs the ideal $J$ directly.
