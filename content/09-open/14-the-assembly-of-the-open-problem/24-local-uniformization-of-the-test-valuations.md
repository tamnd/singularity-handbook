---
title: "Local uniformization of the test valuations"
nodes: [SG0000001E]
sources: [Mat, San13]
status: drafted
drafted_by: writer
reviewed_by: []
---

## Local uniformization of the test valuations

Section 14.23 reduces local uniformization of the test valuations of Examples 14.9.20 and 14.9.22 to the statement SK of Definition 14.23.6, which is the claim of the preprint [San13] for these data. This section asks whether SK holds in characteristic $p$ for these two valuations. We read the uses of characteristic zero in [San13], and then we try a direct proof. The direct proof closes the two cases. It uses the key polynomials of Proposition 14.23.1 on the regular local rings of $F$ and on their completions, and it does not use the monomialization theorems of [San13]. The results are these.

1. Let $\ell \ne p$ be a prime and $n \ge 1$. The substitution $u = U^\ell$, $X = U^{\ell - 1}(1 + X_1)$ turns the key polynomial $Q_n$ of Proposition 14.23.1 into $U^{(\ell - 1)\ell^n}Q_{n-1}(U; X_1)E_n$, where $E_n \in k[U, X_1]$ has the constant term $\ell^{\ell^{n-1}}$ (Lemma 14.24.1). The constant term is a unit of $k$ because $\ell \ne p$. For $\ell = p$ the same substitution gives the factor $X_1^{p-1}$, which vanishes at the origin (Remark 14.24.2).
2. A chart along two parameters and a Perron step built from charts keep a regular local ring of $F$ that is dominated by $\nu$ (Lemmas 14.24.4 and 14.24.5). The completion of such a ring maps to the Hahn field, and $\ell$-th roots of units exist in it for $\ell \ne p$ (Lemma 14.24.6).
3. One plane at a time, Perron steps make the first key polynomials of a coordinate into a monomial in one parameter times a unit (Proposition 14.24.8). Each element of $k[x_1, \dots, x_4]$ is a sum of products of key polynomials whose values are pairwise distinct (Lemma 14.24.9). Two parameters with values that are linearly independent over $\mathbb{Q}$ make finitely many monomials totally ordered by divisibility (Lemma 14.24.10).
4. Both test valuations have local uniformization (Theorem 14.24.11). The proof uses only the setting of Examples 14.9.20 and 14.9.22: $k = \bar{\mathbb{F}}_p$, and the primes $\ell_j$ are different from $p$ and pairwise distinct. It does not use SK, HD, M, DM or the henselization.

So the answer to the question of this section is the following. Local uniformization of the two test valuations holds without condition. SK itself, as Definition 14.23.6 states it, stays open, because our chains of rings change the regular system of parameters in a way that the framed sequences of [San13] do not allow, and they treat only elements of $k[x_1, \dots, x_4]$ (Remark 14.24.12). Remark 14.24.13 lists the uses of characteristic zero in [San13]. Remark 14.24.14 gives the consequences for Remark 14.14.16, for HD and for the halves of Definition 14.14.17. Remark 14.24.15 explains why the method does not extend to the classes of K3.a and K3.b. Kernel K3, kernel G, kernel P and Target T0 stay open.

### The setting

We keep the setting and the notation of Sections 14.14 and 14.23. So $k = \bar{\mathbb{F}}_p$, $F = k(x_1, \dots, x_4)$, and $\varphi \colon F \to H_G$ is the embedding of Example 14.9.20 or of Example 14.9.22, with $\varphi(x_1) = u$ and $\nu = \nu \circ \varphi$ on $F$. We use $r$, $\lambda_j$ for $j > r$, and the polynomials $Q_n(x_1; x_j) \in k[x_1, x_j]$ of Proposition 14.23.4, part 4. The residue field of $\nu$ on $F$ is $k$ (Proposition 14.23.4, part 2). For a polynomial $Q_n \in k[u][X]$ of Proposition 14.23.1 we write $Q_n(u; X)$, and we substitute elements of any $k$-algebra for $u$ and $X$. We write $\beta^{(\ell)}_n = (\ell^{n+1} - \ell^{-n-1})/(\ell + 1)$ for the number $\beta_n$ of Proposition 14.23.1 for the prime $\ell$. So $\nu(Q_n(x_1; x_j)) = \beta^{(\lambda_j)}_n$, by Proposition 14.23.1, part 2. In Example 14.9.22 we have $\nu(x_2) = \sqrt 2$.

For a prime $\ell \ne p$ and an integer $m \ge 0$ we put

$$y^{(m)} = \sum_{i \ge 1}u^{\ell^{-m}(1 - \ell^{-i})} \in H_G .$$

So $y^{(0)} = y_\ell$ and $\nu(y^{(m)}) = (\ell - 1)\ell^{-m-1}$. The first term of $y^{(m)}$ is $u^{(\ell - 1)\ell^{-m-1}}$, and the quotient of the other terms by it is $\sum_{i \ge 2}u^{\ell^{-m-1}(1 - \ell^{1-i})} = y^{(m+1)}$. So

$$y^{(m)} = u^{(\ell - 1)\ell^{-m-1}}\big(1 + y^{(m+1)}\big). \qquad (14.24.\mathrm{a})$$

### The reduction identity

**Lemma 14.24.1 (the reduction identity).** Let $\ell \ne p$ be a prime, and let $n \ge 1$. Then there is a polynomial $E_n \in k[U, X_1]$ with

$$Q_n\big(U^\ell; U^{\ell - 1}(1 + X_1)\big) = U^{(\ell - 1)\ell^n}\,Q_{n-1}(U; X_1)\,E_n(U, X_1)$$

in $k[U, X_1]$, and $E_n(0, 0) = \ell^{\ell^{n-1}}$. In particular $E_n(0, 0) \ne 0$ in $k$.

Status: proved here, given Proposition 14.23.1, part 1.

