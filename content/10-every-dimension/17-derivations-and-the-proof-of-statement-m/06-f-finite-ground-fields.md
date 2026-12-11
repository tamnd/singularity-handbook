---
title: F-finite ground fields
nodes: [SG0V10170Q, SG0V10170R, SG0V10170S, SG0V10170T]
sources: [BGR, Cut20, KK05]
status: drafted
drafted_by: writer
reviewed_by: []
---
## F-finite ground fields

Statement M is stated in Section 8.3 over F-finite fields, because the main theorem is about schemes of finite type over an F-finite field. Sections 17.1 to 17.5 assumed that $k$ is perfect. Over an imperfect F-finite field three things change. First, derivations over $k$ no longer see $p$-th powers: in Example 16.4.7, with $k_0 = \mathbb F_p(\lambda)$ and $l = k_0(x)$ with the $x$-adic valuation, every $k_0$-derivation of $l$ kills $\lambda$, and yet $\operatorname{dist}(\lambda, l^p) = 1$. Second, residue fields may be inseparable over $k$ (Exercise 17.8.16). Third, the normal form in corank $0$ of Chapter 13 uses a residue field that is separably generated over $k$. This section proves the case that reduces to perfect fields, and says what is open in the others.

In this section a valued field is a field $K$ with a valuation of rank one, written as an absolute value $|\cdot|$ as in the proof of Theorem 17.5.1; it is nonarchimedean, and $|a| = 1$ for $a \in \mathbb F_p^\times$, since $a^{p - 1} = 1$. As in Section 3.3, $\operatorname{Der}(K)$ is the $K$-vector space of all additive derivations $K \to K$, and for a subfield $k$ we write $\operatorname{Der}_k(K)$ for the derivations that vanish on $k$. Every derivation vanishes on $K^p$. If $K$ has a finite $p$-basis $x_1, \dots, x_r$, the dual derivations $\partial_1, \dots, \partial_r$ of Definition 3.3.2 form a basis of $\operatorname{Der}(K)$, and $D = \sum_iD(x_i)\partial_i$ for every $D \in \operatorname{Der}(K)$ (Theorem 3.3.4(a)). When $k$ is perfect, $\operatorname{Der}_k(K) = \operatorname{Der}(K)$ (Section 17.1). When $k$ is imperfect and $K/k$ is separable, a $p$-basis of $k$ is part of a $p$-basis of $K$ (Theorem 3.2.7), and the dual derivations along its elements do not vanish on $k$; so $\operatorname{Der}_k(K)$ is a proper subspace.

### Absolute thickness

**Definition 17.6.1 (absolute thickness).** Let $K$ be a valued field of characteristic $p$ with a finite $p$-basis. The valuation of $K$ is *absolutely thick* if every $D \in \operatorname{Der}(K)$ is bounded: there is $B \ge 0$ with $|Dg| \le B|g|$ for every $g \in K$.

Node: SG0V10170Q · Lean: `Singularity.IsAbsolutelyThick`

Lean: over a perfect subfield $k$ of $K$, thickness over $k$ is absolute thickness, `Singularity.Monomialization.isThick_iff_isAbsolutelyThick`.

If $k$ is perfect and $L$ is a function field in $\Omega$, then $\operatorname{Der}(L) = \operatorname{Der}_k(L)$, so $L$ is absolutely thick if and only if it has bounded derivations (Definition 17.1.1), that is, if and only if it is thick (Proposition 17.1.7). The arc valuation over $\mathbb F_p$ is not absolutely thick: $\partial_y$ is unbounded (Example 17.2.5). The field $l = \mathbb F_p(\lambda)(x)$ of Example 16.4.7 is absolutely thick, by Proposition 17.6.2(b) below, and here absolute derivations see what derivations over $k_0$ miss. The $p$-basis of $l$ is $\{\lambda, x\}$ (Theorem 3.2.4(a)), and the absolute derivation $\partial_\lambda$ satisfies $|\partial_\lambda g| \le |g|$ for all $g \in l$ (Exercise 17.8.19) and $|\partial_\lambda\lambda| = 1 = \operatorname{dist}(\lambda, l^p)$.

**Proposition 17.6.2 (forms and examples of absolute thickness).** (a) Let $K$ be a valued field of characteristic $p$ with a finite $p$-basis $x_1, \dots, x_r$, completion $\hat K$ and dual derivations $\partial_1, \dots, \partial_r$. For $\alpha \in \{0, \dots, p - 1\}^r$ put $x^\alpha = \prod_ix_i^{\alpha_i}$. The following are equivalent:

