---
title: "The Kummer tower"
nodes: [SG0000001E, SG0000001H]
sources: [KK09, KK05, Tem13, KN13, Cut15, Mat, Eis95]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The Kummer tower

Section 14.16 reduced Iso($F_n/F$) for the test valuation of Example 14.9.20 to the controlled monomialization DM($F_n$). This section asks two questions about that route. First, is DM($F_n$) smaller than the problem it is meant to solve? Second, what can we prove about statement 1 of Remark 14.14.16 for the test valuations, that is, about the property M along the Kummer tower $E_n$? The results are these.

1. The route of Section 14.16 is circular for the test valuation of Example 14.9.20. In rational rank one, DM($K$) gives M($K$) when $K$ has a state (Proposition 14.17.2). So DM($F_n$) gives M($F_n$), and with Section 14.16 it gives local uniformization on $F$ by itself (Corollary 14.17.3). DM($F_n$) is at least as strong as the local uniformization of this test valuation, and it contains statement 1.
2. M goes up along the Kummer tower if we may raise the level (Theorem 14.17.10). For a state of $F_n$ and a finite set of data whose polynomials in $y$ over $E_n$ have degree at most $D$, there is a state of $F_N$ that resolves the data, with $N = n + m$ and $\ell^m > D$. The shift $m$ depends on $D$ only, and not on $n$. This is the control uniform in $n$ that we can prove. It holds for both test valuations.
3. So each test valuation has local uniformization after a tame Kummer extension $F_N = F(u^{\ell^{-N}})$ inside the henselization, with $N$ depending on the finite set (Corollary 14.17.11).
4. A fixed level fails for the proof of Theorem 3.58.7 (Example 14.17.12). The element $y - s_n$ of $F_n$ has a value outside $\Gamma_{E_n}$, so no state of the form used in that proof makes it a monomial.
5. With Theorem 14.17.10, M($F$) is equivalent to a descent of states along the tower (Proposition 14.17.14). This is a reformulation. It shows that the open part is a descent inside the henselization, of the same kind as statement 2.

Statement 1 of Remark 14.14.16 stays open for the test valuations, and so do statement 2, Iso($F_n/F$) and DM($F_n$). We do not know whether M($K$) gives DM($K$) in rational rank one (Question 14.17.6). Section 14.18 studies this question and the second test valuation. The section does not prove local uniformization for either test valuation.

### The setting

We use the states, monomials and later states of Definition 3.45.2, and the rules (U), (C) and (D) after it. An *affine model* of a valued function field $(K, \nu)$ over $k$ is a finitely generated $k$-subalgebra $C \subseteq \mathcal{O}_\nu$ with fraction field $K$, as in Section 14.15. Its *local ring at the center* is $C_{\mathfrak{n}}$ with $\mathfrak{n} = \mathfrak{m}_\nu \cap C$. We use the rule of Section 14.16: if two subrings of $\mathcal{O}_\nu$ each lie in the local ring of the other at the center, then their local rings at the center are equal. In particular, if $C \subseteq C' \subseteq C_{\mathfrak{n}}$, then $C'$ has the local ring $C_{\mathfrak{n}}$ at the center. The local ring of an affine model at the center is essentially of finite type over $k$, has fraction field $K$, and is dominated by $\nu$. So if it is regular, it gives a state with any part of a regular system of parameters as $D$.

For the test valuations we fix this notation. In both cases $k$ is algebraically closed of characteristic $p > 0$, and the primes $\ell_j$ are distinct and different from $p$.

- For Example 14.9.20: $\ell = \ell_3$, $y = y_{\ell_3}$, $E_0 = k(u, y_1, y_2)$, $\Delta_0 = \mathbb{Z}[1/(\ell_1\ell_2)]$ and $G = \mathbb{Q}$.
- For Example 14.9.22: $\ell = \ell_2$, $y = y_{\ell_2}$, $E_0 = k(u, v, y_1)$, $\Delta_0 = \mathbb{Z}[1/\ell_1] + \mathbb{Z}\sqrt 2$ and $G = \mathbb{Q} + \mathbb{Q}\sqrt 2$.

For $n \ge 0$ put $w_n = u^{\ell^{-n}}$, $E_n = E_0(w_n)$, $F_n = E_n(y)$, $\Delta_n = \Delta_0 + \ell^{-n}\mathbb{Z}$,
$$s_n = \sum_{i=1}^n u^{1 - \ell^{-i}} \quad\text{and}\quad d_n = 1 - \ell^{-(n+1)}.$$
Then $F = F_0 = E_0(y)$ and $F_n = F(w_n)$. By Theorem 14.14.13, part 1, and its proof, $E_n \subseteq H_{\Delta_n}$, $\Gamma_{E_n} = \Delta_n$, $E_n$ is a function field of transcendence degree 3, M($E_n$) holds (Theorem 3.48.7), $F_n \subseteq h(F)$, and $y$ is transcendental over each $E_n$. So $F_n/F$ is immediate by fact (a) of Section 3.45, and $\Gamma_{F_n} = \Gamma$. The truncation $s_n$ is a polynomial in $w_n$, because $1 - \ell^{-i} \in \ell^{-n}\mathbb{Z}$ for $i \le n$. So $s_n \in E_n$, and $\nu(y - s_n) = d_n$. The element $u^{1 - \ell^{-n}} = w_n^{\ell^n - 1}$ lies in $E_n$ too.

### Controlled monomialization contains the property M

**Lemma 14.17.1 (a toric chart in rational rank one).** Let $(K, \nu)$ be a valued function field over $k$, and let $C$ be an affine model of $\nu$ whose local ring $T$ at the center is regular of dimension $d$, with a regular system of parameters $z_1, \dots, z_d$. Let $1 \le r \le d$, and assume that $\nu(z_1), \dots, \nu(z_r)$ generate a cyclic subgroup of $\nu(K^\times)$. Then there are $E \in K$ with $\nu(E) > 0$ and $W_1, \dots, W_{r-1} \in K$ with $\nu(W_j) = 0$ with these properties. Put $C_1 = C[E, W_1^{\pm 1}, \dots, W_{r-1}^{\pm 1}]$, and let $T_1$ be its local ring at the center.

