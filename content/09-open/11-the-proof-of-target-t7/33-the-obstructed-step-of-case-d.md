---
title: The obstructed step of case D
nodes: []
sources: [Tem13, Mat, Ful93, KK05]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The obstructed step of case D

Problem 11.29.17 asks about an obstructed step of case D over a wild field with $m = 3$ and $d(E') = 4$. Show that $E'$ has a good ring, or show that no such step exists. This section does not solve the problem. It translates the two types of Definition 11.29.2 into conditions on one differential form. With this translation it decides when a step has a generator of type M or T on a given good ring with given parameters, it gives a new family of unobstructed steps, and it shows why the tests are hard to use for all good rings at once.

The step $E' = E(a^{1/p})$ depends only on the line $E \cdot da$ (Lemma 11.29.1). On a good ring $R$ this line has a generator $\omega_R$ in $\Omega_R$ with coprime coefficients, and a second generator $\omega^{\log}_R$ in the module of log differentials. The values of these forms at the closed point decide the two types. A generator of type M exists on $R$ if and only if the residue vector of $\omega^{\log}_R$ is not zero (Theorem 11.33.4). A generator in $\mathfrak{m}_R \setminus \mathfrak{m}_R^2$ exists if and only if $\omega_R$ does not vanish at the closed point (Theorem 11.33.3). Both statements are forms of Temkin's log Jacobian criterion, Theorem 4.4.16, on a good ring. The new parts are the link with the lattice of Section 11.29 and the values. In case D the residue vector lies in $k^\times K_R$, so it is zero on each good ring with $K_R = 0$. A step is unobstructed if and only if some good ring with some parameters has a nonzero residue vector or a unit coefficient at $dt$ (Theorem 11.33.6).

With these tests we treat the candidates in the field of Corollary 6.10.17. A family of steps whose generators are polynomials in $x_2^p$ and $x_3^p$ is unobstructed under a condition of first order (Proposition 11.33.8). Its simplest member has no generator of type T on the ring of Example 11.29.13 and no generator of type M for the two natural choices of parameters of this ring, and it is unobstructed after one toric chart (Example 11.33.9). So the tests depend on the good ring and on its parameters, and they are not monotone under blow-ups (Remark 11.33.7). We find no invariant of the pair $(E, a)$ that forces obstruction. Problem 11.33.12 restates, in terms of the forms, the question whether an obstructed step exists. It is not a smaller problem. Problem 11.29.17 is solved by Theorem 7.14.1, part 1, with Theorem 5.1.1 for the tame fields, and Problem 11.9.9 by Theorem 7.14.1, part 1 (see their Status).

### The setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$, and $(E, \nu)$ is in the Setting of Section 11.8 with $m \ge 1$. Let $R$ be a good ring of $E$ (Definition 3.50.1) with parameters $(x_1, \dots, x_m, t)$ and maximal ideal $\mathfrak{m}_R$. We write $z = (z_1, \dots, z_{m+1}) = (x_1, \dots, x_m, t)$. The residue field of $R$ is $k$, so by Lemma 4.4.1 the module $\Omega_R = \Omega_{R/k}$ is free with the basis $dz_1, \dots, dz_{m+1}$, and $\operatorname{Der}_k(R)$ is free with the dual basis $\partial_1, \dots, \partial_{m+1}$. These derivations commute and $\partial_j^p = 0$. The ring $R$ is a unique factorization domain [Mat, Theorem 20.3], and the $x_i$ are primes of $R$. Let $\Omega_R(\log x)$ be the free $R$-module with the basis $d\log x_1, \dots, d\log x_m, dt$, as in Section 4.4 with $D = \{x_1, \dots, x_m\}$. For $h \in R$ we write $h(0)$ for its residue in $k$. Let $a \in E \setminus E^p$ and $E' = E(a^{1/p})$. A *generator* of the step is an element of $E^p(a) \setminus E^p$. By Lemma 11.29.1 the generators are the $g \in E$ with $dg \in E \cdot da$ and $dg \ne 0$. Type T of Definition 11.29.2 depends only on the ring $R$, but type M depends on the parameters $x$. We say that the step is *unobstructed on $R$ with the parameters $(x, t)$* if $E^p(a)$ has an element of type M or of type T on $R$ with these parameters. By Definition 11.29.2 the step is unobstructed if and only if it is unobstructed on some good ring with some parameters.

### The saturated forms

**Definition 11.33.1 (the saturated forms).** Let $R$ be a good ring of $E$ with parameters $(x, t)$, and let $a \in E \setminus E^p$.

1. The *saturated form* of the step on $R$ is an element $\omega_R = \sum_j w_j\,dz_j$ of $\Omega_R$ with $\omega_R \in E^\times da$, whose coefficients $w_1, \dots, w_{m+1}$ have no common prime factor in $R$. Its *value* is the vector $\omega_R(0) = (w_1(0), \dots, w_{m+1}(0)) \in k^{m+1}$. We write $w_t = w_{m+1}$.
2. The *saturated log form* is an element $\omega^{\log}_R = \sum_iv_i\,d\log x_i + v_t\,dt$ of $\Omega_R(\log x)$ with $\omega^{\log}_R \in E^\times da$, whose coefficients have no common prime factor. Its *residue vector* is $\bar v_R = (v_1(0), \dots, v_m(0)) \in k^m$.

This statement is not in Lean. Good rings are `Singularity.IsGoodRing`.

Status: a definition of this project. The log form is the form $\omega$ of the proof of Theorem 4.4.16 when $J_D(f)$ is principal.

The forms exist: write $da = \sum_j\alpha_j\,dz_j$ with $\alpha_j \in E$, clear the denominators, and divide by the greatest common divisor of the coefficients. The same works for the log form. Each form is unique up to a unit of $R$, because two generators of a line with coprime coefficients differ by a factor $\lambda \in E^\times$ that is a unit (Lemma 11.33.2, part 1). So the conditions $\omega_R(0) = 0$, $w_t(0) = 0$ and $\bar v_R = 0$ are well defined. They depend on $R$ and on its parameters, and on the step only through $E^p(a)$, because $E \cdot da = E \cdot dg$ for each generator $g$.

**Lemma 11.33.2 (saturation and constants).** Let $R$ be a good ring with parameters $(x, t)$, and let $a \in E \setminus E^p$.

1. $E \cdot da \cap \Omega_R = R\,\omega_R$ and $E \cdot da \cap \Omega_R(\log x) = R\,\omega^{\log}_R$.
2. Let $c \in \{0, 1\}^m$ be the vector with $c_i = 1$ if and only if $x_i$ divides $w_j$ for each $j \ne i$. Then $\omega^{\log}_R = x^{-c}\omega_R = x^{-c}(\sum_ix_iw_i\,d\log x_i + w_t\,dt)$, up to a unit.
3. Let $\mathcal{F}_R = \{\delta \in \operatorname{Der}_k(R) : \delta(a) = 0\}$. Then $\mathcal{F}_R = \{\delta : \omega_R(\delta) = 0\}$, and
$$R \cap E^p(a) = \{g \in R : \delta(g) = 0 \text{ for each } \delta \in \mathcal{F}_R\}.$$

This statement is not in Lean. The log Jacobian ideal and the first integrals of Theorem 4.4.16 are `Singularity.derivationIdeal` and `Singularity.exists_first_integral_of_derivLogJacobian_eq_span`.

Status: result of this project, not in a journal. No outside referee has read this proof. The proof is elementary, and part 3 is the paragraph before Case 1 of the proof of Theorem 4.4.16.

*Proof.* Part 1. Let $\eta = \lambda\omega_R \in \Omega_R$ with $\lambda \in E^\times$, and write $\lambda = \alpha/\beta$ with $\alpha, \beta \in R$ coprime. Then $\beta$ divides $\alpha w_j$ for each $j$, so $\beta$ divides each $w_j$. The $w_j$ have no common prime factor, so $\beta$ is a unit and $\lambda \in R$. The same proof works for the log form.

Part 2. In the log basis, $\omega_R = \sum_ix_iw_i\,d\log x_i + w_t\,dt$, with coefficients in $R$. Let $\pi$ be a prime that divides all these coefficients. The prime $\pi$ does not divide all $w_j$, so it divides $x_i$ for an index $i$ with $\pi \nmid w_i$. Then $\pi$ is $x_i$ up to a unit, and $x_i$ divides $w_j$ for each $j \ne i$. Conversely, if $x_i$ divides each $w_j$ with $j \ne i$, then it divides all the log coefficients. The prime $x_i$ does not divide $w_i$, so $x_i^2$ does not divide $x_iw_i$. So the greatest common divisor of the log coefficients is $x^c$, and $x^{-c}\omega_R$ has coprime coefficients in $\Omega_R(\log x)$. By part 1 it is $\omega^{\log}_R$ up to a unit.

Part 3. Write $da = \lambda\omega_R$ with $\lambda \in E^\times$. Then $\delta(a) = \lambda\,\omega_R(\delta)$, which gives the first claim. If $g \in R \cap E^p(a)$, then $dg \in E \cdot da$ by Lemma 11.29.1 (or $dg = 0$ if $g \in E^p$), so $\delta(g) = 0$ for $\delta \in \mathcal{F}_R$. Conversely, let $\delta(g) = 0$ for each $\delta \in \mathcal{F}_R$. Let $\delta \in \operatorname{Der}_k(E)$ with $\omega_R(\delta) = 0$. For a nonzero $b \in R$ the derivation $b\delta$ lies in $\operatorname{Der}_k(R)$ (Lemma 4.4.1, part 4), so $b\delta \in \mathcal{F}_R$ and $dg(\delta) = 0$. The linear form $dg$ on $\operatorname{Der}_k(E)$ vanishes on the kernel of the nonzero linear form $\omega_R$, so $dg = \mu\omega_R$ with $\mu \in E$. If $\mu = 0$, then $g \in E^p$. Otherwise $dg \in E \cdot da$ and $dg \ne 0$, and $g \in E^p(a)$ by Lemma 11.29.1. $\square$

### The two criteria

**Theorem 11.33.3 (the regular criterion).** Let $R$ be a good ring with parameters $(x, t)$, and let $a \in E \setminus E^p$.

1. Let $g \in E^p(a) \cap (\mathfrak{m}_R \setminus \mathfrak{m}_R^2)$. Then $dg = \mu\omega_R$ with $\mu \in R^\times$, $\omega_R(0) \ne 0$, and the class of $g$ in $\mathfrak{m}_R/\mathfrak{m}_R^2$ is $\mu(0)\sum_jw_j(0)\bar z_j$. So the classes of all such $g$ lie on one line of $\mathfrak{m}_R/\mathfrak{m}_R^2$.
2. Conversely, let $\omega_R(0) \ne 0$, and let $n$ be an index with $w_n(0) \ne 0$. For $j \ne n$ let $D_j = \partial_j - (w_j/w_n)\partial_n$, and for $f \in R$ let
$$T_j(f) = \sum_{c = 0}^{p-1}\frac{(-z_j)^c}{c!}D_j^c(f).$$
Let $j_1, \dots, j_m$ be the indices other than $n$. Then the element $g = (T_{j_1} \circ \dots \circ T_{j_m})(z_n)$ lies in $E^p(a) \cap (\mathfrak{m}_R \setminus \mathfrak{m}_R^2)$, and its class is $\sum_j(w_j(0)/w_n(0))\bar z_j$.
3. For $g$ as in part 1, the ring $R[g^{1/p}]$ is a regular local ring with fraction field $E'$, and it is the integral closure of $R$ in $E'$. It is a good ring of $E'$ if $g$ is of type T on $R$.

This statement is not in Lean. The Taylor basis of a derivation with $D(u) = 1$ is `Singularity.taylorBasis`, and the projectors of Lemma 4.4.14 are `Singularity.gradingProj`.

Status: result of this project, not in a journal. No outside referee has read this proof. Part 2 is the case $D = \emptyset$ of Theorem 4.4.16, which gives form (3); we give the short proof, because it is explicit. Part 3 is Lemma 11.29.5.

*Proof.* Part 1. For $h \in \mathfrak{m}_R$ write $h = \sum_jz_jh_j$. Then $\partial_lh = h_l + \sum_jz_j\partial_lh_j$, so $\partial_lh(0) = h_l(0)$, and the class of $h$ is $\sum_j\partial_jh(0)\bar z_j$. Since $g \notin E^p$ (Lemma 11.29.5, part 1), $dg \in E \cdot da \cap \Omega_R = R\omega_R$ by Lemma 11.33.2, part 1. So $dg = \mu\omega_R$ with $\mu \in R$, and the class of $g$ is $\sum_j\mu(0)w_j(0)\bar z_j$. It is not zero, so $\mu(0) \ne 0$ and $\omega_R(0) \ne 0$.

Part 2. The element $w_n$ is a unit, so $D_j \in \operatorname{Der}_k(R)$, and $\omega_R(D_j) = w_j - w_j = 0$. So $D_j \in \mathcal{F}_R$. For $l \ne n$ we have $D_j(z_l) = 1$ if $l = j$ and $0$ otherwise. Let $\delta \in \mathcal{F}_R$. Then $\delta' = \delta - \sum_{j \ne n}\delta(z_j)D_j$ lies in $\mathcal{F}_R$ and vanishes on each $z_l$ with $l \ne n$, so $\delta' = \delta'(z_n)\partial_n$ by Lemma 4.4.1, part 2, and $0 = \omega_R(\delta') = \delta'(z_n)w_n$. So $\delta' = 0$, and the $D_j$ are a basis of $\mathcal{F}_R$. The module $\mathcal{F}_R$ is closed under brackets and $p$-th powers, because $[\delta, \delta'](a) = 0$ and $\delta^p(a) = 0$. The brackets $[D_j, D_l]$ and the powers $D_j^p$ lie in $\mathcal{F}_R$ and vanish on each $z_l$ with $l \ne n$. By the argument above they are $0$. So the $D_j$ commute and $D_j^p = 0$.

Since $D_j(z_j) = 1$, we have $D_j\big(\frac{(-z_j)^c}{c!}\big) = -\frac{(-z_j)^{c-1}}{(c-1)!}$ for $c \ge 1$. So the sum $D_jT_j(f)$ telescopes, and $D_jT_j(f) = \frac{(-z_j)^{p-1}}{(p-1)!}D_j^p(f) = 0$. Each $T_j$ maps $R$ into $R$, because $c!$ is a unit for $c < p$. For $l \ne j$ the map $T_j$ commutes with $D_l$, because $D_l(z_j) = 0$ and $D_lD_j = D_jD_l$. So $D_l(g) = 0$ for each $l \ne n$, and $g \in R \cap E^p(a)$ by Lemma 11.33.2, part 3. Modulo $\mathfrak{m}_R^2$ each $T_j$ sends an element $h$ of $\mathfrak{m}_R$ to $h - z_jD_j(h)$, and $T_j(f) \equiv f$ modulo $\mathfrak{m}_R$ for each $f \in R$. Also $D_j(z_n) = -w_j/w_n$, and $D_jT_l = T_lD_j$ for $l \ne j$. So $g \equiv z_n + \sum_{j \ne n}(w_j(0)/w_n(0))z_j$ modulo $\mathfrak{m}_R^2$. The class is not zero, so $g \in \mathfrak{m}_R \setminus \mathfrak{m}_R^2$, and $g \notin E^p$ by Lemma 11.29.5, part 1.

Part 3. By Lemma 11.29.1, $E(g^{1/p}) = E'$. Lemma 11.29.5, part 2, gives that $S = R[g^{1/p}]$ is regular with fraction field $E'$. It is normal and integral over $R$, so it is the integral closure of $R$ in $E'$. Lemma 11.29.5, part 3, gives the last claim. $\square$

**Theorem 11.33.4 (the log criterion).** Let $R$ be a good ring with parameters $(x, t)$, and let $a \in E \setminus E^p$.

1. Let $g = x^bu \in E^p(a)$ be of type M on $R$. Then $d\log g = \mu\,\omega^{\log}_R$ with $\mu \in R^\times$, and $\bar v_R = \mu(0)^{-1}\bar b$, where $\bar b \in \mathbb{F}_p^m \subseteq k^m$ is $b$ modulo $p$. In particular $\bar v_R \ne 0$.
2. Conversely, let $\bar v_R \ne 0$. Then $E^p(a)$ contains an element $ux_i\prod_{l \ne i}x_l^{a_l}$ with $u \in R^\times$ and $0 \le a_l < p$, and this element is of type M on $R$.
3. So $E^p(a)$ has an element of type M on $R$ if and only if $\bar v_R \ne 0$. In this case $\bar v_R \in k^\times\mathbb{F}_p^m$, and the classes $\bar b$ of the exponents of all elements of type M in $E^p(a)$ are nonzero multiples of one vector of $\mathbb{F}_p^m$.
4. If the step is in case D, then $\bar v_R \in k^\times(K_R \setminus \{0\})$ or $\bar v_R = 0$. In particular $\bar v_R = 0$ on each good ring with $K_R = 0$.

This statement is not in Lean. Theorem 4.4.16, Case 1, is `Singularity.exists_first_integral_of_derivLogJacobian_eq_span`, and its consequence for foliated monomial elements is `Singularity.isFoliatedMonomial_of_derivLogJacobian_eq_span`.

Status: result of this project, not in a journal. No outside referee has read this proof. Part 2 is Theorem 4.4.16, Case 1, and Step 3 of its proof; the new parts are parts 1 and 4.

*Proof.* Part 1. We have $d\log g = \sum_ib_i\,d\log x_i + du/u$, and $du/u = \sum_i(x_i\partial_iu/u)\,d\log x_i + (\partial_tu/u)\,dt$. So $d\log g \in \Omega_R(\log x) \cap E \cdot da = R\,\omega^{\log}_R$ (Lemma 11.33.2, part 1), and $d\log g = \mu\omega^{\log}_R$ with $\mu \in R$. The coefficient of $d\log x_i$ is $b_i + x_i\partial_iu/u$, with the residue $\bar b_i$. Since $b \notin p\mathbb{Z}^m$, some $\bar b_i \ne 0$. So $\mu(0) \ne 0$, and $\mu(0)\bar v_R = \bar b$.

Part 2. Choose $h \in R \setminus \{0\}$ with $f = ah^p \in R$. Then $E^p(f) = E^p(a)$, and $df = h^pda \in \Omega_R(\log x) \cap E \cdot da$. By Lemma 11.33.2, part 1, $df = \mu\omega^{\log}_R$ with $\mu \in R$, $\mu \ne 0$. With $D = \{x_1, \dots, x_m\}$ the log Jacobian ideal is $J_D(f) = \mu(v_1, \dots, v_m, v_t)$. Some $v_i$ is a unit, so $J_D(f) = \mu R$ is principal, and we are in Case 1 of the proof of Theorem 4.4.16. It gives $t' = ux_i\prod_{l \ne i}x_l^{a_l}$ with $t' \notin E^p$ and $f \in E^p(t')$. So $E^p(t') = E^p(f) = E^p(a)$ (Exercise 1 of Section 11.29). The exponent of $x_i$ in $t'$ is $1$, so $t'$ is of type M.

Part 3 follows from parts 1 and 2. If $g$ and $g'$ are of type M, then $\mu(0)^{-1}\bar b = \mu'(0)^{-1}\bar b'$, so $\bar b' \in k^\times\bar b \cap \mathbb{F}_p^m = \mathbb{F}_p^\times\bar b$.

Part 4. If $\bar v_R \ne 0$, part 2 gives an element $g = x^bu$ of type M in $E^p(a)$, and $\bar b \in K_R \setminus \{0\}$ by Lemma 11.29.3, part 5. By part 1, $\bar v_R \in k^\times\bar b$. If $K_R = 0$, this is impossible, so $\bar v_R = 0$. $\square$

Part 4 explains Remark 11.29.7 in terms of forms: on a ring with $\Lambda_R = \Gamma_E$ the residue vector of each step of case D vanishes. For a wild field each good ring has $K_R \ne 0$ (Lemma 11.29.3, part 2), so part 4 does not exclude type M.

### Type T and the obstruction

**Proposition 11.33.5 (type T).** Let $R$ be a good ring with parameters $(x, t)$, and let $a \in E \setminus E^p$.

1. If $E^p(a)$ has an element of type T on $R$, then $\omega_R(0) \ne 0$.
2. If $w_t(0) \ne 0$, then the element $g$ of Theorem 11.33.3, part 2, with $n = m + 1$ is of type T on $R$, with the regular system of parameters $(x_1, \dots, x_m, g)$.
3. Let $g \in E^p(a) \cap (\mathfrak{m}_R \setminus \mathfrak{m}_R^2)$ have the class $\sum_i\alpha_i\bar x_i$, with no term in $\bar t$. Choose $i$ with $\alpha_i \ne 0$, and let $V_i = \sum_{j \ne i}\mathbb{Q}\nu(x_j)$. Then $E^p(a)$ has an element of type T on $R$ if one of these holds: (a) $\nu(g) \notin V_i$; (b) $\nu(t) \notin V_i$; (c) $\nu(x_i) < \nu(t)$; (d) there is $h \in \mathfrak{m}_R$ with $\nu(g - h^p) \notin V_i$, for example $h = x_i$ when $\nu(g) > p\nu(x_i)$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. The proof is elementary.

*Proof.* Part 1 is Theorem 11.33.3, part 1. Part 2: the class of $g$ has the coefficient $1$ at $\bar t$, so $(x_1, \dots, x_m, g)$ is a regular system of parameters, and the values of the $x_i$ span a space of dimension $m$.

Part 3. The family $(g, (x_j)_{j \ne i}, t)$ is a regular system of parameters, because the class of $g$ has the coefficient $\alpha_i \ne 0$ at $\bar x_i$. The values of the $x_j$ with $j \ne i$ span $V_i$, of dimension $m - 1$, and all values lie in $\mathbb{Q}\Gamma_E$, of dimension $m$. In case (a) or (b) the values span a space of dimension $m$, so $g$ is of type T. In case (c), $\nu(t + x_i) = \nu(x_i) \notin V_i$. The family $(g, (x_j)_{j \ne i}, t + x_i)$ is a regular system of parameters: modulo the classes $\bar x_j$ with $j \ne i$, the classes of $g$ and $t + x_i$ are $\alpha_i\bar x_i$ and $\bar t + \bar x_i$, with the determinant $\alpha_i \ne 0$. Its values span $V_i + \mathbb{Q}\nu(x_i)$, of dimension $m$. In case (d), $g - h^p \in E^p(a)$ has the same class as $g$, because $h^p \in \mathfrak{m}_R^2$, and (a) holds for it. If $\nu(g) > p\nu(x_i)$, then $\nu(g - x_i^p) = p\nu(x_i) \notin V_i$. $\square$

**Theorem 11.33.6 (obstruction in terms of the forms).** Let $E$ be in the Setting with a good ring, and let $a \in E \setminus E^p$.

1. The step $E(a^{1/p})/E$ is unobstructed if and only if there are a good ring $R$ of $E$ and parameters $(x, t)$ of $R$ with $\bar v_R \ne 0$ or $w_t(0) \ne 0$.
2. So the step is obstructed if and only if $\bar v_R = 0$ and $w_t(0) = 0$ for each good ring $R$ and each choice of its parameters. Then also, for each good ring $R$ with $\omega_R(0) \ne 0$ and each $g$ as in Proposition 11.33.5, part 3, all the conditions (a) to (d) fail.
3. If $\bar v_R = 0$ and $\omega_R(0) = 0$ for each good ring $R$ and each choice of its parameters, the step is obstructed.
4. In case D, let $R$ be a good ring with parameters $(x, t)$ such that $K_R = 0$. Then $E^p(a)$ has no element of type M on $R$ with these parameters, so the step is unobstructed on $R$ with these parameters only through type T.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. The proof uses only Theorems 11.33.3 and 11.33.4 and Proposition 11.33.5.

*Proof.* Part 1. If $\bar v_R \ne 0$, Theorem 11.33.4, part 2, gives an element of type M. If $w_t(0) \ne 0$, Proposition 11.33.5, part 2, gives an element of type T. Conversely, if $g$ is of type M on $R$ with parameters $(x, t)$, then $\bar v_R \ne 0$ by Theorem 11.33.4, part 1. Let $g$ be of type T on $R$, with a regular system of parameters $(g, y_2, \dots, y_{m+1})$ whose values span a space of dimension $m$. Choose $m$ elements of this family with linearly independent values as new parameters $x'$, and let $t'$ be the remaining element. Then $R$ with the parameters $(x', t')$ is a good ring. If $g$ is one of the $x'_i$, then $g = x'_i$ is of type M with $b = e_i$, and $\bar v_R \ne 0$ for these parameters. If $g = t'$, then $dg = dt'$, so $\omega_R$ is a unit times $dt'$ (Theorem 11.33.3, part 1), and $w_{t'}(0) \ne 0$.

