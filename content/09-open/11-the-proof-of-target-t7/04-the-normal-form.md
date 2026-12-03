---
title: The normal form
nodes: []
sources: [Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The normal form

Sections 11.1 to 11.3 work with fields and valuations. To find a regular center above a step $K \subseteq K(\theta)$ we must work on a regular local ring $R$ below, and we must know the equation $\theta^p = f$ in good coordinates of $R$. This section gives the tool for this. The ring $R$ is free over the subring $R^p$ of $p$-th powers, with a basis of monomials in the coordinates. The derivations of $R$ act on this basis by simple rules. The log Jacobian ideal $J_D(f)$ collects the derivatives of $f$ along a normal crossings divisor $D$, and it does not see the $p$-th powers in $f$. We prove that $J_D(f)$ is a monomial $x^\alpha R$ if and only if $f$ has a short normal form modulo a $p$-th power. This is Lemma 2.8.8 and Propositions 2.8.9 and 2.8.10 of Section 2.8, with full proofs. We also prove the facts of Volume 5, Section 4.4, that they use. We quote only the facts (F1) to (F3) on $p$-bases, the dimension formula, and one exact sequence of differentials [Mat].

### The setting

In this section $k$ is a perfect field of characteristic $p > 0$. In the rest of the chapter $k$ is algebraically closed, and this is a special case. Let $R$ be a regular local ring that is essentially of finite type over $k$, that is, a localization of a finitely generated $k$-algebra at a prime ideal. Let $\mathfrak{m}$ be its maximal ideal, $\kappa$ its residue field and $E$ its fraction field. Let $d = \dim R$ and $\tau = \operatorname{trdeg}_k\kappa$. The dimension formula [Mat, Section 15] gives $\operatorname{trdeg}_kE = d + \tau$, and we write $n = d + \tau$. For a subring $S$ of a ring of characteristic $p$ we write $S^p = \{g^p : g \in S\}$. It is a subring, because $g \mapsto g^p$ is a ring homomorphism.

*Facts on $p$-bases.* Let $K$ be a field that is finitely generated over $k$, of transcendence degree $m$. Since $k$ is perfect, $k = k^p \subseteq K^p$. A family $B \subseteq K$ is *$p$-independent* if the monomials $\prod_bb^{c_b}$, with $0 \le c_b < p$ and finitely many $c_b \ne 0$, are linearly independent over $K^p$. It is a *$p$-basis* if it is $p$-independent and these monomials span $K$ over $K^p$. We quote three facts [Mat, Section 26], as Volume 5, Section 4.4, does.

- (F1) The family $B$ is $p$-independent if and only if the elements $db$, $b \in B$, are linearly independent in $\Omega_{K/k}$. It is a $p$-basis if and only if the $db$ are a basis of $\Omega_{K/k}$.
- (F2) Each $p$-independent family is contained in a $p$-basis.
- (F3) The field $K$ has a separating transcendence basis $b_1, \dots, b_m$ over $k$, and $db_1, \dots, db_m$ is a basis of $\Omega_{K/k}$. So $\dim_K\Omega_{K/k} = m$.

For one element $x \in K$, the family $\{x\}$ is $p$-independent if and only if $x \notin K^p$. So (F1) gives the fact that we use most: *$dx = 0$ in $\Omega_{K/k}$ if and only if $x \in K^p$.*

### Coordinates

**Lemma 11.4.1 (coordinates).** Let $z_1, \dots, z_d$ be a regular system of parameters of $R$, and let $w_1, \dots, w_\tau \in R$ be elements whose classes in $\kappa$ are a separating transcendence basis of $\kappa/k$. Then:

1. $\Omega_{R/k}$ is a free $R$-module with the basis $dz_1, \dots, dz_d, dw_1, \dots, dw_\tau$.
2. $\operatorname{Der}_k(R)$ is a free $R$-module with the dual basis $\partial_{z_1}, \dots, \partial_{z_d}, \partial_{w_1}, \dots, \partial_{w_\tau}$. Each $\delta \in \operatorname{Der}_k(R)$ is $\sum_i\delta(z_i)\partial_{z_i} + \sum_j\delta(w_j)\partial_{w_j}$, and for $g \in R$ we have $dg = \sum_i\partial_{z_i}(g)\,dz_i + \sum_j\partial_{w_j}(g)\,dw_j$.
3. The derivations of the basis commute, and the $p$-th power of each of them is $0$.
4. Each $\delta \in \operatorname{Der}_k(R)$ extends in a unique way to a $k$-derivation of $E$. The space $\operatorname{Der}_k(E)$ has the same basis over $E$, and $\Omega_{E/k} = \Omega_{R/k} \otimes_RE$ has the basis of part 1 over $E$.

Lean: `Singularity.derivation_eq_sum_pderiv` and `Singularity.lie_pderiv_pderiv` (parts 2 and 3 in the polynomial model $k[x]$); `Singularity.isCoordinateFamily_mvPolynomial`, `Singularity.isCoordinateFamily_localization_mvPolynomial` and `Singularity.isCoordinateFamily_atPrime_mvPolynomial` (the duality of part 2 and part 3, with the $p$-th powers, for $k[x_1, \dots, x_n]$, for each of its localizations and for its local ring $k[x]_P$ at each prime $P$, with the derivations $\partial/\partial x_i$ and the elements $x_i - a_i$, $a \in k^n$); `Singularity.exists_isCoordinateFamily_of_isRegularSystemOfParameters` (the duality of part 2 and part 3 for each regular system of parameters of $R$ when $\kappa = k$, with no open Prop, tamnd/singularity-lean#813)

The Lean form is narrower than the lemma. It is the structure `Singularity.IsCoordinateFamily` of tamnd/singularity-lean#741: the derivations are dual to the elements, they commute, their $p$-th powers are $0$, and each element that they all kill is a $p$-th power. Lean proves it for the localizations of $k[x]$ and the family $x_i - a_i$. It also proves it for each regular system of parameters of $R$ when $\kappa = k$, with derivations that come from the $p$-basis of Lemma 11.4.5 (#813). When $P$ is the ideal of the point $a$, these elements are a regular system of parameters of $k[x]_P$, and $\tau = 0$. Lean does not prove the lemma when $\kappa \ne k$. Part 1 is not in Lean. For part 4, `Singularity.localizationDerivation` extends a derivation of a ring to each of its localizations.

Status: classical. It is Volume 5, Lemma 4.4.1. We give the proof.

We call the family $(z_1, \dots, z_d, w_1, \dots, w_\tau)$ a *family of coordinates* of $R$. It exists: a regular system of parameters exists, $\kappa$ is finitely generated over $k$, and (F3) applies to $\kappa$. When $\kappa = k$ we have $\tau = 0$, and a family of coordinates is a regular system of parameters.

*Proof.* Part 1. The module $\Omega_{R/k}$ is finitely generated, because $R$ is essentially of finite type over $k$. We quote the exact sequence [Mat, Section 25]
$$\mathfrak{m}/\mathfrak{m}^2 \to \Omega_{R/k} \otimes_R\kappa \to \Omega_{\kappa/k} \to 0,$$
where the first map sends the class of $g$ to $dg \otimes 1$. The classes of the $z_i$ generate $\mathfrak{m}/\mathfrak{m}^2$, and the $d\bar{w}_j$ are a basis of $\Omega_{\kappa/k}$ by (F3). So the $n$ elements $dz_i \otimes 1$ and $dw_j \otimes 1$ generate $\Omega_{R/k} \otimes_R\kappa$. By Nakayama's lemma the $dz_i$ and $dw_j$ generate $\Omega_{R/k}$. Let $\varphi \colon R^n \to \Omega_{R/k}$ be the surjective map that sends the standard basis to these elements, and let $N$ be its kernel. The field $E$ is a localization of $R$, so $\Omega_{R/k} \otimes_RE = \Omega_{E/k}$, and this space has dimension $\operatorname{trdeg}_kE = n$ by (F3). Localization is exact, so $\varphi \otimes E \colon E^n \to \Omega_{E/k}$ is a surjective map of vector spaces of the same dimension. It is injective, so $N \otimes_RE = 0$. Then each element of $N$ is killed by a nonzero element of $R$. But $N \subseteq R^n$ and $R$ is a domain, so $N = 0$.

Part 2. We have $\operatorname{Der}_k(R) = \operatorname{Hom}_R(\Omega_{R/k}, R)$, with $\delta(g) = dg(\delta)$. Part 1 gives the dual basis and the two formulas.

Part 3. The bracket $[\delta, \delta'] = \delta\delta' - \delta'\delta$ of two $k$-derivations is a $k$-derivation. In characteristic $p$ the $p$-th power of a derivation is a derivation, because the Leibniz rule gives $\delta^p(ab) = \sum_i\binom{p}{i}\delta^i(a)\delta^{p-i}(b)$, and $\binom{p}{i} = 0$ in $R$ for $0 < i < p$. By part 2 a derivation that is $0$ on all the coordinates is $0$. Each derivation $\partial$ of the basis sends each coordinate to $0$ or $1$, and it sends $0$ and $1$ to $0$. So each bracket of two of them is $0$ on the coordinates. Also $\partial^p(v) = \partial^{p-1}(\partial v) = 0$ for each coordinate $v$, because $p \ge 2$. So the brackets and the $p$-th powers are $0$.

Part 4. The $k$-derivations of $E$ are the $E$-linear maps $\Omega_{E/k} = \Omega_{R/k} \otimes_RE \to E$. Such a map is given by its values on the basis of part 1. So the map $\Omega_{R/k} \to R$ of $\delta$ extends in a unique way, and the claims follow. $\square$

### Log derivations and the log Jacobian ideal

**Definition 11.4.2 (log derivations, the log Jacobian ideal and the ideal $I_\alpha(v)$).** A *normal crossings divisor* of $R$ is a set $D = \{x_1, \dots, x_r\}$ of $r \ge 0$ distinct elements of a regular system of parameters of $R$. A family of coordinates is *adapted to $D$* if its regular system of parameters contains $x_1, \dots, x_r$. We then write $y_1, \dots, y_s$ for the other coordinates, so $r + s = n$. Some $y_j$ are regular parameters, and the others are the units $w_j$. The module of *log derivations* is
$$T_D = \{\delta \in \operatorname{Der}_k(R) : \delta(x_iR) \subseteq x_iR \text{ for } 1 \le i \le r\}.$$
For $f \in R$ the *log Jacobian ideal* is $J_D(f) = \{\delta(f) : \delta \in T_D\}$. It is an ideal, because $T_D$ is an $R$-module. For $\alpha \in \mathbb{N}^r$ we write $x^\alpha = x_1^{\alpha_1} \cdots x_r^{\alpha_r}$. For $v \in R$ and an adapted family of coordinates let
$$I_\alpha(v) = \big(\alpha_1v + x_1\partial_{x_1}v, \dots, \alpha_rv + x_r\partial_{x_r}v, \partial_{y_1}v, \dots, \partial_{y_s}v\big) \subseteq R.$$

Lean: `Singularity.tangentDerivations` and `Singularity.derivationIdeal` (the module $T_G(B)$ and the ideal $J_G(f)$ for a ring $B$ and a finite set $G$); `Singularity.logJacobian` and `Singularity.residualLogJacobian` (the ideal of Lemma 11.4.3, part 2, and the ideal $I_\alpha(v)$ in the polynomial model $k[x]$)

This is Volume 5, Definition 4.4.2, with the ideal $I_\alpha(v)$ of Section 2.8. The module $T_D$ and the ideal $J_D(f)$ depend only on the ideals $x_iR$. So they do not depend on the family of coordinates, and they do not change when we multiply an $x_i$ by a unit. The ideal $I_\alpha(v)$ depends on the family. Proposition 11.4.6 shows that $x^\alpha I_\alpha(v) = J_D(x^\alpha v)$, and this product does not depend on the family.

**Lemma 11.4.3 (the log Jacobian ideal in coordinates).** Let $D = \{x_1, \dots, x_r\}$ be a normal crossings divisor of $R$ with an adapted family of coordinates, and let $f \in R$.

1. $T_D$ is a free $R$-module with the basis $x_1\partial_{x_1}, \dots, x_r\partial_{x_r}, \partial_{y_1}, \dots, \partial_{y_s}$.
2. $J_D(f)$ is the ideal generated by $x_i\partial_{x_i}(f)$, $1 \le i \le r$, and $\partial_{y_j}(f)$, $1 \le j \le s$.
3. $J_D(f + h^p) = J_D(f)$ for each $h \in R$.
4. $J_D(f) = 0$ if and only if $f \in E^p$.
5. If $D \subseteq D_1$ for a normal crossings divisor $D_1$, then $J_{D_1}(f) \subseteq J_D(f)$.

Lean: `Singularity.tangentDerivations_X_eq_span` (part 1 in the polynomial model $k[x]$), `Singularity.derivationIdeal_add_pow` (part 3) and `Singularity.logJacobian_add_pow` (part 3 in the polynomial model), `Singularity.logJacobian_eq_bot_iff` (part 4 in the polynomial model over a perfect field), `Singularity.logJacobian_le_of_subset` (part 5)

Status: classical. It is Volume 5, Lemma 4.4.3, parts 1 and 4, and Lemma 4.4.4. We give the proof.

*Proof.* Part 1. Let $\delta \in \operatorname{Der}_k(R)$. By Lemma 11.4.1, part 2, $\delta = \sum_i\delta(x_i)\partial_{x_i} + \sum_j\delta(y_j)\partial_{y_j}$. If $\delta \in T_D$, then $\delta(x_i) = x_ig_i$ with $g_i \in R$, and $\delta = \sum_ig_i\,x_i\partial_{x_i} + \sum_j\delta(y_j)\partial_{y_j}$. Conversely, let $\delta$ be such a combination. Then $\delta(x_i) = g_ix_i$, and $\delta(x_ih) = x_i(g_ih + \delta h) \in x_iR$ for $h \in R$, so $\delta \in T_D$. The family is linearly independent, because the $\partial$ are linearly independent and $R$ is a domain.

Part 2. By part 1, the set $\{\delta(f) : \delta \in T_D\}$ is the set of the combinations of the values of $f$ under the basis.

Part 3. For each derivation $\delta$ we have $\delta(h^p) = ph^{p-1}\delta(h) = 0$.

Part 4. If $f = g^p$ with $g \in E$, then $\delta(f) = 0$ for the extension of each $\delta \in T_D$ to $E$ (Lemma 11.4.1, part 4). Conversely, let $J_D(f) = 0$. By part 2, $\partial_{y_j}f = 0$ for all $j$ and $x_i\partial_{x_i}f = 0$ for all $i$. Since $R$ is a domain and $x_i \ne 0$, also $\partial_{x_i}f = 0$. By Lemma 11.4.1, part 2, $df = 0$ in $\Omega_{R/k}$, so $df = 0$ in $\Omega_{E/k}$. The consequence of (F1) for $K = E$ gives $f \in E^p$.

Part 5. Each $\delta \in T_{D_1}$ preserves $xR$ for each $x \in D_1$, so in particular for each $x \in D$. Thus $T_{D_1} \subseteq T_D$. $\square$

Part 3 is the main point. The ideal $J_D(f)$ sees only the class of $f$ modulo the $p$-th powers of $R$. Part 4 shows that it is not $0$ for the elements $f$ of a step of Target T7.

### The Taylor basis

**Lemma 11.4.4 (Taylor).** Let $A$ be a ring of characteristic $p$, let $\delta_1, \dots, \delta_m$ be commuting derivations of $A$ with $\delta_j^p = 0$, and let $u_1, \dots, u_m \in A$ with $\delta_j(u_l) = 1$ for $j = l$ and $\delta_j(u_l) = 0$ for $j \ne l$. Let $A' = \bigcap_j\ker\delta_j$. Then $A'$ is a subring of $A$, and $A$ is a free $A'$-module with the basis of the monomials $u^c = u_1^{c_1} \cdots u_m^{c_m}$, $c \in \{0, \dots, p-1\}^m$.

Lean: `Singularity.taylorBasis`; the case of one derivation is `Singularity.exists_taylor` (existence) and `Singularity.taylor_coeff_unique` (uniqueness)

Status: classical. It is Volume 5, Lemma 4.4.13. We give the proof.

*Proof.* The kernel of a derivation is a subring, so $A'$ is a subring. For $g \in A'$ and $a \in A$ we have $\delta_j(ga) = g\delta_j(a)$. The integers $1, \dots, p - 1$ are units in $A$, so $c!$ is a unit for $c < p$.

The case $m = 1$. Write $\delta = \delta_1$ and $u = u_1$. For $g \in A$ let
$$P(g) = \sum_{c=0}^{p-1}\frac{(-u)^c}{c!}\,\delta^c(g).$$
We have $\delta((-u)^c) = -c(-u)^{c-1}$. So
$$\delta P(g) = -\sum_{c=1}^{p-1}\frac{(-u)^{c-1}}{(c-1)!}\delta^c(g) + \sum_{c=0}^{p-1}\frac{(-u)^c}{c!}\delta^{c+1}(g) = \frac{(-u)^{p-1}}{(p-1)!}\delta^p(g) = 0,$$
because the first sum is the second sum without its last term. So $P(g) \in A'$. Next,
$$\sum_{c=0}^{p-1}\frac{u^c}{c!}P(\delta^cg) = \sum_{c=0}^{p-1}\sum_{e=0}^{p-1}\frac{u^c(-u)^e}{c!\,e!}\,\delta^{c+e}(g).$$
The terms with $c + e \ge p$ are $0$, because $\delta^p = 0$. For $N = c + e < p$ the coefficient of $u^N\delta^N(g)$ is $\sum_{c+e=N}(-1)^e/(c!\,e!) = (1 - 1)^N/N!$. This is $1$ for $N = 0$ and $0$ for $N \ge 1$. So the sum is $g$, and $g$ is a combination of $1, u, \dots, u^{p-1}$ with the coefficients $P(\delta^cg)/c! \in A'$. For the independence, let $\sum_{c<p}g_cu^c = 0$ with $g_c \in A'$, not all $0$, and let $c_0$ be the largest index with $g_{c_0} \ne 0$. We have $\delta^{c_0}(u^c) = 0$ for $c < c_0$ and $\delta^{c_0}(u^{c_0}) = c_0!$. We apply $\delta^{c_0}$ and get $c_0!\,g_{c_0} = 0$. Since $c_0!$ is a unit, $g_{c_0} = 0$, which is false.

The general case, by induction on $m$. The case $m = 0$ is clear. Let $m \ge 1$, and let $A_1 = \ker\delta_m$. For $j < m$ and $g \in A_1$ we have $\delta_m(\delta_jg) = \delta_j(\delta_mg) = 0$, so $\delta_j$ maps $A_1$ into $A_1$. The restrictions of $\delta_1, \dots, \delta_{m-1}$ to $A_1$ commute, their $p$-th powers are $0$, the elements $u_1, \dots, u_{m-1}$ lie in $A_1$, and the common kernel of the restrictions is $A'$. By induction, $A_1$ is free over $A'$ with the basis $u_1^{c_1} \cdots u_{m-1}^{c_{m-1}}$, $c_j < p$. By the case $m = 1$, $A$ is free over $A_1$ with the basis $1, u_m, \dots, u_m^{p-1}$. So the products $u^c$ span $A$ over $A'$. Let $\sum_ca_cu^c = 0$ with $a_c \in A'$. For each $e < p$ the coefficient $\sum_{c : c_m = e}a_cu_1^{c_1} \cdots u_{m-1}^{c_{m-1}}$ of $u_m^e$ lies in $A_1$, and it is $0$ by the independence over $A_1$. Then all $a_c$ are $0$ by the independence over $A'$. $\square$

### The Taylor decomposition

Now we fix a normal crossings divisor $D = \{x_1, \dots, x_r\}$ and an adapted family of coordinates. We write $z = (z_1, \dots, z_n)$ for all the coordinates, the $x_i$ and the $y_j$, and $z^c = z_1^{c_1} \cdots z_n^{c_n}$. Let $Q = \{0, \dots, p-1\}^n$. For $c \in Q$ we write $c_{x_i}$ for the exponent of $x_i$ in $z^c$ and $c_{y_j}$ for the exponent of $y_j$, and $e_{y_j} \in Q$ for the vector with $1$ at $y_j$ and $0$ elsewhere. For $\alpha \in \mathbb{N}^r$ and $c \in Q$ let
$$\beta(c)_i = \Big\lceil\frac{\alpha_i - c_{x_i}}{p}\Big\rceil \quad (1 \le i \le r).$$
Since $0 \le c_{x_i} \le p - 1$ and $\alpha_i \ge 0$, we have $\beta(c)_i \ge 0$, so $\beta(c) \in \mathbb{N}^r$. The vector $\beta(c)$ depends only on the exponents $c_{x_i}$.

**Lemma 11.4.5 (the Taylor decomposition).**

1. $R$ is a free module over the subring $R^p$ with the basis $z^c$, $c \in Q$. So each $f \in R$ is $f = \sum_{c \in Q}g_c^pz^c$ with unique elements $g_c \in R$.
2. Let $\alpha \in \mathbb{N}^r$, and let $f = \sum_cg_c^pz^c$. Then $f \in x^\alpha R$ if and only if $g_c \in x^{\beta(c)}R$ for each $c \in Q$.

Lean: `Singularity.IsCoordinateFamily.existsUnique_eq_sum_pow_mul` (part 1) and `Singularity.IsCoordinateFamily.mem_span_prod_pow_iff` (part 2), for a reduced ring with a family of coordinates in the form of the structure `Singularity.IsCoordinateFamily`; `Singularity.IsCoordinateFamily.isRingPBasis` and `Singularity.isCoordinateFamily_iff` (a family of coordinates is a $p$-basis of the ring, `Singularity.IsRingPBasis`); `Singularity.isRingPBasis_atPrime_mvPolynomial`, `Singularity.isRingPBasis_originCoord` and `Singularity.existsUnique_eq_sum_pow_mul_originLocalRing` (part 1 for $k[x]_P$ at each prime $P$ and for $k[x]_{(x)}$, with no hypothesis); `Singularity.Algebra.isRingPBasis_of_isRegularLocalRing` and `Singularity.regularParametersArePBasis` (part 1 for $R$ when $\kappa = k$, with no open Prop: a regular system of parameters is a $p$-basis)

So the basis of part 1 is in Lean for $k[x_1, \dots, x_n]$ and its localizations (tamnd/singularity-lean#741), and part 2 is in Lean for each ring with a family of coordinates (tamnd/singularity-lean#708). The Prop `Singularity.RegularParametersArePBasis` states part 1 for each regular local ring $R$ essentially of finite type over $k$ with $\kappa = k$ and each regular system of parameters. `Singularity.regularParametersArePBasis` proves it with no open Prop (tamnd/singularity-lean#813). The proof uses the theorem of Kunz, which the library proves in the module `Singularity.Algebra.KunzRegular`. Then `Singularity.exists_isCoordinateFamily_of_isRegularSystemOfParameters` gives a family of coordinates, so part 2 also holds for $R$ when $\kappa = k$. For a general $R$ with $\kappa \ne k$, with the units $w_j$ among the coordinates, part 1 is not stated in Lean.

Status: a result of this project. It is Lemma 2.8.8. The proof is new, and it is not yet in a journal. The statement is elementary, and we do not claim that it is new.

*Proof.* Part 1. By Lemma 11.4.1, parts 2 and 3, the derivations $\partial_{z_1}, \dots, \partial_{z_n}$ of $R$ commute, their $p$-th powers are $0$, and $\partial_{z_j}(z_l)$ is $1$ for $j = l$ and $0$ for $j \ne l$. Lemma 11.4.4 shows that $R$ is free with the basis $z^c$, $c \in Q$, over $R' = \bigcap_j\ker\partial_{z_j}$. We show that $R' = R^p$. Each derivation kills $p$-th powers, so $R^p \subseteq R'$. Let $f \in R'$. By Lemma 11.4.1, part 2, $df = \sum_j\partial_{z_j}(f)\,dz_j = 0$ in $\Omega_{R/k}$, so $df = 0$ in $\Omega_{E/k}$. The consequence of (F1) gives $f = g^p$ with $g \in E$. Here $g^p = f \in R$, so $g \in R$ by Volume 1, Corollary 1.3.13, and $f \in R^p$. So each $f$ is $\sum_cb_cz^c$ with unique $b_c \in R^p$. Write $b_c = g_c^p$. The element $g_c$ is unique, because $g \mapsto g^p$ is injective on the domain $R$.

Part 2. Assume first that $g_c = x^{\beta(c)}h_c$ with $h_c \in R$ for each $c$. Then $g_c^pz^c = h_c^p\,x^{p\beta(c)}z^c$, and the exponent of $x_i$ in $x^{p\beta(c)}z^c$ is $p\beta(c)_i + c_{x_i} \ge \alpha_i$, by the definition of the ceiling. So each term lies in $x^\alpha R$, and $f \in x^\alpha R$.

Conversely, let $f = x^\alpha h$ with $h \in R$, and write $h = \sum_ch_c^pz^c$ by part 1. For $c \in Q$ and $1 \le i \le r$ divide with remainder: $\alpha_i + c_{x_i} = pq_i + c'_i$ with $q_i \ge 0$ and $0 \le c'_i < p$. Let $c' \in Q$ be the vector $c$ with the exponent of $x_i$ replaced by $c'_i$ for each $i$, and let $q = (q_1, \dots, q_r)$. Here $q$ and $c'$ depend on $c$. Then $x^\alpha z^c = (x^q)^pz^{c'}$, and
$$f = \sum_{c \in Q}(x^qh_c)^pz^{c'}.$$
The map $c \mapsto c'$ is a bijection of $Q$, because for each $i$ the map $c_{x_i} \mapsto (\alpha_i + c_{x_i}) \bmod p$ is a bijection of $\{0, \dots, p-1\}$, and the other exponents do not change. So the display is a decomposition as in part 1, and the uniqueness gives $g_{c'} = x^qh_c$. We have $\alpha_i - c'_i = pq_i - c_{x_i}$ with $0 \le c_{x_i} \le p - 1$, so $\lceil(\alpha_i - c'_i)/p\rceil = q_i$, that is, $q = \beta(c')$. So $g_{c'} \in x^{\beta(c')}R$. Since each element of $Q$ is $c'$ for some $c$, this holds for each element of $Q$. $\square$

### Monomial log Jacobian ideals

**Proposition 11.4.6 (monomial log Jacobian ideals).** Let $D = \{x_1, \dots, x_r\}$ be a normal crossings divisor of $R$ with an adapted family of coordinates, let $f \in R$, and let $\alpha \in \mathbb{N}^r$.

1. $J_D(f) \subseteq x^\alpha R$ if and only if $f \in R^p + x^\alpha R$.
2. If $f = B^p + x^\alpha v$ with $B, v \in R$, then $J_D(f) = x^\alpha I_\alpha(v)$.
3. $J_D(f) = x^\alpha R$ if and only if $f = B^p + x^\alpha v$ with $B, v \in R$ and $I_\alpha(v) = R$. In this case $I_\alpha(v) = R$ holds for each such decomposition of $f$.
4. $I_\alpha(v) = R$ if and only if (i) $v$ is a unit and $p \nmid \alpha_i$ for some $i$, or (ii) $\partial_{y_j}v$ is a unit for some $j$.

Lean: `Singularity.IsCoordinateFamily.derivLogJacobian_le_span_iff` (part 1, for a reduced ring), `Singularity.derivLogJacobian_pow_add_prod_mul` (part 2), `Singularity.IsCoordinateFamily.derivLogJacobian_eq_span_iff` (part 3, for a domain) and `Singularity.residualDerivLogJacobian_eq_top_iff` (part 4, for a local ring), with $J_D(f)$ as `Singularity.derivLogJacobian` and $I_\alpha(v)$ as `Singularity.residualDerivLogJacobian`; `Singularity.derivLogJacobian_le_span_iff_originLocalRing` and `Singularity.derivLogJacobian_eq_span_iff_originLocalRing` (parts 1 and 3 for $k[x]_{(x)}$, with no hypothesis). Part 2 with $B = 0$ in the polynomial model $k[x]$ is also `Singularity.logJacobian_monomial_mul`, with $I_\alpha(v)$ as `Singularity.residualLogJacobian`.

The Lean form assumes a family of coordinates in the form of the structure `Singularity.IsCoordinateFamily` (see Lemma 11.4.1). Lean proves this structure for the localizations of $k[x]$ (tamnd/singularity-lean#741), and for each regular system of parameters of $R$ when $\kappa = k$ (`Singularity.exists_isCoordinateFamily_of_isRegularSystemOfParameters`, #813). So the proposition holds in Lean for these rings, with no open Prop. When $\kappa \ne k$ the structure is not proved in Lean.

Status: a result of this project. It is Proposition 2.8.9. The proof is new, and it is not yet in a journal.

*Proof.* Part 2. By Lemma 11.4.3, part 3, $J_D(f) = J_D(x^\alpha v)$. The Leibniz rule gives $x_i\partial_{x_i}(x^\alpha v) = x^\alpha(\alpha_iv + x_i\partial_{x_i}v)$, and $\partial_{y_j}(x^\alpha v) = x^\alpha\partial_{y_j}v$, because $\partial_{y_j}(x_i) = 0$. By Lemma 11.4.3, part 2, these elements generate $J_D(x^\alpha v)$. They are $x^\alpha$ times the generators of $I_\alpha(v)$.

Part 1. If $f \in R^p + x^\alpha R$, part 2 gives $J_D(f) \subseteq x^\alpha R$. Conversely, assume that $J_D(f) \subseteq x^\alpha R$, and write $f = \sum_cg_c^pz^c$ as in Lemma 11.4.5. A derivation $\partial$ kills $g_c^p$, so $\partial(g_c^pz^c) = g_c^p\partial(z^c)$. We have $x_i\partial_{x_i}(z^c) = c_{x_i}z^c$, and $\partial_{y_j}(z^c) = c_{y_j}z^{c - e_{y_j}}$ if $c_{y_j} \ge 1$ and $0$ otherwise. An integer $m$ is an element of $\mathbb{F}_p \subseteq R$, and $m^p = m$ there. So
$$x_i\partial_{x_i}f = \sum_c(c_{x_i}g_c)^pz^c, \qquad \partial_{y_j}f = \sum_{c : c_{y_j} \ge 1}(c_{y_j}g_c)^pz^{c - e_{y_j}}.$$
Both sums are decompositions as in Lemma 11.4.5, part 1, because the map $c \mapsto c - e_{y_j}$ is injective on the set of the $c$ with $c_{y_j} \ge 1$, with values in $Q$. Let $c \in Q$ with $c \ne 0$. We show that $g_c \in x^{\beta(c)}R$.

- If $c_{x_i} \ne 0$ for some $i$, then $x_i\partial_{x_i}f \in J_D(f) \subseteq x^\alpha R$. Lemma 11.4.5, part 2, gives $c_{x_i}g_c \in x^{\beta(c)}R$. Here $1 \le c_{x_i} \le p - 1$ is a unit, so $g_c \in x^{\beta(c)}R$.
- If all $c_{x_i}$ are $0$, then $c_{y_j} \ge 1$ for some $j$, because $c \ne 0$. Now $\partial_{y_j}f \in x^\alpha R$, and Lemma 11.4.5, part 2, gives $c_{y_j}g_c \in x^{\beta(c - e_{y_j})}R$. The vectors $c$ and $c - e_{y_j}$ have the same exponents of the $x_i$, so $\beta(c - e_{y_j}) = \beta(c)$. Again $c_{y_j}$ is a unit, so $g_c \in x^{\beta(c)}R$.

The element $f - g_0^p = \sum_{c \ne 0}g_c^pz^c$ has the coefficient $0$ at $c = 0$, and $0 \in x^{\beta(0)}R$. So Lemma 11.4.5, part 2, gives $f - g_0^p \in x^\alpha R$, and $f \in R^p + x^\alpha R$.

Part 3. Let $J_D(f) = x^\alpha R$. Part 1 gives $f = B^p + x^\alpha v$. For each such decomposition, part 2 gives $x^\alpha I_\alpha(v) = x^\alpha R$. Since $R$ is a domain and $x^\alpha \ne 0$, we get $I_\alpha(v) = R$. The converse is part 2.

Part 4. The ring $R$ is local. A finitely generated ideal of $R$ is $R$ if and only if one of its generators is a unit, because an ideal with all generators in $\mathfrak{m}$ lies in $\mathfrak{m}$. Since $x_i \in \mathfrak{m}$, the generator $\alpha_iv + x_i\partial_{x_i}v$ is congruent to $\alpha_iv$ modulo $\mathfrak{m}$. It is a unit if and only if $\alpha_i \ne 0$ in $k$ and $v$ is a unit, that is, if and only if $p \nmid \alpha_i$ and $v$ is a unit. The other generators are the $\partial_{y_j}v$. $\square$

Part 1 with $\alpha = 0$ says nothing. Part 3 with $\alpha = 0$ says: $J_D(f) = R$ if and only if some $\partial_{y_j}f$ is a unit. The decomposition $f = B^p + x^\alpha v$ of part 3 is not unique. We can change $B$ by an element $c$ with $c^p \in x^\alpha R$, and $v$ changes with it. Part 3 says that the condition $I_\alpha(v) = R$ does not depend on this choice.

### The monomial form

The next proposition assumes that $\kappa = k$. Then $\tau = 0$, and each coordinate $y_j$ is a regular parameter. This is the case that we need: by Proposition 11.2.5, part 4, the local ring at the center of $\nu$ of each regular model of a field of a tower of Proposition 11.1.6 has the residue field $k$. We use the notion of an element that is *monomial modulo $p$-th powers*, of the ramified type (Volume 5, Definition 4.3.4). Section 11.5 restates it as Definition 11.5.1.

**Proposition 11.4.7 (the monomial form).** Assume that $\kappa = k$. Let $D = \{x_1, \dots, x_r\}$ be a normal crossings divisor of $R$ with an adapted regular system of parameters $(x_1, \dots, x_r, y_1, \dots, y_s)$. Let $f \in R$ with $J_D(f) = x^\alpha R$ for some $\alpha \in \mathbb{N}^r$. Then one of these holds.

- (A) $f = B^p + u\,x^\alpha$ with $B \in R$, a unit $u$ of $R$, and $p \nmid \alpha_i$ for some $i$.
- (B) $f = B^p + (x^{\alpha'})^p\,x^\rho\,t$ with $B, t \in R$, $\alpha = p\alpha' + \rho$ with $\alpha' \in \mathbb{N}^r$ and $0 \le \rho_i < p$, and such that $(x_1, \dots, x_r, t)$ together with $s - 1$ of the $y_j$ is a regular system of parameters of $R$.

In both cases $f$ is monomial modulo $p$-th powers in $R$, of the ramified type.

Lean: `Singularity.IsCoordinateFamily.normalForm` (the forms (A) and (B), for a local domain with a family of coordinates in the maximal ideal, when each residue class is a $p$-th power) and `Singularity.IsCoordinateFamily.isMonomialModPow_of_derivLogJacobian_eq_span` (the last claim, when the coordinates are a regular system of parameters); `Singularity.normalForm_localization_mvPolynomial` (the forms (A) and (B) for each localization of $k[x]$ that is a local domain with the $x_i - a_i$ in the maximal ideal), `Singularity.normalForm_originLocalRing` and `Singularity.isMonomialModPow_originLocalRing` (for $k[x]_{(x)}$, with no hypothesis); `Singularity.isMonomialModPow_of_isRegularSystemOfParameters` (the last claim for $R$, with no open Prop: for each regular system of parameters there are derivations with which it is a family of coordinates, and each $f$ whose log Jacobian ideal for them is a monomial is monomial modulo $p$-th powers)

The Lean form of (B) says that $t \in \mathfrak{m}$ and that $\partial_{y_j}t$ is a unit for some $j$. The regular system of parameters with $t$ appears in the last claim. So the forms (A) and (B) are in Lean for the local ring of $k[x]$ at each point of $k^n$, and the last claim is in Lean for $k[x]_{(x)}$. For $R$ the last claim is in Lean with no open Prop (tamnd/singularity-lean#813). `Singularity.IsCoordinateFamily.normalForm` applies to the family of coordinates of `Singularity.exists_isCoordinateFamily_of_isRegularSystemOfParameters` when each residue class is a $p$-th power.

Status: a result of this project. It is Proposition 2.8.10. The proof is new, and it is not yet in a journal.

*Proof.* By Proposition 11.4.6, part 3, $f = B^p + x^\alpha v$ with $I_\alpha(v) = R$. If (i) of Proposition 11.4.6, part 4, holds, then (A) holds with $u = v$. From now on assume that (i) does not hold. Then (ii) holds: $\partial_{y_j}v$ is a unit for some $j$. We fix this $j$.

First we reduce to the case $v \in \mathfrak{m}$. Let $v$ be a unit. Since (i) does not hold, $p \mid \alpha_i$ for all $i$. The class of $v$ in $\kappa = k$ is a $p$-th power, because $k$ is perfect. So $v = e^p + v_1$ with $e \in k$ and $v_1 \in \mathfrak{m}$. Let $\alpha/p = (\alpha_1/p, \dots, \alpha_r/p) \in \mathbb{N}^r$. Then $x^\alpha e^p = (x^{\alpha/p}e)^p$, so $f = (B + x^{\alpha/p}e)^p + x^\alpha v_1$. Also $\partial_{y_j}v_1 = \partial_{y_j}v$ is a unit, because $\partial_{y_j}(e^p) = 0$. So we may replace $B$ by $B + x^{\alpha/p}e$ and $v$ by $v_1$.

Now $v \in \mathfrak{m}$ and $\partial_{y_j}v$ is a unit. Write the coordinates as $z_1, \dots, z_n$, and write $v = \sum_la_lz_l$ with $a_l \in R$. Then $\partial_{y_j}v = a_{y_j} + \sum_lz_l\,\partial_{y_j}(a_l)$, where $a_{y_j}$ is the coefficient of $y_j$. The sum lies in $\mathfrak{m}$, so $a_{y_j}$ is a unit. In the $k$-vector space $\mathfrak{m}/\mathfrak{m}^2$ the classes of the $z_l$ are a basis, and the class of $v$ is $\sum_l\bar{a}_l[z_l]$ with $\bar{a}_{y_j} \ne 0$. So if we replace $[y_j]$ by $[v]$, we get a basis again. By Volume 1, Lemma 1.1.1, the $n$ lifts $x_1, \dots, x_r$, $v$ and the $y_l$ with $l \ne j$ generate $\mathfrak{m}$. Here $n = \dim R$, so they are a regular system of parameters. Let $t = v$, and divide with remainder: $\alpha_i = p\alpha'_i + \rho_i$ with $0 \le \rho_i < p$. Then $x^\alpha = (x^{\alpha'})^px^\rho$, and $f = B^p + (x^{\alpha'})^px^\rho t$. This is (B).

The monomial form. In case (A), take $h = B$, $g = 1$, the unit $u$, the regular system of parameters $(x_1, \dots, x_r, y_1, \dots, y_s)$, and the exponents $\alpha_i$ on the $x_i$ and $0$ on the $y_j$. Some $\alpha_i$ is prime to $p$, so this is the ramified type. In case (B), take $h = B$, $g = x^{\alpha'} \ne 0$, the unit $1$, the new regular system of parameters, and the exponents $\rho_i$ on the $x_i$, $1$ on $t$ and $0$ on the other parameters. The exponent $1$ is prime to $p$. $\square$

The converse also holds, so the two forms describe the monomial log Jacobian ideals exactly.

**Corollary 11.4.8 (the converse).** Let $D = \{x_1, \dots, x_r\}$ be a normal crossings divisor of $R$, let $\alpha \in \mathbb{N}^r$ and let $f \in R$.

1. If $f = B^p + u\,x^\alpha$ with $B \in R$, a unit $u$ and $p \nmid \alpha_i$ for some $i$, then $J_D(f) = x^\alpha R$.
2. If $f = B^p + x^\alpha t$ with $B, t \in R$, where $x_1, \dots, x_r, t$ are distinct elements of a regular system of parameters of $R$, then $J_D(f) = x^\alpha R$.

So if $\kappa = k$, then $J_D(f) = x^\alpha R$ if and only if $f$ has the form (A) or (B) of Proposition 11.4.7.

This statement is not in Lean.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* Part 1. Choose an adapted family of coordinates. Proposition 11.4.6, part 4 (i), gives $I_\alpha(u) = R$, and part 2 gives $J_D(f) = x^\alpha I_\alpha(u) = x^\alpha R$. Part 2. Extend $x_1, \dots, x_r, t$ to a regular system of parameters, and this to a family of coordinates with $y_1 = t$. Then $\partial_{y_1}t = 1$, so $I_\alpha(t) = R$ by Proposition 11.4.6, part 4 (ii), and part 2 of the proposition gives $J_D(f) = x^\alpha R$. The ideal $J_D(f)$ does not depend on the family of coordinates. The last sentence follows from Proposition 11.4.7, because $(x^{\alpha'})^px^\rho = x^\alpha$ in case (B). $\square$

### Worked examples

**Example 11.4.9 (a parameter after a $p$-th power).** Let $p = 2$, let $R = k[x, y]_{(x, y)}$, so $\kappa = k$, $D = \{x\}$ and the coordinates $(x, y)$. Let $f = x^3 + x^2y + y^2$. We compute $J_D(f)$. We have $x\partial_xf = 3x^3 + 2x^2y = x^3$ and $\partial_yf = x^2 + 2y = x^2$, because $2 = 0$ in $R$. So $J_D(f) = (x^3, x^2) = x^2R$, and $\alpha = 2$. Lemma 11.4.5 gives the decomposition $f = x^2 \cdot x + x^2 \cdot y + y^2 \cdot 1$, so $g_{(1,0)} = x$, $g_{(0,1)} = x$, $g_{(0,0)} = y$ and $g_{(1,1)} = 0$. We have $\beta((1, 0)) = \lceil 1/2\rceil = 1$ and $\beta((0, 1)) = \lceil 2/2\rceil = 1$, and indeed $g_{(1,0)}, g_{(0,1)} \in xR$. Proposition 11.4.6 gives $f = y^2 + x^2v$ with $v = x + y$, and $I_2(v) = (2v + x\partial_xv, \partial_yv) = (x, 1) = R$. Here $v \in \mathfrak{m}$, so (i) of part 4 fails, and (ii) holds. Proposition 11.4.7 gives case (B): $t = x + y$, $\alpha' = 1$, $\rho = 0$, and $f = y^2 + x^2t$ with the regular system of parameters $(x, t)$. For a root $\theta$ of $X^2 - f$ the element $z = (\theta - y)/x$ has $z^2 = t$, a regular parameter. Section 11.5 shows that this is an end case (Proposition 11.5.5, case 2).

**Example 11.4.10 (the element $x^3 + y^3$ in characteristic 2).** This is Example 2.8.20, Steps 1, 2, 4 and 5. Let $p = 2$, let $k$ be algebraically closed of characteristic 2, let $R = k[x, y]_{(x, y)}$, $E = k(x, y)$, and $f = x^3 + y^3$. In characteristic 2 we have $3 = 1$.

Step 1 (the ideals on $R$). We have $\partial_xf = x^2$ and $\partial_yf = y^2$. So $J_\emptyset(f) = (x^2, y^2) \ne 0$, and $f \notin E^2$ by Lemma 11.4.3, part 4. For the divisors of coordinates we get $J_{\{x\}}(f) = (x^3, y^2)$, $J_{\{y\}}(f) = (x^2, y^3)$ and $J_{\{x, y\}}(f) = (x^3, y^3)$.

Step 2 ($J_D(f)$ is not a monomial on $R$). Let $D = \{x_1, \dots, x_r\}$ be any normal crossings divisor of $R$, so $r \le 2$, and assume that $J_D(f) = x^\alpha R$. By Lemma 11.4.3, part 5, $J_D(f) \subseteq J_\emptyset(f) = (x^2, y^2) \subseteq \mathfrak{m}^2$. So $x^\alpha \in \mathfrak{m}^2$, and $\alpha_1 + \dots + \alpha_r \ge 2$. In particular $r \ge 1$. For each derivation $\partial$ of $R$ the derivation $x_1 \cdots x_r\,\partial$ lies in $T_D$, so $x_1 \cdots x_r\,J_\emptyset(f) \subseteq J_D(f)$. Each $x_i$ is a prime element, and $x_iR$ is a prime of height 1, because $R/x_iR$ is a regular local ring of dimension 1 (Volume 1, Proposition 1.2.6), and so a domain (Volume 1, Theorem 1.3.3). A prime that contains $(x^2, y^2)$ contains $x$ and $y$, so it is $\mathfrak{m}$, of height 2. So $(x^2, y^2) \not\subseteq x_iR$.

- If $r = 1$, then $\alpha_1 \ge 2$, and $x_1(x^2, y^2) \subseteq x_1^2R$. We cancel $x_1$ in the domain $R$ and get $(x^2, y^2) \subseteq x_1R$. This is false.
- If $r = 2$ and $\alpha_1 \ge 2$, then $x_1x_2(x^2, y^2) \subseteq x_1^2R$, so $x_2(x^2, y^2) \subseteq x_1R$. Since $x_1$ is prime and $x_2 \notin x_1R$, we get $(x^2, y^2) \subseteq x_1R$, which is false. In the same way $\alpha_2 \le 1$. So $\alpha = (1, 1)$, and $J_D(f) = (x_1\partial_{x_1}f, x_2\partial_{x_2}f) = x_1x_2R$. Then $\partial_{x_1}f = x_2a$ and $\partial_{x_2}f = x_1b$, and $x_1x_2 = \lambda x_1x_2a + \mu x_1x_2b$ for some $\lambda, \mu \in R$. So $(a, b) = R$, and $a$ or $b$ is a unit. Then $J_\emptyset(f) = (x_2a, x_1b)$ contains $x_2$ or $x_1$. This is false, because $J_\emptyset(f) \subseteq \mathfrak{m}^2$.

So for no $D$ is $J_D(f)$ a monomial on $R$.

Step 3 (one blow-up). Let $y_1 = y/x$ and $A_1 = k[x, y_1]$, the chart of the blow-up of the origin in which $x$ divides $y$. Here $y = xy_1$ and $f = x^3(1 + y_1^3)$. Let $P$ be a maximal ideal of $A_1$ that contains $x$. It is $(x, y_1 - c)$ for some $c \in k$, and $R_1 = (A_1)_P$ is regular with the regular system of parameters $(x, y_1 - c)$. The derivation $\partial_{y_1}$ of the coordinates $(x, y_1)$ is also the derivation $\partial_{y_1 - c}$ of the coordinates $(x, y_1 - c)$. We have $x\partial_xf = 3x^3(1 + y_1^3) = x^3(1 + y_1^3)$ and $\partial_{y_1}f = 3x^3y_1^2 = x^3y_1^2$.

- If $c = 0$, take $D' = \{x, y_1\}$. Then $J_{D'}(f) = (x^3(1 + y_1^3), x^3y_1^3)$. In characteristic 2, $x^3 = x^3(1 + y_1^3) + x^3y_1^3$. So $J_{D'}(f) = x^3R_1$.
- If $c \ne 0$, take $D' = \{x\}$. Then $J_{D'}(f) = (x^3(1 + y_1^3), x^3y_1^2) = x^3R_1$, because $y_1^2$ is a unit of $R_1$.

So after one blow-up the ideal is a monomial at each point of the chart over the origin. The other chart is Exercise 3.

Step 4 (the normal form). Let $c \ne 0$ and $D' = \{x\}$, so $\alpha = 3$ and $f = 0^2 + x^3v$ with $v = 1 + y_1^3$. In characteristic 2, $1 + y_1^3 = (1 + y_1)(1 + y_1 + y_1^2)$. If $c^3 \ne 1$, then $v$ is a unit and $\alpha = 3$ is odd, so case (A) of Proposition 11.4.7 holds: $f = 0^2 + v\,x^3$. Let $c = 1$, and let $s = y_1 - 1 = y_1 + 1$. The factor $1 + y_1 + y_1^2$ has the value $1 + 1 + 1 = 1$ at $y_1 = 1$, so it is a unit of $R_1$. Thus $v$ is $s$ times a unit, $v \in \mathfrak{m}_{R_1}$, and $\partial_sv = \partial_{y_1}v = y_1^2$ is a unit. So (ii) of Proposition 11.4.6, part 4, holds and (i) does not. Proposition 11.4.7 gives case (B) with $t = v$, $\alpha = 2 \cdot 1 + 1$, $\alpha' = 1$ and $\rho = 1$: $f = 0^2 + x^2 \cdot x \cdot v$, and $(x, v)$ is a regular system of parameters of $R_1$. The two other cube roots $c$ of $1$ in $k$ give case (B) in the same way. Example 11.5.12 finds the regular center above this point for a valuation centered there.

### Exercises

1. Let $p = 3$, $R = k[x, y]_{(x, y)}$, $D = \{x\}$ and $\alpha = 4$. Compute $\beta(c)$ for the nine vectors $c \in Q$. Check Lemma 11.4.5, part 2, for $f = x^4y^2$ and for $f = x^3y$. Hint: $x^4y^2 = (x)^3 \cdot xy^2$.
2. Let $R$ and $D$ be as in Proposition 11.4.6, and let $f = B^p + x^\alpha v = B'^p + x^\alpha v'$ be two decompositions. Show that $(B - B')^p \in x^\alpha R$, and compute $I_\alpha(v')$ from $I_\alpha(v)$ when $B' = B + x^\gamma$ with $p\gamma_i \ge \alpha_i$ for all $i$. Check the last claim of Proposition 11.4.6, part 3, in this case.
3. In Example 11.4.10, compute $J_{D'}(f)$ in the chart $k[x_1, y]$ with $x_1 = x/y$, from $f = y^3(1 + x_1^3)$. Find the points of this chart over the origin where case (B) of Proposition 11.4.7 holds.
4. Let $R$ be a regular local ring with $\kappa = k$, let $D = \{x_1\}$, and let $f = x_1^p\,y_1$ with a coordinate $y_1 \ne x_1$. Show that $J_D(f) = x_1^pR$, find the form (B) of Proposition 11.4.7, and show that the form (A) is impossible for this $f$ and this $D$. Hint: in the form (A), $p \nmid \alpha_1$, but $\alpha = p$ is forced by $J_D(f) = x^\alpha R$.
5. Show that the hypothesis $\kappa = k$ is needed in Proposition 11.4.7. Let $R = k[x, w]_{(x)}$, a discrete valuation ring with the residue field $k(w)$, let $D = \{x\}$, and let $f = x^pw$. Show that $J_D(f) = x^pR$, with $v = w$ in Proposition 11.4.6, and that neither (A) nor (B) holds. Compare with Volume 5, Example 4.3.6, where $f$ is of the residual type.

### What this section does not prove

- It does not prove the facts (F1) to (F3) on $p$-bases, the dimension formula, or the exact sequence of the proof of Lemma 11.4.1. We quote them from [Mat, Sections 15, 25 and 26].
- It does not prove that $J_D(f)$ becomes a monomial on some regular model along a valuation. This is the statement MJ of Section 11.6, and it is open for $n \ge 4$.
- It does not treat principal log Jacobian ideals that are not monomials in $D$. Volume 5, Section 4.4, treats them with first integrals of monomial type (Volume 5, Theorem 4.4.16), and Volume 5, Example 4.4.20, shows that a principal ideal does not give the monomial form.
- It does not compute the log Jacobian ideal after a blow-up in general. Example 11.4.10 computes one chart by hand. Section 11.6 quotes the transformation law of Volume 5, Lemma 4.4.18.

### Status

- Lemmas 11.4.1, 11.4.3 and 11.4.4 are classical, and we prove them in full from the quoted facts. They are Volume 5, Lemmas 4.4.1, 4.4.3, 4.4.4 and 4.4.13. Lemma 11.4.4 is in Lean. Lemma 11.4.3 is in Lean only in the polynomial model $k[x]$, and only in part. Parts 2 and 3 of Lemma 11.4.1 are in Lean for $k[x]$ and its localizations, as the structure `Singularity.IsCoordinateFamily` (tamnd/singularity-lean#741). Parts 2 and 3 of Lemma 11.4.1 are also in Lean for each regular system of parameters of $R$ when $\kappa = k$ (#813). Part 1 and the case $\kappa \ne k$ of Lemma 11.4.1 are not in Lean.
- Lemma 11.4.5 and Propositions 11.4.6 and 11.4.7 are Lemma 2.8.8 and Propositions 2.8.9 and 2.8.10. They are results of this project, proved here in full. They are in Lean for each ring with a family of coordinates (tamnd/singularity-lean#708), and so for the localizations of $k[x]$ (#741). For $R$ with $\kappa = k$ they are in Lean with no open Prop: the basis of Lemma 11.4.5, part 1, for a regular system of parameters is `Singularity.regularParametersArePBasis`, proved with the theorem of Kunz, and the last claim of Proposition 11.4.7 is `Singularity.isMonomialModPow_of_isRegularSystemOfParameters` (tamnd/singularity-lean#813). The case $\kappa \ne k$ is not in Lean.
- Corollary 11.4.8 is proved here in full. It is not in Lean.
- Definition 11.4.2 is a definition. Examples 11.4.9 and 11.4.10 are elementary.

### Notes and references

- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: the dimension formula (Section 15), the exact sequence of differentials (Section 25), $p$-bases and the facts (F1) to (F3) (Section 26).
- The log Jacobian ideal and the module $T_D$ are those of Volume 5, Section 4.4. The module $T_D$ is the module of the derivations of the log structure of $D$ in the sense of K. Kato, Logarithmic structures of Fontaine-Illusie (1989). We do not use log structures.
- The polynomial model of the Lean library is the ring $k[x_1, \dots, x_n]$ with the divisor of the coordinates in a finite set $\Delta$. There the ideal $J_D(f)$ is `Singularity.logJacobian`. The Lean proofs of Lemma 11.4.5 and Propositions 11.4.6 and 11.4.7 work in a ring with a family of coordinates, with $J_D(f)$ as `Singularity.derivLogJacobian`, in the module `Singularity.Valuation.T7NormalForm`. The families of coordinates of $k[x]$ and of its localizations are in the module `Singularity.Valuation.T7Coordinates`, and the $p$-basis of a ring is in the module `Singularity.Algebra.PBasisRing` (tamnd/singularity-lean#741). The $p$-basis and the family of coordinates of a regular local ring with residue field $k$ are in the modules `Singularity.Algebra.RegularPBasis` and `Singularity.Valuation.T7RegularPBasis` (tamnd/singularity-lean#813).
