---
title: "The test valuations of kernel K3"
nodes: [SG0000001E]
sources: [KK09, KK05, Kap42, KV, EP]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The test valuations of kernel K3

Section 14.9 splits kernel K3 into sub-cases. Sub-cases 1.D, 2.D and 3.D are the pairs in the class $\mathcal{D}_3$ of one step over dimension three (Definition 14.9.3). There Lemma 14.9.4 gives local uniformization. The pairs outside $\mathcal{D}_3$ are the open statements K3.a, K3.b and K3.c (Definition 14.9.8). Examples 14.9.20 and 14.9.22 are the test valuations of K3.a and K3.b. For each of them, Section 14.9 shows that the first candidate witness fails, because its first entry $E$ has a smaller value group than $F$, and a witness must have $\Gamma_E = \Gamma_F$ (Lemma 14.9.4, part 2).

This section studies the two test valuations again. It does not settle them. It shows what the obstruction is, and it puts the obstruction in a smaller open statement. The results are these.

1. The value group is not the obstruction. Each test valuation has a step with the full group: a field $E$ of transcendence degree 3 with $\Gamma_E = \Gamma_F$ and an element $t$ with $F = E(t)$ (Corollary 14.14.5). The proof merges two of the series into one generator and uses roots of 1-units of order prime to $p$ in the henselization.
2. For a step with the full group there are exactly two cases (Theorem 14.14.7). If the approximation type of $t$ over $E$ is transcendental, the step is a witness, and the pair is in $\mathcal{D}_3$. If the type is algebraic, the henselization $E^h$ has a proper immediate algebraic extension, so it carries a defect. So a pair of K3 that has a step with the full group and is not in $\mathcal{D}_3$ is a pair where defect is present in each such step.
3. Over a tame Kummer tower the type is transcendental (Theorem 14.14.13). The proof uses automorphisms of the Hahn field that twist the coefficients by roots of unity of order prime to $p$. So each test valuation is one step of transcendental type over an infinite algebraic extension of a function field of transcendence degree 3, and a tower of steps of transcendental type over a union base, as in Target T2. The theorems of the handbook do not reach this form, because their base must be a function field with the property M, or the union base with one step only.
4. We do not know the type of $t$ over the field $E$ of part 1. So we do not know whether the test valuations are in $\mathcal{D}_3$.

From these results we split each of K3.a, K3.b and K3.c into two smaller open statements (Definition 14.14.17 and Proposition 14.14.18). One half collects the pairs with a step with the full group that are not in $\mathcal{D}_3$. The other half collects the pairs with no step with the full group. The test valuations lie in $\mathcal{D}_3$ or in the first half. Section 14.24 shows that both have local uniformization (Theorem 14.24.11), so they are not counterexamples to either half. We also explain why a tame value group, as in Target T2, does not give a proved part of K3 (Remark 14.14.20).

### The setting

As in Section 14.9, $k = \bar{\mathbb{F}}_p$, and $\ell, \ell_1, \ell_2, \ell_3$ are primes different from $p$, with $\ell_1, \ell_2, \ell_3$ pairwise distinct. We put $y_\ell = \sum_{i \ge 1}u^{1 - \ell^{-i}}$ and $y_j = y_{\ell_j}$. For a subgroup $G \subseteq \mathbb{R}$ we write $H_G = k((u^G))$ for the Hahn field, with the valuation $\nu$ given by the least exponent. We fix an algebraic closure $\Omega$ of $H_G$ and an extension $\bar\nu$ of $\nu$ to $\Omega$. For a subfield $L \subseteq \Omega$ we write $h(L)$ or $L^h$ for the henselization of $L$ inside $\Omega$ with respect to $\bar\nu$ (Theorem 4.2.11). It lies in each henselian subfield of $\Omega$ that contains $L$, and $L^h/L$ is immediate. In Definition 14.9.3 we read $h(E(t))$ in the same way, inside an algebraic closure of $F$. For a subgroup $G_1 \subseteq G$, the series with support in $G_1$ form the subfield $H_{G_1}$ of $H_G$.

**Remark 14.14.1 (the prime $\ell = p$).** The test valuations need $\ell_j \ne p$. For $\ell = p$ the series $y = y_p$ is algebraic over $k(u)$. Indeed, $y^p = \sum_{i \ge 1}u^{p - p^{1 - i}} = u^{p - 1} + \sum_{i \ge 1}u^{p - p^{-i}}$, so

$$y^p = u^{p - 1}(1 + y).$$

The value $\nu(y) = 1 - 1/p$ is not in $\mathbb{Z}$, so $p$ divides the ramification index of $k(u, y)/k(u)$, and Theorem 4.2.10 gives $[k(u, y) : k(u)] = p$ with $e = p$ and $f = 1$. The extension is wildly ramified, and it has no defect. So the construction of Examples 14.9.20 and 14.9.22 gives a transcendental element only for $\ell \ne p$. Then the groups $\Gamma = \mathbb{Z}[1/(\ell_1\ell_2\ell_3)]$ and $\Gamma = \mathbb{Z}[1/(\ell_1\ell_2)] + \mathbb{Z}\sqrt 2$ of the two examples have $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = r$, because $\Gamma/\Gamma_0$ has only elements of order prime to $p$ for $\Gamma_0 = \mathbb{Z}$ or $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt 2$ (Lemma 5.1.2). So both test valuations have a tame value group in the sense of Target T2. Theorem 5.1.1 does not apply to them, because it needs the transcendence defect $s = 1$, and here $s = 3$ or $s = 2$.

Status: elementary.

Lean: not in Lean.

### Monomials in the henselization

The next lemma is step (a) of the proof of Lemma 5.5.2, in a form that does not need a base of monomials.

**Lemma 14.14.2 (monomials in the henselization).** Let $G \subseteq \mathbb{R}$ be a subgroup, and let $L \subseteq H_G$ be a subfield with $k \subseteq L$. Let $\Gamma_0 \subseteq G$ be a subgroup with $u^\gamma \in L$ for each $\gamma \in \Gamma_0$. Let $w = \sum_\delta c_\delta u^\delta \in L$, and let $a_1 < a_2 < \cdots$ be an initial segment of $\operatorname{supp}(w)$, finite or of order type $\omega$. Assume that for each $i$ there is an integer $d_i \ge 1$ with $p \nmid d_i$ and $d_ia_i \in \Gamma_0$. Then $u^{a_i} \in h(L)$ for each $i$. In particular each $a_i$ lies in the value group $\Gamma_L$.

Status: proved here. It is the argument of step (a) of the proof of Lemma 5.5.2.

Lean: not in Lean in this form. Compare `Singularity.T2RationalSubfield.monomial_mem_of_isSupport`.

*Proof.* We use induction on $n$. Assume that $u^{a_i} \in h(L)$ for $i < n$, and put $w_n = w - \sum_{i < n}c_{a_i}u^{a_i}$. Then $w_n \in h(L)$, because $c_{a_i} \in k \subseteq L$. Since $a_1, \dots, a_{n-1}$ are the least elements of the support and $a_n$ is the next one, $w_n = c_{a_n}u^{a_n}(1 + z)$ with $z \in H_G$ and $\nu(z) > 0$. Put $d = d_n$ and $g = w_n^d/(c_{a_n}^du^{da_n})$. Since $u^{da_n} \in L$, we have $g \in h(L)$, and $g = (1 + z)^d$. The polynomial $X^d - g$ has the residue $X^d - 1$, and $1$ is a simple root of it, because $p \nmid d$. Since $h(L)$ is henselian, there is a root $\beta \in h(L)$ of $X^d - g$ with the residue $1$. In $\Omega$ the roots of $X^d - g$ are the elements $\zeta(1 + z)$ with $\zeta^d = 1$. For $\zeta \ne 1$ the residue of $\zeta$ is not $1$, because $X^d - 1$ has $d$ distinct roots in $k$. So $1 + z$ is the only root with the residue $1$, and $\beta = 1 + z$. Thus $1 + z \in h(L)$, so $c_{a_n}u^{a_n} = w_n/(1 + z) \in h(L)$, and $u^{a_n} \in h(L)$. The value group of $h(L)$ is $\Gamma_L$ (Theorem 4.2.11, part 2), and it contains $\nu(u^{a_n}) = a_n$. $\square$

### Steps with the full group

