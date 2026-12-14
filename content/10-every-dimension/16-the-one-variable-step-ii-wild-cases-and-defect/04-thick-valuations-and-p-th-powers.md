---
title: Thick valuations and p-th powers
nodes: [SG0V101609, SG0V10160A, SG0V10160B, SG0V10160C, SG0V10160D, SG0V10160E, SG0V10160F, SG0V10160G, SG0V10160H]
sources: [BGR, Mat, Coh46, Anon26]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Thick valuations and $p$-th powers

In case W-in, the step of Section 16.6 exchanges the variable $U$ for a coordinate of the base. Which coordinate is used depends on the approximant $a$: we need a coordinate $x_i$ along which $a$ is not a $p$-th power. Proposition 15.3.7(2) gives the input: $a$ is far from the set $l^p$ of $p$-th powers, $\operatorname{dist}(a, l^p) \ge \delta^q$. What we need is a derivative of $a$ that is large. Over a complete discretely valued field $\kappa((\pi))$ with $\kappa$ perfect this is familiar. An element $\sum_na_n\pi^n$ is close to a $p$-th power exactly when its coefficients $a_n$ with $p \nmid n$ are small, and these are the coefficients that $\pi\,d/d\pi$ sees. For a function field $l$ the same holds as long as a $p$-basis of $l$ stays $p$-independent in the completion. We call such valuations thick. This section proves that thickness has six equivalent forms, decides it for discrete valuations and for Gauss extensions, and proves the $p$-th power criterion for thick valuations. Whether the criterion holds without thickness is an open question. We answer it for the arc valuation, which is the standard example of a valuation that is not thick.

Throughout this section, $k$ is a perfect field of characteristic $p$. By a *valued function field* over $k$ we mean a field $L$, finitely generated over $k$, with a nontrivial absolute value $\lvert\cdot\rvert$ trivial on $k$. Every function field in $\Omega$ is one. We write $\hat L$ for the completion of $L$, and $r = \operatorname{trdeg}_kL$, which is at least $1$ because the absolute value is nontrivial and trivial on $k$. By Proposition 3.2.5 a $p$-basis of $L$ (Definition 3.2.1) is the same as a separating transcendence basis of $L/k$, and it has $r$ elements. If $x_1, \dots, x_r$ is one, the $p^r$ monomials $x^\alpha$ with $\alpha \in \{0, \dots, p - 1\}^r$ form a basis of $L$ over $L^p$, and every $z \in L$ has a unique expansion

$$z = \sum_\alpha c_\alpha^px^\alpha, \qquad c_\alpha \in L.$$

We call it the *$p$-expansion* of $z$. The derivations $\partial_1, \dots, \partial_r$ of $L$ *dual to the $p$-basis* are given by $\partial_i(x_j) = \delta_{ij}$. They exist and are unique because $L = L^p(x_1, \dots, x_r)$ and the monomials $x^\alpha$ are a basis over $L^p$: put $\partial_i(\sum_\alpha c_\alpha^px^\alpha) = \sum_\alpha\alpha_ic_\alpha^px^{\alpha - e_i}$. Every derivation kills $L^p$, so a derivation $D$ of $L$ is determined by the values $D(x_i)$, and $D = \sum_iD(x_i)\partial_i$. Since $k$ is perfect, $k \subseteq L^p$, and every derivation of $L$ is $k$-linear.

### Thickness

The absolute value of a sum $\sum_\alpha c_\alpha^px^\alpha$ is at most the largest absolute value of its terms. Thickness asks that it is not much smaller.

**Definition 16.4.1 (thick valuation).** Let $L$ be a valued function field over $k$ and $x_1, \dots, x_r$ a $p$-basis of $L$. The valuation of $L$ is *thick* if there is a constant $C > 0$ such that

$$\Big\lvert\sum_\alpha c_\alpha^px^\alpha\Big\rvert \ge C\max_\alpha\lvert c_\alpha^px^\alpha\rvert$$

for every family $(c_\alpha)$ of elements of $L$ indexed by $\alpha \in \{0, \dots, p - 1\}^r$. We call such a $C$ a *thickness constant* for the $p$-basis.

Node: SG0V101609 · Lean: `Singularity.Monomialization.IsThickValuation`

Lean: a thickness constant is `Singularity.Monomialization.IsThicknessConstant`.

A thickness constant satisfies $C \le 1$, as one sees by taking a single nonzero term. The definition refers to a $p$-basis, but Theorem 16.4.2 shows that thickness does not depend on the choice: form (ii) there does not mention a $p$-basis. The constant does depend on the $p$-basis. For an example, let $L = k(x)$ with the $x$-adic absolute value, $\lvert x\rvert = e^{-1}$, and the $p$-basis $x$. The term $c_i^px^i$ has additive value $p\,v(c_i) + i$, and for $0 \le i < p$ these values lie in distinct classes modulo $p$. So the values of the nonzero terms are distinct, the absolute value of the sum is the largest absolute value of a term, and $C = 1$ is a thickness constant. For a non-example, Example 16.4.4 below is a valued function field of transcendence degree $2$ in which a sum of two terms of absolute value $\lvert x\rvert$ can be arbitrarily small.

