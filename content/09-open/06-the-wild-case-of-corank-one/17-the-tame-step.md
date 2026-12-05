---
title: The tame step
nodes: []
sources: [Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The tame step

This section proves that the step by a $p$-th root of an element $s$ is good, that is $s \in \mathcal{S}$, if $s$ is a rational function of one coordinate $T$ of a degree less than $p$, with coefficients in the closure $K$ of $k(X)$ (Theorem 6.17.9). The reason is simple. Put $\theta = s^{1/p}$ and $M = \mathbb{F}(\theta)$. The closure $M_1$ of $K(\theta)$ in $M$ is a rational complete field for a plain reason: $(\theta, X)$ is a rational coordinate system of it. The field $M$ is $M_1(T)$, and $T$ is a root of a polynomial of a degree less than $p$ over $M_1$. So $[M : M_1] < p$, and the lemma of Ostrowski shows that $M | M_1$ is totally ramified of a degree that is prime to $p$. Such a tame step keeps a rational complete field rational (Proposition 6.17.8).

This is the case of a small degree. It says nothing new for $p = 2$: then the degree is $1$, and the case of degree $1$ is Proposition 6.11.11, part 4 (Remark 6.17.11). The theorem needs a rational coordinate system in which $s$ is a rational function of one coordinate of a degree less than $p$ over the closure of the other coordinates. We do not know which elements of $\mathbb{F}$ have such a system. So the section does not reach the general element.

For a degree $n \ge p$ with $\partial_T(s) \ne 0$ the same construction works in part. The proofs of Lemma 6.17.3 (for the transcendence of $s$ over $K$) and of Theorem 6.17.9, part 2, do not use $n < p$. So $M_1$ is again a rational complete field with the rational coordinate system $(\theta, X)$, and $M = M_1(T)$ is a finite separable extension of $M_1$, because $T$ is a simple root of $A(Z) - sB(Z)$. But the degree $[M : M_1]$ can then be $p$ or more, and the lemma of Ostrowski does not exclude a defect. This section proves nothing for this case.

The only input from the results of the project is Theorem 3.47.2, part 2, through Proposition 6.17.6. If the ramification index $e = (\Gamma_M : \Gamma_{M_1})$ is $1$, then there is no such input (Remark 6.17.10). The proof does not use distances. So the theorem applies also to elements with a tie in the sense of Definition 6.16.9. Ties occur in its range for $p \ge 3$ (Remark 6.17.17, part 4).

This section does not solve Problem 6.11.13. It does not prove (UP) for any $m \ge 3$. It gives no exact description of the elements that it decides and that the earlier sections do not decide.

### The setting and standard facts

In this section $k$ is algebraically closed of characteristic $p > 0$. We use the notation of Sections 6.11 and 6.12: rational complete fields, rational coordinate systems and the analytic regime (Definition 6.11.7), the set $\mathcal{S}$ (Section 6.11, before Proposition 6.11.11), positive rational coordinate systems and the numbers $q_i$ (Section 6.12), the open class (Section 6.12, before Corollary 6.12.2), and $\operatorname{dist}$. For a valued field $L$ of characteristic $p$ with real values and $s \in L$ we write $d_L(s) = \operatorname{dist}(s, L^p) = \sup_{b \in L}\nu(s - b^p)$, as in Section 6.16, and $d(s)$ for $d_{\mathbb{F}}(s)$. For a rational coordinate system $(T, X)$ we put $\Delta = \bigoplus_i\mathbb{Z}\nu(X_i)$. The closure of a subfield of a complete field is a closed subfield, because the field operations are continuous.

We use these facts of the chapter.

- (F1), (F4) and (F5) of Section 6.1. A finite extension of a complete field of rank one is complete, and the valuation has exactly one extension to it. So a subfield of a complete field that is finite over a complete subfield is closed. If $L | K$ is a finite extension of valued fields, then $[L : K] \ge e(L | K)f(L | K)$. A dense subfield has the same value group and the same residue field (Lemma 3.45.5, part 2). A complete field of rank one is henselian.
- Density is transitive (Section 6.11, by Lemma 3.45.5, part 4).
- The lemma of Ostrowski, Volume 3, Theorem 3.1.4: if $(K, v)$ is henselian, $L | K$ is finite of degree $n$, and the residue field of $K$ has the characteristic $p > 0$, then $n = p^\nu ef$ with $e$ the ramification index, $f$ the degree of the extension of the residue fields and an integer $\nu \ge 0$. We use it only with $f = 1$.
- Lemma 6.2.1: if $L | C$ is a finite extension of fields of characteristic $p$, then $[L : L^p] = [C : C^p]$.
- The facts (P1) and (P2) of Section 6.11 and (P4) of Section 6.12. If $L$ is complete of characteristic $p$, then $L^p$ is complete and closed in $L$. If $u \notin L^p$, then $[L(u^{1/p}) : L] = p$, and a valuation of $L$ has exactly one extension to $L(u^{1/p})$. If $y \in L^\times$ and $p \nmid a$, then $L^p(y^a) = L^p(y)$.
- Lemma 6.11.9, part 1: in the analytic regime each rational coordinate system is a $p$-basis.

Status: these are facts of the chapter and of Volume 3, with their own status. The lemma of Ostrowski is a standard result that Volume 3 quotes from [Kuh-book].

We also use a form of the lemma of Hensel for roots of order prime to $p$. We prove it, because the proof is short.

**Lemma 6.17.1 (roots of units).** Let $L$ be a complete valued field of characteristic $p$ of rank one, let $\ell \ge 1$ be an integer with $p \nmid \ell$, and let $\eta \in L$ with $\nu(\eta) > 0$.

1. There is $\rho \in L$ with $\rho^\ell = 1 + \eta$ and $\nu(\rho - 1) > 0$.
2. Assume also that $k \subseteq L$, that $\nu$ is trivial on $k$, and that the residue field is $k$. Then each $u \in L$ with $\nu(u) = 0$ is an $\ell$-th power in $L$.

Status: a standard fact, a form of the lemma of Hensel. The proof below is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* (1) The prime field $\mathbb{F}_p$ of $L$ is finite, so $\nu$ is trivial on it, and $\nu(\ell) = 0$ because $p \nmid \ell$. Put $\delta = \nu(\eta) > 0$ and $\rho_0 = 1$. We construct $\rho_i \in L$ with $\nu(\rho_i - 1) \ge \delta$ and $\nu(\varepsilon_i) \ge (i + 1)\delta$, where $\varepsilon_i = (1 + \eta) - \rho_i^\ell$. For $i = 0$ we have $\varepsilon_0 = \eta$. Let $\rho_i$ be given. Then $\nu(\rho_i) = 0$. Put $c_i = \varepsilon_i/(\ell\rho_i^{\ell - 1})$ and $\rho_{i+1} = \rho_i + c_i$. Then $\nu(c_i) = \nu(\varepsilon_i) \ge (i + 1)\delta$, and
$$\rho_{i+1}^\ell = \rho_i^\ell + \ell\rho_i^{\ell-1}c_i + r_i = (1 + \eta) - \varepsilon_i + \varepsilon_i + r_i, \qquad r_i = \sum_{j = 2}^\ell\binom{\ell}{j}\rho_i^{\ell - j}c_i^j.$$
Each term of $r_i$ has a value of at least $2\nu(c_i) \ge 2(i + 1)\delta \ge (i + 2)\delta$. So $\varepsilon_{i+1} = -r_i$ has a value of at least $(i + 2)\delta$. Also $\nu(\rho_{i+1} - 1) \ge \min(\nu(\rho_i - 1), \nu(c_i)) \ge \delta$. Since $\nu(\rho_{i+1} - \rho_i) = \nu(c_i) \ge (i + 1)\delta$, the sequence $(\rho_i)$ is a Cauchy sequence. Let $\rho$ be its limit in the complete field $L$. Then $\nu(\rho - 1) \ge \delta > 0$. The map $z \mapsto z^\ell$ is continuous, and $\nu((1 + \eta) - \rho_i^\ell) = \nu(\varepsilon_i) \to \infty$. So $\rho^\ell = 1 + \eta$.

(2) The residue field is $k$, so the residue $\bar u$ of $u$ is an element $u_0 \in k^\times$, and $\nu(u - u_0) > 0$. Put $\eta = u/u_0 - 1$. Then $\nu(\eta) > 0$. The field $k$ is algebraically closed, so $u_0 = a^\ell$ with $a \in k$. By part 1, $1 + \eta = \rho^\ell$ with $\rho \in L$. So $u = (a\rho)^\ell$. $\square$

### The field of the other coordinates

In this subsection $\mathbb{F}$ is a rational complete field of rational rank $m$ of the analytic regime with a rational coordinate system $(T, X) = (T, X_1, \dots, X_m)$, and $K$ is the closure of $k(X)$ in $\mathbb{F}$. Let $\partial_T = \partial_0$ be the derivation of $\mathbb{F}$ for the rational coordinate system $\zeta = (T, X)$, with $\zeta_0 = T$, that Section 6.12 defines before Lemma 6.12.15. So $\partial_T(T) = 1$, $\partial_T(X_i) = 0$ for each $i$, and $\partial_T = 0$ on $\mathbb{F}^p$.

**Lemma 6.17.2 (the field $K$).**

1. $K \subseteq \mathbb{F}^p(X)$.
2. $\partial_T = 0$ on $\mathbb{F}^p(X)$, so $\partial_T = 0$ on $K$.
3. $T$ is transcendental over $K$, and $K(T)$ is dense in $\mathbb{F}$.
4. For $P \in K[Z]$ we have $\partial_T(P(T)) = P'(T)$, where $P'$ is the formal derivative. For $A, B \in K[Z]$ with $B \ne 0$ we have $B(T) \ne 0$ and $\partial_T(A(T)/B(T)) = (A'(T)B(T) - A(T)B'(T))/B(T)^2$.
5. $\Gamma_K = \Delta$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses (P1), (F1), (F4), Lemma 6.2.1 and Lemma 6.11.9, part 1.

This statement is not in Lean.

*Proof.* (1) By (P1), $\mathbb{F}^p$ is complete. Each $X_i$ is a root of $Z^p - X_i^p$ with $X_i^p \in \mathbb{F}^p$, so $\mathbb{F}^p(X)$ is a finite extension of $\mathbb{F}^p$. By (F1) it is complete and closed in $\mathbb{F}$. It contains $k = k^p$, because $k$ is perfect, and it contains each $X_i$. So it contains $k(X)$ and the closure $K$ of $k(X)$.

(2) The derivation $\partial_T$ is $0$ on $\mathbb{F}^p$ and on each $X_i$. By the rule of Leibniz and the rule for quotients it is $0$ on the field $\mathbb{F}^p(X)$ that these elements generate. By part 1 it is $0$ on $K$.

(3) The field $K$ is a closed subfield of the complete field $\mathbb{F}$, so it is complete. Assume that $T$ is algebraic over $K$. Then $K(T)$ is finite over $K$, so by (F1) it is closed in $\mathbb{F}$. It contains $k(T, X)$, which is dense in $\mathbb{F}$. So $K(T) = \mathbb{F}$, and $\mathbb{F} | K$ is finite. By Lemma 6.2.1, $[\mathbb{F} : \mathbb{F}^p] = [K : K^p]$. By (P1), $K^p$ is complete, and $K^p(X)$ is finite over $K^p$, so it is closed in $K$ by (F1). It contains $k$ and $X$, so it contains $k(X)$ and its closure $K$. So $K = K^p(X)$, and the $p^m$ monomials $X^\beta$ with $0 \le \beta_i < p$ span $K$ over $K^p$. So $[K : K^p] \le p^m$. This contradicts $[\mathbb{F} : \mathbb{F}^p] = p^{m+1}$. So $T$ is transcendental over $K$. The field $K(T)$ contains $k(T, X)$, so it is dense in $\mathbb{F}$.

(4) By part 2 the coefficients of $P$ are constants for $\partial_T$. The rule of Leibniz gives $\partial_T(T^i) = iT^{i-1}$, so $\partial_T(P(T)) = P'(T)$. If $B \ne 0$, then $B(T) \ne 0$ by part 3. The rule for quotients gives the formula.

(5) The values $\nu(X_i)$ are linearly independent over $\mathbb{Q}$, and $\nu$ is trivial on $k$. So two different monomials $X^\beta$ and $X^{\beta'}$ have different values. The value of a nonzero element $\sum_\beta a_\beta X^\beta$ of $k[X]$ is therefore the least value $\nu(X^\beta)$ with $a_\beta \ne 0$, and it lies in $\Delta$. So $\nu(k(X)^\times) \subseteq \Delta$, and equality holds because $\nu(X_i) \in \nu(k(X)^\times)$. The field $k(X)$ is dense in $K$, so $\Gamma_K = \Delta$ by (F4). $\square$

**Lemma 6.17.3 (a degree less than $p$).** Let $A, B \in K[Z]$ be coprime with $B \ne 0$, put $n = \max(\deg A, \deg B)$, and assume $1 \le n < p$. Put $s = A(T)/B(T)$.

1. $\partial_T(s) \ne 0$. So $s \notin \mathbb{F}^p(X)$, and $s \notin \mathbb{F}^p$.
2. The polynomial $H(Z) = A(Z) - sB(Z) \in K(s)[Z]$ is not $0$, it has a degree of at most $n$, and $H(T) = 0$.
3. $s$ is transcendental over $K$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Lemma 6.17.2.

This statement is not in Lean.

*Proof.* (1) By Lemma 6.17.2, part 4, $B(T) \ne 0$ and $\partial_T(s) = (A'(T)B(T) - A(T)B'(T))/B(T)^2$. Assume that $\partial_T(s) = 0$. Then $(A'B - AB')(T) = 0$. Since $T$ is transcendental over $K$ (Lemma 6.17.2, part 3), $A'B = AB'$ in $K[Z]$. If $A = 0$, then $A$ and $B$ are coprime only if $B$ is a nonzero constant, so $n = 0$, a contradiction. So $A \ne 0$. Then $A$ divides $A'B$, and $A$ is coprime to $B$, so $A$ divides $A'$. Since $\deg A' < \deg A$, this gives $A' = 0$. Write $A = \sum_ia_iZ^i$. Then $A' = \sum_{i \ge 1}ia_iZ^{i-1}$, and $\deg A \le n < p$, so $i \ne 0$ in $K$ for $1 \le i \le \deg A$. So $a_i = 0$ for $i \ge 1$, and $A = a_0 \in K^\times$. Now $AB' = A'B = 0$ gives $B' = 0$, and the same argument gives $B \in K$. So $n = 0$, a contradiction. So $\partial_T(s) \ne 0$. By Lemma 6.17.2, part 2, $\partial_T = 0$ on $\mathbb{F}^p(X)$, which contains $\mathbb{F}^p$. So $s \notin \mathbb{F}^p(X)$ and $s \notin \mathbb{F}^p$.

(2) The coefficients of $H$ lie in $K(s)$, and $\deg H \le n$. Assume $H = 0$. The polynomial $B$ has a coefficient $b_i \ne 0$, and $a_i = sb_i$ for the coefficient $a_i$ of $A$. So $s = a_i/b_i \in K$, and $\partial_T(s) = 0$ by Lemma 6.17.2, part 2. This contradicts part 1. Finally $H(T) = A(T) - sB(T) = 0$ by the definition of $s$.

(3) By part 2, $T$ is algebraic over $K(s)$. If $s$ were algebraic over $K$, then $T$ would be algebraic over $K$. This contradicts Lemma 6.17.2, part 3. $\square$

### The tame radical step

In this subsection $L$ is a rational complete field of rational rank $m$. We do not assume the analytic regime unless we say so. For a prime $\ell \ne p$ and $\mu \in L^\times$ we write $L(\mu^{1/\ell})$ for the field that a root of $Z^\ell - \mu$ in an algebraic closure generates over $L$. The $\ell$-th roots of unity lie in $k \subseteq L$, so this field does not depend on the choice of the root. For $a \in \mathbb{Z}^m$ and a family $x = (x_1, \dots, x_m)$ we write $x^a = \prod_ix_i^{a_i}$.

**Lemma 6.17.4 (the monomial case).** Let $(t, x)$ be a rational coordinate system of $L$, let $\ell \ne p$ be a prime, and let $b \in \mathbb{Z}^m$ with $\nu(x^b) \notin \ell\Gamma_L$. Then $L' = L((x^b)^{1/\ell})$ is a rational complete field of rational rank $m$, and $[L' : L] = \ell = (\Gamma_{L'} : \Gamma_L)$. It has a rational coordinate system $(t, z, x'_2, \dots, x'_m)$ with $z^\ell = x'_1$, where $x'_i = x^{\beta_i}$ for a basis $(\beta_1, \dots, \beta_m)$ of $\mathbb{Z}^m$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses only (F1) and (F4). It does not use Theorem 3.47.2.

This statement is not in Lean.

*Proof.* We have $b \ne 0$, because $\nu(x^0) = 0 \in \ell\Gamma_L$. Write $b = cb'$ with an integer $c \ge 1$ and a primitive vector $b' \in \mathbb{Z}^m$, that is, the entries of $b'$ have the greatest common divisor $1$. Then $\nu(x^b) = c\nu(x^{b'})$. So $\ell \nmid c$, and $\nu(x^{b'}) \notin \ell\Gamma_L$. Take integers $c'$ and $j$ with $cc' = 1 + \ell j$. Then
$$(x^b)^{c'} = (x^{b'})^{1 + \ell j} = x^{b'}\,(x^{jb'})^\ell, \qquad (x^{b'})^c = x^b.$$
If $w^\ell = x^b$, then $(w^{c'}x^{-jb'})^\ell = x^{b'}$. If $z^\ell = x^{b'}$, then $(z^c)^\ell = x^b$. So $L((x^b)^{1/\ell}) = L((x^{b'})^{1/\ell})$. A primitive vector is the first vector of a basis $\beta_1 = b', \beta_2, \dots, \beta_m$ of $\mathbb{Z}^m$. Put $x'_i = x^{\beta_i}$. The matrix with the rows $\beta_i$ is invertible over $\mathbb{Z}$, so each $x_i$ is a monomial in $x'$, and $k(t, x') = k(t, x)$. The values $\nu(x'_i) = \sum_j\beta_{ij}\nu(x_j)$ are linearly independent over $\mathbb{Q}$, because the $\nu(x_j)$ are linearly independent and the matrix is invertible. The field $k(t, x')$ has the transcendence degree $m + 1$ over $k$ and is generated by $m + 1$ elements, so $t, x'$ are algebraically independent over $k$. So $(t, x')$ is a rational coordinate system of $L$, and $x'_1 = x^{b'}$ has $\nu(x'_1) \notin \ell\Gamma_L$.

Let $z$ be a root of $Z^\ell - x'_1$, and put $L' = L(z)$. Then $[L' : L] \le \ell$. By (F1), $L'$ is complete, and $\nu$ has exactly one extension to $L'$, of rank one. We have $\ell\nu(z) = \nu(x'_1) \in \Gamma_L$. Let $0 < i < \ell$, and assume $i\nu(z) \in \Gamma_L$. Since $\gcd(i, \ell) = 1$, there are integers $r, r'$ with $ri + r'\ell = 1$, so $\nu(z) = ri\nu(z) + r'\ell\nu(z) \in \Gamma_L$, and $\nu(x'_1) = \ell\nu(z) \in \ell\Gamma_L$, a contradiction. So the class of $\nu(z)$ in $\Gamma_{L'}/\Gamma_L$ has the order $\ell$, and $(\Gamma_{L'} : \Gamma_L) \ge \ell$. By (F4), $\ell \ge [L' : L] \ge (\Gamma_{L'} : \Gamma_L)f(L' | L) \ge \ell f(L' | L)$. So $[L' : L] = \ell = (\Gamma_{L'} : \Gamma_L)$ and $f(L' | L) = 1$, that is, the residue field of $L'$ is $k$. The group $\Gamma_{L'}$ contains $\Gamma_L$ with a finite index, so it has the rational rank $m$. The valuation is trivial on $k$.

The field $k(t, z, x'_2, \dots, x'_m)$ contains $k(t, x')$, so it has the transcendence degree $m + 1$, and its $m + 1$ generators are algebraically independent over $k$. The values $\nu(z) = \nu(x'_1)/\ell, \nu(x'_2), \dots, \nu(x'_m)$ are linearly independent over $\mathbb{Q}$. By (F1), $L$ is closed in $L'$, and $k(t, x')$ is dense in $L$. So the closure of $k(t, z, x'_2, \dots, x'_m)$ in $L'$ contains $L$ and $z$, and it is $L(z) = L'$. $\square$

**Lemma 6.17.5 (a good ring gives coordinates).** Let $(T, X)$ be a rational coordinate system of $L$, and put $E = k(T, X) \subseteq L$. Let $R \subseteq E$ be a regular local ring, essentially of finite type over $k$, with fraction field $E$ and dominated by $\nu$, with a regular system of parameters $(x_1, \dots, x_m, t)$ such that $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$. Then $(t, x)$ is a rational coordinate system of $L$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Proposition 3.50.5 only for the algebraic independence of the parameters, and the part of the proof of Proposition 3.50.5 that gives this fact (Steps 1 to 6) does not use Theorem 3.47.2, as the proof of Lemma 6.12.12 says.

This statement is not in Lean.

*Proof.* Let $\mathfrak{m}$ be the maximal ideal of $R$. The ring $R$ is dominated by $\nu$, so $R/\mathfrak{m}$ embeds in the residue field of $E$. This residue field lies between $k$ and the residue field $k$ of $L$, so $R/\mathfrak{m} = k$. The field $E$ is dense in $L$, so $\Gamma_E = \Gamma_L$ by (F4), and it has the rational rank $m$. The field $E$ has the transcendence degree $m + 1$ over $k$. So $(E, \nu)$ is in the Setting of Section 3.50, and $R$ is a good ring of $E$ (Definition 3.50.1). By Proposition 3.50.5, the elements $x_1, \dots, x_m, t$ are algebraically independent over $k$.

The parameters lie in $\mathfrak{m}$, so their values are positive. Put $c = \min(\nu(x_1), \dots, \nu(x_m), \nu(t)) > 0$. We have $\nu \ge 0$ on $R$, and each element of $\mathfrak{m}$ is $\sum_ir_ix_i + r_0t$ with $r_i \in R$, so it has a value of at least $c$. Each element of $\mathfrak{m}^N$ is a sum of products of $N$ elements of $\mathfrak{m}$, so $\nu \ge Nc$ on $\mathfrak{m}^N$. For each $i$ the $k$-vector space $\mathfrak{m}^i/\mathfrak{m}^{i+1}$ is spanned by the monomials of degree $i$ in $(x, t)$, because $R/\mathfrak{m} = k$. By induction on $N$, for each $f \in R$ and $N \ge 1$ there is a polynomial $P_N \in k[x, t]$ with $f - P_N \in \mathfrak{m}^N$. Then $\nu(f - P_N) \ge Nc$. So $k[x, t]$ is dense in $R$. The field operations are continuous, so $k(x, t)$ is dense in the fraction field $E$ of $R$. The field $E$ is dense in $L$, so $k(x, t)$ is dense in $L$ by transitivity. The values $\nu(x_i)$ are linearly independent over $\mathbb{Q}$. So $(t, x)$ is a rational coordinate system of $L$. $\square$

**Proposition 6.17.6 (the tame radical step).** Let $\ell \ne p$ be a prime, and let $\mu \in L$ with $\nu(\mu) \notin \ell\Gamma_L$. Then $L' = L(\mu^{1/\ell})$ is a rational complete field of rational rank $m$, and $[L' : L] = \ell = (\Gamma_{L'} : \Gamma_L)$. If $L$ is of the analytic regime, then $L'$ is of the analytic regime.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Theorem 3.47.2, part 2, which is a result of this project with cited input and is not in a journal. When $\Gamma_L$ is not finitely generated, the proof uses Theorem 3.47.2 in case (a), and this case has no literature support known to the project. In each case where Theorem 6.17.9 is new, the fields to which its proof applies this proposition have value groups that are not finitely generated (Remark 6.17.11, part 4). The case of Lemma 6.17.4 and the monomial classes of Remark 6.17.7 do not depend on Theorem 3.47.2.

This statement is not in Lean.

*Proof.* Let $(T, X)$ be a rational coordinate system of $L$, and put $E = k(X)(T)$. We check that $(E, \nu)$ is in Setting RF (Definition 3.46.1) with $u = X$ and $y = T$. The field $k$ is algebraically closed of characteristic $p$, and $m \ge 1$. The field $K_0 = k(X)$ is a rational function field in $m$ variables, and $T$ is transcendental over it, because $T, X$ are algebraically independent. The valuation $\nu$ is trivial on $k$ and has rank one. Its residue field on $E$ lies between $k$ and the residue field $k$ of $L$, so it is $k$. The values $\nu(X_i)$ are linearly independent over $\mathbb{Q}$. Here $L_0 = k[X^{\pm 1}]$.

The field $E$ is dense in $L$, so $\Gamma_E = \Gamma_L$ by (F4), and this group has the rational rank $m$. So case V of Theorem 3.47.2, part 1 (rational rank $m + 1$) does not occur, and we are in case (a) or case (b). Since $\Gamma_E = \Gamma_L$, there is $f \in E^\times$ with $\nu(f) = \nu(\mu)$. Write $f = f_1/f_2$ with $f_1, f_2 \in k[X^{\pm 1}][T] \setminus \{0\} = L_0[y] \setminus \{0\}$. Apply Theorem 3.47.2, part 2, to $Z = \{f_1, f_2\}$. It gives a ring $R$ with these properties. By (R1), $R$ is essentially of finite type over $k$, its fraction field is $E$, and $\nu$ dominates $R$. By (R2), $R$ is regular with a regular system of parameters $(x_1, \dots, x_m, t)$ such that $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$. By (R3), $f_i = x^{b_i}v_i$ with $b_i \in \mathbb{Z}^m$ and $v_i \in R^\times$. We do not use (R4).

By Lemma 6.17.5, $(t, x)$ is a rational coordinate system of $L$. Each $v_i$ is a unit of $R$, and $\nu$ dominates $R$, so $\nu(v_i) = 0$. Put $b = b_1 - b_2$. Then $\nu(x^b) = \nu(f_1) - \nu(f_2) = \nu(f) = \nu(\mu)$. So $u = \mu/x^b$ has the value $0$. By Lemma 6.17.1, part 2, $u = \rho^\ell$ with $\rho \in L$. So $\mu = x^b\rho^\ell$, and $L(\mu^{1/\ell}) = L((x^b)^{1/\ell})$, with $\nu(x^b) = \nu(\mu) \notin \ell\Gamma_L$. Lemma 6.17.4 gives that $L'$ is a rational complete field of rational rank $m$ with $[L' : L] = \ell = (\Gamma_{L'} : \Gamma_L)$. If $[L : L^p] = p^{m+1}$, then $[L' : L'^p] = p^{m+1}$ by Lemma 6.2.1. $\square$

**Remark 6.17.7 (monomial classes).** The proof of Proposition 6.17.6 uses Theorem 3.47.2 only to find a ring $R$ as in Lemma 6.17.5 with $\nu(\mu) \in \bigoplus_i\mathbb{Z}\nu(x_i) + \ell\Gamma_L$. Let $(T, X)$ be a rational coordinate system of $L$, let $a \in \mathbb{Z}^m$ and $c \in \mathbb{Z}$, and assume that $\nu(\mu) \notin \ell\Gamma_L$ and that $\nu(\mu) - \nu(X^aT^c) \in \ell\Gamma_L$. Then the conclusion of Proposition 6.17.6 holds with no input from Theorem 3.47.2.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Lemma 6.17.1, Lemma 6.17.4, (F1), (F4) and Lemma 6.2.1.

This statement is not in Lean.

*Proof.* Take $g \in L^\times$ with $\nu(\mu) = \nu(X^aT^c) + \ell\nu(g)$. Then $\mu/(X^aT^cg^\ell)$ has the value $0$, so it is $\rho_1^\ell$ with $\rho_1 \in L$ by Lemma 6.17.1, part 2. Put $\rho = g\rho_1$. Then $\mu = X^aT^c\rho^\ell$, and $L(\mu^{1/\ell}) = L((X^aT^c)^{1/\ell})$.

If $\ell \mid c$, write $c = \ell c_1$. Then $\mu = X^a(T^{c_1}\rho)^\ell$, so $L(\mu^{1/\ell}) = L((X^a)^{1/\ell})$, and $\nu(X^a) \notin \ell\Gamma_L$, because $\nu(X^a) - \nu(\mu) \in \ell\Gamma_L$. Lemma 6.17.4 with the coordinates $(T, X)$ and $b = a$ gives the claim.

If $\ell \nmid c$, take integers $c'$ and $j$ with $cc' = 1 + \ell j$, and put $T' = TX^{ac'}$. Then
$$(X^aT^c)^{c'} = T'\,(T^j)^\ell, \qquad T'^c = X^aT^c\,(X^{aj})^\ell.$$
As in the proof of Lemma 6.17.4, this gives $L((X^aT^c)^{1/\ell}) = L(T'^{1/\ell})$. Also $c\nu(T') = \nu(X^aT^c) + \ell\nu(X^{aj})$, which is not in $\ell\Gamma_L$, so $\nu(T') \notin \ell\Gamma_L$. We have $k(T', X) = k(T, X)$, so $(T', X)$ is a rational coordinate system of $L$. Let $z$ be a root of $Z^\ell - T'$, and put $L' = L(z)$. As in the proof of Lemma 6.17.4, the class of $\nu(z)$ in $\Gamma_{L'}/\Gamma_L$ has the order $\ell$, and (F4) gives $[L' : L] = \ell = (\Gamma_{L'} : \Gamma_L)$ and the residue field $k$. By (F1), $L'$ is complete of rank one, and $\Gamma_{L'}$ has the rational rank $m$. The field $k(z, X)$ contains $k(T', X)$, so $z, X$ are algebraically independent over $k$. The closure of $k(z, X)$ in $L'$ contains the closure $L$ of $k(T', X)$ and $z$, so it is $L'$. The values $\nu(X_i)$ are linearly independent over $\mathbb{Q}$. So $(z, X)$ is a rational coordinate system of $L'$. The analytic regime goes over to $L'$ by Lemma 6.2.1. $\square$

**Proposition 6.17.8 (tame and totally ramified extensions).** Let $L' | L$ be a finite extension with $[L' : L] = (\Gamma_{L'} : \Gamma_L) = e$ and $p \nmid e$. Then $L'$ is a rational complete field of rational rank $m$. If $L$ is of the analytic regime, then $L'$ is of the analytic regime.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It depends on Proposition 6.17.6, and so on Theorem 3.47.2, part 2, with the status of Proposition 6.17.6. It needs no input from Theorem 3.47.2 if $e = 1$, or if in each step of the induction below the class of $\nu(c)$ modulo $\ell\Gamma_L$ is a monomial class as in Remark 6.17.7.

This statement is not in Lean.

*Proof.* By (F1), $L'$ is complete, and $\nu$ has exactly one extension to $L'$. By (F4), $e \cdot f(L' | L) \le [L' : L] = e$, so the residue field of $L'$ is $k$. We use induction on $e$. If $e = 1$, then $L' = L$. Let $e > 1$. The group $\Gamma_{L'}/\Gamma_L$ has the order $e$. Take a prime $\ell \mid e$. Then $\ell \ne p$, and the group has an element of the order $\ell$. Take $\beta \in L'$ such that the class of $\nu(\beta)$ has the order $\ell$, and take $c \in L$ with $\nu(c) = \ell\nu(\beta)$. Then $\beta^\ell/c$ has the value $0$. The field $L'$ is complete of characteristic $p$, contains $k$, $\nu$ is trivial on $k$, and the residue field is $k$. So by Lemma 6.17.1, part 2, $\beta^\ell/c = \rho^\ell$ with $\rho \in L'$. Put $\beta_1 = \beta/\rho$. Then $\beta_1^\ell = c$. Assume $\nu(c) \in \ell\Gamma_L$, say $\ell\nu(\beta) = \ell\gamma$ with $\gamma \in \Gamma_L$. The group $\mathbb{R}$ is torsion free, so $\nu(\beta) = \gamma \in \Gamma_L$, a contradiction. So $\nu(c) \notin \ell\Gamma_L$. By Proposition 6.17.6, $L_1 = L(\beta_1) \subseteq L'$ is a rational complete field of rational rank $m$ with $[L_1 : L] = \ell = (\Gamma_{L_1} : \Gamma_L)$. Then $[L' : L_1] = e/\ell = (\Gamma_{L'} : \Gamma_{L_1})$, and $p \nmid e/\ell$. The induction hypothesis for $L' | L_1$ gives that $L'$ is a rational complete field of rational rank $m$. The analytic regime goes over to $L'$ by Lemma 6.2.1. $\square$

### The main theorem

**Theorem 6.17.9 (elements of a small degree in one coordinate).** Let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime with a rational coordinate system $(T, X)$, and let $K$ be the closure of $k(X)$ in $\mathbb{F}$. Let $A, B \in K[Z]$ be coprime with $B \ne 0$, put $n = \max(\deg A, \deg B)$, and assume $1 \le n < p$. Put $s = A(T)/B(T)$, let $\theta = s^{1/p}$ in an algebraic closure of $\mathbb{F}$, put $M = \mathbb{F}(\theta)$, and let $M_1$ be the closure of $K(\theta)$ in $M$.

1. $s \notin \mathbb{F}^p$, and $[M : \mathbb{F}] = p$.
2. $M_1$ is a rational complete field of rational rank $m$ of the analytic regime with the rational coordinate system $(\theta, X)$.
3. $M = M_1(T)$, and $[M : M_1] = (\Gamma_M : \Gamma_{M_1}) = e \le n$. So $M | M_1$ is totally ramified, and $p \nmid e$.
4. $M$ is a rational complete field of rational rank $m$ of the analytic regime. So $s \in \mathcal{S}(\mathbb{F})$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. Parts 1 to 3 use only Lemma 6.17.3, the facts (F1), (F4) and (F5), (P2), Lemma 6.2.1 and the lemma of Ostrowski (Volume 3, Theorem 3.1.4). Part 4 depends on Proposition 6.17.8, and so on Theorem 3.47.2, part 2, which is a result of this project with cited input and is not in a journal. In each case where the theorem is new, the value group of $M_1$ is not finitely generated (Remark 6.17.11, part 4), so the proof uses Theorem 3.47.2 in case (a), and this case has no literature support known to the project. Part 4 needs no input from Theorem 3.47.2 if $e = 1$ (for example in the case of Remark 6.17.10), or if each class in the proof of Proposition 6.17.8 is a monomial class (Remark 6.17.7).

This statement is not in Lean.

*Proof.* (1) By Lemma 6.17.3, part 1, $s \notin \mathbb{F}^p$. By (P2), $[M : \mathbb{F}] = p$.

(2) By (F1), $M$ is complete, and $\nu$ has exactly one extension to $M$, of rank one. We have $M = \mathbb{F}[\theta]$, and the map $a \mapsto a^p$ is a homomorphism of rings. So for $a = \sum_ic_i\theta^i$ with $c_i \in \mathbb{F}$ we get $a^p = \sum_ic_i^ps^i \in \mathbb{F}$. If $\nu(a) = 0$, then the residue of $a^p$ lies in $k$, and it is the $p$-th power of the residue of $a$. The field $k$ is perfect, so the residue of $a$ lies in $k$. So the residue field of $M$ is $k$. Also $p\Gamma_M \subseteq \Gamma_{\mathbb{F}}$, so $\Gamma_M$ has the rational rank $m$.

The field $M_1$ is a closed subfield of the complete field $M$, so it is complete, of rank one, with the valuation trivial on $k$. Its residue field lies between $k$ and $k$. Its value group satisfies $\Delta \subseteq \Gamma_{M_1} \subseteq \Gamma_M$, so it has the rational rank $m$. By Lemma 6.17.3, part 3, $s = \theta^p$ is transcendental over $K$, so $\theta$ is transcendental over $K$, and so over $k(X) \subseteq K$. So $\theta, X_1, \dots, X_m$ are algebraically independent over $k$. The values $\nu(X_i)$ are linearly independent over $\mathbb{Q}$. Each element of $K(\theta)$ is $P(\theta)/Q(\theta)$ with $P, Q \in K[Z]$ and $Q \ne 0$. We approximate the coefficients of $P$ and $Q$ by elements of $k(X)$, which is dense in $K$. Since the field operations are continuous, $k(X, \theta)$ is dense in $K(\theta)$. The field $K(\theta)$ is dense in $M_1$, so $k(\theta, X)$ is dense in $M_1$ by transitivity. So $M_1$ is a rational complete field of rational rank $m$ with the rational coordinate system $(\theta, X)$.

The analytic regime: by part 3, which does not use this paragraph, $M | M_1$ is finite. By Lemma 6.2.1 for $M | M_1$ and for $M | \mathbb{F}$, we get $[M_1 : M_1^p] = [M : M^p] = [\mathbb{F} : \mathbb{F}^p] = p^{m+1}$.

(3) The coefficients of $A$ and $B$ lie in $K \subseteq M_1$, and $s = \theta^p \in M_1$. So $H(Z) = A(Z) - sB(Z)$ lies in $M_1[Z]$. By Lemma 6.17.3, part 2, $H \ne 0$, $\deg H \le n$ and $H(T) = 0$. So $[M_1(T) : M_1] \le n$. The field $M_1(T)$ is finite over the complete field $M_1$, so it is closed in $M$ by (F1). It contains $k(T, X)$, which is dense in $\mathbb{F}$, so it contains $\mathbb{F}$. It contains $\theta$. So $M_1(T) = M$. The field $M_1$ is complete of rank one, so it is henselian by (F5). The residue fields of $M_1$ and $M$ are both $k$, so $f(M | M_1) = 1$. The lemma of Ostrowski (Volume 3, Theorem 3.1.4) gives $[M : M_1] = p^je$ with $e = (\Gamma_M : \Gamma_{M_1})$ and an integer $j \ge 0$. Since $[M : M_1] \le n < p$, we get $j = 0$. So $[M : M_1] = e \le n < p$, and $p \nmid e$.

(4) By parts 2 and 3, Proposition 6.17.8 applies to $L = M_1$ and $L' = M$. So $M$ is a rational complete field of rational rank $m$. By Lemma 6.2.1, $[M : M^p] = [\mathbb{F} : \mathbb{F}^p] = p^{m+1}$. Since $s \notin \mathbb{F}^p$ and $\mathbb{F}(s^{1/p}) = M$, we get $s \in \mathcal{S}(\mathbb{F})$. $\square$

**Remark 6.17.10 (a case with no input).** In the setting of Theorem 6.17.9, assume that $\Gamma_{\mathbb{F}}/\Delta$ is a $p$-group. Then $e = 1$, so $M = M_1$, and Theorem 6.17.9, part 4, holds with the rational coordinate system $(\theta, X)$ of $M$ and with no input from Theorem 3.47.2. This applies to these fields.

1. Let $m = 3$, and let $\mathbb{F}$ be the completion of the field $F = k(x_1, x_2, x_3, t)$ of Corollary 6.10.17, with the rational coordinate system $(t, x)$ or $(1/t, x)$. By the Example after Corollary 6.12.2, $\mathbb{F}$ is a rational complete field of rational rank $3$ of the analytic regime, in the open class, with the rational coordinate system $(t, x)$. Also $(1/t, x)$ is a rational coordinate system, because $k(1/t, x) = k(t, x)$. Here $\Gamma_{\mathbb{F}} = \mathbb{Z}[1/p] \oplus \mathbb{Z}\gamma_2 \oplus \mathbb{Z}\gamma_3$ and $\Delta = \mathbb{Z} \oplus \mathbb{Z}\gamma_2 \oplus \mathbb{Z}\gamma_3$, because $\nu(x_i) = \gamma_i$ with $\gamma_1 = 1$. So $\Gamma_{\mathbb{F}}/\Delta \cong \mathbb{Z}[1/p]/\mathbb{Z}$, a $p$-group.
2. Let $\mathbb{F}_0$ be the completion of the field $k(x, t)$ of Theorem 6.10.15, as in Example 6.16.13, and let $\mathbb{F} = \mathbb{F}_0\langle y\rangle$ for a finite set $J$ that is not empty and weights $w$ that are independent modulo $\mathbb{Q}$, with the rational coordinate system $(t, x, y)$ (Proposition 6.16.4, parts 1 and 3). Here $\Gamma_0 = \mathbb{Z}[1/p]$ by Theorem 6.10.15, part 2, and (F4), so $\Gamma_{\mathbb{F}} = \mathbb{Z}[1/p] \oplus \bigoplus_j\mathbb{Z}w_j$ by Proposition 6.16.4, part 2. Since $\nu(x) = 1$, we get $\Delta = \mathbb{Z} \oplus \bigoplus_j\mathbb{Z}w_j$ and $\Gamma_{\mathbb{F}}/\Delta \cong \mathbb{Z}[1/p]/\mathbb{Z}$, a $p$-group.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Theorem 6.17.9, parts 2 and 3, and, for the examples, Corollary 6.10.17, the Example after Corollary 6.12.2, Theorem 6.10.15, Example 6.16.13 and Proposition 6.16.4, with their status.

This statement is not in Lean.

*Proof.* We have $\Delta \subseteq \Gamma_{M_1} \subseteq \Gamma_M$, and $p\Gamma_M \subseteq \Gamma_{\mathbb{F}}$, because $M^p \subseteq \mathbb{F}$ (proof of Theorem 6.17.9, part 2). Let $\gamma \in \Gamma_M$. Then $p\gamma \in \Gamma_{\mathbb{F}}$, and $\Gamma_{\mathbb{F}}/\Delta$ is a $p$-group, so $p^{j+1}\gamma \in \Delta \subseteq \Gamma_{M_1}$ for some $j \ge 0$. So the order of the class of $\gamma$ in $\Gamma_M/\Gamma_{M_1}$ divides $p^{j+1}$. This group has the order $e$, so the order of the class also divides $e$. Since $p \nmid e$ (Theorem 6.17.9, part 3), the class is $0$, and $\gamma \in \Gamma_{M_1}$. So $e = 1$, and $M = M_1$ by Theorem 6.17.9, part 3. By Theorem 6.17.9, part 2, $M$ is then a rational complete field of rational rank $m$ of the analytic regime with the rational coordinate system $(\theta, X)$. This proof does not use Proposition 6.17.6. The computations of the value groups in the two cases are given in the statement. $\square$

**Remark 6.17.11 (what is new).** Let $\mathbb{F}$, $(T, X)$, $K$, $s$, $n$, $M$ and $M_1$ be as in Theorem 6.17.9.

1. If $n = 1$, then $(s, X)$ is a rational coordinate system of $\mathbb{F}$, and $s \in \mathcal{S}$ is Proposition 6.11.11, part 4. So the theorem says nothing new for $p = 2$.
2. The theorem is new at most for $m \ge 3$, $\mathbb{F}$ in the open class, $2 \le n < p$, and $d(s)$ not attained.
3. Let $p$ be odd, and let $s = X_1 + T^2$. If $d(X_1) \ne d(T^2)$, then Corollary 6.15.5 gives $s \in \mathcal{S}$. The theorem gives $s \in \mathcal{S}$ also when $d(X_1) = d(T^2)$. This element is the element of Remark 6.14.7, part 5. That remark leaves it open in the given coordinates when the coordinates are positive and $q_1 = 0$. We have no exact description of the elements that the theorem decides and the earlier sections do not decide.
4. Assume that $\mathbb{F}$ is in the open class. Then the value group of $M_1$, and the value group of each field $L_1$ with $M_1 \subseteq L_1 \subseteq M$ in the proof of Proposition 6.17.8, is not finitely generated. So in each case where the theorem is new, Proposition 6.17.6 is applied to fields whose value group is not finitely generated, and its input is Theorem 3.47.2 in case (a).

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. Part 2 uses Remark 6.11.14, parts 2 and 3, Proposition 6.12.1, part 2, Lemma 6.11.12 and Proposition 6.11.11, part 5, with their status. Part 3 uses Corollary 6.15.5. Part 4 uses Proposition 6.12.1, part 1, Corollary 6.12.2, part 2, and Lemma 3.55.6, part 4.

This statement is not in Lean.

*Proof.* (1) Write $A = aZ + b$ and $B = cZ + d$ with $a, b, c, d \in K$. Then $s(cT + d) = aT + b$, so $T(cs - a) = b - ds$. If $cs - a = 0$, then $c = 0$ and $a = 0$, because $s \notin K$ (Lemma 6.17.3, part 3); then $A = b$ and $B = d$ are constants, and $n = 0$, a contradiction. So $T = (b - ds)/(cs - a) \in K(s)$. By Lemma 6.17.3, part 3, $s$ is transcendental over $K \supseteq k(X)$, so $s, X$ are algebraically independent over $k$. The closure of $k(s, X)$ in $\mathbb{F}$ is a closed subfield that contains $K$ and $s$, so it contains $K(s)$ and $T$. So it contains $k(T, X)$, and it is $\mathbb{F}$. The values $\nu(X_i)$ are linearly independent over $\mathbb{Q}$. So $(s, X)$ is a rational coordinate system, and Proposition 6.11.11, part 4, for this system gives $s \in \mathcal{S}$. If $p = 2$, then $1 \le n < p$ forces $n = 1$.

(2) If $m \le 2$, then (UP) holds by Remark 6.11.14, part 2, so $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$. If $\mathbb{F}$ is not in the open class, then $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = m$, and $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$ by Proposition 6.12.1, part 2. If $n = 1$, part 1 applies. If $d(s)$ is attained at some $b \in \mathbb{F}$, then $\nu(s - b^p) \notin p\Gamma$, because otherwise Lemma 6.11.12, part 3, gives a better $b'$. So $s \in \mathcal{S}$ by Lemma 6.11.12, part 2, and Proposition 6.11.11, part 5. Remark 6.11.14, part 3, states the same restriction.

(3) By (P4), $\mathbb{F}^p(T^2) = \mathbb{F}^p(T)$. By Proposition 6.11.11, part 4, $T \in \mathcal{S}$ and $X_1 \in \mathcal{S}$, and by part 3 of that proposition $T^2 \in \mathcal{S}$. Both distances are finite by Lemma 6.11.12, part 1. If $d(X_1) < d(T^2)$, then Corollary 6.15.5 for $X_1$ and $r = T^2$ gives that $X_1 + T^2 \in \mathcal{S}$ if and only if $X_1 \in \mathcal{S}$, and this holds. If $d(T^2) < d(X_1)$, then Corollary 6.15.5 for $T^2$ and $r = X_1$ gives the same. In each case, $s = A(T)/B(T)$ with $A = Z^2 + X_1$ and $B = 1$, so $n = 2 < p$, and Theorem 6.17.9 gives $s \in \mathcal{S}$. By Remark 6.14.7, part 5, Section 6.14 does not decide this element in positive coordinates with $q_1 = 0$.

(4) By Theorem 6.17.9, parts 1 and 4, and Proposition 6.12.1, part 1, $\dim_{\mathbb{F}_p}\Gamma_M/p\Gamma_M = \dim_{\mathbb{F}_p}\Gamma_{\mathbb{F}}/p\Gamma_{\mathbb{F}} < m$. Let $\Gamma_1 \subseteq \Gamma_2$ be subgroups of $\mathbb{R}$ with a finite index $e'$ with $p \nmid e'$. Then $e'\Gamma_2 \subseteq \Gamma_1$. The inclusion gives a map $\iota \colon \Gamma_1/p\Gamma_1 \to \Gamma_2/p\Gamma_2$, and multiplication by $e'$ gives a map $\Gamma_2/p\Gamma_2 \to \Gamma_1/p\Gamma_1$. Both composites are multiplication by $e'$, which is bijective on a vector space over $\mathbb{F}_p$. So $\iota$ is bijective, and the two dimensions are equal. Apply this to $\Gamma_{M_1} \subseteq \Gamma_M$ and to $\Gamma_{L_1} \subseteq \Gamma_M$, whose indices divide $e$. So the value group of $M_1$ and of each $L_1$ has a dimension less than $m$ modulo $p$. These fields are rational complete of rational rank $m$ of the analytic regime (Theorem 6.17.9, part 2, Proposition 6.17.6 and Lemma 6.2.1), so they are in the open class, and their value groups are not finitely generated by Corollary 6.12.2, part 2. Directly: by Lemma 3.55.6, part 4, a finitely generated group of rational rank $m$ in $\mathbb{R}$ is free of rank $m$, and then its dimension modulo $p$ is $m$. $\square$

**Remark 6.17.12 (the form in the function field).** Let $A, B \in k(X)[Z]$ be coprime with $B \ne 0$ and $1 \le n = \max(\deg A, \deg B) < p$, and put $s = A(T)/B(T) \in k(X, T)$. The polynomials $A$ and $B$ are also coprime in $K[Z]$, because the greatest common divisor does not change under an extension of the field of coefficients. So Theorem 6.17.9 applies. Put $E = k(X, \theta)$ and $F = k(X, T, \theta) = k(X, T)(s^{1/p})$.

1. $(E, \nu)$ is in Setting RF with $u = X$ and $y = \theta$, and $M_1$ is the completion of $E$.
2. $F = E(T)$, $[F : E] = n$, and $F | E$ is separable.
3. Let $E^h$ be the henselization of $E$ inside $M_1$. Assume the standard fact that $E^h$ is separably algebraically closed in $M_1$. Then $[E^h(T) : E^h] = [M : M_1] = e$.
4. Under the assumption of part 3, if $e = 1$, then $E \subseteq F \subseteq E^h$, and $F$ has a good ring by Lemma 3.50.8.
5. If $e > 1$, the lemmas of Section 3.50 give a good ring only of a finite extension of $F$. We do not know a descent to $F$. In that case Theorem 6.17.9 is the statement to use.

Status: parts 1, 2, 4 and 5 are a result of this project; they have had one line by line check inside the project by a reader of the project who did not write them, and no false step was found. No outside expert has read them, and they are not in a journal. The fact that part 3 assumes is standard, but this text states it without proof and did not compare it with a source. Part 4 depends on Lemma 3.50.8, and so on Theorem 3.47.2 with its cited input.

This statement is not in Lean.

*Proof.* (1) By Lemma 6.17.3, part 3, $\theta$ is transcendental over $k(X) \subseteq K$. So $k(X)$ is a rational function field in $m$ variables and $\theta$ is transcendental over it. The valuation is trivial on $k$, has rank one and the residue field $k$ (Theorem 6.17.9, part 2), and the $\nu(X_i)$ are linearly independent over $\mathbb{Q}$. So $(E, \nu)$ is in Setting RF. By Theorem 6.17.9, part 2, $E$ is dense in the complete field $M_1$, so $M_1$ is the completion of $E$.

(2) Since $\theta \in F$, we get $F = k(X, T, \theta) = E(T)$. By Lemma 6.17.3, $s \notin \mathbb{F}^p$, so $s$ is not a $p$-th power in $k(X, T)$, and $[F : k(X, T)] = p$. The element $T$ is a root of $A(Z) - sB(Z)$, which is linear in $s$ and primitive in $k(X)[s][Z]$, because $A$ and $B$ are coprime. By the lemma of Gauss it is irreducible over $k(X, s)$, so $[k(X, T) : k(X, s)] = n$. Also $[E : k(X, s)] = p$, because $s$ is transcendental over $k(X)$ and so $Z^p - s$ is irreducible over $k(X, s)$. So $[F : E] = pn/p = n$, and $H(Z) = A(Z) - sB(Z) \in E[Z]$ is a minimal polynomial of $T$ over $E$, up to a factor. We have $H'(T) = A'(T) - sB'(T) = B(T)\partial_T(s)$, and this is not $0$ by Lemma 6.17.3, part 1. So $T$ is a simple root, and $F | E$ is separable.

(3) The field $M_1$ is henselian by (F5), so the henselization $E^h$ exists inside $M_1$. Let $G$ be the minimal polynomial of $T$ over $E^h$. It is separable, because it divides $H$. Let $G_1$ be a monic factor of $G$ in $M_1[Z]$. Its coefficients are polynomials in roots of $G$, so they are separable algebraic over $E^h$. By the assumed fact they lie in $E^h$. So $G$ is irreducible over $M_1$, and $[E^h(T) : E^h] = [M_1(T) : M_1] = [M : M_1] = e$ by Theorem 6.17.9, part 3.

(4) If $e = 1$, part 3 gives $T \in E^h$, so $F = E(T) \subseteq E^h$. The field $E$ is in the Setting of Section 3.50: it has the transcendence degree $m + 1$, rank one, the residue field $k$, and its value group equals $\Gamma_{M_1}$ by (F4), of rational rank $m$. It has a good ring. For each $i$ choose $x_i = X_i$ or $x_i = X_i^{-1}$ with $\nu(x_i) > 0$. Put $t = \theta$ if $\nu(\theta) > 0$, $t = \theta - c$ with the residue $c \in k$ of $\theta$ if $\nu(\theta) = 0$, and $t = 1/\theta$ if $\nu(\theta) < 0$. Then $\nu(t) > 0$, the elements $x, t$ are algebraically independent over $k$ and generate $E$, and the localization $S$ of $k[x, t]$ at the ideal $(x, t)$ is a regular local ring with the parameters $(x, t)$. Each element of $k[x, t]$ has a value of at least $0$, and an element outside $(x, t)$ has a nonzero constant term, so it has the value $0$. So $\nu$ dominates $S$, and $S$ is a good ring of $E$ (Definition 3.50.1). Lemma 3.50.8 gives that $F$ has a good ring.

(5) For $e > 1$ the proof of Proposition 6.17.8 takes roots $\rho$ of units in the complete field. In the function field these roots lie in a henselization and in general not in $F$. So Lemma 3.50.10 for $\ell \ne p$ and Lemma 3.50.8 give good rings of fields $E' = E(c^{1/\ell})$ with $E' \subseteq E^h(T)$ and in general $E' \not\subseteq F$, and so a good ring of the finite extension $FE'$ of $F$ only. This is a gap, and we do not close it here. $\square$

### Two examples

In both examples $p$ is odd, $m = 3$, and $L$ is the completion of the field $F = k(x_1, x_2, x_3, t)$ of Corollary 6.10.17 with $m = 3$. Here $1, \gamma_2, \gamma_3$ are linearly independent over $\mathbb{Q}$, $x_i = y^{\gamma_i}$ with $\gamma_1 = 1$, and $t = \sum_{i \ge 1}c_ix_1^{-1/p^i}$. By the Example after Corollary 6.12.2, $L$ is a rational complete field of rational rank $3$ of the analytic regime, in the open class, with the rational coordinate system $(t, x)$, and $\Gamma_L = \mathbb{Z}[1/p] \oplus \mathbb{Z}\gamma_2 \oplus \mathbb{Z}\gamma_3$. By Lemma 6.10.10, part 4, $c_1 \ne 0$, so $\nu(t) = -1/p$. Put $\vartheta = 1/t$. Then $\nu(\vartheta) = 1/p > 0$, and $(\vartheta, x)$ is a rational coordinate system of $L$, because $k(\vartheta, x) = k(t, x)$.

**Example 6.17.13 (an element with $e = 1$).** Take $\mathbb{F} = L$, $T = \vartheta$, and $s = T^2 + x_2$. Then $s \in \mathcal{S}(L)$ for all $\gamma_2, \gamma_3$, with no input from Theorem 3.47.2. If $\gamma_2 > 0$ and $\gamma_3 > 0$, then $(T, X)$ with $X = (x_2, x_1, x_3)$ is a positive rational coordinate system with $q = (0, 1/p, 0)$, and $s = X_1 + T^2$ is the element of Remark 6.14.7, part 5, with $q_1 = 0$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Theorem 6.17.9, Remark 6.17.10, Corollary 6.10.17, Lemma 6.10.10 and the Example after Corollary 6.12.2, with their status.

This statement is not in Lean.

*Proof.* Let $K$ be the closure of $k(x)$ in $L$. Then $s = A(T)/B(T)$ with $A = Z^2 + x_2 \in K[Z]$ and $B = 1$, so $n = 2 < p$. By Remark 6.17.10, part 1, the group $\Gamma_L/\Delta$ is a $p$-group for the coordinates $(\vartheta, x)$. So by Remark 6.17.10 and Theorem 6.17.9, $e = 1$, $M = M_1$ is a rational complete field of rational rank $3$ with the rational coordinate system $(\theta, x)$, and $s \in \mathcal{S}(L)$. The proof uses no input from Theorem 3.47.2, and it uses no condition on $\gamma_2$ and $\gamma_3$. If $\gamma_2, \gamma_3 > 0$, then all values of $T, X_1 = x_2, X_2 = x_1, X_3 = x_3$ are positive, and $\nu(T) = 1/p = (1/p)\nu(X_2)$. So $q = (0, 1/p, 0)$. $\square$

We do not claim that the earlier sections leave the element of Example 6.17.13 open. By Remark 6.17.11, part 3, Corollary 6.15.5 decides it whenever $d(x_2) \ne d(T^2)$.

**Example 6.17.14 (a field with $e = 2$).** Put $\mu = \vartheta^p - x_2 \in L$, let $T$ be a root of $Z^2 - \mu$, put $M = L(T)$, and let $\mathbb{F}$ be the closure of $k(T, x)$ in $M$.

1. $\nu(\mu) = \min(1, \gamma_2) \notin 2\Gamma_L$, and $M$ is a rational complete field of rational rank $3$ of the analytic regime with $[M : L] = 2 = (\Gamma_M : \Gamma_L)$, with no input from Theorem 3.47.2.
2. $\mathbb{F}$ is a rational complete field of rational rank $3$ of the analytic regime with the rational coordinate system $(T, x)$, and it is in the open class.
3. $M = \mathbb{F}(\vartheta)$. For $s = T^2 + x_2$ in $\mathbb{F}$ we have $\theta = \vartheta$, $M_1 = L$ and $e = 2$ in Theorem 6.17.9.
4. $\nu(T)$ has the order $2$ in $\Gamma_{\mathbb{F}}/\Delta$, where $\Delta = \bigoplus_i\mathbb{Z}\gamma_i$.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Remark 6.17.7, Remark 6.17.11, part 4, Theorem 6.17.9, Proposition 6.12.1, part 1, Lemma 6.2.1, (F1), and the facts on $L$ above.

This statement is not in Lean.

*Proof.* (1) We have $\nu(\vartheta^p) = 1$ and $\nu(x_2) = \gamma_2$, and $\gamma_2 \ne 1$ because $1, \gamma_2$ are linearly independent over $\mathbb{Q}$. So $\nu(\mu) = \min(1, \gamma_2)$. The group $2\Gamma_L$ is $2\mathbb{Z}[1/p] \oplus 2\mathbb{Z}\gamma_2 \oplus 2\mathbb{Z}\gamma_3$. If $1 = 2a/p^r$ with $a \in \mathbb{Z}$, then $p^r = 2a$ is even, which is false for $p$ odd. So $1 \notin 2\Gamma_L$. The coefficient of $\gamma_2$ in $\gamma_2$ is $1$, which is odd, so $\gamma_2 \notin 2\Gamma_L$. So $\nu(\mu) \notin 2\Gamma_L$. Its class modulo $2\Gamma_L$ is the class of $\nu(x_1)$ or of $\nu(x_2)$, a monomial class for the coordinates $(\vartheta, x)$ with $c = 0$. Since $\ell = 2 \ne p$, Remark 6.17.7 gives that $M = L(\mu^{1/2})$ is a rational complete field of rational rank $3$ with $[M : L] = 2 = (\Gamma_M : \Gamma_L)$, and with no input from Theorem 3.47.2. The field $L$ is of the analytic regime, so $M$ is too.

(2) The elements $t, x$ are algebraically independent over $k$, so $\vartheta$ is transcendental over $k(x)$. So $\vartheta^p$ and $T^2 = \vartheta^p - x_2$ are transcendental over $k(x)$, and so is $T$. So $T, x_1, x_2, x_3$ are algebraically independent over $k$. The field $\mathbb{F}$ is a closed subfield of the complete field $M$, so it is complete, of rank one, with the valuation trivial on $k$ and the residue field $k$. Its value group lies between $\Delta$ and $\Gamma_M$, so it has the rational rank $3$. The values $\nu(x_i)$ are linearly independent over $\mathbb{Q}$, and $k(T, x)$ is dense in $\mathbb{F}$. So $(T, x)$ is a rational coordinate system of $\mathbb{F}$. The field $M$ is finite over $\mathbb{F}$ by part 3, so Lemma 6.2.1 gives $[\mathbb{F} : \mathbb{F}^p] = [M : M^p] = p^4$. So $\mathbb{F}$ is of the analytic regime. We have $\dim_{\mathbb{F}_p}\Gamma_L/p\Gamma_L = 2$, because $p\mathbb{Z}[1/p] = \mathbb{Z}[1/p]$. The index $(\Gamma_M : \Gamma_L) = 2$ is prime to $p$, so $\dim_{\mathbb{F}_p}\Gamma_M/p\Gamma_M = 2$ by the argument of Remark 6.17.11, part 4. The element $s = T^2 + x_2$ is not in $\mathbb{F}^p$ by part 3 and Theorem 6.17.9, part 1, and $\mathbb{F}(s^{1/p}) = M$ by part 3. So Proposition 6.12.1, part 1, gives $\dim_{\mathbb{F}_p}\Gamma_{\mathbb{F}}/p\Gamma_{\mathbb{F}} = 2 < 3$, and $\mathbb{F}$ is in the open class.

(3) We have $\vartheta^p = T^2 + x_2 \in \mathbb{F}$. So $\mathbb{F}(\vartheta)$ is finite over $\mathbb{F}$, and it is closed in $M$ by (F1). It contains $k(\vartheta, x) = k(t, x)$, so it contains $L$, and it contains $T$. So $\mathbb{F}(\vartheta) = M$. Let $K$ be the closure of $k(x)$ in $\mathbb{F}$. Then $s = A(T)/B(T)$ with $A = Z^2 + x_2$ and $B = 1$, and $n = 2 < p$. The element $\theta = s^{1/p}$ is $\vartheta$, because $\vartheta^p = s$. The field $L$ is closed in $M$ by (F1), and $k(x) \subseteq L$, so $K \subseteq L$. So $K(\vartheta) \subseteq L$, and $M_1 \subseteq L$. Conversely $M_1$ contains $k(x, \vartheta)$, which is dense in $L$, so $M_1 \supseteq L$. So $M_1 = L$, and $e = [M : M_1] = [M : L] = 2$ by part 1.

(4) We have $\nu(T) = \nu(\mu)/2 \in \Gamma_{\mathbb{F}}$ and $2\nu(T) = \nu(\mu) \in \{1, \gamma_2\} \subseteq \Delta$. Also $\nu(T) \notin \Gamma_L \supseteq \Delta$ by part 1. So the class of $\nu(T)$ in $\Gamma_{\mathbb{F}}/\Delta$ has the order $2$. $\square$

Example 6.17.14 shows that $e$ can be larger than $1$ in Theorem 6.17.9. In agreement with Remark 6.17.10, the group $\Gamma_{\mathbb{F}}/\Delta$ is then not a $p$-group. Corollary 6.12.2, part 3, says that the $p$-primary part of $\Gamma_{\mathbb{F}}/\Delta$ is infinite in the open class, and it says nothing on the other primary parts.

### Distances of powers

**Lemma 6.17.15 (the distance of a power).** Let $L \supseteq k$ be a complete field of characteristic $p$ with a valuation of rank one that is trivial on $k$, with the residue field $k$. Let $z \in L \setminus L^p$, and let $n \in \mathbb{Z}$ with $p \nmid n$. Then $z^n \notin L^p$ and
$$d_L(z^n) = d_L(z) + (n - 1)\nu(z).$$

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses (P1), (P2), (P4), (F1) and Lemma 6.17.1.

This statement is not in Lean.

*Proof.* We have $z \ne 0$. By (P4), $L^p(z^n) = L^p(z)$. If $z^n \in L^p$, then $L^p(z) = L^p$ and $z \in L^p$, a contradiction. So $z^n \notin L^p$.

Let $u$ be the $p$-th root of $z$ in an algebraic closure of $L$. By (P2) and (F1), $L(u)$ is complete, and $\nu$ has exactly one extension to it. For $a \in L(u)$ we have $a^p \in L$, so the residue field of $L(u)$ is purely inseparable over $k$, and it is $k$. For $b \in L$ we have $\nu(z - b^p) = \nu((u - b)^p) = p\nu(u - b)$. Put $\delta = \operatorname{dist}(u, L) = \sup_{b \in L}\nu(u - b)$. Then $d_L(z) = p\delta$. By (P1), $L^p$ is closed in $L$, so $d_L(z) < \infty$ and $\delta < \infty$. The choice $b = 0$ gives $\delta \ge \nu(u)$. In the same way $d_L(z^n) = p\operatorname{dist}(u^n, L)$, because $u^n$ is the $p$-th root of $z^n$.

Let $n \ge 1$. The polynomial $Z^n - 1$ has $n$ distinct roots in $k$, because $p \nmid n$. For $b \in L$ we have
$$b^n - u^n = \prod_{\zeta^n = 1}(b - \zeta u).$$
Assume $\nu(b - u) > \nu(u)$. For $\zeta \ne 1$ we have $b - \zeta u = (b - u) + (1 - \zeta)u$, and $\nu((1 - \zeta)u) = \nu(u) < \nu(b - u)$, so $\nu(b - \zeta u) = \nu(u)$. So
$$\nu(b^n - u^n) = \nu(b - u) + (n - 1)\nu(u) \quad \text{if } \nu(b - u) > \nu(u). \tag{$*$}$$

Lower bound. If $\delta = \nu(u)$, the choice $b = 0$ gives $\nu(0 - u^n) = n\nu(u) = \delta + (n - 1)\nu(u)$. If $\delta > \nu(u)$, the elements $b \in L$ with $\nu(b - u) > \nu(u)$ have $\sup\nu(b - u) = \delta$, and by $(*)$ we get $\operatorname{dist}(u^n, L) \ge \delta + (n - 1)\nu(u)$. So in both cases $\operatorname{dist}(u^n, L) \ge \delta + (n - 1)\nu(u)$.

Upper bound. Assume that $h \in L$ has $\nu(h - u^n) > \delta + (n - 1)\nu(u)$. Since $\delta \ge \nu(u)$, we get $\nu(h - u^n) > n\nu(u)$, so $\nu(h) = n\nu(u)$. We have $p\nu(u) = \nu(z) \in \Gamma_L$ and $n\nu(u) = \nu(h) \in \Gamma_L$. Since $\gcd(n, p) = 1$, we get $\nu(u) \in \Gamma_L$. Take $c \in L$ with $\nu(c) = \nu(u)$, and let $\lambda \in k^\times$ be the residue of $u/c$. Put $g_0 = \lambda c \in L$. Then $\nu(u - g_0) = \nu(c) + \nu(u/c - \lambda) > \nu(u)$. By $(*)$, $\nu(g_0^n - u^n) > n\nu(u)$. So $\nu(h - g_0^n) > n\nu(u) = \nu(g_0^n)$, and $h/g_0^n = 1 + \eta$ with $\eta \in L$ and $\nu(\eta) > 0$. By Lemma 6.17.1, part 1, $1 + \eta = \rho^n$ with $\rho \in L$ and $\nu(\rho - 1) > 0$. Put $g = g_0\rho \in L$. Then $g^n = h$, and $\nu(g - g_0) = \nu(g_0) + \nu(\rho - 1) > \nu(u)$, so $\nu(g - u) > \nu(u)$. By $(*)$ for $b = g$, we get $\nu(g - u) = \nu(h - u^n) - (n - 1)\nu(u) > \delta$. This contradicts the definition of $\delta$. So $\operatorname{dist}(u^n, L) = \delta + (n - 1)\nu(u)$, and $d_L(z^n) = p\delta + (n - 1)p\nu(u) = d_L(z) + (n - 1)\nu(z)$.

Let $n = -1$. For $b \in L$ with $\nu(b - u) > \nu(u)$ we have $\nu(b) = \nu(u)$ and $1/b - 1/u = (u - b)/(bu)$, so $\nu(1/b - 1/u) = \nu(b - u) - 2\nu(u)$. If $\delta > \nu(u)$, this gives $\operatorname{dist}(1/u, L) \ge \delta - 2\nu(u)$. If $\delta = \nu(u)$, the element $0$ gives $\nu(0 - 1/u) = -\nu(u) = \delta - 2\nu(u)$. Assume that $h \in L$ has $\nu(h - 1/u) > \delta - 2\nu(u)$. Since $\delta \ge \nu(u)$, we get $\nu(h - 1/u) > -\nu(u)$, so $\nu(h) = -\nu(u)$ and $h \ne 0$. Then
$$\frac{1}{h} - u = -\frac{u}{h}\Big(h - \frac{1}{u}\Big),$$
so $\nu(1/h - u) = \nu(h - 1/u) + 2\nu(u) > \delta$, and $1/h \in L$. This contradicts the definition of $\delta$. So $\operatorname{dist}(1/u, L) = \delta - 2\nu(u)$, and $d_L(z^{-1}) = d_L(z) - 2\nu(z)$, which is the formula for $n = -1$.

Let $n = -n'$ with $n' \ge 1$. Then $z^{-1} \notin L^p$, and $p \nmid n'$. The two cases above give $d_L(z^n) = d_L((z^{-1})^{n'}) = d_L(z^{-1}) + (n' - 1)\nu(z^{-1}) = d_L(z) - 2\nu(z) - (n' - 1)\nu(z) = d_L(z) + (n - 1)\nu(z)$. $\square$

### Fields with spectator coordinates

In this subsection we use the notation of Section 6.16. Let $\mathbb{F}_0$ be a rational complete field of rational rank $m_0$ of the analytic regime with the value group $\Gamma_0$ and a rational coordinate system $(T_0, X_0)$. Let $\mathbb{F} = \mathbb{F}_0\langle y\rangle$ with spectator coordinates $y = (y_j)_{j \in J}$ and weights $w$ (Definition 6.16.2), and write $d_0 = d_{\mathbb{F}_0}$. The field $\mathbb{F}_0\langle y\rangle$ is the completion of $\mathbb{F}_0(y)$ for the Gauss valuation of Lemma 6.16.1, part 2. So it does not depend on the rational coordinate system of $\mathbb{F}_0$, and Proposition 6.16.4 holds for each rational coordinate system of $\mathbb{F}_0$. By Proposition 6.16.4, parts 1 and 3, $\mathbb{F}$ is a rational complete field of rational rank $m = m_0 + |J|$ of the analytic regime with the rational coordinate system $(T_0, X_0, y)$. Let $K_0$ be the closure of $k(X_0)$ in $\mathbb{F}_0$, and let $K$ be the closure of $k(X_0, y)$ in $\mathbb{F}$. The field $\mathbb{F}_0$ is closed in $\mathbb{F}$, so $K_0 \subseteq K$.

**Corollary 6.17.16 (spectator coordinates).** Let $A, B \in K[Z]$ be coprime with $B \ne 0$ and $1 \le \max(\deg A, \deg B) < p$, and put $s = A(T_0)/B(T_0)$. Then $s \in \mathcal{S}(\mathbb{F})$. There is no condition on the weights beyond Definition 6.16.2, and no assumption (UP) or $\mathcal{S}(\mathbb{F}_0) = \mathbb{F}_0 \setminus \mathbb{F}_0^p$ on $\mathbb{F}_0$. If $\mathbb{F}_0$ is the base field of Example 6.16.13 with the coordinates $(T_0, X_0) = (t, x)$, then $e = 1$ in Theorem 6.17.9, and the corollary needs no input from Theorem 3.47.2.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It has the status of Theorem 6.17.9, and it uses Proposition 6.16.4. For the base field of Example 6.16.13 it uses Remark 6.17.10 in place of Proposition 6.17.6.

This statement is not in Lean.

*Proof.* Apply Theorem 6.17.9 to $\mathbb{F}$ with $T = T_0$ and $X = (X_0, y)$. Then the field $K$ of the theorem is the closure of $k(X_0, y)$, as above. For the base field of Example 6.16.13, Remark 6.17.10, part 2, shows that $\Gamma_{\mathbb{F}}/\Delta$ is a $p$-group, so $e = 1$ by Remark 6.17.10. $\square$

**Remark 6.17.17 (ties).** Let $p \ge 3$ and $J = \{1\}$, so $w \notin \Gamma_0 \otimes \mathbb{Q}$. We call such a weight *admissible*. Let $g_a$ and $e_a$ be as in Section 6.16 (before Lemma 6.16.7).

1. Let $g \in K_0(T_0)$ and $g' \in K_0(T_0)$, and let $s = g + g'y^n$ be an element of $K(T_0)$ of a degree between $1$ and $p - 1$ in $T_0$. Then $s \in \mathcal{S}(\mathbb{F})$ by Corollary 6.17.16. If $p \nmid n$, $g \notin \mathbb{F}_0^p$, $g' \ne 0$ and $d_0(g) = \nu(g') + nw$, then $s$ has a mixed tie, of the form of Problem 6.16.16. If $n = p$, $g, g' \notin \mathbb{F}_0^p$ and $d_0(g) = d_0(g') + pw$, then $s$ has a pure tie, of the form of Problem 6.16.15. Here $p$ is the exponent of $y$, and the degree less than $p$ is the degree in $T_0$.
2. The element $T_0^2 + y$ lies in $\mathcal{S}(\mathbb{F})$ for each admissible weight. It has a tie for at most one weight, namely $w = d_0(T_0) + \nu(T_0)$, and this weight is admissible if and only if $d_0(T_0) \notin \Gamma_0 \otimes \mathbb{Q}$. For each other weight it has no tie.
3. Assume $d_0(T_0) \notin \Gamma_0 \otimes \mathbb{Q}$, and let $w = d_0(T_0) + \nu(T_0)$. Then $T_0 + y/T_0$ has a mixed tie, and it lies in $\mathcal{S}(\mathbb{F})$ by Proposition 6.11.11, part 4. It is also $(T_0^2 + y)/T_0$, an element of $K(T_0)$ of degree $2$, so Corollary 6.17.16 also applies.
4. A tie occurs in the range of Corollary 6.17.16. Let $\mathbb{F}_0$ be a base field of Corollary 6.19.30 with an irrational $\alpha$, with the coordinates $(T_0, X_0) = (u, x)$ and the weight $w = \alpha$. Then $d_0(T_0) = \alpha$, and $T_0 + y$ has a mixed tie by part 1 with $g = T_0$, $g' = 1$ and $n = 1$. This base field is not in the open class. The base fields of Theorem 6.20.15 are in the open class. For them, with $(T_0, X_0) = (t, x)$ and $w = d_0(t)$, the element $T_0 + y$ has a mixed tie by part 1 (Proposition 6.20.17). Each tie needs an element $g \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ with $d_0(g) \notin \Gamma_0 \otimes \mathbb{Q}$ (Proposition 6.16.19, part 2). The base field of Example 6.16.13 has no such element (Corollary 6.19.21). The base fields of Theorem 6.20.15 have such an element, so Problem 6.19.26 has a positive answer (Theorem 6.20.15, with its status).
5. Let $\mathbb{F}_0$ be the base field of Example 6.16.13 with $(T_0, X_0) = (t, x)$. Then $d_0(t) = 0$, $d_0(x) = 2$, and $d_0(t^n) = -(n - 1)/p$ for $1 \le n < p$. So for each admissible weight the elements $t^n + y$ with $1 \le n < p$ and $x + y$ have no tie.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Corollary 6.17.16, Lemma 6.17.15, Lemma 6.16.7, Definition 6.16.9, Remark 6.16.11, Proposition 6.16.19, parts 2 and 3, Proposition 6.16.4, part 1, Proposition 6.11.11, part 4, and Theorem 6.10.15, part 4, with their status. Part 4 uses Corollaries 6.19.21 and 6.19.30 with their status. Part 4 also uses Theorem 6.20.15 and Proposition 6.20.17 with their status.

This statement is not in Lean.

*Proof.* We use Lemma 6.16.7, part 3: $d(s) = \min_ae_a(s)$, and Definition 6.16.9: $s$ has a tie if two indices $a$ attain this minimum. The distances $d_0(g)$ for $g \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ are finite by Lemma 6.11.12, part 1. Each $T_0$ and $X_{0,i}$ is a member of a $p$-basis of $\mathbb{F}_0$ (Lemma 6.11.9, part 1), so it is not in $\mathbb{F}_0^p$.

(1) The element $y$ lies in $K$, and $K_0 \subseteq K$, so $s \in K(T_0)$, and Corollary 6.17.16 applies. The coefficients of $s$ are $g_0 = g$ and $g_n = g'$, and $g_a = 0$ for the other $a$. So $e_0(s) = d_0(g)$, $e_n(s) = \nu(g') + nw$ if $p \nmid n$, $e_p(s) = d_0(g') + pw$ if $n = p$, and $e_a(s) = \infty$ for the other $a$. Under the stated conditions $e_0(s) = e_n(s) < \infty$, so this is the minimum, and $A(s) = \{0, n\}$. The tie is mixed if $p \nmid n$ and pure if $n = p$.

(2) The element $T_0^2 + y$ lies in $K(T_0)$ and has the degree $2 < p$ in $T_0$, so it lies in $\mathcal{S}(\mathbb{F})$ by Corollary 6.17.16. By (P4), $\mathbb{F}_0^p(T_0^2) = \mathbb{F}_0^p(T_0)$, so $T_0^2 \notin \mathbb{F}_0^p$. The coefficients are $g_0 = T_0^2$ and $g_1 = 1$. So $e_0 = d_0(T_0^2)$, $e_1 = \nu(1) + w = w$, and $e_a = \infty$ for the other $a$. So $d(T_0^2 + y) = \min(w, d_0(T_0^2))$, and there is a tie if and only if $w = d_0(T_0^2)$. By Lemma 6.17.15 for $L = \mathbb{F}_0$, $z = T_0$ and $n = 2$, $d_0(T_0^2) = d_0(T_0) + \nu(T_0)$. Since $\nu(T_0) \in \Gamma_0$, this weight lies outside $\Gamma_0 \otimes \mathbb{Q}$ if and only if $d_0(T_0) \notin \Gamma_0 \otimes \mathbb{Q}$. This agrees with Remark 6.16.11, part 4, case 3.

(3) The weight $w$ is admissible, because $\nu(T_0) \in \Gamma_0$. The coefficients of $s = T_0 + T_0^{-1}y$ are $g_0 = T_0$ and $g_1 = T_0^{-1}$. So $e_0 = d_0(T_0)$ and $e_1 = -\nu(T_0) + w = d_0(T_0)$, and $e_a = \infty$ otherwise. So $A(s) = \{0, 1\}$, and $s$ has a mixed tie. Put $y' = T_0^{-1}y$. By Proposition 6.16.19, part 3, with $u = T_0^{-1}$, $\mathbb{F} = \mathbb{F}_0\langle y'\rangle$ with the weight $w - \nu(T_0) = d_0(T_0)$. By Proposition 6.16.4, part 1, $(T_0, X_0, y')$ is a rational coordinate system of $\mathbb{F}$. The field $k(T_0 + y', X_0, y')$ equals $k(T_0, X_0, y')$, so $(T_0 + y', X_0, y')$ is a rational coordinate system too. So $s = T_0 + y' \in \mathcal{S}(\mathbb{F})$ by Proposition 6.11.11, part 4.

(4) This is Proposition 6.16.19, part 2, and the statement of Section 6.16 that we quote.

(5) By Theorem 6.10.15, part 4, $\nu(f - t^{1/p}) \le 0$ and $\nu(f - x^{1/p}) \le 2/p$ for each $f \in \mathbb{F}_0$, and the suprema over the dense subfield $k(x, t)$ are $0$ and $2/p$. So $t, x \notin \mathbb{F}_0^p$, $d_0(t) = p \cdot 0 = 0$ and $d_0(x) = p \cdot 2/p = 2$. By Lemma 6.10.10, part 4, and the formula $(*)$ of Section 6.10, $\nu(t) = -1/p$. By Lemma 6.17.15, $d_0(t^n) = 0 + (n - 1)(-1/p) = -(n - 1)/p$ for $1 \le n < p$. Here $\Gamma_0 = \mathbb{Z}[1/p]$, so $\Gamma_0 \otimes \mathbb{Q} = \mathbb{Q}$. By part 2 and its proof with $t^n$ in place of $T_0^2$, the element $t^n + y$ has a tie only for $w = -(n - 1)/p \in \mathbb{Q}$, and this weight is not admissible. In the same way $x + y$ has a tie only for $w = 2$, which is not admissible. $\square$

**Proposition 6.17.18 (the affine form).** Let $J = \{1\}$. Let $g \in \mathbb{F}_0$ with $g = c^p\zeta + b^p$, where $b, c \in \mathbb{F}_0$, $c \ne 0$, and $\zeta$ is a member of a rational coordinate system $(T', X')$ of $\mathbb{F}_0$. Then $g + y \in \mathcal{S}(\mathbb{F})$ for each admissible weight.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. It uses Proposition 6.11.11, parts 3 and 4, Proposition 6.16.4, parts 1 and 3, and Proposition 6.16.19, part 3. It does not use Theorem 6.17.9 or Proposition 6.11.11, part 5.

This statement is not in Lean.

*Proof.* Put $y' = c^{-p}y$. Then $g + y = c^p(\zeta + y') + b^p$. By Proposition 6.16.19, part 3, with $u = c^{-p}$, we have $\mathbb{F} = \mathbb{F}_0\langle y'\rangle$ with the weight $w' = w - p\nu(c)$, and $w' \notin \Gamma_0 \otimes \mathbb{Q}$. By Proposition 6.16.4, part 1, for the rational coordinate system $(T', X')$ of $\mathbb{F}_0$, the family $(T', X', y')$ is a rational coordinate system of $\mathbb{F}$, and $\mathbb{F}$ is of the analytic regime by part 3. We show that $\zeta + y'$ is a member of a rational coordinate system of $\mathbb{F}$.

If $\zeta = T'$, then $(T' + y', X', y')$ is a rational coordinate system: the field $k(T' + y', X', y')$ equals $k(T', X', y')$, so its generators are algebraically independent and it is dense, and the values of $X'$ and $y'$ do not change. Let $\zeta = X'_i$, and renumber so that $i = 1$. The value $\nu(X'_1)$ lies in $\Gamma_0$, and $w' \notin \Gamma_0 \otimes \mathbb{Q}$, so $\nu(X'_1) \ne w'$. If $\nu(X'_1) < w'$, then $\nu(X'_1 + y') = \nu(X'_1)$, and $(T', X'_1 + y', X'_2, \dots, X'_{m_0}, y')$ is a rational coordinate system. If $w' < \nu(X'_1)$, then $\nu(X'_1 + y') = w'$, and $(T', X'_1, \dots, X'_{m_0}, X'_1 + y')$ is a rational coordinate system. In both cases the generated field is $k(T', X', y')$, and the values are the values of the system $(T', X', y')$, which are linearly independent over $\mathbb{Q}$.