**Definition 14.14.3 (a step with the full group).** Let $(F, \nu) \in \mathcal{K}_3(k)$. A *step with the full group* of $(F, \nu)$ is a pair $(E, t)$ of a field $E$ with $k \subseteq E \subseteq F$ and $\operatorname{trdeg}_kE = 3$ and an element $t \in F$ transcendental over $E$, such that $F \subseteq h(E(t))$ and $\Gamma_E = \Gamma$.

Status: a definition of this section.

Lean: `Singularity.T0TestValuations.IsStepWithFullGroup k V E t`, with the condition $\Gamma_E = \Gamma$ as `Singularity.T0TestValuations.HasFullValueGroup V E`, in tamnd/singularity-lean. The condition $F \subseteq h(E(t))$ is read inside the algebraic closure of $F$ for some extension of $\nu$, as in `Singularity.T0KernelThreeStep.IsOneStepOverDimThree`. The structure does not ask that $(F, \nu) \in \mathcal{K}_3(k)$; each result asks for the parts of this condition that it uses. The claim after the definition that $F/E$ is immediate is `Singularity.T0TestValuations.isImmediateWithin_univ_of_hasFullValueGroup`, for a residue field $k$, and the claim that each witness is a step with the full group is `Singularity.T0TestValuations.exists_isStepWithFullGroup_of_isOneStepOverDimThree`.

So a step with the full group has property 2 of Definition 14.9.3, and the conclusion of Lemma 14.9.4, part 2, on the value group. By Lemma 14.9.4, part 2, each witness is a step with the full group. Since $\kappa_\nu = k$, the residue field of $E$ is also $k$, and $F/E$ is immediate.

**Proposition 14.14.4 (a step with the full group in Hahn form).** Let $G \subseteq \mathbb{R}$ be a subgroup, and let $F \subseteq H_G$ be a subfield with $\operatorname{trdeg}_kF = 4$, such that $(F, \nu) \in \mathcal{K}_3(k)$. Let $F = L(y, z)$, where $L$ is a subfield with $k \subseteq L$ and $\operatorname{trdeg}_kL = 2$. Let $\Gamma_0 \subseteq G$ be a subgroup with $u^\gamma \in L$ for each $\gamma \in \Gamma_0$. Assume:

1. the supports of $y$ and $z$ are disjoint, and their union $S$ has order type $\omega$;
2. for each $a \in S$ there is an integer $d \ge 1$ with $p \nmid d$ and $da \in \Gamma_0$;
3. $\Gamma$ lies in the group generated by $\Gamma_L$ and $S$.

Put $E = L(y + z)$ and $t = z$. Then $(E, t)$ is a step with the full group of $(F, \nu)$, and $F = E(t)$.

Status: proved here, given Lemma 14.14.2.

Lean: not in Lean.

*Proof.* Since $y = (y + z) - z$, we have $F = E(z)$. So $4 = \operatorname{trdeg}_kF \le \operatorname{trdeg}_kE + 1$, and $\operatorname{trdeg}_kE \le \operatorname{trdeg}_kL + 1 = 3$. So $\operatorname{trdeg}_kE = 3$, and $t = z$ is transcendental over $E$. Since $F = E(t)$, we have $F \subseteq h(E(t))$. By property 1, the support of $w = y + z$ is $S$, and each element of $S$ has a nonzero coefficient in $w$. Lemma 14.14.2, applied to $E$, $\Gamma_0$ and $w \in E$, gives $S \subseteq \Gamma_E$. Also $\Gamma_L \subseteq \Gamma_E$. By property 3, $\Gamma \subseteq \Gamma_E$, and $\Gamma_E \subseteq \Gamma$ because $E \subseteq F$. $\square$

**Corollary 14.14.5 (the test valuations have steps with the full group).**

1. In Example 14.9.20, let $E = k(u, y_1, y_2 + y_3)$ and $t = y_3$. Then $(E, t)$ is a step with the full group, and $F = E(t)$.
2. In Example 14.9.22, let $E = k(u, v, y_1 + y_2)$ and $t = y_2$. Then $(E, t)$ is a step with the full group, and $F = E(t)$.

Status: proved here, given Proposition 14.14.4 and Examples 14.9.20 and 14.9.22.

Lean: not in Lean.