**Theorem 16.4.2 (forms of thickness).** Let $L$ be a valued function field over $k$, $x_1, \dots, x_r$ a $p$-basis of $L$, and $\partial_1, \dots, \partial_r$ the derivations dual to it. The following are equivalent.

(i) The valuation of $L$ is thick.

(ii) $[\hat L : \hat L^p] = p^r = [L : L^p]$.

(iii) The monomials $x^\alpha$, $\alpha \in \{0, \dots, p - 1\}^r$, are linearly independent over $\hat L^p$.

(iv) The extension $\hat L/L$ is separable in the sense of Definition 3.2.2, that is, the map $L \otimes_{L^p}\hat L^p \to \hat L$ is injective.

(v) The derivations $\partial_1, \dots, \partial_r$ are bounded: there is $B$ with $\lvert\partial_iz\rvert \le B\lvert z\rvert$ for all $i$ and all $z \in L$.

(vi) Every derivation $D \colon L \to L$ is bounded.

If $C$ is a thickness constant for the $p$-basis, then $\lvert x_i\partial_iz\rvert \le C^{-1}\lvert z\rvert$ for all $i$ and $z \in L$.

Node: SG0V10160A · Lean: `Singularity.Monomialization.isThickValuation_tfae`

Lean: for subfields of the big field with a finite $p$-basis, $k$ perfect, `Singularity.Monomialization.isThickValuation_tfae`, with the bound for a thickness constant `Singularity.Monomialization.IsThicknessConstant.absVal_mul_derivation_le`.

*Idea of the proof.* The completion $\hat L$ is a vector space over the complete field $\hat L^p$, and it is spanned by the monomials $x^\alpha$, because their span is closed and contains the dense subfield $L$. So (ii) and (iii) say the same thing, and (iv) is a restatement of (iii). On a finite dimensional space over a complete field all norms are equivalent, and this turns (iii) into the inequality (i). The derivations enter because $x_i\partial_i$ multiplies the term $c_\alpha^px^\alpha$ by $\alpha_i$. So a bound on the terms bounds the derivations, and a bounded derivation extends to $\hat L$ and kills a relation among the monomials.

*Proof.* Two facts about the completion are used throughout. First, Frobenius $z \mapsto z^p$ is injective, satisfies $\lvert z^p\rvert = \lvert z\rvert^p$, and maps Cauchy sequences to Cauchy sequences; so $\hat L^p$ is a complete subfield of $\hat L$, and it is the closure of $L^p$. Second, the absolute value of $\hat L^p$ is nontrivial, since that of $L$ is.

*(i) implies (iii).* Let $C$ be a thickness constant and suppose $\sum_\alpha d_\alpha x^\alpha = 0$ with $d_\alpha \in \hat L^p$. Write $d_\alpha = e_\alpha^p$ with $e_\alpha \in \hat L$ and choose $c_{\alpha, n} \in L$ with $c_{\alpha, n} \to e_\alpha$ as $n \to \infty$. Then $z_n = \sum_\alpha c_{\alpha, n}^px^\alpha \in L$ tends to $\sum_\alpha e_\alpha^px^\alpha = 0$, while thickness gives $\lvert z_n\rvert \ge C\max_\alpha\lvert c_{\alpha, n}^px^\alpha\rvert$, which tends to $C\max_\alpha\lvert d_\alpha x^\alpha\rvert$. So $\max_\alpha\lvert d_\alpha x^\alpha\rvert = 0$ and all $d_\alpha$ vanish.

*(ii) is equivalent to (iii).* Let $V = \sum_\alpha\hat L^px^\alpha \subseteq \hat L$. It is a finite dimensional subspace of the normed space $\hat L$ over the complete field $\hat L^p$, hence complete in the induced norm and closed in $\hat L$ [BGR, Section 2.3]. It contains $L = \sum_\alpha L^px^\alpha$, which is dense in $\hat L$. So $V = \hat L$, and $[\hat L : \hat L^p] = \dim V \le p^r$, with equality if and only if the $p^r$ spanning monomials are linearly independent over $\hat L^p$. Finally $[L : L^p] = p^r$ by Theorem 3.2.3(c).

*(iii) is equivalent to (iv).* The monomials $x^\alpha$ form a basis of $L$ over $L^p$, so $L \otimes_{L^p}\hat L^p$ is free over $\hat L^p$ with basis $x^\alpha \otimes 1$, and its image in $\hat L$ is $\sum_\alpha x^\alpha\hat L^p$. The map is injective if and only if the $x^\alpha$ are independent over $\hat L^p$.

