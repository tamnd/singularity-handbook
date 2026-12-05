---
title: Case (R) for every b
nodes: [SG000000BV, SG000000CC, SG000000CD, SG000000CE, SG0000001J]
sources: [Ful93, Kol07, Mat, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Case (R) for every b

Section 12.16 studies the test case (R). Let $k$ be a field of characteristic $p \ge 7$, let $F = z^p + (w^2 - y^3)^2 + x w^5$ on $\mathbb{A}^4_k$ with the coordinates $x, y, w, z$, let $H = V(F)$, and let $I = (F, x^a y^b)$ with $a, b \ge 1$. Section 12.22 proves the strong form of K1 for $(\mathbb{A}^4_k, I)$ for every $b \ge 8$ (Theorem 12.22.36). Its sequences use product centers $\mathbb{A}^1_x \times C$. Section 12.24 shows that product centers cannot give $b \le 7$ when $p \ge 11$ (Theorem 12.24.3). For $p = 7$, Section 12.16 proves $b = 7$, and $b = 6$ with $a \le 30$. The cases $b \le 5$, and $b = 6$ with $a \ge 31$, stay open there.

In this section we prove the strong form of K1 for $(\mathbb{A}^4_k, I)$ for every prime $p \ge 7$, every $a \ge 1$ and every $b \ge 1$ (Theorem 12.25.18 and Corollary 12.25.19). The centers are orbit closures in two toric structures. In general they are not products. The proof has two stages. In Stage M we principalize the monomial ideal $J_b = (x^a y^b, z^p, w^4, y^6, x w^5)$ on $\mathbb{A}^4$ by star subdivisions. After Stage M the divisor $H$ is regular at the points that matter, except on the orbits of cones in the hyperplane $P = \{2 v_w = 3 v_y\}$, where the face of $F$ is the square $(w^2 - y^3)^2$ (Lemma 12.25.10). Near these orbits the character $\beta = w^2 / y^3$ is a unit. In a second toric structure, with the coordinates $x$, $u = y^2 / w$, $t = z / y$ and $\delta = \beta - 1$, the pair becomes the model $h$ of Lemma 12.25.12, and its faces are non-degenerate off $\delta = -1$ (Lemma 12.25.14). In Stage β we principalize a second monomial ideal $J'$ in this structure. The two sequences of star subdivisions exist by the principalization of monomial ideals of Kollár [Kol07, Theorem 68], which is a theorem in characteristic 0. We transfer it to fans (Theorem 12.25.7), and fans do not depend on the field. No product center is used.

We say which parts are proved by hand and which parts use a computer. All the proofs in this section are by hand. The only result that we cite and do not prove is Theorem 12.25.6 of Kollár, through Theorem 12.25.7, and Theorem 12.16.14, through Lemma 12.16.68. No item depends on a computer. The computer runs of Remark 12.25.22 give explicit sequences for many triples $(p, a, b)$. For these triples the theorem does not need [Kol07]. Two referees checked the conclusion of Theorem 12.25.18 on these sequences with Singular.

First we show why the results for large $b$ do not give the small $b$.

**Example 12.25.1 (multiplicities matter).** On $\mathbb{A}^2_k$ with the coordinates $s, t$, the ideal $(s^2, (st)^2) = (s^2)$ is invertible, but the ideal $(s^2, st) = s \cdot (s, t)$ is not invertible at the origin. So an ideal $(f, g^c)$ can be invertible for a large $c$ and not invertible for a smaller $c$. In the same way, a sequence of blowups that principalizes $(F, x^a y^b)$ for $b \ge 8$ does not in general principalize $(F, x^a y^b)$ for $b \le 7$.

Lean: none.

Status: proved here.

*Proof.* $(st)^2 = s^2 t^2 \in (s^2)$. The ideal $(s, t)$ is the maximal ideal of the origin, and it is not principal there, because it needs two generators. The factor $s$ is a nonzerodivisor, so $s \cdot (s, t)$ is not principal at the origin. $\square$

### Conventions

We use "K1 holds in the strong form" as in Section 12.16, that is, the strong form $\mathrm{Princ}_4$ of Definition 12.8.1. We keep the notation of Section 12.16: $X = V(x)$, $Y = V(y)$, $D := H$ and $G := aX + bY$, so that $I = \mathcal{O}(-D) + \mathcal{O}(-G)$. We use the two-sided bookkeeping of Lemma 12.16.68. The polynomial $F$ is irreducible over every field: it has degree 1 in $x$, and its coefficients $w^5$ and $z^p + (w^2 - y^3)^2$ have no common factor, because $w$ does not divide the second one. No coordinate divides $F$. The coefficient of $w^2 y^3$ in $F$ is $-2$, which is not 0 because $p \ne 2$.

*Toric notation.* Let $N$ be a lattice of rank $n$ with the dual lattice $M$, and let $\Sigma$ be a fan in $N_{\mathbb{R}}$. The support of $\Sigma$ can be smaller than $N_{\mathbb{R}}$. We write $X_\Sigma$ for its toric variety over $k$, $T_N$ for the torus, $\chi^m$ for the character of $m \in M$, $O_\tau$ for the orbit of a cone $\tau$, $V(\tau)$ for its closure, and $E_\rho = V(\rho)$ for the toric divisor of a ray $\rho$. We identify a ray with its primitive vector. The fan is regular if the rays of each cone are part of a basis of $N$. The star subdivision of $\Sigma$ at a cone $\tau$ replaces each cone $\sigma \supseteq \tau$ by the cones spanned by $\rho_\tau$ and a face of $\sigma$ that does not contain $\tau$, where $\rho_\tau$ is the sum of the rays of $\tau$. A character $\chi^m$ is regular on $X_\Sigma$ if and only if $\langle \rho, m \rangle \ge 0$ for each ray $\rho$ of $\Sigma$. We cite [CLS] as in the entry [Ful93] of Section 12.16.

*Charts.* Let $\tau$ be a cone of a regular fan, with the rays $\rho_1, \dots, \rho_r$. Complete them to a basis $\rho_1, \dots, \rho_n$ of $N$, let $m_1, \dots, m_n$ be the dual basis, and put $T_i = \chi^{m_i}$. Then
$$U_\tau = \operatorname{Spec} k[T_1, \dots, T_r, T_{r+1}^{\pm 1}, \dots, T_n^{\pm 1}] \cong \mathbb{A}^r \times \mathbb{G}_m^{n - r}, \qquad \chi^m = \prod_{i = 1}^n T_i^{\langle \rho_i, m \rangle}.$$
In $U_\tau$ the orbit $O_\tau$ is $V(T_1, \dots, T_r)$, and $E_{\rho_i} \cap U_\tau = V(T_i)$ for $i \le r$. By the orbit-cone correspondence [CLS, Theorem 3.2.6], a toric divisor $E_\rho$ contains $O_\tau$ if and only if $\rho$ is a ray of $\tau$, and $V(\gamma)$ meets $U_\tau$ if and only if $\gamma$ is a face of $\tau$.

*Linear on a cone.* Let $m_1, \dots, m_s \in M$, and put $\mu(v) = \min_j \langle v, m_j \rangle$. We say that $\mu$ is *linear on* a cone $\tau$ if one $m_j$ has $\langle \rho, m_j \rangle = \mu(\rho)$ at each ray $\rho$ of $\tau$. Then $\langle v, m_j \rangle = \mu(v)$ for every $v \in \tau$. Indeed, write $v = \sum_\rho \lambda_\rho \rho$ with $\lambda_\rho \ge 0$. Then $\mu(v) \ge \sum_\rho \lambda_\rho \mu(\rho) = \langle v, m_j \rangle \ge \mu(v)$, because $\mu$ is a minimum of linear functions. We always use a fixed list of generators.

*Singular zeros.* Let $k$ be algebraically closed. A *singular zero* of a Laurent polynomial $f \in k[M]$ on $T_N$ is a point of $T_N(k)$ at which $f$ and its partial derivatives in the coordinates of a basis of $M$ vanish. This does not depend on the basis. We call $f$ *non-degenerate* if it has no singular zero on $T_N$.

### The setup and Kollár's theorem

**Definition 12.25.2 (the two-sided toric class).** Let $p \ge 7$ be prime, and let $a, b \ge 1$. Let $N = \mathbb{Z}^4$, with the entries $v = (v_x, v_y, v_w, v_z)$ in the order of the coordinates $x, y, w, z$, and let $\Sigma_0$ be the fan of the orthant, so that $X_{\Sigma_0} = \mathbb{A}^4_k$. Put
$$\operatorname{val}(v) = \min(p v_z, \, 4 v_w, \, 3 v_y + 2 v_w, \, 6 v_y, \, v_x + 5 v_w), \qquad \varphi_b(v) = a v_x + b v_y - \operatorname{val}(v),$$
$$J_b = (x^a y^b, \, z^p, \, w^4, \, y^6, \, x w^5), \qquad \mu_b(v) = \min(a v_x + b v_y, \, p v_z, \, 4 v_w, \, 6 v_y, \, v_x + 5 v_w).$$

1. A ray $\rho$ is *G-side* if $\varphi_b(\rho) > 0$, and *D-side* if $\varphi_b(\rho) < 0$.
2. A fan $\Sigma$ is *reached* if there are fans $\Sigma_0, \Sigma_1, \dots, \Sigma_r = \Sigma$, where $\Sigma_{i+1}$ is the star subdivision of $\Sigma_i$ at a cone $\tau_i$ with $\dim \tau_i \ge 2$, such that the blowups of $X_{\Sigma_i}$ along $V(\tau_i)$ form a sequence of Lemma 12.16.68 for $U = \mathbb{A}^4_k$, $D := H$ and $G := aX + bY$. We write $(D_\Sigma, G_\Sigma)$ for the pair of Lemma 12.16.68 on $X_\Sigma$.
3. For a cone $\tau$ of $\Sigma$, $M(\tau)$ and $f_\tau$ are as in the paragraph before Lemma 12.16.70, for $h = F$. Put $\mathrm{DEG} = \{w^4, w^2 y^3, y^6\}$, so that the terms of $F$ with the monomials in $\mathrm{DEG}$ add up to $(w^2 - y^3)^2$. Let $P = \{v : 2 v_w = 3 v_y\}$.

Lean: none.

The weight of $w^2 y^3$ is the mean of the weights of $w^4$ and $y^6$. So $3 v_y + 2 v_w \ge \min(6 v_y, 4 v_w)$, and $\mu_b = \min(a v_x + b v_y, \operatorname{val})$. For the rays of $\Sigma_0$ we have $\varphi_b(e_x) = a$, $\varphi_b(e_y) = b$ and $\varphi_b(e_w) = \varphi_b(e_z) = 0$. By Lemma 12.16.70, part 4, a reached fan is regular, and the blowup of $X_{\Sigma_i}$ along $V(\tau_i)$ is $X_{\Sigma_{i+1}}$.

The next lemma is Lemma 12.16.70 for a regular fan of any support and a Laurent polynomial. Part 4 uses a point of the torus that the proof of Lemma 12.16.70, part 3, uses implicitly, and we need this point in Lemma 12.25.15.

**Lemma 12.25.3 (orbit closures in the charts of a regular fan).** Let $k$ be a field, let $\Sigma$ be a regular fan in $N_{\mathbb{R}}$, and let $h = \sum_m c_m \chi^m \in k[M]$ be a nonzero Laurent polynomial. For a ray $\rho$ put $\operatorname{val}_h(\rho) = \min \langle \rho, m \rangle$ over the $m$ with $c_m \ne 0$. Let $H_\Sigma$ be the closure in $X_\Sigma$ of $V(h) \cap T_N$. For a cone $\tau$ let $M(\tau)$ be the set of the monomials $\chi^m$ of $h$ with $\langle \rho, m \rangle = \operatorname{val}_h(\rho)$ at each ray $\rho$ of $\tau$, and let $f_\tau$ be the sum of the terms of $h$ with the monomials in $M(\tau)$.

1. In the chart of a cone $\sigma$ with the rays $\rho_1, \dots, \rho_r$, $h = \big( \prod_{i \le r} T_i^{\operatorname{val}_h(\rho_i)} \big) h_\sigma$, where $h_\sigma \in \mathcal{O}(U_\sigma)$ is divisible by no $T_i$ with $i \le r$, and $H_\Sigma \cap U_\sigma = V(h_\sigma)$. So $\operatorname{div} h = \overline{\operatorname{div}(h)|_{T_N}} + \sum_\rho \operatorname{val}_h(\rho) E_\rho$, where the bar is the closure in $X_\Sigma$, and the support of the first term is $H_\Sigma$.
2. $V(\tau) \subseteq H_\Sigma$ if and only if $M(\tau)$ is empty.
3. Let $\Sigma'$ be a fan obtained from $\Sigma$ by star subdivisions, let $\tau \in \Sigma'$, and let $\gamma$ be the smallest cone of $\Sigma$ that contains $\tau$. Then the toric morphism $X_{\Sigma'} \to X_\Sigma$ maps $V(\tau)$ into $V(\gamma)$.
4. Let $k$ be algebraically closed, let $q$ be a closed point of $O_\tau \cap H_\Sigma$, and use the coordinates of $U_\tau$. Let $q^\circ \in T_N(k)$ be the point with $T_i(q^\circ) = 1$ for $i \le r$ and $T_j(q^\circ) = T_j(q)$ for $j > r$. If $q^\circ$ is not a singular zero of $f_\tau$, then $H_\Sigma$ is regular at $q$. In particular this holds if $f_\tau$ is non-degenerate.
5. Let $\dim \tau \ge 2$. Then $V(\tau)$ is closed, irreducible and regular, of codimension $\dim \tau$. The blowup of $X_\Sigma$ along $V(\tau)$ is $X_{\Sigma^*}$, where $\Sigma^*$ is the star subdivision at $\tau$, and the exceptional divisor is $E_{\rho_\tau}$.
6. If $M(\tau) \ne \emptyset$ and $\omega$ is in the relative interior of $\tau$, then $f_\tau$ is the sum of the terms of $h$ of minimal $\omega$-weight $\langle \omega, m \rangle$.

Lean: none.

Status: proved here, given [CLS, Theorem 3.2.6] and [CLS, Lemma 3.3.21].

*Proof.* Part 1. Write $\chi^m = \prod_i T_i^{\langle \rho_i, m \rangle}$ in the chart of $\sigma$. Put $h_\sigma = \sum_m c_m \prod_{i \le r} T_i^{\langle \rho_i, m \rangle - \operatorname{val}_h(\rho_i)} \prod_{j > r} T_j^{\langle \rho_j, m \rangle}$. The exponents of the $T_i$ with $i \le r$ are at least 0, so $h_\sigma \in \mathcal{O}(U_\sigma)$. Different $m$ give different monomials, because the $\rho_i$ form a basis. A term with $\langle \rho_i, m \rangle = \operatorname{val}_h(\rho_i)$ has the exponent 0 in $T_i$, so $T_i$ does not divide $h_\sigma$. The ring $\mathcal{O}(U_\sigma)$ is factorial and $T_i$ is prime in it, so no component of $V(h_\sigma)$ lies in $V(T_i)$. So each component of $V(h_\sigma)$ meets $T_N = U_\sigma \setminus \bigcup_{i \le r} V(T_i)$, and $V(h_\sigma)$ is the closure in $U_\sigma$ of $V(h_\sigma) \cap T_N = V(h) \cap T_N$. The order of $h$ along $E_{\rho_i}$ is $\operatorname{val}_h(\rho_i)$. The charts cover $X_\Sigma$.

Part 2. The proof of Lemma 12.16.70, part 1, applies in the chart of $\tau$: modulo the prime ideal $(T_i : i \le r)$ exactly the terms with the monomials in $M(\tau)$ survive, and they stay different monomials. It does not use that $k$ is algebraically closed.

Part 3. The identity of $N$ maps each cone of $\Sigma'$ into a cone of $\Sigma$, and this gives the toric morphism. By [CLS, Lemma 3.3.21] it maps $O_\tau$ into $O_\gamma$, so it maps $V(\tau)$ into $V(\gamma)$.

Part 4. Let $g = \sum_{\chi^m \in M(\tau)} c_m \prod_{j > r} T_j^{\langle \rho_j, m \rangle}$. It involves only the $T_j$ with $j > r$, and $h_\tau - g$ lies in the ideal $Q = (T_1, \dots, T_r)$. On $T_N$ we have $f_\tau = \lambda g$ with $\lambda = \prod_{i \le r} T_i^{\operatorname{val}_h(\rho_i)}$, and $\lambda(q^\circ) = 1$. Since $q \in V(Q)$ and $q \in H_\Sigma$, we get $g(q^\circ) = g(q) = h_\tau(q) = 0$, so $f_\tau(q^\circ) = 0$. By hypothesis some derivative of $f_\tau$ does not vanish at $q^\circ$. At a zero of $g$ we have $d f_\tau = \lambda \, dg$, so $dg(q^\circ) \ne 0$. Since $g$ does not involve $T_1, \dots, T_r$, there is a $j > r$ with $\partial g / \partial T_j (q^\circ) \ne 0$. This derivative involves only the $T_l$ with $l > r$, so $\partial g / \partial T_j (q) \ne 0$. The derivation $\partial / \partial T_j$ maps $Q$ into $Q$, so $\partial h_\tau / \partial T_j (q) = \partial g / \partial T_j (q) \ne 0$. The maximal ideal of $q$ is generated by $T_1, \dots, T_r$ and the $T_l - T_l(q)$ with $l > r$, and the image of $h_\tau$ in $\mathfrak{m}_q / \mathfrak{m}_q^2$ has the nonzero coefficient $\partial h_\tau / \partial T_j (q)$ at $T_j - T_j(q)$. So $h_\tau$ is part of a regular system of parameters at $q$, and $V(h_\tau) = H_\Sigma \cap U_\tau$ is regular at $q$ [Mat, Theorem 14.2]. If $f_\tau$ is non-degenerate, then no point of $T_N$ is a singular zero, and in particular $q^\circ$ is not one.

Part 5. In the chart of a cone $\sigma \supseteq \tau$, $V(\tau) \cap U_\sigma$ is a coordinate subspace of $\mathbb{A}^{\dim \sigma} \times \mathbb{G}_m^{n - \dim \sigma}$, so it is regular and irreducible of codimension $\dim \tau$. It is closed by definition. The proof of Lemma 12.16.70, part 4, applies with these charts: the coordinates $T_j$ with $j > \dim \sigma$ are units and do not take part in the blowup.

Part 6. Write $\omega = \sum_\rho \lambda_\rho \rho$ over the rays of $\tau$, with all $\lambda_\rho > 0$. Then $\langle \omega, m \rangle \ge \sum_\rho \lambda_\rho \operatorname{val}_h(\rho)$ for each monomial of $h$, with equality if and only if $\chi^m \in M(\tau)$. Since $M(\tau) \ne \emptyset$, the minimum is attained exactly on $M(\tau)$. $\square$

**Lemma 12.25.4 (the pair on a reached fan).** Let $k$ be a field of characteristic $p \ge 7$, and let $\Sigma$ be reached. Then
$$G_\Sigma = \sum_{\varphi_b(\rho) > 0} \varphi_b(\rho) E_\rho, \qquad D_\Sigma = H_\Sigma + \sum_{\varphi_b(\rho) < 0} (-\varphi_b(\rho)) E_\rho,$$
where the sums run over the rays of $\Sigma$ and $H_\Sigma$ is the strict transform of $H$.

Lean: none.

Status: proved here.

*Proof.* Let $\rho_\Sigma \colon X_\Sigma \to \mathbb{A}^4_k$ be the composite. By Lemma 12.16.68, part 4, $G_\Sigma - D_\Sigma = \rho_\Sigma^*(G - D)$, and $G - D$ is the divisor of the rational function $x^a y^b / F$. By Lemma 12.25.3, part 1, applied to a character, $\operatorname{div}(x^a y^b) = \sum_\rho (a \rho_x + b \rho_y) E_\rho$. The polynomial $F$ is irreducible and no coordinate divides it, so $F$ is prime in $k[M]$, and $\operatorname{div}(F)|_{T_N} = H \cap T_N$ with the coefficient 1. By Lemma 12.25.3, part 1, $\operatorname{div} F = H_\Sigma + \sum_\rho \operatorname{val}(\rho) E_\rho$, where $H_\Sigma$ is the closure of $H \cap T_N$. This is the strict transform of $H$, because $H \cap T_N$ is dense in the irreducible $H$. So $G_\Sigma - D_\Sigma = \sum_\rho \varphi_b(\rho) E_\rho - H_\Sigma$. By Lemma 12.16.68, part 1, $G_\Sigma$ and $D_\Sigma$ are effective with no common component. The divisor $H_\Sigma$ is not toric. So $G_\Sigma$ is the positive part and $D_\Sigma$ is the negative part of this divisor. $\square$

**Lemma 12.25.5 (principal points and the divisorial part).** Let $k$ be a field.

1. Let $\Sigma$ be a regular fan in $N_{\mathbb{R}}$, let $J$ be the ideal on $X_\Sigma$ generated by the characters $\chi^{m_1}, \dots, \chi^{m_s}$, which are regular on $X_\Sigma$, and put $\mu = \min_j \langle \cdot, m_j \rangle$. Let $\tau \in \Sigma$ and $q \in O_\tau$. Then $J$ is principal at $q$ if and only if $\mu$ is linear on $\tau$.
2. Let $X$ be a regular variety, and let $I$ be a nonzero ideal on $X$. Put $A = \sum_E (\operatorname{ord}_E I) E$ over the prime divisors $E$, and $I' = \mathcal{O}(A) \cdot I$. Then $I = \mathcal{O}(-A) \cdot I'$, the set $V(I')$ has codimension at least 2, and $I$ is invertible at a point $q$ if and only if $q \notin V(I')$.

Lean: none.

Status: proved here.

*Proof.* Part 1. Use the chart of $\tau$, with the rays $\rho_1, \dots, \rho_r$. Then $\chi^{m_j} = e_j g_j$ with $g_j = \prod_{i \le r} T_i^{\langle \rho_i, m_j \rangle}$ and a unit $e_j$ on $U_\tau$. If $m_j$ attains $\mu$ at each ray of $\tau$, then $g_j$ divides each $g_l$, and $J = (\chi^{m_j})$ on $U_\tau$. Conversely, let $J_q$ be principal. Then $J_q / \mathfrak{m}_q J_q$ has dimension 1 over the residue field, and the images of the $g_l$ span it. So the image of some $g_j$ is not 0, and $J_q = g_j \mathcal{O}_q$ by Nakayama's lemma. So $g_l / g_j \in \mathcal{O}_q$ for each $l$. For $i \le r$ the point $q$ lies on the prime divisor $E_{\rho_i}$, so the valuation $v_i$ of $E_{\rho_i}$ is at least 0 on $\mathcal{O}_q$. Since $v_i(g_l / g_j) = \langle \rho_i, m_l - m_j \rangle$, we get $\langle \rho_i, m_j \rangle \le \langle \rho_i, m_l \rangle$ for each $l$. So $m_j$ attains $\mu$ at each ray of $\tau$.

Part 2. Only the finitely many prime divisors in $V(I)$ have $\operatorname{ord}_E I > 0$, so $A$ is a divisor, and $I = \mathcal{O}(-A) \cdot I'$. For each prime divisor $E$ we have $\operatorname{ord}_E I' = 0$, so $V(I')$ contains no prime divisor. The local rings of $X$ are factorial [Mat, Theorem 20.3]. Let $a$ be a local equation of $A$ at $q$. If $q \notin V(I')$, then $I_q = a \mathcal{O}_q$. If $I_q = f \mathcal{O}_q$, then $I'_q = (f / a) \mathcal{O}_q$. The element $f / a$ lies in no prime ideal of height 1 of $\mathcal{O}_q$, because these are the ideals of the prime divisors through $q$ and $\operatorname{ord}_E I' = 0$. In a factorial ring a nonzero element that is not a unit has a prime factor. So $f / a$ is a unit, and $q \notin V(I')$. $\square$

We use the next theorem as it is stated in [Kol07]. We give the numbers of the arXiv version, math/0508332v3. There a *smooth blowup sequence of order $m$* for a triple $(X, I, E)$ is a sequence of blowups $\pi_i \colon X_{i+1} \to X_i$ along smooth closed centers $Z_i \subseteq X_i$ with $\operatorname{ord}_{Z_i} I_i = m$, with simple normal crossings with the transform of $E$, and with $I_{i+1} = (\pi_i)^{-1}_* I_i$ (Definitions 65 and 66). A center can have several components. If a component $Z_{ij}$ has the exceptional divisor $F_j$ and $m_j = \operatorname{ord}_{Z_{ij}} I_i$, the birational transform is $(\pi_i)^{-1}_* I_i = \mathcal{O}(\sum_j m_j F_j) \cdot \pi_i^* I_i$ (Definition 58).

**Theorem 12.25.6 (Kollár, order reduction for ideals).** Let $K$ be a field of characteristic 0. For each $m \ge 1$ there is a smooth blowup sequence functor $\mathrm{BO}_m$ of order $m$, defined on the triples $(X, I, E)$, where $X$ is a smooth variety over $K$, $I$ is an ideal with $\max\operatorname{ord} I \le m$ and $E$ is a divisor with simple normal crossings, with these properties.

1. At the end of the sequence $\mathrm{BO}_m(X, I, E)$, the transform $I_r$ has $\max\operatorname{ord} I_r < m$.
2. $\mathrm{BO}_m$ commutes with smooth morphisms (34.1). In particular, if $h \colon Y \to X$ is smooth and surjective, then $\mathrm{BO}_m(Y, h^* I, h^{-1}(E)) = h^* \mathrm{BO}_m(X, I, E)$.

Lean: none.

Status: cited from [Kol07, Theorem 68, Definitions 58, 65 and 66, and 34.1], in the numbering of arXiv:math/0508332v3. A referee of this project read these statements in the source.

**Theorem 12.25.7 (transfer to fans).** Let $\Sigma_0$ be a regular fan in $N_{\mathbb{R}}$ such that $X_{\Sigma_0}$ is quasi-projective over $\bar{\mathbb{Q}}$. Let $J$ be the ideal generated by characters $\chi^{m_1}, \dots, \chi^{m_s}$ that are regular on $X_{\Sigma_0}$, with $s \ge 1$, and put $\mu = \min_j \langle \cdot, m_j \rangle$. Then there are fans $\Sigma_0, \Sigma_1, \dots, \Sigma_r$ such that $\Sigma_{i+1}$ is the star subdivision of $\Sigma_i$ at a cone $\tau_i$ with $\dim \tau_i \ge 2$ on which $\mu$ is not linear, and $\mu$ is linear on each cone of $\Sigma_r$. Over each field $k$, $X_{\Sigma_{i+1}}$ is the blowup of $X_{\Sigma_i}$ along $V(\tau_i)$, and $J \mathcal{O}_{X_{\Sigma_r}}$ is invertible.

Lean: none.

Status: proved here, given Theorem 12.25.6 and [CLS, Theorem 3.2.6].

*Proof.* Work over $K = \bar{\mathbb{Q}}$, and write $T = T_N$.

*Step 1: the iteration.* Put $X^0 = X_{\Sigma_0}$, and write $J = \mathcal{O}(-A_0) \cdot I_0$ as in Lemma 12.25.5, part 2. If $I_0 = \mathcal{O}$, we stop. Otherwise put $m = \max\operatorname{ord} I_0 \ge 1$, and apply $\mathrm{BO}_m$ to $(X^0, I_0, \emptyset)$. Let $X^0 = X_0, X_1, \dots, X_r$ be the spaces, $Z_i$ the centers and $I_i$ the transforms. We show by induction on $i$ that $J \mathcal{O}_{X_i} = \mathcal{O}(-A_i) \cdot I_i$ with a divisor $A_i$ and with $V(I_i)$ of codimension at least 2. Let $Z'$ be a component of $Z_i$. Since $\operatorname{ord}_{Z'} I_i = m \ge 1$, and the order can only go up under specialization, $Z' \subseteq V(I_i)$. So $Z'$ has codimension at least 2, and its exceptional divisor $F'$ is a prime divisor. The order of $\pi_i^* I_i$ along $F'$ is $m$, so $\operatorname{ord}_{F'} I_{i+1} = 0$. Each other prime divisor of $X_{i+1}$ is the strict transform of a prime divisor $E$ of $X_i$ with $E \not\subseteq Z_i$, and its order in $I_{i+1}$ is $\operatorname{ord}_E I_i = 0$. So $V(I_{i+1})$ has codimension at least 2, and $J \mathcal{O}_{X_{i+1}} = \mathcal{O}(-\pi_i^* A_i - \sum m F') \cdot I_{i+1}$. By Lemma 12.25.5, part 2, $V(I_i)$ is the set where $J \mathcal{O}_{X_i}$ is not invertible, so each center lies in this set. At the end $\max\operatorname{ord} I_r < m$. We repeat with $m' = \max\operatorname{ord} I_r$ and $E = \emptyset$. The maximal order goes down at each round, so after finitely many rounds the residual ideal is $\mathcal{O}$, and $J$ is invertible.

*Step 2: the centers are orbit closures.* We show by induction that each $X_i$ is the toric variety of a fan obtained from $\Sigma_0$ by star subdivisions, that the composite $X_i \to X^0$ is equivariant, and that $I_i$ is $T$-invariant. This holds for $i = 0$: $J$ is $T$-invariant, so its divisorial part $A_0$ and $I_0$ are $T$-invariant. Let $g \in T(K)$, and let $t_g$ be the translation by $g$ on $X^0$. It is smooth and surjective, $t_g^* I_0 = I_0$ and $t_g^{-1}(\emptyset) = \emptyset$. By the induction hypothesis $X_i$ is toric and $X_i \to X^0$ is equivariant, so $t_g$ lifts to the toric automorphism $t_{g, i}$ of $X_i$, the translation by $g$. By Theorem 12.25.6, part 2, the sequence $\mathrm{BO}_m(X^0, I_0, \emptyset)$ is equal to its pullback by $t_g$, and so $t_{g, i}^{-1}(Z_i) = Z_i$ for this lift. So $Z_i$ is invariant under $T(K)$. Let $Z'$ be an irreducible component of $Z_i$. The closure of the image of $T \times Z' \to X_i$ is irreducible. It lies in $Z_i$, because $K$ is algebraically closed and each $K$-point of the image lies in $Z_i$. It contains $Z'$. So it is equal to $Z'$, and $Z'$ is $T$-invariant. A $T$-invariant closed subset of a toric variety is a finite union of orbits, and an irreducible one is the closure of one orbit [CLS, Theorem 3.2.6]. So $Z' = V(\tau)$ for a cone $\tau$, with $\dim \tau \ge 2$ by step 1.

*Step 3: the blowups are star subdivisions.* The center $Z_i$ is smooth, so its irreducible components are disjoint. Two orbit closures $V(\tau)$ and $V(\tau')$ are disjoint if and only if no cone contains both $\tau$ and $\tau'$. The blowup along a disjoint union is the composite of the blowups along the components, in any order. The star subdivision at $\tau$ changes only the cones that contain $\tau$, so $\tau'$ stays a cone, and its orbit closure is the preimage of $V(\tau')$. By Lemma 12.25.3, part 5, each of these blowups is a star subdivision at a cone of dimension at least 2. So $X_{i+1}$ is toric, the composite is equivariant, and $I_{i+1}$ is $T$-invariant, because the exceptional divisors are $T$-invariant. Each component $V(\tau)$ of $Z_i$ lies in the set where $J \mathcal{O}_{X_i}$ is not invertible (step 1), so $\mu$ is not linear on $\tau$ by Lemma 12.25.5, part 1. The cone $\tau$ and its rays do not change when we blow up the other components first. Each later round starts from a toric variety and a $T$-invariant ideal, and steps 2 and 3 apply in the same way.

*Step 4: the end.* At the end $J$ is invertible, so $\mu$ is linear on each cone by Lemma 12.25.5, part 1. The statement about the fans is combinatorial. Over any field $k$, Lemma 12.25.3, part 5, gives the blowups, and Lemma 12.25.5, part 1, gives that $J \mathcal{O}_{X_{\Sigma_r}}$ is invertible. $\square$

The sequences of Theorem 12.25.7 come from $\mathrm{BO}_m$ applied to the residual ideal $I_0$, and not to $J$ itself. So each center lies in the set where $J$ is not principal.

### Stage M

**Lemma 12.25.8 (linearity of $\mu_b$).** Let $k$ be a field of characteristic $p \ge 7$, let $\Sigma$ be reached, and let $\tau \in \Sigma$.

1. $\mu_b$ is not linear on $\tau$ if and only if $\tau$ has a G-side ray, and $\tau$ has a D-side ray or $M(\tau) = \emptyset$.
2. If $\mu_b$ is not linear on $\tau$, then $\dim \tau \ge 2$ and $V(\tau) \subseteq \operatorname{Supp} D_\Sigma \cap \operatorname{Supp} G_\Sigma$.
3. If $\mu_b$ is linear on $\tau$ and $q \in O_\tau \cap \operatorname{Supp} D_\Sigma \cap \operatorname{Supp} G_\Sigma$, then $\tau$ has no D-side ray, $M(\tau) \ne \emptyset$, and $D_\Sigma = H_\Sigma$ near $q$.

Lean: none.

Status: proved here.

*Proof.* Part 1. Put $g_0(v) = a v_x + b v_y$, the weight of $x^a y^b$. By the mean property of $w^2 y^3$, $M(\tau) \ne \emptyset$ if and only if $M(\tau)$ contains one of $z^p$, $w^4$, $y^6$ and $x w^5$: if $w^2 y^3 \in M(\tau)$, then also $w^4 \in M(\tau)$. If $\tau$ has no G-side ray, then $g_0(\rho) \le \operatorname{val}(\rho)$ at each ray, so $x^a y^b$ attains $\mu_b$ at each ray, and $\mu_b$ is linear on $\tau$. Let $\rho_g$ be a G-side ray of $\tau$. Then $g_0(\rho_g) > \operatorname{val}(\rho_g) = \mu_b(\rho_g)$, so $x^a y^b$ does not attain the minimum at $\rho_g$. So $\mu_b$ is linear on $\tau$ if and only if one of $z^p$, $w^4$, $y^6$ and $x w^5$ attains $\mu_b$ at each ray. For such a monomial $\chi^m$ we have $\langle \rho, m \rangle \ge \operatorname{val}(\rho) \ge \mu_b(\rho)$, so it attains $\mu_b(\rho)$ if and only if $\langle \rho, m \rangle = \operatorname{val}(\rho)$ and $\operatorname{val}(\rho) \le g_0(\rho)$. At each ray of $\tau$, this says that $\chi^m \in M(\tau)$ and that $\tau$ has no D-side ray.

Part 2. On one ray some generator attains the minimum, so $\dim \tau \ge 2$. By part 1, $\tau$ has a G-side ray $\rho$, so $V(\tau) \subseteq E_\rho \subseteq \operatorname{Supp} G_\Sigma$ by Lemma 12.25.4. Also $\tau$ has a D-side ray $\rho'$, and then $V(\tau) \subseteq E_{\rho'} \subseteq \operatorname{Supp} D_\Sigma$, or $M(\tau) = \emptyset$, and then $V(\tau) \subseteq H_\Sigma$ by Lemma 12.25.3, part 2.

Part 3. By Lemma 12.25.4, $\operatorname{Supp} G_\Sigma$ is the union of the $E_\rho$ with $\rho$ G-side, and $E_\rho$ contains $q \in O_\tau$ if and only if $\rho$ is a ray of $\tau$. So $\tau$ has a G-side ray, and by part 1 it has no D-side ray and $M(\tau) \ne \emptyset$. So the only component of $D_\Sigma$ through $q$ is $H_\Sigma$, with the coefficient 1. $\square$

**Proposition 12.25.9 (Stage M).** Let $k$ be a field of characteristic $p \ge 7$, and let $a, b \ge 1$. There are reached fans $\Sigma_0, \Sigma_1, \dots, \Sigma_r = \Sigma_M$, where $\Sigma_{i+1}$ is the star subdivision of $\Sigma_i$ at a cone $\tau_i$ on which $\mu_b$ is not linear, and $\mu_b$ is linear on each cone of $\Sigma_M$.

Lean: none.

Status: proved here, given Theorem 12.25.7.

*Proof.* Apply Theorem 12.25.7 to the orthant $\Sigma_0$, with $X_{\Sigma_0} = \mathbb{A}^4$, and to the generators of $J_b$, which are regular on $\mathbb{A}^4$. This gives the fans. We show by induction on $i$ that $\Sigma_i$ is reached. Since $\mu_b$ is not linear on $\tau_i$, Lemma 12.25.8, part 2, gives $\dim \tau_i \ge 2$ and $V(\tau_i) \subseteq \operatorname{Supp} D_{\Sigma_i} \cap \operatorname{Supp} G_{\Sigma_i}$. By Lemma 12.25.3, part 5, $V(\tau_i)$ is closed, irreducible and regular of codimension at least 2, and the blowup along it is $X_{\Sigma_{i+1}}$. So the blowup continues the sequence of Lemma 12.16.68, and $\Sigma_{i+1}$ is reached. $\square$

**Lemma 12.25.10 (the degenerate face).** Let $k$ be algebraically closed of characteristic $p \ge 7$, let $\Sigma$ be reached, and let $\tau \in \Sigma$.

1. $w^2 y^3 \in M(\tau)$ if and only if $w^4 \in M(\tau)$ and $y^6 \in M(\tau)$.
2. If $M(\tau)$ is neither empty nor $\mathrm{DEG}$, then $f_\tau$ is non-degenerate.
3. If $w^4$ and $y^6$ are in $M(\tau)$, in particular if $M(\tau) = \mathrm{DEG}$, then $\tau \subseteq P$.

Lean: none.

Status: proved here.

*Proof.* Part 1. At each ray $\rho$, $\langle \rho, w^2 y^3 \rangle = \frac{1}{2} (\langle \rho, w^4 \rangle + \langle \rho, y^6 \rangle)$, and both terms are at least $\operatorname{val}(\rho)$. So $w^2 y^3$ attains $\operatorname{val}(\rho)$ if and only if both $w^4$ and $y^6$ attain it.

Part 2. If $x w^5 \in M(\tau)$, then $\partial f_\tau / \partial x = w^5$, which has no zero on the torus. Otherwise, by part 1, $M(\tau)$ is one of these sets. (a) One monomial: it has no zero on the torus. (b) $\{z^p, w^4\}$: then $\partial f_\tau / \partial w = 4 w^3 \ne 0$, because $p \ne 2$. (c) $\{z^p, y^6\}$: then $\partial f_\tau / \partial y = 6 y^5 \ne 0$, because $p \nmid 6$. (d) $\mathrm{DEG} \cup \{z^p\}$: then $f_\tau = z^p + (w^2 - y^3)^2$ and $\partial f_\tau / \partial w = 4 w (w^2 - y^3)$. On the torus this vanishes only where $w^2 = y^3$, and there $f_\tau = z^p \ne 0$. (e) $\mathrm{DEG}$, which is excluded. The set $\{w^4, y^6\}$ without $w^2 y^3$ cannot occur, by part 1. The derivative in $z$ is never used.

Part 3. If $w^4$ and $y^6$ both attain $\operatorname{val}(\rho)$, then $4 \rho_w = 6 \rho_y$, that is, $\rho \in P$. $\square$

**Corollary 12.25.11 (regular off $P$).** Let $k$ be algebraically closed of characteristic $p \ge 7$, let $\Sigma$ be reached, let $\tau \in \Sigma$ with $\mu_b$ linear on $\tau$ and $\tau \not\subseteq P$, and let $q$ be a closed point of $O_\tau \cap \operatorname{Supp} D_\Sigma \cap \operatorname{Supp} G_\Sigma$. Then $D_\Sigma$ is regular at $q$.

Lean: none.

Status: proved here.

*Proof.* By Lemma 12.25.8, part 3, $D_\Sigma = H_\Sigma$ near $q$ and $M(\tau) \ne \emptyset$. Since $\tau \not\subseteq P$, $M(\tau) \ne \mathrm{DEG}$ by Lemma 12.25.10, part 3. So $f_\tau$ is non-degenerate (Lemma 12.25.10, part 2), and $H_\Sigma$ is regular at $q$ by Lemma 12.25.3, part 4. $\square$

### The β-structure

After Stage M, the divisor $D$ can fail to be regular only on the orbits of cones in $P$. We now describe a neighborhood of these orbits as an open set of a second toric variety.

Put $m_0 = (0, -3, 2, 0) \in M$, so that $\chi^{m_0} = \beta := w^2 / y^3$ and $P = m_0^\perp$. The *sign* of a ray $\rho$ is the sign of $\langle \rho, m_0 \rangle = 2 \rho_w - 3 \rho_y$. For example $e_w$ and $E_2 = (0, 1, 2, 1)$ are positive, $e_y$ and $(0, 1, 1, 1)$ are negative, and $e_x$, $e_z$ and $E_3 = (0, 2, 3, 2)$ lie in $P$. A cone is *mixed* if it has a positive ray and a negative ray. For a reached fan $\Sigma$ let $\Sigma^P$ be the set of the cones of $\Sigma$ contained in $P$. It is a subfan. Put $U_P = \bigcup_{\sigma \in \Sigma^P} U_\sigma$. This is an open set of $X_\Sigma$, and it is the union of the orbits $O_\sigma$ with $\sigma \in \Sigma^P$. Put $u = y^2 / w$, $t = z / y$ and $\delta = \beta - 1$, and
$$h = \delta^2 + u^{2p - 12} t^p (1 + \delta)^{p - 6} + x u^3 (1 + \delta)^4.$$

**Lemma 12.25.12 (the β-structure).** Let $k$ be a field of characteristic $p \ge 7$, and let $\Sigma$ be reached.

1. $P_N := P \cap N = \{(v_x, 2l, 3l, v_z)\}$, and on it the characters $x$, $u$ and $t$ take the values $v_x$, $l$ and $v_z - 2l$. They vanish at $E_2$, and $\langle E_2, m_0 \rangle = 1$. So $(x, u, t, \beta)$ is the dual basis of the basis $(e_x, E_3, e_z, E_2)$ of $N$, and $N = P_N \oplus \mathbb{Z} E_2$.
2. $U_P \cong X_{\Sigma^P}(P_N) \times \mathbb{G}_m$, where $X_{\Sigma^P}(P_N)$ is the toric variety of $\Sigma^P$ in the lattice $P_N$ and the coordinate of $\mathbb{G}_m$ is $\beta$. So $U_P$ is the open set $\{\delta \ne -1\}$ of $Y_P := X_{\Sigma^P}(P_N) \times \mathbb{A}^1_\delta$. This is the toric variety of the regular fan $\Sigma^P \times e_\delta$, with the cones $\sigma$ and $\sigma + \mathbb{R}_{\ge 0} e_\delta$ for $\sigma \in \Sigma^P$, in the lattice $P_N \oplus \mathbb{Z} e_\delta$. Its torus $T'$ has the coordinates $x, u, t, \delta$, and $Y_P$ is quasi-projective.
3. On $U_P$: $y = u^2 \beta$, $w = u^3 \beta^2$, $z = t u^2 \beta$, $x^a y^b = \beta^b x^a u^{2b}$ and $F = \beta^6 u^{12} h$. For $p = 7$, $h$ is the polynomial $h_{R_0}$ of Lemma 12.16.71.
4. Put $h' = u^{12} h$ and $J' = (x^a u^{2b}, \, u^{12} \delta^2, \, u^{2p} t^p, \, x u^{15})$. For a weight $v'$ with the entries $(v'_x, v'_u, v'_t, v'_\delta)$ in the dual basis $(x, u, t, \delta)$, put
$$\operatorname{val}'(v') = \min(12 v'_u + 2 v'_\delta, \, 2p v'_u + p v'_t, \, v'_x + 15 v'_u), \quad \varphi'(v') = a v'_x + 2b v'_u - \operatorname{val}'(v'), \quad \mu'(v') = \min(a v'_x + 2b v'_u, \operatorname{val}'(v')).$$
Each monomial of $h'$ and each generator of $J'$ is regular on $Y_P$. On the support of $\Sigma^P \times e_\delta$, $\operatorname{val}'$ is the minimum of the weights of all the monomials of $h'$, and $\mu'$ is the minimum of the weights of the generators of $J'$. On $P_N$, $\operatorname{val}' = \operatorname{val}$, $\varphi' = \varphi_b$ and $\mu' = \mu_b$. More precisely, each generator of $J_b$ has a *partner* in $J'$ with the same weight at each $v \in P_N$: $x^a y^b \leftrightarrow x^a u^{2b}$, $z^p \leftrightarrow u^{2p} t^p$, $w^4 \leftrightarrow u^{12} \delta^2$, $y^6 \leftrightarrow u^{12} \delta^2$ and $x w^5 \leftrightarrow x u^{15}$. At $e_\delta$, $\operatorname{val}' = \varphi' = \mu' = 0$.
5. $h = 1$ on $\{\delta = -1\}$, so $V(h) \cap T' \subseteq \{\delta \ne -1\}$. Under the isomorphism of part 2, $T' \cap \{\delta \ne -1\}$ is $T_N \cap \{\beta \ne 1\}$, and $V(h) \cap T'$ is $H \cap T_N \cap \{\beta \ne 1\}$.