*Proof.* (1) Take $G = \mathbb{Q}$, $L = k(u, y_1)$, $y = y_2$, $z = y_3$ and $\Gamma_0 = \mathbb{Z}$. Then $\operatorname{trdeg}_kL = 2$ (Example 3.46.17) and $\Gamma_L = \mathbb{Z}[1/\ell_1]$. The supports $\{1 - \ell_2^{-i}\}$ and $\{1 - \ell_3^{-i}\}$ are disjoint, because $\ell_2^{-i} \ne \ell_3^{-i'}$. Both are increasing sequences with the limit $1$, so below each $c < 1$ their union has only finitely many elements, and the union has order type $\omega$. For $a = 1 - \ell_j^{-i}$ we have $\ell_j^ia \in \mathbb{Z}$ and $p \nmid \ell_j^i$. The group generated by $\mathbb{Z}$ and $1 - \ell_j^{-i}$, $i \ge 1$, contains $\mathbb{Z}[1/\ell_j]$. So the group generated by $\Gamma_L$ and $S$ contains $\mathbb{Z}[1/\ell_1] + \mathbb{Z}[1/\ell_2] + \mathbb{Z}[1/\ell_3] = \Gamma$ (Example 14.9.20). Proposition 14.14.4 applies.

(2) Take $G = \mathbb{Q} + \mathbb{Q}\sqrt 2$, $L = k(u, v)$, $y = y_1$, $z = y_2$ and $\Gamma_0 = \Gamma_L = \mathbb{Z} + \mathbb{Z}\sqrt 2$ (Example 14.9.21). As in part 1, the group generated by $\Gamma_L$ and $S$ contains $\mathbb{Z}[1/\ell_1] + \mathbb{Z}[1/\ell_2] + \mathbb{Z}\sqrt 2 = \Gamma$ (Example 14.9.22). Proposition 14.14.4 applies. $\square$

So the obstruction recorded in Examples 14.9.20 and 14.9.22 does not apply to these steps. Whether they are witnesses depends only on the approximation type of $t$ over $E$, as the next results show.

### The two cases for a step with the full group

**Lemma 14.14.6 (no largest element).** Let $(F, \nu) \in \mathcal{K}_3(k)$, and let $(E, t)$ be a step with the full group. Then $\nu(t - E)$ has no largest element.

Status: elementary.

Lean: `Singularity.T0TestValuations.exists_valuation_sub_lt` in tamnd/singularity-lean, with the multiplicative valuation: for each $e_0 \in E$ there is $e \in E$ with $v(t - e) < v(t - e_0)$. It uses only $\Gamma_E = \Gamma$, the residue field $k$ and $t \notin E$. The form with $k$ algebraically closed and residue transcendence degree 0 is `Singularity.T0TestValuations.exists_valuation_sub_lt_of_residueTrdeg`.

*Proof.* Since $t \notin E$, each element of $\nu(t - E)$ is finite. Let $\gamma = \nu(t - e_0)$ with $e_0 \in E$. Since $\gamma \in \Gamma = \Gamma_E$, there is $d \in E$ with $\nu(d) = \gamma$. Then $\nu((t - e_0)/d) = 0$, and its residue $c$ lies in $\kappa_\nu = k \subseteq E$, with $c \ne 0$. So $\nu((t - e_0)/d - c) > 0$, and $\nu(t - (e_0 + cd)) > \gamma$ with $e_0 + cd \in E$. $\square$

**Theorem 14.14.7 (the two cases).** Let $(F, \nu) \in \mathcal{K}_3(k)$, and let $(E, t)$ be a step with the full group. Exactly one of these holds.

1. The approximation type of $t$ over $E$ is transcendental (Definition 3.58.2). Then $(E, t)$ is a witness, and $(F, \nu) \in \mathcal{D}_3$.
2. The approximation type of $t$ over $E$ is algebraic. Then $(E, t)$ is not a witness. Each pCs $(c_n)_{n \ge 1}$ in $E$ with the limit $t$ whose values $\nu(t - c_n)$ are cofinal in $\nu(t - E)$ is of algebraic type over $E^h$ and has no limit in $E^h$. The field $E^h$ has a proper immediate algebraic extension, so it is not algebraically maximal.

Status: proved here, given Lemmas 3.58.4 and 3.58.5 and Theorem 4.2.6 ([Kap42, Theorem 3]).

Lean: in tamnd/singularity-lean, the first claim is `Singularity.T0TestValuations.xor_hasTranscendental_isAlgebraic`. Part 1 is `Singularity.T0TestValuations.isStepOverSubfield_of_hasTranscendentalApproximationType` and `Singularity.T0TestValuations.isOneStepOverDimThree_of_hasTranscendentalApproximationType`. In part 2, the claim that $(E, t)$ is not a witness is `Singularity.T0TestValuations.not_isStepOverSubfield_of_isAlgebraic`, and the last claim is `Singularity.T0TestValuations.not_isAlgebraicallyMaximalIn_henselization`, for each extension of $\nu$ to an algebraically closed field algebraic over $F$. The Lean proof does not use Theorem 4.2.6. It uses the other direction of the theory of Kaplansky (`Singularity.eventually_valuation_eval_eq_of_isAlgebraicallyMaximalIn`) and Lemma 3.58.5, part 2. For a point of the closure it uses a Lipschitz bound for polynomials in place of the Taylor formula (`Singularity.T0TestValuations.hasTranscendentalApproximationType_of_isApproximatedBy`). The claim of part 2 on the pseudo Cauchy sequences in $E$ is not in Lean.

*Proof.* By Lemma 14.14.6 the set $\nu(t - E)$ has no largest element. So by Definition 3.58.2 the approximation type of $t$ over $E$ is transcendental or algebraic, and not both.

(1) Lemma 3.58.4, part 2, gives a pCs in $E$ of transcendental type with the limit $t$. With $F \subseteq h(E(t))$, this is Definition 14.9.3.

(2) First, $(E, t)$ is not a witness. If $t$ were a limit of a pCs in $E$ of transcendental type, Lemma 3.58.4, part 1, would make the approximation type transcendental. Let $t \in \bar E$. Then $\nu(t - E)$ is not bounded. Let $f \in E[X]$ be nonzero, and put $\beta_i = \nu(f^{[i]}(t))$ for the Hasse derivatives. Since $t$ is transcendental over $E$, $\beta_0$ is finite. For $c \in E$ the Taylor formula gives $\nu(f(c) - f(t)) \ge \min_{i \ge 1}(\beta_i + i\nu(c - t))$, and this is larger than $\beta_0$ when $\nu(c - t)$ is large. So the type fixes the value of $f$, and the type is transcendental. This is false in case 2.

Since $\nu$ has rank one and $\nu(t - E)$ has no largest element, there are $\gamma_1 < \gamma_2 < \cdots$ in $\nu(t - E)$ that are cofinal in it. Choose $c_n \in E$ with $\nu(t - c_n) = \gamma_n$. As in the proof of Lemma 3.58.4, part 2, $(c_n)$ is a pCs with the limit $t$. Let $(c_n)$ be any such pCs. If it were of transcendental type over $E$, Lemma 3.58.4, part 1, would make the type transcendental. So there is $P \in E[X]$ such that $\nu(P(c_n))$ is not eventually constant, and $P \in E^h[X]$. Assume that $b \in E^h$ is a limit of $(c_n)$. Then $\nu(t - b) \ge \min(\nu(t - c_{n+1}), \nu(c_{n+1} - b)) = \gamma_{n+1}$ for each $n$. The element $t$ is transcendental over $E$ and $E^h$ is algebraic over $E$, so $t \notin E^h$, and Lemma 3.58.5, part 1, gives $\nu(t - b) \in \nu(t - E)$. Since the $\gamma_n$ are cofinal in $\nu(t - E)$ and it has no largest element, some $\gamma_n$ is larger than $\nu(t - b)$. This is a contradiction. So $(c_n)$ has no limit in $E^h$. Theorem 4.2.6, applied to $L = E^h$, $(c_n)$ and $P$, gives a proper immediate algebraic extension of $E^h$. $\square$

A henselian field that is defectless has no proper immediate algebraic extension: for a finite immediate extension, the defect is the degree. So in case 2 the field $E^h$ is not defectless.

**Corollary 14.14.8 (the class $\mathcal{D}_3$ through steps with the full group).** Let $(F, \nu) \in \mathcal{K}_3(k)$.

1. $(F, \nu) \in \mathcal{D}_3$ if and only if $(F, \nu)$ has a step with the full group $(E, t)$ such that the approximation type of $t$ over $E$ is transcendental.
2. If $(F, \nu)$ has a step with the full group $(E, t)$ such that $E^h$ is algebraically maximal, for example defectless, then $(F, \nu) \in \mathcal{D}_3$, and $\nu$ has local uniformization.
3. If $(F, \nu) \notin \mathcal{D}_3$, then for each step with the full group $(E, t)$ of $(F, \nu)$ the approximation type of $t$ over $E$ is algebraic, and $E^h$ is not algebraically maximal.

Status: proved here, given Theorem 14.14.7 and Lemma 14.9.4, part 2. The claim of local uniformization in part 2 has the status of Lemma 14.9.4.

Lean: in tamnd/singularity-lean, part 1 is `Singularity.T0TestValuations.isOneStepOverDimThree_iff`, for a function field $F$ and a valuation of rank one. Part 2 is `Singularity.T0TestValuations.isOneStepOverDimThree_of_isAlgebraicallyMaximalIn`, and its claim of local uniformization is `Singularity.T0TestValuations.hasLocalUniformization_of_isAlgebraicallyMaximalIn`, with Theorem 3.48.7 as the hypothesis `Singularity.T0KernelThreeStep.PropertyMTrdegThreeSubfield`. Part 3 is `Singularity.T0TestValuations.isAlgebraic_and_not_isAlgebraicallyMaximalIn_of_not_isOneStepOverDimThree`. In parts 2 and 3, $E^h$ is the henselization of $E$ inside an algebraically closed field algebraic over $F$, for an extension of $\nu$. Part 2 asks for one such extension, and part 3 holds for each of them. The class $\mathcal{D}_3$ is `Singularity.T0KernelThreeStep.IsOneStepOverDimThree`.

*Proof.* (1) Let $(E, t)$ be a witness. By Lemma 14.9.4, part 2, it is a step with the full group. If $t$ is a limit of a pCs of transcendental type, Lemma 3.58.4, part 1, makes the type transcendental. If $t \in \bar E$, the proof of Theorem 14.14.7, part 2, shows that the type is transcendental. The converse is Theorem 14.14.7, part 1. (2) and (3) follow from Theorem 14.14.7, part 2, and the remark after it, with Lemma 14.9.4 for local uniformization. $\square$

Corollary 14.14.8 describes $\mathcal{D}_3$ in other words. It does not give a new class with local uniformization. What it adds is this: once a step with the full group exists, a failure of $\mathcal{D}_3$ is a failure of the type, and it comes with a defect of $E^h$. A defect is a wild phenomenon. It needs a residue field of characteristic $p > 0$.

### Twisting by roots of unity

**Lemma 14.14.9 (twisting a Hahn field by a character).** Let $G \subseteq \mathbb{R}$ be a subgroup, and let $\chi \colon G \to k^\times$ be a homomorphism. Then

$$\sigma_\chi\Big(\sum_g c_gu^g\Big) = \sum_g\chi(g)c_gu^g$$

is an automorphism of $H_G$ over $k$ with $\nu \circ \sigma_\chi = \nu$. It extends to an automorphism $\tilde\sigma$ of $\Omega$ with $\bar\nu \circ \tilde\sigma = \bar\nu$. If $\chi$ is trivial on a subgroup $G_1 \subseteq G$, then $\sigma_\chi$ fixes each element of $H_{G_1}$.

Status: proved here, given [EP, Theorem 3.2.15]. The automorphisms $\sigma_\chi$ are classical.

Lean: `Singularity.T0TestValuations.HahnTwist.twist` in tamnd/singularity-lean, for a linearly ordered abelian group $G$ and an additive character $\chi$ of $G$ with values in $k$. `Singularity.T0TestValuations.HahnTwist.addVal_twist` gives $\nu \circ \sigma_\chi = \nu$, and `Singularity.T0TestValuations.HahnTwist.twist_eq_self` gives the claim on $H_{G_1}$. The extension of $\sigma_\chi$ to $\Omega$ by [EP, Theorem 3.2.15] is not in Lean.

*Proof.* The map $\sigma_\chi$ keeps the support, so it is well defined, it is additive, and it keeps $\nu$. For two series, the coefficient of $u^g$ in the product is $\sum_{g' + g'' = g}c_{g'}c'_{g''}$, a finite sum. Since $\chi(g') \chi(g'') = \chi(g)$, $\sigma_\chi$ is multiplicative. Its inverse is $\sigma_{\chi^{-1}}$. It fixes $k$, and it fixes each series with support in $G_1$ if $\chi(G_1) = 1$. The automorphism $\sigma_\chi$ extends to an automorphism $\sigma'$ of the algebraic closure $\Omega$. Then $\bar\nu \circ \sigma'$ is an extension of $\nu \circ \sigma_\chi = \nu$ to $\Omega$. Two extensions of $\nu$ to the normal extension $\Omega$ of $H_G$ are conjugate [EP, Theorem 3.2.15]: there is an automorphism $\tau$ of $\Omega$ over $H_G$ with $\bar\nu \circ \sigma' = \bar\nu \circ \tau$. Put $\tilde\sigma = \sigma' \circ \tau^{-1}$. It extends $\sigma_\chi$, and $\bar\nu(\tilde\sigma(x)) = \bar\nu(\sigma'(\tau^{-1}x)) = \bar\nu(\tau\tau^{-1}x) = \bar\nu(x)$. $\square$

**Lemma 14.14.10 (the characters).** Let $\ell \ne p$ be a prime, and let $M \ge 1$ be an integer with $\ell \nmid M$. In each case below there is a homomorphism $\chi \colon G \to k^\times$ with $\chi(G_1) = 1$ such that $\chi(\ell^{-i})$ is a primitive $\ell^i$-th root of unity for each $i \ge 1$.

1. $G = \mathbb{Q}$ and $G_1 = \mathbb{Z}[1/M]$.
2. $G = \mathbb{Q} + \mathbb{Q}\sqrt 2$ and $G_1 = \mathbb{Z}[1/M] + \mathbb{Z}\sqrt 2$.

Status: elementary.

Lean: not in Lean.

*Proof.* Since $k$ is algebraically closed and $\ell \ne p$, there are $\zeta_i \in k$ with $\zeta_1$ a primitive $\ell$-th root of unity and $\zeta_{i+1}^\ell = \zeta_i$. Then $\zeta_i$ is a primitive $\ell^i$-th root of unity. The map $\psi(a/\ell^n) = \zeta_n^a$ is a well defined homomorphism $\mathbb{Z}[1/\ell]/\mathbb{Z} \to k^\times$, because $\zeta_{n+1}^{a\ell} = \zeta_n^a$ and $\zeta_n^a = 1$ for $\ell^n \mid a$. (1) The group $\mathbb{Q}/\mathbb{Z}$ is the direct sum of its primary components. Let $\pi$ be the map $\mathbb{Q} \to \mathbb{Q}/\mathbb{Z}$ followed by the projection to the $\ell$-primary component $\mathbb{Z}[1/\ell]/\mathbb{Z}$, and put $\chi = \psi \circ \pi$. Then $\chi(\ell^{-i}) = \zeta_i$. The image of $\mathbb{Z}[1/M]$ in $\mathbb{Q}/\mathbb{Z}$ lies in the components of the primes that divide $M$, so $\chi(\mathbb{Z}[1/M]) = 1$. (2) Since $\sqrt 2$ is irrational, $G = \mathbb{Q} \oplus \mathbb{Q}\sqrt 2$. Put $\chi(a + b\sqrt 2) = \chi_1(a)$, where $\chi_1$ is the character of part 1. $\square$

**Proposition 14.14.11 (no algebraic element near $y_\ell$).** Let $G \subseteq \mathbb{R}$ be a subgroup with $\mathbb{Z}[1/\ell] \subseteq G$, let $G_1 \subseteq G$ be a subgroup with $1 \in G_1$, and let $\chi$ be as in Lemma 14.14.10 for $G$ and $G_1$. Let $E_0 \subseteq H_{G_1}$ be a subfield, and let $a \in \Omega$ be algebraic over $E_0$ of degree $D$. If $\ell^m > D$, then

$$\bar\nu(a - y_\ell) \le 1 - \ell^{-m}.$$

In particular $\bar\nu(a - y_\ell) < 1$ for each $a \in \Omega$ that is algebraic over $E_0$.

Status: proved here, given Lemma 14.14.9.

Lean: not in Lean.

*Proof.* Put $\zeta_i = \chi(\ell^{-i})$, $y = y_\ell$, and let $\sigma_j$ be an extension of $\sigma_{\chi^j}$ to $\Omega$ as in Lemma 14.14.9, for $j = 0, 1, \dots, D$. Each $\sigma_j$ fixes $E_0$ and keeps $\bar\nu$. Since $\chi(1) = 1$, we have $\chi^j(1 - \ell^{-i}) = \zeta_i^{-j}$, so

$$\sigma_j(y) - \sigma_{j'}(y) = \sum_{i \ge 1}(\zeta_i^{-j} - \zeta_i^{-j'})u^{1 - \ell^{-i}}.$$

