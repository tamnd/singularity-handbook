---
title: "Algebraic maximality of the henselized coordinate fields by base change"
nodes: []
sources: [Kap42, Kuh10, EP]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Algebraic maximality of the henselized coordinate fields by base change

Question 9.8.26 asks whether some field with $\tau = 2$ lies in cell 4. It is leaf R-CP1 of Target T5. Sections 9.121 and 9.126 reduced a large part of this question to one kind of fact: whether the henselization $h(K_0(w))$ of a coordinate field is algebraically maximal. If it is, then every second entry is good over it (Lemma 9.121.2), and a step over it cannot hide a field of cell 4 in the simplest way. If it is not, a defect center blocks the transfer of good pairs (Proposition 9.121.6). The most visible open case was the $z$ side of the fields of Theorem 9.34.8. There $h(K_0(z))$ is valued-isomorphic to the one-class field $h(B)(Z)$ (Proposition 9.126.28), and the criteria of Section 9.33 do not apply to it, because the exponents of $Z$ increase to $\frac12$ and not to $0$, and the class $0$ recurs among them.

This section removes that obstacle by a base change. We adjoin the monomial $u^{g/p}$. Over the larger value group, the series $Y^{1/p} = u^{-g/p}Z$ has exponents that decrease to $0$, and it has two recurring classes. Section 9.33 then makes the larger field algebraically maximal. A descent lemma brings algebraic maximality back down along a purely ramified step, with no separability needed.

We prove these things.

- A descent lemma (Lemma 9.129.1). Let $N$ be henselian, and let $N'/N$ be finite with $[N' : N] = e(N'/N)$. If $N'$ is algebraically maximal, so is $N$. The converse fails (Remark 9.129.2).
- Base change in the one-class setting (S1) (Theorem 9.129.3). If the exponents $f_n$ of $Z$ meet two classes modulo $p\Gamma + \mathbb{Z}g$, and (SEP) holds, then $E = h(B)(Z)$ is algebraically maximal, for every $p$ and all coefficients. So the property P of Section 9.53 holds.
- The examples E2 and E8 (Corollary 9.129.5). Both satisfy the hypotheses.
- The fields of Theorem 9.34.8 (Corollary 9.129.6). For them and for the variant with $p = 3$, $h(K_0(z)) = h(K_0(\zeta))$ is algebraically maximal and has no defect center. This settles open item 4 of Section 9.121 and open item 10 of Section 9.126.
- A test for coordinates (Theorem 9.129.8 to Corollary 9.129.11). The same base change gives a necessary condition on every coordinate of a field of (O2), and on every coordinate of a base of kind (O-b).
- Artin-Schreier roots on a good pair $(z, t_1)$ (Theorem 9.129.12 to Proposition 9.129.17). If $(z, t_1)$ is good on (O2), then each Artin-Schreier root of an element of $h(K_0(z))$ near $Y$ lies in $(F^\sharp)^h$, and it gives a henselian field that is not of the form $h(K_0(s))$. This gives explicit bounds, among them $\Lambda < \nu(w) \le 0$ at a Moebius blocker root.
- The centers of case (i) (Propositions 9.129.18 and 9.129.19). The elements that case (i) of Theorem 9.126.19 produces are valued twins of $Y$, so none of them is an algebraically maximal center for the ball criterion.

Question 9.8.26, leaf R-CP1 and $\mathrm{Res}(p, 4)$ are not proved here. They stay open.

### Setting

We use the Setting of Section 9.53, which is that of Sections 9.33 and 9.44. So $p$ is a prime, $k$ is an algebraically closed field of characteristic $p$, and $\Gamma \subseteq \mathbb{R}$ is free of rank $r \ge 2$ with a basis $g_1, \dots, g_r$ of positive elements. We put $K_0 = k(u^{g_1}, \dots, u^{g_r})$, $H = k((u^\Gamma))$ and $\mathbb{M} = k((u^{\mathbb{Q}\Gamma}))$, with the valuation $\nu$ given by the least exponent. Sections 9.33, 9.121 and 9.126 write $\Gamma_0$ for $\Gamma$. A *monomial* of $K_0$ is an element $u^\gamma$ with $\gamma \in \Gamma$. The field $\mathbb{M}$ is algebraically closed and complete. Henselizations $h(L)$ and algebraic closures $L^{ac}$ are taken in $\mathbb{M}$, and $\hat L$ is the closure of $L$ in $\mathbb{M}$. Since $\nu$ has rank one, $h(L) \subseteq \hat L$ (Lemma 3.57.1, part 1). We write $\operatorname{dist}(t, L) = \sup\nu(t - L)$ and $\varphi(X) = X^p - X$. A henselian field is *algebraically maximal* if it has no proper immediate algebraic extension.

Ramification. For a finite extension $L_2/L_1$ of valued fields we write $e(L_2/L_1)$ for the index of the value groups and $f(L_2/L_1)$ for the degree of the residue fields. If $L_1$ is henselian, the fundamental inequality [EP, Theorem 3.3.4] gives $e(L_2/L_1)f(L_2/L_1) \le [L_2 : L_1]$.

The one-class setting (S1). This is the setting of Section 9.44: Section 9.33 with one recurring class $\rho_0 \ne 0$, after the normalization of Section 9.33. So
$$Y = \sum_nc_nu^{-\delta_n}, \qquad c_n \in k^\times, \qquad \delta_n \in \Gamma,$$
where the $\delta_n$ decrease strictly to $0$, and every $\delta_n$ lies in the class $\rho_0$ of $\Gamma/p\Gamma$. Let $g = g_{\rho_0}$ be the box representative of $\rho_0$. Then $g \notin p\Gamma$, and $\delta_n \equiv g$ modulo $p\Gamma$. We put
$$Z = \sum_n\zeta_nu^{f_n}, \qquad \zeta_n = c_n^{1/p}, \qquad f_n = \frac{g - \delta_n}{p} \in \Gamma,$$
so that $Z^p = u^gY$ (Proposition 9.33.30). The $f_n$ increase strictly to $g/p$. As in Section 9.53,
$$B = K_0(Y), \qquad L = h(B), \qquad E = L(Z) = h(K_0(Z)),$$
and $E/L$ is immediate of degree $p$ (Lemma 9.33.20). In particular $E$ is immediate over $K_0$, and $\nu(E^\times) = \Gamma$.

The base change. We put
$$\Gamma' = \Gamma + \mathbb{Z}\frac gp, \qquad K'_0 = K_0(u^{g/p}) = k(u^\gamma : \gamma \in \Gamma').$$
The group $\Gamma'$ is finitely generated and torsion free, so it is free. Its rank is $r$, since $\mathbb{Q}\Gamma' = \mathbb{Q}\Gamma$. A basis of a free subgroup of $\mathbb{R}$ becomes positive after a change of signs. So $\Gamma'$, $K'_0$ and the same field $\mathbb{M}$ satisfy the Setting of Sections 9.33 and 9.41. We consider the condition

- (H2-bc) at least two classes of $\Gamma/(p\Gamma + \mathbb{Z}g)$ contain $f_n$ for infinitely many $n$.

The hypotheses (H0), (H1), (H1'), (H2) and (SEP) on a sequence are those of Section 9.33.

Distances and types. Lemma 9.6.1 applies in $\mathbb{M}$. Let $y \in \mathbb{M}$ be transcendental over a subfield $L'$, with $\operatorname{dist}(y, L')$ finite. Then $y$ has transcendental type over $L'$ if and only if $\nu(y - a) < \operatorname{dist}(y, L')$ for every $a \in L'^{ac}$. By Theorem 9.37.2, part 3, a series $\sum_nb_nu^{e_n}$ with $b_n \in k^\times$ and $e_n \in \Gamma$ increasing strictly to a real number $D$ is transcendental over $K_0$, of transcendental type over $K_0$, and has $\operatorname{dist}(\cdot, K_0) = D$, not attained.

Two results of Sections 9.121 and 9.126 for every $p$. Lemma 9.126.1 (the ball lemma) is stated in the Setting of Section 9.121, with $p = 2$ and $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$. Its proof uses only Lemma 9.6.1, the factorization of a polynomial over $K_0^{ac}$ and the universal property of the henselization. So it holds word for word for every $p$ and every $\Gamma$ of this Setting. The same holds for Lemma 9.121.2, whose proof uses only Lemma 9.24.15, Lemma 9.2.2, part 1, [Kap42], Theorem 3, and Lemma 3.58.4, part 1. We use both lemmas in this form. The ball lemma says this. Let $\omega_0 \in \mathbb{M}$ have transcendental type over $K_0$, with $D = \operatorname{dist}(\omega_0, K_0)$ finite, and let $\nu(\omega - \omega_0) \ge D$. Then $\omega \mapsto \omega_0$ gives a valued isomorphism $h(K_0(\omega)) \to h(K_0(\omega_0))$ over $K_0$, and one of the two fields is algebraically maximal if and only if the other one is.

The fields of Theorem 9.34.8. Here $p = 2$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, $u_1 = u$ and $\lambda = \sqrt2 - 1$. As in Part G of Section 9.126,
$$Y = \sum_n\sigma_nu^{-\lambda^{2n}}, \qquad Z = \sum_n\sigma_n^{1/2}u^{\varepsilon_n}, \qquad \varrho = \sum_nr_nu^{1 - \lambda^n}, \qquad z = Z + \varrho,$$
with $\varepsilon_n = (1 - \lambda^{2n})/2$ and $Z^2 = u_1Y$. Theorem 9.34.8 calls the series $\varrho$ by the letter $w$. This is (S1) with $R = \{[1]\}$ and $g = 1$ (Remark 9.121.32). The variant of Theorem 9.34.8 for $p = 3$ has $\delta_n = \lambda^{8n}$, $Z^3 = u_1Y$, $Z = \sum_nc_n^{1/3}u^{(1 - \lambda^{8n})/3}$ and the same $\varrho$. For a generalized Hahn datum $(Y, z)$ we use the notation of Section 9.126: $t_1 = \varphi(Y)$, $t_2 = Y + z$, $\zeta = \varphi(z)$, $F^\sharp = K_0(Y, z)$ and $F^\flat = K_0(t_1, t_2)$.

### Part A. A descent lemma

**Lemma 9.129.1 (descent through a purely ramified step).** Let $N$ be a henselian valued field, and let $N'/N$ be a finite extension with $[N' : N] = e(N'/N)$. If $N'$ is algebraically maximal, then $N$ is algebraically maximal. No separability is assumed.

Status: a result of this project from the q9826h research notes, checked by the referee report on them, which found the proof complete and searched for a counterexample with defect. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Fix an algebraic closure $\Omega$ of $N'$. It is an algebraic closure of $N$ too. Since $N$ is henselian, its valuation has a unique extension to $\Omega$. So every algebraic extension of $N$ embeds into $\Omega$ over $N$ as a valued field, and we may take all extensions and composita inside $\Omega$. A proper immediate algebraic extension of $N$ contains a proper finite subextension, and that subextension is immediate. So it is enough to show the following: if $N_1/N$ is finite and immediate, then $N_1 = N$.

Put $n = [N' : N] = e(N'/N)$. The fields $N'$, $N_1$ and $N_1N'$ are finite over the henselian field $N$, so they are henselian. The fundamental inequality for $N'/N$ gives $n \cdot f(N'/N) \le n$, so $f(N'/N) = 1$.

The value group of $N_1N'$ contains that of $N'$, and $N_1$ has the value group of $N$. So
$$e(N_1N'/N_1) \ge [\nu(N'^\times) : \nu(N^\times)] = n.$$
The field $N_1N'$ is generated over $N_1$ by generators of $N'$ over $N$, so $[N_1N' : N_1] \le [N' : N] = n$. The fundamental inequality for $N_1N'/N_1$ gives
$$n \le e(N_1N'/N_1) \le e(N_1N'/N_1)f(N_1N'/N_1) \le [N_1N' : N_1] \le n.$$
So all these numbers are equal. In particular $f(N_1N'/N_1) = 1$, and $e(N_1N'/N_1) = n$. The value group of $N_1N'$ contains that of $N'$, and both have index $n$ over the value group of $N$. So they are equal. The residue field of $N_1N'$ is that of $N_1$, which is that of $N$, and that is also the residue field of $N'$, since $f(N'/N) = 1$. So $N_1N'/N'$ is immediate.

The tower law gives
$$[N_1N' : N'] = \frac{[N_1N' : N_1][N_1 : N]}{[N' : N]} = [N_1 : N].$$
Since $N'$ is algebraically maximal and $N_1N'/N'$ is finite and immediate, $N_1N' = N'$. So $[N_1 : N] = 1$. $\square$

The proof handles a defect of $N_1N'/N_1$ directly. The equality $e = n$ leaves no room for a defect above $N_1$.

**Remark 9.129.2 (algebraic maximality does not ascend).** The converse of Lemma 9.129.1 fails. Take (S1) under the hypotheses of Theorem 9.129.3 below, and put $N = E$ and $N' = L^{1/p}$.

1. $[L^{1/p} : E] = e(L^{1/p}/E) = p^r$. Indeed, the extension $L/B$ is separable algebraic, so $L = BL^p$ (fact (F) of Section 9.53). Since $B = k(u^{g_1}, \dots, u^{g_r}, Y)$ and $k$ is perfect, we get $L^{1/p} = L(u^{g_1/p}, \dots, u^{g_r/p}, Y^{1/p})$. Here $Y^{1/p} = u^{-g/p}Z$, and $u^{g/p}$ is a product of powers of the $u^{g_i/p}$. So $L^{1/p} = E(u^{g_1/p}, \dots, u^{g_r/p})$, and $[L^{1/p} : E] \le p^r$. The value group of $L^{1/p}$ is $\frac1p\Gamma$, and that of $E$ is $\Gamma$, so $e(L^{1/p}/E) = p^r$. The fundamental inequality gives equality.
2. The Frobenius map $x \mapsto x^p$ is an automorphism of the field $\mathbb{M}$ that multiplies the valuation by $p$. It maps $L^{1/p}$ onto $L$, and it maps immediate extensions to immediate extensions. The field $L$ is not algebraically maximal (Proposition 9.33.30). So $L^{1/p}$ is not algebraically maximal, while $E$ is algebraically maximal by Theorem 9.129.3.

Remark 9.53.15 says that $L^{1/p}/E$ is defectless and $E^{1/p}/L^{1/p}$ is immediate of degree $p$. This agrees with part 1. A second test case agrees with Lemma 9.129.1. Put $N = L$ and $N' = L(u^{g/p})$, which is $h(K'_0(Y))$ by the argument of Step 2 below. Here $[N' : N] = e(N'/N) = p$. Over $\Gamma'$, every $\delta_n$ lies in $g + p\Gamma \subseteq p\Gamma'$, so $Y$ has the single recurring class $0$, and Proposition 9.33.30 (which allows the class $0$) shows that $N'$ is not algebraically maximal. Neither is $N$. This is what Lemma 9.129.1 permits.