*(iii) implies (i).* By (ii) and (iii), the $x^\alpha$ form a basis of $\hat L$ over $\hat L^p$. On $\hat L$ we have two norms over the complete valued field $\hat L^p$: the absolute value, and $\lVert\sum_\alpha d_\alpha x^\alpha\rVert = \max_\alpha\lvert d_\alpha x^\alpha\rvert$. All norms on a finite dimensional vector space over a complete field with a nontrivial absolute value are equivalent [BGR, Section 2.3]. So there is $C > 0$ with $\lvert z\rvert \ge C\lVert z\rVert$ for all $z \in \hat L$, and for $z \in L$ this is the inequality of Definition 16.4.1.

*(i) implies (v), with the stated bound.* Let $z = \sum_\alpha c_\alpha^px^\alpha$. Then $x_i\partial_iz = \sum_\alpha\alpha_ic_\alpha^px^\alpha$, so

$$\lvert x_i\partial_iz\rvert \le \max_\alpha\lvert c_\alpha^px^\alpha\rvert \le C^{-1}\lvert z\rvert.$$

Hence $\lvert\partial_iz\rvert \le C^{-1}\lvert x_i\rvert^{-1}\lvert z\rvert$, and $B = C^{-1}\max_i\lvert x_i\rvert^{-1}$ will do.

*(v) implies (vi).* A derivation $D$ of $L$ is $\sum_iD(x_i)\partial_i$, so $\lvert Dz\rvert \le B\max_i\lvert D(x_i)\rvert\,\lvert z\rvert$.

*(vi) implies (v)* is clear, since the $\partial_i$ are derivations of $L$.

*(v) implies (iii).* A bounded additive map is uniformly continuous, so $\partial_i$ extends to a continuous additive map $\hat\partial_i \colon \hat L \to \hat L$. By continuity of multiplication, $\hat\partial_i$ is a derivation, and $\hat\partial_i(e^p) = \lim_n\partial_i(c_n^p) = 0$ for $e = \lim_nc_n$ with $c_n \in L$; so $\hat\partial_i$ kills $\hat L^p$, and $\hat\partial_i(x_j) = \delta_{ij}$. Suppose that the monomials are dependent over $\hat L^p$, and choose a relation $\sum_\alpha d_\alpha x^\alpha = 0$, $d_\alpha \in \hat L^p$, with the least number of nonzero coefficients. Fix $\beta$ with $d_\beta \ne 0$, and divide by $d_\beta$, so that $d_\beta = 1$. Apply $x_i\hat\partial_i$, which multiplies $d_\alpha x^\alpha$ by $\alpha_i$, and subtract $\beta_i$ times the relation:

$$\sum_\alpha(\alpha_i - \beta_i)\,d_\alpha x^\alpha = 0.$$

The coefficient of $x^\beta$ is now $0$, so this relation has fewer nonzero coefficients and must be trivial: $(\alpha_i - \beta_i)d_\alpha = 0$ for all $\alpha$ and $i$. Since $0 \le \alpha_i, \beta_i \le p - 1$, the integer $\alpha_i - \beta_i$ is zero in $k$ only when $\alpha_i = \beta_i$. So $d_\alpha = 0$ for $\alpha \ne \beta$, and the relation reads $x^\beta = 0$, which is absurd. $\square$

Form (ii) shows that thickness is a property of the valued field $L$, independent of the $p$-basis. Form (vi) is the one used in Chapter 17: Proposition 17.1.7 identifies thick valuations with valued function fields that have bounded derivations, and these are the fields that Statement F (Section 19.1) is about. The perfectness of $k$ is used twice. It makes a $p$-basis of $L$ a separating transcendence basis with $r$ elements, and it makes every derivation $k$-linear, so that in (vi) it does not matter whether we speak of derivations or of $k$-derivations. Over an imperfect ground field the two differ (Example 16.4.7 and Section 17.6).

### Discrete valuations and Gauss extensions

**Proposition 16.4.3 (discrete valuations).** Let $L$ be a valued function field over $k$ of transcendence degree $r$ whose absolute value is discrete, that is, $\lvert L^\times\rvert$ is cyclic, and let $s$ be the transcendence degree over $k$ of its residue field $\kappa$. Then $L$ is thick if and only if $s = r - 1$.

Node: SG0V10160B · Lean: `Singularity.Monomialization.isThickValuation_iff_residueTrdeg_add_one_eq`

Lean: in the big field, for a finite $p$-basis $B$ and thickness for $B$; Step 1 is `Singularity.Monomialization.exists_isPBasis_residueField`, and the basis of the completion over its $p$-th powers is `Singularity.Monomialization.linearIndependent_residueMonomial_completion` and `Singularity.Monomialization.span_residueMonomial_completion`.

*Proof.* Let $\mathcal O$ be the valuation ring, a discrete valuation ring, and $\pi$ a uniformizer. Its completion $\hat{\mathcal O}$ is a complete discrete valuation ring of characteristic $p$, so by Cohen's structure theorem (Theorem 3.5.2, [Coh46], [Mat, Theorem 28.3]) it contains a coefficient field, and $\hat{\mathcal O} \cong \kappa[[\pi]]$. Hence $\hat L \cong \kappa((\pi))$ as valued fields.