1. $C_1$ is an affine model of $\nu$, and $T \subseteq T_1$.
2. $T_1$ is regular, and $E$ is part of a regular system of parameters of $T_1$.
3. For each $i \le r$ there is an integer $c_i \ge 1$ with $z_i \in E^{c_i}T_1^\times$.

Status: proved here, given the proof of Theorem 14.16.4, [Eis95, Chapter 13, Theorem A] and [Mat, Theorem 14.2].

Lean: not in Lean.

*Proof.* We follow Steps 1 and 3 of the proof of Theorem 14.16.4, with $K$ and $\nu$ in place of $F'$ and $\nu'$. There is no denominator $h$ here. Step 1 of that proof uses $h$ only to show that the Laurent monomials $z^\alpha$ lie in $T[1/h]$. Here we only need $z^\alpha \in K$. So Step 1 gives $\delta > 0$, integers $c_i \ge 1$ with $\nu(z_i) = c_i\delta$, $E = z^e$ with $\nu(E) = \delta$, $W_j = z^{\lambda_j}$ with $\nu(W_j) = 0$, and integers $m_{ij}$ with $z_i = E^{c_i}\prod_jW_j^{m_{ij}}$ for $i \le r$.

(1) The elements $E$, $W_j$ and $W_j^{-1}$ have values $\ge 0$, so they lie in $\mathcal{O}_\nu$. So $C_1$ is a finitely generated $k$-subalgebra of $\mathcal{O}_\nu$, and its fraction field is $K$, because it contains $C$. An element of $C$ of value $0$ lies outside the center of $C_1$, so it is a unit of $T_1$. So $T = C_{\mathfrak{m}_\nu \cap C} \subseteq T_1$.

(3) The $W_j$ have value $0$, so they are units of $T_1$. So $z_i \in E^{c_i}T_1^\times$ for $i \le r$.

(2) Let $R = T[E, W_1^{\pm 1}, \dots, W_{r-1}^{\pm 1}]$. Then $C_1 \subseteq R$, and $R$ lies in the local ring of $C_1$ at the center, because $T$ does by part 1. So $T_1$ is the local ring of $R$ at the center. Step 3 of the proof of Theorem 14.16.4 now applies word for word. It uses only part 3, the regularity of $T$, and the fact that $T$ and $T_1$ are local rings of affine domains over $k$ with fraction field $K$. It shows that $T_1$ is regular and that $E$ is part of a regular system of parameters of $T_1$. $\square$

**Proposition 14.17.2 (DM gives M in rational rank one).** Let $(K, \nu)$ be a valued function field over $k$ whose value group has rational rank one. If $K$ has a state and DM($K$) holds, then M($K$) holds.

Status: proved here, given Lemma 14.17.1 and [Mat, Theorem 20.3].

Lean: not in Lean.

*Proof.* Let $(A_0, D_0)$ be a state of $K$ with $D_0 = \{x_1, \dots, x_s\}$, and let $\Sigma \subseteq K^\times$ be finite. Write $A_0 = B_{\mathfrak{q}}$ with $B$ a finitely generated $k$-algebra. Then $B \subseteq A_0 \subseteq \mathcal{O}_\nu$. The fraction field of $A_0$ is $K$, so each $\sigma \in \Sigma$ is $a_\sigma/b_\sigma$ with nonzero $a_\sigma, b_\sigma \in A_0$. Put $B' = B[x_1, \dots, x_s, a_\sigma, b_\sigma : \sigma \in \Sigma]$. Then $B \subseteq B' \subseteq A_0$. So $B'$ is an affine model of $\nu$, and its local ring at the center is $A_0$, which is regular. Put
$$f = x_1 \cdots x_s \prod_{\sigma \in \Sigma}a_\sigma b_\sigma \in B'.$$
Then $f \ne 0$. DM($K$) for $B'$ and $f$ gives an affine model $C_1 \supseteq B'$ whose local ring $T_1$ at the center is regular, with a regular system of parameters $z_1, \dots, z_d$, such that $f$ is a unit times a monomial in the $z_i$. We do not use the denominator of DM. The elements of $B'$ of value $0$ are units of $T_1$, so $A_0 \subseteq T_1$. The ring $T_1$ is a unique factorization domain [Mat, Theorem 20.3], and each $z_i$ is a prime element of it. Each factor $\varphi$ of the product $f$ divides $f$ in $T_1$, so $\varphi$ is a unit of $T_1$ times a monomial in the $z_i$ with exponents $\ge 0$. Renumber the $z_i$ so that $z_1, \dots, z_r$ are those that divide $f$.

Case $r = 0$. Then $f$ is a unit of $T_1$, and so is each factor. Each $x_i$ lies in the maximal ideal of $A_0$, so $\nu(x_i) > 0$, and $x_i$ is not a unit of $T_1$. So $s = 0$. The pair $(T_1, \emptyset)$ is a state of $K$, later than $(A_0, \emptyset)$. Each $\sigma = a_\sigma/b_\sigma$ is a unit of $T_1$, so it is a monomial, and two units divide each other.

Case $r \ge 1$. The values $\nu(z_1), \dots, \nu(z_r)$ generate a finitely generated subgroup of the value group. It is torsion free of rational rank at most one, so it is cyclic. Lemma 14.17.1 for $C_1$ and $z_1, \dots, z_r$ gives $C_2 = C_1[E, W_j^{\pm 1}]$ with a regular local ring $T_2 \supseteq T_1$ at the center, in which $E$ is part of a regular system of parameters and $z_i \in E^{c_i}T_2^\times$ for $i \le r$. By rule (D), $T_1^\times \subseteq T_2^\times$. So each factor $\varphi = v\prod_{i \le r}z_i^{a_i}$ of $f$, with $v \in T_1^\times$, lies in $E^{\sum_ia_ic_i}T_2^\times$. So $(T_2, \{E\})$ is a state of $K$ with $A_0 \subseteq T_2$. Each $x_i$ is a monomial of it, so it is later than $(A_0, D_0)$. Each $\sigma = a_\sigma/b_\sigma$ is a unit of $T_2$ times a power of $E$ with an exponent in $\mathbb{Z}$. So $\sigma$ is a monomial. For $\sigma, \tau \in \Sigma$, the quotient $\sigma/\tau$ is a unit times $E^j$ with $j \in \mathbb{Z}$. So $\tau \mid \sigma$ if $j \ge 0$, and $\sigma \mid \tau$ if $j < 0$. So $\Sigma$ is totally ordered by divisibility in $T_2$.