Lean: none.

Status: proved here.

*Proof.* Part 1. As characters, $x = (1, 0, 0, 0)$, $u = (0, 2, -1, 0)$ and $t = (0, -1, 0, 1)$. On $(v_x, 2l, 3l, v_z)$ they give $v_x$, $4l - 3l = l$ and $v_z - 2l$, and this is a unimodular change of the coordinates $(v_x, l, v_z)$ of $P_N$. At $E_2$ they give $0$, $2 - 2 = 0$ and $-1 + 1 = 0$, and $\langle E_2, m_0 \rangle = -3 + 4 = 1$. The vectors $e_x$, $E_3$ and $e_z$ are the basis of $P_N$ with the coordinates $(1, 0, 0)$, $(0, 1, 0)$ and $(0, 0, 1)$ in $(x, u, t)$.

Part 2. Let $M_1 = \mathbb{Z} x + \mathbb{Z} u + \mathbb{Z} t$. Then $M = M_1 \oplus \mathbb{Z} m_0$, and $M_1$ is the dual of $P_N$. For $\sigma \in \Sigma^P$ the character $m_0$ vanishes on $\sigma$, so $\sigma^\vee \cap M = (\sigma^\vee \cap M_1) \oplus \mathbb{Z} m_0$ and $k[\sigma^\vee \cap M] = k[\sigma^\vee \cap M_1] \otimes k[\beta^{\pm 1}]$. These isomorphisms glue. Each cone of $\Sigma^P$ is a cone of the regular fan $\Sigma$, so its rays span a saturated sublattice of $N$. This sublattice lies in $P_N$ and is saturated there, so the rays are part of a basis of $P_N$. Adding $e_\delta$ keeps this. The map $\beta \mapsto \delta = \beta - 1$ identifies $\mathbb{G}_m$ with $\mathbb{A}^1 \setminus \{-1\}$. Finally $X_{\Sigma^P}(P_N) \cong U_P \cap \{\beta = 1\}$ is closed in the open set $U_P$ of the quasi-projective variety $X_\Sigma$, so $Y_P$ is quasi-projective.