Part 2 is part 1 and Proposition 11.33.5, part 3. Part 3 follows from Theorem 11.33.3, part 1, and Theorem 11.33.4, part 1, since an element of type T lies in $\mathfrak{m}_R \setminus \mathfrak{m}_R^2$. Part 4 is Theorem 11.33.4, part 4. $\square$

Part 1 replaces the existence of a generator, a condition on all elements of $E^p(a)$, by a condition on one form on each good ring. The quantifier over all good rings and all their parameters remains. Example 11.33.9 shows that one good ring with its natural parameters is not enough.

**Remark 11.33.7 (forms that are not enough, and the loss under blow-ups).** Two examples show the limits of these tests.

1. A principal log Jacobian ideal is not enough. In Example 4.4.21, $f = xy$ with $D = \{x\}$ has $J_D(f) = xR$, and Theorem 4.4.16 gives form (2). Let $R$ be a good ring with parameters $(x, t)$, and let $a = x_1t$. Then $\omega_R = t\,dx_1 + x_1\,dt$ has $\omega_R(0) = 0$. Here $x_1$ divides $w_t = x_1$ and $w_j = 0$ for $2 \le j \le m$, and no $x_i$ with $i \ge 2$ divides $w_1 = t$, so $c = e_1$ in Lemma 11.33.2, part 2. So $\omega^{\log}_R = t\,d\log x_1 + dt$, with $\bar v_R = 0$ and the unit coefficient $v_t = 1$. So $J_D(a) = x_1R$ is principal for $D = \{x_1, \dots, x_m\}$, but $E^p(a)$ has no element of type T on $R$ and no element of type M on $R$ with the parameters $(x, t)$, by Theorems 11.33.3 and 11.33.4. The condition of Theorem 11.33.6 is on $w_t$, not on $v_t$.
2. The tests are not monotone under blow-ups. Let $m \ge 2$, let $R$ have parameters $(x, t)$ with $\nu(t) \in V_1 = \sum_{j \ge 2}\mathbb{Q}\nu(x_j)$ and $\nu(x_1) > \nu(t)$, and let $a = x_1$. Then $x_1$ is of type M and of type T on $R$. Let $R'$ be the local ring of the blow-up of $(x_1, t)$ at the center of $\nu$, with parameters $(x'_1, x_2, \dots, x_m; t)$ and $x_1 = x'_1t$. The values $\nu(x'_1) = \nu(x_1) - \nu(t)$ and $\nu(x_2), \dots, \nu(x_m)$ are linearly independent, because $\nu(x_1) \notin V_1$ and $\nu(t) \in V_1$. So $R'$ is a good ring. On $R'$ the generator is $x_1 = x'_1t$, and part 1 applies: $E^p(a)$ has no element of type T on $R'$, and no element of type M on $R'$ with the parameters $(x'_1, x_2, \dots, x_m; t)$, although $R \subseteq R'$. The parameters matter here. Write $\nu(t) = \sum_{j \ge 2}q_j\nu(x_j)$, and choose $l \ge 2$ with $q_l \ne 0$. Then the values of $x'_1$, $t$ and the $x_j$ with $j \notin \{1, l\}$ span the same space as $\nu(x'_1), \nu(x_2), \dots, \nu(x_m)$, so $R'$ is also a good ring with these $m$ elements as $x$ and with $x_l$ as $t$. For these parameters $x_1 = x'_1t$ is of type M, with the exponent $1$ at $x'_1$. So on $R'$ the loss is a loss of type T and of type M for the parameters that the blow-up gives.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Lemma 4.4.18 and Corollary 4.4.19 give the transformation law of the log Jacobian ideal under such blow-ups.

So a test on one good ring with its given parameters cannot prove obstruction. A good ring that is finer than another one can lose the generator of type T, and the generator of type M for the parameters of the blow-up. Conversely, Example 11.33.9 below shows a step with no generator of type T on $R$ and none of type M for two choices of parameters of $R$, and with a generator of type T on a finer ring.

### The candidates in the field of Corollary 6.10.17

In this subsection $m = 3$, and $E$, $\Delta$, $s$, $\zeta$, $\tau$ and $R = k[s, x_2, x_3, \zeta]_{(s, x_2, x_3, \tau)}$ are as in Example 11.29.13, with the parameters $(s, x_2, x_3; \tau)$. The field $E$ rests on the claim Corollary 6.10.17. Let $F_1 = k(s, \zeta) = k(x_1, t)$ and $A_0 = k[s, \zeta]_{(s, \tau)}$. Recall $\nu(s) = 1/p$ and $\nu(\tau) \in \mathbb{Q} \cap (0, 1)$, and $1, \gamma_2, \gamma_3$ are linearly independent over $\mathbb{Q}$. For $e \in \mathbb{N}^2$ we write $x^e = x_2^{e_2}x_3^{e_3}$ and $w(e) = e_2\gamma_2 + e_3\gamma_3$.

**Proposition 11.33.8 (a family of unobstructed steps).** Let $F \subset \mathbb{N}^2$ be finite, let $f_e \in A_0$ for $e \in F$, and let
$$a = \sum_{e \in F}f_e\,x^{pe}.$$
Let $F' = \{e \in F : f_e \notin F_1^p\}$.

1. $a \notin E^p$ if and only if $F' \ne \emptyset$.
2. If $F' \ne \emptyset$, the step $E(a^{1/p})/E$ is in case D, given the claim Corollary 6.10.17.
3. Let $F' \ne \emptyset$, and let $e_0 \in F'$ be the element with the least $w(e_0)$. Assume that $(\partial_sf_{e_0}(0), \partial_\tau f_{e_0}(0)) \ne (0, 0)$. Then the step is unobstructed. Precisely, there is a good ring $R_1 \supseteq R$ of $E$ with parameters $(s, y_2, y_3; \tau)$, where $y_2, y_3$ are Laurent monomials in $x_2, x_3$, such that $g_1 = a'/x^{pe_0} - f_{e_0}(0)$, with $a' = \sum_{e \in F'}f_ex^{pe}$, is of type T on $R_1$. So $E'$ has the good ring $R_1[g_1^{1/p}]$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Its inputs are the claim Corollary 6.10.17 (through Example 11.29.13 and Lemma 11.29.12) and Lemma 3.50.2, whose cited input is [Ful93, Section 2.6].

*Proof.* Part 1. The field $E = F_1(x_2, x_3)$ is purely transcendental over $F_1$, and $E^p = F_1^p(x_2^p, x_3^p)$. We have $da = \sum_ex^{pe}(\partial_sf_e\,ds + \partial_\zeta f_e\,d\zeta)$, because $d(x^{pe}) = 0$. The monomials $x^{pe}$ with distinct $e$ are linearly independent over $F_1$, since $x_2^p, x_3^p$ are algebraically independent over $F_1$. So $da = 0$ if and only if $df_e = 0$ in $\Omega_{F_1/k}$ for each $e$, that is, $f_e \in F_1^p$ for each $e$. By (F1) of Section 4.4, $a \in E^p$ if and only if $da = 0$.

Part 2. The series $x_1 = y^1$ and $t$ have their supports in $\mathbb{Z}[1/p]$, so $s = 1/t$ and $\zeta = x_1t^p$ lie in the subfield $H_{\mathbb{Z}[1/p]}$ (Lemma 6.10.1, part 1), as in Example 11.29.14, part 2. So each $f_e \in k(s, \zeta)$ has its support in $\mathbb{Z}[1/p] = p\mathbb{Z}[1/p]$. The monomial $x^{pe}$ is $y^{pw(e)}$. So the support of $a$ lies in $p\mathbb{Z}[1/p] + p\mathbb{Z}\gamma_2 + p\mathbb{Z}\gamma_3 = p\Delta$, and Lemma 11.29.12 gives case D, given the claim $\Gamma_E = \Delta$ of Corollary 6.10.17.

Part 3. The values $w(e)$ for distinct $e$ are distinct, because $\gamma_2, \gamma_3$ are linearly independent, so $e_0$ is unique. The element $a - a'$ lies in $E^p$, so $E^p(a') = E^p(a)$. Apply Lemma 3.50.2 with $N = 2$, the map $w$, which is injective, so $\Lambda = 0$ and $q = 2$, and the finite set $S = \{e - e_0 : e \in F'\} \cup \{(1, 0), (0, 1)\}$, which has $w \ge 0$ on $S$ by the choice of $e_0$. It gives a basis $\beta_2, \beta_3$ of $\mathbb{Z}^2$ with $w(\beta_j) > 0$, and $e - e_0 = b_2(e)\beta_2 + b_3(e)\beta_3$ with $b(e) \in \mathbb{N}^2$ for each $e \in F'$, and $b(e) \ne 0$ for $e \ne e_0$. Put $y_j = x^{\beta_j}$. Then $x_2$ and $x_3$ are monomials in $y_2, y_3$ with exponents in $\mathbb{N}$, and $k(y_2, y_3) = k(x_2, x_3)$. Let $R_1 = k[s, y_2, y_3, \zeta]_{(s, y_2, y_3, \tau)}$. It is a regular local ring of dimension $4$, essentially of finite type over $k$, with fraction field $E$. We have $\nu(y_j) = w(\beta_j) > 0$, so $k[s, y_2, y_3, \zeta] \subseteq \mathcal{O}_\nu$ and $\nu$ dominates $R_1$. The values $w(\beta_2), w(\beta_3)$ span $\mathbb{Q}\gamma_2 + \mathbb{Q}\gamma_3$, so $1/p, w(\beta_2), w(\beta_3)$ are linearly independent, and $R_1$ is a good ring with the parameters $(s, y_2, y_3; \tau)$. It contains $R$, because $x_2, x_3 \in k[y_2, y_3]$ and $\mathfrak{m}_\nu \cap R = \mathfrak{m}_R$.

Let $g = a'/x^{pe_0} = f_{e_0} + \sum_{e \in F', e \ne e_0}f_e\,y^{pb(e)}$. It lies in $R_1$, and $g \in E^p(a) \setminus E^p$, because $x^{pe_0} \in E^p$ and $a' \notin E^p$. The constant $f_{e_0}(0)$ lies in $k = k^p$, so $g_1 = g - f_{e_0}(0)$ is a generator, and $g_1 \in \mathfrak{m}_{R_1}$. Modulo $\mathfrak{m}_{R_1}^2$ each $y^{pb(e)}$ with $b(e) \ne 0$ vanishes, and $f_{e_0} - f_{e_0}(0) \equiv \partial_sf_{e_0}(0)s + \partial_\tau f_{e_0}(0)\tau$. So the class of $g_1$ is $\partial_sf_{e_0}(0)\bar s + \partial_\tau f_{e_0}(0)\bar\tau \ne 0$. If $\partial_\tau f_{e_0}(0) \ne 0$, then $(s, y_2, y_3, g_1)$ is a regular system of parameters whose first three values are independent, so $g_1$ is of type T. Otherwise $\partial_sf_{e_0}(0) \ne 0$. Then Proposition 11.33.5, part 3 (b), with $i$ the index of $s$, applies: $V_s = \mathbb{Q}\gamma_2 + \mathbb{Q}\gamma_3$, and $\nu(\tau) \in \mathbb{Q} \setminus \{0\}$ is not in $V_s$. So $(g_1, y_2, y_3, \tau)$ is a regular system of parameters with values that span a space of dimension $3$, and $g_1$ is of type T. Lemma 11.29.5 gives the good ring $R_1[g_1^{1/p}]$ of $E(g_1^{1/p}) = E'$. $\square$

The condition in part 3 is of first order in $f_{e_0}$. It fails, for example, for $f_{e_0} = s^2$ with $p$ odd. Then the step can still be unobstructed through a different element of $E^p(a)$, as Example 11.33.10 shows, but we do not have a general statement. Corollary 11.27.4 gives a good ring above each of these steps, given its claims. Proposition 11.33.8 gives an explicit one, with the claim Corollary 6.10.17 as the only claim.

**Example 11.33.9 (a step that needs a finer ring).** Let $a = s\,x_2^p + \tau\,x_3^p$. Here $F' = \{(1, 0), (0, 1)\}$, because $s, \tau \notin F_1^p$, so $a \notin E^p$, and the step is in case D (Proposition 11.33.8, part 2).

1. On $R$, $da = x_2^p\,ds + x_3^p\,d\tau$, and $\omega_R = da$, because $x_2^p$ and $x_3^p$ are coprime. So $\omega_R(0) = 0$. In the log basis $\omega_R = sx_2^p\,d\log s + x_3^p\,d\tau$, and no $x_i$ divides both $sx_2^p$ and $x_3^p$, so $\omega^{\log}_R = \omega_R$ and $\bar v_R = 0$. Among the elements $s, x_2, x_3, \tau$, the only other choice of three parameters with independent values is $(x_2, x_3, \tau; s)$, because $\nu(s)$ and $\nu(\tau)$ are both rational. For it $\omega^{\log}_R = \tau x_3^p\,d\log\tau + x_2^p\,ds$, again with $\bar v_R = 0$ and $w_s(0) = 0$. By Theorems 11.33.3 and 11.33.4, $E^p(a)$ has no element of type T on $R$, and no element of type M on $R$ for these two choices of parameters. We have not checked the other regular systems of parameters of $R$.
2. Corollary 11.29.9 does not apply with the ring $R$ and either of these two choices of parameters. Its field $F_1$ is generated over $k$ by two or three of the elements $s, x_2, x_3, \tau$. Let $h \in F_1 \setminus E^p$ with $dh = \lambda\,da$ and $\lambda \in E$. Then $\lambda \ne 0$, and $da$ has nonzero coefficients at $ds$ and at $d\tau$ in the $p$-basis $(s, x_2, x_3, \tau)$. So $F_1$ contains $s$ and $\tau$, since otherwise $dh$ has no term at $ds$ or no term at $d\tau$. Then $F_1$ is $k(s, \tau)$, $k(s, x_2, \tau)$ or $k(s, x_3, \tau)$, and $\partial_sh/\partial_\tau h = (x_2/x_3)^p$ lies in $F_1$, because the derivations $\partial_s, \partial_\tau$ map $F_1$ into $F_1$. This is false, because $x_2, x_3$ are algebraically independent over $k(s, \tau)$.
3. Let $\gamma_3 > \gamma_2$. Then $e_0 = (1, 0)$, and the chart of Proposition 11.33.8 is $y_2 = x_2$, $y_3 = x_3/x_2$. On $R_1 = k[s, x_2, y_3, \zeta]_{(s, x_2, y_3, \tau)}$ the generator $g = a/x_2^p = s + \tau y_3^p$ has the class $\bar s$, and it is of type T through Proposition 11.33.5, part 3 (b). So $E'$ has the good ring $R_1[g^{1/p}]$ with the parameters $(x_2, y_3, \tau; g^{1/p})$.
4. Let $\gamma_2 > \gamma_3$. Then $e_0 = (0, 1)$, the chart is $y_2 = x_2/x_3$, $y_3 = x_3$, and $g = a/x_3^p = \tau + sy_2^p$. Its coefficient at $d\tau$ is $1$, so $\omega_{R_1} = dg$ and $w_\tau(0) = 1$ (Exercise 5). The class of $g$ is $\bar\tau$, so $(s, y_2, y_3, g)$ is a regular system of parameters, and $g$ is of type T, as in the proof of Proposition 11.33.5, part 2.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. The input is the claim Corollary 6.10.17. The computations are checked by a script (see the notes).

So a step can have no generator of type T on a given good ring, and no generator of type M for two choices of its parameters, and be unobstructed on a finer good ring. We do not know if the step is unobstructed on $R$ with some other regular system of parameters. Together with Remark 11.33.7, part 2, this shows that neither direction of a blow-up keeps the tests on a ring with its given parameters.

**Example 11.33.10 (a square, and the earlier examples).** Let $p$ be odd.

1. Let $a = (s + \tau x_2^p)^2 = s^2 + 2s\tau x_2^p + \tau^2x_2^{2p}$. It is in the family of Proposition 11.33.8 with $(0, 0) \in F'$, so it is in case D, and $e_0 = (0, 0)$ with $f_{e_0} = s^2$. Then $da = 2(s + \tau x_2^p)(ds + x_2^p\,d\tau)$, so $\omega_R = ds + x_2^p\,d\tau$ and $\omega_R(0) = (1, 0, 0, 0)$. Theorem 11.33.3, part 2, with $n$ the index of $s$, has $D_\tau = \partial_\tau - x_2^p\partial_s$ and $D_{x_2} = \partial_{x_2}$, $D_{x_3} = \partial_{x_3}$. Then $T_\tau(s) = s - \tau D_\tau(s) = s + \tau x_2^p$, because $D_\tau^2(s) = 0$, and the other maps $T_j$ do not change it. So the theorem finds the generator $s + \tau x_2^p$, with the class $\bar s$. It is of type T on $R$ by Proposition 11.33.5, part 3 (b), since $\nu(\tau) \notin \mathbb{Q}\gamma_2 + \mathbb{Q}\gamma_3$. Here $f_{e_0} = s^2$ has no linear part, so Proposition 11.33.8, part 3, does not apply, and the regular criterion does.
2. In Example 11.29.14 the saturated log form of $g = s(1 + \zeta s^px_2^px_3^p)$ has $\bar v_R = (1, 0, 0) = e_1$, and $K_R = \mathbb{F}_pe_1$, as Theorem 11.33.4, part 4, requires.
3. In Example 11.29.16 the generators $s$ and $\tau$ have $\omega_R = ds$ and $\omega_R = d\tau$. The first one has $\omega^{\log}_R = d\log s$ and $\bar v_R = e_1$, and the second one has $w_\tau(0) = 1$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Part 1 is elementary; parts 2 and 3 rest on the claim Corollary 6.10.17 through Example 11.29.13.

**Remark 11.33.11 (small $m$, ties and Section 11.31).**

1. For $m = 1$, an element of $\mathfrak{m}_R \setminus \mathfrak{m}_R^2$ is of type T, because the values of a regular system of parameters are positive and span a space of dimension $1$. So by Theorem 11.33.3 a step with $m = 1$ is unobstructed on $R$ if and only if $\omega_R(0) \ne 0$ or $\bar v_R \ne 0$. For $m \le 2$, Theorem 11.8.8, part 2, already gives a good ring of $E'$, through Theorem 3.48.7. We do not know if each step with $m \le 2$ is unobstructed. So obstruction is a property of the method, and not known to be a property of the field.
2. Ties (Definition 6.16.9) are a condition on the distances of an element to a subfield in a complete field. We found no link between ties and the forms $\omega_R$, and we do not use them.
3. Theorem 11.31.6 and Corollary 11.31.7 move M along the ramified radical and Artin-Schreier steps, and so reduce the steps of Target T7 to the steps of case D. They do not apply to a step of case D, which is immediate and purely inseparable.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

### The open problem

**Problem 11.33.12 (the forms on all good rings).** Let $(E, \nu)$ and $a$ be as in Problem 11.29.17, with no assumption of obstruction: $E$ is a wild field of the Setting with $m = 3$ and a good ring, and the step $E' = E(a^{1/p})$ is in case D, with $d(E') = 4$. Is there a good ring $R$ of $E$ with parameters $(x, t)$ such that $\bar v_R \ne 0$ or $w_t(0) \ne 0$?