$K$ has a state by hypothesis. So M($K$) holds. $\square$

The proof uses only part of DM: one function becomes a unit times a monomial in a regular model over a given one. The denominator plays no role. So in rational rank one, this weak form of DM already gives M. Proposition 14.18.2 removes the hypothesis on the rational rank: for each field with a state, M is equivalent to this weak form of DM.

**Corollary 14.17.3 (DM on the Kummer tower contains the goal).** Let $(F, \nu)$ be the pair of Example 14.9.20, and let $F_n$ be as in the setting.

1. $F$ and each $F_n$ have a state.
2. DM($F_n$) implies M($F_n$). So DM($F_n$) implies local uniformization of $\nu$ on $F_n$.
3. DM($F_n$) for one $n$ implies local uniformization of $\nu$ on $F$. So in Corollary 14.16.10, part 2, the hypothesis "statement 1" can be dropped.
4. DM($F$) implies M($F$), and so local uniformization on $F$.

Status: proved here, given Proposition 14.17.2, Theorem 14.14.13, Lemma 3.45.6, Corollary 14.16.10 and Corollary 14.15.9.

Lean: not in Lean.

*Proof.* (1) Since $u = w_n^{\ell^n}$, we have $F_n = k(w_n, y_1, y_2, y_3)$. This field has transcendence degree 4 over $k$, so $w_n, y_1, y_2, y_3$ are algebraically independent, and $P = k[w_n, y_1, y_2, y_3]$ is a polynomial ring. The generators have the values $\ell^{-n}$ and $1 - \ell_j^{-1}$, which are positive. So $P \subseteq \mathcal{O}_\nu$, and the center $\mathfrak{m}_\nu \cap P$ contains the maximal ideal $\mathfrak{M} = (w_n, y_1, y_2, y_3)$, so it equals $\mathfrak{M}$. The ring $P_{\mathfrak{M}}$ is regular of dimension 4, and $(P_{\mathfrak{M}}, \emptyset)$ is a state of $F_n$. The case $n = 0$ is $F$.

(2) The group $\Gamma_{F_n} = \Gamma = \mathbb{Z}[1/(\ell_1\ell_2\ell_3)]$ lies in $\mathbb{Q}$, so it has rational rank one. Proposition 14.17.2 and part 1 give M($F_n$), and Lemma 3.45.6 gives local uniformization on $F_n$.

(3) By Corollary 14.16.10, part 1, DM($F_n$) gives Iso($F_n/F$). By part 2, $\nu$ has local uniformization on $F_n$. Corollary 14.15.9 gives local uniformization on $F$.

(4) This is part 2 for $n = 0$. $\square$

**Remark 14.17.4 (the verdict on the route of Section 14.16).** The question was whether DM($F_n$) for the test valuation of Example 14.9.20 is strictly weaker than the case of K3 at this pair, which is the local uniformization of $\nu$ on $F$. It is not. By Corollary 14.17.3, part 3, DM($F_n$) alone implies that local uniformization. It also contains M($F_n$), which is statement 1 for this pair. So Corollary 14.16.10, part 2, asks for statement 1 and for a statement that already contains it. We do not know whether the local uniformization on $F$ implies DM($F_n$). So DM($F_n$) is at least as strong as the goal, and we do not know whether it is equivalent to it. The route of Section 14.16 is circular for this pair: it reduces the problem to a statement that is at least as hard.

The other tools of the handbook do not give DM($F_n$) or M($F_n$).

1. Theorem 5.1.1 treats a function field of transcendence degree $m + 1$ with rational rank $m$. Here the rational rank is 1 and the transcendence degree is 4, so $s = 3$, and the theorem does not apply to $F$, $F_n$ or any $E_n(t)$.
2. Theorem 3.48.7 gives M($E_n$), and Theorem 3.58.7 would carry M from $E_n$ to $F_n = E_n(y)$ if $y$ were a limit of a pCs in $E_n$ of transcendental type. By Lemma 14.17.8 below, $\nu(y - E_n)$ has the largest element $d_n$. By Lemma 3.58.4, part 1, this excludes such a pCs. So Theorem 3.58.7 does not apply at any finite level.
3. If $F$ is in $\mathcal{D}_3$, then each $F_n$ is in $\mathcal{D}_3$ (Proposition 14.9.7, part 3), and then M($F_n$) holds (Lemma 14.9.4). Whether $F$ or $F_n$ is in $\mathcal{D}_3$ is open (Section 14.14).
4. DM($F_n$) cannot come from M($E_n$) and the one step from $E_n$ to $F_n$ without M($F_n$), because each proof of DM($F_n$) is also a proof of M($F_n$), by Corollary 14.17.3, part 2. What M($E_n$) and the step do give is Theorem 14.17.10: M up to a change of level.

Status: a remark. Its claims are proved in Corollary 14.17.3 and Lemma 14.17.8, or cited with their numbers.

Lean: not in Lean.

**Remark 14.17.5 (the literature).** We read these statements on arXiv, and none of them gives DM($F_n$), M($F_n$) or statement 1 for the test valuations.

1. Knaf and Kuhlmann [KK09, Theorem 1.2] give, for a place $P$ of $F$ and a finite set $Z$, a finite purely inseparable extension of the base field and a finite separable extension $F'$ on which $(P|F', Z)$ is smoothly uniformizable. The extension depends on $Z$. By [KK09, Corollary 1.3], in characteristic $p$ one can take $vF'/vF$ a finite $p$-group and the residue extension purely inseparable. In characteristic $0$ one can take $F'$ inside the henselization. Corollary 14.17.11 is the form of this last clause for the two test valuations in characteristic $p$, with the explicit extension $F(u^{\ell^{-N}})$. [KK09, Theorem 1.5] asks that $F$ lie in the completion of an Abhyankar subfunction field $F_0$ with $vF_0/vK$ torsion free. The completion is immediate over $F_0$, and the value group of an Abhyankar place is finitely generated. The group $\Gamma$ is not finitely generated, so Theorem 1.5 does not apply.
2. [KK05, Theorem 1.1] gives local uniformization for Abhyankar places, with the elements of $Z$ monomials in a regular system of parameters. The test valuations have rational rank plus residue transcendence degree at most $2 < 4$, so they are not Abhyankar.
3. Temkin [Tem13, Theorem 1.3.2] gives local uniformization after a finite purely inseparable extension. Our extensions $F_N/F$ are separable, of degree a power of $\ell \ne p$.
4. Kuhlmann and Novacoski [KN13, Theorem 1.2 and Proposition 4.1] give henselian generators and the ascent of regularity in finite extensions inside the henselization. These are ascent results. We need a descent.
5. Cutkosky [Cut15, Theorem 1.4] shows that local monomialization of finite separable extensions fails in characteristic $p$ in dimension at least 2, in examples with defect. Section 1 of that paper reports local monomialization in characteristic $0$ [Cut99, Theorem 1.1] and results in dimension 2 in characteristic $p$. These concern a map between two models. DM is the monomialization of one function in one field.