*Step 1: the $p$-degree of $\kappa$ is at most $s$.* By Abhyankar's inequality (Theorem 4.3.2), $1 + s \le r$, so $s$ is finite. Let $W$ be a transcendence basis of $\kappa/k$, so that $\kappa$ is algebraic over $k(W)$, and let $b_1, \dots, b_t \in \kappa$ be $p$-independent. The field $M = k(W)(b_1, \dots, b_t)$ is finite over $k(W)$. Since $M^p \subseteq \kappa^p$, the elements $b_1, \dots, b_t$ are $p$-independent in $M$ as well, so $t \le \operatorname{pdeg}M$. By Theorem 3.2.4(b) and (a), $\operatorname{pdeg}M = \operatorname{pdeg}k(W) = s + \operatorname{pdeg}k = s$. So every $p$-independent subset of $\kappa$ has at most $s$ elements, and $\kappa$ has a finite $p$-basis $B$ with $\lvert B\rvert = \operatorname{pdeg}\kappa \le s$.

*Step 2: the degree of the completion.* We show $[\kappa((\pi)) : \kappa((\pi))^p] = p^{1 + \lvert B\rvert}$. Since Frobenius acts coefficientwise, $\kappa((\pi))^p = \kappa^p((\pi^p))$. Every $z = \sum_na_n\pi^n$ in $\kappa((\pi))$ can be written, by expanding each $a_n$ in the basis $b^\beta$ of $\kappa$ over $\kappa^p$ and splitting $n = pm + i$ with $0 \le i < p$, as

$$z = \sum_{0 \le i < p}\ \sum_\beta b^\beta\pi^i\Big(\sum_ma_{pm + i, \beta}^p\pi^{pm}\Big), \qquad a_n = \sum_\beta a_{n, \beta}^pb^\beta,$$

and the coefficients of $\pi^n$ show that the expression is unique. So the $p^{1 + \lvert B\rvert}$ elements $b^\beta\pi^i$ form a basis of $\kappa((\pi))$ over $\kappa^p((\pi^p))$.

*Step 3: comparison.* If $s = r - 1$, equality holds in Abhyankar's inequality, and by Theorem 4.3.2 the residue field $\kappa$ is finitely generated over $k$. Then $\operatorname{pdeg}\kappa = \operatorname{trdeg}_k\kappa = s$ by Proposition 3.2.5, and $[\hat L : \hat L^p] = p^{1 + s} = p^r$; by Theorem 16.4.2(ii), $L$ is thick. If $s < r - 1$, then $[\hat L : \hat L^p] = p^{1 + \operatorname{pdeg}\kappa} \le p^{1 + s} < p^r$, and $L$ is not thick. $\square$

The divisorial valuations are the discrete ones with $s = r - 1$, so they are thick. A discrete valuation with $s < r - 1$ has positive corank: the completion is too small to hold the $p$-basis of $L$. Corollary 17.2.4 extends the first half of the proposition to all valuations of corank $0$, discrete or not.

**Example 16.4.4 (a valuation that is not thick).** Let $f \in x\mathbb F_p[[x]]$ be transcendental over $k(x)$; such $f$ exist by Remark 14.1.7. Let $L = k(x, y)$ with the arc valuation $\lvert g\rvert = e^{-\operatorname{ord}_xg(x, f(x))}$, so that $L$ embeds isometrically into $k((x))$ by $y \mapsto f$. Then $\hat L = k((x))$, $[\hat L : \hat L^p] = p < p^2$, and $L$ is not thick. The derivation $\partial_y$ dual to the $p$-basis $x, y$ is unbounded.

Node: SG0V10160C · Lean: `Singularity.Monomialization.not_isThickValuation_of_coeff_natCast`

Lean: for every $L$ in the big field that contains $x = t$ and a nonzero series $y$ with coefficients in $\mathbb F_p$, $L$ is not thick for any finite set containing $x$ and $y$, `Singularity.Monomialization.not_isThickValuation_of_coeff_natCast`. If $L \subseteq k((x))$, then $\hat L = k((x))$, `Singularity.Monomialization.forall_exists_absVal_sub_lt_iff`, and $[\hat L : \hat L^p] = p$ for the $p$-basis $x, y$, `Singularity.Monomialization.finrank_completion_eq_of_coeff_natCast`. The derivation $\partial_y$ is unbounded, `Singularity.Monomialization.not_bounded_derivation_of_map_eq_one`.