Status: open. This statement is not in Lean.

By Theorem 11.33.6, part 1, a positive answer for a step is the same as the statement that the step is unobstructed, and then Theorem 11.29.6 gives a good ring of $E'$. So Problem 11.33.12 is a restatement, in terms of the forms, of the question whether an obstructed step exists. A positive answer for all such steps shows that no obstructed step exists, so it solves Problem 11.29.17. A negative answer for one step gives an obstructed step, and an obstructed step can still have a good ring above. Problem 11.29.17 is solved by Theorem 7.14.1, part 1, with Theorem 5.1.1 for the tame fields (see Problem 11.29.17). So Problem 11.33.12 is not smaller than Problem 11.29.17. It is at least as hard. This section does not make the smallest open statement of Sections 11.28 and 11.29 smaller. Problem 11.33.12 is a form of foliated log monomialization (Definition 4.4.9) in which the model must be a good ring, and the first integral must be of form (1) of Theorem 4.4.16 with $D = \{x_1, \dots, x_m\}$, or of form (3) and of type T. Remark 11.33.7, part 1, shows that form (2) is not enough on the same ring with the same parameters, and Corollary 11.35.4 shows that it is enough after one toric chart. Theorem 6.14.6 and Problem 6.14.9 are the analogue in a complete field.