For $0 \le j < j' \le D$ we have $0 < j' - j < \ell^m$, so $\zeta_m^{j' - j} \ne 1$, and the coefficient of index $i = m$ is not zero. So $\nu(\sigma_j(y) - \sigma_{j'}(y)) \le 1 - \ell^{-m}$. Let $P$ be the minimal polynomial of $a$ over $E_0$. Each $\sigma_j(a)$ is a root of $P$, and $P$ has at most $D$ roots. So there are $j < j'$ with $\sigma_j(a) = \sigma_{j'}(a)$. Assume that $\bar\nu(a - y) > 1 - \ell^{-m}$. Then $\bar\nu(\sigma_j(a) - \sigma_j(y)) = \bar\nu(a - y)$, and the same for $j'$. So $\nu(\sigma_j(y) - \sigma_{j'}(y)) \ge \bar\nu(a - y) > 1 - \ell^{-m}$, which is false. $\square$

**Corollary 14.14.12 (transcendental type over algebraic extensions).** Let $G$, $G_1$, $\chi$ and $E_0$ be as in Proposition 14.14.11, with $u \in E_0$. Let $A$ be the algebraic closure of $E_0$ in $\Omega$, and put $s_n = \sum_{i = 1}^nu^{1 - \ell^{-i}}$. Let $L \subseteq A$ be a subfield with $E_0 \subseteq L$ and $s_n \in L$ for each $n$. Then $(s_n)$ is a pCs in $L$ with the limit $y_\ell$, of transcendental type over $L$. The set $\nu(y_\ell - L)$ has no largest element, and its supremum is $1$. The element $y_\ell$ is transcendental over $L$, and $L(y_\ell)/L$ is immediate.

Status: proved here, given Proposition 14.14.11 and Lemma 3.58.4.

Lean: not in Lean.

*Proof.* We have $\nu(s_{n+1} - s_n) = \nu(y_\ell - s_n) = 1 - \ell^{-(n+1)}$, which increases strictly. So $(s_n)$ is a pCs with the limit $y_\ell$. Let $f \in L[X]$ be nonzero. In $\Omega$, $f = c\prod_{i=1}^e(X - b_i)$ with $c \in L^\times$, and each $b_i$ lies in $A$. By Proposition 14.14.11, $\delta_i = \bar\nu(y_\ell - b_i) < 1$. For $n$ with $1 - \ell^{-(n+1)} > \max_i\delta_i$ we get $\bar\nu(s_n - b_i) = \delta_i$ for each $i$, so $\nu(f(s_n)) = \nu(c) + \sum_i\delta_i$ for all large $n$. So $(s_n)$ is of transcendental type over $L$. Lemma 3.58.4, parts 1 and 3, gives the rest: the values $1 - \ell^{-(n+1)}$ are cofinal in $\nu(y_\ell - L)$. $\square$

The argument works over every $L$ between $E_0$ and $A$ that contains the truncations. It does not reach the field $E$ of Corollary 14.14.5. A character $\chi$ with $\sigma_\chi(y_2 + y_3) = y_2 + y_3$ has $\chi(1 - \ell_j^{-i}) = 1$ for $j = 2, 3$ and each $i \ge 1$, by a comparison of the coefficients, and then $\sigma_\chi(y_3) = y_3$. So the twist gives no information on the type of $y_3$ over $k(u, y_1, y_2 + y_3)$.