So $\zeta + y' \in \mathcal{S}(\mathbb{F})$ by Proposition 6.11.11, part 4. By Proposition 6.11.11, part 3, $g + y = c^p(\zeta + y') + b^p \in \mathcal{S}(\mathbb{F})$. $\square$

**Remark 6.17.19 (on the affine form).**

1. Let $\varphi$ be an automorphism of the valued field $\mathbb{F}_0$ over $k$. Then Proposition 6.17.18 holds for $\varphi(g)$ in place of $g$.
2. The condition $\mathbb{F}_0^p(g) = \mathbb{F}_0^p(\zeta)$ of Proposition 6.11.11, part 3, does not give the affine form of Proposition 6.17.18. In the complete field $k((x))$ with $p \ge 3$ we have $k((x))^p(x^2) = k((x))^p(x)$, but $x^2 \ne c^p\zeta + b^p$ for all $b, c, \zeta \in k((x))$ with $c \ne 0$ and $\nu(\zeta) = 1$. The field $k((x))$ is not of the analytic regime, so this shows only the algebra.

Status: a result of this project; it has had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal. Part 1 in the direct form below is new in this text.

This statement is not in Lean.

*Proof.* (1) We have $\varphi(g) = \varphi(c)^p\varphi(\zeta) + \varphi(b)^p$ with $\varphi(c) \ne 0$. The map $\varphi$ is an isomorphism of valued fields over $k$, so it maps the rational coordinate system $(T', X')$ to the rational coordinate system $(\varphi(T'), \varphi(X'))$: it keeps the algebraic independence over $k$, the values and the density. So $\varphi(\zeta)$ is a member of a rational coordinate system, and Proposition 6.17.18 applies to $\varphi(g)$.