Status: a remark of this project from the referee report on the q9826h research notes (its two test cases for the descent lemma).

This statement is not in Lean.

### Part B. Base change in the one-class setting

**Theorem 9.129.3 (one-class algebraic maximality by base change).** Take (S1). Assume (H2-bc), and assume that $(\delta_n)$ satisfies (SEP). Let the $c_n \in k^\times$ be arbitrary. Put $Y' = u^{-g/p}Z = Y^{1/p}$ and $E' = E(u^{g/p})$.

1. $E' = h(K'_0(Y'))$, and $E'$ is algebraically maximal.
2. $[E' : E] = e(E'/E) = p$.
3. $E = h(B)(Z)$ is algebraically maximal. So the property P of Section 9.53 holds (Proposition 9.53.22, part 1).

Status: a result of this project from the q9826h research notes, checked by the referee report on them, which matched the hypotheses with those of Theorem 9.33.36 and Corollary 9.41.5, part 3, step by step. It is relative to Theorem 9.33.36 and Corollary 9.41.5, part 3, which have had no outside reading. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Step 1 (the new series). We have $(u^{-g/p}Z)^p = u^{-g}Z^p = Y$, so $Y' = Y^{1/p}$. Also
$$Y' = \sum_nc_n^{1/p}u^{-\delta_n/p}, \qquad \frac{\delta_n}p = \frac gp - f_n \in \Gamma'.$$
The numbers $\delta_n/p$ decrease strictly to $0$, and $c_n^{1/p} \in k^\times$, since $k$ is perfect. So $Y'$ is a series of the Setting of Section 9.33 over $\Gamma'$ and $K'_0$. Since $u^{g/p} \in K'_0$, we have $K'_0(Y') = K'_0(Z)$.

Step 2 ($E' = h(K'_0(Y'))$). The field $E'$ is finite over the henselian field $E$, so it is henselian. It contains $K'_0(Z)$. The henselization of $K'_0(Z)$ in $\mathbb{M}$ lies in every henselian subfield of $\mathbb{M}$ that contains $K'_0(Z)$. So $h(K'_0(Z)) \subseteq E'$. Conversely, $h(K'_0(Z))$ is henselian and contains $K_0(Z)$, so it contains $h(K_0(Z)) = E$. It also contains $u^{g/p}$. So it contains $E'$.

