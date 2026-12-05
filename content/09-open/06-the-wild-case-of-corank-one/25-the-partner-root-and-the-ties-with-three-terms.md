---
title: The partner root and the ties with three terms
nodes: []
sources: [Gir83, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The partner root and the ties with three terms

This section continues Sections 6.21 and 6.24. It studies a base field $\mathbb{F}_0$ of rational rank one and the fields $\mathbb{F} = \mathbb{F}_0\langle z\rangle$ with spectator coordinates of Section 6.16. Its main result is Theorem 6.25.9. Assume (B1) and (B2) of Section 6.21, and assume $\nu(\xi_0) \ne 0$, which is the part of (B3) without the divisible groups. Then the conclusions of Theorem 6.21.16 hold. So each element with a tie with two terms, and each element with a tie with three terms whose vectors are linearly independent, lies in $\mathcal{S}(\mathbb{F})$, for all values of the coefficients. The device is the *partner root*: the proof replaces the partner coordinate $\xi_{i'}$ by a root $\eta$ of $\xi_{i'}$ of an order prime to $p$. This root lies in $\mathbb{F}_0$ (Lemma 6.25.5), it gives a new rational coordinate system $(\xi_i, \eta)$ with the same types (Lemma 6.25.7), and the group $\Gamma_0/\mathbb{Z}\nu(\eta)$ has enough divisibility for the normal form of Lemma 6.21.15 (Lemmas 6.25.6 and 6.25.8). The section also gives the exact arithmetic condition for (B3') of Section 6.24 (Proposition 6.25.3). For the failure of (B3') for both base indices it gives a necessary condition, and it gives the exact condition in the first case, in which the invariant factors of the two vectors are $1$ and a prime number (Corollary 6.25.4).

Problem 6.11.13 asks for (UP) for rational complete fields of rational rank $m \ge 3$. For $|J| \ge 2$ the fields $\mathbb{F}_0\langle z\rangle$ have rational rank $m = 1 + |J| \ge 3$, so they are test cases in the range of the problem. Corollary 6.24.18 decides all elements of these fields under (G), (B1) and (U2), with one exception: the ties with three terms whose vectors are linearly independent and for which (B3') fails for both base indices. With Theorem 6.25.9 this exception goes away. Under (G) and (U2), $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$ for every base field of rational rank one of the analytic regime (Corollary 6.25.16). Without (U2), under (G) and (B1), only the ties with three terms on one line for which (B3') fails for both base indices stay undecided (Corollary 6.25.17).

The section does not do more than this. It treats only the special fields $\mathbb{F}_0\langle z\rangle$ over a base of rational rank one. Its final statements depend on named hypotheses, chiefly the readings (G) of Section 6.13 and (UP) for $m = 2$. It gives no case of (UP) for a general field of rational rank $m \ge 3$. Theorem 7.14.1 solves Problem 6.11.13 by another route. We do not know whether the ties with three terms whose vectors are linearly independent occur over any base field (Proposition 6.25.13). The section proves no case of local uniformization or of resolution of singularities.

### The setting and the notation

We use the conventions of Sections 6.11, 6.16, 6.19, 6.21 and 6.24. So $k$ is algebraically closed of characteristic $p > 0$. The proofs use this fact through Lemma 6.17.1, part 2. Let $\mathbb{F}_0$ be a rational complete field of rational rank one of the analytic regime (Definition 6.11.7), with the valuation $\nu$, the value group $\Gamma_0 \subseteq \mathbb{R}$ and the residue field $k$. For $g \in \mathbb{F}_0$ put $d_0(g) = \operatorname{dist}(g, \mathbb{F}_0^p)$, and let $D_0$ be the set of the distances of $\mathbb{F}_0$, as in Section 6.24. For $m = 1$ a rational coordinate system of $\mathbb{F}_0$ is a pair $(T, X)$ of elements that are algebraically independent over $k$, with $\nu(X) \ne 0$ and with $k(T, X)$ dense in $\mathbb{F}_0$. It is a $p$-basis (Lemma 6.11.9, part 1). A *system in either order* is as in Section 6.24.

Let $(\xi_0, \xi_1)$ be a rational coordinate system of $\mathbb{F}_0$, with $\xi_0$ as the member $T$ and $\xi_1$ as the member $X_1$, and put $\delta_t = d_0(\xi_t)$ for $t = 0, 1$. Section 6.21 uses three hypotheses on this system. The text of (B3) is: $\nu(\xi_0) \ne 0$, and the groups $\Gamma_0/\mathbb{Z}\nu(\xi_0)$ and $\Gamma_0/\mathbb{Z}\nu(\xi_1)$ are divisible. In this section we use (B1), (B2) and the first half of (B3) only.

- (B1) $\Gamma_0 = p\Gamma_0$.
- (B2) $\delta_0 - \delta_1 \notin \Gamma_0$.
- (B3$^\circ$) $\nu(\xi_0) \ne 0$.

Under (B3$^\circ$), $(\xi_1, \xi_0)$ is also a rational coordinate system, as in Section 6.21, so $(\xi_0, \xi_1)$ is a system in either order. Conversely, a system in either order satisfies (B3$^\circ$). Under (B1) and (B2), Lemma 6.21.12 applies to $\mathbb{F}_0$ with $m = 1$ and $\zeta = (\xi_0, \xi_1)$. So each $h \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ has a type in $\{0, 1\}$, and $d_0(h) \in \delta_i + \Gamma_0$ when $h$ has the type $i$. We also use the hypotheses (G) and (U2) of Section 6.24, with the status that Section 6.24 gives them.

Let $J$ be a finite set that is not empty, let $w \in \mathbb{R}^J$ be independent modulo $\Gamma_0 \otimes \mathbb{Q}$, and put $\mathbb{F} = \mathbb{F}_0\langle z\rangle$ as in Section 6.21. The field $\mathbb{F}$ is the completion of $\mathbb{F}_0(z)$ for the valuation of Lemma 6.16.1, so it does not depend on the choice of a rational coordinate system of $\mathbb{F}_0$. The coefficients $g_a = c_a(s)$, the numbers $e_a(s)$ and the set $A(s)$ depend only on $\mathbb{F}_0$, $z$ and $w$ (Proposition 6.16.3, Definition 6.16.9). So the tie of an element and its type of tie do not change when we change the rational coordinate system of $\mathbb{F}_0$. We use $z^a$, $u^a$, the ties with two terms and with three terms, and the primitive vectors, as in Section 6.24.

Assume (B1) and (B2), and let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a tie. Put $A = A(s)$ and $A_p = A \cap p\mathbb{Z}^J$. Steps 1 and 2 of the proof of Theorem 6.21.16 use only (B1) and (B2). For a *base index* $pb \in A_p$ they give the type $i$ of $g_{pb}$, the other index $i'$, the vectors $v_1 = b' - b$ and $v_2 = a_1 - pb$, the elements $f_1 = \lambda_{pb'}/\lambda_{pb}$ and $f_2 = g_{a_1}/\lambda_{pb}^p$ of $\mathbb{F}_0^\times$, and the equations (2) of that proof:
$$s'' = \xi_i + f_1^p\xi_{i'}z^{pv_1} + f_2z^{v_2}, \qquad \delta_i = p\nu(f_1) + \delta_{i'} + pv_1 \cdot w = \nu(f_2) + v_2 \cdot w,$$
where the terms with $f_1$ or $f_2$ are absent when $pb'$ or $a_1$ is absent. We call $\xi_{i'}$ the *partner coordinate* of the base index $pb$. The values $\nu(f_1)$ and $\nu(f_2)$ do not depend on the choices of Step 1 (Section 6.24, before Proposition 6.24.15). For a tie with three terms, (B3') is the condition of Section 6.24: there are $\varphi \in \Gamma_0^J$ and integers $j_1, j_2$ with $\nu(f_l) = j_l\nu(\xi_{i'}) + v_l \cdot \varphi$ for $l = 1, 2$.

We use this arithmetic notation. For a prime $\ell$ and $x \in \Gamma_0$ put $h_\ell(x) = \sup\{c \ge 0 : x \in \ell^c\Gamma_0\}$, so $h_\ell(0) = \infty$. For an integer $n \ne 0$ let $v_\ell(n)$ be the exponent of $\ell$ in $n$. A prime $\ell$ is *relevant* if $\ell \ne p$ and $\Gamma_0 \ne \ell\Gamma_0$. For an integer matrix $V$ of rank $r$ with $r$ rows, the Smith normal form is $V = P\Delta Q$ with $P \in GL_r(\mathbb{Z})$, $Q \in GL_J(\mathbb{Z})$, and $\Delta$ the $r \times |J|$ matrix with the positive integers $e_1 \mid e_2 \mid \dots \mid e_r$ on the diagonal and $0$ elsewhere. The $e_l$ are the *invariant factors* of $V$. For $r = 1$, $e_1$ is the greatest common divisor of the entries of the row.

### The arithmetic of the condition (B3')

**Lemma 6.25.1 (rank one arithmetic).** Let $\ell$ be a prime.

1. Assume (B1). If $\ell = p$ or $\Gamma_0 = \ell\Gamma_0$, then $\ell^a\Gamma_0 = \Gamma_0$ for each $a \ge 0$.
2. If $\Gamma_0 \ne \ell\Gamma_0$, then for each $a \ge 0$ the group $\Gamma_0/\ell^a\Gamma_0$ is cyclic of order $\ell^a$. For $x \in \Gamma_0$ the subgroup generated by the class of $x$ is the image of $\ell^{\min(a, h_\ell(x))}\Gamma_0$.
3. If $\Gamma_0 \ne \ell\Gamma_0$ and $x \in \Gamma_0$ is not $0$, then $h_\ell(x)$ is finite.
4. For coprime integers $A, B \ne 0$, $A\Gamma_0 \cap B\Gamma_0 = AB\Gamma_0$ and $A\Gamma_0 + B\Gamma_0 = \Gamma_0$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It is elementary, and it depends on no other statement.

This statement is not in Lean.

*Proof.* (1) For $\ell = p$ this is (B1). In both cases $\ell\Gamma_0 = \Gamma_0$, and induction on $a$ gives the claim.