(2) By (P4), $k((x))^p(x^2) = k((x))^p(x)$. Assume $x^2 = c^p\zeta + b^p$ with $c \ne 0$ and $\nu(\zeta) = 1$. Then $\nu(x^2 - b^p) = p\nu(c) + 1 \in 1 + p\mathbb{Z}$. On the other side, $\nu(b^p) \in p\mathbb{Z} \cup \{\infty\}$, and $2 \notin p\mathbb{Z}$ for $p \ge 3$, so $\nu(x^2 - b^p) = \min(2, p\nu(b)) \in \{2\} \cup p\mathbb{Z}$. The set $1 + p\mathbb{Z}$ does not contain $2$, because $p \nmid 1$, and it does not meet $p\mathbb{Z}$. This is a contradiction. The field $k((x))$ has $[k((x)) : k((x))^p] = p$, while the analytic regime with $m = 1$ needs $p^2$. $\square$

### What this section does not prove

- It does not prove (UP), and it does not solve Problem 6.11.13. Theorem 7.14.1 solves Problem 6.11.13 by another route.
- It says nothing new for $p = 2$. Then the only degree in its range is $n = 1$, which is Proposition 6.11.11, part 4.
- It proves nothing for an element of a degree $n \ge p$ in $T$, also when $\partial_T(s) \ne 0$. For such an element $M | M_1$ is a finite separable extension of a rational complete field, and it can have a defect.
- It gives no exact description of the elements that it decides and that the earlier sections do not decide. It does not show that the earlier sections leave the element of Example 6.17.13 open.
- It gives no exact tie. It does not show that any element in the range of Corollary 6.17.16 has a tie for an admissible weight, and it does not decide Problem 6.16.15 or Problem 6.16.16.
- When $e > 1$ and the classes in the proof of Proposition 6.17.8 are not monomial classes, it does not remove the dependence on Theorem 3.47.2 in case (a).
- For $e > 1$ it gives no good ring of the function field $F$ of Remark 6.17.12. It does not prove the standard fact on the henselization that Remark 6.17.12, part 3, assumes.