Lean: proved in a more general form (tamnd/singularity-lean#702). `Singularity.T0KummerKeyPolynomials.exists_reduction_identity` proves the identity over each commutative ring $R$ in place of $k$, for each $\ell \ge 2$ and each $n \ge 1$, with $E_n \in R[U, X_1]$ and $E_n(0, 0) = \ell^{\ell^{n-1}}$. In Lean $\ell$ need not be a prime, and $Q_n$ is the Lean definition of Proposition 14.23.1. `Singularity.T0KummerKeyPolynomials.exists_reduction_identity_isUnit` proves that $E_n(0, 0)$ is a unit of $R$ if $\ell$ is a unit of $R$. `Singularity.T0KummerKeyPolynomials.isUnit_natCast_of_charP` proves that $\ell$ is a unit of $R$ if $R$ has prime characteristic $p$ and $\ell \ne p$ is a prime. So $E_n(0, 0) \ne 0$ in $k$. For $\ell = p$ the identity also holds, but $E_n(0, 0) = 0$ in $k$. The Lean proof does the computation of the proof above in $\mathbb{C}[t, X_1]$. It gets $E_n$ over $\mathbb{Z}$ as the quotient of a division by the monic polynomial $Q_{n-1}$, so it does not use the invariance under $t \mapsto \xi t$. The two identities of Remark 14.24.2 are `Singularity.T0KummerKeyPolynomials.reduction_two_one` and `Singularity.T0KummerKeyPolynomials.reduction_two_two`.

*Proof.* Let $t$ be an indeterminate, and let $P_n$ be as in Proposition 14.23.1. That proposition gives $Q_n(u; X) = \prod_{\zeta \in \mu_{\ell^n}}(X - P_n(\zeta t))$ for $t = u^{\ell^{-n}} \in H_G$. Both sides are polynomials in $t$ and $X$, and $u^{\ell^{-n}}$ is transcendental over $k$, so $Q_n(t^{\ell^n}; X) = \prod_\zeta(X - P_n(\zeta t))$ in $k[t, X]$. Put $U = t^{\ell^{n-1}}$, so $U^\ell = t^{\ell^n}$, and put $D = (\ell - 1)\ell^{n-1}$. The exponents of $P_n(T) = \sum_{i=1}^nT^{\ell^n - \ell^{n-i}}$ are at least $D$, so $P_n(T) = T^DR(T)$ with

$$R(T) = \sum_{i=1}^nT^{\ell^{n-1} - \ell^{n-i}} = 1 + P_{n-1}(T).$$

For $\zeta \in \mu_{\ell^n}$ put $\varepsilon_\zeta = \zeta^D = \zeta^{-\ell^{n-1}}$. Then $\varepsilon_\zeta \in \mu_\ell$, and $\varepsilon_\zeta = 1$ if and only if $\zeta \in \mu_{\ell^{n-1}}$. With $X = U^{\ell - 1}(1 + X_1) = t^D(1 + X_1)$ each factor is

$$X - P_n(\zeta t) = t^D\big(1 + X_1 - \varepsilon_\zeta R(\zeta t)\big).$$

The product of the $\ell^n$ powers $t^D$ is $t^{D\ell^n} = U^{(\ell - 1)\ell^n}$. For $\zeta \in \mu_{\ell^{n-1}}$ the factor in brackets is $X_1 - P_{n-1}(\zeta t)$, and the product of these factors is $Q_{n-1}(t^{\ell^{n-1}}; X_1) = Q_{n-1}(U; X_1)$, by Proposition 14.23.1 for $n - 1$. Let $E_n \in k[t, X_1]$ be the product of the other factors, over the $\zeta$ with $\varepsilon_\zeta \ne 1$. This gives the identity in $k[t, X_1]$.

We show $E_n \in k[U, X_1]$. Let $\xi \in \mu_{\ell^{n-1}}$. Then $\varepsilon_{\zeta\xi} = \varepsilon_\zeta$, so the substitution $t \mapsto \xi t$ maps the factor of $\zeta$ to the factor of $\zeta\xi$, and it permutes the factors of $E_n$. So $E_n(\xi t, X_1) = E_n(t, X_1)$. Take $\xi$ of order $\ell^{n-1}$, which exists because $\ell \ne p$. The coefficient of $t^iX_1^j$ is multiplied by $\xi^i$, so it is zero unless $\ell^{n-1}$ divides $i$. So $E_n \in k[U, X_1]$, and the identity holds in $k[U, X_1]$.

At $t = 0$ and $X_1 = 0$ we have $R(0) = 1$, because the exponents of $R$ for $i \ge 2$ are positive. So the factor of $\zeta$ becomes $1 - \varepsilon_\zeta$. Each $\varepsilon \in \mu_\ell$ with $\varepsilon \ne 1$ is $\varepsilon_\zeta$ for exactly $\ell^{n-1}$ elements $\zeta$. The product $\prod_{\varepsilon \ne 1}(1 - \varepsilon)$ is the value at $1$ of $\prod_{\varepsilon \ne 1}(T - \varepsilon) = T^{\ell - 1} + \cdots + T + 1$, so it is $\ell$. So $E_n(0, 0) = \ell^{\ell^{n-1}}$, and this is not zero in $k$, because $\ell \ne p$. $\square$

**Remark 14.24.2 (the role of $\ell \ne p$).** For $\ell = 2$ we have $Q_1 = X^2 - u$ and $Q_2 = X^4 - 2uX^2 - 4u^2X + u^2 - u^3$ (Proposition 14.23.1). The identity of Lemma 14.24.1 reads

$$Q_1\big(U^2; U(1 + X_1)\big) = U^2X_1(2 + X_1), \qquad Q_2\big(U^2; U(1 + X_1)\big) = U^4Q_1(U; X_1)\big((X_1 + 2)^2 + U\big).$$

So $E_1 = 2 + X_1$ and $E_2 = (X_1 + 2)^2 + U$, with the constant terms $2$ and $4$. For $p = 3$ these are units of $k$, and the proof below works for $\ell = 2$ and $p = 3$. We checked both identities, and the cases $(\ell, n) = (2, 3), (3, 1), (3, 2)$ and $(5, 1)$, by a computer division over $\mathbb{Z}$. For $\ell = p$ the test valuations do not exist, because $y_p$ is algebraic over $k(u)$ (Remark 14.14.1). The identity itself holds for $\ell = p$, but the unit claim fails: the substitution turns $X^p - u^{p-1}$ into $U^{p(p-1)}\big((1 + X_1)^p - 1\big) = U^{p(p-1)}X_1^p$ in characteristic $p$, so the factor $E_1 = X_1^{p-1}$ vanishes at the origin. The $p$-th root of Lemma 14.24.6, part 5, does not exist either.

### Regular local rings of $F$ along $\nu$

**Definition 14.24.3 (a $\nu$-model).** A *$\nu$-model* is a regular local ring $S = A_{\mathfrak{m}_\nu \cap A}$, where $A$ is a finitely generated $k$-algebra with $k[x_1, \dots, x_4] \subseteq A \subseteq \mathcal{O}_\nu$. Then $\operatorname{Frac}A = F$, $S \subseteq \mathcal{O}_\nu$ and $\mathfrak{m}_S = \mathfrak{m}_\nu \cap S$. The ring $A/(\mathfrak{m}_\nu \cap A)$ lies in the residue field $k$ of $\nu$ and contains $k$, so it is $k$. So $S$ has residue field $k$, and $\dim S = \operatorname{trdeg}_kF = 4$ [Mat, Theorem 5.6]. So a local ring of this form is a $\nu$-model if and only if its maximal ideal has 4 generators. The ring $T = k[x_1, \dots, x_4]_{(x_1, \dots, x_4)}$ of Section 14.23 is a $\nu$-model with the regular system of parameters $x = (x_1, \dots, x_4)$.

**Lemma 14.24.4 (a chart).** Let $S$ be a $\nu$-model with a regular system of parameters $(z_1, z_2, z_3, z_4)$ and $\nu(z_2) \ge \nu(z_1)$. Put $\tau = z_2/z_1 \in \mathcal{O}_\nu$, and let $r \in k$ be its residue. Let $B = S[\tau]$, and let $S' = B_{\mathfrak{m}_\nu \cap B}$. Then $S'$ is a $\nu$-model that contains $S$, $\mathfrak{m}_{S'} \cap S = \mathfrak{m}_S$, and $(z_1, \tau - r, z_3, z_4)$ is a regular system of parameters of $S'$.

Status: proved here, given [Mat, Theorem 5.6].

Lean: not in Lean.

*Proof.* Let $S = A_{\mathfrak{p}}$ as in Definition 14.24.3. Write $z_i = a_i/s$ with $a_i \in A$ and $s \in A \setminus \mathfrak{p}$, and put $A' = A[a_2/a_1]$. Then $\tau = a_2/a_1$, $A'$ is a finitely generated $k$-algebra in $\mathcal{O}_\nu$, and $B$ is the localization of $A'$ at the elements of $A \setminus \mathfrak{p}$. These elements have value $0$, so $S' = A'_{\mathfrak{m}_\nu \cap A'}$. Let $\mathfrak{q} = \mathfrak{m}_\nu \cap B$ and $I = (z_1, \tau - r, z_3, z_4)B$. The four elements have positive value, so $I \subseteq \mathfrak{q}$. In $B/I$ we have $z_2 = z_1\tau = 0$, so the image of $\mathfrak{m}_S$ is zero, and the image of $\tau$ is $r \in k$. So $B/I$ is generated by the image of $S/\mathfrak{m}_S = k$, and it is $k$ or $0$. It is not $0$, because $I \subseteq \mathfrak{q} \ne B$. So $I$ is a maximal ideal, and $I = \mathfrak{q}$. So $\mathfrak{m}_{S'} = \mathfrak{q}S'$ has the 4 generators $z_1, \tau - r, z_3, z_4$, and $S'$ is a $\nu$-model with this regular system of parameters, by Definition 14.24.3. Finally $\mathfrak{m}_{S'} \cap S = \mathfrak{m}_\nu \cap S = \mathfrak{m}_S$. $\square$

The order of the parameters does not matter, so the lemma also applies to $z_1/z_2$ when $\nu(z_1) \ge \nu(z_2)$. A *chain of charts* is a finite sequence of $\nu$-models $S_0 \subseteq S_1 \subseteq \cdots$ in which each ring arises from the one before by Lemma 14.24.4, for some regular system of parameters of that ring.

**Lemma 14.24.5 (a Perron step).** Let $S$ be a $\nu$-model with a regular system of parameters $(z_1, z_2, z_3, z_4)$. Assume that $\nu(z_1) = p_0\delta$ and $\nu(z_2) = q_0\delta$ with a real $\delta > 0$ and coprime integers $p_0, q_0 \ge 1$. Let $\alpha, \beta$ be the integers with $p_0\beta - q_0\alpha = 1$ and $0 \le \alpha < p_0$. Then $1 \le \beta \le q_0$, and there is a chain of charts from $S$ to a $\nu$-model $S'$ with the following properties. The elements $a = z_1^\beta z_2^{-\alpha}$ and $w = z_1^{-q_0}z_2^{p_0}$ lie in $S'$. The element $w$ is a unit of $S'$ with a residue $r_0 \ne 0$, and $\nu(a) = \delta$. The tuple $(a, w - r_0, z_3, z_4)$ is a regular system of parameters of $S'$, and $z_1 = a^{p_0}w^\alpha$ and $z_2 = a^{q_0}w^\beta$.

Status: proved here, given Lemma 14.24.4. This is the classical algorithm of Perron.

Lean: not in Lean.

*Proof.* The integer $\alpha$ is the residue of $-q_0^{-1}$ modulo $p_0$, and $\beta = (1 + q_0\alpha)/p_0$. So $\beta \ge 1$, and $\beta \le (1 + q_0(p_0 - 1))/p_0 < q_0 + 1$. The two equations for $z_1$ and $z_2$ follow from $p_0\beta - q_0\alpha = 1$ by a direct computation, and $\nu(w) = 0$, $\nu(a) = (p_0\beta - q_0\alpha)\delta = \delta$. So the residue of $w$ is not zero. We prove the rest by induction on $p_0 + q_0$.

If $p_0 = q_0 = 1$, then $\alpha = 0$, $\beta = 1$, $a = z_1$ and $w = z_2/z_1$. Lemma 14.24.4 with $\tau = w$ gives the claim with one chart.

If $p_0 < q_0$, apply Lemma 14.24.4 with $\tau = z_2/z_1$. Its value is $(q_0 - p_0)\delta > 0$, so its residue is $0$, and $(z_1, \tau, z_3, z_4)$ is a regular system of parameters of the new ring. The pair $(p_0, q_0 - p_0)$ is coprime with a smaller sum. Induction gives $\alpha', \beta'$ with $p_0\beta' - (q_0 - p_0)\alpha' = 1$ and $0 \le \alpha' < p_0$, and a chain of charts to $S'$ with the elements $z_1^{\beta'}\tau^{-\alpha'} = z_1^{\beta' + \alpha'}z_2^{-\alpha'}$ and $z_1^{-(q_0 - p_0)}\tau^{p_0} = z_1^{-q_0}z_2^{p_0}$. Put $\alpha = \alpha'$ and $\beta = \beta' + \alpha'$. Then $p_0\beta - q_0\alpha = 1$ and $0 \le \alpha < p_0$, so these are the integers of the lemma, and the two elements are $a$ and $w$.

If $p_0 > q_0$, apply Lemma 14.24.4 with $\tau = z_1/z_2$, of value $(p_0 - q_0)\delta > 0$, and use the regular system of parameters $(\tau, z_2, z_3, z_4)$. Induction for the pair $(p_0 - q_0, q_0)$ gives $\alpha', \beta'$ with $(p_0 - q_0)\beta' - q_0\alpha' = 1$, $0 \le \alpha' < p_0 - q_0$ and $1 \le \beta' \le q_0$, and the elements $\tau^{\beta'}z_2^{-\alpha'} = z_1^{\beta'}z_2^{-\beta' - \alpha'}$ and $\tau^{-q_0}z_2^{p_0 - q_0} = z_1^{-q_0}z_2^{p_0}$. Put $\alpha = \alpha' + \beta'$ and $\beta = \beta'$. Then $p_0\beta - q_0\alpha = 1$ and $0 \le \alpha \le (p_0 - q_0 - 1) + q_0 < p_0$, and the two elements are $a$ and $w$. $\square$

**Lemma 14.24.6 (completions of $\nu$-models).** Let $S$ be a $\nu$-model with a regular system of parameters $z = (z_1, \dots, z_4)$, let $\hat S$ be its completion with the maximal ideal $\hat{\mathfrak{m}}$, and let $c = \min_i\nu(z_i) > 0$.

1. $\hat S$ is a complete regular local domain with residue field $k$, and $S \subseteq \hat S$. The homomorphism $k[[Z_1, \dots, Z_4]] \to \hat S$ with $Z_i \mapsto z_i$ is an isomorphism. For each $b \in S$, $b\hat S \cap S = bS$.
2. There is a homomorphism of $k$-algebras $\hat\varphi \colon \hat S \to H_G$ that agrees with $\varphi$ on $S$ and maps $\hat{\mathfrak{m}}^N$ into $\{a : \nu(a) \ge cN\}$ for each $N$.
3. For $g \in \hat S$, the residue of $\hat\varphi(g)$ is the residue $g(0) \in k$ of $g$. So $g$ is a unit if and only if $\nu(\hat\varphi(g)) = 0$, and $\nu(\hat\varphi(g)) > 0$ if and only if $g \in \hat{\mathfrak{m}}$.
4. Let $S'$ be a $\nu$-model with $S \subseteq S'$ and $\mathfrak{m}_{S'} \cap S = \mathfrak{m}_S$, with the map $\hat\varphi'$ of part 2. Then the inclusion extends to a local homomorphism $\iota \colon \hat S \to \hat S'$, and $\hat\varphi' \circ \iota = \hat\varphi$.
5. Let $m \ge 1$ be an integer with $p \nmid m$, and let $w \in \hat S$ have residue $1$. Then there is exactly one $\omega \in \hat S$ with residue $1$ and $\omega^m = w$. The element $\hat\varphi(\omega)$ is the only $m$-th root of $\hat\varphi(w)$ in $H_G$ with residue $1$.

Status: proved here, given Volume 1, Proposition 4.3.1, Theorem 4.3.3, Lemma 4.4.3 and Theorem 4.4.6, [Mat, Theorem 14.3] and Lemma 14.23.2.

Lean: not in Lean.

*Proof.* (1) By Volume 1, Proposition 4.3.1, $\hat S$ is local with maximal ideal $\mathfrak{m}_S\hat S$ and residue field $k$, the map $S \to \hat S$ is injective, and $b\hat S \cap S = bS$. By Volume 1, Theorem 4.3.3, $\hat S$ is regular of dimension 4, so it is a domain [Mat, Theorem 14.3]. The field $k \subseteq S$ is a coefficient field of $\hat S$, and the $z_i$ generate $\hat{\mathfrak{m}}$, so the homomorphism is surjective (Volume 1, Theorem 4.4.6). Its kernel $P$ is a prime ideal with $\dim k[[Z]]/P = 4 = \dim k[[Z]]$. A nonzero $P$ would add the step $0 \subsetneq P$ below each chain of primes that contain $P$, so $P = 0$.

(2) By part 1 and Lemma 14.23.2, part 2, with $b_i = \varphi(z_i)$, there is a homomorphism $\hat\varphi$ with $\hat\varphi(z_i) = \varphi(z_i)$ and the bound on $\hat{\mathfrak{m}}^N$. It agrees with $\varphi$ on $k[z_1, \dots, z_4]$. Let $g \in S$ and $N \ge 0$. The ring $S/\mathfrak{m}_S^{N+1}$ is spanned over $S/\mathfrak{m}_S = k$ by the monomials in $z$ of degree at most $N$, so $g = g_N + r_N$ with $g_N \in k[z]$ and $r_N \in \mathfrak{m}_S^{N+1}$. Each element of $\mathfrak{m}_S^{N+1}$ is a sum of terms $sz^\gamma$ with $s \in S$ and $|\gamma| = N + 1$, so $\nu(\varphi(r_N)) \ge c(N + 1)$, and $\nu(\hat\varphi(r_N)) \ge c(N + 1)$. So $\nu(\varphi(g) - \hat\varphi(g)) \ge c(N + 1)$ for each $N$, and $\varphi(g) = \hat\varphi(g)$.

(3) Write $g = g(0) + g_1$ with $g_1 \in \hat{\mathfrak{m}}$. Then $\nu(\hat\varphi(g_1)) \ge c > 0$ by part 2. Since $\hat S$ is local, the claims follow.

(4) The inclusion maps $\mathfrak{m}_S^N$ into $\mathfrak{m}_{S'}^N$, so it induces maps $S/\mathfrak{m}_S^N \to S'/\mathfrak{m}_{S'}^N$ and a local homomorphism $\iota$ of the inverse limits. Let $c'$ be the number of part 2 for $S'$, and $c'' = \min(c, c')$. The homomorphisms $\hat\varphi' \circ \iota$ and $\hat\varphi$ agree on $S$, since both equal $\varphi$ there, and both map $\hat{\mathfrak{m}}^N$ into $\{a : \nu(a) \ge c''N\}$. Each $g \in \hat S$ is $g_N + r_N$ with $g_N \in k[z] \subseteq S$ and $r_N \in \hat{\mathfrak{m}}^{N+1}$. So the two images of $g$ differ by an element of value at least $c''(N + 1)$ for each $N$, and they are equal.

(5) Apply Volume 1, Lemma 4.4.3, to $T^m - w$ and $a_0 = 1$. The value at $1$ is $1 - w \in \hat{\mathfrak{m}}$, and the derivative at $1$ is $m$, a unit since $p \nmid m$. So there is exactly one root $\omega$ with $\omega - 1 \in \hat{\mathfrak{m}}$. By part 3, $\hat\varphi(\omega)$ has residue $1$. The $m$-th roots of $\hat\varphi(w)$ in the field $H_G$ are the products $\zeta\hat\varphi(\omega)$ with $\zeta \in \mu_m \subseteq k$, and the residue of such a product is $\zeta$. $\square$

When $S \subseteq S'$ are $\nu$-models with $\mathfrak{m}_{S'} \cap S = \mathfrak{m}_S$, as in a chain of charts, we write the image under $\iota$ of an element of $\hat S$ with the same letter. The map $\iota$ is local, so it maps units to units, and by part 4 it keeps the values under $\hat\varphi$.

### Processing one plane

**Definition 14.24.7 (a frame).** A *frame* is a tuple $(S, c, v, L)$ of a $\nu$-model $S$, an element $c \in S$ that belongs to a regular system of parameters of $S$, an integer $L \ge 1$ with $p \nmid L$, and an element $v \in \hat S$, such that $v = c\eta$ with a unit $\eta$ of $\hat S$, $v^L = x_1$ in $\hat S$, and $\hat\varphi(v) = u^{1/L}$. Then $\nu(c) = 1/L$. The tuple $(T, x_1, x_1, 1)$ is a frame.

**Proposition 14.24.8 (processing one plane).** Let $j \in \{r + 1, \dots, 4\}$, put $\ell = \lambda_j$, and let $(S, c, v, L)$ be a frame with $\ell \nmid L$. Let $(c, x_j, z, z')$ be a regular system of parameters of $S$, and let $K \ge 1$. Then there are a chain of charts from $S$ to a $\nu$-model $S'$, a frame $(S', c', v', L\ell^K)$ and an element $b' \in S'$ with these properties.

1. $(c', b', z, z')$ is a regular system of parameters of $S'$.
2. $v = v'^{\ell^K}$ in $\hat S'$.
3. For each $n$ with $0 \le n < K$ there are an integer $e_n \ge 0$ and a unit $\varepsilon_n$ of $\hat S'$ with $Q_n(x_1; x_j) = v'^{e_n}\varepsilon_n$.

Status: proved here, given Lemmas 14.24.1, 14.24.4, 14.24.5 and 14.24.6, and Proposition 14.23.1.

Lean: not in Lean.

*Proof.* Write $Q_n$ for $Q_n(x_1; x_j)$ and $L_m = L\ell^m$. We construct, for $m = 0, 1, \dots, K$, a chain of charts from $S$ to a $\nu$-model $S_m$, a frame $(S_m, c_m, v_m, L_m)$, an element $b_m \in S_m$ and an element $X_m \in \hat S_m$ with the following properties. Put $U_m = v_m^L$.

- (i) $(c_m, b_m, z, z')$ is a regular system of parameters of $S_m$, and $v_0 = v_m^{\ell^m}$.
- (ii) $X_m = b_m\theta_m$ with a unit $\theta_m$ of $\hat S_m$, and $\hat\varphi_m(X_m) = y^{(m)}$, with $y^{(m)}$ as in (14.24.a) for the prime $\ell$, where $\hat\varphi_m$ is the map of Lemma 14.24.6 for $S_m$.
- (iii) For $n < m$, $Q_n = v_m^{e}\varepsilon$ with an integer $e \ge 0$ and a unit $\varepsilon$ of $\hat S_m$.
- (iv) For $n \ge m$, $Q_n = v_m^{e}\,Q_{n-m}(U_m; X_m)\,\varepsilon$ with an integer $e \ge 0$ and a unit $\varepsilon$ of $\hat S_m$.

For $m = 0$ take $S_0 = S$, $c_0 = c$, $v_0 = v$ (the element of the given frame), $b_0 = X_0 = x_j$ and $\theta_0 = 1$. Then $U_0 = x_1$, (iv) holds with $e = 0$, and $\hat\varphi(x_j) = y_\ell = y^{(0)}$. For $m = K$ we get the proposition with $S' = S_K$, $c' = c_K$, $v' = v_K$ and $b' = b_K$, since $v = v_0 = v_K^{\ell^K}$ by (i).

Assume the data for some $m < K$, and drop the index $m$: $S$, $c$, $v = c\eta$, $b$, $X = b\theta$, $U = v^L$. Put $\delta = 1/(L\ell^{m+1})$, $p_0 = \ell$ and $q_0 = L(\ell - 1)$. Then $\nu(c) = 1/L_m = p_0\delta$, and $\nu(b) = \nu(y^{(m)}) = q_0\delta$, by part 3 of Lemma 14.24.6 for the unit $\theta$. The integers $p_0, q_0 \ge 1$ are coprime, because $\ell$ is a prime with $\ell \nmid L$. Lemma 14.24.5 for the parameters $(c, b, z, z')$ gives a chain of charts to a $\nu$-model $S^+$, integers $\alpha, \beta$ with $\ell\beta - q_0\alpha = 1$, and elements $a, w \in S^+$ with the regular system of parameters $(a, w - r_0, z, z')$, $w$ a unit with residue $r_0 \ne 0$, $c = a^\ell w^\alpha$ and $b = a^{q_0}w^\beta$.

The formal side. In $\hat S^+$ put $a_f = a\eta^\beta\theta^{-\alpha}$, $\rho = \eta^{-q_0}\theta^\ell$ and $w_f = w\rho$. From $\ell\beta - q_0\alpha = 1$ we get

$$a_f^\ell w_f^\alpha = c\eta = v, \qquad a_f^{q_0}w_f^\beta = b\theta = X, \qquad v^{q_0}w_f = a_f^{\ell q_0}w_f^{\ell\beta} = X^\ell .$$

Apply $\hat\varphi^+$, which keeps the values of $\hat\varphi$ (Lemma 14.24.6, part 4). With $\hat\varphi(v) = u^{\ell\delta}$, $\hat\varphi(X) = y^{(m)}$ and (14.24.a) we get $\hat\varphi^+(w_f) = (y^{(m)})^\ell u^{-q_0\ell\delta} = (1 + y^{(m+1)})^\ell$, since $q_0\delta = (\ell - 1)\ell^{-m-1}$. This has residue $1$, so $w_f$ has residue $1$ (Lemma 14.24.6, part 3). Since $\ell \ne p$, Lemma 14.24.6, part 5, gives $\omega \in \hat S^+$ with residue $1$ and $\omega^\ell = w_f$, and $\hat\varphi^+(\omega) = 1 + y^{(m+1)}$. Put

$$v^+ = a_f\omega^\alpha, \qquad X^+ = \omega - 1, \qquad U^+ = (v^+)^L .$$

Then $(v^+)^\ell = a_f^\ell w_f^\alpha = v$, and $(v^+)^{q_0}\omega = a_f^{q_0}\omega^{q_0\alpha + 1} = a_f^{q_0}w_f^\beta = X$. So

$$U = (U^+)^\ell, \qquad X = (U^+)^{\ell - 1}(1 + X^+), \qquad v^+ = a\eta^+ \text{ with the unit } \eta^+ = \eta^\beta\theta^{-\alpha}\omega^\alpha .$$

We compute $\hat\varphi^+(v^+)$. Its $\ell$-th power is $u^{\ell\delta}$, so $\hat\varphi^+(v^+) = \zeta u^\delta$ with $\zeta \in \mu_\ell$. From $(v^+)^{q_0}\omega = X$ and (14.24.a) we get $\hat\varphi^+(v^+)^{q_0}(1 + y^{(m+1)}) = u^{q_0\delta}(1 + y^{(m+1)})$, so $\zeta^{q_0} = 1$. Since $\ell$ and $q_0$ are coprime, $\zeta = 1$, and $\hat\varphi^+(v^+) = u^\delta = u^{1/L_{m+1}}$. Also $(v^+)^{L_{m+1}} = v^{L_m} = x_1$, and (i) gives $v_0 = v^{\ell^m} = (v^+)^{\ell^{m+1}}$.

The key polynomials. Let $n \ge m + 1$. By (iv), $Q_n = v^eQ_{n-m}(U; X)\varepsilon$. By Lemma 14.24.1 for $n - m \ge 1$, applied with $U^+$ and $X^+$,

$$Q_{n-m}(U; X) = (U^+)^{(\ell - 1)\ell^{n-m}}\,Q_{n-m-1}(U^+; X^+)\,E_{n-m}(U^+, X^+).$$

The elements $U^+$ and $X^+$ lie in the maximal ideal, so $E_{n-m}(U^+, X^+)$ has the residue $E_{n-m}(0, 0) \ne 0$, and it is a unit. With $v = (v^+)^\ell$ and $U^+ = (v^+)^L$ this gives (iv) for $m + 1$. Let $n \le m$. By (iii) or by (iv) for $n = m$, where $Q_0(U; X) = X = (U^+)^{\ell - 1}\omega$, $Q_n$ is a power of $v = (v^+)^\ell$ times a unit. This gives (iii) for $m + 1$.

The new parameter. By (iv) for $m + 1$ and $n = m + 1$, $Q_{m+1} = (v^+)^{e'}X^+\varepsilon'$ with $Q_0(U^+; X^+) = X^+$, an integer $e' \ge 0$ and a unit $\varepsilon'$. So $Q_{m+1} = a^{e'}X^+(\eta^+)^{e'}\varepsilon'$. The element $Q_{m+1}$ lies in $S \subseteq S^+$, so $Q_{m+1} \in a^{e'}\hat S^+ \cap S^+ = a^{e'}S^+$ (Lemma 14.24.6, part 1). Put $b^+ = Q_{m+1}/a^{e'} \in S^+$. Then $b^+ = X^+\theta^+$ with the unit $\theta^+ = (\eta^+)^{e'}\varepsilon'$, since $\hat S^+$ is a domain. We show that $(a, b^+, z, z')$ is a regular system of parameters of $S^+$. Let $J = (a, z, z')\hat S^+$. The maximal ideal of $\hat S$ is generated by $c, b, z, z'$, and $c = a^\ell w^\alpha$ and $b = a^{q_0}w^\beta$ lie in $J$. So $\rho - \rho(0) \in J$, and $w_f - \rho(0)w = (\rho - \rho(0))w \in J$. The residues give $\rho(0)r_0 = 1$. With $\omega = 1 + X^+$ we get

$$1 + \ell X^+ \equiv \omega^\ell = w_f \equiv \rho(0)w = 1 + \rho(0)(w - r_0) \pmod{J + \hat{\mathfrak{m}}_+^2},$$

where $\hat{\mathfrak{m}}_+$ is the maximal ideal of $\hat S^+$. So $X^+ \equiv \ell^{-1}\rho(0)(w - r_0)$ modulo $J + \hat{\mathfrak{m}}_+^2$, with $\ell^{-1}\rho(0) \in k^\times$. The elements $a, w - r_0, z, z'$ span $\hat{\mathfrak{m}}_+/\hat{\mathfrak{m}}_+^2 = \mathfrak{m}_{S^+}/\mathfrak{m}_{S^+}^2$, so $a, X^+, z, z'$ span it, and so do $a, b^+, z, z'$. By Nakayama they generate $\mathfrak{m}_{S^+}$, and they form a regular system of parameters. Put $S_{m+1} = S^+$, $c_{m+1} = a$, $v_{m+1} = v^+$, $b_{m+1} = b^+$, $X_{m+1} = X^+$ and $\theta_{m+1} = \theta^+$. Then $(S_{m+1}, a, v^+, L_{m+1})$ is a frame, and (i) to (iv) hold for $m + 1$. $\square$

The proof uses $\ell \ne p$ in three places: the roots of unity of Lemma 14.24.1 and Proposition 14.23.1, the unit $E_{n-m}(0, 0)$, and the $\ell$-th root $\omega$. It uses $\ell \nmid L$ for the coprime pair $(\ell, L(\ell - 1))$ of the Perron step. By descent, part 3 also holds in $S'$: $Q_n = c'^{e_n}\varepsilon'_n$ with a unit $\varepsilon'_n$ of $S'$, by Lemma 14.24.6, part 1.

### Expansions and monomials

**Lemma 14.24.9 (expansion in key polynomials).** Let $f_1, \dots, f_q \in k[x_1, \dots, x_4]$. There are integers $N_j \ge 0$ for $j > r$ such that each $f_i$ is a finite sum of terms

$$\tau = a\,x_1^s\,x_2^t\prod_{j > r}\prod_{n=0}^{N_j}Q_n(x_1; x_j)^{e_{j,n}}$$

with $a \in k^\times$, integers $s, t \ge 0$, $t = 0$ for Example 14.9.20, and $0 \le e_{j,n} < \lambda_j$, where distinct terms of one $f_i$ have distinct exponents $(s, t, e)$. The value of such a term is $\nu(\tau) = s + t\sqrt 2 + \sum_{j,n}e_{j,n}\beta^{(\lambda_j)}_n$, and terms with distinct exponents have distinct values.

Status: proved here, given Proposition 14.23.1, part 2.

Lean: not in Lean.

*Proof.* Let $D$ be a domain that contains $k[x_1]$, let $\ell = \lambda_j$, and let $N \ge 0$. The products $\prod_{n=0}^NQ_n(x_1; x_j)^{e_n}$ with $0 \le e_n < \ell$ are monic in $x_j$ of degree $\sum_ne_n\ell^n$, and each degree $d < \ell^{N+1}$ occurs exactly once, by the expansion of $d$ in base $\ell$. So each polynomial of $D[x_j]$ of degree less than $\ell^{N+1}$ is a unique $D$-linear combination of these products, by induction on the degree. Apply this to the $f_i$ in $x_4$ over $D = k[x_1, x_2, x_3]$, then to the coefficients in $x_3$ over $k[x_1, x_2]$, and for Example 14.9.20 to the new coefficients in $x_2$ over $k[x_1]$, with $N_j$ large for all polynomials of each stage. The final coefficients lie in $k[x_1]$, or in $k[x_1, x_2]$ for Example 14.9.22, and we expand them in monomials. Collecting equal exponents gives the form.

The value of $\tau$ follows from $\nu(x_1) = 1$, $\nu(x_2) = \sqrt 2$ and Proposition 14.23.1, part 2. Let two exponents $(s, t, e) \ne (s', t', e')$ give the same value. The number $\sqrt 2$ is irrational and the other summands are rational, so $t = t'$. If $e = e'$, then $s = s'$. Otherwise choose $j_0$ and the largest $n_0$ with $d_{j_0,n_0} = e_{j_0,n_0} - e'_{j_0,n_0} \ne 0$. Put $a^{(\ell)}_n = \ell^{n+1}\beta^{(\ell)}_n$, an integer with $a^{(\ell)}_n \equiv -1 \pmod \ell$ (Proposition 14.23.1, part 2), and put $P = \prod_{j \ne j_0}\lambda_j^{N_j+1}$. Multiply the equation of values by $\lambda_{j_0}^{n_0+1}P$. All terms become integers. Modulo $\lambda_{j_0}$ the terms of $s - s'$, of the planes $j \ne j_0$, and of the plane $j_0$ with $n < n_0$ vanish, and the term $d_{j_0,n_0}a^{(\lambda_{j_0})}_{n_0}P$ remains. So $\lambda_{j_0}$ divides $d_{j_0,n_0}P$. The primes $\lambda_j$ are pairwise distinct, so $\lambda_{j_0} \nmid P$, and $0 < |d_{j_0,n_0}| < \lambda_{j_0}$. This is a contradiction. $\square$

**Lemma 14.24.10 (two independent values).** Let $S$ be a $\nu$-model with a regular system of parameters $(c, d, z, z')$ such that $\nu(c)$ and $\nu(d)$ are linearly independent over $\mathbb{Q}$, and let $M \subseteq \mathbb{Z}_{\ge 0}^2$ be finite. Then there are a chain of charts from $S$ to a $\nu$-model $S'$ with a regular system of parameters $(c', d', z, z')$ and an injective map $A \colon M \to \mathbb{Z}_{\ge 0}^2$ with $c^md^t = c'^{m'}d'^{t'}$ for $(m', t') = A(m, t)$, such that the set $A(M)$ is totally ordered by the order of the coordinates.

Status: proved here, given Lemma 14.24.4.

Lean: not in Lean.

*Proof.* The values are distinct. If $\nu(d) > \nu(c)$, apply Lemma 14.24.4 with $\tau = d/c$. Its residue is $0$, the new parameters are $(c, d/c, z, z')$, their values are again independent, and $c^md^t = c^{m+t}(d/c)^t$. So the exponents change by $(m, t) \mapsto (m + t, t)$. In the other case use $c/d$ and $(m, t) \mapsto (m, m + t)$. Both maps are injective and linear with nonnegative entries, so two exponents that are comparable stay comparable. For two exponents that are not comparable, the difference $(\Delta m, \Delta t)$ has entries of opposite signs. After the first map the difference is $(\Delta m + \Delta t, \Delta t)$. Either its entries have the same sign or one is zero, and then the pair is comparable, or $|\Delta m + \Delta t| < |\Delta m|$, and then $|\Delta m| + |\Delta t|$ decreases. The second map is symmetric. So each chart decreases the sum of $|\Delta m| + |\Delta t|$ over the pairs that are not comparable, as long as there is one. After finitely many charts all pairs are comparable. $\square$

If two monomials $c'^{m'}d'^{t'}$ are comparable and distinct, the smaller one divides the larger one and has the smaller value.

### Local uniformization

**Theorem 14.24.11 (local uniformization for the test valuations).** Let $k = \bar{\mathbb{F}}_p$, and let $(F, \nu)$ be the pair of Example 14.9.20 or of Example 14.9.22, with primes $\ell_i$ that are different from $p$ and pairwise distinct. Then $\nu$ has local uniformization: each finite set $Z \subseteq \mathcal{O}_\nu$ has a uniformizing model in the sense of Section 14.5.

Status: proved here, given Proposition 14.24.8, Lemmas 14.24.4, 14.24.6, 14.24.9 and 14.24.10, Proposition 14.23.4 and [Mat, Theorem 5.6]. The hypotheses are those of the examples.

Lean: not in Lean.

*Proof.* Let $Z = \{f_1, \dots, f_q\}$, and drop the elements that are $0$. Write $f_i = g_i/h$ with $g_i, h \in k[x_1, \dots, x_4]$ nonzero. Lemma 14.24.9 for $h, g_1, \dots, g_q$ gives integers $N_j$. Put $K_j = N_j + 1$.

Step 1 (the planes). Start with the frame $(T, x_1, x_1, 1)$ and the regular system of parameters $(x_1, x_2, x_3, x_4)$. Process the planes $j = r + 1, \dots, 4$ in this order by Proposition 14.24.8, with $K = K_j$, the current frame, and the parameters $(c, x_j, z, z')$, where $z, z'$ are the two other current parameters. The proposition replaces $c$ and $x_j$ and keeps $z, z'$. So $x_j$ is still a parameter when its plane comes, and in Example 14.9.22 the parameter $x_2$ is never changed. The integer $L$ of the frame before plane $j$ is a product of powers of the $\lambda_{j'}$ with $j' < j$, so $\lambda_j \nmid L$ and $p \nmid L$. The result is a chain of charts from $T$ to a $\nu$-model $S$ with a frame $(S, c, v, L)$. In $\hat S$ we have $x_1 = v^L$. For each $j > r$ and $n \le N_j$, Proposition 14.24.8, part 3, gives $Q_n(x_1; x_j) = v_j^e\varepsilon$ for the element $v_j$ of the frame after plane $j$, and part 2 of the later planes gives $v_j = v^{e'}$. So $Q_n(x_1; x_j)$ is a power of $v$ times a unit of $\hat S$. With $v = c\eta$, each term $\tau$ of Lemma 14.24.9 is $c^{m(\tau)}x_2^{t(\tau)}$ times a unit of $\hat S$, with $\nu(\tau) = m(\tau)/L + t(\tau)\sqrt 2$. So terms with distinct exponents give distinct pairs $(m, t)$.

Step 2 (Example 14.9.20). Here $t = 0$, and the integers $m(\tau)$ of the terms of one polynomial $g \in \{h, g_1, \dots, g_q\}$ are pairwise distinct. Let $m_0$ be the least one. Then $g = c^{m_0}(\varepsilon_0 + \sum_\tau c^{m(\tau) - m_0}\varepsilon_\tau)$ with units $\varepsilon$ and $m(\tau) > m_0$ in the sum, so $g = c^{m_0}$ times a unit, and $\nu(g) = m_0/L$. Since $\nu(g_i) \ge \nu(h)$, the exponent of $g_i$ is at least that of $h$. So $g_i \in h\hat S \cap S = hS$ (Lemma 14.24.6, part 1), and $f_i \in S$. Put $S^* = S$.

Step 2 (Example 14.9.22). Here $(c, x_2, z, z')$ is a regular system of parameters of $S$, and $\nu(c) = 1/L$ and $\nu(x_2) = \sqrt 2$ are linearly independent over $\mathbb{Q}$. Let $M$ be the set of the pairs $(m(\tau), t(\tau))$ of all terms of $h, g_1, \dots, g_q$. Lemma 14.24.10 gives a chain of charts to a $\nu$-model $S^*$ with parameters $(c', d', z, z')$ in which each term is a monomial $c'^{m'}d'^{t'}$ times a unit of $\hat S^*$, and these monomials are totally ordered by divisibility. For one polynomial $g$ the monomials of its terms are distinct, the least one divides the others, and the quotients lie in the maximal ideal. So $g$ is its least monomial times a unit. For $g_i$ and $h$ these monomials $\mu_i$ and $\mu_h$ are comparable, and $\nu(\mu_i) = \nu(g_i) \ge \nu(h) = \nu(\mu_h)$. So $\mu_h$ divides $\mu_i$, $g_i \in h\hat S^* \cap S^* = hS^*$, and $f_i \in S^*$.

Step 3 (the model). In both cases $S^* = (A_0)_{\mathfrak{q}}$ with $A_0$ a finitely generated $k$-algebra, $k[x_1, \dots, x_4] \subseteq A_0 \subseteq \mathcal{O}_\nu$ and $\mathfrak{q} = \mathfrak{m}_\nu \cap A_0$, and $Z \subseteq S^*$. Write $f_i = c_i/s_i$ with $c_i \in A_0$ and $s_i \in A_0 \setminus \mathfrak{q}$, and put $A = A_0[1/s_1, \dots, 1/s_q]$. Each $s_i$ has value $0$, so $A \subseteq \mathcal{O}_\nu$. Then $A$ is a finitely generated $k$-algebra with $\operatorname{Frac}A = F$ and $Z \subseteq A$, and $A_{\mathfrak{m}_\nu \cap A} = S^*$ is regular. So $A$ is a uniformizing model for $Z$, as in Step 3 of the proof of Theorem 14.23.7. $\square$

The proof uses these hypotheses and no others: $k$ is algebraically closed of characteristic $p$, each $\ell_i$ is different from $p$ (Lemmas 14.24.1 and 14.24.6, part 5), the $\ell_i$ are pairwise distinct (the coprime pairs of Proposition 14.24.8 and the distinct values of Lemma 14.24.9), and, for Example 14.9.22, $\sqrt 2$ is irrational. These are also the hypotheses under which Section 14.23 builds the key polynomials.

### What this gives

**Remark 14.24.12 (SK stays open as stated).** Theorem 14.24.11 replaces Theorem 14.23.7, and it does not prove SK. Item 1 of SK asks, for each $f$ in the power series ring $R = k[[x_1, \dots, x_4]]$, for a local framed sequence in the sense of [San13, Définition 4.2], with the new coordinates of the form recalled in Section 14.23. Our chains of charts are framed blow-ups along two coordinates with representatives in $k$. Between them, Proposition 14.24.8 replaces the parameter $w - r_0$ by $b^+ = Q_{m+1}(x_1; x_j)/a^{e'}$, and this change of parameters is not a step of such a sequence. The theorem also treats only elements of $k[x_1, \dots, x_4]$, which is enough for local uniformization. Item 2 of SK, the principalization of monomial ideals, is replaced by Lemma 14.24.10 and by the total order of the values in Step 2. So SK is still open as a statement, and local uniformization of the test valuations no longer depends on it.

**Remark 14.24.13 (characteristic zero in [San13]).** We read Sections 3 to 7 and Théorème 8.1 of [San13], arXiv version 1, in the arXiv numbering. Characteristic zero enters in these places.

1. Proposition 3.12 assumes $\operatorname{car}(k_\mu) = 0$. Its proof divides by the integer $\delta$ in the element $c_{\delta - 1}/\delta$, and it uses that the prime field of $K$ is $\mathbb{Q}$, to form a noetherian $\mathbb{Q}$-subalgebra generated by coefficients. Corollaire 3.13 follows from it and gives, under $\operatorname{car}(k_\mu) = 0$, a 1-complete set of key polynomials indexed by a finite set or by $\mathbb{N}^*$, so without a limit key polynomial. Proposition 3.11 does not assume characteristic zero. For the test valuations, Propositions 14.23.1 and 14.23.4 give such a set directly.
2. Théorème 5.1 assumes equal characteristic and states no condition on the characteristic. The proofs of Proposition 5.2, Corollaires 5.3 and 5.4, Proposition 5.6 and Proposition 5.7 do not use characteristic zero in a step that we saw. Proposition 5.7 uses Proposition 4.35 and Corollaire 4.27. The proof of Proposition 5.6 uses the hypothesis that the set of key polynomials is 1-complete without a limit key polynomial. In the TeX source of version 1, this sentence replaces an appeal to Corollaire 3.13 under $\operatorname{car}(k_\nu) = 0$, which is commented out.
3. Section 6 treats mixed characteristic and assumes $\nu(p) \notin p\Gamma$. It does not concern us.
4. Section 7 says, before Théorème 7.2, that the result holds independently of the characteristic of $k_\nu$ when a 1-complete set of key polynomials without a limit key polynomial exists.
5. Théorème 8.1 assumes $\operatorname{car}(k_\mu) = 0$ and uses the structure theorem of Cohen. Its proof says that Théorème 5.1 holds in characteristic $0$ and applies it.

So, in the results that SK quotes, characteristic zero enters through Corollaire 3.13, the existence of the key polynomials, and Section 14.23 replaces that for the test valuations. We did not check each step of Sections 4, 5 and 7 in characteristic $p$, and the proof of Theorem 14.24.11 does not use them.

**Remark 14.24.14 (consequences for Section 14.14).** Theorem 14.24.11 has these consequences, and only these.

1. For both test valuations, local uniformization on $F$ holds. So the routes of Remark 14.23.10 are no longer needed for them: statements 1 and 2 of Remark 14.14.16, DM($F_n$), SD($F_N/F$) and SK.
2. For each finite extension $F'$ of $F$ inside $h(F)$, HD($F'/F$) of Definition 14.15.8 holds for these pairs, and so does statement 2 of Remark 14.14.16, because the conclusion holds. Statement 1 of Remark 14.14.16 is a general statement about unions of fields, and it stays open.
3. Each test pair has a step with the full group (Corollary 14.14.5). So it lies in $\mathcal{D}_3$, or in the class of K3.a$^{\mathrm{w}}$ for Example 14.9.20, or in the class of K3.b$^{\mathrm{w}}$ for Example 14.9.22 (Definition 14.14.17). In each case it has local uniformization, so it is not a counterexample to K3.a, K3.a$^{\mathrm{w}}$, K3.b or K3.b$^{\mathrm{w}}$. We still do not know whether it lies in $\mathcal{D}_3$, and we still do not know the type of $t$ over the field $E$ of Corollary 14.14.5.
4. The theorem gives no local uniformization on the fields $F_n = F(u^{\ell^{-n}})$, and no proof of M($F_n$), DM($F_n$) or Iso($F_n/F$).

**Remark 14.24.15 (why the method does not extend to K3.a and K3.b).** The proof uses five properties of the test valuations.

1. Each key polynomial of the coordinate $x_j$ lies in $k[x_1, x_j]$. So each plane involves only the parameter $c$ that carries $x_1$ and the parameter of $x_j$, and the planes do not interact.
2. The degrees $\ell^n$ of the key polynomials are prime to $p$. This gives the unit $E_n(0, 0)$ and the $\ell$-th roots $\omega$. For $\ell = p$ both fail (Remark 14.24.2).
3. The identity of Lemma 14.24.1 is a self-similarity: after one Perron step the key polynomials of $y_\ell$ become those of the same kind of series in the new variable. A general series has no such property.
4. The key polynomials have order type $\omega$, with no limit key polynomial, and their values are known exactly.
5. The primes $\lambda_j$ are pairwise distinct, which gives coprime Perron steps and distinct values of the terms.

A general pair of K3.a or K3.b has none of these properties. Its key polynomials can have coefficients in all earlier variables, degrees divisible by $p$, and limit indices. By the note after Definition 14.14.17, in the class of K3.a$^{\mathrm{w}}$ or K3.b$^{\mathrm{w}}$ each step with the full group has the algebraic approximation type, and the henselization of its first entry carries a defect. By Corollary 14.25.4, the first witness of such a step has the degree $p^e$ with $e \ge 1$, so item 2 fails at the place of the obstruction. The proof here does not touch that defect. So the method proves local uniformization for the two test pairs and for nothing more in K3.a and K3.b. The halves K3.a$^{\mathrm{w}}$, K3.a$^{\mathrm{nf}}$, K3.b$^{\mathrm{w}}$ and K3.b$^{\mathrm{nf}}$ stay open as statements about classes.

### Exercises

1. For $\ell = 3$, show that $Q_1(U^3; U^2(1 + X_1)) = U^6X_1(X_1^2 + 3X_1 + 3)$. So $E_1 = X_1^2 + 3X_1 + 3$, with constant term $3$, a unit for $p = 2$.
2. For $\ell = 2$, verify the identity of Remark 14.24.2 for $Q_2$, with $E_2 = (X_1 + 2)^2 + U$.
3. Run Lemma 14.24.5 for $p_0 = 2$ and $q_0 = 3$. Show that $\alpha = 1$, $\beta = 2$, and that the chain has the charts $z_2/z_1$, then $z_1^2/z_2$, and then the chart that gives $w = z_1^{-3}z_2^2$.
4. In Example 14.9.20 with $\ell_1 = 2$, run Proposition 14.24.8 for the plane $j = 2$ with $K = 1$. Show that the chain consists of the charts $x_1/x_2$ and $x_2^2/x_1$, that $a = x_1/x_2$, $w = x_2^2/x_1$ and $r_0 = 1$, and that $b' = (x_2^2 - x_1)/a^2 = w(w - 1)$. Compare with Exercise 4 of Section 14.23.
5. Show that Lemma 14.24.10 needs its hypothesis: if $\nu(c) = \nu(d)$, the chart $d/c$ has a nonzero residue $r$, and $d = c\,(r + (d/c - r))$ is no longer a monomial in the new parameters.
6. Explain why Theorem 14.24.11 gives HD($F'/F$) for the test valuations, and why it gives no information on HD for other pairs.

### What this section does not prove

- It does not prove SK as Definition 14.23.6 states it, and it does not prove [San13, Théorème 5.1] or [San13, Théorème 7.2] in characteristic $p$.
- It does not decide whether the pairs of Examples 14.9.20 and 14.9.22 lie in $\mathcal{D}_3$, and it does not determine the type of $t$ over the field $E$ of Corollary 14.14.5.
- It does not prove local uniformization on the fields $F_n$, M($F_n$), DM($F_n$), Iso($F_n/F$), or statement 1 of Remark 14.14.16.
- It does not prove kernel K3, K3.a, K3.b, K3.c, any of the six statements of Definition 14.14.17, kernel G, kernel P or Target T0.
- Only Lemma 14.24.1 and the two identities of Remark 14.24.2 are in Lean. The other statements of this section are not in Lean.

### Status

- Lemma 14.24.1: proved here, given Proposition 14.23.1, part 1.
- Remark 14.24.2: a remark, with a computer check of the identities.
- Definition 14.24.3: a definition, with the dimension from [Mat, Theorem 5.6].
- Lemma 14.24.4: proved here, given [Mat, Theorem 5.6].
- Lemma 14.24.5: proved here, given Lemma 14.24.4.
- Lemma 14.24.6: proved here, given Volume 1, Proposition 4.3.1, Theorem 4.3.3, Lemma 4.4.3 and Theorem 4.4.6, [Mat, Theorem 14.3] and Lemma 14.23.2.
- Definition 14.24.7: a definition.
- Proposition 14.24.8: proved here, given Lemmas 14.24.1, 14.24.4, 14.24.5 and 14.24.6, and Proposition 14.23.1.
- Lemma 14.24.9: proved here, given Proposition 14.23.1, part 2.
- Lemma 14.24.10: proved here, given Lemma 14.24.4.
- Theorem 14.24.11: proved here, given the results above and Proposition 14.23.4. It does not use SK, HD, M or DM.
- Remarks 14.24.12 to 14.24.15: remarks.
- An outside expert has not read this section. Lemma 14.24.1 and the two identities of Remark 14.24.2 are in Lean (tamnd/singularity-lean#702).

### Notes and references

The charts of Lemma 14.24.4 are the framed blow-ups of [San13, Section 4] along two coordinates, and Lemma 14.24.5 is the classical algorithm of Perron. The reduction identity of Lemma 14.24.1 is the computation that makes the method work, and we checked it by hand and by a computer division for small $\ell$ and $n$. We give complete proofs of all steps.

- [San13] J.-C. San Saturnino, Uniformisation locale des schémas quasi-excellents de caractéristique nulle, arXiv 1311.3525, version 1, 14 November 2013. Used: Définition 4.2, Propositions 3.11, 3.12, 4.35, 5.2, 5.6 and 5.7, Corollaires 3.13, 4.27, 5.3 and 5.4, Théorèmes 5.1, 7.2 and 8.1, the hypothesis of Section 6, the sentence before Théorème 7.2, and the TeX source of the proof of Proposition 5.6, in Remarks 14.24.12 and 14.24.13. No proof of this section uses it.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Theorem 5.6 (dimension of a domain of finite type), in Definition 14.24.3 and Lemma 14.24.4, and Theorem 14.3 (a regular local ring is a domain), in Lemma 14.24.6.
- Volume 1, Proposition 4.3.1, Theorem 4.3.3, Lemma 4.4.3 (Hensel) and Theorem 4.4.6, in Lemma 14.24.6.