Part 3. $u^2 \beta = y^4 w^{-2} \cdot w^2 y^{-3} = y$. Then $w = y^2 / u = u^3 \beta^2$ and $z = t y = t u^2 \beta$. So $z^p = t^p u^{2p} \beta^p$, $(w^2 - y^3)^2 = (u^6 \beta^4 - u^6 \beta^3)^2 = u^{12} \beta^6 (\beta - 1)^2$ and $x w^5 = x u^{15} \beta^{10}$. So $F = \beta^6 u^{12} (\delta^2 + u^{2p - 12} t^p \beta^{p - 6} + x u^3 \beta^4)$, with $\beta = 1 + \delta$. For $p = 7$ this is $\beta^6 u^{12} h_{R_0}$.

Part 4. The support of $\Sigma^P$ lies in $P \cap \mathbb{R}^4_{\ge 0}$. There $v'_x = v_x \ge 0$, $v'_u = v_y / 2 \ge 0$ and $2p v'_u + p v'_t = p v_z \ge 0$. On the support of $\Sigma^P \times e_\delta$ also $v'_\delta \ge 0$. The monomials of $h'$ are $u^{12} \delta^2$, $u^{2p} t^p \delta^j$ with $0 \le j \le p - 6$, and $x u^{15} \delta^j$ with $0 \le j \le 4$. So they are all regular, and each of them is one of the three *vertices* $u^{12} \delta^2$, $u^{2p} t^p$ and $x u^{15}$ times a power of $\delta$. The vertices have the coefficient 1, and $v'_\delta \ge 0$, so the minimum over all the monomials is the minimum over the vertices. On $P_N$ we have $v'_\delta = 0$, $12 v'_u = 6 v_y = 4 v_w = 3 v_y + 2 v_w$, $2p v'_u + p v'_t = p v_z$, $v'_x + 15 v'_u = v_x + 5 v_w$ and $a v'_x + 2b v'_u = a v_x + b v_y$. This gives the partners and the equalities. At $e_\delta$ the three terms of $\operatorname{val}'$ are 2, 0 and 0, and $a v'_x + 2b v'_u = 0$.