### The two test valuations

**Theorem 14.14.13 (the test valuations as towers of transcendental type).** Let $(F, \nu)$ be the pair of Example 14.9.20, with $N_2 = \ell_1\ell_2$.

1. Put $E_0 = k(u, y_1, y_2)$ and $E_\infty = E_0(u^{\ell_3^{-n}} : n \ge 1) \subseteq H_{\mathbb{Q}}$. Then $E_\infty$ is algebraic over $E_0$, $\Gamma_{E_\infty} = \Gamma$, and $E_\infty \subseteq h(F)$. The element $y_3$ is a limit of a pCs in $E_\infty$ of transcendental type over $E_\infty$ and over $E_\infty^h$, and $h(F) = h(E_\infty(y_3))$. For each $n$ the field $E_n = E_0(u^{\ell_3^{-n}})$ is a function field of transcendence degree 3, so M($E_n$) holds (Theorem 3.48.7). Its value group is $\mathbb{Z}[1/N_2] + \ell_3^{-n}\mathbb{Z} \ne \Gamma$.
2. Let $K_\Gamma = k(u^\gamma : \gamma \in \Gamma)$ and $B = h(K_\Gamma)$. Put $N_0 = B$ and $N_j = h(N_{j-1}(y_j))$ for $j = 1, 2, 3$. Then $B \subseteq h(F)$, $\Gamma_B = \Gamma$, $N_3 = h(F)$, and for each $j$ the element $y_j$ is a limit of a pCs in $N_{j-1}$ of transcendental type, with $N_{j-1}(y_j)/N_{j-1}$ immediate.

Let $(F, \nu)$ be the pair of Example 14.9.22. Then the same holds with $E_0 = k(u, v, y_1)$, $\ell_2$ and $y_2$ in place of $\ell_3$ and $y_3$ in part 1, with $\Gamma_{E_n} = \mathbb{Z}[1/\ell_1] + \ell_2^{-n}\mathbb{Z} + \mathbb{Z}\sqrt 2$, and with two steps $y_1, y_2$ over $B = h(k(u^\gamma : \gamma \in \Gamma))$ in part 2.

Status: proved here, given Lemma 14.14.2, Corollary 14.14.12, Lemma 3.58.4 and Theorem 4.2.11. The claim M($E_n$) has the status of Theorem 3.48.7.

Lean: not in Lean.

*Proof.* We give the proof for Example 14.9.20. The proof for Example 14.9.22 is the same, with Lemma 14.14.10, part 2, in place of part 1, and with $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt 2$ in place of $\mathbb{Z}$.

First, $u^{\gamma} \in h(F)$ for each $\gamma \in \Gamma$. Lemma 14.14.2, applied to $L = F$, $\Gamma_0 = \mathbb{Z}$ and $w = y_j$, gives $u^{1 - \ell_j^{-i}} \in h(F)$, so $u^{\ell_j^{-i}} = u/u^{1 - \ell_j^{-i}} \in h(F)$ for all $i$ and $j$. These elements and $u$ generate the monomials of $\Gamma$. So $K_\Gamma \subseteq h(F)$, and $B \subseteq h(F)$ by Theorem 4.2.11, part 1. Also $\Gamma_B = \Gamma_{K_\Gamma} = \Gamma$.

(1) The element $u^{\ell_3^{-n}}$ is a root of $X^{\ell_3^n} - u$, so $E_\infty$ is algebraic over $E_0$, and $E_\infty \subseteq h(F)$ by the first paragraph. The field $E_0$ is $F_2$ of Example 14.9.20, with $\Gamma_{E_0} = \mathbb{Z}[1/N_2]$. So $\Gamma_{E_\infty}$ contains $\mathbb{Z}[1/N_2] + \mathbb{Z}[1/\ell_3] = \Gamma$, and it lies in $\Gamma$ because $E_\infty \subseteq H_{\Gamma}$. In the same way $E_n \subseteq H_{G_n}$ with $G_n = \mathbb{Z}[1/N_2] + \ell_3^{-n}\mathbb{Z}$, so $\Gamma_{E_n} = G_n$. The truncations $s_n$ of $y_3$ lie in $k(u^{\ell_3^{-n}}) \subseteq E_\infty$. Take $G = \mathbb{Q}$, $G_1 = \mathbb{Z}[1/N_2]$ and $\ell = \ell_3$ in Lemma 14.14.10, part 1. Then $E_0 \subseteq H_{G_1}$, and Corollary 14.14.12 applies to $L = E_\infty$ and to $L = E_\infty^h$, which are algebraic over $E_0$. Finally $F = E_0(y_3) \subseteq E_\infty(y_3) \subseteq h(F)$, so $h(E_\infty(y_3)) = h(F)$ by Theorem 4.2.11, part 1. Since $u = (u^{\ell_3^{-n}})^{\ell_3^n}$, we have $E_n = k(u^{\ell_3^{-n}}, y_1, y_2)$. It is finitely generated over $k$ and algebraic over $E_0$, so it is a function field of transcendence degree 3.

(2) By induction, $N_{j-1} \subseteq h(F)$ and $N_{j-1}$ is algebraic over $E_0^{(j)} = k(u, y_1, \dots, y_{j-1})$, because $B$ is algebraic over $k(u)$. The field $E_0^{(j)}$ lies in $H_{G_1}$ with $G_1 = \mathbb{Z}[1/(\ell_1 \cdots \ell_{j-1})]$, and $\ell_j$ does not divide $\ell_1 \cdots \ell_{j-1}$. The truncations of $y_j$ lie in $K_\Gamma \subseteq N_{j-1}$. Lemma 14.14.10, part 1, and Corollary 14.14.12 with $L = N_{j-1}$ give the claims on $y_j$. Since $h(F)$ is henselian and contains $N_{j-1}(y_j)$, it contains $N_j$. For $j = 3$, $N_3$ is henselian and contains $F = k(u, y_1, y_2, y_3)$, so $N_3 = h(F)$. $\square$

So each test valuation is one step of transcendental type over the field $E_\infty$, and $h(F) = h(E_\infty(t))$. This is the form of $\mathcal{D}_3$, except that $E_\infty$ is an infinite algebraic extension of a function field of transcendence degree 3, not a function field. At each finite level $E_n$, the value group is too small, and $(E_n, t)$ is not a step with the full group. Part 2 says the same over the union base $B$ of Section 5.2: the henselization of $F$ is a tower of $s$ immediate steps of transcendental type over $B$, with $s = 3$ for Example 14.9.20 and $s = 2$ for Example 14.9.22.

**The verdict on the two test valuations.** For each of Examples 14.9.20 and 14.9.22 we know this.

1. The pair has a step with the full group $(E, t)$ (Corollary 14.14.5). The obstruction of Section 14.9 does not apply to it.
2. The pair is in $\mathcal{D}_3$ if the approximation type of $t$ over $E$ is transcendental. If this type is algebraic, then $E^h$ is not algebraically maximal (Theorem 14.14.7). Let $E_0 = k(u, y_1, y_2)$ for Example 14.9.20 and $E_0 = k(u, v, y_1)$ for Example 14.9.22. The truncations of $t$ lie in $E^h$ (Lemma 14.14.2), and $\nu(t - E) = \nu(t - E^h)$ (Lemma 3.58.5, part 1), so $\nu(t - E)$ contains values arbitrarily close to $1$. So an element $a \in \Omega$ with $\bar\nu(a - t)$ larger than each element of $\nu(t - E)$ has $\bar\nu(a - t) \ge 1$, and by Proposition 14.14.11 it is not algebraic over $E_0$.
3. The pair is a tower of steps of transcendental type over $B$, and one step of transcendental type over $E_\infty$ (Theorem 14.14.13).

We do not know the type of $t$ over $E$. So we do not know whether the test valuations lie in $\mathcal{D}_3$, and this route does not show that they have local uniformization. Section 14.23 tests a route that does not pass through $h(F)$. On the power series ring $k[[x, y, z, w]]$ each test valuation has a complete set of key polynomials without a limit key polynomial at each step (Proposition 14.23.4), and local uniformization follows from the monomialization statement SK of Definition 14.23.6 (Theorem 14.23.7). SK is the claim of a preprint of San Saturnino whose proofs we did not check in characteristic $p$ (Remark 14.23.8), so it stays open. Section 14.24 proves local uniformization of both test valuations directly, without SK and without the henselization (Theorem 14.24.11). It does not decide the type of $t$ over $E$ or whether the test valuations lie in $\mathcal{D}_3$. The case $\ell_j = p$ does not arise, because then $y_p$ is algebraic over $k(u)$ (Remark 14.14.1).