(2) First, $\dim_{\mathbb{F}_\ell}\Gamma_0/\ell\Gamma_0 \le 1$. The proof of Lemma 6.24.20 gives this for each prime in place of $p$: for $\gamma, \gamma' \in \Gamma_0$ there are coprime integers $\alpha, \beta$, not both $0$, with $\alpha\gamma = \beta\gamma'$, and so the classes of $\gamma$ and $\gamma'$ are linearly dependent. Since $\Gamma_0 \ne \ell\Gamma_0$, the dimension is $1$. The group $\Gamma_0 \subseteq \mathbb{R}$ has no torsion, so the multiplication by $\ell^j$ is injective, and it gives an isomorphism $\Gamma_0/\ell\Gamma_0 \to \ell^j\Gamma_0/\ell^{j+1}\Gamma_0$. So $G = \Gamma_0/\ell^a\Gamma_0$ has the order $\ell^a$. Let $x \notin \ell\Gamma_0$, and let $H$ be the subgroup generated by the class of $x$. The class of $x$ generates $\Gamma_0/\ell\Gamma_0$, so $H + \ell G = G$. Then $G = H + \ell(H + \ell G) = H + \ell^2G$, and in the same way $G = H + \ell^aG = H$. So $G$ is cyclic and $x$ generates it. Now let $x$ be general. If $c = h_\ell(x) < a$, write $x = \ell^cx'$ with $x' \notin \ell\Gamma_0$. The class of $x'$ generates $G$, so the class of $x$ generates $\ell^cG$, which is the image of $\ell^c\Gamma_0$. If $h_\ell(x) \ge a$, then $x \in \ell^a\Gamma_0$, its class is $0$, and the image of $\ell^a\Gamma_0$ is $0$.