(i) there is $C > 0$ with $\lvert\sum_\alpha c_\alpha^px^\alpha\rvert \ge C\max_\alpha|c_\alpha^px^\alpha|$ for every family $(c_\alpha)$ in $K$;

(ii) $[\hat K : \hat K^p] = [K : K^p]$;

(iii) the multiplication map $K \otimes_{K^p}\hat K^p \to \hat K$ is injective;

(iv) $\hat K/K$ is separable;

(v) $\partial_1, \dots, \partial_r$ are bounded;

(vi) the valuation of $K$ is absolutely thick.

In particular condition (i) does not depend on the $p$-basis.

(b) Let $k$ be an F-finite field and $K/k$ a function field of transcendence degree $1$. Every valuation of $K$ of rank one that is trivial on $k$ is absolutely thick.

Node: SG0V10170R · Lean: `Singularity.Monomialization.isAbsolutelyThick_tfae_completion`, `Singularity.Monomialization.Curve.isAbsolutelyThick_of_trdeg_eq_one`

Lean: part (a), all six forms, is `Singularity.Monomialization.isAbsolutelyThick_tfae_completion`, for a finite $p$-basis of $K$ over a perfect subfield such as $\mathbb F_p$. Forms (i), (v) and (vi) are also `Singularity.Monomialization.isAbsolutelyThick_tfae`, and relative to any subfield `Singularity.isThick_tfae`. Part (b) is `Singularity.Monomialization.Curve.isAbsolutelyThick_of_trdeg_eq_one`, through form (i) with $C = 1$ for the $p$-basis made of a uniformizer and lifts of a $p$-basis of the residue field, where the proof below goes through the completion and form (ii).

For perfect $k$, part (a) is Theorem 16.4.2 for function fields over $k$, and part (b) is the case of transcendence degree $1$ of Proposition 16.4.3. Over imperfect $k$ the forms (v) and (vi) must be read with the absolute $p$-basis and absolute derivations; with derivations over $k$ they would say less.

*Idea of the proof.* In (a) the operators $x_i\partial_i$ act on the term $c_\alpha^px^\alpha$ as multiplication by $\alpha_i$, so a polynomial in them extracts each term, and bounded derivations bound the terms. The forms (ii) and (iii) say that the monomials $x^\alpha$ stay a basis over the completion, and the equivalence of norms on a finite dimensional space over a complete field connects this with (i). In (b) the valuation is discrete, Cohen's theorem writes the completion as a field of Laurent series, and the $p$-degrees agree.

*Proof.* (a) By Theorem 3.2.3(c) the monomials $x^\alpha$ form a basis of $K$ over $K^p$, so every $g \in K$ is $g = \sum_\alpha c_\alpha^px^\alpha$ with unique $c_\alpha \in K$, and $[K : K^p] = p^r$. Note that $C \le 1$ in (i), as one sees from $g = 1$.

*(i) implies (v).* We have $\partial_i(c_\alpha^px^\alpha) = \alpha_ic_\alpha^px^\alpha/x_i$, with $|\alpha_i| \le 1$. So $|\partial_ig| \le |x_i|^{-1}\max_\alpha|c_\alpha^px^\alpha| \le C^{-1}|x_i|^{-1}|g|$.

*(v) and (vi) are equivalent.* The $\partial_i$ lie in $\operatorname{Der}(K)$, so (vi) implies (v). If $|\partial_ig| \le B_i|g|$ for all $i$ and $g$, then every $D = \sum_iD(x_i)\partial_i$ satisfies $|Dg| \le \max_i|D(x_i)|B_i\cdot|g|$.