### The smaller open statements

**Definition 14.14.14 (a tame tower of transcendental type).** Let $(F, \nu) \in \mathcal{K}_3(k)$ with rational rank $r$ and $s = 4 - r$. Fix an extension $\bar\nu$ of $\nu$ to an algebraic closure of $F$, and take henselizations inside it. A *tame tower of transcendental type* for $(F, \nu)$ is a henselian field $B \subseteq h(F)$ and elements $t_1, \dots, t_s \in F$ with these properties.

1. $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = r$, the field $B$ is algebraic over a subfield of $F$ of transcendence degree $r$, and $\Gamma_B = \Gamma$.
2. Put $N_0 = B$ and $N_j = h(N_{j-1}(t_j))$. For each $j$, $t_j$ is a limit of a pCs in $N_{j-1}$ of transcendental type.
3. $N_s = h(F)$.

Status: a definition of this section.

Lean: not in Lean.

By Theorem 14.14.13, part 2, both test valuations have a tame tower of transcendental type, with $B = h(K_\Gamma)$.

**Question 14.14.15 (tame towers).** Let $(F, \nu) \in \mathcal{K}_3(k)$ have a tame tower of transcendental type. Does $\nu$ have local uniformization?

Status: open. A positive answer settles both test valuations.

Lean: not in Lean.

For $s = 1$, the analogue is covered: a valued function field with $\operatorname{trdeg}_kF = m + 1$, rational rank $m$, residue field $k$ and $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = m$ has M($F$) by Theorem 5.1.1, with or without a tower. For $s \ge 2$, no result of the handbook applies. Theorem 3.58.7 and Proposition 3.59.25 need a base that is a function field with the property M. The union base $B$ is not a function field. Setting C and Theorem 5.13.11 treat one variable over a monomial base. The proof of Theorem 5.1.1 finds one element $w \in F$ with $F \subseteq k(x, w)^h$ (Lemma 5.18.1), so that $h(F) = h(B(w))$. It uses Proposition 5.4.12 and Theorem 5.5.3 when the distance $\lambda = \operatorname{dist}(t, B)$ of Section 5.4 is finite, and step B3 of Section 5.18 when $\lambda = \infty$. This is a step of the proof, and Theorem 5.1.1 has no hypothesis of this form. A second step over $N_1$ is outside all of these.

**Remark 14.14.16 (two pieces that would close the test valuations).** Theorem 14.14.13, part 1, suggests a route through $\mathcal{D}_3$ that needs two statements that are not in the handbook.

1. A step over a union. Let $E_1 \subseteq E_2 \subseteq \cdots$ be function fields of transcendence degree 3 with M($E_n$), let $E_\infty = \bigcup_nE_n$, and let $t$ be a limit of a pCs in $E_\infty$ of transcendental type. Then M($E_n(t)$) holds for large $n$.
2. A descent inside the henselization. Let $F \subseteq F' \subseteq h(F)$ with $F'/F$ finite. If $\nu$ has local uniformization on $F'$, then it has local uniformization on $F$.

For the test valuations, $F_n = E_n(t) = F(u^{\ell^{-n}})$ satisfies $F \subseteq F_n \subseteq h(F)$, by Theorem 14.14.13, part 1. So statements 1 and 2 together give local uniformization for both test valuations. Lemma 3.45.8 goes in the other direction from statement 2: it carries M from $K$ up to a finite extension inside $K^h$. Section 14.15 studies statement 2. It proves the ascent from $F$ to $F'$ and a descent of isolated ideals, and it reduces statement 2 to the isolation statement Iso($F'/F$) of Definition 14.15.8 (Corollary 14.15.9). It did not find statement 2 in the literature (Remark 14.15.12). Section 14.16 shows that Iso is a condition on the denominators of a regular model (Theorem 14.16.3). For Example 14.9.20, whose value group has rational rank one, it reduces Iso($F_n/F$) to the controlled monomialization DM($F_n$) of Definition 14.16.7 (Corollary 14.16.10), which is open. Statement 2 stays open, so we do not use it. Corollary 9.60.9 gives a descent of M inside the henselization, but only in Setting G of Section 9.60, where $\Gamma_F$ has a basis of values of elements of $F$, and only when $\tau = 2$. The value groups of the test valuations are not finitely generated, so Corollary 9.60.9 does not apply to them. Statement 1 is a form of Target T9 over a base that is not finitely generated. Its proof would need a control of the states of $E_n$ that is uniform in $n$, and we do not have one. Section 14.17 proves such a control for the test valuations up to a change of level: data of degree at most $D$ in $t$ over $E_n$ are resolved in a state of $F_{n+m}$ with $\ell^m > D$ (Theorem 14.17.10). Statement 1 itself stays open, and for the test valuations it is equivalent to a descent of states along the tower (Proposition 14.17.14 and Remark 14.17.15). Section 14.17 also shows that DM($F_n$) implies M($F_n$) and local uniformization on $F$ for Example 14.9.20, so the route through DM is circular (Corollary 14.17.3 and Remark 14.17.4). Section 14.18 proves the same for Example 14.9.22: DM($F_n$) gives Iso($F_n/F$), M($F_n$) and local uniformization on $F$ (Corollary 14.18.7). It does not decide whether M gives DM (Question 14.18.12). If M($F_n$) gave DM($F_n$), then statement 1 alone would give local uniformization of the test valuation, and statement 2 would follow (Remark 14.18.13, part 3).

Status: a remark. Statements 1 and 2 are not proved in the handbook. Section 14.15 reduces statement 2 to Iso($F'/F$), which is open. Section 14.16 reduces Iso($F_n/F$) for Example 14.9.20 to DM($F_n$), which is open. Section 14.17 proves statement 1 for the test valuations up to a change of level (Theorem 14.17.10), and it shows that DM($F_n$) contains M($F_n$) (Corollary 14.17.3). Section 14.18 reduces Iso($F_n/F$) for Example 14.9.22 to DM($F_n$) as well, and it shows that DM($F_n$) contains M($F_n$) for both test valuations (Corollary 14.18.7). Whether M($F_n$) gives DM($F_n$) is open (Question 14.18.12). Section 14.23 gives a third route that needs neither statement: local uniformization of both test valuations follows from the statement SK of Definition 14.23.6 (Theorem 14.23.7), which is open. Section 14.24 proves local uniformization of both test valuations without statements 1 and 2 and without SK (Theorem 14.24.11). So HD($F'/F$) and statement 2 hold for these two pairs, because their conclusion holds, and statement 1 is not needed for them (Remark 14.24.14). Statements 1 and 2 stay open in general.

**Definition 14.14.17 (the halves of K3.a, K3.b and K3.c).** Let $k$ be an algebraically closed field of characteristic $p > 0$.

1. K3.a$^{\mathrm{w}}$($k$): each pair of $\mathcal{K}_3(k)$ in part 1 that is not in $\mathcal{D}_3$ and has a step with the full group has local uniformization.
2. K3.a$^{\mathrm{nf}}$($k$): each pair of $\mathcal{K}_3(k)$ in part 1 that has no step with the full group has local uniformization.
3. K3.b$^{\mathrm{w}}$($k$) and K3.b$^{\mathrm{nf}}$($k$): the same statements for part 2.
4. K3.c$^{\mathrm{w}}$($k$): each pair of $\mathcal{K}_3(k)$ in part 3 that is in neither $\mathcal{D}_3$ nor $\mathcal{T}_5$ and has a step with the full group has local uniformization.
5. K3.c$^{\mathrm{nf}}$($k$): each pair of $\mathcal{K}_3(k)$ in part 3 that is not in $\mathcal{T}_5$ and has no step with the full group has local uniformization.

Status: each of the six statements is open for each prime $p$.