(3) Take $y \in \Gamma_0 \setminus \ell\Gamma_0$. Since the rational rank is one, there are integers $\alpha \ne 0$ and $\beta$ with $\alpha y = \beta x$. Write $\alpha = \ell^e\alpha'$ with $\ell \nmid \alpha'$. Assume $x = \ell^{e+1}x'$ with $x' \in \Gamma_0$. Then $\ell^e\alpha'y = \ell^{e+1}\beta x'$, so $\alpha'y = \ell\beta x'$, because $\Gamma_0$ has no torsion. Choose integers $c, d$ with $c\alpha' + d\ell = 1$. Then $y = c\alpha'y + d\ell y = \ell(c\beta x' + dy) \in \ell\Gamma_0$, which is false. So $h_\ell(x) \le e$.

(4) Choose integers $c, d$ with $cA + dB = 1$. Each $y \in \Gamma_0$ is $cAy + dBy \in A\Gamma_0 + B\Gamma_0$. If $u = Ax = By$ with $x, y \in \Gamma_0$, then $u = cAu + dBu = cABy + dBAx = AB(cy + dx)$. The other inclusion is clear. $\square$

**Lemma 6.25.2 (the invariant of a tie with three terms).** Assume (B1) and (B2). Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a tie with three terms, $A(s) = \{pb, pb', a_1\}$, and let $v_1, v_2$, $f_1, f_2$ be as in the setting for the base index $pb$. Assume that $v_1, v_2$ are linearly independent over $\mathbb{Q}$, and put $L = \mathbb{Z}v_1 + \mathbb{Z}v_2$.

1. There is exactly one homomorphism $\chi \colon L \to \Gamma_0$ with $\chi(v_1) = \nu(f_1)$ and $\chi(v_2) = \nu(f_2)$, and it does not depend on the choices of Step 1.
2. The base index $pb'$ gives the same group $L$ and the same homomorphism $\chi$.
3. For $t \in \{0, 1\}$ let (E$_t$) be the condition: the composite of $\chi$ with the map $\Gamma_0 \to D_t = \Gamma_0/\mathbb{Z}\nu(\xi_t)$ is the restriction to $L$ of a homomorphism $\mathbb{Z}^J \to D_t$. Then (B3') for the base index $pb$ holds if and only if (E$_{i'}$) holds, and (B3') for the base index $pb'$ holds if and only if (E$_i$) holds. So (B3') fails for both base indices if and only if (E$_0$) and (E$_1$) both fail.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Steps 1 and 2 of the proof of Theorem 6.21.16 and on the text of Section 6.24 before Proposition 6.24.15, with their status.

This statement is not in Lean.

*Proof.* (1) The group $L$ is free on $v_1, v_2$. The values $\nu(f_l)$ do not depend on the choices of Step 1, by the setting.

(2) For the base index $pb'$ the type is $i'$, the partner coordinate is $\xi_i$, and Step 2 gives the vectors $v'_1 = b - b' = -v_1$ and $v'_2 = a_1 - pb' = v_2 - pv_1$, and the elements $f'_1 = \lambda_{pb}/\lambda_{pb'} = f_1^{-1}$ and $f'_2 = g_{a_1}/\lambda_{pb'}^p = f_2f_1^{-p}$. The vectors $-v_1$ and $v_2 - pv_1$ generate $L$. Also $\nu(f'_1) = -\nu(f_1) = \chi(-v_1)$ and $\nu(f'_2) = \nu(f_2) - p\nu(f_1) = \chi(v_2 - pv_1)$. So the homomorphism of the base index $pb'$ is $\chi$.

(3) The partner coordinate of $pb$ is $\xi_{i'}$. If $\nu(f_l) = j_l\nu(\xi_{i'}) + v_l \cdot \varphi$ for $l = 1, 2$, then the map $a \mapsto a \cdot \varphi$ modulo $\mathbb{Z}\nu(\xi_{i'})$ is a homomorphism $\mathbb{Z}^J \to D_{i'}$ whose restriction to $L$ is the composite. Conversely, let $\Theta \colon \mathbb{Z}^J \to D_{i'}$ be such a homomorphism. Lift the value of $\Theta$ at the $j$-th unit vector to $\varphi_j \in \Gamma_0$. Then $v_l \cdot \varphi$ and $\nu(f_l)$ have the same class in $D_{i'}$, so $\nu(f_l) - v_l \cdot \varphi = j_l\nu(\xi_{i'})$ with $j_l \in \mathbb{Z}$. This is (B3'). By part 2 the same argument for $pb'$, with the partner coordinate $\xi_i$ and the same $\chi$, gives the second claim. $\square$

Let $V$ be the matrix with the rows $v_1, v_2$, let $V = P\Delta Q$ be its Smith normal form with the invariant factors $n_1 \mid n_2$, and let $u_l = n_l \cdot (\text{row } l \text{ of } Q)$ for $l = 1, 2$. The matrix $\Delta Q$ has the rows $u_1, u_2$, so $V = P\,\Delta Q$ gives $v_l = \sum_mP_{lm}u_m$. Since $P$ is invertible over $\mathbb{Z}$, $u_1, u_2$ is a basis of $L$. Put $\mu_l = \chi(u_l) \in \Gamma_0$.

**Proposition 6.25.3 (the exact condition).** Assume (B1) and (B2), and let $s$, $\chi$, $n_l$ and $\mu_l$ be as above. For $t \in \{0, 1\}$ these conditions are equivalent.

1. (E$_t$) holds.
2. $\mu_l \in n_l\Gamma_0 + \mathbb{Z}\nu(\xi_t)$ for $l = 1, 2$.
3. $h_\ell(\mu_l) \ge \min(v_\ell(n_l), h_\ell(\nu(\xi_t)))$ for $l = 1, 2$ and for each relevant prime $\ell$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemmas 6.25.1 and 6.25.2, with their status. It uses (B1) through Lemma 6.25.1, part 1.

This statement is not in Lean.

*Proof.* Put $D_t = \Gamma_0/\mathbb{Z}\nu(\xi_t)$, and write $\bar y$ for the class of $y \in \Gamma_0$ in $D_t$.

(1) and (2). A homomorphism $\Theta \colon \mathbb{Z}^J \to D_t$ is $a \mapsto a \cdot \theta$ for one $\theta \in D_t^J$. Its restriction to $L$ is the composite of $\chi$ with $\Gamma_0 \to D_t$ if and only if $v_l \cdot \theta = \overline{\chi(v_l)}$ for $l = 1, 2$, that is, $V\theta = c$ with $c = (\overline{\chi(v_1)}, \overline{\chi(v_2)})$. Since $v_l = \sum_mP_{lm}u_m$, we have $c = P\bar\mu$ with $\bar\mu = (\bar\mu_1, \bar\mu_2)$. So $V\theta = c$ if and only if $\Delta Q\theta = \bar\mu$. Put $\theta' = Q\theta$. Since $Q \in GL_J(\mathbb{Z})$, $\theta'$ runs through $D_t^J$ when $\theta$ does. The equation $\Delta\theta' = \bar\mu$ says $n_l\theta'_l = \bar\mu_l$ for $l = 1, 2$, and it puts no condition on the other entries of $\theta'$. So (E$_t$) holds if and only if $\bar\mu_l \in n_lD_t$ for $l = 1, 2$. This is condition 2.

(2) and (3). Fix $l$, and put $n = n_l$, $\mu = \mu_l$ and $x = \nu(\xi_t)$. Then $\mu \in n\Gamma_0 + \mathbb{Z}x$ if and only if the class of $\mu$ in $\Gamma_0/n\Gamma_0$ lies in the subgroup generated by the class of $x$. Write $n = \prod_\ell\ell^{a_\ell}$. By Lemma 6.25.1, part 4, and induction on the number of primes, the map $\Gamma_0/n\Gamma_0 \to \prod_\ell\Gamma_0/\ell^{a_\ell}\Gamma_0$ is injective and surjective. If $\mu \equiv jx$ modulo $n\Gamma_0$, then $\mu \equiv jx$ modulo each $\ell^{a_\ell}\Gamma_0$. Conversely, if $\mu \equiv j_\ell x$ modulo $\ell^{a_\ell}\Gamma_0$ for each $\ell$, choose an integer $j$ with $j \equiv j_\ell$ modulo $\ell^{a_\ell}$ for each $\ell$. Then $\mu \equiv jx$ modulo each $\ell^{a_\ell}\Gamma_0$, and so modulo $n\Gamma_0$. So the condition holds if and only if it holds modulo $\ell^{a_\ell}\Gamma_0$ for each prime $\ell \mid n$. If $\ell$ is not relevant, $\ell^{a_\ell}\Gamma_0 = \Gamma_0$ by Lemma 6.25.1, part 1, and the condition holds. If $\ell$ is relevant, Lemma 6.25.1, part 2, says that the subgroup generated by the class of $x$ is the image of $\ell^{c}\Gamma_0$ with $c = \min(a_\ell, h_\ell(x))$. So the condition says $\mu \in \ell^c\Gamma_0$, that is, $h_\ell(\mu) \ge c$. For a prime $\ell \nmid n$ we have $\min(v_\ell(n), h_\ell(x)) = 0$, and the inequality of condition 3 holds. $\square$

**Corollary 6.25.4 (the ties for which (B3') fails for both base indices).** Assume (B1) and (B2), and let $s$, $n_l$ and $\mu_l$ be as in Proposition 6.25.3.

1. If (E$_t$) fails, then there is a relevant prime $\ell$ with $\ell \mid n_2$ and $h_\ell(\nu(\xi_t)) \ge 1$.
2. Let $n_1 = 1$, and let $n_2 = \ell$ be a relevant prime. Then (B3') fails for both base indices if and only if $\nu(\xi_0) \in \ell\Gamma_0$, $\nu(\xi_1) \in \ell\Gamma_0$ and $\mu_2 \notin \ell\Gamma_0$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.25.2 and Proposition 6.25.3, with their status.

This statement is not in Lean.

*Proof.* (1) By Proposition 6.25.3 there are $l$ and a relevant prime $\ell$ with $h_\ell(\mu_l) < \min(v_\ell(n_l), h_\ell(\nu(\xi_t)))$. So $v_\ell(n_l) \ge 1$ and $h_\ell(\nu(\xi_t)) \ge 1$, and $\ell \mid n_l \mid n_2$.

(2) For $l = 1$, $v_\ell(n_1) = 0$ for each $\ell$, and the inequality holds. For $l = 2$, the only prime with $v_\ell(n_2) \ge 1$ is $\ell$, and the inequality fails if and only if $h_\ell(\mu_2) = 0$ and $h_\ell(\nu(\xi_t)) \ge 1$. Lemma 6.25.2, part 3, gives the claim. $\square$

In part 1 the prime can depend on $t$. Here are values that show this for condition 3 of Proposition 6.25.3. Let $p = 5$, $\Gamma_0 = \mathbb{Z}[1/5]$, $n_1 = 1$, $n_2 = 6$, $\mu_2 = 1$, $\nu(\xi_0) = 2$ and $\nu(\xi_1) = 3$. Then $h_\ell(\mu_2) = 0$ for each relevant prime $\ell$. For $t = 0$ the inequality of condition 3 fails at $\ell = 2$ and holds at $\ell = 3$, because $h_2(2) = 1$ and $h_3(2) = 0$. For $t = 1$ it holds at $\ell = 2$ and fails at $\ell = 3$, because $h_2(3) = 0$ and $h_3(3) = 1$. These values are arithmetic only. We do not say that a field and a tie with these values exist.

For example, if $\Gamma_0 = \mathbb{Z}[1/p]$, each prime $\ell \ne p$ is relevant, and (B1) holds. Example 6.25.18 gives values of this kind for which (B3') fails for both base indices.

### The partner root

**Lemma 6.25.5 (roots of an element of the base).** Let $x \in \mathbb{F}_0^\times$, and let $N \ge 1$ be an integer with $p \nmid N$ and $\nu(x) \in N\Gamma_0$. Choose integers $\alpha, \beta$ with $\alpha N + \beta p = 1$. Then there is $\eta \in \mathbb{F}_0$ with $\eta^N = x$, and $\eta = x^\alpha(\eta^\beta)^p$. In particular $\eta \in \mathbb{F}_0^p(x)$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.17.1, part 2, and on Definition 6.11.7, with their status.

This statement is not in Lean.

*Proof.* Choose $u \in \mathbb{F}_0^\times$ with $N\nu(u) = \nu(x)$. Then $\nu(x/u^N) = 0$. The field $\mathbb{F}_0$ is complete of rank one, $k \subseteq \mathbb{F}_0$, $\nu$ is trivial on $k$, and the residue field is $k$ (Definition 6.11.7), and $k$ is algebraically closed. So Lemma 6.17.1, part 2, with $L = \mathbb{F}_0$ and $\ell = N$ gives $\rho \in \mathbb{F}_0$ with $\rho^N = x/u^N$. Put $\eta = u\rho$. Then $\eta^N = x$, and $\eta = \eta^{\alpha N}\eta^{\beta p} = x^\alpha(\eta^\beta)^p$. $\square$

**Lemma 6.25.6 (the order of the root).** Assume (B1). Let $n \ge 1$ be an integer, and let $x \in \Gamma_0$ with $x \ne 0$. Put
$$N = \prod_{\ell \mid n,\ \ell \text{ relevant}}\ell^{h_\ell(x)}.$$
Then $N$ is a positive integer, $p \nmid N$, and $x \in N\Gamma_0$. The element $\gamma = x/N \in \Gamma_0$ satisfies $h_\ell(\gamma) = 0$ for each relevant prime $\ell \mid n$, and $n\Gamma_0 + \mathbb{Z}\gamma = \Gamma_0$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.25.1, with its status. It uses (B1) through Lemma 6.25.1, part 1, only when $p \mid n$.

This statement is not in Lean.

*Proof.* Each exponent $h_\ell(x)$ is finite by Lemma 6.25.1, part 3. The prime $p$ is not relevant, so $p \nmid N$. For each relevant $\ell \mid n$, $x \in \ell^{h_\ell(x)}\Gamma_0$, and Lemma 6.25.1, part 4, with induction on the number of primes gives $x \in N\Gamma_0$. Since $\Gamma_0$ has no torsion, $\gamma$ is unique. Let $\ell \mid n$ be relevant, and write $N = \ell^cN'$ with $c = h_\ell(x)$ and $\ell \nmid N'$. If $\gamma = \ell\gamma'$ with $\gamma' \in \Gamma_0$, then $x = \ell^{c+1}N'\gamma' \in \ell^{c+1}\Gamma_0$, which contradicts the definition of $c$. So $h_\ell(\gamma) = 0$. Put $D = \Gamma_0/\mathbb{Z}\gamma$, and let $\ell^a$ be the exact power of a prime $\ell$ in $n$. If $\ell$ is relevant, Lemma 6.25.1, part 2, says that the class of $\gamma$ generates $\Gamma_0/\ell^a\Gamma_0$, so $\ell^a\Gamma_0 + \mathbb{Z}\gamma = \Gamma_0$, that is, $\ell^aD = D$. If $\ell$ is not relevant, $\ell^a\Gamma_0 = \Gamma_0$ by Lemma 6.25.1, part 1, so again $\ell^aD = D$. Applying these factors one after the other gives $nD = D$, that is, $n\Gamma_0 + \mathbb{Z}\gamma = \Gamma_0$. $\square$

**Lemma 6.25.7 (the partner root).** Let $(\zeta, \zeta')$ be a rational coordinate system of $\mathbb{F}_0$ with $\zeta$ as the member $T$. Let $N \ge 1$ be an integer with $p \nmid N$ and $\nu(\zeta') \in N\Gamma_0$, and let $\eta$, $\alpha$ and $\beta$ be as in Lemma 6.25.5 for $x = \zeta'$.

1. $\nu(\eta) = \nu(\zeta')/N \ne 0$, and $(\zeta, \eta)$ is a rational coordinate system of $\mathbb{F}_0$ with $\zeta$ as the member $T$. It is a $p$-basis.
2. $\mathbb{F}_0^p(\eta) = \mathbb{F}_0^p(\zeta')$, and $d_0(\eta) = d_0(\zeta') - (N - 1)\nu(\eta)$. So $d_0(\eta) - d_0(\zeta') \in \Gamma_0$.
3. Let $\partial, \partial'$ be the derivations of (K1) of Section 6.19 for the $p$-basis $(\zeta, \zeta')$. Then the derivations of (K1) for the $p$-basis $(\zeta, \eta)$ are $\partial$ and $(\zeta'/(\alpha\eta))\partial'$. The first one is $\partial$. For $N \ge 2$ the second one differs from $\partial'$, because $\nu(\zeta'/(\alpha\eta)) = (N - 1)\nu(\eta) \ne 0$.
4. Assume $d_0(\zeta) - d_0(\zeta') \notin \Gamma_0$. Then $d_0(\zeta) - d_0(\eta) \notin \Gamma_0$, so Lemma 6.21.12 applies to both systems. Let $\eta$ take the index of $\zeta'$. Then each $h \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ has the same type for $(\zeta, \zeta')$ and for $(\zeta, \eta)$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.25.5, Definition 6.11.7, Lemma 6.11.9, (K1) and (K2) of Section 6.19, Proposition 6.19.3 and Lemma 6.21.12, part 1, with their status.

This statement is not in Lean.

*Proof.* (1) Since $\eta^N = \zeta'$, $\nu(\eta) = \nu(\zeta')/N$, and $\nu(\zeta') \ne 0$ because $\zeta'$ is the member $X_1$ of a rational coordinate system. So $\nu(\eta)$ alone is linearly independent over $\mathbb{Q}$. The field $k(\zeta, \eta)$ contains $\zeta' = \eta^N$, so it contains the dense field $k(\zeta, \zeta')$, and it is dense. The element $\eta$ is algebraic over $k(\zeta, \zeta')$, so $k(\zeta, \eta)$ has the transcendence degree $2$ over $k$, and $\zeta, \eta$ are algebraically independent over $k$. So $(\zeta, \eta)$ is a rational coordinate system with $\zeta$ as the member $T$ (Definition 6.11.7). It is a $p$-basis by Lemma 6.11.9, part 1.

(2) By Lemma 6.25.5, $\eta \in \mathbb{F}_0^p(\zeta')$, and $\zeta' = \eta^N \in \mathbb{F}_0^p(\eta)$. So the two fields are equal. The derivations $\partial, \partial'$ are $0$ on $\mathbb{F}_0^p$, and $\eta = \zeta'^\alpha(\eta^\beta)^p$. So $\partial\eta = 0$ and $\partial'\eta = \alpha\zeta'^{\alpha - 1}(\eta^\beta)^p = \alpha\eta/\zeta'$, where the integer $\alpha$ acts through its image in $k$. Since $\alpha N \equiv 1$ modulo $p$, this image is not $0$, and $\nu(\alpha) = 0$. By (K2), $d\eta = (\alpha\eta/\zeta')\,d\zeta'$. Proposition 6.19.3, parts 1 and 3, gives $d_0(\eta) = |d\eta| = \nu(\eta) - \nu(\zeta') + |d\zeta'| = d_0(\zeta') - (N - 1)\nu(\eta)$. This agrees with Lemma 6.17.15 for $z = \eta$ and $n = N$.

(3) By (K1), each derivation $D$ of $\mathbb{F}_0$ is $D = D(\zeta)\partial + D(\zeta')\partial'$. The first derivation of (K1) for $(\zeta, \eta)$ is $1$ at $\zeta$ and $0$ at $\eta$, so it is $0$ at $\zeta' = \eta^N$, and it is $\partial$. The second is $0$ at $\zeta$ and $1$ at $\eta$, so it takes the value $N\eta^{N-1} = \zeta'/(\alpha\eta)$ at $\zeta'$, because $N = \alpha^{-1}$ in $k$. So it is $(\zeta'/(\alpha\eta))\partial'$.

(4) By part 2, $d_0(\zeta) - d_0(\eta) \in d_0(\zeta) - d_0(\zeta') + \Gamma_0$, and this coset is not $\Gamma_0$. So Lemma 6.21.12 applies to $\mathbb{F}_0$ with $m = 1$ and each of the two systems. By part 1 of that lemma, if $h$ has the type $j$ for a system $\zeta^*$, then $d_0(h) = \nu(\partial^*_jh) + d_0(\zeta^*_j)$ with $\partial^*_jh \ne 0$, so $d_0(h) \in d_0(\zeta^*_j) + \Gamma_0$. The two cosets of a system are different, so the type of $h$ is the index whose coset contains $d_0(h)$. The cosets of $(\zeta, \eta)$ are $d_0(\zeta) + \Gamma_0$ and $d_0(\eta) + \Gamma_0 = d_0(\zeta') + \Gamma_0$, which are the cosets of $(\zeta, \zeta')$ with the same indices. $\square$

Part 3 shows that the derivations of (K1) change with the system when $N \ge 2$. Part 4 does not compare derivations: the type depends only on the cosets of the distances.

**Lemma 6.25.8 (the normal form with less divisibility).** Let $\xi \in \mathbb{F}_0^\times$, let $v_1, \dots, v_r \in \mathbb{Z}^J$ be linearly independent over $\mathbb{Q}$, let $e_1 \mid \dots \mid e_r$ be the invariant factors of the matrix $V$ with the rows $v_1, \dots, v_r$, and let $f_1, \dots, f_r \in \mathbb{F}_0^\times$. Put $D = \Gamma_0/\mathbb{Z}\nu(\xi)$, and assume $e_rD = D$. Then there are $\psi \in (\mathbb{F}_0^\times)^J$, integers $j_1, \dots, j_r$, elements $\rho_1, \dots, \rho_r \in k^\times$ and $\sigma_1, \dots, \sigma_r \in \mathbb{F}_0$ with $\nu(\sigma_l) > 0$ such that
$$f_l = \rho_l\,\xi^{j_l}\,\psi^{v_l}\,(1 + \sigma_l) \quad \text{for } 1 \le l \le r.$$

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. Its proof is the proof of Lemma 6.21.15 with one change, and it depends on Definition 6.11.7, with its status.

This statement is not in Lean.

*Proof.* Let $V = P\Delta Q$ be the Smith normal form. Let $c \in D^r$ be the family of the classes of $\nu(f_1), \dots, \nu(f_r)$, and put $c' = P^{-1}c$. For $l \le r$, $e_l \mid e_r$, so $e_lD \supseteq e_rD = D$, and there is $\theta'_l \in D$ with $e_l\theta'_l = c'_l$. This is the only place where the proof of Lemma 6.21.15 uses the divisibility of $D$. Put $\theta'_j = 0$ for the other indices and $\theta = Q^{-1}\theta' \in D^J$. Then $V\theta = P\Delta\theta' = Pc' = c$. Lift each $\theta_j$ to an element of $\Gamma_0$, and choose $\psi_j \in \mathbb{F}_0^\times$ with this value. Then $\nu(f_l) - v_l \cdot \nu(\psi) = j_l\nu(\xi)$ with $j_l \in \mathbb{Z}$. So $f_l/(\xi^{j_l}\psi^{v_l})$ has the value $0$. Its residue is an element $\rho_l \in k^\times$, because the residue field of $\mathbb{F}_0$ is $k$, and $f_l/(\rho_l\xi^{j_l}\psi^{v_l}) = 1 + \sigma_l$ with $\nu(\sigma_l) > 0$. $\square$

### The main theorem

**Theorem 6.25.9 (the ties over a base with two cosets, without divisible groups).** Assume (B1), (B2) and (B3$^\circ$), and let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a tie. Put $A = A(s)$ and $A_p = A \cap p\mathbb{Z}^J$.

1. $A_p$ has one or two elements. If it has two elements, their coefficients have different types. So $|A| \in \{2, 3\}$.
2. If $|A| = 2$, then $s \in \mathcal{S}(\mathbb{F})$.
3. Let $|A| = 3$, so $A = \{pb, pb', a_1\}$ with $b \ne b'$ and $a_1 \notin p\mathbb{Z}^J$. Assume that $v_1 = b' - b$ and $v_2 = a_1 - pb$ are linearly independent over $\mathbb{Q}$. Then $s \in \mathcal{S}(\mathbb{F})$.

No condition on the values $\nu(f_1)$ and $\nu(f_2)$ is needed, and (B3') need not hold for any base index.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemmas 6.25.5 to 6.25.8, on Lemma 6.25.1 through Lemma 6.25.6, on Lemma 6.21.12, on Theorem 6.21.16 and its proof, on (D2) of Section 6.15 and Corollary 6.15.5, Lemmas 6.16.7 and 6.16.17, Propositions 6.16.4, 6.16.18 and 6.16.19, Remark 6.12.5, Proposition 6.11.11, parts 3 and 4, and Lemma 6.17.1, part 2, with their status. It does not use (G), (U2), Theorem 3.48.7 or Proposition 6.11.11, part 5.

This statement is not in Lean.

*Proof.* (1) The proof of Theorem 6.21.16, part 1, uses only the types of Lemma 6.21.12, part 1, which need (B2), and Proposition 6.16.18, part 1. So it applies.

We prove parts 2 and 3 together. We follow the proof of Theorem 6.21.16 with a new rational coordinate system of $\mathbb{F}_0$.

The choice. Choose $pb \in A_p$, and let $i$ be the type of $g_{pb}$ for $(\xi_0, \xi_1)$ and $i'$ the other index. Let $v_1 = b' - b$ and $v_2 = a_1 - pb$, for those of $pb'$ and $a_1$ that are present. By the proof of Theorem 6.21.16, Step 2, the vectors that are present are not $0$ and are linearly independent over $\mathbb{Q}$; for $|A| = 3$ this is the hypothesis of part 3. Let $r \in \{1, 2\}$ be their number, and let $n$ be the last invariant factor of the matrix with these vectors as rows. The value $\nu(\xi_{i'})$ is not $0$: for $i' = 1$ because $\xi_1$ is the member $X_1$, and for $i' = 0$ by (B3$^\circ$). Let $N$ and $\gamma = \nu(\xi_{i'})/N$ be as in Lemma 6.25.6 for $n$ and $x = \nu(\xi_{i'})$. The pair $(\xi_i, \xi_{i'})$ is a rational coordinate system with $\xi_i$ as the member $T$: for $i = 0$ by the setting, and for $i = 1$ by (B3$^\circ$). Lemma 6.25.5 and Lemma 6.25.7 with $(\zeta, \zeta') = (\xi_i, \xi_{i'})$ give $\eta \in \mathbb{F}_0$ with $\eta^N = \xi_{i'}$ such that $(\xi_i, \eta)$ is a rational coordinate system with $\xi_i$ as the member $T$, $\nu(\eta) = \gamma$, and $d_0(\eta) = \delta_{i'} - (N - 1)\gamma$. Let $\xi^*$ be this system, with $\xi^*_i = \xi_i$ and $\xi^*_{i'} = \eta$, and put $\delta^*_t = d_0(\xi^*_t)$. So $\delta^*_i = \delta_i$ and $\delta^*_{i'} = \delta_{i'} - (N - 1)\gamma$. By Lemma 6.25.7, part 4, with (B2), the distances $\delta^*_0, \delta^*_1$ lie in different cosets of $\Gamma_0$, and each coefficient $g_a$ with $a \in A_p$ has the same type $i(a)$ for $\xi^*$ as for $(\xi_0, \xi_1)$.

Step 1. Lemma 6.21.12, part 2, applies to $\mathbb{F}_0$ with the system $\xi^*$, by (B1) and Lemma 6.25.7, part 4. For $a \in A_p$ it gives $\lambda_a \in \mathbb{F}_0^\times$ and $h_a \in \mathbb{F}_0$ with $g_a = \lambda_a^p\xi^*_{i(a)} + h_a$, $d_0(g_a) = p\nu(\lambda_a) + \delta^*_{i(a)}$ and $d_0(h_a) > d_0(g_a)$. The rest of Step 1 uses Lemma 6.16.7, (D2) of Section 6.15, Corollary 6.15.5, Lemma 6.16.17, part 4, and Proposition 6.16.18, part 2, and none of them depends on the system of $\mathbb{F}_0$. So Step 1 gives the element $s'$ and the equations (1) of the proof of Theorem 6.21.16, with $\xi^*$ and $\delta^*$ in place of $\xi$ and $\delta$.

Step 2. With the same base index $pb$, put $f_1 = \lambda_{pb'}/\lambda_{pb}$ and $f_2 = g_{a_1}/\lambda_{pb}^p$ for the elements $\lambda_a$ of Step 1. Then $s' = (\lambda_{pb}z^b)^ps''$ with
$$s'' = \xi_i + f_1^p\eta z^{pv_1} + f_2z^{v_2}, \qquad \delta_i = p\nu(f_1) + \delta^*_{i'} + pv_1 \cdot w = \nu(f_2) + v_2 \cdot w, \tag{2*}$$
without the absent terms. By Proposition 6.11.11, part 3, $s' \in \mathcal{S}$ if and only if $s'' \in \mathcal{S}$.

Step 3. Put $D = \Gamma_0/\mathbb{Z}\gamma = \Gamma_0/\mathbb{Z}\nu(\eta)$. By Lemma 6.25.6, $nD = D$, and $n$ is the last invariant factor of the vectors that are present. Lemma 6.25.8 with $\xi = \eta$ gives $\psi \in (\mathbb{F}_0^\times)^J$, integers $j_l$, $\rho_l \in k^\times$ and $\sigma_l$ with $\nu(\sigma_l) > 0$ and $f_l = \rho_l\eta^{j_l}\psi^{v_l}(1 + \sigma_l)$ for the $l$ that are present. This holds for all values of $\nu(f_1)$ and $\nu(f_2)$. Put $Z_j = \psi_jz_j$ and $w'_j = w_j + \nu(\psi_j)$. By Proposition 6.16.19, part 3, $w'$ is independent modulo $\Gamma_0 \otimes \mathbb{Q}$, $\mathbb{F} = \mathbb{F}_0\langle Z\rangle$ with the weights $w'$, and the numbers $e_a$ do not change. As in Step 3 of the proof of Theorem 6.21.16, $s'' = s_0 + r_2$ with
$$s_0 = \xi_i + \rho_1^p\eta^{pj_1+1}Z^{pv_1} + \rho_2\eta^{j_2}Z^{v_2}, \qquad r_2 = \rho_1^p\eta^{pj_1+1}Z^{pv_1}\sigma_1^p + \rho_2\eta^{j_2}Z^{v_2}\sigma_2,$$
without the absent terms.

Step 4. This is Step 4 of the proof of Theorem 6.21.16 with $\eta$ in place of $\xi_{i'}$ and $\delta^*_{i'}$ in place of $\delta_{i'}$. The indices $0$, $pv_1$ and $v_2$ are pairwise different. At $0$ the coefficient of $s_0$ is $\xi_i$, with $e_0(s_0) = \delta_i$. At $pv_1$, Lemma 6.16.17, part 2, gives $e_{pv_1}(s_0) = pj_1\gamma + \delta^*_{i'} + pv_1 \cdot w'$, and since $\nu(f_1) = j_1\gamma + v_1 \cdot \nu(\psi)$, this is $p\nu(f_1) + \delta^*_{i'} + pv_1 \cdot w = \delta_i$ by (2*). At $v_2$, $e_{v_2}(s_0) = j_2\gamma + v_2 \cdot w' = \nu(f_2) + v_2 \cdot w = \delta_i$ by (2*). So by Lemma 6.16.7, parts 3 and 4, $s_0 \notin \mathbb{F}^p$ and $d(s_0) = \delta_i$. Also $e_{pv_1}(r_2) = \delta_i + p\nu(\sigma_1)$, $e_{v_2}(r_2) = \delta_i + \nu(\sigma_2)$, and the other numbers $e_a(r_2)$ are $\infty$. So $\operatorname{dist}(r_2, \mathbb{F}^p) > d(s_0)$, and Corollary 6.15.5 gives that $s'' \in \mathcal{S}$ if and only if $s_0 \in \mathcal{S}$.

Step 5. By Lemma 6.25.7, part 1, $(\xi_i, \eta)$ is a rational coordinate system of $\mathbb{F}_0$ with $\xi_i$ as the member $T$. By Proposition 6.16.4, part 1, for the data $\mathbb{F}_0$, $(\xi_i, \eta)$, $w'$ and $Z$, the family $(\xi_i, \eta, Z)$ is a rational coordinate system of $\mathbb{F}$ with $T = \xi_i$. The element $s_0 - \xi_i$ lies in $k(\eta, Z)$, because $\rho_l \in k$. So $k(s_0, \eta, Z) = k(\xi_i, \eta, Z)$, and the values of $\eta$ and of the $Z_j$ are those of the system $(\xi_i, \eta, Z)$, so they are linearly independent over $\mathbb{Q}$. By Remark 6.12.5, part 2, $(s_0, \eta, Z)$ is a rational coordinate system of $\mathbb{F}$ with $T = s_0$, and $s_0 \in \mathcal{S}$ by Proposition 6.11.11, part 4. Going back through Steps 4, 2 and 1 gives $s \in \mathcal{S}(\mathbb{F})$. $\square$

The proof uses (B3$^\circ$) in two places: $\nu(\xi_{i'}) \ne 0$, so that $N$ is finite, and the fact that $(\xi_i, \xi_{i'})$ is a rational coordinate system with $\xi_i$ as the member $T$ for both values of $i$. It uses no extension of $\mathbb{F}_0$: the root $\eta$ lies in $\mathbb{F}_0$. If $N = 1$, then $\eta = \xi_{i'}$, and the proof is the proof of Theorem 6.21.16 with Lemma 6.25.8 in place of Lemma 6.21.15.

We compare the new coefficients with the old ones. Let $f_1^{\mathrm{old}}$ and $f_2^{\mathrm{old}}$ be the elements of Step 2 for the system $(\xi_0, \xi_1)$ and the same base index. The two equations for $d_0(g_{pb})$ give the same value $\nu(\lambda_{pb})$, because $\delta^*_i = \delta_i$. The two equations for $d_0(g_{pb'})$ give values $\nu(\lambda_{pb'})$ that differ by $(N - 1)\gamma/p$, because $\delta_{i'} - \delta^*_{i'} = (N - 1)\gamma$. So $\nu(f_2) = \nu(f_2^{\mathrm{old}})$ and $\nu(f_1) = \nu(f_1^{\mathrm{old}}) + (N - 1)\gamma/p$, which lies in $\Gamma_0$ by (B1).

**Remark 6.25.10 (the first case in which (B3') fails).** Assume (B3$^\circ$). In the setting of Corollary 6.25.4, part 2, let (B3') fail for both base indices, and choose a base index $pb$ with the partner coordinate $\xi_{i'}$. Then $n = n_2 = \ell$, and $N = \ell^c$ with $c = h_\ell(\nu(\xi_{i'})) \ge 1$. So $\eta$ is an $\ell^c$-th root of $\xi_{i'}$ in $\mathbb{F}_0$, and $\nu(\eta) \notin \ell\Gamma_0$, so $\ell\Gamma_0 + \mathbb{Z}\nu(\eta) = \Gamma_0$. Step 3 of the proof of Theorem 6.25.9 gives the normal form with $\xi = \eta$. So the condition of (B3') holds for the system $(\xi_i, \eta)$, the base index $pb$ and the partner coordinate $\eta$, whatever $\mu_2$ is. In particular the roots $\xi_0^{1/\ell}$ and $\xi_1^{1/\ell}$ lie in $\mathbb{F}_0$ in this case.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Corollary 6.25.4, Lemmas 6.25.1, 6.25.5 and 6.25.6 and Theorem 6.25.9 and its proof, with their status.

This statement is not in Lean.

*Proof.* The only relevant prime that divides $n_2 = \ell$ is $\ell$, so $N = \ell^c$ with $c = h_\ell(\nu(\xi_{i'}))$, and $c \ge 1$ by Corollary 6.25.4, part 2. By Lemma 6.25.6, $h_\ell(\nu(\eta)) = 0$, and Lemma 6.25.1, part 2, with $a = 1$ gives $\ell\Gamma_0 + \mathbb{Z}\nu(\eta) = \Gamma_0$. The normal form $f_l = \rho_l\eta^{j_l}\psi^{v_l}(1 + \sigma_l)$ of Step 3 gives $\nu(f_l) = j_l\nu(\eta) + v_l \cdot \nu(\psi)$, which is the condition of (B3') with $\varphi = \nu(\psi)$. For the last sentence, $\nu(\xi_t) \in \ell\Gamma_0$ for $t = 0, 1$ by Corollary 6.25.4, part 2, and Lemma 6.25.5 with $N = \ell$ applies, because $\ell \ne p$. $\square$

**Remark 6.25.11 (the statements of Sections 6.21 and 6.24 on the fixed system).** Theorem 6.25.9 changes the rational coordinate system of the base, and the statements of Sections 6.21 and 6.24 below are about a fixed system. So Theorem 6.25.9 does not contradict them, and they stay true as they are written.

1. Remark 6.21.18 says that Lemma 6.21.15 needs the divisible groups of (B3). This is a statement on the normal form with $\xi \in \{\xi_0, \xi_1\}$. Theorem 6.25.9 uses the normal form with $\xi = \eta$ instead.
2. Remark 6.21.19, part 3, says that the method of Theorem 6.21.16, with one normal form for both coefficients, decides a tie with three terms on one line only if $\Lambda \in \mathbb{Z}\nu(\xi_0) \cup \mathbb{Z}\nu(\xi_1)$. This is a statement on the fixed system and on the ties on one line. Theorem 6.25.9, part 3, treats only linearly independent vectors.
3. Section 6.21 lists the ties with three terms on one line with $\Lambda \notin \mathbb{Z}\nu(\xi_0) \cup \mathbb{Z}\nu(\xi_1)$ as undecided. This section does not decide them either.
4. Corollary 6.24.18 and Remark 6.24.19 leave some ties undecided by the arguments of Section 6.24. Corollaries 6.25.15 to 6.25.17 decide a part of them with Theorem 6.25.9.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It compares statements, and it depends on Remarks 6.21.18 and 6.21.19, Corollary 6.24.18 and Remark 6.24.19 as they are written.

This statement is not in Lean.

*Proof.* Each part reads the cited statements and the proof of Theorem 6.25.9, and it needs no other proof. $\square$

### Consequences over a base with (B1), (B2) and (B3$^\circ$)

**Corollary 6.25.12 (Corollary 6.21.17 without the divisible groups).** Assume (B1), (B2) and (B3$^\circ$), and assume (N1) or (N2) of Corollary 6.21.17. Then $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$ for each finite $J$ that is not empty and all weights $w$ independent modulo $\Gamma_0 \otimes \mathbb{Q}$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Theorem 6.25.9, on Theorem 6.21.13, on Theorem 6.16.10 and on the proof of Corollary 6.21.17, with their status.

This statement is not in Lean.

*Proof.* We follow the proof of Corollary 6.21.17. If $s$ has no tie, Theorem 6.16.10 with (UP) for $\mathbb{F}_0$ gives $s \in \mathcal{S}(\mathbb{F})$, and Theorem 6.21.13 gives (UP) for $\mathbb{F}_0$ from (B1) and (B2). If $|A(s)| = 2$, Theorem 6.25.9, part 2, gives $s \in \mathcal{S}(\mathbb{F})$. If $|A(s)| = 3$, the proof of Corollary 6.21.17 shows that (N1) excludes this case and that (N2) makes $v_1, v_2$ linearly independent. That part of the proof uses only the equations (2) and $\Gamma_0 \subseteq \mathbb{Q}\nu(\xi_1)$, and $\nu(\xi_1) \ne 0$ because $\xi_1$ is the member $X_1$. Theorem 6.25.9, part 3, gives $s \in \mathcal{S}(\mathbb{F})$. $\square$

**Proposition 6.25.13 (independent ties with three terms need (N2)).** Assume (B1) and (B2). Assume that some $s \in \mathbb{F} \setminus \mathbb{F}^p$ has a tie with three terms whose vectors $v_1, v_2$ are linearly independent over $\mathbb{Q}$. Then $\nu(\xi_1)$, $\delta_0$ and $\delta_1$ are linearly independent over $\mathbb{Q}$, which is (N2) of Corollary 6.21.17.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Steps 1 and 2 of the proof of Theorem 6.21.16, with their status.

This statement is not in Lean.

*Proof.* Let $a\nu(\xi_1) + b\delta_i + c\delta_{i'} = 0$ with rational numbers $a, b, c$. Since $\nu(\xi_1) \ne 0$ and the rational rank is one, $\Gamma_0 \otimes \mathbb{Q} = \mathbb{Q}\nu(\xi_1)$ in $\mathbb{R}$. By the equations (2), $pv_1 \cdot w \equiv \delta_i - \delta_{i'}$ and $v_2 \cdot w \equiv \delta_i$ modulo $\Gamma_0 \otimes \mathbb{Q}$. So
$$(-cp\,v_1 + (b + c)\,v_2) \cdot w \equiv -c(\delta_i - \delta_{i'}) + (b + c)\delta_i = b\delta_i + c\delta_{i'} \equiv 0$$
modulo $\Gamma_0 \otimes \mathbb{Q}$. Multiply by a common denominator. Since $w$ is independent modulo $\Gamma_0 \otimes \mathbb{Q}$, $-cpv_1 + (b + c)v_2 = 0$. Since $v_1, v_2$ are linearly independent, $c = 0$ and $b = 0$. Then $a\nu(\xi_1) = 0$, so $a = 0$. $\square$

Section 6.21 states that it knows no base field with (B1), (B2), (B3) and (N2) (the text after Corollary 6.21.17). We do not know whether a base field with (B1), (B2), (B3$^\circ$) and (N2) exists. So we do not know whether the ties of Theorem 6.25.9, part 3, occur over any base field. Theorem 6.25.9 does not depend on this question.

**Remark 6.25.14 (the closed ball at the coordinate does not reach these ties).** Assume (B1), (B2) and (B3$^\circ$). Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a tie with three terms, and let $i$, $i'$, $f_1$, $f_2$ and $s''$ be as in the setting, for the system $(\xi_0, \xi_1)$.

1. $\delta_{i'} \notin \Gamma_0 \otimes \mathbb{Q}$, and $\nu(\xi_{i'}) < \delta_{i'}$.
2. $\nu(s'' - \xi_i) = \delta_i - \delta_{i'} + \nu(\xi_{i'}) < \delta_i = d(\xi_i)$.
3. For each $b \in \mathbb{F}$, $\nu(s'' - b^p - \xi_i) < \delta_i$.

So Remark 6.21.3, part 1, does not apply to $s''$ or to any $s'' - b^p$ with the coordinate $\xi_i$. Theorem 6.21.2 with the rational coordinate system $(\xi_i, \xi_{i'}, z)$ of $\mathbb{F}$ and the coordinate $\xi_i$ does not apply to them either: if a number $C$ as in Theorem 6.21.2 exists, then $C \ge d(\xi_i)$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Proposition 6.24.1, part 3, Steps 1 and 2 of the proof of Theorem 6.21.16, Propositions 6.16.3 and 6.16.4, Lemmas 6.16.7 and 6.16.17, part 2, Theorem 6.21.2 and Remark 6.21.3, with their status.

This statement is not in Lean.

*Proof.* (1) By Proposition 6.24.1, part 3, $d_0(g_{pb'}) \notin \Gamma_0 \otimes \mathbb{Q}$. By Step 1, $d_0(g_{pb'}) = p\nu(\lambda_{pb'}) + \delta_{i'}$, so $\delta_{i'} \notin \Gamma_0 \otimes \mathbb{Q}$. Also $\nu(\xi_{i'}) = \nu(\xi_{i'} - 0^p) \le \delta_{i'}$, and $\nu(\xi_{i'}) \in \Gamma_0$, so the inequality is strict.

(2) The element $s'' - \xi_i$ has the two terms at $pv_1$ and $v_2$. By Proposition 6.16.3, part 1, its value is the smaller of the values of the terms. By (2), the term at $pv_1$ has the value $p\nu(f_1) + \nu(\xi_{i'}) + pv_1 \cdot w = \delta_i - \delta_{i'} + \nu(\xi_{i'})$, which is smaller than $\delta_i$ by part 1. The term at $v_2$ has the value $\nu(f_2) + v_2 \cdot w = \delta_i$. By Lemma 6.16.7, $d(\xi_i) = d_0(\xi_i) = \delta_i$.

(3) By Proposition 6.16.3, part 4, the coefficient of $b^p$ at $pv_1$ is $c^p$ with $c = c_{v_1}(b) \in \mathbb{F}_0$. The coefficient of $\xi_i$ at $pv_1$ is $0$, since $v_1 \ne 0$, and $pv_1 \ne v_2$, since $v_2 \notin p\mathbb{Z}^J$. So the coefficient of $s'' - b^p - \xi_i$ at $pv_1$ is $f_1^p\xi_{i'} - c^p$. Its value is at most $d_0(f_1^p\xi_{i'}) = p\nu(f_1) + \delta_{i'}$ (Lemma 6.16.17, part 2), and it lies in $\Gamma_0$, while $p\nu(f_1) + \delta_{i'} \notin \Gamma_0$ by part 1. So the value is smaller than $p\nu(f_1) + \delta_{i'}$. By Proposition 6.16.3, part 3, $\nu(s'' - b^p - \xi_i) \le \nu(f_1^p\xi_{i'} - c^p) + pv_1 \cdot w < p\nu(f_1) + \delta_{i'} + pv_1 \cdot w = \delta_i$.

For the last claims: by (B3$^\circ$) and Proposition 6.16.4, part 1, $(\xi_i, \xi_{i'}, z)$ is a rational coordinate system of $\mathbb{F}$. Remark 6.21.3, part 1, needs that the value of the difference of the element and $\xi_i$ is larger than $d(\xi_i)$, which fails by parts 2 and 3. Let $\vartheta$ be the number $\vartheta_j$ of Remark 6.21.3 for the coordinate $\xi_i$. A number $C$ as in Theorem 6.21.2 satisfies $\vartheta \le C$, so $\vartheta$ is finite, and Remark 6.21.3, part 2, gives $d(\xi_i) \le \vartheta \le C$. By parts 2 and 3, the elements $s''$ and $s'' - b^p$ have $\nu(s'' - \xi_i) < d(\xi_i) \le C$ and $\nu(s'' - b^p - \xi_i) < d(\xi_i) \le C$, so the condition of Theorem 6.21.2 fails for them. $\square$

By Proposition 6.11.11, part 3, $s''$ and $s'' - b^p$ lie in $\mathcal{S}$ together. So no element of $s'' + \mathbb{F}^p$ lies in the closed ball of Theorem 6.21.2 at $\xi_i$. Proposition 6.11.11, part 5, does not apply to $s''$ either (Proposition 6.16.18, part 4). This is why Theorem 6.25.9 changes the partner coordinate and keeps the method of Theorem 6.21.16.

### The combination with Section 6.24

**Corollary 6.25.15 (ties with two terms).** Assume (G) and (B1). Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a tie with two terms. Then $s \in \mathcal{S}(\mathbb{F})$.

1. This holds for a mixed tie with a vector $v = nv_0$, $v_0$ primitive and $n \ge 2$, without the value condition of Proposition 6.24.13, part 1.
2. This holds for a pure tie, without the value condition of Proposition 6.24.13, part 2.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It has the status of Corollary 6.13.10, through Lemma 6.24.11 and Theorem 6.24.5. It depends on Theorem 6.24.12 and its proof, the proof of Proposition 6.24.13, part 1, Proposition 6.24.1, Theorem 6.25.9, Lemmas 6.25.5 to 6.25.7, Propositions 6.16.4 and 6.16.19, Lemma 6.16.7, Corollary 6.15.5, Remark 6.12.5 and Proposition 6.11.11, with their status. It does not use (U2).

This statement is not in Lean.

*Proof.* (1) Let the tie be mixed, $A(s) = \{pb, a_1\}$ with $a_1 \notin p\mathbb{Z}^J$, and $v = a_1 - pb$. If $v$ is primitive, Theorem 6.24.12, part 1, gives $s \in \mathcal{S}(\mathbb{F})$. Let $v = nv_0$ with $v_0$ primitive and $n \ge 2$. Then $p \nmid n$, because $v \notin p\mathbb{Z}^J$. Let $(y, y')$, $c$ and $q = g_{a_1}/c^p$ be as in the proof of Theorem 6.24.12, part 1. As there, it is enough to show $s_* = y + qz^v \in \mathcal{S}$, and $s_* \notin \mathbb{F}^p$. The pair $(y, y')$ is a rational coordinate system with $y$ as the member $T$, so $\nu(y') \ne 0$. Lemma 6.25.6 for $n$ and $x = \nu(y')$ gives $N$ and $\gamma = \nu(y')/N$ with $n\Gamma_0 + \mathbb{Z}\gamma = \Gamma_0$. Lemma 6.25.5 gives $y'' \in \mathbb{F}_0$ with $y''^N = y'$, and Lemma 6.25.7, part 1, with $(\zeta, \zeta') = (y, y')$ shows that $(y, y'')$ is a rational coordinate system of $\mathbb{F}_0$ with $y$ as the member $T$ and $\nu(y'') = \gamma$. So $\nu(q) = n\varphi + j\gamma$ with $\varphi \in \Gamma_0$ and $j \in \mathbb{Z}$. Now we follow the proof of Proposition 6.24.13, part 1, with $y''$ in place of $y'$. Choose $f \in \mathbb{F}_0^\times$ with $\nu(f) = \varphi$. The element $q/(y''^jf^n)$ has the value $0$; let $\rho \in k^\times$ be its residue, so $q = \rho y''^jf^n(1 + u)$ with $\nu(u) > 0$. Take $\kappa \in \mathbb{Z}^J$ with $v_0 \cdot \kappa = 1$, and put $Z_j = f^{\kappa_j}z_j$. By Proposition 6.16.19, part 3, $\mathbb{F} = \mathbb{F}_0\langle Z\rangle$ with weights $w'$ independent modulo $\Gamma_0 \otimes \mathbb{Q}$, and the numbers $e_a$ do not change. Now $Z^v = f^nz^v$, so $s_* = s_0 + r_2$ with
$$s_0 = y + \rho y''^jZ^v, \qquad r_2 = \rho uy''^jZ^v.$$
In the coordinates $Z$ the element $r_2$ has one coefficient that is not $0$, at $v \notin p\mathbb{Z}^J$, and $e_v(r_2) = \nu(u) + e_v(s_*)$. By Lemma 6.16.7, part 3, $\operatorname{dist}(r_2, \mathbb{F}^p) = e_v(r_2) > e_v(s_*) \ge d(s_*)$. By (D2) of Section 6.15 and Corollary 6.15.5, $s_0 \notin \mathbb{F}^p$, and $s_* \in \mathcal{S}$ if and only if $s_0 \in \mathcal{S}$. By Proposition 6.16.4, part 1, for the data $\mathbb{F}_0$, $(y, y'')$, $w'$ and $Z$, the family $(y, y'', Z)$ is a rational coordinate system of $\mathbb{F}$ with $T = y$. Since $\rho y''^jZ^v \in k(y'', Z)$, $k(s_0, y'', Z) = k(y, y'', Z)$, and the values of $y''$ and of the $Z_j$ are linearly independent over $\mathbb{Q}$. By Remark 6.12.5, part 2, $(s_0, y'', Z)$ is a rational coordinate system of $\mathbb{F}$ with $T = s_0$, and $s_0 \in \mathcal{S}$ by Proposition 6.11.11, part 4. So $s \in \mathcal{S}(\mathbb{F})$.

(2) Let the tie be pure. By Proposition 6.24.1, part 2, $D_0$ meets two different cosets of $\Gamma_0$. By (G), Theorem 6.24.5 gives a rational coordinate system $(t, x)$ in either order with $d_0(t) - d_0(x) \notin \Gamma_0$. Put $\xi_0 = t$ and $\xi_1 = x$. Then (B2) and (B3$^\circ$) hold, by the text after Theorem 6.24.5, and (B1) holds by hypothesis. The tie of $s$ does not depend on the system of $\mathbb{F}_0$. Theorem 6.25.9, part 2, gives $s \in \mathcal{S}(\mathbb{F})$. $\square$

Part 1 uses no coset condition, because a mixed tie with two terms has only one index in $p\mathbb{Z}^J$. For a mixed tie the proof of Proposition 6.24.13, part 1, uses of $y'$ only two facts: $(y, y')$ is a rational coordinate system with $y$ as the member $T$, and $\nu(q) \in n\Gamma_0 + \mathbb{Z}\nu(y')$. The root $y''$ keeps the first fact and makes the second one hold for each value of $q$.

**Corollary 6.25.16 (the final statement).** Assume (G) and (U2). Let $\mathbb{F}_0$ be a rational complete field of rational rank one of the analytic regime, and let $\mathbb{F} = \mathbb{F}_0\langle z\rangle$ be as in Definition 6.16.2, with $J$ finite and not empty. Then $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$. In particular, the exception of Corollary 6.24.18 does not occur: each element with a tie with three terms whose vectors are linearly independent and for which (B3') fails for both base indices lies in $\mathcal{S}(\mathbb{F})$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Theorem 6.25.9, Theorem 6.24.5, Propositions 6.24.1, 6.24.14 and 6.24.22, and Theorem 6.16.10, with their status. So it depends on Corollary 6.13.10, on Remark 6.11.14, part 2, and on Remark 6.21.21, parts 3 and 4, with their status. So it depends on the readings (G1) to (G4), on the quoted Theorem 6.13.4 and Proposition 6.13.5, on Theorem 3.48.7, and on Proposition 3.50.7, which uses Theorem 3.47.2 in case (a) when the value group is not finitely generated. This is so for the field $\mathbb{B}$ of Proposition 6.24.14 under (B1).

This statement is not in Lean.

*Proof.* Let $s \in \mathbb{F} \setminus \mathbb{F}^p$. If $s$ has no tie, Theorem 6.16.10 gives $s \in \mathcal{S}(\mathbb{F})$, with (UP) for $\mathbb{F}_0$ from Corollary 6.13.10 under (G). By Proposition 6.24.1, part 1, a tie has two or three terms. A tie with two terms, and a tie with three terms whose vectors are linearly dependent, are decided by Proposition 6.24.14, which uses (U2). Let $s$ have a tie with three terms whose vectors $v_1, v_2$ are linearly independent for one base index. They are then linearly independent for the other base index too, because the other base index gives $-v_1$ and $v_2 - pv_1$. By Proposition 6.24.22, $\Gamma_0 = p\Gamma_0$, so (B1) holds. By Proposition 6.24.1, part 3, $D_0$ meets two different cosets of $\Gamma_0$. By (G), Theorem 6.24.5 gives a rational coordinate system $(t, x)$ in either order with $d_0(t) - d_0(x) \notin \Gamma_0$. With $\xi_0 = t$ and $\xi_1 = x$, (B2) and (B3$^\circ$) hold by the text after Theorem 6.24.5. The tie of $s$ and its vectors do not depend on the system of $\mathbb{F}_0$. Theorem 6.25.9, part 3, gives $s \in \mathcal{S}(\mathbb{F})$. $\square$

We say what this corollary is and what it is not. If (B1) holds, then $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = |J| < m = 1 + |J|$ by Proposition 6.16.4, part 5, so $\mathbb{F}$ is in the open class of Section 6.12, and Proposition 6.12.1, part 2, does not apply to it. So for $|J| \ge 2$ the corollary gives (UP) for a family of special fields of the open class of rational rank $m \ge 3$, under (G) and (U2) and with the status above. The part of the corollary that goes beyond Corollaries 6.24.18 and 6.24.21 is only about the ties with three terms whose vectors are linearly independent, and we do not know a base field over which such a tie occurs (Proposition 6.25.13 and the text after it). If $\Gamma_0 \ne p\Gamma_0$, then $\mathbb{F}$ is not in the open class, and Corollary 6.24.21 already gives the equality. For $|J| = 1$ the field $\mathbb{F}$ has the rational rank $2$, and the equality is (U2) itself. The corollary is not (UP) for general fields of rational rank $m \ge 3$. Theorem 7.14.1 solves Problem 6.11.13 by another route. The fields $\mathbb{F}_0\langle z\rangle$ are special: their valuation is the Gauss valuation on the spectator coordinates, and their base has rational rank one. The corollary does not use (G) for the ties with three terms whose vectors are linearly independent beyond Theorem 6.24.5, and we do not know whether such ties occur (Proposition 6.25.13).

**Corollary 6.25.17 (the form without (U2)).** Assume (G) and (B1), but do not assume (U2). Then each $s \in \mathbb{F} \setminus \mathbb{F}^p$ lies in $\mathcal{S}(\mathbb{F})$, except possibly when $s$ has a tie with three terms whose vectors $v_1, v_2$ are linearly dependent over $\mathbb{Q}$ and (B3') fails for both base indices. Here (B3') is the condition of Section 6.24 for a rational coordinate system of $\mathbb{F}_0$ in either order with (B2), and the exception needs that (B3') fails for both base indices for each such system.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It has the status of Corollary 6.13.10, through Theorem 6.24.5 and Lemma 6.24.11. It depends on Corollary 6.25.15, Theorem 6.25.9, Proposition 6.24.15, Proposition 6.24.1 and Theorem 6.16.10, with their status. It does not use Theorem 3.48.7.

This statement is not in Lean.

*Proof.* No tie: Theorem 6.16.10 with (UP) for $\mathbb{F}_0$ from Corollary 6.13.10. Ties with two terms: Corollary 6.25.15. Ties with three terms whose vectors are linearly independent: as in the proof of Corollary 6.25.16, with (B1) by hypothesis, Theorem 6.24.5 and Theorem 6.25.9, part 3. Ties with three terms whose vectors are linearly dependent and for which (B3') holds for one base index of one rational coordinate system in either order with (B2): Proposition 6.24.15. Its proof uses only that the system is a system in either order with (B2), and (B1), so it applies to each such system. None of these proofs uses (U2). $\square$

Compared with Remark 6.24.19, the ties with two terms and the ties with three terms whose vectors are linearly independent are now decided without (U2). Only the ties with three terms on one line for which (B3') fails for both base indices, for each rational coordinate system in either order with (B2), remain.

### An example of the arithmetic

**Example 6.25.18 (values for which (B3') fails for both base indices).** Let $p = 3$ and $\Gamma_0 = \mathbb{Z}[1/3]$. Take the values $\nu(\xi_0) = 2$ and $\nu(\xi_1) = 4$, the vectors $v_1 = (1, 0)$ and $v_2 = (0, 2)$ in $\mathbb{Z}^2$, and $\nu(f_1) = 0$ and $\nu(f_2) = 1$ for a base index with $i = 0$ and $i' = 1$. These are values only. We do not claim that a base field and a tie with these values exist, and by Proposition 6.25.13 such a base field needs (N2).

1. (B1) holds, each prime $\ell \ne 3$ is relevant, $n_1 = 1$, $n_2 = 2$, $\mu_1 = 0$ and $\mu_2 = 1$.
2. (E$_0$) and (E$_1$) fail. So (B3') fails for both base indices.
3. For the base index with $i' = 1$, the partner root has $N = 4$, $\nu(\eta) = 1$ and the new value $\nu(f_1) = 1$, and the condition of (B3') holds with the partner coordinate $\eta$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It is arithmetic. It depends on Lemma 6.25.2, Proposition 6.25.3, Lemma 6.25.6 and the comparison of the coefficients after the proof of Theorem 6.25.9, with their status.

This statement is not in Lean.

*Proof.* (1) $3\mathbb{Z}[1/3] = \mathbb{Z}[1/3]$. For $\ell \ne 3$, $1 \notin \ell\mathbb{Z}[1/3]$, because $\ell a/3^c = 1$ gives $\ell a = 3^c$. The matrix with the rows $(1, 0)$ and $(0, 2)$ is its own Smith normal form, with $P$ and $Q$ the unit matrices. So $n_1 = 1$, $n_2 = 2$, $u_1 = v_1$, $u_2 = v_2$, $\mu_1 = \nu(f_1) = 0$ and $\mu_2 = \nu(f_2) = 1$.

(2) We use Proposition 6.25.3, condition 3, with $\ell = 2$ and $l = 2$. Here $h_2(1) = 0$, $h_2(2) = 1$ and $h_2(4) = 2$, since $1 \notin 2\mathbb{Z}[1/3]$. So $h_2(\mu_2) = 0 < 1 = \min(1, h_2(\nu(\xi_t)))$ for $t = 0$ and for $t = 1$. Lemma 6.25.2, part 3, gives the claim. We can also check this directly: condition 2 of Proposition 6.25.3 at $l = 2$ asks for $1 = 2\varphi_2 + j_2\nu(\xi_t)$ with $\varphi_2 \in \Gamma_0$ and an integer $j_2$, so $1 \in 2\mathbb{Z}[1/3] + \mathbb{Z}\nu(\xi_t) = 2\mathbb{Z}[1/3]$, which is false.

(3) Here $n = n_2 = 2$, and $N = 2^{h_2(4)} = 4$. So $\gamma = \nu(\eta) = 1$, and the comparison after the proof of Theorem 6.25.9 gives the new value $\nu(f_1) = 0 + (4 - 1) \cdot 1/3 = 1$, while $\nu(f_2) = 1$ does not change. Take $\varphi = (0, 0)$ and $j_1 = j_2 = 1$. Then $\nu(f_1) = 1 = j_1\nu(\eta) + v_1 \cdot \varphi$ and $\nu(f_2) = 1 = j_2\nu(\eta) + v_2 \cdot \varphi$. Also $D = \mathbb{Z}[1/3]/\mathbb{Z}$ satisfies $2D = D$, because $2$ is invertible modulo $3^c$ for each $c$, as Lemma 6.25.6 says. $\square$

The other base index, with $i' = 0$, gives $N = 2^{h_2(2)} = 2$ and $\nu(\eta) = 1$ in the same way.

### What this section does not prove

- It does not prove (UP) for any general field of rational rank $m \ge 3$. Theorem 7.14.1 solves Problem 6.11.13 by another route. The fields $\mathbb{F}_0\langle z\rangle$ with $|J| \ge 2$ are special fields of rational rank at least $3$, and nothing in this section applies to general fields of rational rank at least $3$.
- It does not prove local uniformization or resolution of singularities in characteristic $p$ in any new case, and in particular not in dimension $4$ or more.
- It does not prove Corollaries 6.25.15 to 6.25.17 without (G). Theorem 6.25.9 needs (B2) and (B3$^\circ$) for a system of the base, and without (G) we do not know a system with (B2) when $D_0$ meets two cosets of $\Gamma_0$ (Section 6.24).
- It does not decide, without (U2), the ties with three terms on one line for which (B3') fails for both base indices for each rational coordinate system in either order with (B2). For these ties Step 3 needs one $\psi$ for two coefficients on one line (Remark 6.21.19, part 2), and Lemma 6.25.8 does not give it. Under (B3$^\circ$) the partner root gives more systems $(\xi_i, \eta)$ of this kind (Lemma 6.25.7), and this section does not study (B3') for them.
- It does not decide whether a tie with three terms whose vectors are linearly independent occurs over any base field. Such a tie needs (N2) (Proposition 6.25.13), and we know no base field with (B1), (B2), (B3$^\circ$) and (N2).
- It does not decide whether a base field and a tie with the values of Example 6.25.18 exist.
- It does not remove Theorem 3.48.7 or Theorem 3.47.2 in case (a) from Corollary 6.25.16. These enter through (U2) and Proposition 6.24.14, for the ties on one line.

### Status

- Every statement of this section is new in this text. The numbered statements had one line by line check inside the project by a reader of the project who did not write them, and no false step was found in the proofs of the numbered results. The repairs of that check are in the text: the hypothesis (B3$^\circ$) in Remark 6.25.10, the last sentence of Lemma 6.25.7, part 3, the values after the proof of Corollary 6.25.4, the dependences in the status line of Theorem 6.25.9, the coordinate system in the exception of Corollary 6.25.17, and five sentences of the text between the statements. The check took the cited statements of the other sections as given, with their status. No outside expert has read the section, and it is not in a journal.
- Lemmas 6.25.5, 6.25.7 and 6.25.8 and parts 2 to 4 of Lemma 6.25.1 use no named hypothesis. Lemma 6.25.1, part 1, and Lemma 6.25.6 use (B1). Lemma 6.25.2, Proposition 6.25.3, Corollary 6.25.4 and Proposition 6.25.13 use (B1) and (B2).
- Theorem 6.25.9, Remark 6.25.10, Corollary 6.25.12 and Remark 6.25.14 use (B1), (B2) and (B3$^\circ$). They do not use (G), (U2), Theorem 3.48.7 or Proposition 6.11.11, part 5. Lemma 6.25.5, and so Theorem 6.25.9, use that $k$ is algebraically closed, through Lemma 6.17.1, part 2.
- Corollaries 6.25.15 and 6.25.17 use (G) and (B1), and they have the status of Corollary 6.13.10: they depend on the quoted Theorem 6.13.4 and Proposition 6.13.5 and on the readings (G1) to (G4), through Theorem 6.13.9. They do not use (U2) or Theorem 3.48.7.
- Corollary 6.25.16 uses (G) and (U2). So it depends on Remark 6.11.14, part 2, with its status: on Theorem 3.48.7 and the results of Cossart and Piltant and of Cossart, Jannsen and Saito that Section 3.48 quotes, and on Proposition 3.50.7, which uses Theorem 3.47.2 in case (a) when the value group is not finitely generated. This is so for the field $\mathbb{B}$ of Proposition 6.24.14 under (B1).
- Example 6.25.18 is arithmetic only.
- The proofs take these statements of other sections as given, with their status: Definition 6.11.7, Lemma 6.11.9, Proposition 6.11.11, Remark 6.11.14, Remark 6.12.5, Proposition 6.12.1, Corollary 6.13.10, Corollary 6.15.5, Lemma 6.16.1, Definitions 6.16.2 and 6.16.9, Propositions 6.16.3, 6.16.4, 6.16.18 and 6.16.19, Lemmas 6.16.7 and 6.16.17, Theorem 6.16.10, Lemmas 6.17.1 and 6.17.15, (D2) of Section 6.15, (K1) and (K2) and Proposition 6.19.3 of Section 6.19, Theorem 6.21.2, Remark 6.21.3, Lemma 6.21.12, Theorem 6.21.13, Lemma 6.21.15 and its proof, Theorem 6.21.16 and its proof, Corollary 6.21.17 and its proof, Remarks 6.21.18, 6.21.19 and 6.21.21, Proposition 6.24.1, Theorem 6.24.5, Lemma 6.24.11, Theorem 6.24.12 and its proof, Proposition 6.24.13 and its proof, Propositions 6.24.14, 6.24.15 and 6.24.22, Corollaries 6.24.18 and 6.24.21, Lemma 6.24.20 and its proof, and Remark 6.24.19.
- No statement of this section is in Lean, and the map has no nodes for them.

### Notes and references

The partner root is a change of the rational coordinate system of the base by a root of order prime to $p$ of one coordinate. The root exists in the base by the lemma of Hensel for roots of units (Lemma 6.17.1), and it keeps the coset $d_0(\xi_{i'}) + \Gamma_0$ (Lemma 6.25.7, part 2), so it keeps the types of Lemma 6.21.12. The arithmetic of Lemma 6.25.1 and Proposition 6.25.3 uses the Smith normal form of an integer matrix and the Chinese remainder theorem, and it is standard. The rest of the method is the method of Theorem 6.21.16, with Lemma 6.25.8 in place of Lemma 6.21.15. The combination with Section 6.24 uses Theorem 6.24.5 for the coordinate condition (B2) and for (B3$^\circ$). We do not claim that these statements are new in the literature.

- [Gir83] J. Giraud, Forme normale d'une fonction sur une surface de caractéristique positive, Bull. Soc. Math. France 111 (1983), 109 to 124. Used: the normal form on surfaces, through Corollary 6.13.10 and its quoted Theorem 6.13.4 and Proposition 6.13.5, in Theorem 6.24.5 and Lemma 6.24.11, and so in Corollaries 6.25.15 to 6.25.17.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions and the fact that a dense subfield has the same value group and residue field, through (F4) and the results of Sections 6.11, 6.16, 6.17 and 6.19.
