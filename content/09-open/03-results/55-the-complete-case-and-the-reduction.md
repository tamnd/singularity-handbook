---
title: The complete case and the reduction to one immediate element
nodes: []
sources: [KK09, Kuh10, Kuh10b, Kuh-book, Har, Mat, Abh56s]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The complete case and the reduction to one immediate element

This section reports the fifty-fifth research result. It studies the fields of the Setting of Section 3.50 through their value groups. Let $k$ be an algebraically closed field of characteristic $p > 0$, and let $(F, \nu)$ be a valued function field over $k$ with $\operatorname{trdeg}_kF = m + 1$, a valuation of rank one, a value group $\Gamma_F$ of rational rank $m$, and the residue field $k$. Proposition 3.55.3 treats the complete case. Let $x_1, \dots, x_m$ have values that are linearly independent over $\mathbb{Q}$, and let $t$ be a limit of elements of $k(x)$. If $F$ is a finite separable extension of $k(x, t)$ and $F/k(x)$ is immediate, then $F$ lies in the henselization of $k(x, t)$, and M($F$) holds. This is a case of a theorem of Knaf and Kuhlmann [KK09, Theorem 1.5]. We give a short proof with the tools of the handbook. Proposition 3.55.7 is the reduction. If $\Gamma_F$ is finitely generated, then $F$ is a finite separable immediate extension of a field $k(x, t)$, because elements whose values are independent modulo $p\Gamma_F$ are $p$-independent (Lemma 3.55.4). So for a finitely generated value group there are two cases (Corollary 3.55.8). Either $t$ has the distance $\infty$ to $k(x)$, and then M($F$) holds, or $t$ has a finite distance, and then $k(x, t)$ is the base of Section 3.53. For a value group that is not finitely generated, with $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F = m$, Propositions 3.55.16 and 3.55.19 give the complete case over an infinite union $K_\infty$ of monomial fields. The section does not prove that each field of the Setting with a finitely generated value group has the property M. It does not prove local uniformization in characteristic $p$ in dimension 4 or more.

### The idea

Let $K_0 = k(x)$ have a monomial valuation, and let $N$ be a henselian field in which $K_0$ is dense. Let $\alpha$ be separable algebraic over $N$, with the minimal polynomial $f$. We approximate the coefficients of $f$ by elements of $K_0$. The new polynomial $g$ has a root $\beta$ near $\alpha$, by the continuity of roots, and Krasner's lemma gives $N(\alpha) = N(\beta)$. The element $\beta$ is algebraic over $K_0$. If $N(\alpha)$ is immediate over $K_0$, then the extension of the henselization $K_0^h$ by $\beta$ is immediate too. But $K_0^h$ is algebraically maximal (Volume 5, Corollary 4.5.6). So $\beta \in K_0^h \subseteq N$, and $\alpha \in N$. This is the complete case: a henselian field in which $K_0$ is dense has no proper finite separable extension that is immediate over $K_0$.

The reduction uses $p$-bases. Let $x_1, \dots, x_m$ have values that are independent modulo $p\Gamma_F$. In a sum $\sum_e a_e^px^e$ the nonzero terms have values in different classes modulo $p\Gamma_F$, so the sum is not $0$. So the $x_i$ are $p$-independent. A $p$-basis of $F$ is a separating transcendence basis, so $F$ is a finite separable extension of $k(x, t)$ for an element $t$. If the values of the $x_i$ are a basis of $\Gamma_F$, then $k(x)$ already has the full value group, and all the extensions are immediate.