### What we know about the obstructed step

1. We do not know if each step of case D with $m = 3$ and $d(E') = 4$ is unobstructed. By Theorem 11.33.6 this question is Problem 11.33.12.
2. The natural candidates in the field of Corollary 6.10.17 are the steps of Proposition 11.33.8. Under a condition of first order they are unobstructed, and so are the steps of Examples 11.33.9 and 11.33.10. We found no step in this field that we can show to be obstructed, and no step that resists all the charts we tried.
3. We found no invariant of $(E, a)$ that forces obstruction. The forms give tests on one good ring with given parameters, and these tests are not monotone under blow-ups in either direction (Remark 11.33.7 and Example 11.33.9). Theorem 11.33.4, part 4, gives a necessary condition for type M on one ring, $K_R \ne 0$, and this condition always holds for a wild field.

### Exercises

1. Let $R$ be a good ring with parameters $(x_1, x_2; t)$, let $f = x_1x_2^eu + h^p$ with $u \in R^\times$, $h \in R$ and $e \ge 0$, and let $a = f$. Show that $\bar v_R \in k^\times(1, \bar e)$. Hint: $x_1x_2^eu \in E^p(f)$.
2. Let $R$ be a good ring and $h \in \mathfrak{m}_R$. Show that the class of $h$ in $\mathfrak{m}_R/\mathfrak{m}_R^2$ is $\sum_j\partial_jh(0)\bar z_j$, and that $dh \in \mathfrak{m}_R\Omega_R$ if $h \in \mathfrak{m}_R^2$.
3. In Example 11.33.10, part 1, compute $D_\tau^c(s)$ for $c \ge 1$ and check that $T_\tau(s) = s + \tau x_2^p$ and $D_\tau(s + \tau x_2^p) = 0$.
4. Let $m = 1$. Show that each $g \in \mathfrak{m}_R \setminus \mathfrak{m}_R^2$ is of type T on $R$.
5. In Example 11.33.9 with $\gamma_2 > \gamma_3$, show that $a/x_3^p = \tau + s(x_2/x_3)^p$, and compute $\omega_{R_1}$ on the ring $R_1$ of the chart.
6. Let $g = x^bu$ and $g' = x^{b'}u'$ be elements of type M in $E^p(a)$ on the same good ring. Show that $\bar b' \in \mathbb{F}_p^\times\bar b$. Give an example with $b' \ne b$.