### Status

- Lemma 6.17.1 is a standard fact. Its proof is new in this text and had no check by a second person.
- Lemmas 6.17.2 and 6.17.3 are a result of this project; they have had one line by line check inside the project by a reader of the project who did not write them, and no false step was found. No outside expert has read them, and they are not in a journal. They use (P1), (F1), (F4), Lemma 6.2.1 and Lemma 6.11.9, part 1.
- Lemma 6.17.4 and Remark 6.17.7 have the same status. They use Lemma 6.17.1, (F1), (F4) and Lemma 6.2.1, and they do not use Theorem 3.47.2.
- Lemma 6.17.5 has the same status. It uses Proposition 3.50.5 for the algebraic independence of the parameters only, through Steps 1 to 6 of its proof, which do not use Theorem 3.47.2.
- Proposition 6.17.6 and Proposition 6.17.8 have the same status. They depend on Theorem 3.47.2, part 2, which is a result of this project with cited input and is not in a journal. When the value group is not finitely generated, they use Theorem 3.47.2 in case (a), and this case has no literature support known to the project.
- Theorem 6.17.9 has the same status. Parts 1 to 3 use only Lemma 6.17.3 and standard facts, among them the lemma of Ostrowski (Volume 3, Theorem 3.1.4). Part 4 depends on Proposition 6.17.8, and so on Theorem 3.47.2, part 2. In each case where the theorem is new, this input is Theorem 3.47.2 in case (a) (Remark 6.17.11, part 4). Part 4 needs no such input when $e = 1$ or when the classes are monomial classes.
- Remark 6.17.10 has the same status. It uses Theorem 6.17.9, parts 2 and 3, and no input from Theorem 3.47.2. Its examples use Corollary 6.10.17, the Example after Corollary 6.12.2, Theorem 6.10.15, Example 6.16.13 and Proposition 6.16.4.
- Remark 6.17.11 has the same status. It uses Proposition 6.11.11, parts 4 and 5, Remark 6.11.14, Lemma 6.11.12, Proposition 6.12.1, Corollary 6.12.2, part 2, Lemma 3.55.6, part 4, and Corollary 6.15.5, with their status. Through Proposition 6.11.11, part 5, part 2 of the remark carries the dependence on Theorem 3.47.2 in case (a).
- Remark 6.17.12 has the same status in parts 1, 2, 4 and 5. Part 3 assumes a standard fact that this text does not prove and did not compare with a source. Part 4 depends on Lemma 3.50.8, and so on Theorem 3.47.2 with its cited input.
- Examples 6.17.13 and 6.17.14 have the same status. They use Corollary 6.10.17, Lemma 6.10.10, part 4, and the Example after Corollary 6.12.2. Example 6.17.13 uses Remark 6.17.10, and Example 6.17.14 uses Remark 6.17.7. Neither uses Theorem 3.47.2.
- Lemma 6.17.15 has the same status. It uses (P1), (P2), (P4), (F1) and Lemma 6.17.1.
- Corollary 6.17.16 has the status of Theorem 6.17.9. For the base field of Example 6.16.13 it needs no input from Theorem 3.47.2.
- Remark 6.17.17 has the same status. It uses Corollary 6.17.16, Lemma 6.17.15, Lemma 6.16.7, Remark 6.16.11, Proposition 6.16.19, Proposition 6.16.4, Proposition 6.11.11, part 4, and Theorem 6.10.15, part 4.
- Proposition 6.17.18 and Remark 6.17.19 have the same status. They use Proposition 6.11.11, parts 3 and 4, Proposition 6.16.4 and Proposition 6.16.19, part 3. The direct form of the proof of Remark 6.17.19, part 1, is new in this text.
- Problem 6.11.13, Problem 6.16.15 and Problem 6.16.16 stay open.
- Nothing in this section is in Lean. The map has no nodes for these statements yet.