*(v) implies (i).* Let $|\partial_ig| \le B_i|g|$ and put $\theta_i = x_i\partial_i$ and $\beta_i = \max(1, B_i|x_i|)$, so that $|\theta_ig| \le \beta_i|g|$. Since $\theta_i(c^px^\alpha) = \alpha_ic^px^\alpha$, with $\alpha_i$ read in $\mathbb F_p$, the operators $\theta_1, \dots, \theta_r$ commute, and $\theta_i$ acts on the term of index $\alpha$ by the scalar $\alpha_i$. For $a \in \mathbb F_p$ let $\lambda_a = \prod_{b \in \mathbb F_p, b \ne a}(X - b)/(a - b) \in \mathbb F_p[X]$, so that $\lambda_a(a) = 1$ and $\lambda_a(b) = 0$ for $b \ne a$. Then
$$\prod_{i = 1}^r\lambda_{\alpha_i}(\theta_i)\,g = c_\alpha^px^\alpha.$$
Each factor $(\theta_i - b)/(a - b)$ multiplies absolute values by at most $\beta_i$, because $|a - b| = 1$ and $|b| \le 1$. Hence $|c_\alpha^px^\alpha| \le \prod_i\beta_i^{p - 1}|g|$, which is (i) with $C = \prod_i\beta_i^{-(p - 1)}$.

*(iii) and (iv) are equivalent.* By Definition 3.2.2, $\hat K/K$ is separable if and only if $K$ and $\hat K^p$ are linearly disjoint over $K^p$, that is, if and only if the map in (iii) is injective.

*The monomials span $\hat K$ over $\hat K^p$.* The field $\hat K^p$ is complete, since $|c^p| = |c|^p$ makes the Frobenius $\hat K \to \hat K^p$ a bijection that carries Cauchy sequences to Cauchy sequences in both directions. Let $W$ be the $\hat K^p$-subspace of $\hat K$ spanned by the $x^\alpha$. It has finite dimension over the complete field $\hat K^p$, so it is complete for $|\cdot|$ [BGR, Section 2.3.3] and hence closed in $\hat K$. It contains $K = \sum_\alpha K^px^\alpha$, which is dense. So $W = \hat K$.

*(ii) and (iii) are equivalent.* The space $K \otimes_{K^p}\hat K^p$ has the basis $x^\alpha \otimes 1$ over $\hat K^p$, and the map in (iii) sends it to the family $(x^\alpha)$; so (iii) says that the $x^\alpha$ are linearly independent over $\hat K^p$. Since they span $\hat K$, this holds if and only if $[\hat K : \hat K^p] = p^r = [K : K^p]$.

*(ii) implies (i).* By the previous step the $x^\alpha$ form a basis of $\hat K$ over $\hat K^p$. For $z = \sum_\alpha d_\alpha^px^\alpha$ with $d_\alpha \in \hat K$ put $\lVert z\rVert = \max_\alpha|d_\alpha^px^\alpha|$. This is a norm on the $\hat K^p$-vector space $\hat K$, as is $|\cdot|$. All norms on a finite dimensional vector space over a complete valued field are equivalent [BGR, Section 2.3.3], so there is $C > 0$ with $|z| \ge C\lVert z\rVert$ for all $z \in \hat K$. For $z \in K$ the coefficients $d_\alpha$ are the $c_\alpha$, by uniqueness, and this is (i).

*(i) implies (iii).* Suppose $\sum_\alpha d_\alpha^px^\alpha = 0$ with $d_\alpha \in \hat K$ not all $0$, and let $M = \max_\alpha|d_\alpha^px^\alpha| > 0$. Since $K$ is dense in $\hat K$, there are $c_\alpha \in K$ with $|c_\alpha - d_\alpha|^p|x^\alpha| < CM$ for all $\alpha$. Put $g = \sum_\alpha c_\alpha^px^\alpha = \sum_\alpha(c_\alpha - d_\alpha)^px^\alpha$. Then $|g| < CM$. For an index $\alpha$ with $|d_\alpha^px^\alpha| = M$ we have $|c_\alpha^px^\alpha| = M$, because $|(c_\alpha^p - d_\alpha^p)x^\alpha| < CM \le M$. So $\max_\alpha|c_\alpha^px^\alpha| \ge M$, and (i) gives $|g| \ge CM$, a contradiction. So the $x^\alpha$ are independent over $\hat K^p$, which is (iii).

These steps prove that (i), (v) and (vi) are equivalent, that (ii), (iii) and (iv) are equivalent, and that (i) implies (iii) and (ii) implies (i). Since (vi) does not mention the $p$-basis, neither does (i).