### What this section does not prove

- It does not solve Problem 11.29.17. Problem 11.29.17 is solved by Theorem 7.14.1, part 1, with Theorem 5.1.1 for the tame fields (see Problem 11.29.17). Problem 11.9.9 is solved by Theorem 7.14.1, part 1 (see Problem 11.9.9). It does not prove that obstructed steps exist, and it does not prove that they do not exist. Problem 11.33.12 is a restatement, not a smaller problem.
- It gives no invariant of the pair $(E, a)$ that forces obstruction. Theorem 11.33.6 is a statement about all good rings at once, and its tests on one ring are not monotone under blow-ups.
- It does not decide if the step of Example 11.33.9 is unobstructed on the ring $R$ of Example 11.29.13 with some regular system of parameters other than the two that the example checks. Type T is excluded on $R$, but type M depends on the parameters (Remark 11.33.7, part 2).
- It does not decide all steps over the field of Corollary 6.10.17 by the method. Proposition 11.33.8 needs a condition of first order. Corollary 11.27.4 gives a good ring above each step over this field, given its claims, so the examples are not new cases of the property M or of local uniformization.
- It gives no new case of local uniformization in the literature sense. [Tem13] gives local uniformization after a purely inseparable extension, and [KK05] needs the defect to be trivial. The results here are about the method of good rings: they produce good rings, and they say when the criterion of Theorem 11.29.6 applies.
- The examples rest on Corollary 6.10.17, which is a claim with a written proof.
- It does not use ties (Definition 6.16.9) or the results of Section 11.31.