Step 3 ((H1') over $\Gamma'$, hence (H0)). We have $p\Gamma' = p\Gamma + \mathbb{Z}g \subseteq \Gamma$. Let $1 \le N \le p - 1$. A sum of $N$ terms $\delta_{n_i}/p$ equals $Ng/p$ plus an element of $\Gamma$. If $Ng/p$ were in $\Gamma$, then $Ng \in p\Gamma$. Since $\Gamma/p\Gamma$ is a vector space over $\mathbb{F}_p$ and $N$ is a unit modulo $p$, this gives $g \in p\Gamma$, which is false. So the sum is not in $\Gamma$, and not in $p\Gamma' \subseteq \Gamma$. This is (H1') for every set of recurring classes. With $N = 1$ it gives (H0).

Step 4 ((H2) over $\Gamma'$). We have $\delta_n/p - \delta_m/p = f_m - f_n$, and $p\Gamma' = p\Gamma + \mathbb{Z}g$. So $\delta_n/p$ and $\delta_m/p$ lie in one class modulo $p\Gamma'$ if and only if $f_n$ and $f_m$ lie in one class modulo $p\Gamma + \mathbb{Z}g$. So (H2) for $(\delta_n/p)$ over $\Gamma'$ is exactly (H2-bc).

Step 5 ((SEP)). A relation $\sum_tc_t\delta_{x_t}/p = \omega$ is the relation $\sum_tc_t\delta_{x_t} = p\omega$, and the splitting conclusion of (SEP) passes back after division by $p$. So $(\delta_n/p)$ satisfies (SEP) with $G'_0(s, D, \mathcal{E}) = G_0(s, D, p\mathcal{E})$.

Step 6 (part 1). The normalization of Section 9.33 removes finitely many terms of $Y'$. This changes $Y'$ by an element of $K'_0$, and it changes no field. By Steps 3 to 5, Corollary 9.41.5, part 3, applies to $Y'$ over $\Gamma'$, for every $p$. For $p = 2$, Theorem 9.33.36 applies as well, by (H0), (H2) and (SEP). Either result shows that $h(K'_0(Y'))$ is algebraically maximal. With Step 2 this is part 1.

Step 7 (part 2). The value group of $E$ is $\Gamma$. The element $g/p$ has order $p$ modulo $\Gamma$: for an integer $j$, $jg/p \in \Gamma$ if and only if $jg \in p\Gamma$, and this holds if and only if $p$ divides $j$, since $g \notin p\Gamma$. So $e(E'/E) \ge p$. The element $u^{g/p}$ is a root of $X^p - u^g$ with $u^g \in E$, so $[E' : E] \le p$. The fundamental inequality gives $e(E'/E) \le [E' : E]$. So both are $p$.

Step 8 (part 3). Lemma 9.129.1 with $N = E$ and $N' = E'$ shows that $E$ is algebraically maximal. Proposition 9.53.22, part 1, gives P. $\square$

The extension $E'/E$ is purely inseparable of degree $p$. The admissible groups of Section 9.41 have index prime to $p$, so they do not cover this step. This is why the descent of Lemma 9.129.1 is needed, and why it must not use separability.

**Remark 9.129.4 (the Frobenius form and four consistency checks).**

1. (Frobenius form.) Put $\Gamma''' = p\Gamma' = p\Gamma + \mathbb{Z}g$ and $K'''_0 = k(u^\gamma : \gamma \in \Gamma''')$. The Frobenius map sends $K'_0$ onto $K'''_0$ and $Y' = Y^{1/p}$ to $Y$. So it maps $E'$ onto $L''' = h(K'''_0(Y))$. Theorem 9.129.3 thus says this: over the smaller monomial field $K'''_0$, the series $Y$ itself has two recurring classes, so $L'''$ is algebraically maximal by Section 9.33. Then $E$, which lies in $E' = L'''^{1/p}$ as a subfield with $[E' : E] = e(E'/E)$, inherits algebraic maximality by Lemma 9.129.1. For E2 (Corollary 9.129.5), $\Gamma''' = \mathbb{Z} + \mathbb{Z}2\sqrt2$. In the basis $(1, 2\sqrt2)$, the number $\delta_n = a_n - b_n\sqrt2$ has the coordinates $(a_n, -b_n/2)$, and its classes modulo $2\Gamma'''$ are $(1, 1)$ and $(1, 0)$. Both recur, and neither is $0$.
2. Remark 9.53.15 says that $E$ is not inseparably defectless. This is no contradiction: Remark 9.129.2 shows that $E \subseteq L^{1/p}$ with $L^{1/p}$ isomorphic to $L$, and the defect of $E^{1/p}/E$ sits above $L^{1/p}$.
3. Proposition 9.33.30 says that $L$ is not algebraically maximal. Over $\Gamma'$, the field $L(u^{g/p})$ has the single class $0$ and is not algebraically maximal either (Remark 9.129.2). This is what the contrapositive of Lemma 9.129.1 predicts.
4. The text after Question 9.34.13 says that the method of Section 9.33 does not apply to $h(K_0(Z))$, because the class $0$ recurs among the exponents $\varepsilon_n$. The shift by $u^{-g/p}$ removes exactly this class. Example 9.53.12 (the candidates $cZ$ with $c$ a monomial give no immediate purely inseparable step) is consistent with Theorem 9.129.3.

Status: part 1 is the equivalent form suggested by the referee report on the q9826h research notes, with its computation for E2. Parts 2 to 4 are consistency checks of that report.

This statement is not in Lean.

### Part C. The examples E2 and E8

**Corollary 9.129.5 (E2 and E8).** Take E2 or E8 of Example 9.33.38 in (S1) with $g = 1$, as in Example 9.53.9, with any coefficients $c_n \in k^\times$. Then (H2-bc) and (SEP) hold, and $E = h(B)(Z)$ is algebraically maximal. So the property P of Section 9.53 holds for E2 and E8.

1. (E2: $p = 2$, $\beta = 3 - 2\sqrt2$, $\delta_n = \beta^n$.) In the basis $(\frac12, \sqrt2)$ of $\Gamma' = \mathbb{Z}\frac12 + \mathbb{Z}\sqrt2$, the class of $\delta_n/2$ modulo $2\Gamma'$ is $(1, 1)$ for odd $n$ and $(1, 0)$ for even $n$.
2. (E8: $p = 3$, $\beta = 577 - 408\sqrt2$, $\delta_n = \beta^n$.) In the basis $(\frac13, \sqrt2)$ of $\Gamma' = \mathbb{Z}\frac13 + \mathbb{Z}\sqrt2$, the class of $\delta_n/3$ modulo $3\Gamma'$ is $(1, -n \bmod 3)$. All three classes recur, and (H1) holds with $\chi$ the first coordinate.

Status: a result of this project from the q9826h research notes, checked by the referee report on them. The class patterns were checked by exact arithmetic in $\mathbb{Z}[\sqrt2]$ by the author (for $n \le 40$ and $n \le 25$) and by the referee (for $n \le 60$ and $n \le 30$). No proof depends on these computations. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* In both cases $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$ is a ring, $\beta$ is a unit of norm $1$ with $0 < \beta < 1$, and its conjugate is greater than $1$. So $(\delta_n)$ satisfies (SEP) by Lemma 9.33.5 with $\kappa = 1$. Also $\beta \equiv 1$ modulo $p\Gamma$, so every $\delta_n$ lies in the class of $1$, and $g = 1$. Write $\beta^n = a_n - b_n\sqrt2$ with integers $a_n, b_n$.

(1) We have $\beta^{n+1} = (a_n - b_n\sqrt2)(3 - 2\sqrt2)$, so
$$a_{n+1} = 3a_n + 4b_n, \qquad b_{n+1} = 2a_n + 3b_n,$$
with $a_1 = 3$ and $b_1 = 2$. By induction $a_n$ is odd and $b_n$ is even. Then $b_{n+1}/2 = a_n + 3b_n/2 \equiv 1 + b_n/2$ modulo $2$, and $b_1/2 = 1$. So $b_n/2 \equiv n$ modulo $2$. Since $1 = 2 \cdot \frac12$, we have $\Gamma' = \mathbb{Z}\frac12 + \mathbb{Z}\sqrt2$, and
$$\frac{\delta_n}2 = a_n \cdot \frac12 + \Big(-\frac{b_n}2\Big)\sqrt2.$$
So the class of $\delta_n/2$ modulo $2\Gamma'$ is $(1, n \bmod 2)$. Two classes recur. By Step 4 of the proof of Theorem 9.129.3 this is (H2-bc). Equivalently, $f_n = \varepsilon_n \equiv n(1 + \sqrt2)$ modulo $2\Gamma$ (Lemma 9.126.29, part 1), which is the alternation $(1, 1)$, $(0, 0)$ of Example 9.53.9, and the two classes stay distinct modulo $2\Gamma + \mathbb{Z}$.

(2) We have $\beta = 1 + 3\gamma$ with $\gamma = 192 - 136\sqrt2$. Since $\Gamma$ is a ring, the binomial theorem gives $\beta^n \equiv 1 + 3n\gamma$ modulo $9\Gamma$. So $a_n \equiv 1 + 576n \equiv 1$ modulo $3$, $3$ divides $b_n$, and $b_n/3 \equiv 136n \equiv n$ modulo $3$. In the basis $(\frac13, \sqrt2)$ of $\Gamma'$,
$$\frac{\delta_n}3 = a_n \cdot \frac13 + \Big(-\frac{b_n}3\Big)\sqrt2,$$
with the class $(1, -n \bmod 3)$ modulo $3\Gamma'$. All three classes $(1, 0)$, $(1, 1)$ and $(1, 2)$ recur, so (H2) holds over $\Gamma'$, which is (H2-bc). The first coordinate is a homomorphism $\chi : \Gamma'/3\Gamma' \to \mathbb{F}_3$ with $\chi = 1$ on every recurring class. This is (H1), and a sum of $N$ recurring classes with $N \in \{1, 2\}$ has $\chi = N \ne 0$, which is (H1'). Step 3 of the proof of Theorem 9.129.3 gives (H1') in any case.

Theorem 9.129.3 now applies to both. $\square$

### Part D. The fields of Theorem 9.34.8

**Corollary 9.129.6 (the $z$ side of Theorem 9.34.8).** Let $(Y, z)$ be the datum of Theorem 9.34.8, with $p = 2$, or its variant with $p = 3$ and $Z^3 = u_1Y$.

1. $h(K_0(z))$ is valued-isomorphic over $K_0$ to $E = h(K_0(Z)) = h(B)(Z)$, and it is algebraically maximal.
2. $h(K_0(\zeta)) = h(K_0(z))$, for $p = 2$ and for $p = 3$. So $h(K_0(\zeta))$ is algebraically maximal.
3. $F^\sharp = K_0(z, Y)$ and $F^\flat = K_0(\zeta, t_2)$. So $F^\sharp$ and $F^\flat$ have presentations whose first entries $z$ and $\zeta$ have algebraically maximal henselizations.
4. Apply the Setting of Section 9.124 to $F = F^\sharp$ and $u = z$. Then $D(h(K_0(z)))$ is empty, condition (b) of Section 9.124 holds for $z$, and every element of $(F^\sharp)^h$ that is transcendental over $K_0(z)$ is good over $K_0(z)$.

Status: a result of this project from the q9826h research notes, checked by the referee report on them, with its repairs R1 (part 2 for every $p$) and R2 (the citations of part 4). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) For $p = 2$, Proposition 9.126.28, parts 2 and 4, gives a valued isomorphism $h(K_0(z)) \to h(K_0(Z)) = h(B)(Z)$ over $K_0$. For $p = 3$ we repeat its proof. The exponents $f_n = (1 - \lambda^{8n})/3$ of $Z$ lie in $\Gamma$ and increase strictly to $\frac13$, so $Z$ has transcendental type over $K_0$ with $\operatorname{dist}(Z, K_0) = \frac13$, not attained (Theorem 9.37.2, part 3). The supports of $Z$ and $\varrho$ are disjoint, and $\nu(z - Z) = \nu(\varrho) = 1 - \lambda = 2 - \sqrt2$. We have $2 - \sqrt2 > \frac12 > \frac13$, since $(\frac32)^2 = \frac94 > 2$. The ball lemma with $\omega_0 = Z$ and $\omega = z$ gives the valued isomorphism $h(K_0(z)) \to h(K_0(Z)) = E$. By Corollary 9.129.5, $E$ is algebraically maximal: the datum of Theorem 9.34.8 is E2 with $g = 1$, and its variant is E8 with $g = 1$, since $\lambda^8 = 577 - 408\sqrt2$. So $h(K_0(z))$ is algebraically maximal.

(2) We have $\zeta = z^p - z \in K_0(z)$, so $h(K_0(\zeta)) \subseteq h(K_0(z))$. Conversely, $\nu(z) = \nu(Z) = f_1 > 0$, so $\nu(\zeta) = \nu(z) > 0$. The polynomial $X^p - X - \zeta$ has coefficients of value at least $0$ in $K_0(\zeta)$, and its reduction $X^p - X$ has the simple root $0$. By Hensel's lemma it has a root of positive value in $h(K_0(\zeta))$. Its roots are $z + i$ with $i \in \mathbb{F}_p$, and only $z$ has positive value. So $z \in h(K_0(\zeta))$.

(3) $F^\sharp = K_0(Y, z)$ by definition, and $F^\flat = K_0(\zeta, t_2)$ by Lemma 9.61.1, part 1.

(4) The datum is in regime (A), so $(x, Y, z)$ are data of T5-R by the third bullet of the Setting of Section 9.61, and $\tau(F^\sharp) = 2$ by Corollary 9.61.12, part 1. So the Setting of Section 9.124 applies. That Setting works in the completion of an algebraic closure of $\hat F$. This field embeds into $\mathbb{M}$ over $F^\sharp$, since $\mathbb{M}$ is complete and algebraically closed and contains $F^\sharp$. So all henselizations and distances may be read in $\mathbb{M}$. Theorem 9.124.28 (part 2 implies part 3) gives $D(h(K_0(z))) = \emptyset$, and Corollary 9.124.9 gives (b). Finally $F^\sharp \subseteq H$ is immediate over $K_0$, and Lemma 9.121.2 with $w = z$ and $N = F^\sharp$ gives the last claim. $\square$

**Remark 9.129.7 (cell 3 again, and Corollary 9.121.29).**

1. Part 4 with the element $Y$ shows that $Y$ is good over $K_0(z)$. So condition (iii) of Lemma 9.61.1, part 3, holds, and Lemma 9.61.1, part 4, shows that $F^\flat$ and $F^\sharp$ lie in cell 3. This is a second proof of the cells in Corollary 9.61.12, part 1.
2. Corollary 9.121.29 says that $h(K_0(z))$ is not algebraically maximal for every (O2) datum. There $Y$ has algebraic type over $K_0(z)$ (Corollary 9.61.15, part 2). The fields of Theorem 9.34.8 lie in cell 3 and not in (O2). So the two results do not conflict. Proposition 9.129.10, part 3, below shows more: no datum with $z$ near a monomial multiple of $Z$ over such a base lies in (O2).
3. Remark 9.126.30 noted that the Artin-Schreier witness $\varphi(\theta + tZ) = tZ$ gives a ramified extension of $h(B)(Z)$ and does not decide algebraic maximality. Theorem 9.129.3 decides it without any witness. By Theorem 9.124.28, the question "is $h(B)(Z)$ algebraically maximal?" was the question "does $h(K_0(z))$ have a defect center?". Corollary 9.129.6 answers both: it has none.

Status: a remark of this project from the q9826h research notes and the referee report on them.

This statement is not in Lean.

Theorem 9.129.3 and Corollaries 9.129.5 and 9.129.6 settle these open items.

- Section 9.121: open item 4, item 6 of what the section does not prove, and the third bullet of Remark 9.121.35. The field $h(K_0(z)) = h(K_0(\zeta))$ is algebraically maximal.
- Section 9.126: open item 10, item 6 of what the section does not prove, and the question of Remark 9.126.30. $D(h(K_0(z)))$ is empty.
- Section 9.53, for E2 and E8 and for every (S1) base with (H2-bc) and (SEP): open item 2 (there is no immediate purely inseparable extension of $E$ of degree $p$, since $E$ has no proper immediate algebraic extension at all), open item 4 (yes, $E$ is algebraically maximal, so it is separable-algebraically maximal), and item 3 of what the section does not prove (since P holds, no immediate separable defect of $L$ survives over $E$).
- Section 9.44, open item 1, which is the corrected form of Question 9.34.13, for the same bases: every proper immediate algebraic extension of $L$ becomes trivial or ramified over $L(Z)$, by Proposition 9.53.22, part 1.

Open item 1 of Section 9.53, on the immediate separable extensions of $L$ of degree $p^2$ or of infinite degree, is not settled.

### Part E. A test for coordinates

**Theorem 9.129.8 (the base-change test).** Take the Setting of Section 9.37: data of Target T5 for $x = (x_1, \dots, x_m)$ with $m \ge 2$, any prime $p$, $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$, and $K_0$ identified with $k(u^\gamma : \gamma \in \Gamma)$ in $\mathbb{M} = k((u^{\mathbb{Q}\Gamma}))$. Let $D \in \mathbb{Q}\Gamma$, put $\Gamma'' = \Gamma + \mathbb{Z}D$, and let $\omega_0 = \sum_nc_nu^{e_n} \in \mathbb{M}$ with $c_n \in k^\times$ and $e_n \in \Gamma$ increasing strictly to $D$. Put $\delta_n = D - e_n$. These lie in $\Gamma''$ and decrease strictly to $0$. Assume that $(\delta_n)$ satisfies (H1'), (H2) and (SEP) over $\Gamma''$, or, for $p = 2$, (H0), (H2) and (SEP).

1. $h(K_0(\omega_0))$ is algebraically maximal.
2. Let $s_1 \in N_2 = F^h$ be transcendental over $K_0$, with $D = \operatorname{dist}(s_1, K_0)$, and let $\omega_0 = y(s_1)$ be its canonical series (Theorem 9.37.2, part 2). Then $h(K_0(s_1))$ is algebraically maximal.
3. In part 2, let $F$ lie in (O2). Then no $s \in N_2$ satisfies $N_2 = h(K_0(s_1, s))$.

So on a field of (O2), for every $s_1 \in N_2$ that is transcendental over $K_0$ and has its distance $D$ in $\mathbb{Q}\Gamma$ and a partner $s$, the sequence $(D - e_n)$ of its canonical series fails one of these hypotheses over $\Gamma + \mathbb{Z}D$.

Status: a result of this project from the q9826h research notes, checked by the referee report on them, with its repairs R3 (the remark below) and R4 (part 1 for elements of $\mathbb{M}$). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By Theorem 9.37.2, part 3, $\omega_0$ is transcendental over $K_0$ and of transcendental type, and $h(K_0(\omega_0))$ lies in $H$, so it is immediate over $K_0$ with value group $\Gamma$. Let $m'$ be the order of $D$ modulo $\Gamma$. The element $u^D$ is a root of $X^{m'} - u^{m'D}$, so $[h(K_0(\omega_0))(u^D) : h(K_0(\omega_0))] \le m'$. The value group of $h(K_0(\omega_0))(u^D)$ contains $\Gamma + \mathbb{Z}D$, which has index $m'$ over $\Gamma$. By the fundamental inequality, the degree and the ramification index are both $m'$. Put $K''_0 = K_0(u^D) = k(u^\gamma : \gamma \in \Gamma'')$ and $y' = u^{-D}\omega_0 = \sum_nc_nu^{-\delta_n}$. As in Step 2 of the proof of Theorem 9.129.3, $h(K_0(\omega_0))(u^D) = h(K''_0(y'))$. The group $\Gamma''$ is free of rank $m$ with a positive basis, as in the Setting. After the normalization of Section 9.33, which changes no field, Corollary 9.41.5, part 3, or for $p = 2$ Theorem 9.33.36, shows that $h(K''_0(y'))$ is algebraically maximal. Lemma 9.129.1 with $N = h(K_0(\omega_0))$ and $N' = h(K''_0(y'))$ shows that $h(K_0(\omega_0))$ is algebraically maximal.

(2) By Theorem 9.37.2, part 2, $s_1 \mapsto y(s_1)$ gives a valued isomorphism $K_0(s_1) \to K_0(y(s_1))$ over $K_0$. By the universal property of the henselization (fact (a) of Section 3.45) it extends to a valued isomorphism of the henselizations. Part 1 applies to $\omega_0 = y(s_1)$.

(3) Corollary 9.63.10, part 1, with this $s_1$, using part 2. $\square$

**Remark 9.129.9 (what is new in the test).** For $D$ in $\Gamma$, Theorem 9.129.8 is the criterion of Sections 9.33 and 9.41, applied to $u^{-D}\omega_0$. For $D$ outside $\Gamma$, the series $y'$ has exponents outside $\Gamma$, so Sections 9.33 and 9.41 do not apply to it literally, and the test needs the descent of Lemma 9.129.1. This descent is tame when the order of $D$ modulo $\Gamma$ is prime to $p$.

Status: a remark of this project, in the wording of the repair R3 of the referee report on the q9826h research notes.

This statement is not in Lean.

From here to the end of Part E, $p = 2$ and $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, as in Target T5. Coordinates, presentations and the kinds (O-a) and (O-b) are those of Definition 9.121.1 and Theorem 9.121.25.

**Proposition 9.129.10 (the known bases with $\tau = 2$ are not of kind (O-b)).**

1. The fields $F^\sharp$ and $F^\flat$ of Theorem 9.34.8 have the presentations $(z, Y)$ and $(\zeta, t_2)$, with algebraically maximal first entries (Corollary 9.129.6). They are fields of data of T5-R with $\tau = 2$ in cell 3 (Corollary 9.61.12, part 1). So every step over one of them that lies in (O2) is of kind (O-a).
2. The base $K'$ of Example 9.121.34 has the presentation $(b, Y)$ with $h(K_0(b))$ algebraically maximal (Example 9.121.34, part 3).
3. Let $(Y, z)$ be a datum of Hahn type over an (S1) base with (H2-bc) and (SEP). Let $\mu$ be a monomial of $K_0$ with $\nu(z - \mu Z) \ge \nu(\mu) + \frac g2$. Then $h(K_0(z))$ is algebraically maximal, and $Y$ is good over $K_0(z)$. So $(z, Y)$ is a good pair that generates $F^\sharp$, and $F^\sharp$ does not lie in (O2).

Status: a result of this project from the q9826h research notes, checked by the referee report on them. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) and (2) are the cited results, with Theorem 9.121.25.

(3) The series $\mu Z$ has the exponents $\nu(\mu) + f_n \in \Gamma$, which increase strictly to $\nu(\mu) + \frac g2$. By Theorem 9.37.2, part 3, it has transcendental type over $K_0$, with that distance. The ball lemma gives a valued isomorphism $h(K_0(z)) \to h(K_0(\mu Z)) = h(K_0(Z)) = E$, and $E$ is algebraically maximal by Theorem 9.129.3. The field $F^\sharp \subseteq H$ is immediate over $K_0$, so Lemma 9.121.2 with $w = z$ and $N = F^\sharp$ makes $Y$ good over $K_0(z)$. If $F^\sharp$ were in (O2), then $(z, Y)$ would be a henselian good pair for $(F^\sharp)^h$ (Lemma 9.24.15 and Definition 9.24.17, part 1), against Corollary 9.60.7, part 3. $\square$

**Corollary 9.129.11 (what a base of kind (O-b) must satisfy).** Let $K'$ be a field of data of T5-R with $\tau(K') = 2$ in cell at most 3, and let some step $F = K'(y)$ lie in (O2) with $K'$ of kind (O-b). Embed $K'^h$ into $\mathbb{M}$ over $K_0$ (Theorem 9.23.1).

1. Every coordinate $w$ of $K'$ with $D = \operatorname{dist}(w, K_0)$ finite and in $\mathbb{Q}\Gamma$ has a canonical series whose sequence $(D - e_n)$ fails (H0), (H2) or (SEP) over $\Gamma + \mathbb{Z}D$.
2. Let $\omega_0 = \sum_nc_nu^{e_n} \in \mathbb{M}$ with $e_n \in \Gamma$ increasing strictly to some $D \in \mathbb{Q}\Gamma$, and let $(D - e_n)$ satisfy (H0), (H2) and (SEP) over $\Gamma + \mathbb{Z}D$. Then no coordinate $w$ of $K'$ satisfies $\nu(w - \omega_0) \ge D$.

Status: a result of this project from the q9826h research notes (their reduction for kind (O-b)), checked by the referee report on them, with its repair R4 (part 2 is stated for $\omega_0 \in \mathbb{M}$). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Otherwise Theorem 9.129.8, part 2, applied to the field $K'$ and $s_1 = w$, makes $h(K_0(w))$ algebraically maximal. This is against (O-b).

(2) By Theorem 9.129.8, part 1, $h(K_0(\omega_0))$ is algebraically maximal, and $\omega_0$ has transcendental type over $K_0$ with distance $D$. If $\nu(w - \omega_0) \ge D$, the ball lemma makes $h(K_0(w))$ algebraically maximal. This is against (O-b). $\square$

### Part F. Artin-Schreier roots on a good pair $(z, t_1)$

Parts F and G are written for $p = 2$, in the Setting of Section 9.126. So $\varphi(X) = X^2 + X$, signs do not matter, and $\ell = \operatorname{dist}(Y, K_0)$. In these two parts the letter $g$ denotes a rational function, as in Definition 9.126.3, and not a box representative. Let $(Y, z)$ be an (O2) datum with $(z, t_1)$ good. We put
$$C = K_0(z), \qquad N_2 = (F^\sharp)^h, \qquad \Lambda = \operatorname{dist}(Y, C), \qquad D_1 = \operatorname{dist}(t_1, C).$$
By Corollary 9.126.6, $\ell \le \Lambda \le 0$, $D_1$ is finite, $t_1$ has transcendental type over $C$, and blocker roots $a$ of $(C, Y)$ exist. For a blocker root $a$ with $\varphi(a) = g(z)$ and $d = \deg g \ge 1$ we put, as in Part E of Section 9.126,
$$w = Y - a, \qquad \xi = \varphi(w) = t_1 + g(z), \qquad d' = \operatorname{dist}(w, K_0).$$
Let $Q_0$ be the set of the elements $q = h(z) + \varphi(r)$ with $r \in C$ and $h \in K_0(X)$ of degree at most $1$, that is, $h$ constant in $K_0$ or a Moebius transformation over $K_0$.

**Theorem 9.129.12 (Artin-Schreier roots of the coordinate field).** Let $q \in h(C)$, and let $a' \in \mathbb{M}$ satisfy $\varphi(a') = q$ and $\nu(Y - a') > 0$.

1. $a' \in N_2$.
2. Put $C' = C(a')$ and $\xi' = t_1 + q$. Then $N_2 = h(C'(\xi'))$, and $h(C')$ is not of the form $h(K_0(s))$ for any $s \in N_2$.

Status: a result of this project from the q9826h research notes, checked by the referee report on them, with its cosmetic repair (the order of the first two steps of part 1). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The field $h(C)$ lies in $N_2$, and $t_1 \in F^\sharp$. So $\xi' = t_1 + q \in N_2$. Put $w' = Y + a'$. Then $\varphi(w') = \varphi(Y) + \varphi(a') = t_1 + q = \xi'$. Since $\nu(w') > 0$, we get $\nu(\xi') = \nu(w'^2 + w') = \nu(w') > 0$. The reduction of $X^2 + X + \xi'$ is $X(X + 1)$, with the simple root $0$. Since $N_2$ is henselian, Hensel's lemma gives a root of positive value in $N_2$. The two roots are $w'$ and $w' + 1$, and only $w'$ has positive value. So $w' \in N_2$, and $a' = Y + w' \in N_2$.

(2) Generation. The field $h(C'(\xi'))$ contains $a'$ and $\xi'$. By part 1, $w'$ is the root of positive value of $X^2 + X + \xi'$, so $w' \in h(C'(\xi'))$ by Hensel's lemma, and $Y = a' + w'$ lies there too. It also contains $z$. So it contains $F^\sharp$, hence $N_2$. It lies in $N_2$ by part 1. So $N_2 = h(C'(\xi'))$.

Goodness of $\xi'$ over $C'$. The element $a'$ is a root of $X^2 + X + q$, with $q$ algebraic over $C$. So $C' \subseteq C^{ac}$, and $C'^{ac} = C^{ac}$. Upper bound: let $e \in C^{ac}$. Then $e + q \in C^{ac}$, and $\xi' + e = t_1 + (q + e)$. Since $t_1$ has transcendental type over $C$, Lemma 9.6.1 gives $\nu(\xi' - e) < D_1$. With $e = \xi'$ this shows that $\xi'$ is transcendental over $C'$. Lower bound: by Lemma 9.6.1, $D_1$ is not attained in $C$. Choose $c_n \in C$ with $\nu(t_1 - c_n)$ increasing strictly to $D_1$. Since $q \in h(C) \subseteq \hat C$, choose $c'_n \in C$ with $\nu(q - c'_n) > \nu(t_1 - c_n)$. Then $\nu(\xi' - c_n - c'_n) = \nu(t_1 - c_n)$, and $c_n + c'_n \in C \subseteq C'$. So $\operatorname{dist}(\xi', C') = D_1$, and every value on $C'^{ac}$ is below $D_1$. By Lemma 9.6.1, $\xi'$ has transcendental type over $C'$. So $\xi'$ is good over $C'$, and over $h(C')$ by Lemma 9.24.15.

Conclusion. Suppose that $h(C') = h(K_0(s))$ with $s \in N_2$. The field $h(K_0(s))$ contains $C$, so $s$ is transcendental over $K_0$. By Lemma 9.24.15, $\xi'$ is transcendental and good over $K_0(s)$. The field $h(K_0(s, \xi'))$ contains $h(K_0(s)) = h(C')$ and $\xi'$, so it contains $h(C'(\xi')) = N_2$, and it lies in $N_2$. So $(s, \xi')$ is a henselian good pair for $N_2$ (Definition 9.24.17, part 1). This is against Corollary 9.60.7, part 3. $\square$

**Corollary 9.129.13 (the rational cases).** $\nu(t_1 + q) \le 0$ for every $q \in Q_0$.

Status: a result of this project from the q9826h research notes, checked by the referee report on them, with its repair R5 (the citation for the immediacy of $N_2$ over $K_0$). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Suppose that $\nu(t_1 + q) > 0$ with $q = h(z) + \varphi(r)$. By Hensel's lemma, $X^2 + X + t_1 + q$ has a root $w'$ of positive value. Put $a' = Y + w'$. Then $\varphi(a') = t_1 + (t_1 + q) = q$, and $\nu(Y - a') = \nu(w') > 0$. Since $q \in C$, Theorem 9.129.12 applies. We find $s \in N_2$ with $h(C(a')) = h(K_0(s))$. This contradicts Theorem 9.129.12, part 2.

Case $h$ Moebius. Put $a_h = a' + r$. Then $\varphi(a_h) = q + \varphi(r) = h(z)$. So $z = h^{-1}(\varphi(a_h)) \in K_0(a_h)$. Hence $r \in C \subseteq K_0(a_h)$, and $a' = a_h + r \in K_0(a_h)$. So $C(a') = K_0(z, a') = K_0(a_h)$. By Theorem 9.129.12, part 1, $a' \in N_2$, so $a_h \in N_2$. Take $s = a_h$.

Case $h = c$ constant in $K_0$. Put $b = a' + r$. Then $\varphi(b) = c$, and $b \in N_2$ by Theorem 9.129.12, part 1. The field $N_2$ is immediate over $K_0$: $F^\sharp$ is immediate over $K_0$ (Lemma 9.1.2, part 2), and a henselization is an immediate extension. This is also fact (I) of the Setting of Section 9.124. So $K_0^h(b) \subseteq N_2$ is immediate over $K_0^h$. The field $K_0^h$ is algebraically maximal (fact (D) of Section 9.37, from [Kuh10, Theorem 1.1]). So $b \in K_0^h \subseteq h(C)$. Then $a' = b + r \in h(C)$, and $h(C(a')) = h(C) = h(K_0(z))$. Take $s = z$. $\square$

**Corollary 9.129.14 (two consequences).**

1. $\nu(Y - r) \le 0$ for every $r \in C$. So $\Lambda \le 0$.
2. $\nu(t_1 + c + \varphi(r)) \le 0$ for all $c \in K_0$ and $r \in C$.

Status: a result of this project from the q9826h research notes, checked by the referee report on them. Part 1 is a second proof of the bound $\Lambda \le 0$ of Corollary 9.126.6, part 1, by a different route. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) If $\nu(Y - r) > 0$, then $q = \varphi(r) \in Q_0$, and $\nu(t_1 + q) = \nu(\varphi(Y + r)) = \nu(Y + r) > 0$. This contradicts Corollary 9.129.13. (2) This is Corollary 9.129.13 with $h = c$. $\square$

**Corollary 9.129.15 (a Moebius blocker root forces $\Lambda < 0$).** Let $a$ be a Moebius blocker root of $(C, Y)$. Then

1. $\nu(w - r) \le 0$ for every $r \in C$, so $\operatorname{dist}(w, C) \le 0$;
2. $\Lambda < \nu(w) \le 0$ and $d' \le 0$.

In particular $\Lambda < 0$. By Theorem 9.126.19, $a$ falls in case (i) of that theorem, now with these bounds.

Status: a result of this project from the q9826h research notes, checked by the referee report on them. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Let $r \in C$, and put $q = g(z) + \varphi(r)$. Since $g$ is a Moebius transformation, $q \in Q_0$. We have $t_1 + q = \varphi(Y) + \varphi(a) + \varphi(r) = \varphi(w + r)$. If $\nu(w + r) > 0$, then $\nu(t_1 + q) = \nu(w + r) > 0$, against Corollary 9.129.13.

(2) Part 1 with $r = 0$ gives $\nu(w) \le 0$. By the definition of a blocker root, $\nu(w) = \nu(Y - a) > \Lambda$ (this is also Lemma 9.126.18, part 3). Since $K_0 \subseteq C$, $d' \le \operatorname{dist}(w, C) \le 0$. $\square$

**Corollary 9.129.16 (the borderline $\Lambda = 0$).** Let $\Lambda = 0$, and let $a$ be a blocker root of $(C, Y)$, with $\varphi(a) = g(z)$.

1. $d \ge 2$.
2. $a \in N_2 \setminus h(C)$, and $h(K_0(z, a))$ is not of the form $h(K_0(s))$ with $s \in N_2$.
3. $a$ is a defect center of $h(C) = h(K_0(z))$ in the sense of Definition 9.124.1, read in $\mathbb{M}$, and $Y$ lies in its defect ball. The extension $h(C)(a)/h(C)$ is proper, immediate and inside $N_2$.

Status: a result of this project from the q9826h research notes, checked by the referee report on them. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By Corollary 9.129.15, a Moebius blocker root forces $\Lambda < 0$. So $d \ne 1$, and $d \ge 1$ by Lemma 9.126.4.

(2) We have $\varphi(a) = g(z) \in C \subseteq h(C)$ and $\nu(Y - a) > \Lambda = 0$. Theorem 9.129.12 with $q = g(z)$ and $a' = a$ gives $a \in N_2$ and the claim on $h(C(a)) = h(K_0(z, a))$. By Proposition 9.121.6, $a \notin h(C)$.

(3) The element $a$ is algebraic over $C$. By Proposition 9.121.6, $\operatorname{dist}(a, C) = 0$ is not attained. Since $C \subseteq h(C) \subseteq \hat C$, Lemma 9.44.1 shows that $\operatorname{dist}(a, h(C)) = 0$ and that it is not attained in $h(C)$. So $a$ is a defect center of $h(C)$, and its defect ball is $\{y : \nu(y - a) \ge 0\}$, which contains $Y$. The field $h(C)(a)$ lies in $N_2$, which is immediate over $K_0$, and $h(C)$ has the value group $\Gamma$ and the residue field $k$. So $h(C)(a)/h(C)$ is immediate, and it is proper by part 2. $\square$

This agrees with Theorem 9.124.28 and Corollary 9.121.29: on (O2) the field $h(K_0(z))$ is not algebraically maximal, so it must have defect centers.

**Proposition 9.129.17 (the link to the base (c)).** The base (c) $= K_0(t_1, z)$ is a field of data of T5-R with $\tau = 2$ (Proposition 9.121.27, part 3). It is generated by the good pair $(z, t_1)$, so it is not in cell 4 (Proposition 9.20.6 and Corollary 9.126.6, part 5). The field $F^\sharp$ is the step $K_0(t_1, z)(Y)$ with $\varphi(Y) = t_1$, and it lies in (O2). So:

1. $Y \notin h(K_0(t_1, z))$;
2. the base (c) is of kind (O-a) or of kind (O-b);
3. in kind (O-a), $F^\sharp$ is not rational over $K_0(w_0)$ for every presentation $(w_0, s)$ of the base (c) with $h(K_0(w_0))$ algebraically maximal.

Status: a result of this project from the q9826h research notes, checked by the referee report on them. Part 1 is the necessary condition that Proposition 9.121.30, part 5, suggests. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Theorem 9.121.25 with $K' = K_0(t_1, z)$ and $y = Y$. $\square$

So a good pair $(z, t_1)$ on (O2) gives a base with $\tau = 2$, not in cell 4, that carries an (O2) step. This links the question of the good pair to the question of the bases of kind (O-b).

### Part G. The centers of case (i)

We keep the notation of Part F. Case (i) of Theorem 9.126.19 is the case where (Ex) fails for $a$ and the swapped exchange fails too. By Lemma 9.126.15, the failure of (Ex) gives elements $e' \in K_0(w)^{ac} \setminus K_0^{ac}$ with $\nu(a - e') > \ell$. The ball criterion (Proposition 9.126.21) needs a center $\omega_0$ of transcendental type over $K_0$ with $h(K_0(\omega_0))$ algebraically maximal. We ask which centers case (i) itself provides.

**Proposition 9.129.18 (the twins of $Y$).** Let $y' \in \mathbb{M}$ satisfy $\nu(Y - y') \ge \ell$. Then $h(K_0(y'))$ is valued-isomorphic to $h(B)$ over $K_0$, and it is not algebraically maximal. This applies to $y' = Y$, to every blocker root $a$, and to every $e'$ of Lemma 9.126.15. So none of $Y$, $a$ and $e'$ is a center for the ball criterion, and every center $\omega_0$ of that criterion satisfies $\nu(\omega_0 - Y) < \ell$.

Status: a result of this project from the q9826h research notes, checked by the referee report on them, in the narrow form that the report states: the centers that case (i) produces are twins of $Y$. This does not exclude an algebraically maximal center elsewhere near a coordinate. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By Theorem 9.37.2, part 3, $Y$ has transcendental type over $K_0$, and $\ell$ is finite and not attained. The ball lemma (Lemma 9.126.1, parts 3 and 4) with $\omega_0 = Y$ and $\omega = y'$ gives the valued isomorphism $h(K_0(y')) \to h(B)$. By Corollary 9.121.29, $h(B)$ is not algebraically maximal. For a blocker root, $\nu(Y - a) > \Lambda \ge \ell$. For $e'$ we have $\nu(Y - e') > \ell$ by Lemma 9.126.15. If $\omega_0$ is a center of the ball criterion with $\nu(\omega_0 - Y) \ge \ell$, then $h(K_0(\omega_0))$ is not algebraically maximal, which is against the hypothesis of Proposition 9.126.21. $\square$

For a blocker root this is Remark 9.126.20, part 2, read for the henselizations.

**Proposition 9.129.19 (coordinates near $\xi$).**

1. For $q \in C$ and a Moebius transformation $h$ over $K_0$, put $u_{q,h} = \varphi(Y + q) + h(z)$. Then $F^\sharp = K_0(u_{q,h}, Y + q)$, and
$$u_{q,h} - \xi = \varphi(a + q) + h(z).$$
2. Let $h(K_0(\xi))$ be algebraically maximal, and let $D_\xi = \operatorname{dist}(\xi, K_0)$ be finite. Then $\nu(\varphi(a + q) + h(z)) < D_\xi$ for every $q \in C$ and every Moebius transformation $h$ over $K_0$.

If $d = 1$, then $F^\sharp = K_0(\xi, Y)$, and $h(K_0(\xi))$ is not algebraically maximal (Remark 9.126.14). So part 2 concerns blocker roots with $d \ge 2$.

Status: a result of this project from the q9826h research notes, checked by the referee report on them, which recomputed the identity of part 1. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The field $K_0(u_{q,h}, Y + q)$ contains $\varphi(Y + q)$, so it contains $h(z) = u_{q,h} + \varphi(Y + q)$. Since $h$ is a Moebius transformation, it contains $z$, hence $q \in C$, hence $Y$. So it equals $F^\sharp$. Since $\varphi$ is additive and $\varphi(a) = g(z)$,
$$u_{q,h} - \xi = \varphi(Y) + \varphi(q) + h(z) + t_1 + g(z) = \varphi(q) + \varphi(a) + h(z) = \varphi(a + q) + h(z).$$

(2) The element $\xi = t_1 + g(z)$ lies in $F^\sharp$. It is transcendental over $K_0$: the field $K_0(z, \xi)$ contains $t_1$, so $F^\sharp$ is algebraic over it, and it has transcendence degree $2$. By Theorem 9.37.2, part 1, read through the valued isomorphism of Theorem 9.37.7, part 1, $\xi$ has transcendental type over $K_0$, as in the proof of Corollary 9.126.22. The element $u_{q,h}$ lies in $N_2$, and $N_2 = h(K_0(u_{q,h}, Y + q))$ by part 1. If $\nu(u_{q,h} - \xi) \ge D_\xi$, then Proposition 9.126.21, part 2, with $\omega_0 = \xi$ and $\omega = u_{q,h}$, says that no such $Y + q$ exists. So $\nu(u_{q,h} - \xi) < D_\xi$, and part 1 gives the claim. $\square$

So for $d = 1$, case (i) produces the coordinate $\xi$, whose henselization is not algebraically maximal, and Corollary 9.129.15 adds $\Lambda < \nu(w) \le 0$ and $d' \le 0$. For $d \ge 2$, the elements $a$, $e'$ and $Y$ give no algebraically maximal center. If $h(K_0(\xi))$ is algebraically maximal with a finite distance, the ball criterion gives the explicit inequalities of Proposition 9.129.19, part 2. Whether some other algebraically maximal center lies near a coordinate is open.

### What stays open

1. Question 9.8.26 itself: does some field with $\tau = 2$ lie in cell 4? Leaf R-CP1 and $\mathrm{Res}(p, 4)$ are not proved.
2. The existence of a base of kind (O-b) with $\tau = 2$ (open item 3 of Section 9.121). Proposition 9.129.10 does not cover the data of Theorem 9.53.18, the base of Theorem 9.61.13 and Example 9.121.31, or data over (S1) bases where (H2-bc) fails. Section 9.132 treats the first two: Corollaries 9.132.3 and 9.132.5 give a coordinate whose first level is that of the tail, and Proposition 9.132.12 gives the data of a candidate base where the center and the tail both have one class.
3. The one-class field $E$ outside Theorem 9.129.3. Is $E$ algebraically maximal when the $f_n$ lie, from some point on, in one class modulo $p\Gamma + \mathbb{Z}g$? There $E'$ is again a one-class field over $\Gamma'$, so it is not algebraically maximal (Proposition 9.33.30), and Lemma 9.129.1 gives nothing. We call this the second-level one-class tower. The converse question is whether $E$ fails to be algebraically maximal whenever (H2-bc) fails. Also open: $E$ in the settings (S2) and (S3), and open item 1 of Section 9.53. Section 9.132 handles the tower by the $p$-adic depth (Theorem 9.132.7 and Corollary 9.132.8): when the $\delta_n$ lie in one class modulo $p^2\Gamma$, $E$ is not algebraically maximal, and the next field $E_2$ can be algebraically maximal (Example 9.132.9, case (c)). Case (b) of Example 9.132.9 stays open.
4. Case (i) of Theorem 9.126.19. No contradiction is known, and no configuration that realizes it. An algebraically maximal ball center other than $a$, $e'$ and $Y$ is neither found nor excluded. For $d \ge 2$: can $h(K_0(\xi))$ be algebraically maximal, and is the bound of Proposition 9.129.19, part 2, consistent with (O2)?
5. Can $(z, t_1)$ be good on some (O2) datum? The known necessary conditions are $\ell \le \Lambda \le 0$ and $D_1 > 2\Lambda$ (Corollary 9.126.6), $\nu(t_1 + Q_0) \le 0$ (Corollary 9.129.13), $\Lambda < \nu(w) \le 0$ at every Moebius blocker root (Corollary 9.129.15), blocker roots of degree at least $2$ in $N_2$ that are defect centers when $\Lambda = 0$ (Corollary 9.129.16), and $Y \notin h(K_0(t_1, z))$ (Proposition 9.129.17). Open: can $\Lambda = 0$ occur, and is there always a Moebius blocker root? Without the goodness hypothesis it is also open whether $Y \in h(K_0(t_1, z))$ (open item 2 of Section 9.121). A positive answer there would show that $(z, t_1)$ is not good.
6. Open items 1, 5, 6 and 7 of Section 9.121: the one-step reduction, the step $ct_2t_1^3$, steps of kind (O-a) that are not rational over $K_0(w)$, and the immediate model step $ct_2t_1^2$ with $\operatorname{osc}_{\Lambda_0} \le 0$.
7. The explicit family member of Sections 9.106 and 9.115. If it lies in (O2), Theorem 9.129.8 gives one more test that its coordinates must pass.
8. An outside reading of Theorem 9.33.36 and Corollary 9.41.5, part 3. Theorem 9.129.3 and everything after it rests on them.

### Exercises

1. For E2, compute $\beta^n = a_n - b_n\sqrt2$ for $n = 1, 2, 3, 4$, and check that the classes of $\delta_n/2$ modulo $2\Gamma'$ in the basis $(\frac12, \sqrt2)$ are $(1, 1)$, $(1, 0)$, $(1, 1)$, $(1, 0)$. *Hint:* $\beta^2 = 17 - 12\sqrt2$ and $\beta^3 = 99 - 70\sqrt2$.
2. For E8, show that no sum of one or two elements of $\{(1, 0), (1, 1), (1, 2)\}$, with repetition, is $0$ in $(\mathbb{Z}/3)^2$. *Hint:* look at the first coordinate.
3. In Lemma 9.129.1, show that $[N_1N' : N_1] \le [N' : N]$ for finite extensions inside one algebraic closure. *Hint:* the minimal polynomial over $N_1$ of an element of $N'$ divides its minimal polynomial over $N$; use a tower of simple extensions.
4. Show that the Frobenius map of $\mathbb{M}$ sends $h(K'_0(Y^{1/p}))$ onto $h(K'''_0(Y))$ with $K'''_0 = k(u^\gamma : \gamma \in p\Gamma + \mathbb{Z}g)$. *Hint:* the Frobenius map is a field automorphism of $\mathbb{M}$ that multiplies the valuation by $p$, so it maps henselizations to henselizations.
5. For the variant of Theorem 9.34.8 with $p = 3$, compute $f_1 = (1 - \lambda^8)/3$ in the basis $(1, \sqrt2)$, and check that $0 < f_1 < \frac13 < 2 - \sqrt2$. *Hint:* $\lambda^8 = 577 - 408\sqrt2$, so $f_1 = -192 + 136\sqrt2$.
6. Let $D = \frac12$ and $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$ in Theorem 9.129.8. Show that $\Gamma'' = \mathbb{Z}\frac12 + \mathbb{Z}\sqrt2$, and that the series $Z$ of Theorem 9.34.8 passes the test. *Hint:* this is the computation of Corollary 9.129.5, part 1.
7. In Corollary 9.129.13, show directly that $K_0(z, a') = K_0(a' + r)$ when $h$ is a Moebius transformation. *Hint:* $z = h^{-1}(\varphi(a' + r))$.
8. In Theorem 9.129.12, part 1, explain why exactly one root of $X^2 + X + \xi'$ has positive value. *Hint:* the two roots differ by $1$.

### What this section does not prove

1. It does not answer Question 9.8.26, and it does not prove leaf R-CP1 or $\mathrm{Res}(p, 4)$.
2. It does not decide whether $E$ is algebraically maximal when (H2-bc) fails, or in the settings (S2) and (S3). It does not settle open item 1 of Section 9.53.
3. It does not find a base of kind (O-b), and it does not show that none exists.
4. It does not decide whether $(z, t_1)$ can be good on an (O2) datum, whether $\Lambda = 0$ can occur, or whether Moebius blocker roots occur.
5. It does not derive a contradiction from case (i) of Theorem 9.126.19, and it does not exclude an algebraically maximal ball center other than $a$, $e'$ and $Y$.
6. It does not give an outside reading of Theorem 9.33.36 or Corollary 9.41.5, part 3.
7. It does not formalize any statement in Lean.

### The next step

The next test on the one-class side is the second-level one-class tower. There the base change gives a one-class field $E'$ over $\Gamma'$, and one may try the base change a second time, with the class series of $Y^{1/p}$ over $\Gamma'$ in place of $Z$. Whether a descent then works is not known. On the side of (O-b), the next test is Theorem 9.129.8 for the coordinates of the data of Theorem 9.53.18 and of the base of Theorem 9.61.13. On the side of the good pair $(z, t_1)$, the next point is whether $\Lambda = 0$ can occur, since Corollary 9.129.16 then gives a defect center of $h(K_0(z))$ inside $N_2$ of degree at least $2$.

### Status

- Lemma 9.129.1, Theorem 9.129.3, Corollaries 9.129.5 and 9.129.6, Theorem 9.129.8, Proposition 9.129.10, Corollary 9.129.11, Theorem 9.129.12, Corollaries 9.129.13 to 9.129.16, and Propositions 9.129.17 to 9.129.19 are results of this project. They come from the q9826h research notes and the referee report on them, which found no false claim and no gap. We use only the items that the report lists as safe, with every repair applied: R1 (Corollary 9.129.6, part 2, for every $p$), R2 (the citations of Corollary 9.129.6, part 4, and the embedding of the ambient field of Section 9.124), R3 (Remark 9.129.9), R4 (Theorem 9.129.8, part 1, and Corollary 9.129.11, part 2, for elements of $\mathbb{M}$), R5 (the immediacy of $N_2$ in Corollary 9.129.13), R6 (open item 5), and the cosmetic repairs. Propositions 9.129.18 and 9.129.19 are stated in the narrow form of the report.
- The ball lemma, the ball criterion, the blocker roots and the facts on a good pair $(z, t_1)$ are taken from Section 9.126, in place of the citations of the q9826g research notes.
- Relativity: Theorem 9.129.3 and everything after it rests on Theorem 9.33.36 and Corollary 9.41.5, part 3. These results have had no outside reading.
- The exact computations were done on a server of the project in plain Python, with exact arithmetic in $\mathbb{Z}[\sqrt2]$ and in $\mathbb{Q} + \mathbb{Q}\sqrt2$, and with truncated series over $\mathbb{F}_2$. The author's script has 21 checks and the referee's script has 27 checks. All pass. No proof depends on these computations.
- Question 9.8.26, leaf R-CP1 and $\mathrm{Res}(p, 4)$ are not proved. They stay open.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

Sections 9.121 and 9.126 left the $z$ side of Theorem 9.34.8 open because the exponents of $Z$ accumulate at a point outside the value group, where the class analysis of Section 9.33 does not reach. A base change that adjoins that point to the value group turns $Z$ into a series of the kind Section 9.33 handles, and the descent lemma brings the answer back. The descent works because the step is purely ramified: the ramification index equals the degree, so no defect can hide in it. The same idea gives a test for the coordinates of a field of (O2) whose distance is a rational combination of the values of $x$.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, through Lemma 9.121.2; the Hahn fields $H$ and $\mathbb{M}$, through the Setting.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1 (the henselization $K_0^h$ is algebraically maximal), through fact (D) of Section 9.37, in Corollary 9.129.13.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: the fundamental inequality, in Lemma 9.129.1, Remark 9.129.2 and Theorems 9.129.3 and 9.129.8; Hensel's lemma for a simple root of the residue polynomial, in Corollary 9.129.6, Theorem 9.129.12 and Corollary 9.129.13.

Cross-references: Section 3.45 (fact (a)), Section 3.57 (Lemma 3.57.1), Section 3.58 (Lemma 3.58.4), Section 9.1 (Lemma 9.1.2), Section 9.2 (Lemma 9.2.2), Section 9.6 (Lemma 9.6.1), Section 9.8 (Question 9.8.26), Section 9.20 (Proposition 9.20.6), Section 9.23 (Theorem 9.23.1), Section 9.24 (Lemma 9.24.15, Definition 9.24.17), Section 9.33 (Lemmas 9.33.5 and 9.33.20, Proposition 9.33.30, Theorem 9.33.36, Example 9.33.38), Section 9.34 (Theorem 9.34.8, Question 9.34.13), Section 9.37 (fact (D), Theorems 9.37.2 and 9.37.7), Section 9.41 (Corollary 9.41.5), Section 9.44 (Lemma 9.44.1), Section 9.53 (fact (F), Example 9.53.9, Example 9.53.12, Remark 9.53.15, Theorem 9.53.18, Proposition 9.53.22), Section 9.60 (Corollary 9.60.7), Section 9.61 (Setting, Lemma 9.61.1, Corollaries 9.61.12 and 9.61.15, Theorem 9.61.13), Section 9.63 (Corollary 9.63.10), Section 9.106, Section 9.115, Section 9.121 (Definition 9.121.1, Lemma 9.121.2, Proposition 9.121.6, Theorem 9.121.25, Proposition 9.121.27, Corollary 9.121.29, Proposition 9.121.30, Examples 9.121.31 and 9.121.34, Remarks 9.121.32 and 9.121.35), Section 9.124 (Setting, Definition 9.124.1, Corollary 9.124.9, Theorem 9.124.28), Section 9.126 (Lemma 9.126.1, Definition 9.126.3, Lemma 9.126.4, Corollary 9.126.6, Remark 9.126.14, Lemma 9.126.15, Lemma 9.126.18, Theorem 9.126.19, Remark 9.126.20, Proposition 9.126.21, Corollary 9.126.22, Proposition 9.126.28, Lemma 9.126.29, Remark 9.126.30).