The map $g \mapsto g(x, f)$ is injective on $k[x, y]$ because $f$ is transcendental over $k(x)$, so it defines an isometric embedding of $L$ into $k((x))$. The image contains $k(x)$, which is dense in $k((x))$, so $\hat L = k((x))$. Since $k$ is perfect, $k((x))^p = k((x^p))$ and $[k((x)) : k((x^p))] = p$. The pair $x, y$ is a separating transcendence basis of $L/k$, hence a $p$-basis (Proposition 3.2.5), and $[L : L^p] = p^2$. By Theorem 16.4.2(ii), $L$ is not thick. The failure is visible directly. Let $f_N \in \mathbb F_p[x]$ be the truncation of $f$ in degrees at most $N$ and $a_N = y - f_N$. Then $\lvert a_N\rvert = \lvert f - f_N\rvert \le e^{-N-1}$. The $p$-expansion of $a_N$ contains the term $y$, of absolute value $\lvert f\rvert$, which does not depend on $N$; so no constant $C$ satisfies the inequality of Definition 16.4.1. And $\partial_y(a_N) = 1$ while $a_N \to 0$, so $\partial_y$ is unbounded. In the language of Theorem 16.4.2(iii), the relation $y - f = 0$ in $\hat L$ is a linear relation between $1$ and $y$ over $\hat L^p$ (take the $p$-expansion of $f$ in $k((x))$ over $k((x^p))$). Example 14.4.7 is an arc valuation of this kind, and Section 17.2 sends it to the branch of the dichotomy where some derivation is unbounded.

The next result is not needed on the main line of the argument; Remark 16.6.6 uses it.

**Proposition 16.4.5 (Gauss extensions).** Let $L$ be a valued function field over $k$ whose valuation is thick, with thickness constant $C$ for a $p$-basis $x_1, \dots, x_r$. Let $\gamma > 0$, and let $L(z)$, with $z$ transcendental over $L$, carry the Gauss absolute value

$$\Big\lvert\sum_ng_nz^n\Big\rvert = \max_n\lvert g_n\rvert\gamma^n \qquad (g_n \in L),$$

extended to $L(z)$ by multiplicativity. Then $x_1, \dots, x_r, z$ is a $p$-basis of $L(z)$, and $C$ is a thickness constant for it. In particular the valuation of $L(z)$ is thick.

Node: SG0V10160D · Lean: `Singularity.Monomialization.isThicknessConstant_gaussPBasis`

Lean: the thickness constant is `Singularity.Monomialization.isThicknessConstant_gaussPBasis`, the $p$-basis is `Singularity.Monomialization.isPBasis_gaussPBasis`, and thickness of $L(z)$ is `Singularity.Monomialization.IsThickValuation.adjoinOne_of_isGaussTuple`, for a Gauss element $z$ in the big field.

*Proof.* The Gauss absolute value is multiplicative on $L[z]$ (Theorem 5.3.3(a)), so it extends to $L(z)$, and $L(z)$ is a valued function field of transcendence degree $r + 1$. The elements $x_1, \dots, x_r, z$ form a separating transcendence basis of $L(z)/k$, hence a $p$-basis (Proposition 3.2.5). Let $c_{\alpha, i} \in L(z)$ for $\alpha \in \{0, \dots, p - 1\}^r$ and $0 \le i < p$, and put $F = \sum_{\alpha, i}c_{\alpha, i}^px^\alpha z^i$. Choose $h \in L[z]$, $h \ne 0$, with $hc_{\alpha, i} \in L[z]$ for all $(\alpha, i)$. Replacing $c_{\alpha, i}$ by $hc_{\alpha, i}$ multiplies $F$ and every term by $h^p$, and both sides of the desired inequality by $\lvert h\rvert^p$; so we may assume $c_{\alpha, i} = \sum_nc_{\alpha, i, n}z^n \in L[z]$. Then $c_{\alpha, i}^p = \sum_nc_{\alpha, i, n}^pz^{pn}$ and

$$F = \sum_{n \ge 0}\ \sum_{0 \le i < p}\Big(\sum_\alpha c_{\alpha, i, n}^px^\alpha\Big)z^{pn + i}.$$

Every exponent $N \ge 0$ is $pn + i$ for exactly one pair $(n, i)$, so this is the expansion of $F$ in powers of $z$. By the definition of the Gauss absolute value and thickness of $L$,

$$\lvert F\rvert = \max_{n, i}\Big\lvert\sum_\alpha c_{\alpha, i, n}^px^\alpha\Big\rvert\gamma^{pn + i} \ge C\max_{n, i, \alpha}\lvert c_{\alpha, i, n}\rvert^p\lvert x^\alpha\rvert\gamma^{pn + i} = C\max_{\alpha, i}\lvert c_{\alpha, i}\rvert^p\lvert x^\alpha\rvert\gamma^i,$$

where the last equality is $\lvert c_{\alpha, i}\rvert^p = \max_n\lvert c_{\alpha, i, n}\rvert^p\gamma^{pn}$. The right side is $C\max_{\alpha, i}\lvert c_{\alpha, i}^px^\alpha z^i\rvert$. $\square$