Status: a remark on the literature. It adds no claim.

Lean: not in Lean.

**Question 14.17.6 (does M give DM?).** Let $(K, \nu)$ be a valued function field over $k$ whose value group has rational rank one. Does M($K$) imply DM($K$)?

Status: open. Section 14.19 answers it positively when $\operatorname{trdeg}_kK \le 3$ (Corollary 14.19.12), given [CJS20, Corollary 0.4].

Lean: not in Lean.

By Proposition 14.17.2, a positive answer would make DM and M equivalent in rational rank one, for fields with a state. Then statement 1 of Remark 14.14.16 for Example 14.9.20 would give DM($F_n$), and Corollary 14.16.10 would give local uniformization of that test valuation without statement 2. Remark 14.16.13 explains why the property M does not give a monomial denominator directly. Section 14.18 does not decide the question. It reduces it to one monomial element of a relative denominator ideal (Proposition 14.18.11), states the form for valuations of rank one (Question 14.18.12), and names the obstruction (Remark 14.18.13). Section 14.19 makes the obstruction exact: DM asks that the exceptional prime divisors of the new local ring be coordinate hyperplanes (Corollary 14.19.4). It answers the question in transcendence degree at most 3 (Corollary 14.19.12), and it states the rest as Question 14.19.14, an equivalent form.

### The Kummer tower

**Lemma 14.17.7 (the twist bound at level $n$).** Let $n \ge 0$, and let $b \in \Omega$ be algebraic over $E_n$ of degree $D$. Let $m \ge 1$ with $\ell^m > D$. Then
$$\bar\nu(b - y) \le 1 - \ell^{-(n+m)}.$$

Status: proved here, given Lemmas 14.14.9 and 14.14.10.