Lean: in tamnd/singularity-lean, K3.a and K3.b of Definition 14.9.8 are `Singularity.T0TestValuations.KernelThreeA p` and `Singularity.T0TestValuations.KernelThreeB p`, and statements 1 to 3 are `KernelThreeAWild`, `KernelThreeANoFull`, `KernelThreeBWild` and `KernelThreeBNoFull` in the same namespace. They are open, and they are not axioms. They are stated for all algebraically closed fields of characteristic $p$, not for one field $k$. Statements 4 and 5 are not in Lean, because the class $\mathcal{T}_5$ is not in Lean.

The letter w stands for wild. By Corollary 14.14.8, part 3, in the class of K3.a$^{\mathrm{w}}$, K3.b$^{\mathrm{w}}$ or K3.c$^{\mathrm{w}}$ each step with the full group has the algebraic approximation type, and the henselization of its first entry carries a defect. Corollary 14.25.4 adds that the first witness of each such step is an irreducible polynomial over $E^h$ of degree $p^e$ with $e \ge 1$, which generates an immediate extension with the defect $p^e$. Section 14.26 divides the case $e = 1$ into dependent and independent steps (Theorem 14.26.5), and Question 14.26.18 states what stays open in the w halves. Section 14.27 shows that a pair of part 1 can have a step with the full group of algebraic type and still lie in $\mathcal{D}_3$ (Theorem 14.27.4), so the converse of Corollary 14.14.8, part 3, is false, and whether the w classes are empty stays open (Remark 14.27.8). The letters nf stand for no full group.

**Proposition 14.14.18 (the halves give the old statements).** Let $k$ be an algebraically closed field of characteristic $p > 0$, and let $x \in \{\mathrm{a}, \mathrm{b}, \mathrm{c}\}$. Then K3.$x$($k$) holds if and only if K3.$x^{\mathrm{w}}$($k$) and K3.$x^{\mathrm{nf}}$($k$) hold. In particular, given Theorem 14.9.9, kernel K3 for $k$ follows from the six statements of Definition 14.14.17.

Status: elementary, given Lemma 14.9.4, part 2. The last claim has the status of Theorem 14.9.9.

Lean: `Singularity.T0TestValuations.kernelThreeA_iff` and `Singularity.T0TestValuations.kernelThreeB_iff` in tamnd/singularity-lean, for $x = \mathrm{a}$ and $x = \mathrm{b}$ and for all fields of characteristic $p$ together. The case $x = \mathrm{c}$ and the last claim, which needs Theorem 14.9.9, are not in Lean.

*Proof.* By Lemma 14.9.4, part 2, a witness is a step with the full group. So a pair with no step with the full group is not in $\mathcal{D}_3$. Hence the class of K3.$x$ is the disjoint union of the class of K3.$x^{\mathrm{w}}$ and the class of K3.$x^{\mathrm{nf}}$. A statement of local uniformization on a union of two classes holds if and only if it holds on each class. The last claim is Theorem 14.9.9. $\square$

The test valuations are in $\mathcal{D}_3$ or in the class of K3.a$^{\mathrm{w}}$ and K3.b$^{\mathrm{w}}$, by Corollary 14.14.5. They are not in the class of K3.a$^{\mathrm{nf}}$ or K3.b$^{\mathrm{nf}}$. In the class of K3.$x^{\mathrm{nf}}$ there is no step with the full group, so the problem is a question about the subfields of $F$ and not about the type of one element.

### Part 3 and kernel K3.c

**Proposition 14.14.19 (steps with the full group in part 3).** Let $(F, \nu) \in \mathcal{K}_3(k)$ be in part 3, so $\Gamma \cong \mathbb{Z}^2$. Let $x_1, x_2 \in F$ be such that $\nu(x_1), \nu(x_2)$ is a basis of $\Gamma$.

1. Each field $E$ with $k(x_1, x_2) \subseteq E \subseteq F$ has $\Gamma_E = \Gamma$. So $(E, t)$ is a step with the full group if and only if $\operatorname{trdeg}_kE = 3$, $t$ is transcendental over $E$ and $F \subseteq h(E(t))$.
2. Let $F = k(x_1, x_2, z, t)$ for some $z, t \in F$. Then $(k(x_1, x_2, z), t)$ and $(k(x_1, x_2, t), z)$ are steps with the full group.
3. In the situation of part 2, if $k(x_1, x_2, z)^h$ is algebraically maximal, for example defectless, then $(F, \nu) \in \mathcal{D}_3$. If $(F, \nu) \notin \mathcal{D}_3$, then neither $k(x_1, x_2, z)^h$ nor $k(x_1, x_2, t)^h$ is algebraically maximal.

Status: proved here, given Corollary 14.14.8.

Lean: not in Lean.

*Proof.* (1) $\Gamma = \mathbb{Z}\nu(x_1) + \mathbb{Z}\nu(x_2) \subseteq \Gamma_E \subseteq \Gamma$. (2) Since $\operatorname{trdeg}_kF = 4$, the four generators are algebraically independent. So $k(x_1, x_2, z)$ has transcendence degree 3, $t$ is transcendental over it, and $F = k(x_1, x_2, z)(t)$. Part 1 gives the claim, and the same holds with $z$ and $t$ exchanged. (3) This is Corollary 14.14.8, parts 2 and 3. $\square$

So in part 3 the value group is never the obstruction, once $F$ is generated over $k(x_1, x_2)$ by two elements. The pairs of part 3 where some step with the full group has a defectless base are in $\mathcal{D}_3$. So they are in the sub-case 3.D and not in the class of K3.c, and Lemma 14.9.4 covers them. The complete case, where an Abhyankar subfield is dense in $F$, is covered by [KK09, Theorem 1.5] (Theorem 13.8.5), and Definition 14.9.1 excludes it from K3. The theorem of Knaf and Kuhlmann on Abhyankar places [KK05] does not apply to $F$, because $r + d = 2 < 4$. What remains of K3.c is the defect part K3.c$^{\mathrm{w}}$ and the part K3.c$^{\mathrm{nf}}$ without a step with the full group. We know no pair of part 3 at all (Definition 14.9.8), so we cannot test either half.

**Remark 14.14.20 (a tame value group does not give a tame part of K3).** In the cell $(m, 1)$, Target T2 proves local uniformization when $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = m$ (Theorem 5.1.1). The proof puts the union base $B$ inside $h(F)$, uses that $B$ is defectless and algebraically maximal (Theorem 5.2.6), and then splits on the distance $\lambda = \operatorname{dist}(t, B)$ of Section 5.4. When $\lambda < \infty$, it controls the defect steps of the chain of Proposition 5.4.10 over $N = B(t)^h$, it gets $h(F) = h(B(V))$ with one element $V$ by the tame descent (Proposition 5.4.12), and it moves $V$ into $F$ with the full value group (Theorem 5.5.3). When $\lambda = \infty$, step B3 of Section 5.18 gives $t' \in F$ with $F \subseteq k(x, t')^h$. In K3 the transcendence defect is $s = 2$ or $3$. With a tame value group, $B$ still lies in $h(F)$ in the test valuations (Theorem 14.14.13), and $h(F)/B$ is immediate of transcendence degree $s$. The first step over $B$ has the transcendental type when $B$ is algebraically maximal, by the proof of Theorem 14.14.7 with $B$ in place of $E$. But the field $N_1 = h(B(t_1))$ need not be algebraically maximal, and a defect can enter at the second step. Theorem 5.1.1 has no statement about a step over $N_1$. So the condition $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = r$ does not give a proved part of K3, and the handbook has no analogue of Target T2 for K3. Question 14.14.15 asks for the case where no defect enters.

Status: a summary of the cited results. It adds no claim.

### Examples

**Example 14.14.21 (other steps in Example 14.9.20).** In Example 14.9.20, the pairs $(k(u, y_1 + y_2, y_3), y_2)$ and $(k(u, y_1 + y_2, y_2 + y_3), y_2)$ are also steps with the full group. For the first, Proposition 14.14.4 applies with $L = k(u, y_3)$. For the second, $F = E(y_2)$, and Lemma 14.14.2, applied to $w = y_1 + y_2$ and to $w = y_2 + y_3$, gives $\mathbb{Z}[1/\ell_j] \subseteq \Gamma_E$ for $j = 1, 2, 3$. So there are many steps with the full group, and by Corollary 14.14.8, part 3, the pair is outside $\mathcal{D}_3$ only if all of them have the algebraic type.

Status: elementary, given Lemma 14.14.2 and Proposition 14.14.4.