(b) *The valuation is discrete with residue field finite over $k$.* Let $v$ be the valuation, $\mathcal O$ its ring and $\kappa$ its residue field. Since $v$ is not trivial, there is $t \in K$ with $|t| < 1$. Then $t$ is transcendental over $k$: if $t^m + a_1t^{m-1} + \dots + a_m = 0$ were its minimal equation over $k$, then $a_m \ne 0$, so $|a_m| = 1$, while all other terms have absolute value less than $1$. So $K/k(t)$ is finite. The ring $\mathcal O \cap k(t)$ is a valuation ring of $k(t)$ containing $k[t]$, and its maximal ideal meets $k[t]$ in a prime ideal containing $t$, that is, in $tk[t]$. So $\mathcal O \cap k(t)$ contains the discrete valuation ring $k[t]_{(t)}$, and it is not $k(t)$, since $t^{-1} \notin \mathcal O$. The valuation rings of $k(t)$ containing $k[t]_{(t)}$ are its localizations at prime ideals (Proposition 4.1.4(d)), so $\mathcal O \cap k(t) = k[t]_{(t)}$, with value group $\mathbb Zv(t)$ and residue field $k$. By the fundamental inequality (Theorem 4.4.3), the index $e = (\Gamma_v : \mathbb Zv(t))$ and the degree $f = [\kappa : k]$ satisfy $ef \le [K : k(t)]$. So $e\Gamma_v \subseteq \mathbb Zv(t)$, and $\Gamma_v$ is a subgroup of the cyclic group $\mathbb Z\,v(t)/e$, hence cyclic: $v$ is discrete. And $\kappa$ is finite over $k$.

*The completion.* Let $\pi \in K$ be a uniformizer. The completion $\hat{\mathcal O}$ is a complete discrete valuation ring with uniformizer $\pi$ and residue field $\kappa$, and $\hat K$ is its fraction field. It contains the field $k$ and is regular of dimension $1$, so by Cohen's theorem (Theorem 3.5.2(b)) $\hat{\mathcal O} \cong \kappa[[X]]$ with $X \mapsto \pi$, and $\hat K \cong \kappa((\pi))$.

*The $p$-degrees.* Let $\delta = \operatorname{pdeg}k$. Since $\kappa/k$ is finite, $\operatorname{pdeg}\kappa = \delta$ (Theorem 3.2.4(b)); let $b$ be a $p$-basis of $\kappa$. We claim that $b \cup \{\pi\}$ is a $p$-basis of $\kappa((\pi))$. Every Laurent series is $\sum_na_n\pi^n$, and writing $n = pm + i$ with $0 \le i < p$ and $a_n = \sum_\beta e_{n,\beta}^pb^\beta$ with $e_{n,\beta} \in \kappa$, it equals
$$\sum_{0 \le i < p}\ \sum_\beta\Big(\sum_me_{pm+i,\beta}\pi^m\Big)^pb^\beta\pi^i,$$
which proves spanning. If $\sum_{i,\beta}h_{i,\beta}^pb^\beta\pi^i = 0$ with $h_{i,\beta} \in \kappa((\pi))$, the coefficient of $\pi^{pm + i}$ is $\sum_\beta h_{i,\beta,m}^pb^\beta = 0$, where $h_{i,\beta,m}$ is the coefficient of $\pi^m$ in $h_{i,\beta}$; by $p$-independence of $b$ all $h_{i,\beta,m}$ vanish. So $[\hat K : \hat K^p] = p^{\delta + 1}$. On the other hand $K$ is F-finite with $\operatorname{pdeg}K = 1 + \delta$ by Theorem 3.2.4(c), so $[K : K^p] = p^{\delta + 1}$. Form (ii) of part (a) holds, and the valuation is absolutely thick. $\square$

Part (b) does not extend to transcendence degree $2$: the arc valuation over $\mathbb F_p$ is a counterexample. Over an imperfect $k$, an absolutely thick valuation has bounded derivations over $k$, since $\operatorname{Der}_k(K) \subseteq \operatorname{Der}(K)$. We do not use the converse. Absolute thickness is the notion that controls $p$-th powers, as Example 16.4.7 shows.

### Fields of finite type over a perfect field

A field finitely generated over a perfect field $F$ is F-finite, with $p$-degree equal to its transcendence degree over $F$ (Theorem 3.2.4(c)). For such fields Statement M follows from Statement M over $F$, at the price of a shift in transcendence degree.

**Theorem 17.6.3 (the shift).** Let $F$ be a perfect field, $k \supseteq F$ a field finitely generated over $F$ with $\operatorname{trdeg}_Fk = e$, and $n \ge 0$. If $\mathrm M_{n+e}(F)$ holds, then $\mathrm M_n(k)$ holds.