Part 5. Since $p - 6 \ge 1$, the second and third terms of $h$ vanish at $\delta = -1$, and $h = 1$ there. The torus $T'$ is $\{\delta \ne 0\}$ in $T_{P_N} \times \mathbb{A}^1_\delta$, and $T_N$ is $T_{P_N} \times \mathbb{G}_m$ with the coordinate $\beta$. So $T' \cap \{\delta \ne -1\}$ corresponds to $\{\beta \ne 0, \beta \ne 1\} = T_N \cap \{\beta \ne 1\}$. There $u$ and $\beta$ are units and $F = \beta^6 u^{12} h$ by part 3. $\square$

The polynomial $h$ itself is only a Laurent polynomial on $Y_P$. For example, the ray $(0, 2, 3, 1)$ lies in $P$, its coordinates in $(x, u, t)$ are $(0, 1, -1)$, and the monomial $u^{2p - 12} t^p$ has the weight $p - 12$ there, which is $-5$ for $p = 7$. This is why we work with $h' = u^{12} h$, which is regular on $Y_P$ by part 4.

**Lemma 12.25.13 (the pair in the β-structure).** Let $k$ be a field of characteristic $p \ge 7$, and let $\Sigma$ be reached. Let $\Sigma'$ be a fan obtained from $\Sigma^P \times e_\delta$ by star subdivisions, let $\pi \colon Y' = X_{\Sigma'} \to Y_P$ be the toric morphism, put $U' = \pi^{-1}(\{\delta \ne -1\})$, and let $H'$ be the closure in $Y'$ of $V(h) \cap T'$. Let $X'$ be obtained from $X_\Sigma$ by blowups that continue the sequence of Lemma 12.16.68, with all centers over $U_P$, and assume that the preimage of $U_P$ in $X'$ is identified with $U'$ over $U_P$. Let $(D', G')$ be the pair of Lemma 12.16.68 on $X'$. For a ray $\rho$ of $\Sigma'$ call $\rho$ *G-side* if $\varphi'(\rho) > 0$ and *D-side* if $\varphi'(\rho) < 0$. For $\tau \in \Sigma'$ let $M'(\tau)$ be the set of the monomials of $h'$ that attain $\operatorname{val}'$ at each ray of $\tau$.

1. On $U'$,
$$G' = \sum_{\varphi'(\rho) > 0} \varphi'(\rho) E_\rho, \qquad D' = H' + \sum_{\varphi'(\rho) < 0} (-\varphi'(\rho)) E_\rho.$$
The divisor $H'$ is the non-toric part of $\operatorname{div} h'$, and $H' \cap U'$ is the strict transform of $H$.
2. $\mu'$ is not linear on $\tau$ if and only if $\tau$ has a G-side ray, and $\tau$ has a D-side ray or $M'(\tau) = \emptyset$.
3. If $\mu'$ is not linear on $\tau$, then $\dim \tau \ge 2$ and $V(\tau) \cap U' \subseteq \operatorname{Supp} D' \cap \operatorname{Supp} G'$.
4. If $\mu'$ is linear on $\tau$ and $q \in O_\tau \cap U' \cap \operatorname{Supp} D' \cap \operatorname{Supp} G'$, then $\tau$ has no D-side ray, $M'(\tau) \ne \emptyset$, and $D' = H'$ near $q$.

Lean: none.

Status: proved here.

*Proof.* Part 1. By Lemma 12.16.68, part 4, $G' - D'$ is the pullback of $G - D = \operatorname{div}(x^a y^b / F)$. On $U_P$, $x^a y^b / F = \beta^{b - 6} x^a u^{2b} / h'$ by Lemma 12.25.12, part 3, and $\beta$ is a unit there. So on $U'$, $G' - D' = \operatorname{div}(x^a u^{2b}) - \operatorname{div}(h')$. By Lemma 12.25.3, part 1, $\operatorname{div}(x^a u^{2b}) = \sum_\rho (a \rho_x + 2b \rho_u) E_\rho$ and $\operatorname{div}(h') = \overline{\operatorname{div}(h')|_{T'}} + \sum_\rho \operatorname{val}'(\rho) E_\rho$. On $T'$, $u$ is a unit, so $\operatorname{div}(h')|_{T'} = \operatorname{div}(h)|_{T'}$. No component of this divisor lies in $\{\delta = -1\}$, because $h = 1$ there. On $T' \cap \{\delta \ne -1\}$ it is $\operatorname{div}(F) = H \cap T_N \cap \{\beta \ne 1\}$ with the coefficient 1, by Lemma 12.25.12, part 5. So the non-toric part of $\operatorname{div} h'$ is $H'$, with the coefficient 1, and $G' - D' = \sum_\rho \varphi'(\rho) E_\rho - H'$ on $U'$. By Lemma 12.16.68, part 1, $G'$ and $D'$ are effective with no common component. So $G'$ is the positive part and $D'$ is the negative part, and this gives the formulas. Next, $H$ is irreducible and not contained in $\{w^2 = y^3\}$, because $F = z^p + x w^5$ on this set. So $H \cap T_N \cap \{\beta \ne 1\}$ is dense in $H$. The blowups are isomorphisms over $T_N$, because their centers lie over $V(xy)$. So the closure of $H \cap T_N \cap \{\beta \ne 1\}$ in $U'$, which is $H' \cap U'$, is the strict transform of $H$.

Part 2. This is the proof of Lemma 12.25.8, part 1, with $x^a u^{2b}$ in place of $x^a y^b$ and the three vertices in place of $z^p$, $w^4$, $y^6$ and $x w^5$. Each monomial of $h'$ is a vertex times $\delta^j$, and each ray has $\delta$-entry at least 0. So if a monomial attains $\operatorname{val}'$ at each ray of $\tau$, the vertex below it also does, and $M'(\tau) \ne \emptyset$ if and only if $M'(\tau)$ contains a vertex.

Part 3. This is the proof of Lemma 12.25.8, part 2, with part 1 in place of Lemma 12.25.4, and with Lemma 12.25.3, part 2, applied to $h'$ on $Y'$. Note that $V(h') \cap T' = V(h) \cap T'$.

Part 4. By part 1, $G'$ is a combination of the toric divisors $E_\rho$, so $\operatorname{Supp} G' \cap U'$ is the union of the $E_\rho \cap U'$ with $\rho$ G-side. As in the proof of Lemma 12.25.8, part 3, $\tau$ has a G-side ray, so by part 2 it has no D-side ray and $M'(\tau) \ne \emptyset$. So $D' = H'$ near $q$. $\square$

**Lemma 12.25.14 (the faces of $h$).** Let $k$ be algebraically closed of characteristic $p \ge 7$. Let $\omega = (\omega_x, \omega_u, \omega_t, \omega_\delta) \in \mathbb{R}^4$ with $\omega_\delta \ge 0$, and let $h_\omega$ be the sum of the terms of $h$ of minimal $\omega$-weight, where we view $h$ as a Laurent polynomial in $x, u, t, \delta$.

1. If $\omega_\delta > 0$, then $h_\omega$ has no singular zero on the torus $(k^*)^4$.
2. If $\omega_\delta = 0$, then each singular zero of $h_\omega$ on the torus has $\delta = -1$.
3. The sum of the terms of $h'$ of minimal $\omega$-weight is $u^{12} h_\omega$, and it has the same singular zeros on the torus as $h_\omega$.

Lean: none.

Status: proved here.

*Proof.* Write $h = G_1 + G_2 + G_3$ with the *groups* $G_1 = \delta^2$, $G_2 = u^{2p - 12} t^p (1 + \delta)^{p - 6}$ and $G_3 = x u^3 (1 + \delta)^4$. The terms of $G_2$ are $\binom{p - 6}{j} u^{2p - 12} t^p \delta^j$, and the terms of $G_3$ are $\binom{4}{j} x u^3 \delta^j$. The term with $j = 0$ has the coefficient 1. The three groups have different exponents of $(x, u, t)$, so no terms cancel.

Part 1. Let $\omega_\delta > 0$. In $G_2$ and $G_3$ the term with $j = 0$ has a smaller weight than the other terms. So $h_\omega$ is the sum of a nonempty subset of $\{\delta^2, \, u^{2p - 12} t^p, \, x u^3\}$. If $\delta^2$ is present, then $\partial h_\omega / \partial \delta = 2 \delta \ne 0$ on the torus. If not, then $h_\omega$ is one monomial, which has no zero on the torus, or $h_\omega = u^{2p - 12} t^p + x u^3$, and then $\partial h_\omega / \partial x = u^3 \ne 0$.

Part 2. Let $\omega_\delta = 0$. Then all the terms of one group have the same weight, so $h_\omega$ is a sum of whole groups. If $G_3$ is present, then $\partial h_\omega / \partial x = u^3 (1 + \delta)^4$, which vanishes on the torus only where $\delta = -1$. If $h_\omega = G_2$, then each zero on the torus has $\delta = -1$. If $h_\omega = G_1$, it has no zero on the torus. Let $h_\omega = G_1 + G_2$. Then $u \, \partial h_\omega / \partial u = (2p - 12) G_2 = -12 \, G_2$ in $k$. At a zero of $h_\omega$ on the torus, $G_2 = -\delta^2$, so $u \, \partial h_\omega / \partial u = 12 \delta^2$. Here $\delta \ne 0$ on the torus, and $12 \ne 0$ in $k$ because $p \nmid 6$. So $h_\omega$ has no singular zero on the torus.

Part 3. Multiplication by $u^{12}$ adds $12 \omega_u$ to each weight, so the minimal terms of $h'$ are $u^{12}$ times the minimal terms of $h$. At a zero of $h_\omega$ on the torus, $d(u^{12} h_\omega) = u^{12} \, d h_\omega$, and $u^{12}$ is a unit there. $\square$

The proof does not use the derivative in $t$. This is necessary, because $\partial (t^p) / \partial t = 0$ in characteristic $p$. For $p = 7$ the lemma is Lemma 12.16.71 for $h_{R_0}$, extended to weights with negative entries other than $\omega_\delta$.

**Lemma 12.25.15 (regularity over $U_P$).** Let $k$ be algebraically closed of characteristic $p \ge 7$, and keep the setting of Lemma 12.25.13. Let $\tau \in \Sigma'$ with $\mu'$ linear on $\tau$, and let $q$ be a closed point of $O_\tau \cap U' \cap \operatorname{Supp} D' \cap \operatorname{Supp} G'$. Then $D'$ is regular at $q$.

Lean: none.

Status: proved here.

*Proof.* By Lemma 12.25.13, part 4, $D' = H'$ near $q$ and $M'(\tau) \ne \emptyset$. Let $f'_\tau$ be the sum of the terms of $h'$ with the monomials in $M'(\tau)$. Each ray of $\Sigma'$ lies in the support of $\Sigma^P \times e_\delta$, so it has $\delta$-entry at least 0. Let $\omega$ be in the relative interior of $\tau$. Then $\omega_\delta \ge 0$, and $f'_\tau = u^{12} h_\omega$ by Lemma 12.25.3, part 6, and Lemma 12.25.14, part 3. If some ray of $\tau$ has a positive $\delta$-entry, then $\omega_\delta > 0$, and $f'_\tau$ has no singular zero on $T'$ by Lemma 12.25.14, parts 1 and 3. Otherwise each ray of $\tau$ has $\delta$-entry 0. Then in the coordinates of $U_\tau$, $\delta = \prod_{j > r} T_j^{c_j}$ involves only the $T_j$ with $j > r$. So the point $q^\circ$ of Lemma 12.25.3, part 4, has $\delta(q^\circ) = \delta(q) \ne -1$, because $q \in U'$. By Lemma 12.25.14, parts 2 and 3, $q^\circ$ is not a singular zero of $f'_\tau$. In both cases Lemma 12.25.3, part 4, applied to $h'$ on $Y'$, shows that $H'$ is regular at $q$. $\square$

### Closedness of the Stage β centers

The centers of Stage β live in $Y'$. To blow them up in the space that Stage M gives, they must be closed in this whole space, and not only in $U_P$. The next two lemmas give this.

**Lemma 12.25.16 (mixed cones).** Let $k$ be a field of characteristic $p \ge 7$, and let $\Sigma$ be reached with $\mu_b$ linear on each cone of $\Sigma$.

1. $\mu'$ is linear on each cone of $\Sigma^P$.
2. Let $\tau \in \Sigma$ be mixed, and let $\sigma'$ be a face of $\tau$ with $\sigma' \subseteq P$. The face $\sigma' = \{0\}$ is allowed. Then $\mu'$ is linear on $\sigma' + \mathbb{R}_{\ge 0} e_\delta$.
3. $\mu'$ is linear on the ray $e_\delta$.
4. Let $\gamma$ be a cone of $\Sigma^P \times e_\delta$, and let a generator $g$ of $J'$ attain $\mu'$ at each ray of $\gamma$. Then $g$ attains $\mu'$ at each $v \in \gamma$. So $\mu'$ is linear on each cone of a subdivision of $\Sigma^P \times e_\delta$ that lies in $\gamma$.

Lean: none.

Status: proved here.

*Proof.* Part 1. Let $\sigma \in \Sigma^P$, and let a generator $g$ of $J_b$ attain $\mu_b$ at each ray of $\sigma$. By Lemma 12.25.12, part 4, its partner $g'$ has the same weight as $g$ at each ray of $\sigma$, and $\mu' = \mu_b$ there. So $g'$ attains $\mu'$ at each ray of $\sigma$.

Part 2. Let a generator $g$ of $J_b$ attain $\mu_b$ at each ray of $\tau$. Let $\rho_+$ be a positive ray of $\tau$. Then $\langle \rho_+, w^4 \rangle = 4 \rho_{+, w} > 6 \rho_{+, y} = \langle \rho_+, y^6 \rangle \ge \mu_b(\rho_+)$, so $g \ne w^4$. In the same way a negative ray of $\tau$ gives $g \ne y^6$. So $g$ is $x^a y^b$, $z^p$ or $x w^5$, and its partner $g'$ is $x^a u^{2b}$, $u^{2p} t^p$ or $x u^{15}$. These have the exponent 0 in $\delta$. As in part 1, $g'$ attains $\mu'$ at each ray of $\sigma'$. At $e_\delta$ each generator of $J'$ has a weight at least 0, and $g'$ has the weight 0 $= \mu'(e_\delta)$. So $g'$ attains $\mu'$ at each ray of $\sigma' + \mathbb{R}_{\ge 0} e_\delta$.

Part 3. At $e_\delta$ the generator $x^a u^{2b}$ has the weight $0 = \mu'(e_\delta)$.

Part 4. This is the remark on linear functions in the conventions. $\square$

**Lemma 12.25.17 (closedness).** Let $k$ be a field, let $\Sigma$ be reached, and let $\sigma' \in \Sigma^P$ be a cone that is not a face of a mixed cone of $\Sigma$. Then $S = V(\sigma') \cap U_P \cap \{\beta = 1\}$ is closed in $X_\Sigma$.

Lean: none.

Status: proved here.

*Proof.* Let $q$ be in the closure of $S$ in $X_\Sigma$, and let $\tau \in \Sigma$ with $q \in O_\tau$. Since $S \subseteq V(\sigma')$ and $V(\sigma')$ is closed, $q \in V(\sigma')$, so $\sigma'$ is a face of $\tau$. If $\tau \subseteq P$, then $q \in U_P$, and $q \in S$ because $S$ is closed in $U_P$. Let $\tau \not\subseteq P$. Then $\tau$ is not mixed, because $\sigma'$ is a face of $\tau$. So either all the rays of $\tau$ have $\langle \rho, m_0 \rangle \ge 0$ and one has $\langle \rho, m_0 \rangle > 0$, or all have $\langle \rho, m_0 \rangle \le 0$ and one has $\langle \rho, m_0 \rangle < 0$. In the first case, in the coordinates of $U_\tau$, $\beta = \prod_i T_i^{\langle \rho_i, m_0 \rangle}$ is a unit times a monomial in $T_1, \dots, T_r$ with exponents at least 0 and one positive exponent. So $\beta$ is regular on $U_\tau$ and vanishes on $O_\tau$. The set $S \cap U_\tau$ lies in the closed set $\{\beta = 1\}$ of $U_\tau$, and $U_\tau$ is an open neighborhood of $q$, so $\beta(q) = 1$. This contradicts $\beta(q) = 0$. In the second case use $\beta^{-1}$ in the same way. $\square$

### The main theorem

**Theorem 12.25.18 (K1 for case (R) for every $b$).** Let $k$ be algebraically closed of characteristic $p \ge 7$, let $a \ge 1$ and $b \ge 1$, and let $I = (F, x^a y^b)$ with $F = z^p + (w^2 - y^3)^2 + x w^5$. There is a finite sequence of blowups of $\mathbb{A}^4_k$ that satisfies the hypotheses of Lemma 12.16.68 for $D := H$ and $G := aX + bY$, such that $D_N$ is regular at each point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$. So the conclusion of Theorem 12.16.14 holds for $(\mathbb{A}^4_k, I)$, that is, K1 holds in the strong form $\mathrm{Princ}_4$. The centers are orbit closures of two toric structures, and no product center is needed.

Lean: none.

Status: proved here, given Theorem 12.25.6 (through Theorem 12.25.7) and Theorem 12.16.14 (through Lemma 12.16.68).

*Proof.* *Stage M.* Proposition 12.25.9 gives a reached fan $\Sigma_M$ with $\mu_b$ linear on each cone. Put $X_M = X_{\Sigma_M}$, and let $\Sigma^P$, $U_P$, $Y_P$ and $J'$ be as in Lemma 12.25.12 for $\Sigma = \Sigma_M$.

*Stage β: the fans.* The fan $\Sigma'_0 = \Sigma^P \times e_\delta$ is regular, $Y_P$ is quasi-projective, and the generators of $J'$ are regular on $Y_P$ (Lemma 12.25.12). Theorem 12.25.7 gives fans $\Sigma'_0, \Sigma'_1, \dots, \Sigma'_s$, where $\Sigma'_{j+1}$ is the star subdivision of $\Sigma'_j$ at a cone $\tau_j$ with $\dim \tau_j \ge 2$ on which $\mu'$ is not linear, and $\mu'$ is linear on each cone of $\Sigma'_s$. Let $\gamma_j$ be the smallest cone of $\Sigma'_0$ that contains $\tau_j$. If $\mu'$ were linear on $\gamma_j$, then it would be linear on $\tau_j$ by Lemma 12.25.16, part 4. So by Lemma 12.25.16, parts 1 to 3, $\gamma_j = \sigma'_j + \mathbb{R}_{\ge 0} e_\delta$ with $\sigma'_j \in \Sigma^P$, $\sigma'_j \ne \{0\}$, and $\sigma'_j$ is not a face of a mixed cone of $\Sigma_M$. Put $S_j = V(\sigma'_j) \cap U_P \cap \{\beta = 1\}$. It is closed in $X_M$ by Lemma 12.25.17, and it lies in $U_P$. Under $U_P \cong \{\delta \ne -1\} \subseteq Y_P$ it is $V(\gamma_j) = V(\sigma'_j) \times \{0\}$.

*Stage β: the blowups.* Let $Y'_j = X_{\Sigma'_j}$, let $\pi_j \colon Y'_j \to Y_P$ be the toric morphism, and put $U'_j = \pi_j^{-1}(\{\delta \ne -1\})$. Put $X^{(0)} = X_M$. We construct $X^{(j)}$ by induction, with these properties: (a) $X^{(j)}$ is obtained from $X_M$ by blowups that continue the sequence of Lemma 12.16.68; (b) $X^{(j)} \to X_M$ is an isomorphism over $X_M \setminus (S_0 \cup \dots \cup S_{j-1})$; (c) the preimage of $U_P$ in $X^{(j)}$ is identified with $U'_j$ over $U_P$. For $j = 0$ this is clear. Let $C_j = V(\tau_j) \subseteq Y'_j$. By Lemma 12.25.3, part 3, $\pi_j(C_j) \subseteq V(\gamma_j) \subseteq \{\delta = 0\}$. So $C_j \subseteq U'_j$, and $C_j$ is closed in $U'_j$. Also $C_j$ lies in the preimage of $S_j$ in $X^{(j)}$, which is closed in $X^{(j)}$ and contained in $U'_j$. A set that is closed in an open set $O$ and contained in a closed set $T \subseteq O$ is closed in the whole space. So $C_j$ is closed in $X^{(j)}$. By Lemma 12.25.3, part 5, $C_j$ is irreducible and regular of codimension $\dim \tau_j \ge 2$. By Lemma 12.25.13, part 3, applied to $\Sigma'_j$ and $X^{(j)}$, $C_j \subseteq \operatorname{Supp} D \cap \operatorname{Supp} G$ for the pair on $X^{(j)}$. So the blowup $X^{(j+1)}$ of $X^{(j)}$ along $C_j$ continues the sequence of Lemma 12.16.68, and (a) holds. It is an isomorphism off $C_j$, which lies over $S_j$, so (b) holds. Over $U'_j$ it is the blowup of the open set $U'_j$ of $Y'_j$ along $C_j$ [Stacks, Tag 0805], and this is the preimage of $U'_j$ in $Y'_{j+1}$ by Lemma 12.25.3, part 5. So (c) holds.

*The end.* Put $X_N = X^{(s)}$, and let $q$ be a closed point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$. If $q$ lies over $U_P$, then $q \in U'_s \cap O_\tau$ for a cone $\tau \in \Sigma'_s$, $\mu'$ is linear on $\tau$, and $D_N$ is regular at $q$ by Lemma 12.25.15. If $q$ does not lie over $U_P$, then $X_N \to X_M$ is an isomorphism near $q$ by (b), because the $S_j$ lie in $U_P$. The pair does not change near $q$. The image of $q$ lies in $O_\tau$ for a cone $\tau \in \Sigma_M$ with $\tau \not\subseteq P$, because it is not in $U_P$. Since $\mu_b$ is linear on $\tau$, $D_N$ is regular at $q$ by Corollary 12.25.11. Each point of the closed set $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ is a generization of a closed point of this set, and a localization of a regular local ring is regular [Mat, Theorem 19.3]. So $D_N$ is regular at each point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$. Lemma 12.16.68, part 5, finishes the proof. $\square$

At the end of Stage β the ideals $J_b$ and $J'$ are principal, but the transform of $I$ is $\mathcal{O}(-A) \cdot (\mathcal{O}(-D_N) + \mathcal{O}(-G_N))$. It is principal only off $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$. Theorem 12.16.14, through Lemma 12.16.68, part 5, does the rest.

**Corollary 12.25.19 (every field).** Theorem 12.25.18 holds over every field $k$ of characteristic $p \ge 7$.

Lean: none.

Status: proved here, given Theorem 12.25.18.

*Proof.* The fans $\Sigma_M$ and $\Sigma'_0, \dots, \Sigma'_s$ do not depend on the field. Proposition 12.25.9, Lemmas 12.25.12, 12.25.13, 12.25.16 and 12.25.17, and the construction of the $X^{(j)}$ in the proof of Theorem 12.25.18 hold over every field. They use Lemma 12.25.3 only in parts 1, 2, 3, 5 and 6. So the same sequence of blowups exists over $k$, and it satisfies the hypotheses of Lemma 12.16.68. Its base change to $\bar k$ is the sequence over $\bar k$, because blowups commute with flat base change [Stacks, Tag 0805]. The local equations of $D_N$ in the charts are $h_\sigma$ or $h'_\sigma$ times monomials, with coefficients in $\mathbb{F}_p$, so they are the same over $k$ and over $\bar k$. Let $q \in \operatorname{Supp} D_N \cap \operatorname{Supp} G_N$, and let $\bar q$ be a point of $X_N \otimes_k \bar k$ over $q$. Then $\bar q$ lies in the intersection of the supports over $\bar k$, so $D_N \otimes_k \bar k$ is regular at $\bar q$ by Theorem 12.25.18. The map $\mathcal{O}_{D_N, q} \to \mathcal{O}_{D_N \otimes \bar k, \bar q}$ is a flat local homomorphism, so $\mathcal{O}_{D_N, q}$ is regular [Mat, Theorem 23.7]. Lemma 12.16.68, part 5, holds over every field, and so does Theorem 12.16.14. $\square$

**Corollary 12.25.20 (the open cases of case (R)).** Let $k$ be a field of characteristic $p \ge 7$, and let $a \ge 1$.

1. For $p = 7$, K1 holds in the strong form for $(\mathbb{A}^4_k, (F, x^a y^b))$ for each $b \le 5$, and for $b = 6$ and each $a \ge 31$. So the conclusion of Conjecture 12.16.76 holds. We get it by a different route: Conjecture 12.16.76 asks for Stages 1 and 2 of Section 12.16 and a Stage 3 over $R_0$ and $\Gamma'$, and we do not prove this form.
2. For $p \ge 11$ and $b \le 7$, K1 holds in the strong form. If $k$ is algebraically closed, then by Theorem 12.24.3 at least one center of the sequence of Theorem 12.25.18 is not a product $\mathbb{A}^1_x \times C$.
3. For each $p \ge 7$ and $b \ge 8$, it gives a second proof of Theorem 12.22.36, by a different sequence.

Lean: none.

Status: proved here, given Theorem 12.25.18.

*Proof.* Parts 1 and 3 are Corollary 12.25.19 for these values. For part 2, the sequence of Theorem 12.25.18 is a sequence of Lemma 12.16.68 with $D := H$ and $G := aX + bY$, and $D_N$ is regular at the end. Theorem 12.24.3 says that no product sequence of this kind has a regular end. $\square$

There is no conflict with Proposition 12.16.33. That proposition is about one toric structure: the smooth refinements of the Newton fan of $F$ in the coordinates $x, y, w, z$. Here Stage β works in a second toric structure, and the final variety is not a toric variety in the coordinates $x, y, w, z$.

**Remark 12.25.21 (where $p$ is used).** The proof uses the prime $p$ only in these places.

1. $p \ne 2$: the coefficient $-2$ of $w^2 y^3$, the derivative $4 w^3$ in Lemma 12.25.10, and the derivative $2 \delta$ in Lemma 12.25.14.
2. $p \ne 3$: the derivative $6 y^5$ in Lemma 12.25.10.
3. $12 \ne 0$ in $k$: the derivative $u \, \partial / \partial u$ in Lemma 12.25.14, part 2. The condition $2p - 12 \not\equiv 0 \pmod p$ is the same as $p \nmid 12$, and so the same as $p \nmid 6$.
4. $p \ge 7$: then $p - 6 \ge 1$, so $(1 + \delta)^{p - 6}$ is a polynomial that vanishes at $\delta = -1$, and $h = 1$ there (Lemma 12.25.12, part 5).

So the characteristic enters only through $p \nmid 6$, together with $p \ge 7$ for the form of $h$. The sign of $2p - 12$ is not used, because we work with $h' = u^{12} h$ and not with $h$. The derivative in $t$ and the derivative in $z$ are never used. The exponent $p$ of $z$ changes $J_b$, $J'$ and the fans, but no lemma depends on its value.

Lean: none.

Status: a remark. Each part is a reading of the cited proofs.

**Remark 12.25.22 (the computer checks).** No item of this section depends on a computer. The runs below give explicit sequences, which replace Theorem 12.25.6 for the listed triples, and they test the conclusion of Theorem 12.25.18 directly. The runs come from a research note of this project and from two referee reports on it. In the runs "principal" means that $J_b$ and $J'$ are principal at the end, not that $I$ is principal.

1. *The author.* The engine `globb.py` runs Stage M and then Stage β with the Newton rule: a cone on which the function is not linear, of minimal dimension, then of minimal ray sum, then by the names of the rays. The checker `replayb.py` does not import the engine. It rebuilds the start fan, replays each center, and checks the combinatorial criteria: each center is a cone of dimension at least 2 of the current fan, the new ray is the ray sum, the function is not linear on the center, the center has a G-side ray and a D-side ray or $M = \emptyset$; after Stage M, $\mu_b$ is linear on each cone, each maximal cone is unimodular, and each cone with $M = \mathrm{DEG}$ lies in $P$; in Stage β, the fan $\Sigma^P \times e_\delta$ is unimodular, $J'$ and $h'$ are regular on it, the conditions of Lemma 12.25.16, parts 1 and 2, hold, and for each center the cone $\sigma'_j$ is not $\{0\}$ and is not a face of a mixed cone; after Stage β, $\mu'$ is linear on each cone and each maximal cone is unimodular. All checks pass in each run below. The program `nondeg.py` computes, by Gröbner bases over $\mathbb{F}_7$, the 11 different faces of $F$ for the weights in $\{0, \dots, 7\}^4$, and only the face with $M = \mathrm{DEG}$ is degenerate. It also computes the 13 different faces of $h'$ for the weights in $\{-4, \dots, 4\} \times \{-4, \dots, 4\} \times \{-4, \dots, 4\} \times \{0, \dots, 3\}$ (in the order $x, u, t, \delta$), and none has a singular zero on the torus off $\delta = -1$.
2. *The runs at $p = 7$ from $\mathbb{A}^4$.* The table gives, for each cell, the numbers of Stage M centers, Stage β centers and maximal cones at the end. For $b \ge 6$ the ideal $J_b$ does not depend on $a$ or $b$, because $y^6$ divides $x^a y^b$, and Stage M has 23 centers and 47 maximal cones. The author did not finish the cell $b = 1$, $a = 6$. Referee B closed it with two other rules (item 5).

| $b$ | $a = 1$ | $a = 2$ | $a = 3$ | $a = 4$ | $a = 5$ | $a = 6$ |
|---|---|---|---|---|---|---|
| 1 | 96 / 14 / 51 | 220 / 210 / 839 | 682 / 327 / 1448 | 836 / 220 / 914 | 606 / 750 / 3081 | referee B |
| 2 | 55 / 12 / 40 | 71 / 153 / 591 | 265 / 455 / 1900 | 113 / 282 / 1145 | 1611 / 229 / 1042 | 245 / 207 / 861 |
| 3 | 64 / 12 / 40 | 229 / 144 / 579 | 137 / 263 / 1044 | 824 / 92 / 407 | 481 / 338 / 1617 | 659 / 206 / 898 |
| 4 | 36 / 12 / 40 | 34 / 144 / 565 | 308 / 194 / 870 | 27 / 162 / 638 | 202 / 340 / 1439 | 172 / 118 / 518 |
| 5 | 270 / 12 / 47 | 1172 / 77 / 325 | 618 / 204 / 898 | 844 / 395 / 1884 | 838 / 2165 / 11022 | 1678 / 1181 / 5235 |
| 6 | 23 / 12 / 37 | 23 / 44 / 158 | 23 / 112 / 452 | 23 / 80 / 303 | 23 / 166 / 646 | 23 / 188 / 743 |
| 7 | 23 / 11 / 27 | 23 / 30 / 100 | 23 / 41 / 142 | 23 / 42 / 148 | 23 / 52 / 186 | 23 / 46 / 162 |
| 8 | 23 / 53 / 176 | 23 / 53 / 176 | 23 / 53 / 176 | 23 / 53 / 176 | 23 / 53 / 176 | 23 / 53 / 176 |

3. *Other starts and other primes, by the author.* For $b = 5$ and $1 \le a \le 16$, the programs `glob5.py` and `replay5.py` start Stage M from the fan of the six star subdivisions at $(e_y, e_w, e_z)$, $(E_1, e_w)$, $(E_1, E_2)$, $(E_2, e_y)$, $(E_2, E_4)$ and $(E_2, E_5)$, with $E_1 = (0, 1, 1, 1)$, $E_4 = (0, 2, 2, 1)$ and $E_5 = (0, 3, 4, 2)$. The proof of Theorem 12.25.18 works from each reached fan. The Stage M counts are 88, 83, 120, 182, 324, 691, 525, 531, 996, 1091, 1111, 1541, 1978, 1613, 2211 and 2562, and the Stage β counts are 12, 77, 165, 98, 175, 147, 588, 164, 409, 278, 361, 288, 429, 325, 540 and 335. With $z^p$ in place of $z^7$, the same programs give, as Stage M / Stage β counts for $b = 1, \dots, 8$: at $p = 11$ and $a = 1$, 179/116, 97/98, 116/98, 65/82, 96/72, 32/72, 32/60, 32/77; at $p = 11$ and $a = 2$, 633/5810, 124/410, 230/302, 58/169, 225/115, 32/133, 32/68, 32/77; at $p = 11$ and $a = 3$, 1359/829, 1476/3693, 387/453, 173/642, 424/309, 32/662, 32/133, 32/77; at $p = 13$ and $a = 1$, 192/130, 86/122, 71/122, 33/116, 106/112, 15/112, 15/142, 15/140. At $p = 17$ and $a = 1$ they give, for $b = 1, \dots, 6$, 299/323, 143/311, 134/311, 65/274, 130/238, 33/247.
4. *Referee A.* It wrote its own engine `eng.py`, of about 220 lines, from the text, without the author's code. It uses the same Newton rule, so the code is independent but the rule is not, and its counts agree with the author's in each cell. It asserts the conditions of the proof at each center and at the end of each stage. Its tester `tester.py` checks the conclusion and no combinatorial criterion. It writes the polynomial of $D$ in each affine chart of the final variety, and it asks Singular over $\mathbb{F}_p$ whether $D$ is singular at a point of $\operatorname{Supp} G$: in the Stage M charts off $U_P$, for each G-side coordinate $T_g$ and each coordinate $T_k$ of a ray not in $P$, the ideal generated by the equation of $D$, its partial derivatives, $T_g$ and $T_k$ must be the unit ideal; in the Stage β charts, with $1 + \delta$ and the extra torus coordinates inverted, the ideal generated by the equation of $D$, its partial derivatives and $T_g$ must be the unit ideal. It made 49 runs: 28 at $p = 7$ ($1 \le b \le 8$ with $1 \le a \le 3$, and also $a = 4$ for $5 \le b \le 8$), 15 at $p = 11$ and 6 at $p = 13$. Each run has 0 bad final charts. As a negative control, the same tester on the fan $\Sigma^P \times e_\delta$ before Stage β finds a positive number of bad charts in each run. So the tester can see the singularity that Stage β removes. One run, $p = 11$, $a = 2$, $b = 5$, first stopped with an error in a helper that writes the chart data, after all the asserts had passed. After a fix of this helper the run passed.
5. *Referee B.* It wrote its own engine (242 lines) and checker (274 lines), and it used two rules of its own, `maxdef` and `maxdef_any`, which take a cone of maximal defect. Neither is the Newton rule. It computed $F$ in the coordinates $x, u, t, \delta$ by direct expansion over $\mathbb{F}_p$, and not from $h'$. Its checker tests with Singular: $D$ regular on $\operatorname{Supp} G$ in the Stage M charts off $U_P$, the same in the Stage β charts, and, by elimination, that each $S_j$ is closed in $X_M$. Three negative controls, (M) the Stage M test without the restriction to the complement of $U_P$, (B) the Stage β test on $\Sigma^P \times e_\delta$, and (G) the closedness test for $\sigma' = \{0\}$ and for the initial cones, fail in each run, as they must. At $p = 7$ it made 116 runs, for $1 \le b \le 8$ with $1 \le a \le 6$, and for $b = 5$ with $7 \le a \le 16$, with both rules. All pass. The cell $b = 1$, $a = 6$ passes with 501 / 127 Stage M / Stage β centers (`maxdef`) and 792 / 66 (`maxdef_any`). It replayed the 47 sequences of the author in the table with its own checker. All pass, and all counts agree. In all, its runs made 108363 Stage M chart tests, 101767 Stage β chart tests and 22580 closedness tests, and all pass. At $p = 11$ and $p = 13$ it made 24 runs each, for $1 \le b \le 8$ and $1 \le a \le 3$, and at $p = 17$ and $p = 23$ the runs $(a, b) = (1, 1), (2, 1), (2, 5)$, all with the rule `maxdef_any` and the same tests. All pass, and the negative controls fail. For $(a, b) = (1, 1)$ the counts are 179 / 116, 192 / 130, 299 / 323 and 457 / 777 at $p = 11, 13, 17, 23$.
6. *Termination of explicit rules.* The rule `maxdef` did not stop in Stage M for $(a, b) = (2, 1)$ at $p = 11$ and $p = 13$. Referee B stopped it after 56000 centers. So the termination of an explicit rule is delicate. The proof takes termination from Theorem 12.25.6, and Lemmas 12.25.8 to 12.25.17 apply to each sequence of star subdivisions at cones on which the function is not linear.

Lean: none.

Status: computer-checked, as described. The theorem does not depend on these runs.

**Remark 12.25.23 (the limits of the method).**

1. The method needs $D_1 = x^a y^b$ to be monomial in the coordinates of the toric structure. For a general divisor $D_1$, one must first make $D_1$ a divisor with simple normal crossings. This is an embedded resolution of a 3-fold in a 4-fold in characteristic $p$, which is open (Core R in Section 12.16).
2. The method needs the faces of $F$ to be non-degenerate, except on a set where a second toric structure makes them non-degenerate. A face that is a $p$-th power $g^p$ is degenerate in characteristic $p$, because all its derivatives vanish, and no toric structure helps. For $F$ each face that contains $z^p$ has a second monomial with a nonzero derivative.
3. The termination of Stage M and Stage β comes from Theorem 12.25.6. We do not know a proof that the Newton rule stops for each $(p, a, b)$.
4. The case $a = 0$, that is, $I = (F, y^b)$, is not treated.

Lean: none.

Status: a remark.

### Exercises

1. Show that $F$ is irreducible over every field, and that its strict transform $H_\Sigma$ is the closure of $H \cap T_N$. Hint: $F$ has degree 1 in $x$, with the coefficients $w^5$ and $z^p + (w^2 - y^3)^2$; set $w = 0$ in the second.
2. Compute $\varphi_b$ at $E_1 = (0, 1, 1, 1)$, $E_2 = (0, 1, 2, 1)$ and $E_3 = (0, 2, 3, 2)$, and the signs of $2 \rho_w - 3 \rho_y$ at these rays. Hint: $\operatorname{val} = 4, 6, 12$, so $\varphi_b = b - 4$, $b - 6$ and $2b - 12$; the values of $2 \rho_w - 3 \rho_y$ are $-1$, $1$ and $0$.
3. Show that $\mu_b$ is not linear on the cone $(e_y, e_w, e_z)$, but is linear on each of its faces of dimension 2. Hint: $M((e_y, e_w)) = \{z^p\}$, $M((e_y, e_z)) = \{w^4, x w^5\}$, and $(e_w, e_z)$ has no G-side ray; $M((e_y, e_w, e_z)) = \emptyset$.
4. In characteristic 3, show that the face $z^3 + y^6$ is degenerate. In characteristic 2, show the same for $z^2 + w^4$. Hint: $z^3 + y^6 = (z + y^2)^3$.
5. Use Lemma 12.25.5, part 1, to show that $(s^2, st)$ is not principal at the origin of $\mathbb{A}^2$, and that one star subdivision makes it principal. Hint: $\mu = \min(2 v_s, v_s + v_t)$ is attained by $st$ at $e_s$ and by $s^2$ at $e_t$; subdivide at $(e_s, e_t)$.
6. Check the identities $y = u^2 \beta$, $w = u^3 \beta^2$, $z = t u^2 \beta$ and $F = \beta^6 u^{12} h$. Hint: $(w^2 - y^3)^2 = u^{12} \beta^6 (\beta - 1)^2$.
7. Show that the ray $(0, 2, 3, 1)$ lies in $P$, and compute the weight of each monomial of $h$ and of $h'$ there. Hint: in $(x, u, t)$ it is $(0, 1, -1)$; the weights of the vertices of $h'$ are $12$, $p$ and $15$.
8. Let $\Sigma = \Sigma_0$. Find $\Sigma^P$ and $U_P$, and show that $U_P \cap \{\beta = 1\}$ is not closed in $\mathbb{A}^4$. Name a mixed cone that explains this. Hint: $\Sigma^P$ consists of the faces of $(e_x, e_z)$, so $U_P = \{y w \ne 0\}$; the closure of $\{w^2 = y^3, \, y w \ne 0\}$ contains the origin; $(e_y, e_w)$ is mixed, with the face $\{0\}$.
9. Show that $\delta^2 + u^{2p - 12} t^p (1 + \delta)^{p - 6}$ has no singular zero on the torus, and say where $p \nmid 6$ is used. Hint: compute $u \, \partial / \partial u$ and use the equation.
10. Show that if $\mu_b$ is linear on a mixed cone $\tau$, then the generator that attains $\mu_b$ on $\tau$ is not $w^4$ or $y^6$. Hint: at a positive ray, $4 \rho_w > 6 \rho_y$.

### What this section does not prove

- It does not prove that the Newton rule, or any other explicit rule, stops. The existence of the sequences comes from [Kol07, Theorem 68].
- It gives no formula for the sequences or for their lengths.
- It treats only the instance $(F, x^a y^b)$ with $a, b \ge 1$. It does not treat $a = 0$, other divisors $D_1$, or the ideals of Example 12.16.30.
- It does not prove Conjecture 12.16.76 in the form stated, with Stages 1, 2 and 3. It proves only its conclusion, by another route.
- It does not prove Core R or Core S of Section 12.16.
- Nothing in this section is in Lean.

### Status

- Example 12.25.1, Lemmas 12.25.3, 12.25.4, 12.25.5, 12.25.8, 12.25.10 and 12.25.12 to 12.25.17, and Corollary 12.25.11 are proved here by hand.
- Theorem 12.25.6 is cited from [Kol07]. Theorem 12.25.7 is proved here, given Theorem 12.25.6. Proposition 12.25.9 is proved here, given Theorem 12.25.7.
- Theorem 12.25.18 and Corollaries 12.25.19 and 12.25.20 are proved here, given Theorem 12.25.6 and Theorem 12.16.14. They do not depend on a computer.
- Remark 12.25.22 is computer-checked. Its runs give explicit sequences for the listed triples, and two referees tested the conclusion on them with Singular.
- The results come from a research note of this project on case (R) for small $b$, Section 16, from a second note that extends it to every $p \ge 7$, and from two referee reports. Referee A read the hand proofs and the statements of [Kol07] in the source, and found the proof correct, with wording fixes. Referee B checked the conclusion by computer, and found no error. While we checked the note, we corrected these points. (1) The note said that the torus action lifts to the blown-up spaces by a comparison of the two sequences. We say that $X_i$ is toric by induction, that the translation lifts to the toric automorphism of $X_i$, and that Theorem 12.25.6, part 2, gives $t_{g, i}^{-1}(Z_i) = Z_i$ for this lift (Theorem 12.25.7, step 2). (2) The note called $H'$ the strict transform of $V(h)$. But $h$ is only a Laurent polynomial on $Y_P$, so $V(h)$ is not a subvariety of $Y_P$. We define $H'$ as the closure of $V(h) \cap T'$, that is, the non-toric part of $\operatorname{div} h'$, and we prove that $H' \cap U'$ is the strict transform of $H$ (Lemma 12.25.13, part 1). (3) The note said that $\operatorname{Supp} G'$ is toric because $Y$ does not meet $U_P$. The reason is that $G'$ is a combination of toric divisors (Lemma 12.25.13, part 4). (4) The note treated $p = 7$. The second note and this section treat every $p \ge 7$. The proof uses only $p \nmid 6$ and $p \ge 7$ (Remark 12.25.21), and $2p - 12 \not\equiv 0 \pmod p$ is the same as $p \nmid 6$. (5) The torus $T'$ of $Y_P$ corresponds to $T_N \cap \{\beta \ne 1\}$, and not to $T_N$. So we need $H \not\subseteq \{w^2 = y^3\}$ (Lemma 12.25.13, part 1). (6) The cell $b = 1$, $a = 6$ of the table was not finished in the note. Referee B closed it with two other rules. (7) The note said that its runs check the proof. They check the combinatorial criteria, and the Singular tests of the two referees check the conclusion.

### Notes and references

The hand parts of this section use the charts of toric varieties, the bookkeeping of Lemma 12.16.68 and Theorem 12.16.14. The toric language follows [Ful93] and [CLS]. The only deep input is the principalization of Kollár, which we use as a black box for monomial ideals. The idea to use a second toric structure in which $w^2 / y^3$ is a unit comes from the chart $W_0$ of Lemma 12.16.72. The results are results of this project, not in a journal. Two referees of this project checked them.

- [Ful93] W. Fulton, Introduction to toric varieties, Annals of Mathematics Studies 131, Princeton University Press (1993), with D. Cox, J. Little and H. Schenck, Toric Varieties (2011), which we cite as [CLS]. Used: fans, star subdivisions, orbits and the charts of regular cones; [CLS, Theorem 3.2.6] (the orbit-cone correspondence), in Lemma 12.25.3 and Theorem 12.25.7; [CLS, Lemma 3.3.21] (toric morphisms map orbits into orbits), in Lemma 12.25.3, part 3. [CLS] works over $\mathbb{C}$, and we use these results over each field.
- [Kol07] J. Kollár, Lectures on Resolution of Singularities, Ann. of Math. Stud. 166 (2007), arXiv:math/0508332. Used: Theorem 68 (order reduction for ideals), Definitions 58, 65 and 66, and 34.1 (commuting with smooth morphisms), in the numbering of arXiv v3, in Theorem 12.25.6 and Theorem 12.25.7.
- [Mat] H. Matsumura, Commutative ring theory. Used: Theorem 14.2 (regular systems of parameters), in Lemma 12.25.3; Theorem 19.3 (a localization of a regular local ring is regular), in Theorem 12.25.18; Theorem 20.3 (regular local rings are factorial), in Lemma 12.25.5; Theorem 23.7 (regularity under flat local homomorphisms), in Corollary 12.25.19.
- [Stacks] The Stacks project. Used: Tag 0805 (blowups commute with flat base change), in Theorem 12.25.18 and Corollary 12.25.19.

### Appendix: reproducibility

All computations are exact: integer arithmetic for the fans, Gröbner bases over $\mathbb{F}_7$ in sympy for `nondeg.py`, and Gröbner bases over $\mathbb{F}_p$ in Singular for the tests of the referees. No floating point is used. No Lean was run. The programs and the logs belong to the research note and its referee reports, and they are not in the repository.

**Part 1: the author.**

- `globb.py`: Stage M and Stage β with the Newton rule, from $\mathbb{A}^4$; output `globb_<b>_orth_<a>.json`. `replayb.py`: the independent replay of the combinatorial criteria (Remark 12.25.22, item 1).
- `glob5.py` and `replay5.py`: the same for $b = 5$ from the fan of six star subdivisions (Remark 12.25.22, item 3).
- `nondeg.py`: the faces of $F$ and of $h'$ over $\mathbb{F}_7$ (Lemmas 12.25.10 and 12.25.14).
- The runs for $p = 11, 13, 17$ use the same programs with $z^p$ in place of $z^7$.

**Part 2: referee A.**

- `eng.py`: an engine written from the text, with the Newton rule and asserts at each center.
- `tester.py`: the Singular test of the conclusion on each final chart, and the negative control on $\Sigma^P \times e_\delta$.

**Part 3: referee B.**

- `eng.py` (242 lines): an engine with the rules `maxdef` and `maxdef_any`.
- `verify.py` (274 lines): the checker, with the Singular tests of Stage M, Stage β and closedness; run with `NEG=1` for the negative controls (M), (B) and (G).
- `conv.py`: reads only the data fields of the author's JSON files, for the replay of the 47 author sequences.

**Summary.** The table lists each statement, its proof, and the independent check.

| statement | proof | independent check |
|---|---|---|
| Theorem 12.25.7 | by hand, given [Kol07, Theorem 68] | referee A read the statements in the source |
| Lemmas 12.25.10 and 12.25.14 | by hand | `nondeg.py` over $\mathbb{F}_7$ |
| Theorem 12.25.18 | by hand, given Theorems 12.25.6 and 12.16.14 | referee A (49 runs, Singular on each final chart); referee B (116 runs at $p = 7$, 54 runs at $p = 11, 13, 17, 23$, and the 47 author sequences) |
| Remark 12.25.22, item 2 | `globb.py` with `replayb.py` | referee A (`eng.py`, `tester.py`); referee B (`verify.py`) |