The proof does not distinguish between $\gamma \in \lvert L^\times\rvert$, where the residue of a suitable multiple of $z$ is transcendental, and $\gamma$ of infinite order modulo $\lvert L^\times\rvert$, where the value group grows. In both cases the Gauss formula separates the powers of $z$, and the constant is the constant of $L$. Starting from $k(x)$ with the $x$-adic absolute value and adjoining $z$ with $\gamma$ of infinite order modulo $\lvert x\rvert^{\mathbb Z}$ gives a thick valuation of rational rank $2$ on $k(x, z)$. A Gauss extension raises either the rational rank or the residue transcendence degree by one, so it does not change the corank; thick valuations of corank $0$ stay of corank $0$, where Corollary 17.2.4 already gives thickness. Thick valuations of positive corank exist: Example 17.2.6 is a field of corank $1$ with bounded derivations, hence thick by Proposition 17.1.7, and Proposition 16.4.5 produces more from it. Example 16.4.4 shows that the simplest fields of positive corank, the arc valuations, are not thick.

### The $p$-th power criterion

**Theorem 16.4.6 ($p$-th power criterion, thick case).** Let $l$ be a valued function field over the perfect field $k$ whose valuation is thick, let $x_1, \dots, x_r$ be a $p$-basis of $l$ with thickness constant $C_0$, and let $d_i = x_i\partial_i$, where $\partial_1, \dots, \partial_r$ are the derivations dual to the $p$-basis. Then for every $a \in l$,

$$\operatorname{dist}(a, l^p) \le C_0^{-1}\max_i\lvert d_i(a)\rvert \qquad\text{and}\qquad \max_i\lvert d_i(a)\rvert \le C_0^{-1}\operatorname{dist}(a, l^p),$$

where $\operatorname{dist}(a, l^p) = \inf_{b \in l}\lvert a - b^p\rvert$. In particular this applies when $x_1, \dots, x_r$ are the coordinates of a monomial chart of $l$.

Node: SG0V10160E · Lean: `Singularity.Monomialization.PPowerCriterion`, `Singularity.Monomialization.pPowerCriterion`

Lean: in the big field; the last sentence, for the coordinates of every regular local chart, `Singularity.Monomialization.IsRegularLocalChart.isPBasis_coordIn` and `Singularity.Monomialization.IsRegularLocalChart.pPowerCriterion_coordIn`.

*Proof.* Let $a = \sum_\alpha c_\alpha^px^\alpha$ be the $p$-expansion. Then

$$d_i(a) = \sum_\alpha\alpha_ic_\alpha^px^\alpha = \sum_\alpha(\alpha_ic_\alpha)^px^\alpha,$$

because $\alpha_i \in \mathbb F_p$ satisfies $\alpha_i^p = \alpha_i$. This is the $p$-expansion of $d_i(a)$, and thickness gives $\lvert d_i(a)\rvert \ge C_0\max\{\lvert c_\alpha^px^\alpha\rvert : \alpha_i \ne 0\}$. Every $\alpha \ne 0$ has some $\alpha_i \ne 0$, so

$$\operatorname{dist}(a, l^p) \le \lvert a - c_0^p\rvert = \Big\lvert\sum_{\alpha \ne 0}c_\alpha^px^\alpha\Big\rvert \le \max_{\alpha \ne 0}\lvert c_\alpha^px^\alpha\rvert \le C_0^{-1}\max_i\lvert d_i(a)\rvert.$$

For the second inequality let $b \in l$. Then $d_i(a) = d_i(a - b^p)$, and the bound of Theorem 16.4.2 gives $\lvert d_i(a)\rvert \le C_0^{-1}\lvert a - b^p\rvert$. Take the infimum over $b$. For the last sentence, the coordinates $x, y, W$ of a monomial chart $C = (R; x; y; W)$ of $l$ form a separating transcendence basis of $l/k$, hence a $p$-basis (Lemma 13.3.6 and Proposition 3.2.5). $\square$

For a monomial chart the derivations $d_i$ of the theorem are logarithmic in every coordinate. Lemma 13.3.6 uses $x_i\partial/\partial x_i$ for the monomial coordinates and $\partial/\partial y_j$, $\partial/\partial W_j$ for the others. Since all coordinates have absolute value at most $1$, the logarithmic derivations are bounded by the plain ones, and the first inequality holds for the derivations of Lemma 13.3.6 with the same constant. The constant in the criterion is explicit once a thickness constant is known. What is not known is a thickness constant in terms of the chart: Theorem 16.4.2 produces $C_0$ from the equivalence of norms, which gives no bound. The exchange of Section 16.6 needs such a bound (the second claim after Statement 16.6.4). Combined with Proposition 15.3.7(2), the criterion says that in case W-in, some logarithmic derivative of the approximant is large: $\max_i\lvert d_i(a)\rvert \ge C_0\,\delta^q$ when $l(a)$ is thick with constant $C_0$.

Both hypotheses of the theorem are needed in the form stated. The next example shows that over an imperfect ground field the criterion fails for $k$-derivations. Example 16.4.8 shows that the second inequality fails without thickness.