Node: SG0V10170S · Lean: `Singularity.Monomialization.monomializationRatRank_shift`

Lean: `Singularity.Monomialization.monomializationRatRank_shift`, in the form of the book (`Singularity.RankOneMonomializationRatRankOver`), for every field $F$, with Statement M over $F$ in transcendence degree $n + e$ as its hypothesis; the proof, for any property of the local ring at the centre, is `Singularity.Monomialization.exists_centerLocalRing_shift`, and the weaker form is `Singularity.Monomialization.monomialization_shift`.

*Proof.* Let $K/k$ be a function field with $\operatorname{trdeg}_kK \le n$, $V$ a valuation ring of $K$ of rank one with $k \subseteq V$, $A \subseteq V$ an affine model of $K/k$, and $\Psi \subseteq K^\times$ finite.

*Step 1: the field over $F$.* The field $K$ is finitely generated over $F$, by generators of $k$ over $F$ together with generators of $K$ over $k$, and $\operatorname{trdeg}_FK = \operatorname{trdeg}_kK + e \le n + e$. The ring $V$ contains $F$. The rational rank $r = \operatorname{rr}(V)$ depends only on $V$.

*Step 2: a model over $F$.* Write $k = F(c_1, \dots, c_s)$ with $c_i \in k$, so that $k$ is the fraction field of $F[c_1, \dots, c_s]$, and $A = k[a_1, \dots, a_m]$. Put $A_0 = F[c_1, \dots, c_s, a_1, \dots, a_m]$. It is a finitely generated $F$-algebra, and $A_0 \subseteq V$, because $k \subseteq V$ and $A \subseteq V$. Its fraction field contains $F(c) = k$ and the $a_j$, hence $A$, hence $K$. So $A_0$ is an affine model of $K/F$.

*Step 3: Statement M over $F$.* By $\mathrm M_{n+e}(F)$, applied to $K/F$, $V$, $A_0$ and $\Psi$, there are an affine model $B_0 \subseteq V$ of $K/F$ with $A_0 \subseteq B_0$ and a regular system of parameters $x_1, \dots, x_d$ of the regular local ring $(B_0)_{P_0}$, where $P_0 = \mathfrak m_V \cap B_0$, such that every $\psi \in \Psi$ is a unit of $(B_0)_{P_0}$ times a Laurent monomial in $x_1, \dots, x_r$.

*Step 4: the model over $k$.* Put $B = k[B_0]$, the subring of $K$ generated by $k$ and $B_0$. It is generated over $k$ by generators of $B_0$ over $F$, so it is a finitely generated $k$-algebra. It contains $A = k[a]$, since $a_j \in A_0 \subseteq B_0$, so its fraction field is $K$, and $B \subseteq V$. So $B$ is an affine model of $K/k$ containing $A$. We claim $B \subseteq (B_0)_{P_0}$. It suffices to show $k \subseteq (B_0)_{P_0}$. Let $\lambda \in k^\times$, and write $\lambda = u/w$ with $u, w \in F[c] \subseteq B_0$ and $w \ne 0$. Since $k$ is a field contained in $V$, $w$ is a unit of $V$, so $w \notin \mathfrak m_V$ and $w \notin P_0$. Hence $\lambda \in (B_0)_{P_0}$.

*Step 5: the local rings agree.* Let $Q = \mathfrak m_V \cap B$ be the centre of $V$ on $B$. Then $Q \cap B_0 = P_0$, so every element of $B_0 \setminus P_0$ lies in $B \setminus Q$, and $(B_0)_{P_0} \subseteq B_Q$. Conversely, $(B_0)_{P_0} \subseteq V$, and its maximal ideal $P_0(B_0)_{P_0}$ is contained in $\mathfrak m_V$; since $\mathfrak m_V \cap (B_0)_{P_0}$ is a proper ideal containing the maximal ideal, the two are equal. An element $b \in B \setminus Q$ lies in $(B_0)_{P_0}$ by Step 4 and not in $\mathfrak m_V$, so it is a unit of $(B_0)_{P_0}$. Hence $B_Q \subseteq (B_0)_{P_0}$, and $B_Q = (B_0)_{P_0}$. This local ring is regular with the regular system of parameters $x_1, \dots, x_d$, and every $\psi \in \Psi$ is a unit times a Laurent monomial in $x_1, \dots, x_r$. This is the conclusion of $\mathrm M_n(k)$. $\square$