Lean: the two steps of the proof are in tamnd/singularity-lean, but the lemma for $b \in \Omega$ is not. `Singularity.T0HenselDescent.le_valuation_sub_of_algEquiv` is the counting step: if $D + 1$ automorphisms of a field $\Omega$ over $E$ keep a valuation $v$ and $\gamma \le v(\sigma_j y - \sigma_{j'} y)$ for $j \ne j'$, then $\gamma \le v(b - y)$ for each $b$ of degree at most $D$ over $E$. The valuation is multiplicative in Lean, so the inequalities are in the other direction. `Singularity.T0HenselDescent.orderTop_twist_pow_sub_le` is the coefficient step for the twists `Singularity.T0TestValuations.HahnTwist.twist` of the Hahn field: if $\chi(g)$ is a primitive $N$-th root of unity, $j \ne j'$ are less than $N$ and $y$ has a nonzero coefficient at $g$, then the difference of the twists of $y$ by $\chi^j$ and $\chi^{j'}$ has order at most $g$. The extension of the twists to $\Omega$ (Lemma 14.14.9) and the character of Lemma 14.14.10 are not in Lean.

*Proof.* Let $\chi_1 \colon G \to k^\times$ be the character of Lemma 14.14.10 for $G$, $G_1 = \Delta_0$ and $M = \ell_1\ell_2$ (part 1) or $M = \ell_1$ (part 2). Put $\chi = \chi_1^{\ell^n}$. Then $\chi$ is trivial on $\Delta_0$, and $\chi(\ell^{-n}) = \chi_1(\ell^{-n})^{\ell^n} = 1$, because $\chi_1(\ell^{-n})$ is an $\ell^n$-th root of unity. So $\chi$ is trivial on $\Delta_n$. Also $\zeta = \chi(\ell^{-(n+m)}) = \chi_1(\ell^{-(n+m)})^{\ell^n}$ is a primitive $\ell^m$-th root of unity. For $j = 0, 1, \dots, D$ let $\sigma_j$ be an extension of $\sigma_{\chi^j}$ to $\Omega$ as in Lemma 14.14.9. It fixes $H_{\Delta_n} \supseteq E_n$, and it keeps $\bar\nu$. Since $\chi(1) = 1$,
$$\sigma_j(y) - \sigma_{j'}(y) = \sum_{i \ge 1}\big(\chi(\ell^{-i})^{-j} - \chi(\ell^{-i})^{-j'}\big)u^{1 - \ell^{-i}}.$$
For $0 \le j < j' \le D$ the coefficient of index $i = n + m$ is $\zeta^{-j} - \zeta^{-j'} \ne 0$, because $0 < j' - j < \ell^m$. So $\nu(\sigma_j(y) - \sigma_{j'}(y)) \le 1 - \ell^{-(n+m)}$. The $D + 1$ elements $\sigma_j(b)$ are roots of the minimal polynomial of $b$ over $E_n$, so $\sigma_j(b) = \sigma_{j'}(b)$ for some $j < j'$. If $\bar\nu(b - y) > 1 - \ell^{-(n+m)}$, then $\bar\nu(\sigma_j(b) - \sigma_j(y))$ and $\bar\nu(\sigma_{j'}(b) - \sigma_{j'}(y))$ are both larger than $1 - \ell^{-(n+m)}$, and so is $\nu(\sigma_j(y) - \sigma_{j'}(y))$. This is false. $\square$

For $n = 0$ this is Proposition 14.14.11. The bound is reached, by Example 14.14.23 at the level $n$: the truncation $s_{n+m-1}$ lies in $E_{n+m-1}$, its degree over $E_n$ is at most $\ell^{m-1}$, and $\nu(y - s_{n+m-1}) = 1 - \ell^{-(n+m)}$.

**Lemma 14.17.8 (the best approximation at level $n$).** Let $n \ge 0$.

1. The set $\nu(y - E_n)$ has the largest element $d_n$, and $\nu(y - s_n) = d_n$.
2. $d_n \notin \Delta_n = \Gamma_{E_n}$. So $F_n/E_n$ is not immediate.

Status: proved here, given Lemma 14.17.7 and Theorem 14.14.13.

Lean: part 2 for $d_n = 1 - \ell^{-(n+1)}$ is in tamnd/singularity-lean. `Singularity.T0HenselDescent.one_sub_inv_pow_ne_rat` proves $1 - \ell^{-(n+1)} \ne a/M^k + b/\ell^n$ in $\mathbb{Q}$ for all integers $a, b$ when the prime $\ell$ does not divide $M$. With $M = \ell_1 \ell_2$ this is Example 14.9.20. `Singularity.T0HenselDescent.one_sub_inv_pow_ne_real` proves $1 - \ell^{-(n+1)} \ne a/M^k + c\sqrt 2 + b/\ell^n$ in $\mathbb{R}$ for all integers $a, b, c$. With $M = \ell_1$ this is Example 14.9.22. The groups $\Delta_n$ are written out in this form, and Lean does not state $\Delta_n = \Gamma_{E_n}$. Part 1 is not in Lean, because the fields $E_n$ and $\Omega$ of the Kummer tower are not in Lean.

*Proof.* (1) We have $s_n \in E_n$ and $\nu(y - s_n) = d_n$. Each $c \in E_n$ has degree $1 < \ell$ over $E_n$, so Lemma 14.17.7 with $m = 1$ gives $\nu(c - y) \le 1 - \ell^{-(n+1)} = d_n$.

(2) Each element of $\Delta_n$ times $\ell^n$ lies in $\Delta_0$. But $\ell^nd_n = \ell^n - \ell^{-1}$ is a rational number whose denominator is divisible by $\ell$. For Example 14.9.20, $\Delta_0 = \mathbb{Z}[1/(\ell_1\ell_2)]$ contains no such number, because $\ell = \ell_3$ is a third prime. For Example 14.9.22, a rational element of $\Delta_0 = \mathbb{Z}[1/\ell_1] + \mathbb{Z}\sqrt 2$ lies in $\mathbb{Z}[1/\ell_1]$, because $\sqrt 2$ is irrational, and $\ell = \ell_2 \ne \ell_1$. So $d_n \notin \Delta_n$. Since $d_n = \nu(y - s_n) \in \Gamma_{F_n}$, the value group grows from $E_n$ to $F_n$. $\square$

**Proposition 14.17.9 (statement 1 up to a change of level).** Let $(L, \nu)$ be a valued field that contains $k$, with $\nu$ trivial on $k$. Let $E_1 \subseteq E_2 \subseteq \cdots \subseteq L$ be subfields, each finitely generated over $k$ with M($E_n$), let $E_\infty = \bigcup_nE_n$, and let $t \in L$ be a limit of a pCs in $E_\infty$ of transcendental type. Let $n \ge 1$, let $(A_0, D_0)$ be a state of $E_n(t)$, and let $\Sigma \subseteq E_n(t)^\times$ be finite. Then there are $N \ge n$ and a state $(R, D_R)$ of $E_N(t)$ with $A_0 \subseteq R$, such that each element of $D_0$ and of $\Sigma$ is a monomial of $(R, D_R)$ and $\Sigma$ is totally ordered by divisibility in $R$.

Status: proved here, given Lemmas 3.58.4, 3.58.6 and 3.45.17 and the proof of Theorem 3.58.7.

Lean: not in Lean.

*Proof.* By Lemma 3.58.4, part 3, $t$ is transcendental over $E_\infty$, so over each $E_N$. Form the finite set $Z \subseteq E_n[X] \setminus \{0\}$ of Step 5 of the proof of Theorem 3.58.7, for $(A_0, D_0)$ and $\Sigma$, with $E_n$ in place of $E$. Lemma 3.58.6 for $E_\infty$, $t$ and $Z \subseteq E_\infty[X]$ gives indices $\rho < \sigma$, the center $c = c_\sigma$ and the scale $\mu = c_\sigma - c_\rho$, both in $E_\infty$, with parts 1 to 3 of that lemma. Take $N \ge n$ with $c, \mu \in E_N$. Then Steps 1 to 5 of the proof of Theorem 3.58.7 run over $E_N$ in place of $E$. Step 1 uses M($E_N$) for the finite set $\Sigma_E \subseteq E_N^\times$. Step 2 uses Lemma 3.45.17 for $E_N$ and $t' = (t - c)/\mu$, which is transcendental over $E_N$ with $\nu(t') > 0$ and $E_N(t') = E_N(t)$. Steps 3 to 5 use only Lemma 3.58.6 for the polynomials of $Z$, and these lie in $E_n[X] \subseteq E_N[X]$. Step 5 shows that the generators of $A_0$ lie in $R$ and that the elements of $A_0$ of value $0$ are units of $R$. So $A_0 \subseteq R$. The rest is the conclusion of Step 5. $\square$

For the test valuations the hypotheses hold by Theorem 14.14.13, part 1. The level $N$ depends on the index $\sigma$, and the proof gives no bound for it. The next theorem gives a bound that depends only on the degrees.

**Theorem 14.17.10 (M along the Kummer tower, with an explicit level).** Let $(F, \nu)$ be the pair of Example 14.9.20 or 14.9.22, with the notation of the setting. Let $n \ge 0$, let $(A_0, D_0)$ be a state of $F_n$, and let $\Sigma \subseteq F_n^\times$ be finite. Write $A_0 = B_{\mathfrak{q}}$ with $B = k[g_1, \dots, g_r] \subseteq A_0$, and write each element of $\{g_i\} \cup D_0 \cup \Sigma$ as $a(y)/b(y)$ with $a, b \in E_n[X] \setminus \{0\}$. Let $Z$ be the set of these polynomials $a$ and $b$ and of the products $ab'$ and $a'b$ for each two elements $a/b$ and $a'/b'$ of $\Sigma$. Let $D$ be the largest degree of an element of $Z$, let $m \ge 1$ be least with $\ell^m > D$, and put $N = n + m$. Then there is a state $(R, D_R)$ of $F_N$ with $A_0 \subseteq R$, such that each element of $D_0$ and of $\Sigma$ is a monomial of $(R, D_R)$ and $\Sigma$ is totally ordered by divisibility in $R$.

Status: proved here, given Lemma 14.17.7, Theorem 14.14.13, Theorem 3.48.7, Lemma 3.45.17 and the proof of Theorem 3.58.7.

Lean: not in Lean.

*Proof.* Put $c = s_N$, $\mu = u^{1 - \ell^{-N}} = w_N^{\ell^N - 1}$ and $t' = (y - c)/\mu$. Then $c, \mu \in E_N$, and
$$\nu(t') = d_N - (1 - \ell^{-N}) = \ell^{-N} - \ell^{-(N+1)} > 0.$$
The element $t'$ is transcendental over $E_N$, and $E_N(t') = E_N(y) = F_N$.

Claim: for each $g \in Z$ we have $g(c) \ne 0$, $\nu(g(c)) = \nu(g(y))$, and $\nu(g^{[i]}(c)\mu^i) \ge \nu(g(c))$ for each $i \ge 1$ with $g^{[i]} \ne 0$. Let $e = \deg g \le D$, and write $g = a_e\prod_{j=1}^e(X - b_j)$ in $\Omega[X]$. Each $b_j$ is algebraic over $E_n$ of degree at most $e < \ell^m$. By Lemma 14.17.7, $\delta_j = \bar\nu(y - b_j) \le 1 - \ell^{-N}$. Since $\nu(y - c) = d_N > 1 - \ell^{-N} \ge \delta_j$, we get $\bar\nu(c - b_j) = \delta_j$. So $c \ne b_j$, $g(c) \ne 0$, and $\nu(g(c)) = \nu(a_e) + \sum_j\delta_j = \nu(g(y))$. The Taylor coefficients at $c$ satisfy
$$\frac{g^{[i]}(c)}{g(c)} = \sum_{S}\prod_{j \in S}\frac{1}{c - b_j},$$
where $S$ runs over the subsets of $\{1, \dots, e\}$ with $i$ elements. Each term has the value $-\sum_{j \in S}\delta_j \ge -i(1 - \ell^{-N}) = -i\nu(\mu)$. So $\nu(g^{[i]}(c)\mu^i) \ge \nu(g(c))$.

Now run Steps 1 to 5 of the proof of Theorem 3.58.7 with $E_N$ in place of $E$, $y$ in place of $t$, and this $c$, $\mu$ and $t'$. In Step 1, M($E_N$) holds by Theorem 3.48.7. Step 2 is Lemma 3.45.17 for $E_N$ and $t'$. Its hypotheses hold: $t'$ is transcendental over $E_N$ and $\nu(t') > 0$. Steps 3 to 5 use Lemma 3.58.6 only through the Taylor formula $g(y) = \sum_ig^{[i]}(c)\mu^it'^i$, the claims $g(c) \ne 0$ and $\nu(g(c)) = \nu(g(y))$, and the inequality $\nu(g^{[i]}(c)\mu^i) \ge \nu(g(c))$. The remark after the proof of Theorem 3.58.7 notes that this weak inequality suffices in Step 3, and Steps 4 and 5 use only Step 3 and $\nu(g(c)) = \nu(g(y))$. The claim gives all of this for each $g \in Z$, and $Z \subseteq E_n[X] \subseteq E_N[X]$. Step 5 gives a state $(R, D_R)$ of $F_N$ that contains each $g_i$ and in which the elements of $B$ of value $0$ are units. So $A_0 \subseteq R$. Step 5 also gives the claims on $D_0$ and $\Sigma$. $\square$

The shift $m = N - n$ depends only on $D$. It does not depend on $n$, on the state $(A_0, D_0)$, or on the coefficients in $E_n$. This is a control of the states of the tower that is uniform in $n$. It falls short of statement 1, which asks for the shift $0$ at one fixed level.

**Corollary 14.17.11 (local uniformization after a Kummer extension inside the henselization).** Let $(F, \nu)$ be the pair of Example 14.9.20 or 14.9.22, and let $Z \subseteq \mathcal{O}_\nu \cap F$ be finite. Then there are $N \ge 1$ and an affine model $C \supseteq Z$ of $\nu$ on $F_N = F(u^{\ell^{-N}})$ whose local ring at the center is regular. The field $F_N$ lies in $h(F)$, and $[F_N : F]$ divides $\ell^N$.

Status: proved here, given Theorem 14.17.10 and Lemma 14.16.9.

Lean: not in Lean.

*Proof.* The ring $k[u, y_1, y_2, y_3]$ for Example 14.9.20, or $k[u, v, y_1, y_2]$ for Example 14.9.22, is a polynomial ring whose generators have positive values. As in the proof of Corollary 14.17.3, part 1, its localization at the ideal of the generators gives a state $(A_0, \emptyset)$ of $F$. Put $\Sigma = (Z \setminus \{0\}) \cup \{1\}$. Theorem 14.17.10 for $n = 0$ gives $N \ge 1$ and a state $(R, D_R)$ of $F_N$ with $\Sigma$ totally ordered by divisibility in $R$. For $z \in Z \setminus \{0\}$, the elements $z$ and $1$ are comparable and $\nu(z) \ge 0$, so $z \in R$ by rule (C). Write $R = C_0$ localized at a prime, with $C_0$ a finitely generated $k$-algebra. Then $C_0 \subseteq R \subseteq \mathcal{O}_\nu$, and $C = C_0[Z] \subseteq R$. So $C$ is an affine model of $\nu$ on $F_N$ that contains $Z$, and its local ring at the center is $R$ by the rule of the setting. By Theorem 14.14.13, part 1, $F_N \subseteq h(F)$, and by Lemma 14.16.9, $[F_N : F]$ divides $\ell^N$. $\square$

The corollary does not give local uniformization on $F$, because $N$ depends on $Z$. Each $F_N/F$ is a separable extension of degree prime to $p$ inside $h(F)$. So a descent of local uniformization along it is a case of statement 2 of Remark 14.14.16, and statement 2 is open.

**Example 14.17.12 (a fixed level fails for the proof of Theorem 3.58.7).** Let $n \ge 0$, and let $g = X - s_n \in E_n[X]$. By Lemma 14.17.8, $\nu(g(y)) = d_n \notin \Gamma_{E_n}$.

1. No $c \in E_n$ has $\nu(g(c)) = \nu(g(y))$, because $\nu(g(c)) \in \Gamma_{E_n}$. So part 3 of Lemma 3.58.6 fails for $g$ for every center in $E_n$, and the claim in the proof of Theorem 14.17.10 fails for $N = n$.
2. Let $(R_E, D_E)$ be a state of $E_n$, let $c, \mu \in E_n$ with $\nu(t') > 0$ for $t' = (y - c)/\mu$, and let $R' = R_E[t']_{(\mathfrak{m}, t')}$. This is the form of the states of the proof of Theorem 3.58.7. A monomial of $(R', D_E)$ is a unit of $R'$ times a product of powers of elements of $D_E \subseteq E_n$, so its value lies in $\Gamma_{E_n}$. So $y - s_n$ is not a monomial of $(R', D_E)$.

So the proof of Theorem 3.58.7 does not run at the level $n$, for any $n$, already for one polynomial of degree 1. The example does not decide M($F_n$). A state of $F_n$ with $t'$ in its set $D$, or a state of another form, can make $y - s_n$ a monomial. For instance, with $c = s_n$ and $\mu = 1$, the element $y - s_n = t'$ is a monomial of $(R', D_E \cup \{t'\})$. The point is that the transcendental step of Theorem 3.58.7, with the data of the step pushed into $E_n$, does not exist at a finite level: by Lemma 14.17.8 the step from $E_n$ to $F_n$ is not immediate.

Status: an example. It uses Lemma 14.17.8 and adds no claim on M($F_n$).

Lean: not in Lean.

### A descent of states

**Definition 14.17.13 (descent of states).** Let $(K, \nu)$ be a valued function field over $k$, and let $K'$ be a finite extension of $K$ inside $h(K)$. The statement SD($K'/K$) is: for each state $(A_0, D_0)$ of $K$ and each finite $\Sigma \subseteq K^\times$, if there is a state $(R, D_R)$ of $K'$ with $A_0 \subseteq R$ in which each element of $D_0$ and of $\Sigma$ is a monomial and $\Sigma$ is totally ordered by divisibility, then there is a state of $K$ later than $(A_0, D_0)$ with the same properties for $\Sigma$.

