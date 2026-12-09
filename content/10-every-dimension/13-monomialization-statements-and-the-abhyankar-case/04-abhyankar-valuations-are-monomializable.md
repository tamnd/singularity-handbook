---
title: Abhyankar valuations are monomializable
nodes: [SG0V10130R, SG0V10130S, SG0V10130T, SG0V10130V, SG0V10130W]
sources: [Kuh10, KK05, EP, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Abhyankar valuations are monomializable

When the corank is $0$, the values and residues of $K$ account for its whole transcendence degree. Such a field is, up to henselization, a field of Laurent polynomials in $r$ monomial variables over a trivially valued field, and both pieces are already handled: trivially valued fields by Proposition 13.1.9, and adjunction of a monomial variable by the Gauss extensions of Proposition 13.2.4. The one gap is the passage from this model field back to $K$, and Section 13.3 reduces it to a statement about henselizations. That statement is a theorem of Kuhlmann, which we cite: over such a model field no defect can occur. The result is local monomialization for every function field of corank $0$, in every transcendence degree. It is the first unconditional case of Statement M in this book, and the base case of the induction of Chapter 14.

### Abhyankar valuations

**Definition 13.4.1 (Abhyankar valuation).** A function field $K$ in $\Omega$ is *Abhyankar*, and its absolute value is an *Abhyankar valuation*, if $\operatorname{cork}(K) = 0$, that is, if equality holds in Abhyankar's inequality:
$$\operatorname{rr}(K) + s(K) = \operatorname{trdeg}_kK.$$

Node: SG0V10130R · Lean: `Singularity.Monomialization.IsAbhyankarIn`

This is Definition 4.3.1 for the absolute value of a function field in $\Omega$. By Theorem 4.3.2, the value group of an Abhyankar valuation is free of rank $r = \operatorname{rr}(K)$, and its residue field is finitely generated over $k$. Since $|\cdot|$ is not trivial on a function field in $\Omega$, $r \ge 1$. Corank $0$ is invariant under finite extensions inside $\Omega$, because the rational rank and the residue transcendence degree do not change under algebraic extensions (Exercise 13.7.1).

*Examples.* (1) E4, Example 13.1.13(i): $\operatorname{rr} = 2$, $s = 0$, $\operatorname{trdeg} = 2$. (2) Every divisorial valuation of a function field of transcendence degree $n$: $\operatorname{rr} = 1$ and $s = n - 1$, as after Definition 4.3.1. (3) The absolute value of Example 13.1.13(ii) on $k(x, y)$, with $|x| = e^{-1}$, $|y| = e^{-2}$ and $y/x^2$ of transcendental residue: $\operatorname{rr} = 1$ and $s = 1$. (4) In every transcendence degree $n$ and for every $1 \le r \le n$, the field $k(x_1, \dots, x_r, w_1, \dots, w_{n - r})$ with the monomial absolute value for weights $\lambda_1, \dots, \lambda_r$ that are linearly independent over $\mathbb Q$, the $w_l$ having residues algebraically independent over $k$.

*Non-examples.* (1) The arc of Example 13.1.13(iii) has $\operatorname{rr} = 1$ and $s = 0$ on a field of transcendence degree $2$; its corank is $1$. (2) The field E3' of Example 4.4.6, $K = k(x, y)$ with $y \mapsto \sum_ix^{p \cdot i!}$, also has corank $1$; it is the corank that makes room for its defect extension $K^h(y^{1/p})/K^h$. (3) The base of E3 in Example 2.6.3, the perfect hull of $k(x)$, has value group $\mathbb Z[1/p]$, which is not finitely generated; the field is not finitely generated over $k$, so it is not a function field at all. The function field of transcendence degree $2$ that realizes the value group $\mathbb Z[1/p]$ in Example 16.1.2 has residue field $k$ and rational rank $1$, so its corank is $1$.

### The normal form

An Abhyankar valuation has enough elements with independent values and residues to fill a transcendence basis. Choosing them carefully gives a subfield of $K^h$ on which the absolute value is computed termwise.

**Proposition 13.4.2 (normal form of corank $0$).** Let $K$ be a function field in $\Omega$ of corank $0$, with $r = \operatorname{rr}(K)$ and $s = s(K)$. There are $x_1, \dots, x_r \in K$, $W_1, \dots, W_s \in K$ and $\theta \in K^h$ with the following properties.

(a) The values $|x_1|, \dots, |x_r|$ form a basis of the free abelian group $|K^\times|$, and $|W_l| = 1$ for all $l$.

(b) $|\theta| \le 1$, the absolute value is trivial on $\kappa_0 = k(W, \theta)$, and the residue map is an isomorphism $\kappa_0 \to \kappa_K$.

(c) The elements $x_1, \dots, x_r$ are algebraically independent over $\kappa_0$, and
$$\Bigl|\sum_ac_ax^a\Bigr| = \max_a|x^a| \qquad\text{for all finitely many nonzero } c_a \in \kappa_0,\ a \in \mathbb N^r.$$

(d) The field $K_0 = \kappa_0(x_1, \dots, x_r)$ lies in $K^h$, and $K^h/K_0$ is algebraic and immediate.

Node: SG0V10130S · Lean: `Singularity.Monomialization.exists_isNormalForm`

Lean: parts (a) and (b) are `Singularity.Monomialization.exists_isNormalForm`, for the normal form `Singularity.Monomialization.IsNormalForm` with $\kappa_0 = k(W, \theta)$ as in the book, from `Singularity.Monomialization.exists_basis_valueGroup` and `Singularity.Monomialization.exists_trivial_residueField_eq`. Part (c) is `Singularity.Monomialization.isGaussTuple_of_linearIndependent` with `Singularity.Monomialization.algebraicIndependent_of_linearIndependent_order`, and (d) is `Singularity.Monomialization.IsNormalForm.gaussTower_le_henselizationIn`, `Singularity.Monomialization.IsNormalForm.valueGroup_gaussTower`, `Singularity.Monomialization.IsNormalForm.residueField_gaussTower` and `Singularity.Monomialization.IsNormalForm.isAlgebraic_of_le`, with `Singularity.Monomialization.valueGroup_henselizationIn` and `Singularity.Monomialization.residueField_henselizationIn`.

*Proof.* Here $k$ is perfect. By Theorem 4.3.2 the group $|K^\times|$ is free of rank $r$ and $\kappa_K$ is finitely generated over $k$; since $k$ is perfect, $\kappa_K$ has a separating transcendence basis over $k$ [Mat, Theorem 26.2], of $s$ elements. This is where the perfectness of $k$ is used, and Exercise 13.7.12 shows what goes wrong without it.

*Step 1: the choices of $x$ and $W$.* Choose $x_1, \dots, x_r \in K^\times$ whose values form a basis of $|K^\times|$, and $W_1, \dots, W_s \in K$ with $|W_l| \le 1$ whose residues $\bar W_1, \dots, \bar W_s$ form a separating transcendence basis of $\kappa_K/k$. Then $\bar W_l \ne 0$, so $|W_l| = 1$. This proves (a).

*Step 2: the absolute value is trivial on $k(W)$.* Let $P \in k[W]$ be nonzero. Its coefficients have absolute value $1$, so $|P(W)| \le 1$, and its residue is $P(\bar W)$, which is nonzero because $\bar W$ is algebraically independent over $k$. So $|P(W)| = 1$, and the absolute value is trivial on $k(W)$. In particular $W$ is algebraically independent over $k$, and the residue map identifies $k(W)$ with $k(\bar W)$.

*Step 3: the element $\theta$.* The extension $\kappa_K/k(\bar W)$ is algebraic, finitely generated and separable, hence finite separable, and it has a primitive element $\bar\vartheta$. Let $\bar g \in k(\bar W)[X]$ be its minimal polynomial, and $g \in k(W)[X]$ the monic polynomial that corresponds to $\bar g$ under $k(W) \cong k(\bar W)$. Its coefficients have absolute value at most $1$, and its reduction is $\bar g$. The field $K^h$ is henselian with residue field $\kappa_K$, since $K^h/K$ is immediate (Definition 4.5.1), and $\bar\vartheta$ is a simple root of $\bar g$ in $\kappa_K$ because $\bar g$ is separable. By Hensel's lemma (Definition 4.5.1) there is $\theta \in K^h$ with $|\theta| \le 1$, $g(\theta) = 0$ and residue $\bar\vartheta$. Since $\bar g$ is irreducible, so is $g$, and $\kappa_0 = k(W)[\theta] \cong k(W)[X]/(g)$. A nonzero element of $\kappa_0$ is $h(\theta)$ with $h \in k(W)[X]$ of degree less than $\deg g$; its residue is $\bar h(\bar\vartheta)$, which is nonzero because $\bar g$ is the minimal polynomial of $\bar\vartheta$. So $|h(\theta)| = 1$, the absolute value is trivial on $\kappa_0$, and the residue map is a field homomorphism $\kappa_0 \to \kappa_K$. Its image contains $k(\bar W)$ and $\bar\vartheta$, so it is all of $\kappa_K$. This proves (b).

*Step 4: the Gauss formula.* Let $c_a \in \kappa_0$ be nonzero for finitely many $a \in \mathbb N^r$. Then $|c_a| = 1$, and the values $|x^a| = \prod_i|x_i|^{a_i}$ are pairwise distinct, because the $|x_i|$ are multiplicatively independent. In an ultrametric sum whose terms have pairwise distinct absolute values, the largest term determines the absolute value. So $|\sum_ac_ax^a| = \max_a|x^a|$, which is positive; in particular $\sum_ac_ax^a \ne 0$, and $x$ is algebraically independent over $\kappa_0$. This proves (c).

*Step 5: immediacy.* The field $K_0 = \kappa_0(x)$ is generated by elements of $K^h$, so $K_0 \subseteq K^h$. Its value group contains $|x_1|, \dots, |x_r|$, which generate $|K^\times| = |K^{h\times}|$, so $|K_0^\times| = |K^{h\times}|$. Its residue field contains the residues of $\kappa_0$, which form all of $\kappa_K = \kappa_{K^h}$. So $K^h/K_0$ is immediate. By (c) and Step 2, $\operatorname{trdeg}_kK_0 = \operatorname{trdeg}_k\kappa_0 + r = s + r = \operatorname{trdeg}_kK = \operatorname{trdeg}_kK^h$, so $K^h$ is algebraic over $K_0$. This proves (d). $\square$

So $K_0$ is a field whose absolute value is visible on its generators: trivial on $\kappa_0$, and given by the Gauss formula on polynomials in $x$ over $\kappa_0$. For a quotient of two polynomials the formula applies to numerator and denominator, so every element of $K_0^\times$ has absolute value $|x^a|$ for some $a \in \mathbb Z^r$, and its residue, after division by the corresponding monomial, is a quotient of leading coefficients. The element $\theta$ is needed only when the residue field $\kappa_K$ is not purely transcendental over $k$; it may fail to lie in $K$, and then $K_0$ is not a subfield of $K$ (see the example at the end of this section).

### Kuhlmann's stability theorem

The extension $K^h/K_0$ in Proposition 13.4.2 is immediate and algebraic. It would be trivial if $K_0^h$ had no proper immediate algebraic extensions. A henselian field with this property is called *algebraically maximal*, and a defectless henselian field is algebraically maximal, since an immediate extension of degree $n$ has defect $n$ (Definition 4.4.2). Whether $K_0^h$ is defectless is a delicate question, and we cite its answer.

**Theorem 13.4.3 (Kuhlmann's generalized stability theorem [Kuh10, Theorem 1.1]).** Let $F$ be a defectless valued field and $K/F$ a finitely generated extension with an absolute value extending that of $F$, without transcendence defect:
$$\operatorname{trdeg}_FK = \dim_{\mathbb Q}\bigl((|K^\times|/|F^\times|) \otimes \mathbb Q\bigr) + \operatorname{trdeg}_{\kappa_F}\kappa_K.$$
Then $K$ is defectless. In particular, let $\kappa_0 \subseteq \Omega$ be a trivially valued subfield and $K_0 = \kappa_0(x_1, \dots, x_r) \subseteq \Omega$ with $x_1, \dots, x_r$ algebraically independent over $\kappa_0$ and $|x_1|, \dots, |x_r|$ multiplicatively independent. Then $K_0^h$ is defectless: every finite extension $L/K_0^h$ satisfies $[L : K_0^h] = e(L/K_0^h)f(L/K_0^h)$.

Node: SG0V10130T · Lean: `Singularity.Monomialization.GeneralizedStability`

Lean: the statement only, for subfields of $\Omega$, as the cited input `Singularity.Monomialization.GeneralizedStability`, which is not proved. The special case is `Singularity.Monomialization.isDefectlessIn_gaussTower`, from that input, with `Singularity.Monomialization.isDefectlessIn_of_trivial`. Lean proves the case of Theorem 13.4.3 that Corollary 13.4.4 uses, `Singularity.Monomialization.mem_henselizationIn_gaussTower`, so no theorem of the main line takes Theorem 13.4.3 as a hypothesis.

Here defectless is meant in the sense of Definition 4.4.2: a valued field is defectless when its henselization is. The special case follows from the general one. A trivially valued field $F$ is henselian, since every algebraic extension carries only the trivial extension of the absolute value, and it is defectless, since a finite extension $L/F$ has $e = 1$ and $f = [L : F]$. The field $K_0$ over $F = \kappa_0$ has value group generated by the $|x_i|$ and residue field the residue field of $\kappa_0$, by the Gauss formula as in Proposition 13.4.2(c); so $\operatorname{trdeg}_{\kappa_0}K_0 = r$ equals the rational rank of $|K_0^\times|/|\kappa_0^\times|$, and there is no transcendence defect.

To see what the theorem excludes, recall what a defect looks like. If $L/K_0^h$ is an immediate extension and $a \in L \setminus K_0^h$, then $a$ has no best approximation in $K_0^h$. Indeed, for any $c \in K_0^h$ the value of $a - c$ is the value of some $d \in K_0^h$, and the residue of $(a - c)/d$ is the residue of some $e \in K_0^h$; then $|a - c - de| < |a - c|$, and $c + de$ is a strictly better approximation. By Corollary 4.4.8 such an $L$ is not defectless unless $L = K_0^h$. So the theorem says that [the process of improving approximations by subtracting leading terms, which for $K_0$ means subtracting monomials $cx^a$ with $c \in \kappa_0$, always converges to an element of $K_0^h$ when applied to an element algebraic over $K_0$]{.unproved latex-cmd="hbwarn"}. In E3', where the corank is $1$, this fails: the approximations $\sum_{i \le N}x^{i!}$ of $y^{1/p}$ improve forever without reaching a limit in $K^h$.

Kuhlmann's proof does not analyse approximations one element at a time. It works with transcendence bases of the kind in Proposition 13.4.2, elements with independent values together with elements with independent residues, which exist exactly because there is no transcendence defect. Changing such a basis by a process that Kuhlmann calls elimination of ramification, it shows that [every finite extension of the henselization is generated by elements whose values or residues are new, so that its degree is accounted for by $e$ and $f$]{.unproved latex-cmd="hbwarn"}; Ostrowski's lemma (Theorem 4.4.4) then gives $d = 1$. The theorem also explains why the base field of the defect examples of Section 16.1 has transcendence degree $2$: a function field in $\Omega$ of transcendence degree $1$ has rational rank $1$ and corank $0$, so [it is defectless, and no defect of the kind in E3 can live over it]{.unproved latex-cmd="hbwarn"}.

**Corollary 13.4.4 (henselization of the normal form).** In Proposition 13.4.2, $K^h = K_0^h$.

Node: SG0V10130V · Lean: `Singularity.Monomialization.IsNormalForm.henselizationIn_gaussTower_eq`

Lean: through the case of Theorem 13.4.3 that the proof uses, `Singularity.Monomialization.mem_henselizationIn_gaussTower`, which Lean proves, for every normal form `Singularity.Monomialization.IsNormalForm` of $K$, `Singularity.Monomialization.IsNormalForm.henselizationIn_gaussTower_eq`.

*Proof.* Since $K_0 \subseteq K^h$ and $K^h$ is henselian, $K_0^h \subseteq K^h$ by (H2) of Proposition 13.3.2. The value groups satisfy $|K_0^\times| \subseteq |K_0^{h\times}| \subseteq |K^{h\times}| = |K_0^\times|$, and likewise the residue fields, by Proposition 13.4.2(d); so $K^h/K_0^h$ is immediate, and it is algebraic. Let $a \in K^h$ and $L = K_0^h(a)$, a finite extension of $K_0^h$ inside $K^h$. It is immediate, so $e(L/K_0^h) = f(L/K_0^h) = 1$, and by Theorem 13.4.3, $[L : K_0^h] = ef = 1$. So $a \in K_0^h$, and $K^h = K_0^h$. $\square$

### Local monomialization

**Theorem 13.4.5 (Abhyankar valuations have LM).** Every function field in $\Omega$ of corank $0$ has LM. In particular, for every $n \ge 1$, every function field in $\Omega$ of transcendence degree $n$ with $\operatorname{rr}(K) + s(K) = n$ has LM.

Node: SG0V10130W · Lean: `Singularity.Monomialization.lm_of_corank_eq_zero`

Lean: for $\Omega$ algebraically closed, with no further hypothesis, since lean proves the case of Theorem 13.4.3 that Corollary 13.4.4 uses, `Singularity.Monomialization.mem_henselizationIn_gaussTower`. Theorem 13.3.7 is `Singularity.Monomialization.henselizationInvariance`, and Steps 1 to 3 of the proof are `Singularity.Monomialization.hasLM_gaussTower`.

*Proof.* Let $K$ have corank $0$, and let $x$, $W$, $\theta$, $\kappa_0$ and $K_0$ be as in Proposition 13.4.2, with $r = \operatorname{rr}(K) \ge 1$.

*Step 1: the residue part.* The field $\kappa_0 = k(W, \theta)$ is a subfield of $\Omega$, finitely generated over $k$, with the trivial absolute value. It has a separating transcendence basis over $k$, for instance $W$, since $\theta$ is separable over $k(W)$. By Proposition 13.1.9, $\kappa_0$ has LM.

*Step 2: the monomial variables are Gauss elements.* Put $F_i = \kappa_0(x_1, \dots, x_i)$ for $0 \le i \le r$. By Proposition 13.4.2(c), applied to numerators and denominators, every element of $F_i^\times$ has absolute value in the group generated by $|x_1|, \dots, |x_i|$. Let $G_0, \dots, G_m \in F_i$, not all zero. For $j \ne j'$ with $G_j, G_{j'} \ne 0$ we have $|G_jx_{i + 1}^j| \ne |G_{j'}x_{i + 1}^{j'}|$, since otherwise $|x_{i + 1}|^{j - j'}$ would lie in the group generated by $|x_1|, \dots, |x_i|$, against the independence of $|x_1|, \dots, |x_{i + 1}|$. So the nonzero terms of $\sum_jG_jx_{i + 1}^j$ have pairwise distinct absolute values, and
$$\Bigl|\sum_jG_jx_{i + 1}^j\Bigr| = \max_j|G_j||x_{i + 1}|^j.$$
This is the hypothesis of Proposition 13.2.4 for $F = F_i$ and $a = x_{i + 1}$.

*Step 3: induction.* The field $F_0 = \kappa_0$ has LM by Step 1. If $F_i$ has LM, then $F_{i + 1} = F_i(x_{i + 1})$ has LM by Step 2 and Proposition 13.2.4. After $r$ steps, $K_0 = F_r$ has LM. No separate step is needed for $\theta$, which lies in $\kappa_0$.

*Step 4: back to $K$.* The field $K_0$ is finitely generated over $k$, and its absolute value is not trivial since $r \ge 1$; so $K_0$ is a function field in $\Omega$. By Corollary 13.4.4, $K_0^h = K^h$, and Theorem 13.3.7 shows that $K$ has LM. $\square$

The proof uses the full chart toolkit: trivial valuations for the residue part, Gauss extensions for the monomial variables, and henselization invariance, which rests on étale ascent and descent, to come back to $K$. The theorem asserts monomial denominators over every affine model, a property that is needed in the induction of Chapter 14 and that is not part of the local uniformization theorem for Abhyankar valuations.

**Remark 13.4.6 (the theorem of Knaf and Kuhlmann).** Theorem 4.3.3 [KK05, Theorem 1.1] gives local uniformization for an Abhyankar valuation $v$ of a function field $K/k$ with $\kappa_v/k$ separable, over any ground field: [every finite subset of $\mathcal O_v$ lies in the local ring of a regular centre of $v$]{.unproved latex-cmd="hbwarn"}. Theorem 13.4.5 recovers the rank one case over perfect $k$. Indeed, let $v$ be an Abhyankar valuation of rank one and $|\cdot|_v$ a real absolute value with valuation ring $\mathcal O_v$. By Proposition 13.1.10(a), $(K, |\cdot|_v)$ embeds isometrically into $\Omega$ as a function field of corank $0$, which has LM by Theorem 13.4.5; by Proposition 13.1.10(b), $(K, |\cdot|_v)$ has LM; and Theorem 13.1.11, applied to a finitely generated $k$-subalgebra $A \subseteq \mathcal O_v$ with fraction field $K$ containing the given finite set, gives a regular local ring $R_C$ of a chart, the local ring at the centre of an affine model containing $A$. Conversely, Theorem 4.3.3 does not give LM. Its conclusion is a regular local ring that contains a given finite set, with no control of denominators: it does not say that the elements of a given affine model become monomials times elements of a smaller ring. The induction of Chapter 14 needs exactly that control, which is why Theorem 13.4.5 is proved from the stability theorem and the charts of Sections 13.2 and 13.3, not deduced from Theorem 4.3.3.

### A worked example

**Example 13.4.7 (a normal form with $\theta \notin K$).** Let $p \ne 2$ and $K = k(x, z)$, with the absolute value that is the order in $x$ on $k(z)(x)$, normalized by $|x| = e^{-1}$: for $g = \sum_ig_i(z)x^i$ with $g_i \in k(z)$, $|g| = e^{-\min\{i : g_i \ne 0\}}$. So $|z| = 1$ and $\bar z$ is transcendental over $k$. The invariants are $\operatorname{rr}(K) = 1$, $s(K) = 1$, $\operatorname{trdeg}_kK = 2$, so $K$ is Abhyankar, with $\kappa_K = k(\bar z)$.

(1) *A deliberate choice of $W$.* Proposition 13.4.2 allows any $W$ whose residue is a separating transcendence basis of $\kappa_K/k$. The choice $W = z$ gives $\theta = z$ and $K_0 = K$. To see the role of $\theta$, take instead $x_1 = x$ and $W = w := z^2 - x$. Then $\bar w = \bar z^2$ is a separating transcendence basis of $k(\bar z)/k$, and $\kappa_K = k(\bar w)(\bar z)$ with $\bar z$ a root of the separable polynomial $X^2 - \bar w$.

(2) *The Hensel lift.* Let $g = X^2 - w \in k(w)[X]$. By Hensel's lemma in $K^h$ there is $\theta \in K^h$ with $\theta^2 = w$ and residue $\bar z$. Explicitly,
$$\theta = z\Bigl(1 - \frac{x}{z^2}\Bigr)^{1/2} = z - \frac{x}{2z} - \frac{x^2}{8z^3} - \frac{x^3}{16z^5} - \cdots,$$
the binomial series, which converges because $|x/z^2| = e^{-1}$. The element $\theta$ does not lie in $K$: the polynomial $z^2 - x$ is irreducible and squarefree in $k[x, z]$, so it is not a square in $k(x, z)$.

(3) *The fields.* Here $\kappa_0 = k(w, \theta) = k(\theta)$, trivially valued, and $K_0 = k(\theta, x)$. The Gauss formula of Proposition 13.4.2(c) says that $|\sum_ic_ix^i| = e^{-\min\{i : c_i \ne 0\}}$ for $c_i \in k(\theta)$.

(4) *The henselizations.* By Corollary 13.4.4, $K^h = K_0^h$. Here this can be seen directly: $z^2 = \theta^2 + x$, so $z = \theta(1 + x/\theta^2)^{1/2}$ is the Hensel root of $X^2 - \theta^2 - x$ near $\theta$ over $k[\theta, x]$, since $|G(\theta)| = |x| = e^{-1} < 1 = |2\theta|^2$, and so $z \in K_0^h$. Hence $K \subseteq K_0^h$ and $K_0 \subseteq K^h$, and (H2) of Proposition 13.3.2 gives $K^h = K_0^h$.

(5) *The charts.* The proof of Theorem 13.4.5 produces charts of $K_0$ from the chart $(k(\theta);\,;\,; \theta)$ of $\kappa_0$ by Proposition 13.2.4, the simplest of them being $(k[\theta, x]_{(x)}; x;\,; \theta)$, and then transports LM to $K$ by Theorem 13.3.7, along the Hensel root $\theta$ over $K$ and the Hensel root $z$ over $K_0$. For this $K$ a chart can also be written down at once: $(k[x, z]_{(x)}; x;\,; z)$ satisfies (C1) to (C4), since $xk[x, z]_{(x)}$ is the maximal ideal, $|x| = e^{-1}$ generates $|K^\times|$, the residue field is $k(\bar z)$ with separating transcendence basis $\bar z$, and $1 + 0 + 1 = 2$. The detour through $K_0$ is what makes the argument work for every Abhyankar valuation, where no such chart is visible in advance.

Lean: the absolute value of the example, the order in $x$, is the first coordinate of the valuation of Example 13.5.5, by `Singularity.RankTwo.fstTop_v`, with $z$ in place of $y$. Its valuation ring is $k[x, z]_{(x)}$, by `Singularity.RankTwo.mem_ordXRing_iff` and `Singularity.RankTwo.isLocalization_ordXRing`, a discrete valuation ring with maximal ideal $(x)$, by `Singularity.RankTwo.isDiscreteValuationRing_ordXRing` and `Singularity.RankTwo.maximalIdeal_ordXRing`, and its residue field is $k(\bar z)$ with $\bar z$ transcendental over $k$, by `Singularity.RankTwo.ordX_aeval_y` and `Singularity.RankTwo.exists_residue_eq_div`. That $z^2 - x$ is not a square in $k(x, z)$, so that $\theta \notin K$, is `Singularity.RankTwo.not_exists_sq_eq_y_sq_sub_x`. Steps (2) to (4) together are `Singularity.Monomialization.SquareRootExample.example_steps`, in $\Omega = \kappa((t^{\mathbb R}))$ algebraically closed with $x = t$, $z$ transcendental and $2 \ne 0$ in $k$: the Hensel lift $\theta \in K^h$ with $\theta^2 = z^2 - x$ and $|\theta - z| < 1$ is `Singularity.Monomialization.SquareRootExample.exists_henselRoot`, $\theta \notin K$ is `Singularity.Monomialization.SquareRootExample.not_mem_fieldK`, the field $k(\theta)$ is trivially valued by `Singularity.Monomialization.SquareRootExample.absVal_eq_one_of_mem_adjoin_theta`, the Gauss formula of (3) is `Singularity.Monomialization.SquareRootExample.absVal_aeval_ex`, and $z \in K_0^h$ and $K^h = K_0^h$ in (4) are `Singularity.Monomialization.SquareRootExample.ez_mem_henselizationIn` and `Singularity.Monomialization.SquareRootExample.henselizationIn_fieldK_eq`. The binomial series is `Singularity.Monomialization.SquareRootExample.binomialTheta`: $\theta^2 = z^2 - x$ is `Singularity.Monomialization.SquareRootExample.binomialTheta_sq`, the first four terms are `Singularity.Monomialization.SquareRootExample.coeff_binomialTheta_first`, $\theta$ is the only square root of $z^2 - x$ near $z$ by `Singularity.Monomialization.SquareRootExample.eq_binomialTheta`, and it lies in $K^h$ by `Singularity.Monomialization.SquareRootExample.binomialTheta_mem_henselizationIn`.

For Abhyankar valuations the whole of Statement M is now proved, in every dimension, with the monomial denominators that the induction needs. The proof has three ingredients: the normal form, which moves the problem into the henselization of a field of Laurent polynomials over a trivially valued field; Kuhlmann's theorem, which says that this henselization has no immediate algebraic extensions; and the chart toolkit of Sections 13.2 and 13.3. Exercise 13.7.10 asks for the normal form of a divisorial valuation in transcendence degree $3$. For corank at least $1$ the stability theorem gives nothing, and E3' shows that defect can then occur. Chapter 14 reduces the general case to an extension of transcendence degree one, and Chapters 15 to 17 treat that extension.