The perfectness of $F$ is used only through $\mathrm M_{n+e}(F)$, and the F-finiteness of $k$ is automatic. The shift moves the transcendence degree by $e$: Statement M over $k$ for function fields of transcendence degree $n$ needs Statement M over $F$ in transcendence degree $n + e$. A form of Theorem 17.5.1 for a single transcendence degree $N$ (Exercise 17.8.13) therefore gives Statement M over $k$ only in transcendence degree $N - e$. For $e = 0$ the field $k$ is finite over $F$, hence perfect, and the theorem passes Statement M to finite extensions of $F$ (Exercise 17.8.24).

**Corollary 17.6.4 (Statement M over fields of finite type over a perfect field).** Let $k$ be a field finitely generated over a perfect field $F$. Assume, for $F$ and its field $\Omega$, Statement X in every transcendence degree and Statement T, as in Theorem 17.5.1. Then Statement M holds over $k$: $\mathrm M_n(k)$ holds for every $n \ge 0$.

Node: SG0V10170T · Lean: `Singularity.Monomialization.monomializationRatRank_of_finiteType_over_perfect_of_statementT`

Lean: `Singularity.Monomialization.monomializationRatRank_of_finiteType_over_perfect_of_statementT`, for one $n$, in the form of the book (`Singularity.RankOneMonomializationRatRankOver`), from Statement X over every perfect field of characteristic $p$ and Statement T over $F$, with Statement O over the perfect field $F$ of characteristic $p$ from `Singularity.Monomialization.statementO_of_perfect`, and with no other hypothesis. The formal statement takes Statement X over every perfect field of characteristic $p$ as a hypothesis, which Lean proves as `Singularity.Monomialization.statementX_of_perfect`; so Statement X stays among the hypotheses of the corollary. With Statement O as a hypothesis it is `Singularity.Monomialization.monomializationRatRank_of_finiteType_over_perfect`, and the weaker form is `Singularity.Monomialization.monomialization_of_finiteType_over_perfect`.

*Proof.* Let $e = \operatorname{trdeg}_Fk$ and $n \ge 0$. Theorem 17.5.1 gives $\mathrm M_{n+e}(F)$, and Theorem 17.6.3 gives $\mathrm M_n(k)$. $\square$

The fields of the corollary include every field finitely generated over $\mathbb F_p$, such as $\mathbb F_p(\lambda_1, \dots, \lambda_s)$, and every function field over a finite field. Statement M with $\Psi = \emptyset$ gives local uniformization of rank one valuations over such $k$, as in Corollary 17.5.2(a).

### Worked example: the shift over the field of Example 16.4.7

Let $p$ be any prime, $F = \mathbb F_p$, $k = \mathbb F_p(\lambda)$, so $e = 1$, and $K = k(x)$ with the $x$-adic valuation. Take $A = k[x]$ and $\Psi = \{x + \lambda x^2\}$. We follow the proof of Theorem 17.6.3.

*Step 1.* $K = \mathbb F_p(\lambda, x)$ has transcendence degree $2$ over $\mathbb F_p$. The valuation has value group $\mathbb Z$ and residue field $\mathbb F_p(\lambda)$, of transcendence degree $1$ over $\mathbb F_p$. So over $\mathbb F_p$ it is a divisorial valuation: $\operatorname{rr} = 1$, $s = 1$ and corank $0$.

*Step 2.* With $c_1 = \lambda$ and $a_1 = x$, the model is $A_0 = \mathbb F_p[\lambda, x]$. A polynomial $f(\lambda, x)$ has positive value if and only if $f(\lambda, 0) = 0$, since $f(\lambda, 0) \in k$ is a unit of $V$ otherwise. So the centre is $P_0 = x\mathbb F_p[\lambda, x]$.

*Step 3.* Here Statement M over $\mathbb F_p$ is not needed, as one can take $B_0 = A_0$. The local ring $\mathbb F_p[\lambda, x]_{(x)}$ is the localization of a factorial ring at the height one prime $(x)$, a discrete valuation ring with parameter $x$, and $x + \lambda x^2 = x(1 + \lambda x)$ with $1 + \lambda x \notin (x)$. So the element of $\Psi$ is a unit times $x$.