**Example 16.4.7 (a perfect ground field is needed).** Let $k_0 = \mathbb F_p(\lambda)$ with $\lambda$ transcendental, let $l = k_0(x)$ with the $x$-adic absolute value, trivial on $k_0$, and let $a = \lambda$. Every $k_0$-derivation of $l$ kills $a$, but $\operatorname{dist}(a, l^p) = 1$.

Node: SG0V10160F · Lean: `Singularity.Monomialization.pPowerDistance_algebraMap_eq_one`

Lean: for any $\lambda$ in the ground field that is not a $p$-th power there, with $l = k(t)$ in the big field, from `Singularity.Monomialization.pPowerDistance_eq_one`.

Let $b \in l$. If $\lvert b\rvert \le 1$, the residue of $\lambda - b^p$ in the residue field $k_0$ is $\lambda - \bar b^p$, which is nonzero because $\lambda \notin k_0^p = \mathbb F_p(\lambda^p)$; so $\lvert\lambda - b^p\rvert = 1$. If $\lvert b\rvert > 1$, then $\lvert\lambda - b^p\rvert = \lvert b\rvert^p > 1$. So $\operatorname{dist}(\lambda, l^p) = 1$, while $D(\lambda) = 0$ for every $k_0$-derivation $D$. The field $l$ has the absolute $p$-basis $\lambda, x$ over $\mathbb F_p$, and the derivation $\partial/\partial\lambda$, which is not $k_0$-linear, sees $a$: $\partial a/\partial\lambda = 1$. So over an F-finite field that is not perfect, the criterion has to be stated with absolute derivations. Section 17.6 does this, and Exercise 16.8.18 asks for the corresponding inequality on this field.

**Example 16.4.8 (one-sidedness without thickness).** Let $h \in x\mathbb F_p[[x]]$ be transcendental over $k(x)$ (Remark 14.1.7), put $f = x + xh$, and let $l = k(x, y)$ with the arc valuation $y \mapsto f$, as in Example 16.4.4. Let $f_N$ be the truncation of $f$ in degrees at most $N$ and $a_N = y - f_N$. Then, for the $p$-basis $x, y$, $\lvert d_y(a_N)\rvert = \lvert x\rvert$ for every $N$, while $\operatorname{dist}(a_N, l^p) \le \lvert a_N\rvert \le \lvert x\rvert^{N+1}$. So no inequality $\max_i\lvert d_i(a)\rvert \le C'\operatorname{dist}(a, l^p)$ holds on $l$.

Node: SG0V10160G · Lean: `Singularity.Monomialization.not_forall_le_pPowerDistance_of_coeff_natCast`

Lean: the conclusion, for every $L$ in the big field that contains $x = t$ and a nonzero series $y$ with coefficients in $\mathbb F_p$, with the elements $a_N$ in the proof.

The series $f$ is transcendental over $k(x)$ because $h = f/x - 1$ is, and $\lvert f\rvert = \lvert x\rvert$ since $\lvert xh\rvert \le \lvert x\rvert^2$. The derivation $d_y = y\,\partial_y$ gives $d_y(a_N) = y$, of absolute value $\lvert f\rvert = \lvert x\rvert$. And $\lvert a_N\rvert = \lvert f - f_N\rvert \le \lvert x\rvert^{N + 1}$. By Theorem 16.4.6 the reverse inequality does hold on thick fields, so the one-sidedness is a phenomenon of valuations that are not thick. The first inequality of Theorem 16.4.6, which is the one the exchange needs, survives on this field, as we show after the next question.

**Question 16.4.9 (the criterion without thickness).** Let $l$ be a valued function field over the perfect field $k$ and $x_1, \dots, x_r$ the coordinates of a monomial chart of $l$, with the derivations $d_i = x_i\partial_i$. Is there a constant $C$ with $\operatorname{dist}(a, l^p) \le C\max_i\lvert d_i(a)\rvert$ for all $a \in l$?

Node: SG0V10160H · Lean: none

A positive answer, with $C$ explicit in terms of the chart, would remove the thickness hypothesis from the exchange of Section 16.6 (the second claim after Statement 16.6.4). The answer is yes for the field of Examples 16.4.4 and 16.4.8, with $C = 1$, and the proof shows what replaces thickness there.

*The arc field.* Let $l = k(x, y)$ with the arc valuation $y \mapsto f$, where $f \in xk[[x]]$ is transcendental over $k(x)$, and identify $l$ with a subfield of $k((x))$. We claim

$$\operatorname{dist}(a, l^p) \le \max\big(\lvert d_x(a)\rvert, \lvert d_y(a)\rvert\big) \qquad (a \in l).$$