Lean: not in Lean.

**Example 14.14.22 (Example 14.9.21 in the two cases).** In Example 14.9.21 the witness $(E, \varphi)$ has $\varphi$ in the closure of $k(u)$. It is a step with the full group, and the type of $\varphi$ over $E$ is transcendental, by the proof of Theorem 14.14.7, part 2. So it is in case 1 of Theorem 14.14.7, as Corollary 14.14.8, part 1, requires.

Status: elementary.

Lean: not in Lean.

**Example 14.14.23 (the bound of Proposition 14.14.11 is reached).** Let $E_0$ be as in Proposition 14.14.11 with $u \in E_0$, and let $m \ge 1$. The truncation $a = s_{m-1}$ lies in $E_0(u^{\ell^{-(m-1)}})$, so its degree $D$ over $E_0$ is at most $\ell^{m-1} < \ell^m$ (Lemma 4.2.12). Its distance is $\bar\nu(a - y_\ell) = 1 - \ell^{-m}$. So the bound of Proposition 14.14.11 is reached for each $m$.

Status: elementary.

Lean: not in Lean.

### Exercises

1. Show that $y_p^p = u^{p-1}(1 + y_p)$, and that $k(u, y_p)/k(u)$ has degree $p$, ramification index $p$ and no defect. Hint: Remark 14.14.1 and Theorem 4.2.10.
2. In Example 14.9.22, show that $(k(u, v, y_1 + y_2), y_1)$ is also a step with the full group. Hint: Proposition 14.14.4 with $y$ and $z$ exchanged.
3. Show that $\sigma_\chi$ of Lemma 14.14.9 is multiplicative. Hint: the coefficient of $u^g$ in a product is a finite sum over $g' + g'' = g$, and $\chi(g')\chi(g'') = \chi(g)$.
4. Show that no character $\chi$ with $\sigma_\chi(y_2 + y_3) = y_2 + y_3$ moves $y_3$. Hint: compare the coefficients of $u^{1 - \ell_3^{-i}}$.
5. Show that a henselian defectless field has no proper immediate algebraic extension. Hint: the defect of a finite immediate extension of a henselian field is its degree.
6. Show that $u^{\ell_2^{-n}} \in h(F)$ for each $n$ in Example 14.9.22, and that $k(u, v, y_1, u^{\ell_2^{-n}} : n \ge 1) \subseteq h(F)$. Hint: Lemma 14.14.2 with $w = y_2$ and $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt 2$.
7. Show that the conclusion of Lemma 14.14.2 fails for $w = y_p$, $L = k(u, y_p)$, $\Gamma_0 = \mathbb{Z}$ and $a_1 = 1 - 1/p$, where only $d = p$ gives $da_1 \in \Gamma_0$. Hint: $y_p$ is separable over $k(u)$, so $h(L)$ is separable algebraic over $k(u)$, and $u^{1/p}$ is purely inseparable over $k(u)$ and not in $k(u)$.
8. In Theorem 14.14.13, part 1, show that $\nu(y_3 - E_n)$ has the largest element $1 - \ell_3^{-(n+1)}$, attained at the truncation $s_n$. Hint: this value is not in $\Gamma_{E_n}$.

### What this section does not prove

- It does not decide whether the pairs of Examples 14.9.20 and 14.9.22 lie in $\mathcal{D}_3$, and it does not prove local uniformization for them. The approximation type of $t$ over the field $E$ of Corollary 14.14.5 is unknown. Section 14.23 proves local uniformization for them given the open statement SK (Theorem 14.23.7), and Section 14.24 proves it without condition (Theorem 14.24.11).
- It does not prove kernel K3, K3.a, K3.b or K3.c, or any of the six statements of Definition 14.14.17. It does not prove Target T0.
- It gives no new class with local uniformization. Corollary 14.14.8 describes $\mathcal{D}_3$ in other words, and Proposition 14.14.19, part 3, gives pairs in $\mathcal{D}_3$.
- It does not answer Question 14.14.15, and it does not prove either statement of Remark 14.14.16. Section 14.15 studies statement 2, and it does not prove it either.
- It does not show that the class of K3.a$^{\mathrm{w}}$, K3.a$^{\mathrm{nf}}$, K3.b$^{\mathrm{w}}$, K3.b$^{\mathrm{nf}}$, K3.c$^{\mathrm{w}}$ or K3.c$^{\mathrm{nf}}$ is empty or not empty. Section 14.27 does not decide this either (Remarks 14.27.8 and 14.27.9).
- It does not show that each pair of K3 with a tame value group has the union base inside $h(F)$. It shows this for the test valuations only.
- In Lean, Definition 14.14.3, Lemma 14.14.6, Theorem 14.14.7 without the claim on the pseudo Cauchy sequences, Corollary 14.14.8, Lemma 14.14.9 on $H_G$, and Definition 14.14.17 and Proposition 14.14.18 for K3.a and K3.b are in `Singularity/Valuation/T0TestValuations.lean`. The other results of this section are not in Lean.

### Status

- Remark 14.14.1, Lemmas 14.14.6 and 14.14.10, Proposition 14.14.18 and Examples 14.14.21 to 14.14.23: elementary.
- Remarks 14.14.16 and 14.14.20: remarks. They add no claim beyond the cited results.
- Lemma 14.14.2, Proposition 14.14.4 and Corollary 14.14.5: proved here. Lemma 14.14.2 is the argument of Lemma 5.5.2, step (a).
- Theorem 14.14.7 and Corollary 14.14.8: proved here, given Lemmas 3.58.4 and 3.58.5, Theorem 4.2.6 and Lemma 14.9.4, part 2. Claims of local uniformization have the status of Lemma 14.9.4.
- Lemma 14.14.9, Proposition 14.14.11 and Corollary 14.14.12: proved here, given [EP, Theorem 3.2.15] and Lemma 3.58.4.
- Theorem 14.14.13: proved here, given the results above and Theorem 4.2.11. The claim M($E_n$) has the status of Theorem 3.48.7.
- Proposition 14.14.19: proved here, given Corollary 14.14.8.
- Definitions 14.14.3, 14.14.14 and 14.14.17: definitions. Question 14.14.15 and the six statements of Definition 14.14.17: open.
- No outside reading. The Lean status of each result is in its Lean line.

Good first targets for Lean are these. (a) The counting step of Proposition 14.14.11 in abstract form: if $D + 1$ automorphisms of $\Omega$ fix $E_0$, keep $\bar\nu$, and move $y$ to pairwise points at distance at most $\gamma$, then each $a$ of degree $D$ over $E_0$ has $\bar\nu(a - y) \le \gamma$. (b) Lemma 14.14.2, next to `Singularity.T2RationalSubfield.monomial_mem_of_isSupport`. (c) The claim of Theorem 14.14.7, part 2, on the pseudo Cauchy sequences in $E$. (d) The extension of $\sigma_\chi$ in Lemma 14.14.9 to $\Omega$.

### Notes and references

Twisting Hahn series by characters of the value group is a standard device. We give a complete proof of the form that we use, with the count of conjugates in Proposition 14.14.11. The obstruction of algebraic type and its link with defect go back to Kaplansky [Kap42, Theorem 3], in the form of Theorem 4.2.6, and the approximation types are those of [KV, Section 5] (Definition 3.58.2). The complete case is [KK09, Theorem 1.5], and the theorem on Abhyankar places is [KK05]. We did not search the literature for the type of $y_3$ over $k(u, y_1, y_2 + y_3)$. Remark 14.15.12 reports a search for statement 2 of Remark 14.14.16.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, through Theorem 4.2.6, in Theorem 14.14.7.
- [KV] F.-V. Kuhlmann and I. Vlahu, The relative approximation degree in valued function fields, Math. Z. 276 (2014), arXiv 1304.0200. Used: approximation types, through Definition 3.58.2.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Theorem 3.2.15 (conjugacy of extensions), in Lemma 14.14.9. Theorem 3.2.15 is the Conjugation Theorem for a normal extension, of finite or infinite degree, as Lemma 14.14.9 needs. We checked the number through sources that quote it, Fact 4 of arXiv 1801.00226 and arXiv 2409.04570, and not against the book.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), 428-453, arXiv math/0702856. Used: Theorem 1.5, through Theorem 13.8.5, for the complete case.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS (4) 38 (2005), 833-846. Used: for comparison only.