If $\Gamma_F$ is not finitely generated, then $k(x)$ is too small. When $\Gamma_F/p\Gamma_F$ has dimension $m$, the group $\Gamma_F$ is a union of free groups $\Gamma_i$ whose indices over each other are prime to $p$. Then $F^h$ contains monomials $x^\gamma$ for all $\gamma \in \Gamma_F$, by roots of units. The union $K_\infty$ of the henselizations of the fields $k(x^{\Gamma_i})$ is a tame extension of $k(x)^h$, so a theorem of Kuhlmann shows that it is again algebraically maximal. The Krasner argument then works over $K_\infty$. One more step brings us back to a field $k(x, t')$ with $t' \in F$. The value group of $k(x, t)$ is read off from the support of $t$ as a series, and a perturbation $t + \epsilon^pw$ makes the support large enough.

### Setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$, and $m \ge 1$. All valuations are trivial on $k$, and their values are real numbers. We use the Setting of Section 3.50, the property M (Definition 3.45.3), Proposition 3.50.7, and the facts (a), (b) and (c) of Section 3.45 on henselizations and on Krasner's lemma. For a subfield $E_1$ of a henselian valued field $H$ we write $h_H(E_1)$ for the henselization of $E_1$ inside $H$, as in Section 3.52, and we use Lemma 3.52.1. For a valued field $L$ we write $\Gamma_L$ for its value group, $\mathcal{O}_L$ for its valuation ring and $\mathfrak{m}_L$ for the maximal ideal of $\mathcal{O}_L$. An extension $L'/L$ of valued fields is *immediate* if $\Gamma_{L'} = \Gamma_L$ and the residue fields are equal. A valued field is *algebraically maximal* if it has no proper immediate algebraic extension.

Let $K$ be a henselian field and let $L$ be a finite extension of $K$, with the unique extension of the valuation (fact (b)). Let $e = (\Gamma_L : \Gamma_K)$ be the ramification index and $f$ the residue degree. Then $[L : K] = d\,e\,f$, where the defect $d = d(L|K)$ is a power of $p$ (Volume 3, Definition 3.2.1, and [Kuh-book]). The extension is *defectless* if $d = 1$, and $K$ is *defectless* if each finite extension of $K$ is defectless. For each finite extension $L/K$ of valued fields, $e f \le [L : K]$ (the fundamental inequality, Volume 3, Theorem 3.1.2).

Let $x_1, \dots, x_m$ be elements of a valued field such that $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$. Let $K_0 = k(x) = k(x_1, \dots, x_m)$, let $w(n) = \sum_in_i\nu(x_i)$ for $n \in \mathbb{Z}^m$, let $\Gamma = w(\mathbb{Z}^m)$, and let $x^n = x_1^{n_1} \cdots x_m^{n_m}$. As in Section 3.53, the monomials $x^n$ have pairwise distinct values. So the $x_i$ are algebraically independent over $k$, and $\nu$ on $K_0$ is the monomial valuation of Volume 5, Section 4.5, with the value group $\Gamma$ and the residue field $k$. For an element $y$ of a valued field extension of $K_0$ let $\Lambda(y) = \sup_{a \in K_0}\nu(y - a)$ in $\mathbb{R} \cup \{\infty\}$, as in Section 3.53.

We use two facts on these fields.

- (M1) Let $H$ be a henselian valued field that contains $K_0$. Then $h_H(K_0)$ is henselian, defectless and algebraically maximal. Indeed, by fact (a) and Lemma 3.52.1 (3) it is isomorphic to $K_0^h$ as a valued field, and Volume 5, Corollary 4.5.6 applies.
- (M2) Let $L$ be a valued field of rank one. Then $L$ is dense in $L^h$. Indeed, the completion $\hat L$ is henselian by fact (b), so fact (a) gives an embedding $\tau$ of $L^h$ in $\hat L$ over $L$ that respects the valuations. For $c \in L^h$ and $a \in L$ we have $\nu(c - a) = \nu(\tau(c) - a)$, and $L$ is dense in $\hat L$. In particular, if $H$ is a henselian field of rank one, then each subfield $L$ of $H$ is dense in $h_H(L)$.

*The Lean proof of (M1).* The Lean project proves (M1) by another route, by transport from a model in Hahn series. The statements are `Singularity.monomialAlgebraicallyMaximal_holds` and its general form `Singularity.isAlgebraicallyMaximalIn_henselization_of_hasFreeValues`, in the module `T1MonomialAlgMax` of tamnd/singularity-lean#575, for $p$ prime. This pull request builds on tamnd/singularity-lean#569. Both pull requests are merged, and the statements are on the branch `main`. Let $\Omega$ be an algebraically closed field with a valuation of rank one, and let $y_1, \dots, y_m \in \Omega$ be algebraically independent over $k$, with values that are linearly independent over $\mathbb{Q}$. The steps are these.

1. The value group of $\Omega$ is archimedean, because the valuation has rank one.
2. Each polynomial in $y$ has the value of its dominant monomial (Section 3.53). So $X_i \mapsto y_i$ identifies $k(X)$, with the monomial valuation, with $k(y)$. The same holds for the model: the algebraic closure of a field of Hahn series in which the henselization of $k(X)$ is algebraically maximal (tamnd/singularity-lean#569). So the two valuation rings have the same intersection with $k(X)$.
3. Two valuation rings of a finite Galois extension with the same intersection with the base field are conjugate [Kuh-book]. In Lean this is `Singularity.exists_smul_eq_of_comap_eq`. With Zorn's lemma over the finite Galois subextensions, this gives an embedding of the separable closure of $k(X)$ in the model into $\Omega$ that respects the valuations. It maps the henselization of $k(X)$ in the model onto $h_\Omega(k(y))$.
4. An isomorphism of valued fields keeps algebraic maximality. So $h_\Omega(k(y))$ is algebraically maximal.

So the Lean proof gets the isomorphism of fact (a) from the conjugacy theorem and Zorn's lemma, and it gets the algebraic maximality of $K_0^h$ from the model in place of Volume 5, Corollary 4.5.6. It does not prove that $h_H(K_0)$ is defectless.

### Continuity of roots and the Krasner argument

**Lemma 3.55.1 (continuity of roots).** Let $(N, \nu)$ be a valued field with values in $\mathbb{R}$, and let $\Omega$ be an algebraically closed field that contains $N$, with a valuation that extends $\nu$. Let $f = X^d + \sum_{i < d}f_iX^i \in N[X]$ with $d \ge 1$, let $\alpha \in \Omega$ be a root of $f$, let $\rho \in \mathbb{R}$, and let $\sigma = d\rho - d\min(0, \nu(\alpha))$. Let $g = X^d + \sum_{i < d}g_iX^i \in N[X]$ with $\nu(g_i - f_i) > \sigma$ for each $i < d$. Then $g$ has a root $\beta \in \Omega$ with $\nu(\alpha - \beta) > \rho$.

This lemma is known. We give the proof.

This statement is not in Lean.

*Proof.* Write $g = \prod_{j=1}^d(X - \beta_j)$ with $\beta_j \in \Omega$. Since $f(\alpha) = 0$, we have $\prod_j(\alpha - \beta_j) = g(\alpha) - f(\alpha) = \sum_{i < d}(g_i - f_i)\alpha^i$. For $0 \le i < d$ the value of $\alpha^i$ is at least $i\min(0, \nu(\alpha)) \ge d\min(0, \nu(\alpha))$. So each term of the sum has a value larger than $\sigma + d\min(0, \nu(\alpha)) = d\rho$, and so has the sum. So $\sum_j\nu(\alpha - \beta_j) > d\rho$, with the value $\infty$ allowed. So $\nu(\alpha - \beta_j) > \rho$ for at least one $j$. $\square$

**Lemma 3.55.2 (the Krasner argument).** Let $(\Omega_1, \nu)$ be a henselian valued field with values in $\mathbb{R}$, and let $B \subseteq N \subseteq M \subseteq \Omega_1$ be subfields with these properties.

1. $N$ and $M$ are henselian, and $M/N$ is finite and separable.
2. $B$ is dense in $N$.
3. The field $K_B = h_{\Omega_1}(B)$ is algebraically maximal, and $M/K_B$ is immediate.

Then $M = N$.

The argument is standard: it is the continuity of roots and Krasner's lemma, as in the proof of Lemma 3.45.11. We give the proof.

This statement is not in Lean.

*Proof.* By Lemma 3.52.1 (1), $K_B \subseteq N$. Let $\bar\Omega$ be an algebraic closure of $\Omega_1$. By fact (b) the valuation of $\Omega_1$ has exactly one extension to $\bar\Omega$, and we write $\nu$ for it. Let $\alpha \in M$, let $f \in N[X]$ be the minimal polynomial of $\alpha$ over $N$, and let $d = \deg f$. Assume that $d \ge 2$. The roots $\alpha' \ne \alpha$ of $f$ in $\bar\Omega$ are finite in number, so $\rho = \max_{\alpha'}\nu(\alpha - \alpha')$ is a real number. Let $\sigma$ be the number of Lemma 3.55.1 for $f$, $\alpha$ and $\rho$. By hypothesis 2 there are $g_i \in B$ with $\nu(g_i - f_i) > \sigma$ for $i < d$. Let $g = X^d + \sum_{i < d}g_iX^i \in B[X]$. By Lemma 3.55.1, $g$ has a root $\beta \in \bar\Omega$ with $\nu(\alpha - \beta) > \rho$. The element $\alpha$ is separable over $N$, because $M/N$ is separable, and $\beta$ is algebraic over $N$. So fact (c) with $H = N$ gives $N(\alpha) \subseteq N(\beta)$. Since $[N(\beta) : N] \le \deg g = d = [N(\alpha) : N]$, we get $N(\beta) = N(\alpha) \subseteq M$. The element $\beta$ is a root of $g \in B[X]$, so it is algebraic over $K_B$, and $K_B \subseteq K_B(\beta) \subseteq M$. We have $\Gamma_{K_B} \subseteq \Gamma_{K_B(\beta)} \subseteq \Gamma_M = \Gamma_{K_B}$, and the same holds for the residue fields. So $K_B(\beta)/K_B$ is algebraic and immediate. By hypothesis 3, $\beta \in K_B \subseteq N$. So $N(\alpha) = N(\beta) = N$, and $d = 1$. This contradicts $d \ge 2$. So each $\alpha \in M$ lies in $N$, and $M = N$. $\square$

### The complete case

**Proposition 3.55.3 (the complete case).** Let $(F, \nu)$ be a valued function field over $k$, let $x_1, \dots, x_m \in F$ have values that are linearly independent over $\mathbb{Q}$, let $K_0 = k(x)$, and let $t \in F$ be transcendental over $K_0$ with $\Lambda(t) = \infty$. Let $E = K_0(t)$. Assume that $F/E$ is finite and separable and that $F/K_0$ is immediate. Then:

1. $F$ is in the Setting of Section 3.50, and $\Gamma_F = \Gamma$.
2. $h_{F^h}(E) = F^h$. So $E \subseteq F \subseteq E^h$ in the sense of Section 3.50.
3. $K_0$ is dense in $F$.
4. M($F$) holds, $F$ has a good ring, and $\nu$ has local uniformization on $F$.

The local uniformization in part 4 is known: it is a case of [KK09, Theorem 1.5] (see the remark below). We give a proof with the tools of the handbook. Reading status: a reading inside the project (research notes, full-reading-2-chapter3) checked the proof line by line, parts 1 to 4, with Lemmas 3.55.1 and 3.55.2 and the facts (M1) and (M2), and found no false step. An outside expert has not read it.

Lean: `Singularity.T1CompleteCase.completeCase_of_algebraicallyMaximal` (tamnd/singularity-lean#571, merged, on `main`; part 2 in the setting of Target T1, in the form $F \subseteq h_\Omega(E)$, from the hypotheses `HenselizationDense`, which is (M2), and `MonomialAlgebraicallyMaximal`, which is (M1)) and `Singularity.completeCase_of_henselizationDense` (tamnd/singularity-lean#575, merged, on `main`; part 2 from `HenselizationDense` alone, for $p$ prime). The merged pull request tamnd/singularity-lean#578 proves `HenselizationDense` as `Singularity.T1HenselizationDense.henselizationDense_holds`, and `Singularity.T1Assembly.completeCase_holds_of_prime` (tamnd/singularity-lean#2997) states part 2 with it supplied, for $p$ prime, with no named hypothesis. Parts 1, 3 and 4 are not in Lean.

*Proof.* (1) We have $\operatorname{trdeg}_kF = \operatorname{trdeg}_kE = m + 1$. Since $F/K_0$ is immediate, $\Gamma_F = \Gamma$, which has rational rank $m$ and lies in $\mathbb{R}$, so $\nu$ has rank one, and the residue field of $F$ is $k$.

(2) We apply Lemma 3.55.2 with $\Omega_1 = F^h$, $B = K_0$, $N = h_{F^h}(E)$ and $M = F^h$. The field $F^h$ is henselian with values in $\mathbb{R}$. Hypothesis 1: $N$ is henselian by Lemma 3.52.1 (1). The compositum $F.N$ in $F^h$ is finite over $N$, because $F/E$ is finite and $E \subseteq N$. So $F.N$ is henselian by fact (b). It contains $F$, so $F^h = h_{F^h}(F) \subseteq F.N$ by Lemma 3.52.1 (0) and (1). So $M = F.N$. It is generated over $N$ by the elements of $F$, which are separable over $E \subseteq N$. So $M/N$ is finite and separable. Hypothesis 2: the set of the elements of $F^h$ that are limits of elements of $K_0$ is a subfield of $F^h$, because sums, products and inverses of nonzero limits are limits. It contains $t$, because $\Lambda(t) = \infty$. So $K_0$ is dense in $E$. By (M2), $E$ is dense in $h_{F^h}(E) = N$. So $K_0$ is dense in $N$. Hypothesis 3: $K_B = h_{F^h}(K_0)$ is algebraically maximal by (M1). The extensions $F^h/F$, $F/K_0$ and $K_B/K_0$ are immediate (fact (a) for the henselizations). So $\Gamma_M = \Gamma = \Gamma_{K_B}$, and both residue fields are $k$. Lemma 3.55.2 gives $F^h = N = h_{F^h}(E)$. So $F^h$ is the image of the embedding of $E^h$ in $F^h$ over $E$, and $F \subseteq F^h$ carries the restriction of the valuation of $F^h$. This is $E \subseteq F \subseteq E^h$.

(3) $F \subseteq N$, and $K_0$ is dense in $N$.

(4) By part 2, statement (3) of Proposition 3.50.7 holds for $x_1, \dots, x_m, t \in F$. Proposition 3.50.7 gives M($F$), a good ring and local uniformization. $\square$

*The Lean proof of part 2.* The Lean statement `Singularity.T1CompleteCase.le_henselization_of_isAlgebraicallyMaximalIn` gives $F \subseteq N$. Let $\Omega$ be an algebraic closure of $F$, and let $N = h_\Omega(E)$, $K_B = h_\Omega(K_0)$ and $H = h_\Omega(F)$. The proof is the proof of Lemma 3.55.2 with $B = K_0$, with two changes. It takes $\alpha \in F$ in place of $\alpha \in M$. It uses $H$ in place of $M = F^h$ only as a field that contains $N(\alpha)$ and is immediate over $K_B$. Let $\alpha \in F$, and let $f$ be its minimal polynomial over $N$, of degree $d$. The element $\alpha$ is separable over $N$, because $F/E$ is separable and $E \subseteq N$. By (M2) and the density of $K_0$ in $E$, $K_0$ is dense in $N$. So Lemma 3.55.1 gives a monic polynomial $g \in K_0[X]$ of degree $d$ with a root $\beta$ so near $\alpha$ that Krasner's lemma (fact (c) for the henselian field $N$) gives $N(\alpha) \subseteq N(\beta)$. Since $[N(\beta) : N] \le d = [N(\alpha) : N]$, we get $N(\beta) = N(\alpha) \subseteq H$. So $K_B(\beta) \subseteq H$, and $K_B(\beta)/K_B$ is algebraic and immediate, because $H/K_0$ is immediate. By (M1), $\beta \in K_B \subseteq N$. So $\alpha \in N(\beta) = N$. This gives $F \subseteq N$, and then $H \subseteq N \subseteq H$ by Lemma 3.52.1 (1). In this form the proof does not first show that $F.N$ is finite and separable over $N$, as hypothesis 1 of Lemma 3.55.2 asks for $M$. It also does not use that $t$ is transcendental over $K_0$, that is, that $x_1, \dots, x_m, t$ are algebraically independent over $k$. The Lean statement does not have this hypothesis. The proof of part 2 above does not use it either. Only part 1 uses it, for the transcendence degree.

*Relation to the literature.* Theorem 1.5 of [KK09] is quoted in Section 3.45. It treats a place that lies in the completion of a subfunction field $F_0$ on which it is an Abhyankar place, with $vF_0/vK$ torsion free and a separable residue extension. Take $F_0 = K_0$. The valuation of $K_0$ has the rational rank $m = \operatorname{trdeg}_kK_0$, so it is an Abhyankar valuation, its value group $\Gamma$ is torsion free, and its residue field is $k$. By part 3, $F$ lies in the completion of $K_0$. So [KK09, Theorem 1.5] gives local uniformization of $\nu$ on $F$. Once part 3 is known, Lemma 3.45.11 for $F/E$ also gives part 2, because $E$ is dense in $F$. So the only step of the proof that is not in Lemma 3.45.11 is the density in part 3, and it comes from the algebraic maximality of $h_{F^h}(K_0)$. The hypothesis in Proposition 3.55.3 is weaker than the hypothesis of [KK09, Theorem 1.5] only in form: we ask that $t$ is a limit of elements of $K_0$, and the density of $K_0$ in $F$ follows. Compare Remark 3.45.15 on a defectless base. We do not claim that Proposition 3.55.3 is new.

### $p$-bases and the reduction

Let $F$ be a field of characteristic $p$, and let $F^p$ be the subfield of the $p$-th powers. Elements $z_1, \dots, z_r \in F$ are *$p$-independent* if $[F^p(z) : F^p] = p^r$. The field $F^p(z)$ is spanned over $F^p$ by the $p^r$ monomials $z^e$ with $e \in \{0, \dots, p-1\}^r$, because $z_i^p \in F^p$. So $z$ is $p$-independent if and only if these monomials are linearly independent over $F^p$. A family $z$ is a *$p$-basis* of $F$ if it is $p$-independent and $F = F^p(z)$.

**Lemma 3.55.4 ($p$-independence from values).** Let $(F, \nu)$ be a valued field of characteristic $p$, and let $x_1, \dots, x_r \in F^\times$ be such that the classes of $\nu(x_1), \dots, \nu(x_r)$ in $\Gamma_F/p\Gamma_F$ are linearly independent over $\mathbb{F}_p$. Then the monomials $x^e$ with $e \in \{0, \dots, p-1\}^r$ are linearly independent over $F^p$. So $x_1, \dots, x_r$ are $p$-independent.

This lemma is elementary. We give the proof.

Lean: `Singularity.linearIndependent_prod_pow_frobenius_of_valuation`, with its hypothesis on the values from `Singularity.prod_pow_ne_pow_mul_prod_pow`. The Lean statements are for a valuation $v$ with values in a linearly ordered commutative group with zero, written multiplicatively, and the subfield $F^p$ is `(frobenius F p).fieldRange`. The hypothesis of `Singularity.prod_pow_ne_pow_mul_prod_pow` is that $\prod_iv(x_i)^{d_i}$ is not a $p$-th power $v(a)^p$ for each nonzero $d \in \{0, \dots, p-1\}^r$. In the additive notation this says $\sum_id_i\nu(x_i) \notin p\Gamma_F$, which is the independence of the classes.

*Proof.* Let $a_e \in F$, not all $0$, and let $s = \sum_ea_e^px^e$. A nonzero term has the value $p\nu(a_e) + \sum_ie_i\nu(x_i)$, whose class in $\Gamma_F/p\Gamma_F$ is $\sum_ie_i[\nu(x_i)]$. Two different $e, e' \in \{0, \dots, p-1\}^r$ are different modulo $p$, so by the independence they give different classes. So the nonzero terms have pairwise distinct values, and $\nu(s)$ is the least of them. It is finite, so $s \ne 0$. $\square$

**Lemma 3.55.5 ($p$-bases of a function field).** Let $F$ be a finitely generated field extension of a perfect field $k$ of characteristic $p$, and let $n = \operatorname{trdeg}_kF$.

1. $[F : F^p] = p^n$, and each $p$-basis of $F$ has $n$ elements.
2. Let $z_1, \dots, z_n \in F$ with $F = F^p(z)$. Then $z$ is a $p$-basis and a separating transcendence basis of $F/k$: the $z_i$ are algebraically independent over $k$, and $F/k(z)$ is finite and separable.
3. Each $p$-independent family $x_1, \dots, x_r$ in $F$ is a part of a $p$-basis $(x_1, \dots, x_r, t_{r+1}, \dots, t_n)$.

This lemma is known [Mat, Section 26]. We give the proof, with two facts on differentials from [Har, Chapter II, Section 8].

This statement is not in Lean.

*Proof.* Step 1. Since $k$ is perfect, $F/k$ is separably generated [Har, Chapter I, Theorem 4.8A], [Mat, Section 26]: there is a transcendence basis $y_1, \dots, y_n$ such that $F/k(y)$ is finite and separable. Let $L' = F^p(y)$. It contains $k = k^p$ and $y$. Let $\alpha \in F$. Then $\alpha$ is separable over $k(y) \subseteq L'$, so it is separable over $L'$. It is a root of $X^p - \alpha^p = (X - \alpha)^p \in L'[X]$. Its minimal polynomial over $L'$ divides $(X - \alpha)^p$ and has distinct roots, so it is $X - \alpha$, and $\alpha \in L'$. So $F = F^p(y)$, and $[F : F^p] \le p^n$.

Step 2. Each derivation $D$ of $F$ over $k$ is $0$ on $F^p$, because $D(a^p) = pa^{p-1}D(a) = 0$. So the derivations of $F$ over $k$ and over $F^p$ are the same, and $\Omega_{F/k} = \Omega_{F/F^p}$. Since $F/k$ is separably generated, $\dim_F\Omega_{F/k} = n$ [Har, Chapter II, Theorem 8.6A].

Step 3. Let $z_1, \dots, z_s \in F$ with $F = F^p(z)$ and $z_i \notin F_{i-1}$ for each $i$, where $F_i = F^p(z_1, \dots, z_i)$. In $F[X]$ we have $X^p - z_i^p = (X - z_i)^p$. A monic factor in $F_{i-1}[X]$ of a degree $j$ with $0 < j < p$ is $(X - z_i)^j$, and its coefficient at $X^{j-1}$ is $-jz_i \notin F_{i-1}$. So $X^p - z_i^p$ is irreducible over $F_{i-1}$, $[F_i : F_{i-1}] = p$, and $[F : F^p] = p^s$. So the $p^s$ monomials $z^e$ with $e \in \{0, \dots, p-1\}^s$ are a basis of $F$ over $F^p$, and $F \cong F^p[Z_1, \dots, Z_s]/(Z_1^p - z_1^p, \dots, Z_s^p - z_s^p)$: the map is onto, and both sides have the dimension $p^s$ over $F^p$. The derivation $\partial/\partial Z_j$ of $F^p[Z]$ over $F^p$ maps this ideal into itself, because $\partial(Z_i^p - z_i^p)/\partial Z_j = 0$. So it gives a derivation $D_j$ of $F$ over $F^p$ with $D_j(z_i) = 1$ for $i = j$ and $0$ otherwise. So $dz_1, \dots, dz_s$ are linearly independent in $\Omega_{F/F^p}$. They generate it, because $F = F^p[z]$. By Step 2, $s = n$.

(1) Step 1 gives $F = F^p(y)$. Remove from $y$, one by one, each element that lies in the field generated over $F^p$ by the elements before it that we keep. The rest satisfies the condition of Step 3, so it has $n$ elements, and $[F : F^p] = p^n$. A $p$-basis $z$ with $r$ elements has $p^r = [F^p(z) : F^p] = [F : F^p] = p^n$, so $r = n$.

(2) The family $z$ has $n$ elements and $[F^p(z) : F^p] = p^n$ by part 1, so it is $p$-independent, and it is a $p$-basis. Let $L = k(z)$. Each derivation of $F$ over $L$ is $0$ on $F^p$ and on $z$, so it is $0$ on $F = F^p(z)$, and $\Omega_{F/L} = 0$. The extension $F/L$ is finitely generated. By [Har, Chapter II, Theorem 8.6A], $\operatorname{trdeg}_LF \le \dim_F\Omega_{F/L} = 0$, with equality if and only if $F/L$ is separably generated. Equality holds, so $F/L$ is algebraic and separably generated, that is, finite and separable. Then $\operatorname{trdeg}_kL = n$, so the $z_i$ are algebraically independent over $k$.

(3) In $F^p \subseteq F^p(x_1) \subseteq \dots \subseteq F^p(x_1, \dots, x_r)$ each step has the degree $1$ or $p$, and the product is $p^r$. So each step has the degree $p$, and $x_i \notin F^p(x_1, \dots, x_{i-1})$. If $F^p(x) \ne F$, choose $t \in F \setminus F^p(x)$. Then $(x, t)$ is $p$-independent by the argument of Step 3. Repeat. The degree over $F^p$ grows by the factor $p$ at each step and is at most $p^n$, so after $n - r$ steps we get a $p$-basis. $\square$

**Lemma 3.55.6 (torsion free groups).** Let $G$ be a torsion free abelian group of rational rank $m$, that is, $\dim_{\mathbb{Q}}G \otimes \mathbb{Q} = m$, and let $\ell$ be a prime.

1. If $g_1, \dots, g_r \in G$ have classes in $G/\ell G$ that are linearly independent over $\mathbb{F}_\ell$, then $g_1, \dots, g_r$ are linearly independent over $\mathbb{Z}$. So $\dim_{\mathbb{F}_\ell}G/\ell G \le m$.
2. Let $g_1, \dots, g_m \in G$ have classes that are a basis of $G/\ell G$, and let $G_0 = \sum_i\mathbb{Z}g_i$. Then $G_0$ is free with the basis $g_1, \dots, g_m$, the group $G/G_0$ is a torsion group, and the order of each element of $G/G_0$ is prime to $\ell$.
3. $G$ has at most $(\ell^m - 1)/(\ell - 1)$ subgroups of index $\ell$.
4. Each finitely generated subgroup of $G$ of rational rank $m$ is free of rank $m$.

This lemma is elementary. We give the proof.

Lean: part 1, in the form of the bound $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F \le m$ for $\ell = p$, is `Singularity.T3NoInseparableDefect.card_le_of_isIndependentModP` (tamnd/singularity-lean#908). Part 4 is `Singularity.T3BasicFacts.nonempty_basis_of_fg` and `free_and_finrank_eq_of_fg` (tamnd/singularity-lean#944). No named hypothesis. Parts 2 and 3 are not in Lean.

*Proof.* (1) Let $\sum_in_ig_i = 0$ with integers $n_i$, not all $0$. Let $\ell^c$ be the largest power of $\ell$ that divides all $n_i$, and let $n_i = \ell^cn_i'$. Then $\ell^c\sum_in_i'g_i = 0$, so $\sum_in_i'g_i = 0$, because $G$ is torsion free. Some $n_i'$ is prime to $\ell$, so the classes satisfy a nontrivial linear relation over $\mathbb{F}_\ell$. This is a contradiction. Elements that are linearly independent over $\mathbb{Z}$ stay linearly independent in $G \otimes \mathbb{Q}$, so there are at most $m$ of them.

(2) By part 1, $G_0$ is free with the basis $g_i$, and it has the rational rank $m$. For $g \in G$ the $m + 1$ elements $g, g_1, \dots, g_m$ are linearly dependent over $\mathbb{Z}$, and the coefficient of $g$ in a relation is not $0$. So $ng \in G_0$ for an integer $n \ne 0$. Let $g \in G$ with $\ell g \in G_0$, say $\ell g = \sum_in_ig_i$. Then $\sum_in_i[g_i] = 0$ in $G/\ell G$, so $\ell$ divides each $n_i$, and $\ell(g - \sum_i(n_i/\ell)g_i) = 0$. So $g \in G_0$. So $G/G_0$ has no element of order $\ell$. An element whose order is divisible by $\ell$ has a multiple of order $\ell$, so each order is prime to $\ell$.

(3) A subgroup $M$ of index $\ell$ contains $\ell G$, because $G/M$ has the order $\ell$. So $M/\ell G$ is a subgroup of index $\ell$ of the $\mathbb{F}_\ell$-vector space $G/\ell G$, whose dimension $s$ is at most $m$ by part 1. Such a subgroup is a hyperplane, and $G/\ell G$ has $(\ell^s - 1)/(\ell - 1) \le (\ell^m - 1)/(\ell - 1)$ hyperplanes.

(4) A finitely generated torsion free abelian group is free, and its rank is its rational rank. $\square$

**Proposition 3.55.7 (the reduction).** Let $(F, \nu)$ be in the Setting.

1. Let $x_1, \dots, x_m \in F^\times$ be such that the classes of $\nu(x_1), \dots, \nu(x_m)$ in $\Gamma_F/p\Gamma_F$ are linearly independent over $\mathbb{F}_p$. Then $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$, and there is $t \in F$ such that $(x, t)$ is a $p$-basis of $F$. For each such $t$ the elements $x_1, \dots, x_m, t$ are algebraically independent over $k$, and $F/k(x, t)$ is finite and separable.
2. Let $\Gamma_F$ be finitely generated. Then $\Gamma_F$ is free of rank $m$. Let $x_1, \dots, x_m \in F$ have values that are a basis of $\Gamma_F$. Then the hypothesis of part 1 holds, and for $t$ as in part 1 and $E = k(x, t)$ the extensions $F/k(x)$, $F/E$ and $E/k(x)$ are immediate.

This proposition is elementary: it follows from Lemmas 3.55.4 to 3.55.6. We do not claim that it is new.

This statement is not in Lean.

*Proof.* (1) The group $\Gamma_F \subset \mathbb{R}$ is torsion free of rational rank $m$. Lemma 3.55.6 (1) with $\ell = p$ gives the linear independence over $\mathbb{Z}$, and so over $\mathbb{Q}$. By Lemma 3.55.4 the $x_i$ are $p$-independent. By Lemma 3.55.5 (3) with $n = m + 1$ there is $t$ such that $(x, t)$ is a $p$-basis. By Lemma 3.55.5 (2) it is a separating transcendence basis.

(2) By Lemma 3.55.6 (4), $\Gamma_F$ is free of rank $m$. The classes of a basis are a basis of $\Gamma_F/p\Gamma_F \cong \mathbb{F}_p^m$. The value group of $k(x)$ is $\bigoplus_i\mathbb{Z}\nu(x_i) = \Gamma_F$, and its residue field lies between $k$ and the residue field $k$ of $F$. So $F/k(x)$ is immediate, and so are the extensions $F/E$ and $E/k(x)$ between them. $\square$

**Corollary 3.55.8 (two cases for a finitely generated value group).** Let $(F, \nu)$ be in the Setting with a finitely generated value group. Let $x$ and $t$ be as in Proposition 3.55.7 (2), let $K_0 = k(x)$, $E = K_0(t)$ and $K = h_{F^h}(K_0)$.

1. If $\Lambda(t) = \infty$, then M($F$) holds, $F$ has a good ring, and $\nu$ has local uniformization on $F$.
2. If $\Lambda(t) < \infty$, then $m \ge 2$, and the set of the values $\nu(t - a)$ with $a \in K_0$ has no largest element. The element $t$ is transcendental over $K$, the extension $K(t)/K$ is immediate, and $F^h$ is a finite separable immediate extension of $h_{F^h}(E)$. The field $E$ is a base of Section 3.53: $E/K_0$ is immediate and $\Lambda(t) < \infty$.
3. If $m = 1$, then $\Lambda(t) = \infty$, and part 1 applies.

Status: a result of this project, from Propositions 3.55.3 and 3.55.7. We did not search the literature for this statement, and we do not claim that it is new. The proof is new, and it is not yet in a journal. Part 2 does not give M($F$).

This statement is not in Lean.

*Proof.* (1) By Proposition 3.55.7, $t$ is transcendental over $K_0$, $F/E$ is finite and separable, and $F/K_0$ is immediate. Proposition 3.55.3 applies.

(2) Let $a \in K_0$. Then $t \ne a$, and $\gamma = \nu(t - a)$ lies in $\Gamma_E = \Gamma$, because $E/K_0$ is immediate. Take $b \in K_0$ with $\nu(b) = \gamma$. The element $(t - a)/b$ of $E$ has the value $0$, and the residue field of $E$ is $k$. So there is $c \in k^\times$ with $\nu((t - a)/b - c) > 0$, and $\nu(t - (a + cb)) > \gamma$. So the set of the values $\nu(t - a)$ has no largest element. If $m = 1$, then $\Gamma = \mathbb{Z}\nu(x_1)$ is discrete, and a subset of $\Gamma$ that is bounded above by $\Lambda(t) < \infty$ has a largest element. So $m \ge 2$. By (M2), $K_0$ is dense in $K$. If $t$ were algebraic over $K$, then $K(t) \subseteq F^h$ would be finite over $K$, and immediate, because $\Gamma_{F^h} = \Gamma = \Gamma_K$ and the residue fields are $k$. So $t \in K$ by (M1), and $t$ would be a limit of elements of $K_0$, so $\Lambda(t) = \infty$. So $t$ is transcendental over $K$, and $K(t)/K$ is immediate, because it lies in $F^h$. As in the proof of Proposition 3.55.3, part 2, $F^h = F.h_{F^h}(E)$ is finite and separable over $h_{F^h}(E)$, and it is immediate, because all these fields have the value group $\Gamma$ and the residue field $k$.

(3) This is the case $m = 1$ in the proof of part 2. $\square$

In case 2 the field $F^h$ is a finite separable immediate extension of the henselization $N = h_{F^h}(E)$ of the base of Section 3.53. Sections 3.53 and 3.54 treat one Artin-Schreier defect step over $N$, with partial results (Corollary 3.53.13 and Corollary 3.54.17), and Problem 3.53.20 and Problem 3.50.20 are open. So this section does not prove M($F$) in case 2. For $m = 1$ and $\Gamma_F \cong \mathbb{Z}$, part 3 gives a short proof of M($F$) for a discrete valuation of a surface with the residue field $k$. Local uniformization of surfaces is known in general, by Abhyankar [Abh56s] (Volume 3, Theorem 4.1.4).

### Value groups that are not finitely generated

Let $(F, \nu)$ be in the Setting, and let $s = \dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F$. By Lemma 3.55.6 (1), $s \le m$. Proposition 3.55.7 (1) needs $s = m$. We first note a fact on finite extensions of monomial fields. It is not used later, but it shows why the case $s < m$ is different.

**Lemma 3.55.9 (finite extensions of a monomial field).** Let $H$ be a henselian valued field that contains $K_0$, let $K = h_H(K_0)$, and let $L$ be a finite extension of $K$, with the unique extension of the valuation. Then $\Gamma_L$ is free of rank $m$, and the residue field of $L$ is $k$. Let $y_1, \dots, y_m \in L$ have values that are a basis of $\Gamma_L$. Then $L = h_L(k(y))$.

This lemma follows at once from Volume 5, Corollary 4.5.6. We do not claim that it is new.

This statement is not in Lean.

*Proof.* By the fundamental inequality, $(\Gamma_L : \Gamma) \le [L : K]$. So $\Gamma_L$ is finitely generated, torsion free and of rational rank $m$, and it is free of rank $m$ by Lemma 3.55.6 (4). The residue field of $L$ is finite over $k$, so it is $k$. The values of the $y_i$ are a basis of $\Gamma_L$, so they are linearly independent over $\mathbb{Q}$. So the $y_i$ are algebraically independent over $k$, and $k(y)$ has the monomial valuation, with the value group $\Gamma_L$. The field $L$ is henselian (fact (b)), so $L' = h_L(k(y)) \subseteq L$, and $\Gamma_{L'} = \Gamma_L$. Since $\operatorname{trdeg}_kL = m$, the extension $L/L'$ is algebraic. Each finite subextension $L''/L'$ is immediate, because $\Gamma_{L'} = \Gamma_L$ and the residue fields are $k$. By (M1) for $y$, the field $L'$ is algebraically maximal, so $L'' = L'$. So $L = L'$. $\square$

The new variables $y$ need not be monomials in roots of the $x_i$ when $p$ divides $(\Gamma_L : \Gamma)$. Let $\nu(x_1) > 0$, and let $L = K(\theta)$ with $\wp(\theta) = \theta^p - \theta = 1/x_1$. If $\nu(\theta) \ge 0$, then $\nu(\theta^p - \theta) \ge 0$, which is false. So $\nu(\theta) < 0$, and $p\nu(\theta) = -\nu(x_1)$. So $\nu(\theta) \notin \Gamma$, $\theta \notin K$, and $p \le (\Gamma_L : \Gamma) \le [L : K] \le p$. So $\Gamma_L = \Gamma + \mathbb{Z}\nu(x_1)/p$. Let $y_1 = 1/\theta$ and $y_j = x_j$ for $j \ge 2$. Their values are a basis of $\Gamma_L$, so $L = h_L(k(y))$ by Lemma 3.55.9, and $x_1 = y_1^p/(1 - y_1^{p-1})$ (Exercise 5). So the parameter $x_1$ is not a monomial in $y$.

*The tame case.* From now on to Proposition 3.55.19, $(F, \nu)$ is in the Setting and $s = m$. We call this the *tame case*. We fix $x_1, \dots, x_m \in F$ such that the classes of $\nu(x_i)$ are a basis of $\Gamma_F/p\Gamma_F$. By Lemma 3.55.6 (2), the values $\nu(x_i)$ are linearly independent over $\mathbb{Q}$, $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$ is free, and $\Gamma_F/\Gamma$ is a torsion group in which the order of each element is prime to $p$. So $\Gamma_F$ lies in the $\mathbb{Q}$-vector space spanned by $\Gamma$, and $\Gamma_F$ is countable. We fix an enumeration $\gamma_1, \gamma_2, \dots$ of $\Gamma_F$, and we put $\Gamma_0 = \Gamma$ and $\Gamma_i = \Gamma + \mathbb{Z}\gamma_1 + \dots + \mathbb{Z}\gamma_i$. Each $\Gamma_i$ is finitely generated of rational rank $m$, so it is free of rank $m$ (Lemma 3.55.6 (4)). The group $\Gamma_{i+1}/\Gamma_i$ is generated by the class of $\gamma_{i+1}$, whose order divides the order of $\gamma_{i+1}$ in $\Gamma_F/\Gamma$. So $(\Gamma_{i+1} : \Gamma_i)$ is finite and prime to $p$, and so is $(\Gamma_j : \Gamma_i)$ for $i \le j$. The union of the $\Gamma_i$ is $\Gamma_F$.

We fix a completion $\hat F$ of $F$. It is complete of rank one, so it is henselian (fact (b)). By fact (a), $F^h$ has exactly one embedding in $\hat F$ over $F$ that respects the valuations, and we regard $F^h$ as a subfield of $\hat F$. For a subfield $E_1$ of $\hat F$ we write $h(E_1) = h_{\hat F}(E_1)$. If $E_1$ lies in a henselian subfield $H$ of $\hat F$, then $h_H(E_1) = h(E_1)$, by Lemma 3.52.1 (3) for the inclusion of $H$ in $\hat F$. So the henselizations inside $F^h$, inside the field $C$ below and inside $\hat F$ are the same fields. In particular $F^h = h(F)$.

**Lemma 3.55.10 (units and roots).** Let $N$ be a henselian valued field that contains $k$ and has the residue field $k$, and let $d \ge 1$ be an integer prime to $p$.

1. $\mathcal{O}_N^\times = k^\times \times (1 + \mathfrak{m}_N)$: each unit is $c(1 + \mu)$ with unique $c \in k^\times$ and $\mu \in \mathfrak{m}_N$.
2. Each $a \in 1 + \mathfrak{m}_N$ has exactly one $d$-th root in $1 + \mathfrak{m}_N$.
3. Let $\Omega$ be a valued field extension of $N$, let $y \in \Omega^\times$ with $y^d \in N$, and let $z \in N$ with $\nu(z) = \nu(y)$. Then $y \in N$.

This lemma is elementary. We give the proof.

This statement is not in Lean.

*Proof.* (1) Let $u$ be a unit. Its residue lies in $k^\times$, and since the residue field is $k$, there is exactly one $c \in k^\times$ with the same residue. Then $u/c \in 1 + \mathfrak{m}_N$. Uniqueness: $k^\times \cap (1 + \mathfrak{m}_N) = \{1\}$, because the residue map is injective on $k$.

(2) The polynomial $X^d - a \in \mathcal{O}_N[X]$ has the reduction $X^d - 1$, and $1$ is a simple root of it, because the derivative $d$ is not $0$ in $k$. By Hensel's lemma in the henselian field $N$, there is a root $b$ with the residue $1$, that is, $b \in 1 + \mathfrak{m}_N$. Let $b' \in 1 + \mathfrak{m}_N$ be another root. Then $\zeta = b'/b \in 1 + \mathfrak{m}_N$ and $\zeta^d = 1$. The polynomial $X^d - 1$ has $d$ distinct roots in $k$, because $p \nmid d$, so all its roots in $N$ lie in $k$. So $\zeta \in k \cap (1 + \mathfrak{m}_N) = \{1\}$.

(3) The element $a = y^d/z^d$ lies in $N$ and has the value $0$. By part 1, $a = c(1 + \mu)$ with $c \in k^\times$ and $\mu \in \mathfrak{m}_N$. Let $c' \in k$ with $c'^d = c$, and let $b \in 1 + \mathfrak{m}_N$ with $b^d = 1 + \mu$ (part 2). Then $(y/(zc'b))^d = 1$. The $d$-th roots of unity of $\Omega$ are the $d$ roots in $k$. So $y = \zeta zc'b$ with $\zeta \in k$, and $y \in N$. $\square$

**Lemma 3.55.11 (monomials).** In the tame case there is a homomorphism $\varphi \colon \Gamma_F \to (F^h)^\times$ with $\nu(\varphi(\gamma)) = \gamma$ for each $\gamma \in \Gamma_F$ and $\varphi(w(n)) = x^n$ for each $n \in \mathbb{Z}^m$.

Status: a result of this project. The proof is elementary. We do not claim that the statement is new. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* We construct homomorphisms $\varphi_i \colon \Gamma_i \to (F^h)^\times$ with $\nu \circ \varphi_i = \mathrm{id}$ such that $\varphi_{i+1}$ extends $\varphi_i$. Let $\varphi_0(w(n)) = x^n$. This is a homomorphism, because $w$ is an isomorphism of $\mathbb{Z}^m$ onto $\Gamma$. Let $\varphi_i$ be given, and let $d' = (\Gamma_{i+1} : \Gamma_i)$. It is prime to $p$, and $d'\gamma \in \Gamma_i$ for each $\gamma \in \Gamma_{i+1}$. Choose a basis $b_1, \dots, b_m$ of $\Gamma_{i+1}$ and elements $z_j \in F$ with $\nu(z_j) = b_j$. Let $\psi \colon \Gamma_{i+1} \to F^\times$ be the homomorphism with $\psi(b_j) = z_j$. Then $\nu \circ \psi = \mathrm{id}$. So $\chi = \varphi_i/\psi$ is a homomorphism from $\Gamma_i$ to the units of $F^h$. The field $F^h$ is henselian, it contains $k$, and its residue field is $k$. By Lemma 3.55.10 (1), $\chi = \chi_1\chi_2$ with homomorphisms $\chi_1 \colon \Gamma_i \to k^\times$ and $\chi_2 \colon \Gamma_i \to 1 + \mathfrak{m}_{F^h}$. The group $k^\times$ is divisible, because $k$ is algebraically closed, so $\chi_1$ extends to a homomorphism $\tilde\chi_1$ on $\Gamma_{i+1}$ (a divisible abelian group is an injective $\mathbb{Z}$-module). For $\gamma \in \Gamma_{i+1}$ let $\tilde\chi_2(\gamma)$ be the unique $d'$-th root of $\chi_2(d'\gamma)$ in $1 + \mathfrak{m}_{F^h}$ (Lemma 3.55.10 (2)). For $\gamma, \gamma' \in \Gamma_{i+1}$ the element $\tilde\chi_2(\gamma)\tilde\chi_2(\gamma')$ lies in $1 + \mathfrak{m}_{F^h}$, and its $d'$-th power is $\chi_2(d'(\gamma + \gamma'))$. By the uniqueness, it is $\tilde\chi_2(\gamma + \gamma')$. So $\tilde\chi_2$ is a homomorphism. For $\gamma \in \Gamma_i$ the element $\chi_2(\gamma)$ is a $d'$-th root of $\chi_2(d'\gamma)$ in $1 + \mathfrak{m}_{F^h}$, so $\tilde\chi_2(\gamma) = \chi_2(\gamma)$. Let $\varphi_{i+1} = \psi\tilde\chi_1\tilde\chi_2$. It is a homomorphism on $\Gamma_{i+1}$, it has $\nu \circ \varphi_{i+1} = \mathrm{id}$, because $\tilde\chi_1$ and $\tilde\chi_2$ have values of value $0$, and on $\Gamma_i$ it is $\psi\chi = \varphi_i$. The union of the $\varphi_i$ is a homomorphism $\varphi$ on $\Gamma_F$. $\square$

We fix $\varphi$, and we write $x^\gamma = \varphi(\gamma)$ for $\gamma \in \Gamma_F$. For $\gamma = w(n)$ this is the monomial $x^n$. For a subgroup $G$ of $\Gamma_F$ let $k(x^G)$ be the subfield of $F^h$ generated over $k$ by the $x^\gamma$ with $\gamma \in G$. If $G$ is free of rank $m$ with a basis $b_1, \dots, b_m$, then $k(x^G) = k(x^{b_1}, \dots, x^{b_m})$, the values of these generators are linearly independent over $\mathbb{Q}$, and so $k(x^G)$ is a field with a monomial valuation as in the Setting of this section, with the value group $G$ and the residue field $k$. Let $L_i = h(k(x^{\Gamma_i}))$, let $K_\infty = \bigcup_iL_i$, and let $C$ be the closure of $K_\infty$ in $\hat F$. By Lemma 3.52.1 (1), $L_i \subseteq L_{i+1} \subseteq F^h$. The field $C$ is complete, so it is henselian (fact (b)).

**Lemma 3.55.12 (the levels).** In the tame case let $i \le j$. Then $L_j = L_i.k(x^{\Gamma_j})$ and $[L_j : L_i] = (\Gamma_j : \Gamma_i)$, and this number is prime to $p$. The extension $L_j/L_i$ is defectless, and its residue degree is $1$.

This lemma is elementary. We give the proof.

This statement is not in Lean.

*Proof.* Let $R$ be a set of representatives of $\Gamma_j/\Gamma_i$. Each $x^\gamma$ with $\gamma \in \Gamma_j$ is $x^rx^{\gamma'}$ with $r \in R$ and $\gamma' \in \Gamma_i$. So the $k(x^{\Gamma_i})$-linear span of the $x^r$ with $r \in R$ is a ring that contains all $x^\gamma$ with $\gamma \in \Gamma_j$. It is a domain of finite dimension over a field, so it is a field, and it is $k(x^{\Gamma_j})$. So $[k(x^{\Gamma_j}) : k(x^{\Gamma_i})] \le |R|$. The compositum $L_i.k(x^{\Gamma_j})$ lies in $L_j$, and it is finite over the henselian field $L_i$, so it is henselian (fact (b)). It contains $k(x^{\Gamma_j})$, so it contains $L_j$ by Lemma 3.52.1 (1). So $L_j = L_i.k(x^{\Gamma_j})$, and $[L_j : L_i] \le |R| = (\Gamma_j : \Gamma_i)$. The fundamental inequality gives $(\Gamma_j : \Gamma_i) \le [L_j : L_i]$. So the two numbers are equal, and $[L_j : L_i] = e$ with the residue degree $f = 1$ and the defect $1$. The index $(\Gamma_j : \Gamma_i)$ is prime to $p$, as we saw in the tame case. $\square$

The next statement is the input from the literature. We quote it.

**Theorem 3.55.13 (Kuhlmann [Kuh10b, Proposition 2.8]).** Let $K$ be a henselian field and $N$ an arbitrary tame algebraic extension of $K$. If $L|K$ is a finite extension, then $d(L|K) = d(L.N|N)$. In particular, $L|K$ is defectless if and only if $L.N|N$ is defectless. This implies: $K$ is a defectless field if and only if $N$ is a defectless field, and the same holds for "separably defectless" and "inseparably defectless" in the place of "defectless".

Here, as in [Kuh10b, Section 2], an algebraic extension $L|K$ of a henselian field $K$ is *tame* if for each finite subextension $L_0|K$ these conditions hold: (1) $p$ is prime to $(\Gamma_{L_0} : \Gamma_K)$, where $p$ is the characteristic exponent of the residue field; (2) the residue extension of $L_0|K$ is separable; (3) $L_0|K$ is defectless. We use the numbering of the arXiv version 1003.5639v1 of [Kuh10b]. The statement was checked in the paper. We do not reproduce the proof, and we did not check it.

This statement is not in Lean.

**Lemma 3.55.14 (the field $K_\infty$).** In the tame case:

1. $K_\infty$ is henselian, its value group is $\Gamma_F$, its residue field is $k$, and $F^h/K_\infty$ is immediate.
2. For each $i$, the extension $K_\infty/L_i$ is tame.
3. $K_\infty$ is defectless and algebraically maximal.
4. $K_\infty$ is the relative algebraic closure of $L_0 = h(K_0)$ in $F^h$. So $K_\infty$ does not depend on the choice of $\varphi$ and of the enumeration of $\Gamma_F$.

Status: a result of this project, with cited input [Kuh10b, Proposition 2.8] (Theorem 3.55.13) and Volume 5, Corollary 4.5.6. We did not search the literature for this statement, and we do not claim that it is new. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (1) A monic polynomial over the valuation ring of $K_\infty$ has its coefficients in some $L_i$, so Hensel's lemma for $L_i$ gives the lifts of its simple residual roots in $L_i \subseteq K_\infty$. So $K_\infty$ is henselian. The field $L_i$ has the value group $\Gamma_i$ and the residue field $k$, because $L_i/k(x^{\Gamma_i})$ is immediate. So $K_\infty$ has the value group $\bigcup_i\Gamma_i = \Gamma_F$ and the residue field $k$. The field $F^h$ has the value group $\Gamma_F$ and the residue field $k$, so $F^h/K_\infty$ is immediate.

(2) Let $L''/L_i$ be a finite subextension of $K_\infty/L_i$. It is generated by a finite number of elements, so $L'' \subseteq L_j$ for some $j \ge i$. Let $e', f'$ be the ramification index and the residue degree of $L''/L_i$, and $e'', f''$ those of $L_j/L''$. They are multiplicative, so $e'e'' = (\Gamma_j : \Gamma_i)$ and $f'f'' = 1$ by Lemma 3.55.12. We have $e' \le [L'' : L_i]$ and $e'' \le [L_j : L'']$, and the product of the right sides is $[L_j : L_i] = (\Gamma_j : \Gamma_i) = e'e''$. So $e' = [L'' : L_i]$, $f' = 1$, and $L''/L_i$ is defectless. The index $e'$ divides $(\Gamma_j : \Gamma_i)$, so it is prime to $p$, and the residue extension is trivial, so it is separable. So the three conditions of a tame extension hold.

(3) The field $L_0 = h(K_0)$ is defectless by (M1). By part 2 with $i = 0$, $K_\infty/L_0$ is tame. Theorem 3.55.13 with $K = L_0$ and $N = K_\infty$ shows that $K_\infty$ is defectless. Let $L/K_\infty$ be finite and immediate. Then $e = f = 1$ and $d = 1$, so $[L : K_\infty] = 1$. An immediate algebraic extension of $K_\infty$ is the union of its finite subextensions, which are immediate, so it is trivial.

(4) Each $L_i$ is finite over $L_0$ by Lemma 3.55.12, so $K_\infty$ is algebraic over $L_0$. Let $\alpha \in F^h$ be algebraic over $L_0$. Then $K_\infty(\alpha) \subseteq F^h$ is finite over $K_\infty$, and immediate by part 1. So $\alpha \in K_\infty$ by part 3. The field $L_0 = h(K_0)$ does not depend on $\varphi$ or on the enumeration. $\square$

*The field of Hahn.* Let $H_F = k((X^{\Gamma_F}))$ be the set of the formal sums $u = \sum_{\gamma \in \Gamma_F}u_\gamma X^\gamma$ with $u_\gamma \in k$ and a well ordered support $\operatorname{supp} u = \{\gamma : u_\gamma \ne 0\}$, with $\nu(u) = \min\operatorname{supp} u$. This is the field $H$ of Section 3.54 with $\Gamma_F$ in the place of $\Gamma$ [Kuh-book]. The proof of Lemma 3.54.1 uses only that the value group is a subgroup of $\mathbb{R}$. So $H_F$ is complete and henselian, and $u^p = \sum_\gamma u_\gamma^pX^{p\gamma}$, so that $\operatorname{supp}(u^p) = p\operatorname{supp} u$.

**Lemma 3.55.15 (the embedding in the field of Hahn).** In the tame case:

1. There is exactly one embedding $\iota \colon K_\infty \to H_F$ that respects the valuations and has $\iota(x^\gamma) = X^\gamma$ for each $\gamma \in \Gamma_F$. For each $i$ and each $c \in L_i$, the support of $\iota(c)$ lies in $\Gamma_i$, and it has a finite number of points below each real bound.
2. The map $\iota$ has exactly one extension to an embedding $\iota \colon C \to H_F$ that respects the valuations.
3. For $c \in C$ and each real $B$, the set $\operatorname{supp}\iota(c) \cap (-\infty, B]$ is finite.
4. Let $c \in C$, and let $a_1 < a_2 < \cdots$ be the points of $\operatorname{supp}\iota(c)$, with the coefficients $c_1, c_2, \dots \in k^\times$. For each $n$ let $c_{(n)} = \sum_{i \le n}c_ix^{a_i}$. Then $c_{(n)} \in K_\infty$. If the support has more than $n$ points, then $\nu(c - c_{(n)}) = a_{n+1}$, and otherwise $c = c_{(n)}$. If the support is infinite, then $a_n \to \infty$, and $c$ is the limit of the $c_{(n)}$.

We write $\operatorname{supp}(c) = \operatorname{supp}\iota(c)$ for $c \in C$.

Status: a result of this project, with cited input Volume 5, Lemma 4.5.1. The method is standard. We do not claim that the statement is new. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* (1) Fix $i$, a basis $b_1, \dots, b_m$ of $\Gamma_i$, and let $y_j = x^{b_j}$, so that $k(x^{\Gamma_i}) = k(y)$. Let $S_i \subseteq H_F$ be the set of the series with support in $\Gamma_i$ and with a finite number of support points below each real bound. If we write $u^n$ for $X^{\sum_jn_jb_j}$, then $S_i$ is the field $S$ of Volume 5, Section 4.5, for the variables $u_1, \dots, u_m$ with the values $b_1, \dots, b_m$, which are linearly independent over $\mathbb{Q}$. Its sums and products are those of $H_F$, and so is its valuation. By Volume 5, Lemma 4.5.1, $S_i$ is complete, and the map $y_j \mapsto X^{b_j}$ gives an embedding of $k(y)$ in $S_i$ that respects the valuations. The field $S_i$ is henselian (fact (b)), and $L_i$ is a henselization of $k(y)$. By fact (a) this embedding extends to exactly one embedding $\iota_i \colon L_i \to S_i$ that respects the valuations. By fact (a) for the henselian field $H_F$, it is also the only embedding of $L_i$ in $H_F$ that extends the map on $k(y)$ and respects the valuations. For $\gamma = \sum_jn_jb_j \in \Gamma_i$ we have $x^\gamma = \prod_jy_j^{n_j}$, because $\varphi$ is a homomorphism, so $\iota_i(x^\gamma) = X^\gamma$. The restriction of $\iota_{i+1}$ to $L_i$ is an embedding in $H_F$ with $x^\gamma \mapsto X^\gamma$ for $\gamma \in \Gamma_i$, so it is $\iota_i$. So the union of the $\iota_i$ is an embedding $\iota$ of $K_\infty$ with the required properties. Another such embedding agrees with $\iota_i$ on each $L_i$, by the uniqueness. The statement on supports holds because $\iota(L_i) \subseteq S_i$.

(2) Let $c \in C$, and let $(c_n)$ be a sequence in $K_\infty$ with the limit $c$. Since $\nu(\iota(c_n) - \iota(c_l)) = \nu(c_n - c_l)$, the sequence $(\iota(c_n))$ is a Cauchy sequence in the complete field $H_F$. Let $\iota(c)$ be its limit. It does not depend on the sequence, and by continuity $\iota$ respects sums, products and values on $C$. An embedding that respects the valuations is continuous, so the extension is unique.

(3) Take $c' \in K_\infty$ with $\nu(c - c') > B$. Then $\iota(c) - \iota(c')$ has no support point $\le B$, so $\iota(c)$ and $\iota(c')$ have the same coefficients at all $\gamma \le B$. The element $c'$ lies in some $L_i$, so part 1 applies to it.

(4) Each $x^{a_i}$ lies in $K_\infty$, because $a_i \in \Gamma_F$ and $x^{a_i} \in L_j$ for $j$ with $a_i \in \Gamma_j$. So $c_{(n)} \in K_\infty$, and $\iota(c - c_{(n)}) = \sum_{i > n}c_iX^{a_i}$, whose value is $a_{n+1}$. By part 3 each bound has only a finite number of the $a_i$ below it, so $a_n \to \infty$ if the support is infinite. $\square$

**Proposition 3.55.16 (the complete case over $K_\infty$).** In the tame case let $t \in F \cap C$ be transcendental over $K_0$, and assume that $F/k(x, t)$ is finite and separable. Then $F^h = h(K_\infty(t))$, and $F \subseteq C$.

Status: a result of this project, with cited input [Kuh10b, Proposition 2.8] through Lemma 3.55.14. We did not search the literature for this statement, and we do not claim that it is new. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* We apply Lemma 3.55.2 with $\Omega_1 = \hat F$, $B = K_\infty$, $N = h(K_\infty(t))$ and $M = F^h$. The field $C$ is henselian and contains $K_\infty(t)$, so $N \subseteq C$ by Lemma 3.52.1 (1). The field $F^h$ is henselian and contains $K_\infty(t)$, so $N \subseteq F^h$. Hypothesis 1: $N$ is henselian. The compositum $F.N$ in $F^h$ is finite over $N$, because $F/k(x, t)$ is finite and $k(x, t) \subseteq N$. So it is henselian (fact (b)), it contains $F$, and so it contains $h(F) = F^h$. So $F^h = F.N$, and it is finite and separable over $N$, because $F/k(x, t)$ is separable. Hypothesis 2: $N \subseteq C$, and $C$ is the closure of $K_\infty$. Hypothesis 3: $K_B = h(K_\infty) = K_\infty$, because $K_\infty$ is henselian (Lemma 3.52.1 (0)). It is algebraically maximal, and $F^h/K_\infty$ is immediate, by Lemma 3.55.14. Lemma 3.55.2 gives $F^h = N \subseteq C$. So $F \subseteq C$. $\square$

The extension $F/k(x, t)$ need not be immediate here, because the value group of $k(x, t)$ can be smaller than $\Gamma_F$. The next lemma computes it.

**Lemma 3.55.17 (the value group from the support).** In the tame case let $t \in C$, and let $G(t) = \Gamma + \sum_{a \in \operatorname{supp}(t)}\mathbb{Z}a \subseteq \Gamma_F$.

1. $x^\gamma \in h(k(x, t))$ for each $\gamma \in G(t)$.
2. The value group of $k(x, t)$ is $G(t)$.

Status: a result of this project. We do not claim that the statement is new. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* Let $N' = h(k(x, t))$. It is henselian, it contains $k$, and its residue field is $k$. Write $\operatorname{supp}(t) = \{a_1 < a_2 < \cdots\}$ with the coefficients $c_i$, as in Lemma 3.55.15 (4).

(1) We show $x^{a_i} \in N'$ by induction on $i$. Assume that $x^{a_j} \in N'$ for $j < i$. Then $z = t - \sum_{j < i}c_jx^{a_j}$ lies in $N'$, and $\iota(z)$ has the least support point $a_i$, so $\nu(z) = a_i$. The order of $a_i$ modulo $\Gamma$ is an integer $d$ prime to $p$, and $da_i = w(n)$ for some $n \in \mathbb{Z}^m$. Let $y = x^{a_i} \in F^h \subseteq \hat F$. Then $y^d = \varphi(da_i) = x^n \in k(x) \subseteq N'$, and $\nu(y) = a_i = \nu(z)$. By Lemma 3.55.10 (3) with $\Omega = \hat F$, $y \in N'$. So $x^a \in N'$ for each $a \in \operatorname{supp}(t)$, and also $x^n \in N'$ for $n \in \mathbb{Z}^m$. Since $\varphi$ is a homomorphism, $x^\gamma \in N'$ for each $\gamma \in G(t)$.

(2) By part 1, $G(t) \subseteq \Gamma_{N'} = \Gamma_{k(x, t)}$, because $N'/k(x, t)$ is immediate. For the other inclusion let $G_n = \Gamma + \sum_{i \le n}\mathbb{Z}a_i$. It is finitely generated of rational rank $m$, so it is free of rank $m$. So $k(x^{G_n})$ is a monomial field with the value group $G_n$, and $h(k(x^{G_n}))$ has the value group $G_n$. Let $K^* = \bigcup_nh(k(x^{G_n}))$. Its value group is $\bigcup_nG_n = G(t)$. The truncations $t_{(n)} = \sum_{i \le n}c_ix^{a_i}$ lie in $k(x^{G_n}) \subseteq K^*$, and by Lemma 3.55.15 (4) they converge to $t$, or $t$ is one of them. So $t$ lies in the closure $\bar K^*$ of $K^*$ in $\hat F$, which is a subfield. So $k(x, t) \subseteq \bar K^*$. For $c \in \bar K^*$ with $c \ne 0$ take $c' \in K^*$ with $\nu(c - c') > \nu(c)$. Then $\nu(c) = \nu(c') \in G(t)$. So $\Gamma_{k(x, t)} \subseteq G(t)$. $\square$

**Lemma 3.55.18 (the choice of $t$).** In the tame case let $t \in F \cap C$ be such that $(x, t)$ is a $p$-basis of $F$. Then there is $t' \in F \cap C$ such that $(x, t')$ is a $p$-basis of $F$ and $G(t') = \Gamma_F$.

Status: a result of this project. We did not search the literature for this statement, and we do not claim that it is new. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* Let $K_0 = k(x)$. By Lemma 3.55.5 (2), $t$ is transcendental over $K_0$ and $F/K_0(t)$ is finite and separable. By Proposition 3.55.16, $F \subseteq C$. By Lemma 3.55.17 (2) and the fundamental inequality, $(\Gamma_F : G(t)) \le [F : K_0(t)]$ is finite. The group $\Gamma_F/G(t)$ is a quotient of $\Gamma_F/\Gamma$, so the order of each of its elements is prime to $p$. It is enough to find $t_1 \in F \cap C$ such that $(x, t_1)$ is a $p$-basis and $G(t_1) \supsetneq G(t)$: then we repeat, and the finite index $(\Gamma_F : G(t))$ drops at each step, so the process stops with $G(t') = \Gamma_F$.

Step 1 (a larger group). Assume that $G(t) \ne \Gamma_F$. Take $\delta \in \Gamma_F \setminus G(t)$ and $z \in F$ with $\nu(z) = \delta$, and let $w = z^p$. Then $\iota(w) = \iota(z)^p$, so $\operatorname{supp}(w) = p\operatorname{supp}(z)$, and it contains $p\delta$. Let $G^* = \Gamma + \sum_{a \in \operatorname{supp}(t) \cup \operatorname{supp}(w)}\mathbb{Z}a \subseteq \Gamma_F$. It contains $G(t) + \mathbb{Z}p\delta$. The order $e$ of $\delta$ modulo $G(t)$ is prime to $p$, so $1 = ae + bp$ with integers $a, b$, and $\delta = a(e\delta) + b(p\delta) \in G(t) + \mathbb{Z}p\delta$. So $\delta \in G^*$, and $G^* \supsetneq G(t)$.

Step 2 (the perturbations). For $\epsilon \in k^\times$ let $t_\epsilon = t + \epsilon^pw = t + (\epsilon z)^p$. Then $F^p(x, t_\epsilon) = F^p(x, t) = F$, so $(x, t_\epsilon)$ is a $p$-basis by Lemma 3.55.5 (2). Also $t_\epsilon \in F \subseteq C$, and $\operatorname{supp}(t_\epsilon) \subseteq \operatorname{supp}(t) \cup \operatorname{supp}(w)$, so $G(t_\epsilon) \subseteq G^*$.

Step 3 (a bound on the degree). The element $w$ is algebraic over $K_0(t)$. Let $P(T, W) \in K_0[T, W]$ be a nonzero polynomial with $P(t, w) = 0$, and let $D_0$ be its total degree. The substitution $T \mapsto T - \epsilon^pW$ is an invertible linear change of variables, so $\tilde P(T, W) = P(T - \epsilon^pW, W)$ is a nonzero polynomial in $K_0[T, W]$ of total degree $D_0$. The element $t_\epsilon$ is transcendental over $K_0$ (Step 2 and Lemma 3.55.5 (2)), so $\tilde P(t_\epsilon, W) \in K_0(t_\epsilon)[W]$ is a nonzero polynomial of degree at most $D_0$ in $W$, and $\tilde P(t_\epsilon, w) = P(t, w) = 0$. So $[K_0(t_\epsilon, w) : K_0(t_\epsilon)] \le D_0$. Since $K_0(t_\epsilon, w) = K_0(t, w)$, we get $[F : K_0(t_\epsilon)] \le [F : K_0(t, w)]\,D_0 \le D$ with $D = [F : K_0(t)]\,D_0$. This bound does not depend on $\epsilon$. By the fundamental inequality and Lemma 3.55.17 (2), $(G^* : G(t_\epsilon)) \le (\Gamma_F : G(t_\epsilon)) \le D$.

Step 4 (the bad values of $\epsilon$). Assume that $G(t_\epsilon) \ne G^*$. The finite abelian group $G^*/G(t_\epsilon)$ is not trivial, and its order is at most $D$. Let $\ell$ be a prime that divides its order. Then $\ell \le D$, and the group has a quotient of order $\ell$, because its $\ell$-part $A$ is a nontrivial finite abelian $\ell$-group, so $A/\ell A \ne 0$. So $G(t_\epsilon) \subseteq M$ for a subgroup $M$ of $G^*$ of index $\ell$. The group $G^*$ is torsion free of rational rank $m$, so by Lemma 3.55.6 (3) there is only a finite number of such $M$ for all primes $\ell \le D$. Fix $M$. We show that at most one value $\epsilon^p$ has $G(t_\epsilon) \subseteq M$. Let $\epsilon_1^p \ne \epsilon_2^p$ be two such values. Let $a \in \operatorname{supp}(t) \cup \operatorname{supp}(w)$, and let $c_a$ and $d_a$ be the coefficients of $X^a$ in $\iota(t)$ and $\iota(w)$. The coefficient of $X^a$ in $\iota(t_{\epsilon_j})$ is $c_a + \epsilon_j^pd_a$. If both are $0$, then $(\epsilon_1^p - \epsilon_2^p)d_a = 0$, so $d_a = 0$ and $c_a = 0$, which is false. So $a$ lies in $\operatorname{supp}(t_{\epsilon_1})$ or in $\operatorname{supp}(t_{\epsilon_2})$, and so $a \in M$. With $\Gamma \subseteq G(t_{\epsilon_1}) \subseteq M$ this gives $G^* \subseteq M$, which is false. So the set of the bad values $\epsilon^p$ is finite. The map $\epsilon \mapsto \epsilon^p$ is injective on $k$, and $k$ is infinite. So there is $\epsilon \in k^\times$ with $G(t_\epsilon) = G^*$. Let $t_1 = t_\epsilon$. $\square$

*Remark on the degree.* One can also bound $[F : K_0(t_\epsilon)]$ by the degree of the divisor of poles of $t_\epsilon$ in the function field $F$ of one variable over $K_0$, with the degrees of the places taken over $K_0$ (H. Stichtenoth, Algebraic function fields and codes, Chapter 1). If $w$ is algebraic over $K_0$, then $w$ has no poles. The elementary bound of Step 3 avoids this theory.

**Proposition 3.55.19 (the tame complete case).** In the tame case assume that some $t \in F$ such that $(x, t)$ is a $p$-basis of $F$ lies in $C$. Let $t'$ be as in Lemma 3.55.18. Then $F^h = h(k(x, t'))$. So $k(x, t') \subseteq F \subseteq k(x, t')^h$, and M($F$) holds, $F$ has a good ring, and $\nu$ has local uniformization on $F$.

Status: a result of this project, with cited input [Kuh10b, Proposition 2.8] through Lemma 3.55.14, and with Proposition 3.50.7 and its input Theorem 3.47.2 for the last step. Proposition 5.12.5 removes the input [Kuh10b, Proposition 2.8] from this proposition and from Lemma 3.55.18 (Remark 5.12.6, item 4), and the proof of Theorem 5.1.1 does not use the last step. We did not search the literature for this statement, and we do not claim that it is new. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

*Proof.* Let $N'' = h(k(x, t'))$. By Lemma 3.55.17 (1) and $G(t') = \Gamma_F$, the field $N''$ contains $x^\gamma$ for each $\gamma \in \Gamma_F$. So $k(x^{\Gamma_i}) \subseteq N''$, and $L_i \subseteq N''$ by Lemma 3.52.1 (1). So $K_\infty \subseteq N''$. By Lemma 3.55.5 (2), $t'$ is transcendental over $K_0$ and $F/k(x, t')$ is finite and separable. Proposition 3.55.16 for $t'$ gives $F^h = h(K_\infty(t')) \subseteq N''$. Also $N'' \subseteq F^h$, because $F^h$ is henselian and contains $k(x, t')$. So $F^h = N''$. As in the proof of Proposition 3.55.3, part 2, this gives $k(x, t') \subseteq F \subseteq k(x, t')^h$. The values of the $x_i$ are linearly independent over $\mathbb{Q}$, so Proposition 3.50.7 gives M($F$), a good ring and local uniformization. $\square$

If $\Gamma_F$ is finitely generated and the values of $x$ are a basis of $\Gamma_F$, then $\Gamma = \Gamma_F$, $K_\infty = L_0 = h(K_0)$, and $C$ is the closure of $K_0$ in $\hat F$ by (M2). Then $t \in C$ if and only if $\Lambda(t) = \infty$, and Proposition 3.55.19 gives Proposition 3.55.3 again for these fields. Proposition 3.55.19 is in the direction of [KK09, Theorem 1.5], but the base $K_\infty$ is not a function field over $k$, and we did not compare the statements.

### Examples

**Example 3.55.20 (the complete case with $\Gamma_F \cong \mathbb{Z}^2$).** Let $m = 2$, and let $H = k((X^\Gamma))$ be the field of Hahn of Section 3.54 with $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt{2}$. Let $x_1 = X^1$ and $x_2 = X^{\sqrt{2}}$, so $\nu(x_1) = 1$ and $\nu(x_2) = \sqrt{2}$, and let $K_0 = k(x_1, x_2) \subseteq H$. Let $t = \sum_{n \ge 1}x_1^{n!} = x_1 + x_1^2 + x_1^6 + x_1^{24} + \cdots \in H$, and let $E = K_0(t)$.

First, $x_1, x_2, t$ are algebraically independent over $k$. The element $t$ lies in the subfield $k((x_1))$ of the series with support in $\mathbb{Z}$, and it is transcendental over $k(x_1)$ by Volume 3, Lemma 1.6.5, as in Example 3.50.16. If $x_2$ were algebraic over $k((x_1))$, then the value group of a finite extension of $k((x_1))$ would contain $\sqrt{2}$, but this value group lies in $\mathbb{Q}$ (Volume 3, Corollary 2.1.3). So $x_2$ is transcendental over $k((x_1)) \supseteq k(x_1, t)$.

Second, $E/K_0$ is immediate, because $\Gamma \subseteq \Gamma_E \subseteq \Gamma$ and the residue field of $H$ is $k$. The truncations $t_n = \sum_{j \le n}x_1^{j!}$ lie in $K_0$, and $\nu(t - t_n) = (n+1)!$. So $\Lambda(t) = \infty$.

Third, let $\theta_1 = -\sum_{j \ge 0}t^{p^j} \in H$. This sum converges, because $\nu(t^{p^j}) = p^j$. Then $\theta_1^p - \theta_1 = -\sum_{j \ge 1}t^{p^j} + \sum_{j \ge 0}t^{p^j} = t$. Let $\theta = x_2^{-1} + \theta_1$. Then $\theta^p - \theta = x_2^{-p} - x_2^{-1} + t$, and $\nu(\theta) = -\sqrt{2}$, because $\nu(\theta_1) = 1$. Let $F = E(\theta) = E(\theta_1) \subseteq H$. The polynomial $X^p - X - t$ has no root in $E = K_0(t)$. Indeed, let $r = P(t)/Q(t)$ be a root with coprime $P, Q \in K_0[T]$. Then $P^p - PQ^{p-1} = TQ^p$. If $\deg P > \deg Q$, the left side has the degree $p\deg P$ and the right side has the degree $p\deg Q + 1$, which is impossible. If $\deg P \le \deg Q$, the left side has a degree at most $p\deg Q$, which is again impossible. The roots of $X^p - X - t$ are $\theta_1 + i$ with $i \in \mathbb{F}_p$, so a monic factor of degree $j$ with $0 < j < p$ over $E$ would have the coefficient $-(j\theta_1 + c)$ at $X^{j-1}$ with $c \in \mathbb{F}_p$, and $\theta_1$ would lie in $E$. So $[F : E] = p$, and $F/E$ is separable. The field $F$ lies in $H$, so $F/K_0$ is immediate. Proposition 3.55.3 applies: $F \subseteq E^h$, and M($F$) holds.

Here the conclusion can also be seen directly. The polynomial $X^p - X - t$ has the reduction $X^p - X$, with the simple root $0$, so by Hensel's lemma it has a root of positive value in $h_H(E)$. The only root of positive value in $H$ is $\theta_1$, because the other roots $\theta_1 + i$ have the value $0$. So $\theta_1 \in h_H(E)$ and $F \subseteq h_H(E)$.

The Krasner step of Lemma 3.55.2 looks like this. Let $N = h_H(E)$, $\alpha = \theta$ and $f = X^p - X - (x_2^{-p} - x_2^{-1} + t)$. The conjugates of $\theta$ are $\theta + i$ with $i \in \mathbb{F}_p^\times$, and $\nu(\theta - (\theta + i)) = 0$. So $\rho = 0$ and $\sigma = 0 - p\min(0, -\sqrt{2}) = p\sqrt{2}$. Let $g_n = X^p - X - (x_2^{-p} - x_2^{-1} + t_n) \in K_0[X]$. Its constant coefficient differs from that of $f$ by $t - t_n$, with the value $(n+1)!$. For $p = 2$ we have $\sigma = 2.828427$, rounded to six places, and $n = 2$ gives $(n+1)! = 6 > \sigma$. Let $\beta_n' = -\sum_{j \ge 0}t_n^{p^j}$, which lies in $h_H(K_0)$ by Hensel's lemma as above, and $\beta_n = x_2^{-1} + \beta_n'$. Then $g_n(\beta_n) = 0$. The element $\theta - \beta_n = \theta_1 - \beta_n'$ has a positive value and satisfies $(\theta_1 - \beta_n')^p - (\theta_1 - \beta_n') = t - t_n$, so $\nu(\theta - \beta_n) = (n+1)! > \rho$. Krasner's lemma gives $N(\theta) = N(\beta_n) = N$.

This statement is not in Lean.

**Example 3.55.21 (the group $\mathbb{Z}[1/\ell]$).** Let $m = 1$, let $\ell \ne p$ be a prime, and let $H' = k((X^{\mathbb{Q}}))$ be the field of Hahn with exponents in $\mathbb{Q}$, as in Example 3.46.17. Let $x = X$ and $t = \sum_{n \ge 0}X^{a_n}$ with $a_n = n + \ell^{-n}$, that is, $t = X + X^{1 + 1/\ell} + X^{2 + 1/\ell^2} + \cdots$. The exponents increase, and only a finite number of them lie below each bound. Let $F = k(x, t) \subseteq H'$.

First, $\Gamma_F = \mathbb{Z}[1/\ell]$. The series with exponents in $\mathbb{Z}[1/\ell]$ form a subfield of $H'$ that contains $x$ and $t$, so $\Gamma_F \subseteq \mathbb{Z}[1/\ell]$. Let $N = h_{H'}(F)$; the field $H'$ is complete (Lemma 3.54.1 (1) for the group $\mathbb{Q}$), so it is henselian. We show $X^{a_n} \in N$ by induction on $n$. Assume that $X^{a_j} \in N$ for $j < n$. Then $z_n = t - \sum_{j < n}X^{a_j} \in N$ has the value $a_n$. The element $y = X^{a_n}$ satisfies $y^{\ell^n} = X^{n\ell^n + 1} = x^{n\ell^n + 1} \in N$, and $\nu(y) = \nu(z_n)$. By Lemma 3.55.10 (3) with $d = \ell^n$, which is prime to $p$, $y \in N$. So $\Gamma_N$ contains all $a_n$, and so $a_n - n = \ell^{-n}$. So $\Gamma_F = \Gamma_N = \mathbb{Z}[1/\ell]$. If $t$ were algebraic over $k(x)$, the fundamental inequality would give $(\Gamma_F : \mathbb{Z}) \le [F : k(x)] < \infty$, but $(\mathbb{Z}[1/\ell] : \mathbb{Z})$ is infinite. So $t$ is transcendental, and $F$ is in the Setting with $m = 1$. Its value group is not finitely generated, so Proposition 3.55.7 (2) does not apply.

Second, $\Gamma_F/p\Gamma_F \cong \mathbb{Z}/p\mathbb{Z}$, because $\ell$ is a unit modulo $p$, and the class of $\nu(x) = 1$ is not $0$. So we are in the tame case with $\Gamma = \mathbb{Z}$. We take $\hat F$ to be the closure of $F$ in $H'$, so that $F^h = N$. The elements $X^{\ell^{-n}} = X^{a_n}/X^n$ lie in $N$, so we can take $\varphi(\gamma) = X^\gamma$ in Lemma 3.55.11. Then $K_\infty = \bigcup_nh(k(X^{\ell^{-n}}))$, and by the uniqueness in Lemma 3.55.15 (1) the map $\iota$ is the inclusion of $K_\infty$ in $H'$. The truncations $\sum_{j \le n}X^{a_j}$ lie in $K_\infty$ and converge to $t$, so $t \in C$, $\operatorname{supp}(t) = \{a_n\}$, and $G(t) = \mathbb{Z} + \sum_n\mathbb{Z}a_n = \mathbb{Z}[1/\ell]$, in agreement with Lemma 3.55.17. Here $F = k(x, t)$ itself, so Proposition 3.50.7 (3) gives M($F$) at once, and Lemma 3.55.18 gives $t' = t$ (Exercise 3).

Third, a contrast. Let $u = X$ and $y = \sum_{i \ge 1}u^{1 - \ell^{-i}}$ as in Example 3.46.17, and let $F' = k(u, y) \subseteq H'$. By Example 3.46.17, $\Gamma_{F'} = \mathbb{Z}[1/\ell]$, and $F'$ is in the tame case with $x = u$. As above, $X^{\ell^{-n}}$ lies in $h_{H'}(F')$: take $z \in F'$ with $\nu(z) = \ell^{-n}$ and apply Lemma 3.55.10 (3) with $d = \ell^n$ to $X^{\ell^{-n}}$, whose $\ell^n$-th power is $u$. So we can again take $\varphi(\gamma) = X^\gamma$, and $\iota$ is the inclusion. Let $C'$ be the field $C$ for $F'$. By Lemma 3.55.15 (3), each $c \in C'$ has a finite number of support points below $1$. The support of $y$ has an infinite number of points below $1$. So $\operatorname{supp}(y - c)$ has a point below $1$, and $\nu(y - c) < 1$ for each $c \in C'$. So $y \notin C'$. If some $t_2 \in F' \cap C'$ gave a $p$-basis $(u, t_2)$, then Proposition 3.55.16 would give $F' \subseteq C'$, which is false. So Proposition 3.55.19 does not apply to $F'$. Here the supremum of $\nu(y - c)$ over $c \in K_\infty$ is $1$, because the truncations of $y$ lie in $K_\infty$. So $y$ has a finite distance to $K_\infty$, and this section does not treat this case. For this field M($F'$) holds by Theorem 3.47.2 (3), because $F'$ is in case (a) of Setting RF. This is a valuation of a surface, and local uniformization of surfaces is known [Abh56s].

This statement is not in Lean.

### What this section does not prove

- The section does not prove that each field of the Setting with a finitely generated value group has the property M. By Corollary 3.55.8 the case $\Lambda(t) < \infty$ remains. It is the base of Section 3.53, and for it Sections 3.53 and 3.54 give only partial results, for one Artin-Schreier defect step. Problems 3.50.20 and 3.53.20 stay open.
- For a value group that is not finitely generated, the section treats only the tame case with an element $t \in F \cap C$ (Proposition 3.55.19). The finite distance over $K_\infty$ is not treated. Example 3.55.21 shows that it occurs already for $m = 1$.
- The wild case $\dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F < m$ is not treated. In this case $\Gamma_F/\Gamma$ has $p$-torsion for each choice of $x$ with independent values, and the remark after Lemma 3.55.9 shows that the new variables of a ramified step are not monomials in roots of the old ones.
- Transcendence defect $2$ or more, that is, $\operatorname{trdeg}_kF \ge m + 2$ for a value group of rational rank $m$, is not treated.
- The section does not prove local uniformization or resolution of singularities in characteristic $p$ in dimension 4 or more. These problems stay open.

### Exercises

1. Let $F = k(y)$ with the valuation $\operatorname{ord}_y$, and let $x = y^p + y^{p+1}$. Show that $x$ is $p$-independent in $F$, but that $\nu(x) = p \in p\Gamma_F$. So the converse of Lemma 3.55.4 is false.
2. Show that $\mathbb{Z}^2$ has exactly $\ell + 1$ subgroups of index $\ell$, so that the bound of Lemma 3.55.6 (3) is attained. Show that $\mathbb{Z}[1/\ell]$ has no subgroup of index $\ell$, and that for a prime $q \ne \ell$ its only subgroup of index $q$ is $q\mathbb{Z}[1/\ell]$.
3. Let $\ell \ne p$, let $\Gamma_F = \mathbb{Z}[1/\ell]$, and let $\nu(x) = 1$, as in Example 3.55.21. Show that each subgroup of finite index of $\mathbb{Z}[1/\ell]$ that contains $\mathbb{Z}$ is $\mathbb{Z}[1/\ell]$. (Hint: $\mathbb{Z}[1/\ell]/\mathbb{Z}$ is divisible, and a finite divisible abelian group is $0$.) Conclude that in Lemma 3.55.18 we have $G(t) = \Gamma_F$ for each $t$, so that $t' = t$.
4. Show that Lemma 3.55.10 (2) is false for $d = p$: in the henselian field $k((s))$ the element $1 + s$ has no $p$-th root. (Hint: Lemma 3.54.1 (2).)
5. In the remark after Lemma 3.55.9, show that $x_1 = y_1^p/(1 - y_1^{p-1})$ and $\nu(y_1) = \nu(x_1)/p$.

### Status

- Lemmas 3.55.1, 3.55.4, 3.55.5, 3.55.6, 3.55.10 and 3.55.12 are known or elementary. We give the proofs. Lemma 3.55.5 is in [Mat, Section 26].
- Lemma 3.55.2 is a standard argument (the continuity of roots and Krasner's lemma), as in the proof of Lemma 3.45.11.
- Proposition 3.55.3 is known in substance: its local uniformization is a case of [KK09, Theorem 1.5]. We give a proof with the tools of the handbook. A reading inside the project (research notes, full-reading-2-chapter3) checked it line by line, with Lemmas 3.55.1 and 3.55.2 and the facts (M1) and (M2). It found no false step.
- Proposition 3.55.7 and Lemma 3.55.9 are elementary consequences of the lemmas before them and of Volume 5, Corollary 4.5.6. We do not claim that they are new.
- Theorem 3.55.13 is quoted from [Kuh10b, Proposition 2.8]. Its statement was checked in the paper. Its proof was not checked.
- Corollary 3.55.8, Lemmas 3.55.11, 3.55.14, 3.55.15, 3.55.17 and 3.55.18, and Propositions 3.55.16 and 3.55.19 are results of this project, with cited input [Kuh10b, Proposition 2.8] (for Lemma 3.55.14 and the statements that use it), Volume 5, Lemma 4.5.1 and Corollary 4.5.6. For Proposition 3.55.19 and Lemma 3.55.18, Proposition 5.12.5 gives a second proof without [Kuh10b, Proposition 2.8]. We did not search the literature for these statements, and we do not claim that they are new. The proofs are new, and they are not yet in a journal.
- Examples 3.55.20 and 3.55.21 are computed by hand.
- Lemma 3.55.4, part 2 of Proposition 3.55.3 and the fact (M1) are in the main branch of the Lean project (the declarations named there). Part 2 of Proposition 3.55.3 and the fact (M1) are from the pull requests tamnd/singularity-lean#571 and tamnd/singularity-lean#575, which are merged. The fact (M1) is proved for $p$ prime. Part 2 of Proposition 3.55.3 is proved for $p$ prime from the named hypothesis `HenselizationDense`, and tamnd/singularity-lean#578 proves this hypothesis. The other statements are not in Lean.
- The proofs were read inside the project only. An outside expert has not yet read them. The map has no nodes for the new statements yet.

### Notes and references

The method is the lemma of Krasner over a base that is dense and algebraically maximal, together with $p$-bases and the monomials of a value group whose quotient by the group of the parameters has no $p$-torsion.

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Used: Theorem 1.5, for the relation of Propositions 3.55.3 and 3.55.19 to the literature.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, through Volume 5, Corollary 4.5.6 (the henselization of a monomial field is defectless and algebraically maximal).
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), arXiv 1003.5639. Used: Proposition 2.8 and the definition of a tame extension in Section 2, in the numbering of the arXiv version 1003.5639v1, as Theorem 3.55.13.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations and Hensel's lemma (facts (a) and (b) of Section 3.45), the defect, and the field of Hahn. Also the conjugacy of the extensions of a valuation to a normal extension, in step 3 of the Lean proof of (M1).
- [Har] R. Hartshorne, Algebraic Geometry. Used: Chapter I, Theorem 4.8A (a finitely generated extension of a perfect field is separably generated), and Chapter II, Theorem 8.6A (the dimension of the module of differentials), in Lemma 3.55.5.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 26 ($p$-bases and separably generated extensions), for Lemma 3.55.5.
- [Abh56s] S. Abhyankar, Local uniformization on algebraic surfaces over ground fields of characteristic $p \ne 0$, Ann. of Math. 63 (1956), 491-526. Used only in remarks: local uniformization of surfaces.
- The remark after Lemma 3.55.18 mentions the book of H. Stichtenoth, Algebraic function fields and codes, Chapter 1. No proof uses it.