Status: a definition. SD($F_N/F_n$) is open for the test valuations for each $N > n$.

Lean: not in Lean.

SD($K'/K$) quantifies over the states of $K$. So it holds trivially when $K$ has no state. At a pair of kind (K2) or (K3), with $K'$ the field of Corollary 9.77.3, parts 1 and 2, this is the only way it can hold (Proposition 9.88.5).

**Proposition 14.17.14 (M on the tower and the descent of states).** Let $(F, \nu)$ be the pair of Example 14.9.20 or 14.9.22, and let $n \ge 0$. Then M($F_n$) holds if and only if SD($F_N/F_n$) holds for each $N > n$. In particular, M($F$) holds if and only if SD($F_N/F$) holds for each $N \ge 1$.

Status: proved here, given Theorem 14.17.10 and Corollary 14.17.3, part 1.

Lean: not in Lean.

*Proof.* The field $F_N$ is a finite extension of $F_n$ inside $h(F) = h(F_n)$, so SD($F_N/F_n$) makes sense. If M($F_n$) holds, then for each state $(A_0, D_0)$ of $F_n$ and each $\Sigma$ it gives a later state of $F_n$ with the required properties, so SD($F_N/F_n$) holds. Conversely, $F_n$ has a state, by the proof of Corollary 14.17.3, part 1, which works for both examples. Let $(A_0, D_0)$ be a state of $F_n$, and let $\Sigma \subseteq F_n^\times$ be finite. Theorem 14.17.10 gives $N > n$ and a state of $F_N$ as in the hypothesis of SD($F_N/F_n$). So SD($F_N/F_n$) gives a state of $F_n$ later than $(A_0, D_0)$ in which $\Sigma$ consists of monomials and is totally ordered. $\square$

**Remark 14.17.15 (what statement 1 now needs).** By Lemma 3.45.8, M($F_N$) for one $N$ gives M($F_n$) for each $n \ge N$, because $F_n$ is a finite extension of $F_N$ inside $h(F_N)$. So statement 1 of Remark 14.14.16 for a test valuation is the statement that M($F_N$) holds for one $N$. By Proposition 14.17.14, this is the statement that SD($F_{N'}/F_N$) holds for one $N$ and each $N' > N$. Proposition 14.17.14 is a reformulation. It does not make the problem smaller, because M($F_n$) gives SD trivially. It shows where the difficulty sits. The transcendental step is done (Theorem 14.17.10), and what is left is a descent along finite tame extensions inside the henselization. This is the same kind of statement as statement 2 of Remark 14.14.16, for states in place of local uniformization. If SD($F_N/F$) held for each $N$, then M($F$) would hold, and with Lemma 3.45.6 the test valuation would have local uniformization, without statement 1 or statement 2.

The twist bound gives no better level for the argument of Theorem 14.17.10. That argument takes a center $c$ with $\nu(y - c) > 1 - \ell^{-(n+m)}$, and no element of $E_{n+m-1}$ has this property, by Lemma 14.17.8. The bound of Lemma 14.17.7 is reached for each $m$ (the remark after it), so the twist bound cannot be improved to allow a lower level. We do not claim that a lower level is impossible for other arguments. Example 14.17.12 shows that at the level $n$ itself the states of the form used in Theorem 3.58.7 fail. So a proof of statement 1 needs states of $F_n$ of another form, or a descent as in Definition 14.17.13.

Status: a remark. Its claims are proved in Proposition 14.17.14, Lemma 14.17.8 and Lemma 3.45.8.

Lean: not in Lean.

The fields $F_n$ have M$^h$ of Definition 9.85.13 (Proposition 9.86.7). So a positive answer to Question 9.85.25 would give statement 1 of Remark 14.14.16 for both test valuations. Theorem 9.86.15 is the analogue of Theorem 14.17.10 at the field $F_{ex}$ of Section 9.71.

### Exercises

1. In Lemma 14.17.1, take $r = 2$, $\nu(z_1) = 2$ and $\nu(z_2) = 3$. Show that $\delta = 1$, that one can take $E = z_2/z_1$ and $W_1 = z_1^3/z_2^2$, and check that $z_1 = E^2W_1$ and $z_2 = E^3W_1$.
2. Let $N > n$, and let $\chi$ be a character as in the proof of Lemma 14.17.7, trivial on $\Delta_n$, with $\chi(\ell^{-N})$ a primitive $\ell^{N-n}$-th root of unity. Show that the elements $\sigma_{\chi^j}(s_N)$ for $0 \le j < \ell^{N-n}$ are distinct conjugates of $s_N$ over $E_n$. Conclude that $E_n(s_N) = E_N$ and $[E_N : E_n] = \ell^{N-n}$. Hint: $[E_N : E_n] \le \ell^{N-n}$, because $w_N^{\ell^{N-n}} = w_n$.
3. Let $g = a_e\prod_j(X - b_j)$ over a field. Prove the formula for $g^{[i]}(c)/g(c)$ used in the proof of Theorem 14.17.10 by expanding $g(c + X) = a_e\prod_j(c - b_j + X)$.
4. Let $(K, \nu)$ be a valued function field over $k$ on which $\nu$ has local uniformization. Show that $K$ has a state. Hint: take a uniformizing model for $Z = \emptyset$.
5. In Example 14.17.12, let $n = 0$, so $g = X$ and $\nu(y) = 1 - \ell^{-1}$. Check directly that $1 - \ell^{-1} \notin \Delta_0$ for both examples.

### What this section does not prove

- It does not prove statement 1 of Remark 14.14.16 for either test valuation. Theorem 14.17.10 proves M along the tower with a level shift that depends on the degrees of the data.
- It does not prove statement 2 of Remark 14.14.16, Iso($F_n/F$), DM($F_n$) or SD($F_N/F$) for any test valuation.
- It does not prove local uniformization of $\nu$ on $F$ for either test valuation. Corollary 14.17.11 gives it on $F_N$, with $N$ depending on the finite set.
- It does not decide whether M($K$) implies DM($K$) (Question 14.17.6), or whether local uniformization on $F$ implies DM($F_n$). Sections 14.18 and 14.19 do not decide this either. Section 14.19 decides the first question in transcendence degree at most 3 (Corollary 14.19.12), and this does not reach the fields $F_n$.
- It does not decide whether the test valuations are in $\mathcal{D}_3$.
- Proposition 14.17.2 needs rational rank one. The section does not relate DM and M for Example 14.9.22. Section 14.18 does this: Proposition 14.18.2 holds in each rank, and Corollary 14.18.7 is the analogue of Corollary 14.17.3 for Example 14.9.22.
- It does not prove kernel K3, kernel G, kernel P or Target T0.
- Nothing in this section is in Lean.

### Status

- Lemma 14.17.1: proved here, given the proof of Theorem 14.16.4, [Eis95, Chapter 13, Theorem A] and [Mat, Theorem 14.2].
- Proposition 14.17.2: proved here, given Lemma 14.17.1 and [Mat, Theorem 20.3].
- Corollary 14.17.3: proved here, given Proposition 14.17.2, Theorem 14.14.13, Lemma 3.45.6, Corollary 14.16.10 and Corollary 14.15.9.
- Remarks 14.17.4, 14.17.5 and 14.17.15: remarks.
- Question 14.17.6: open. Section 14.18 does not decide it. Section 14.19 decides it in transcendence degree at most 3 (Corollary 14.19.12).
- Lemmas 14.17.7 and 14.17.8: proved here, given Lemmas 14.14.9 and 14.14.10 and Theorem 14.14.13.
- Proposition 14.17.9: proved here, given Lemmas 3.58.4, 3.58.6 and 3.45.17 and the proof of Theorem 3.58.7.
- Theorem 14.17.10: proved here, given Lemma 14.17.7, Theorem 14.14.13, Theorem 3.48.7, Lemma 3.45.17 and the proof of Theorem 3.58.7. Its use of M($E_N$) has the status of Theorem 3.48.7.
- Corollary 14.17.11: proved here, given Theorem 14.17.10 and Lemma 14.16.9.
- Example 14.17.12: an example.
- Definition 14.17.13: a definition. SD($F_N/F$) is open for the test valuations.
- Proposition 14.17.14: proved here, given Theorem 14.17.10.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The toric chart of Lemma 14.17.1 is the merging step of Theorem 14.16.4 without the denominator. The center $s_N$ and the scale $u^{1 - \ell^{-N}}$ of Theorem 14.17.10 are the choices of Lemma 3.58.6 made explicit for the Kummer tower. The twist bound replaces the index $\rho_0$ of that lemma by the explicit level $n + m$. We do not cite a source for these forms, and the proofs are complete.

- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), 428-453, arXiv math/0702856. Used: Theorem 1.2, Corollary 1.3 and Theorem 1.5, in Remark 14.17.5, for comparison only.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833 to 846, arXiv math/0304159. Used: Theorem 1.1, in Remark 14.17.5, for comparison only.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013), 65-119, arXiv 0804.1554. Used: Theorem 1.3.2, in Remark 14.17.5, for comparison only.
- [KN13] F.-V. Kuhlmann and J. Novacoski, Henselian elements, with an appendix by H. Knaf, J. Algebra 418 (2014), 44-65, arXiv 1311.6155. Used: Theorem 1.2 and Proposition 4.1, in Remark 14.17.5, for comparison only.
- [Cut15] S. D. Cutkosky, Counterexamples to local monomialization in positive characteristic, Math. Ann. 362 (2015), 321-334, arXiv 1404.7459. Used: Theorem 1.4 and the survey in Section 1, in Remark 14.17.5, for comparison only. No proof here depends on it.
- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Theorem 14.2, through Lemma 14.17.1; Theorem 20.3, a regular local ring is a unique factorization domain, in Proposition 14.17.2.
- [Eis95] D. Eisenbud, Commutative Algebra with a View Toward Algebraic Geometry, Springer, 1995. Used: Chapter 13, Theorem A, through Lemma 14.17.1.