### Status

Definition 11.33.1 is a definition of this project. Lemma 11.33.2, Theorems 11.33.3, 11.33.4 and 11.33.6, Propositions 11.33.5 and 11.33.8, Remark 11.33.7, Examples 11.33.9 and 11.33.10 and Remark 11.33.11 are results of this project, not in a journal. No outside referee has read these proofs. Theorem 11.33.3, part 2, and Theorem 11.33.4, part 2, are special cases of Theorem 4.4.16, which is Temkin's [Tem13]. The new parts are the link with the lattice and the kernel $K_R$ of Section 11.29, the values in Proposition 11.33.5, the equivalence of Theorem 11.33.6 and the examples. Proposition 11.33.8 and Examples 11.33.9 and 11.33.10 use the claim Corollary 6.10.17. Problem 11.33.12 is open. Problem 11.29.17 is solved by Theorem 7.14.1, part 1, with Theorem 5.1.1 for the tame fields (see Problem 11.29.17). None of these statements is in Lean.

### Notes and references

The saturated form is the form $\omega$ of the proof of Theorem 4.4.16, from Temkin's log Jacobian criterion [Tem13], on a good ring. Its use here is to read off the types of Definition 11.29.2. The ring $R$ is a unique factorization domain by the theorem of Auslander and Buchsbaum [Mat, Theorem 20.3], and Lemma 4.4.1 gives the bases of $\Omega_R$ and $\operatorname{Der}_k(R)$. The toric chart of Proposition 11.33.8 is Lemma 3.50.2, with input from [Ful93, Section 2.6]. [KK05] gives local uniformization for the fields with no defect, and [Tem13] gives it after a purely inseparable extension.

The script `scratch/the-obstructed-step-of-case-d_check.py` of the project checks, for $p \in \{2, 3, 5, 7\}$ over $\mathbb{F}_p$: the construction of Theorem 11.33.3, part 2, on random elements of $\mathbb{F}_p[[z_1, \dots, z_n]]$ with $n = 3, 4$, truncated at a fixed degree (the $D_j$ commute, $D_j^p = 0$ on the coordinates, the $D_j$ kill $g$, $dg$ is parallel to $df$, and the class of $g$); the projectors of Lemma 4.4.14 for $D = x\partial_x - cy\partial_y$; the residue ratio of Exercise 1; the forms and the charts of Examples 11.33.9 and 11.33.10; the residue vector of Example 11.29.14; the forms of Remark 11.33.7, part 2; and an instance of Proposition 11.33.8.