Let $D = d/dx$ on $k((x))$. Its restriction to $l$ is the derivation $\partial_x + f'\partial_y \colon l \to k((x))$, because both are derivations from $l$ to $k((x))$ that kill $l^p$ and agree on $x$ and $y$. For $z = \sum_nz_nx^n \in k((x))$ we have $xDz = \sum_nnz_nx^n$, and the coefficient $nz_n$ vanishes exactly when $p \mid n$ or $z_n = 0$. Since $k((x))^p = k((x^p))$, it follows that $\operatorname{dist}(z, k((x))^p) = \lvert\sum_{p \nmid n}z_nx^n\rvert = \lvert xDz\rvert$. Next, $l^p$ is dense in $k((x))^p$, because $l$ is dense in $k((x))$ and $\lvert b^p - c^p\rvert = \lvert b - c\rvert^p$; so $\operatorname{dist}(a, l^p) = \operatorname{dist}(a, k((x))^p)$. Hence, using $y = f$ in $k((x))$,

$$\operatorname{dist}(a, l^p) = \lvert xDa\rvert = \Big\lvert d_x(a) + \frac{xf'}{f}\,d_y(a)\Big\rvert \le \max\big(\lvert d_x(a)\rvert, \lvert d_y(a)\rvert\big),$$

since $\lvert xf'\rvert \le \lvert f\rvert$: the series $xf' = \sum_nnf_nx^n$ has order at least the order of $f$. This proves the claim. The proof uses that $\hat l$ is a field of $p$-degree $1$ with a single bounded logarithmic derivation $xD$ that computes the distance to $p$-th powers exactly. On a general field the completion has $p$-degree between $1$ and $r$, and no such description is known.

*Worked example.* We compute the criterion on the Gauss valuation. Let $L = k(x, y)$, where $k(x)$ carries the $x$-adic absolute value with $\lvert x\rvert = e^{-1}$, and $y$ is adjoined with the Gauss absolute value for $\gamma = 1$. The value group is $\lvert x\rvert^{\mathbb Z}$ and the residue field is $\kappa = k(\bar y)$, of transcendence degree $1$; so the valuation is discrete with $s = 1 = r - 1$, and Proposition 16.4.3 says that $L$ is thick. We compute the thickness constant. By Cohen's theorem $\hat L \cong \kappa((x))$, and Step 2 of the proof of Proposition 16.4.3 gives $[\hat L : \hat L^p] = p \cdot p = p^2 = [L : L^p]$. For the constant, $C = 1$ is a thickness constant for the $p$-basis $x$ of $k(x)$ (the paragraph after Definition 16.4.1), so by Proposition 16.4.5 it is one for the $p$-basis $x, y$ of $L$. We check this by hand. In $a = \sum_{i, j < p}c_{ij}^px^iy^j$, group the terms by $i$. Terms with different $i$ have additive values in different classes modulo $p$, because $v(c_{ij}^py^j) = p\,v(c_{ij}) \in p\mathbb Z$. For fixed $i$, after dividing by $x^{pm}$, where $\lvert x^m\rvert = \max_j\lvert c_{ij}\rvert$, the reduction of $\sum_jc_{ij}^py^j$ is $\sum_j\bar c_{ij}^p\bar y^j$ with some $\bar c_{ij} \ne 0$, and it is nonzero because $1, \bar y, \dots, \bar y^{p-1}$ are linearly independent over $\kappa^p = k(\bar y^p)$. So $\lvert a\rvert = \max_{i, j}\lvert c_{ij}^px^iy^j\rvert$ exactly. Theorem 16.4.6 with $C_0 = 1$ gives both inequalities with constant $1$, so

$$\operatorname{dist}(a, L^p) = \max\big(\lvert x\,\partial_xa\rvert, \lvert y\,\partial_ya\rvert\big) \qquad (a \in L).$$

For $a = y + x$ the right side is $\max(\lvert x\rvert, \lvert y\rvert) = 1$. Directly: for $b \in L$ with $\lvert b\rvert \le 1$ the residue of $a - b^p$ is $\bar y - \bar b^p \ne 0$, since $\bar y \notin \kappa^p$, and for $\lvert b\rvert > 1$ we get $\lvert a - b^p\rvert = \lvert b\rvert^p > 1$. So $\operatorname{dist}(a, L^p) = 1$, as the formula says. For $a = y^p + x^{p+1}$ the formula gives $\max(\lvert x^{p+1}\rvert, 0) = e^{-p-1}$, and indeed $a - b^p = x^{p+1} - (b - y)^p$ for every $b \in L$. The absolute value of $(b - y)^p$ lies in $\lvert x\rvert^{p\mathbb Z}$ or is $0$, so it differs from $\lvert x\rvert^{p+1}$, and $\lvert a - b^p\rvert \ge \lvert x\rvert^{p+1}$, with equality at $b = y$.

The section has reached what the exchange needs from it. In case W-in, the approximant $a$ is at distance at least $\delta^q$ from $(l(a))^p$. If $l(a)$ is thick, some logarithmic derivative $d_i(a)$ has absolute value at least $C_0\delta^q$, and this picks the exchange direction of Definition 16.6.2. If $l(a)$ is not thick, a positive answer to Question 16.4.9 would do the same.
