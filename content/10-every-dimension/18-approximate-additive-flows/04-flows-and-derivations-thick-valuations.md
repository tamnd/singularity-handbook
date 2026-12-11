---
title: Flows and derivations; thick valuations
nodes: [SG0V10180H, SG0V10180J, SG0V10080D, SG0V10170R, SG0V10180K, SG0V10180M]
sources: [EP, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Flows and derivations; thick valuations

A Hasse-Schmidt map different from the identity has a first nonzero coefficient, and that coefficient is a derivation. If the map does not increase absolute values on a disc of radius $\Lambda$, the derivation is bounded by a power of $\Lambda^{-1}$. So a flow produces bounded derivations. Statement F asks for the converse at valuations where every derivation is bounded, the thick valuations of Definition 8.3.2. This section proves the first link, gives the equivalent forms of thickness that later chapters use, and computes the examples: divisorial valuations are thick, the arc valuation of Section 8.3 is not, the monomial valuation of E4 is, and so is the corank one point of Example 18.3.9, over every F-finite ground field. The section ends by recalling how the dichotomy of Chapter 17 divides the valuations between Part IV and Statement F.

Throughout, $K$ is a field of characteristic $p$ with a nontrivial rank one absolute value $|\cdot|$, and $\operatorname{Der}(K)$ is the $K$-vector space of absolute derivations $K \to K$ (Definition 3.3.1). The absolute value is trivial on $\mathbb F_p$, since every nonzero element of $\mathbb F_p$ is a root of unity. From Proposition 18.4.4 on, $K$ has a finite $p$-basis $B$, and $(\partial_b)_{b \in B}$ is the basis of $\operatorname{Der}(K)$ dual to $B$ (Corollary 18.2.6(c)). This holds for every function field over an F-finite field $k$, by Theorem 3.2.4(c).

### The leading coefficient

**Proposition 18.4.1 (the leading coefficient is a derivation).** Let $\theta \ne \mathrm{id}$ be a Hasse-Schmidt map of $K$ and $m_0 = \min\{m \ge 1 : \theta_m \ne 0\}$. Then:

(a) $\theta_{m_0}$ is a nonzero element of $\operatorname{Der}(K)$;

(b) if $r(\theta) > 0$, then $|\theta_{m_0}g| \le r(\theta)^{-m_0}|g|$ for all $g \in K$;

(c) if $\theta$ is iterative, $m_0$ is a power of $p$.

Node: SG0V10180H · Lean: `Singularity.HasseSchmidtMap.leadingDerivation_ne_zero`

Lean: the bound is `Singularity.HasseSchmidtMap.leadingDerivation_le` and the iterative case is `Singularity.HasseSchmidtMap.IsIterative.leadingIndex_eq_pow`.

*Proof.* (a) The map $\theta_{m_0}$ is additive. In the Leibniz formula
$$\theta_{m_0}(gh) = \sum_{i + j = m_0}\theta_i(g)\theta_j(h)$$
every term with $0 < i < m_0$ vanishes, since then also $0 < j < m_0$. The two remaining terms give $\theta_{m_0}(gh) = g\,\theta_{m_0}(h) + h\,\theta_{m_0}(g)$.

(b) Since $\theta \ne \mathrm{id}$, Lemma 18.3.3 gives $r(\theta) < \infty$, and $r(\theta)$ belongs to the set of Definition 18.3.2. So $|\theta_{m_0}g|\,r(\theta)^{m_0} \le |g|$.

(c) Write $m_0 = ap^e$ with $p \nmid a$, and suppose $a > 1$. Then $p^e$ and $m_0 - p^e$ lie strictly between $0$ and $m_0$, so $\theta_{p^e} = 0$, and the iteration rule gives
$$0 = \theta_{p^e}\circ\theta_{m_0 - p^e} = \binom{m_0}{p^e}\theta_{m_0}.$$
By Lucas' theorem (Section 18.1), $\binom{ap^e}{p^e} \equiv \binom a1 = a \not\equiv 0 \pmod p$, so $\theta_{m_0} = 0$, a contradiction. Hence $a = 1$. $\square$

The leading coefficient need not be $\theta_1$. The Frobenius twist of Lemma 18.3.8(a) kills $\theta_1$, and its leading coefficient sits at $p$ (Example 18.5.2). Without iterativity $m_0$ can be any integer: on $k(x)$, $k$ perfect, the Hasse-Schmidt map with $\theta(x) = x + t^2$ (Theorem 18.2.4) has $\theta(g) = g(x + t^2)$, so $\theta_1 = 0$ and $\theta_2 = d/dx$, and for $p$ odd $2$ is not a power of $p$.

**Corollary 18.4.2 (flows give bounded derivations).** Let $\theta$ be an approximate flow of radius $\Lambda$ on $K$, and let $m_0$ be its leading index. Then $D = \theta_{m_0}$ is a nonzero derivation of $K$ with $|Dg| < \Lambda^{-m_0}|g|$ for all $g \in K^\times$. If $\theta$ is iterative, $m_0$ is a power of $p$.

Node: SG0V10180J · Lean: `Singularity.IsApproximateFlow.leadingDerivation_spec`

Lean: `Singularity.IsApproximateFlow.leadingDerivation_spec`, with the bound `Singularity.IsApproximateFlow.leadingDerivation_lt`.

*Proof.* The identity fails (F3), so $\theta \ne \mathrm{id}$, and $m_0$ is defined. By Proposition 18.4.1, $D$ is a nonzero derivation, and (F1) at $m = m_0$ is the bound. The last claim is Proposition 18.4.1(c). $\square$

So an approximate flow gives one bounded derivation, with a bound fixed by its radius. Statement F asks for more than the converse of this: it assumes that every derivation is bounded, and asks for a flow.

### Thick valuations

**Definition 18.4.3 (bounded derivation, thick valuation).** A derivation $D \in \operatorname{Der}(K)$ is *bounded* if there is $C \ge 0$ with $|Dg| \le C|g|$ for all $g \in K$. The absolute value, or the valuation $v$ with $|\cdot| = e^{-v}$, is *thick* if every $D \in \operatorname{Der}(K)$ is bounded.

Node: SG0V10080D · Lean: `Singularity.IsAbsolutelyThick`

This is Definition 8.3.2, stated there for function fields. The derivations are absolute: over an F-finite field $k$ with $p$-basis $B_k$, $\operatorname{Der}(K)$ contains the derivations $\partial_b$, $b \in B_k$, that move the constants, and thickness asks that these be bounded too. Over a perfect field every derivation is $k$-linear, and thickness is the property "bounded derivations" of Definition 17.1.1 (Proposition 17.1.7). *Example:* divisorial valuations (Proposition 18.4.5). *Non-example:* the arc valuation (Example 18.4.6).

Thickness has several equivalent forms. One is a norm inequality for the expansion of an element in a $p$-basis, one says that a $p$-basis stays $p$-independent in the completion, and one says that the completion is separable. They are proved in Proposition 17.6.2(a), under the name absolute thickness (Definition 17.6.1, which is Definition 18.4.3 for a field with a finite $p$-basis). We restate them in the notation of this chapter, with one more form.

**Proposition 18.4.4 (forms of thickness).** Let $B$ be a finite $p$-basis of $K$, let $\hat K$ be the completion of $K$, and for $g \in K$ write $g = \sum_Ig_I^pB^I$, with $g_I \in K$ and $I$ running over the exponents with $0 \le I_b < p$ (Theorem 3.2.3(c)). The following are equivalent:

(i) $|\cdot|$ is thick;

(ii) the derivations $\partial_b$, $b \in B$, are bounded;

(iii) there is $C$ with $|g_I^pB^I| \le C|g|$ for all $g \in K$ and all $I$;

(iv) $B$ is $p$-independent in $\hat K$;

(v) $[\hat K : \hat K^p] = [K : K^p]$;

(vi) $K$ and $\hat K^p$ are linearly disjoint over $K^p$;

(vii) $\hat K/K$ is separable.

In addition $\hat K = K\hat K^p = \hat K^p[B]$ for every $|\cdot|$, thick or not.

Node: SG0V10170R · Lean: `Singularity.Monomialization.isAbsolutelyThick_tfae_completion`, `Singularity.Monomialization.Curve.isAbsolutelyThick_of_trdeg_eq_one`

Lean: the seven forms are equivalent by `Singularity.isThick_tfae_completion`, for a nontrivial absolute value and a finite $p$-basis $B$ of $K$ over a perfect subfield, for instance $\mathbb F_p$; form (vi) in terms of a basis of $K$ over $K^p$ is `Singularity.linearDisjoint_completion_iff`. Forms (i), (ii) and (iii), relative to a subfield $k$ with a finite $p$-basis of $K$ over $k$, are equivalent by `Singularity.isThick_tfae`, and the forms of Proposition 17.6.2(a) are `Singularity.Monomialization.isAbsolutelyThick_tfae_completion`. The last assertion, $\hat K = \hat K^p[B]$, is `Singularity.Monomialization.ValuedCompletion.span_pMonomial`.

*Proof.* In the numbering of Proposition 17.6.2(a), form (i) here is (vi) there, (ii) is (v), (v) is (ii), (vi) is (iii) and (vii) is (iv). Form (iii) here is (i) there: if $|g_I^pB^I| \le C|g|$, then $|\sum_Ic_I^pB^I| \ge C^{-1}\max_I|c_I^pB^I|$ for every family $(c_I)$ in $K$, because the $c_I$ are the components of the sum, and conversely. The proof of Proposition 17.6.2(a) shows that the monomials $B^I$ span $\hat K$ over $\hat K^p$, by the completeness of $\hat K^p$ and the density of $K$. So $\hat K = \hat K^p[B] \subseteq K\hat K^p$, which is the last assertion. By Definition 3.2.1, $B$ is $p$-independent in $\hat K$ exactly when the $p^{|B|}$ monomials $B^I$ are linearly independent over $\hat K^p$. Since they span $\hat K$, this happens exactly when $[\hat K : \hat K^p] = p^{|B|} = [K : K^p]$, so (iv) is equivalent to (v). $\square$

The last assertion is not a form of thickness: $\hat K = K\hat K^p$ holds for every rank one absolute value, while (vi) can fail (Example 18.4.6). Form (iii) is the one used to estimate a function through its $p$-th power components, and form (v) is the one used to decide thickness, because $\hat K$ is often known explicitly. Over a perfect field $k$ all seven forms are in Theorem 16.4.2: forms (i), (ii), (iv) and (v) here are (vi), (v), (iii) and (ii) there, form (iii) is Definition 16.4.1, which is (i) there, and forms (vi) and (vii) are (iv) there.

**Proposition 18.4.5 (divisorial valuations are thick).** Let $k$ be an F-finite field, $K/k$ a function field of transcendence degree $n \ge 1$, and $v$ a nontrivial valuation of $K$, trivial on $k$, with $s(v) = n - 1$. Then $v$ is discrete of rank one, and it is thick.

Node: SG0V10180K · Lean: `Singularity.Monomialization.Divisorial.discrete_rankOne_thick_of_residueTrdeg_add_one_eq`

Lean: the proposition, for $v$ with any value group, is `Singularity.Monomialization.Divisorial.discrete_rankOne_thick_of_residueTrdeg_add_one_eq`: $v$ is discrete, and it is equivalent to an absolutely thick valuation with values in the nonnegative reals. As in the proof, Abhyankar's inequality gives $\operatorname{rr}(v) = 1$, `Singularity.Monomialization.Divisorial.ratRank_eq_one_and_isAbhyankarValuation`, and $\Gamma_v \cong \mathbb Z$, `Singularity.Monomialization.Divisorial.nonempty_valueGroup_addEquiv_int`. For $v$ with values in the nonnegative reals, $v$ is discrete by `Singularity.Monomialization.Divisorial.exists_uniformizer_of_residueTrdeg_add_one_eq` and thick by `Singularity.Monomialization.Divisorial.isAbsolutelyThick_of_residueTrdeg_add_one_eq`, and the proof reduces to Proposition 17.6.2(b) over a subfield $E \supseteq k$ with $\operatorname{trdeg}_E K = 1$, generated by lifts of a transcendence basis of $\kappa_v$, in place of the completion. Also, in one big field $\Omega$ over a perfect field $k$, for a finitely generated subfield $L \subseteq \Omega$ with a nontrivial absolute value and $s(L) + 1 = \operatorname{trdeg}_k L$: the valuation is discrete of rank one, `Singularity.Monomialization.ratRank_eq_one_of_residueTrdeg_add_one_eq` and `Singularity.Monomialization.exists_absVal_zpow_of_residueTrdeg_add_one_eq`, and thick, `Singularity.Monomialization.isThickValuation_of_residueTrdeg_add_one_eq`, also as bounded derivations, `Singularity.Monomialization.hasBoundedDerivations_of_residueTrdeg_add_one_eq`.

*Proof.* Since $v$ is nontrivial, $\operatorname{rr}(v) \ge 1$, and Abhyankar's inequality (Theorem 4.3.2) gives $\operatorname{rr}(v) + n - 1 \le n$. So $\operatorname{rr}(v) = 1$ and equality holds, and by the equality case of Theorem 4.3.2, $\Gamma_v \cong \mathbb Z$ and $\kappa_v$ is finitely generated over $k$. Hence $v$ is discrete of rank one, and $\operatorname{pdeg}\kappa_v = (n - 1) + \operatorname{pdeg}k$ by Theorem 3.2.4(c), where $\operatorname{pdeg}$ is the $p$-degree, the size of a $p$-basis (Definition 3.2.1).

The completion $\hat{\mathcal O}$ of the valuation ring is a complete discrete valuation ring with residue field $\kappa_v$, a regular local ring of dimension $1$ containing $k$. By Cohen's theorem (Theorem 3.5.2(b), which is A.1.3 of Appendix A), $\hat{\mathcal O}$ is a power series ring over $\kappa_v$ in a uniformizer $\pi$, $\hat{\mathcal O} \cong \kappa_v[[\pi]]$, and $\hat K \cong \kappa_v((\pi))$. The proof of Proposition 17.6.2(b) shows that a $p$-basis of $\kappa_v$ together with $\pi$ is a $p$-basis of $\kappa_v((\pi))$. Therefore $[\hat K : \hat K^p] = p^{n + \operatorname{pdeg}k}$, and by Theorem 3.2.4(c) this is $[K : K^p]$. So form (v) of Proposition 18.4.4 holds. $\square$

For $n = 1$ every nontrivial valuation trivial on $k$ has $s(v) = 0 = n - 1$, and Proposition 18.4.5 is Proposition 17.6.2(b). For $n \ge 2$ it covers the divisorial valuations $\operatorname{ord}_E$ of Section 4.3. Over a perfect field Corollary 17.2.4 gives more: every valuation of corank $0$ is thick. A discrete valuation of positive corank can fail to be thick, and the next example is one.

### Examples

**Example 18.4.6 (a valuation that is not thick).** Let $k$ be an F-finite field and $s = \sum_{j \ge 1}x^{j!} \in k[[x]]$, with partial sums $s_N = \sum_{j \le N}x^{j!}$. The proof in Section 8.3 (after Definition 8.3.2) shows that $s$ is transcendental over $k(x)$; it uses only the degrees of the polynomials $F(x, s_N)$ and works over every field $k$. So $y \mapsto s$ embeds $K = k(x, y)$ into $k((x))$, and $v = \operatorname{ord}_x$ restricts to a discrete rank one valuation of $K$ with residue field $k$ and corank $1$.

The completion of $K$ is $k((x))$: it contains $k(x)$, which is dense in $k((x))$, and $k((x))$ is complete. By the proof of Proposition 17.6.2(b), applied to $\kappa = k$ and $\pi = x$, $[\hat K : \hat K^p] = p^{1 + \operatorname{pdeg}k}$, while $[K : K^p] = p^{2 + \operatorname{pdeg}k}$ by Theorem 3.2.4(a). So form (v) fails, and $v$ is not thick. Concretely, $\{x, y\}$ together with a $p$-basis of $k$ is a $p$-basis of $K$, and in $\hat K$ the element $y = s$ is a power series in $x$ over $k$, hence lies in $\hat K^p[x, B_k]$: the $p$-basis of $K$ becomes $p$-dependent. The derivation $\partial_y$ is unbounded: $\partial_y(y - s_N) = 1$ while $|y - s_N| = |s - s_N| = e^{-(N+1)!}$. Over a perfect field this is Example 17.2.5.

Lean: `Singularity.ArcPoint.not_isThick` and `Singularity.ArcPoint.not_isAbsolutelyThick`, through the unbounded derivation $\partial_y$ of form (ii) in place of the degree count; the transcendence of $s$ is `Singularity.ArcPoint.eval₂_ne_zero`.

Compare this with Example 18.3.9, where $\partial_y = \theta_1$ satisfies $|\partial_yg| < e|g|$. In both fields $y$ is transcendental over $k(x)$ and approximated by algebraic elements. Here the approximations $s_N$ converge to $y$; there the distance from $y$ to the algebraic closure of $k(x)$ is $e^{-1}$. The distance decides: by Theorem 17.1.6 a positive coordinate distance gives a bounded partial derivative, and by Proposition 17.2.2 a zero distance gives a terminal pair.

**Example 18.4.7 (the Abhyankar points of E4 are thick).** Let $k$ be perfect and $v$ the monomial valuation of E4 on $K = k(x, y)$, with $v(x) = 1$ and $v(y) = \sqrt 2$, so $|x| = e^{-1}$ and $|y| = e^{-\sqrt2}$. The value group is $\mathbb Z + \mathbb Z\sqrt 2$, and $\{x, y\}$ is a $p$-basis of $K$ (Proposition 3.2.5). Write $g = \sum_Ig_I^px^{I_1}y^{I_2}$ with $0 \le I_1, I_2 < p$. The nonzero terms have values
$$v(g_I^px^{I_1}y^{I_2}) = p\,v(g_I) + I_1 + I_2\sqrt2 \in (I_1 + p\mathbb Z) + (I_2 + p\mathbb Z)\sqrt2.$$
Since $1$ and $\sqrt2$ are linearly independent over $\mathbb Q$, two terms with $I \ne J$ have different values. So the term of least value dominates, $|g| = \max_I|g_I^px^{I_1}y^{I_2}|$, and form (iii) of Proposition 18.4.4 holds with $C = 1$. Over a perfect field thickness here also follows from Corollary 17.2.4, since E4 has corank $0$; the computation above shows it directly. The same argument applies to every Abhyankar valuation of $k(x_1, \dots, x_n)$ that is monomial in $x_1, \dots, x_n$ with values linearly independent over $\mathbb Q$.

Lean: the value group lies in $\mathbb Z + \mathbb Z\sqrt 2$ by `Singularity.MonomialPoint.exists_order_eq`, the term of least value dominates by `Singularity.MonomialPoint.le_monoValuation_sum`, and $v$ is thick by `Singularity.MonomialPoint.isAbsolutelyThick`. The last sentence is not in Lean.

**Example 18.4.8 (the corank one point is thick).** Let $k$ be an F-finite field with $p$-basis $B_k$, and let $K = k(x, y)$ be the field of Example 18.3.9, with $p$-basis $B = B_k \cup \{x, y\}$ and dual derivations $\partial_b$ ($b \in B_k$), $\partial_x$, $\partial_y$. Then for all $g \in K$
$$|\partial_yg| \le e|g|, \qquad |\partial_xg| \le e^{1 + 1/\ell_1}|g|, \qquad |\partial_bg| \le |g| \quad (b \in B_k).$$
So $K$ is thick, and since it is not Abhyankar (Example 18.3.9), it satisfies the hypotheses of Statement F, and the translation along $y$ is an approximate additive flow there.

Node: SG0V10180M · Lean: in parts, below

Lean: over an F-finite field $k$, $K$ is thick by `Singularity.CorankOne.isAbsolutelyThick_pointValuation`. The bounds for $\partial_y$ and $\partial_b$ are `Singularity.CorankOne.pointValuation_pBasisPartial_y_le` and `Singularity.CorankOne.pointValuation_pBasisPartial_const_le`, and $\partial_x$ is bounded by `Singularity.CorankOne.pointValuation_pBasisPartial_x_le`, with the constant $e^{1 + 1/\ell_1}$ by `Singularity.CorankOne.pointValuation_pBasisPartial_x_le_exp`, where the sequence of primes in Lean starts at $\ell_0$. That the valuation is not Abhyankar is `Singularity.CorankOne.not_isAbhyankarValuation_pointZariskiRiemann`: its corank is $1$ by `Singularity.CorankOne.valuationCorank_pointZariskiRiemann`, since $\operatorname{rr}(v) = 1$ by `Singularity.CorankOne.valuationRationalRank_pointValuation` and $s(v) = 0$ by `Singularity.CorankOne.valuationResidueTrdeg_pointZariskiRiemann`.

*Proof.* The derivation $\partial_y$ vanishes on $B_k \cup \{x\}$, hence on $k(x)$, and takes the value $1$ on $y$; so it is the first coefficient $\theta_1$ of the translation $\theta$ of Example 18.3.9, and Step 3 there gives $|\partial_yg| \le \mu_g|g| < e|g|$.

For $\partial_b$, $b \in B_k$, we use the Hahn field $H = k((x^{\mathbb Q}))$, which contains $K$. The derivation $\partial_b$ of $k$ dual to $B_k$ acts on coefficients: $\delta_b(\sum_qa_qx^q) = \sum_q\partial_b(a_q)x^q$. It is additive, and it is a derivation of $H$, because the coefficient of $x^q$ in a product $gh$ is the finite sum $\sum_{q_1 + q_2 = q}a_{q_1}b_{q_2}$ and $\partial_b$ satisfies the Leibniz rule on each term. The support of $\delta_b(h)$ is contained in that of $h$, so $|\delta_b(h)| \le |h|$. Restricted to $K$, $\delta_b$ is a derivation $K \to H$ with $\delta_b(b') = \partial_b(b')$ for $b' \in B_k$ and $\delta_b(x) = \delta_b(y) = 0$, since the coefficients of $x$ and $y$ lie in $\mathbb F_p$. The derivation $\partial_b : K \to K \subseteq H$ has the same values on $B$, so $\delta_b = \partial_b$ on $K$ by the uniqueness in Theorem 3.3.4(a), applied with $M = H$. Hence $|\partial_bg| \le |g|$.

For $\partial_x$ we use the Euler operator of Example 17.2.6(3). Let $\mathbb Z_{(p)}$ be the ring of rationals with denominator prime to $p$ and $q \mapsto \bar q$ the reduction $\mathbb Z_{(p)} \to \mathbb F_p$. The exponents $1$ and $q_m = 1 - 1/\ell_m$ lie in $\mathbb Z_{(p)}$, so $K$ lies in $H' = k((x^{\mathbb Z_{(p)}}))$. The map $E(\sum_qa_qx^q) = \sum_q\bar qa_qx^q$ is a derivation of $H'$ with $|E(h)| \le |h|$, by the same argument as for $\delta_b$, since $\bar q = \bar q_1 + \bar q_2$ when $q = q_1 + q_2$. It vanishes on $k$, and $E(x) = x$, $E(y) = y'$ with $y' = \sum_m\bar q_mx^{q_m}$, so $|y'| \le e^{-q_1}$. The derivations $E$ and $x\partial_x + y'\partial_y$ from $K$ to $H'$ agree on $B$, so they are equal by Theorem 3.3.4(a). Hence
$$|x|\,|\partial_xg| = |E(g) - y'\partial_yg| \le \max(|g|,\ e^{-q_1}\cdot e|g|) = e^{1/\ell_1}|g|,$$
since $e^{1 - q_1} = e^{1/\ell_1} > 1$. So $|\partial_xg| \le e^{1 + 1/\ell_1}|g|$. All derivations of the dual basis are bounded, and $K$ is thick by Proposition 18.4.4. $\square$

For perfect $k$ this is Example 17.2.6(3). The only new derivations over an imperfect $k$ are the $\partial_b$ for $b \in B_k$, and they are bounded by $1$ because the valuation is trivial on $k$ and $\partial_b$ acts on the coefficients of a Hahn series without changing its support.

### Where the dichotomy is proved

**Remark 18.4.9 (the division of labour).** Let $k$ be perfect and $v$ a rank one valuation of a function field $K/k$ of positive corank. Theorem 17.2.3 shows that if some derivation of $K$ is unbounded, then $K$ has a terminal pair, and Part IV then proceeds by the one variable step, whose wild cases use Statement O (Statement 16.5.6), which is proved in Lean, and assume [Statement X]{.unproved latex-cmd="hbwarn"} (Statement 16.6.4); Example 18.4.6 is of this kind, through Proposition 17.2.2. If all derivations are bounded, the valuation is thick, and Statement F asks for an approximate additive flow; Example 18.4.8 is of this kind. Statement T (Statement 17.2.9) asks for a terminal pair in this second case as well. In transcendence degree at most $3$ [it follows from monomial charts given by resolution theorems]{.unproved latex-cmd="hbwarn"} (Corollary 17.2.14, which uses A.7.1 to A.7.3 of Appendix A), and Remark 17.2.10 explains that in higher transcendence degree the only known approach to it is through Statement F. At Abhyankar valuations neither is needed: Statement M holds there over perfect fields (Theorem 13.4.5, through Theorem 13.4.3; in Lean `Singularity.Monomialization.monomializationRatRank_of_isAbhyankarValuation`), and the coordinates of a monomial chart carry exact translations (Example 18.5.1). Over an imperfect F-finite field the absolute derivations $\partial_b$, $b \in B_k$, enter, and Section 17.6 compares the two notions of boundedness. Question 8.4.3 asks how the three statements combine at a point of the link, and Chapter 19 studies Statement F.

The section has related flows to derivations in one direction: a flow gives a bounded derivation. The converse direction, from bounded derivations to a flow, is Statement F.