### Notes and references

The idea of the section is that a purely inseparable step of degree $p$ can be cut into a step that is rational for a plain reason and a tame step. The field $M_1$ is generated by the same coordinates as $\mathbb{F}$, with $T$ replaced by $\theta$, and the remaining extension $M | M_1$ is tame when its degree is less than $p$. A tame extension of degree prime to $p$ of a henselian field with an algebraically closed residue field is a tower of radical steps of prime degree, and Proposition 6.17.6 shows that each such step keeps the rational form. The lemma of Ostrowski is the only place where the bound $n < p$ is used.

We use the lemma of Ostrowski in the form of Volume 3, Theorem 3.1.4, which Volume 3 quotes from [Kuh-book]. A second place for it is Engler and Prestel, Valued Fields, Section 3.3. The page in [Kuh-book] and the section number in Engler and Prestel were not compared with the books. The statement holds for henselian fields of each rank, and this section uses it only with $f = 1$.

- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, the unique extension of the valuation, the fundamental inequality and henselian fields, through (F1), (F4) and (F5), and the lemma of Ostrowski through Volume 3, Theorem 3.1.4.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 26 ($p$-bases), through Lemma 6.2.1.
- A. J. Engler and A. Prestel, Valued Fields. Used: Section 3.3, as a second place for the lemma of Ostrowski. The section number was not compared with the book. This source has no key in the bibliography of the handbook.