*Step 4.* $B = k[B_0] = k[x]$, with $Q = xk[x]$. Both $B_Q = k[x]_{(x)}$ and $(B_0)_{P_0} = \mathbb F_p[\lambda, x]_{(x)}$ are the ring of quotients $f/g$ with $f, g \in \mathbb F_p[\lambda, x]$ and $x \nmid g$: an element of $k[x]$ not divisible by $x$ becomes, after clearing the denominators in $\mathbb F_p[\lambda]$, an element of $\mathbb F_p[\lambda, x]$ not divisible by $x$. So $B_Q = (B_0)_{P_0}$, and $x + \lambda x^2$ is a unit times the parameter $x$ in it.

Compare Example 16.4.7, on the same field. There the $p$-th power criterion of Theorem 16.4.6 failed over $k$ at $a = \lambda$, because $\lambda$ is a constant for every derivation over $k$. The shift never uses derivations over $k$. It works over $\mathbb F_p$, where $\lambda$ and $x$ form a $p$-basis of $K$ and the absolute derivation $\partial_\lambda$ sees $\lambda$; by Proposition 17.6.2(b) the valuation is absolutely thick.

### What is open

**Remark 17.6.5 (what is open over other F-finite fields).** The field $\mathbb F_p((t))$ is F-finite with $p$-basis $\{t\}$, but it is not finitely generated over any perfect subfield. A perfect subfield lies in $\bigcap_m\mathbb F_p((t))^{p^m} = \bigcap_m\mathbb F_p((t^{p^m}))$, which is $\mathbb F_p$, since a series in $t^{p^m}$ for every $m$ is a constant; and $\mathbb F_p((t))$ is uncountable, while a field finitely generated over $\mathbb F_p$ is countable (Exercise 17.8.15). So Theorem 17.6.3 does not reach it. A direct proof of Statement M over an F-finite field $k$ that is not of this kind would need the following.

(a) *Corank $0$ over imperfect $k$.* The normal form for Abhyankar valuations in Chapter 13 uses a residue field that is separably generated over $k$, as does the theorem of Knaf and Kuhlmann [KK05] (Theorem 4.3.3). [Cutkosky proves local uniformization of Abhyankar valuations with no separability condition]{.unproved latex-cmd="hbwarn"} [Cut20, Theorem 1.3]; the form of Statement M, in which a finite set $\Psi$ becomes monomial, is not derived from it here.

(b) *Charts.* The toric and Gauss charts of Chapters 13 and 15 would have to be set up with relative $p$-bases of residue fields that are inseparable over $k$.

(c) *The $p$-th power criterion.* An absolute form of Theorem 16.4.6, with log-derivations along an absolute $p$-basis, and of the exchange of Section 16.6.

(d) *The dichotomy.* Over imperfect $k$, $\operatorname{Der}(L) \supsetneq \operatorname{Der}_k(L)$. The extra derivations, along a $p$-basis of $k$, move elements of $k$, so a terminal pair produced from a zero coordinate distance along them need not be defined over $k$.

So Statement M over a general F-finite field remains a Statement after this Part. Chapter 25 records it as Question 25.2.4.

Lean: with Statements X and T over every perfect field of characteristic $p$, a positive answer to Question 25.2.4 (`Singularity.QuestionMonomializationFFinite`) gives Statement M over every F-finite field of characteristic $p$, `Singularity.Monomialization.rankOneMonomializationFFiniteInDim_of_question_of_statementT`, which obtains Statement O over a perfect field of characteristic $p$ from `Singularity.Monomialization.statementO_of_perfect`. A field finitely generated over a perfect subfield is covered by Corollary 17.6.4, in the form `Singularity.Monomialization.monomializationRatRank_of_isFunctionField_of_perfect`, and every other F-finite field by the question. The field $\mathbb F_p((t))$ of Remark 17.6.5 is F-finite and not finitely generated over any perfect subfield, `Singularity.Monomialization.LaurentExample.isFFiniteField_and_not_isFunctionField`, proved with the order of a Laurent series, and a positive answer gives Statement M over it, `Singularity.Monomialization.LaurentExample.monomializationRatRank_of_question`.

The examples of this section are summarized by the field $l = \mathbb F_p(\lambda)(x)$. Over $k_0 = \mathbb F_p(\lambda)$ it defeats the $p$-th power criterion with derivations over $k_0$ (Example 16.4.7); it is absolutely thick (Proposition 17.6.2(b)); and Statement M holds for it by the shift, with the chart computed above.
