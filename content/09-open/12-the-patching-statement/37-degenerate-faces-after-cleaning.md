---
title: Degenerate faces after the removal of hidden p-th powers
nodes: [SG000000BV, SG000000CC, SG000000CD, SG000000CE, SG0000001J]
sources: [CJS20, Cut09, Ful93, Kol07, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Degenerate faces after the removal of hidden p-th powers

Section 12.30 removes the hidden $p$-th powers from the faces of a polynomial $r^p + a_1 r + a_0$ with a monomial $a_1$ (Theorem 12.30.33). Example 12.30.38 shows that a face can still be degenerate after this. Let $k$ be algebraically closed of characteristic $p \ge 3$. The face is
$$h_0 = \beta^p + x t^p + x^{p + 2}. \tag{12.37.1}$$
Its exponents do not lie in $p M$, so it is not a hidden $p$-th power, but it has singular zeros on the torus. Problem 12.30.40, part 3, asks how to treat such faces. In this section we study this face in detail, and we prove the strong form of K1 for the pairs $(\mathbb{A}^4_k, (h_\varepsilon, x^a t^b \beta^d u^c))$ with
$$h_\varepsilon = \beta^p + x t^p + x^{p + 2} + \varepsilon x^{p + 1} t u, \qquad \varepsilon \in \{0, 1\}, \tag{12.37.2}$$
for every $p \ge 3$ and all $a, b, d, c \ge 0$ that are not all 0 (Corollary 12.37.11).

The first part describes the face. An identity in characteristic $p$ (Lemma 12.37.1) shows that, along its singular locus, $V(h_0)$ is the plane curve $y^2 + z^p$ times a regular surface (Proposition 12.37.2). The singular zeros of $h_0$ on the torus form one orbit of a 2-dimensional subtorus, and in the coordinates of the complementary torus they are a single point $q$ (Proposition 12.37.3). This suggests the method. The face lives on a cone of weights of dimension 2, so there are two orbit coordinates. We translate both of them to $q$ and build a second toric structure in which the face becomes non-degenerate. This is the method of Stage β of Section 12.25 and of case (S) of Section 12.27, with two translated coordinates instead of one. Theorem 12.37.9 (Theorem D) proves the strong form of K1 for a polynomial on $\mathbb{A}^4$ under four conditions (D0) to (D3). Proposition 12.37.10 allows several singular points. Corollary 12.37.11 applies the theorem to (12.37.2).

The last part asks how general this is. A degenerate face $r^p + B$ whose Newton polytope has dimension 2 is of rank 1 (Lemma 12.37.12). If $B$ has two terms, we decide exactly when the face is degenerate (Proposition 12.37.13), and Theorem D covers these faces under conditions on the other faces (Proposition 12.37.14). Remark 12.37.15 lists the faces that remain, and Problem 12.37.17 lists the open parts.

The proof of Theorem D does not use maximal contact, so it does not use the results of Section 12.21, and so it does not use [Cut09, Theorem 5.6]. Remark 12.37.16 explains why a route through maximal contact would need it.

We say which parts are proved by hand and which parts use a computer. All the proofs in this section are by hand. We cite two results and do not prove them: [Kol07, Theorem 68], through Theorem 12.25.7, and [CJS20, Theorem 0.3], through Theorem 12.16.14 and Lemma 12.16.68, part 5. We also use a standard fact from [Mat]. No item depends on a computer. Remark 12.37.18 describes the computer checks of the author and of a referee.

### Conventions

We keep the conventions of Sections 12.25 and 12.27: the toric notation, the charts of a regular fan with the coordinates $T_i$, "linear on a cone", reached fans, singular zeros, faces, and the strong form $\mathrm{Princ}_4$ of K1 with the two-sided bookkeeping of Lemma 12.16.68. A *singular zero* of a Laurent polynomial $f$ on a torus is a point of the torus where $f$ and all its partial derivatives vanish. A function $\min_i l_i$ with linear $l_i$ is linear on a convex cone $\tau$ if and only if one $l_i$ attains the minimum at each ray of $\tau$. This is the *min-of-linear lemma* of Section 12.30, Conventions.

The coordinates of $\mathbb{A}^4$ in the examples are $x, t, \beta, u$, in this order, and a weight is $\omega = (\omega_x, \omega_t, \omega_\beta, \omega_u)$. The letter $\mu$ has two uses: the function $\mu = \min(g, \operatorname{val})$ of Definition 12.27.2 and, in the examples, the character $x \beta / t^2$. The context always says which is meant. We write $f^{[k]}$ for the $k$-th Hasse derivative of a polynomial $f$ in one variable, so that $f(x_0 + a) = \sum_k f^{[k]}(x_0) a^k$ in each characteristic.

### The local form of the face

Put
$$P = t^p + 2 x^{p + 1}, \qquad R = x \beta - \frac{t^2}{4}.$$
In characteristic $p$, $\partial_x h_0 = t^p + (p + 2) x^{p + 1} = P$, and $\partial_t h_0 = \partial_\beta h_0 = \partial_u h_0 = 0$.

**Lemma 12.37.1 (the identity).** Let $k$ be a field of characteristic $p \ge 3$.

1. Let $r$, $x$, $A_1$ and $A_2$ be elements of a commutative $k$-algebra, and put $a = A_2^p$ and $b = A_1^p$. Then
$$4 a (r^p + b x + a x^2) = (2 a x + b)^2 + 4 \Big( A_2 r - \frac{A_1^2}{4} \Big)^p.$$
2. In particular $4 x^p h_0 = P^2 + 4 R^p$.

Lean: none.

Status: proved here.

*Proof.* Part 1. The number 4 lies in $\mathbb{F}_p$, so $4^p = 4$. So $4 (A_1^2 / 4)^p = 4 b^2 / 4^p = b^2$, and $4 (A_2 r - A_1^2 / 4)^p = 4 a r^p - b^2$. Also $(2 a x + b)^2 = 4 a^2 x^2 + 4 a b x + b^2$. The sum of the two right-hand terms is $4 a r^p + 4 a b x + 4 a^2 x^2$, which is the left side.

Part 2. Take $r = \beta$, $A_2 = x$ and $A_1 = t$. Then $a = x^p$, $b = t^p$, $r^p + b x + a x^2 = h_0$, $2 a x + b = P$ and $A_2 r - A_1^2 / 4 = R$. $\square$

**Proposition 12.37.2 (the local form).** Let $k$ be algebraically closed of characteristic $p \ge 3$.

1. The singular zeros of $h_0$ on the torus of $\mathbb{A}^4$ are the points of $V(P, R)$ in the torus, that is, the points with $t^p = -2 x^{p + 1}$ and $\beta^p = x^{p + 2}$. They form a regular closed surface $S$ in the torus.
2. Let $z_0 \in S$ be a closed point. Then $P$ and $R$ are part of a regular system of parameters of $\mathcal{O}_{\mathbb{A}^4, z_0}$. With $y = P$, $z = 4 R$ and two further parameters $v_3, v_4$, the completed local ring of $V(h_0)$ at $z_0$ is
$$k[[y, z, v_3, v_4]] / (y^2 + z^p).$$
So along $S$, $V(h_0)$ is the plane curve $y^2 + z^p$ times a regular surface.
3. At $z_0 = (x_0, t_0, \beta_0, u_0) \in S$, the order of $h_0$ is 2, and its tangent cone is $x_0^p (x - x_0)^2$.

Lean: none.

Status: proved here.

In characteristic 0 the curve $y^2 + z^p$ is the singularity $A_{p - 1}$, but in characteristic $p$ this name would mislead, and we do not use it. The ideal $(\partial_y, \partial_z)(y^2 + z^p) = (2 y, p z^{p - 1}) = (y)$ has infinite colength in $k[[y, z]]$, and the Tjurina number of $y^2 + z^p$ is $\dim k[[y, z]] / (y^2 + z^p, y) = p$, not $p - 1$.

*Proof.* Part 1. The partial derivatives of $h_0$ are $P$ in $x$ and 0 in $t$, $\beta$ and $u$. So the singular zeros on the torus are the torus points with $h_0 = P = 0$. By Lemma 12.37.1, $4 x^p h_0 = P^2 + 4 R^p$. On the torus $x \ne 0$, so $h_0 = P = 0$ gives $R^p = 0$, that is, $R = 0$. Conversely $P = R = 0$ gives $h_0 = 0$. If $R = 0$, then $\beta = t^2 / (4 x)$ and $\beta^p = t^{2 p} / (4 x^p)$. With $t^p = -2 x^{p + 1}$ this is $4 x^{2 p + 2} / (4 x^p) = x^{p + 2}$. Conversely, if $t^p = -2 x^{p + 1}$ and $\beta^p = x^{p + 2}$, then $R^p = x^p \beta^p - t^{2 p} / 4 = x^{2 p + 2} - x^{2 p + 2} = 0$. In characteristic $p$,
$$dP = 2 (p + 1) x^p \, dx = 2 x^p \, dx, \qquad dR = \beta \, dx + x \, d\beta - \frac{t}{2} \, dt.$$
On the torus, $dP$ has the nonzero coefficient $2 x^p$ at $dx$ only, and $dR$ has the nonzero coefficient $x$ at $d\beta$. So $dP$ and $dR$ are linearly independent at each point of the torus, and $S = V(P, R) \cap T$ is regular of dimension 2.

Part 2. By the end of part 1, $P$ and $R$ are part of a regular system of parameters at $z_0$. Complete it with $v_3$ and $v_4$. Then the completion of $\mathcal{O}_{\mathbb{A}^4, z_0}$ is $k[[y, z, v_3, v_4]]$ with $y = P$ and $z = 4 R$. Since $4^p = 4$, $4 R^p = (4 R)^p = z^p$, and Lemma 12.37.1 gives $4 x^p h_0 = y^2 + z^p$. Here $4 x^p$ is a unit at $z_0$, so $h_0$ and $y^2 + z^p$ generate the same ideal.

Part 3. The element $y^2 + z^p$ lies in $\mathfrak{m}^2$ and not in $\mathfrak{m}^3$, because $y \in \mathfrak{m} \setminus \mathfrak{m}^2$ and $z^p \in \mathfrak{m}^3$. So the order is 2, and the tangent cone of $h_0$ is $(4 x_0^p)^{-1}$ times the square of the linear part of $P$ at $z_0$. This linear part is $2 x_0^p (x - x_0)$ by part 1, so the tangent cone is $(4 x_0^p)^{-1} \cdot 4 x_0^{2 p} (x - x_0)^2 = x_0^p (x - x_0)^2$. $\square$

### The orbit form of the face

The three monomials of $h_0$ have the exponents $(0, 0, p, 0)$, $(1, p, 0, 0)$ and $(p + 2, 0, 0, 0)$. They have the same weight at $\omega$ if and only if $\omega$ lies in the plane
$$L = \operatorname{span}(\rho_0, e_u), \qquad \rho_0 = (p, p + 1, p + 2, 0).$$
Indeed, $L$ is the orthogonal of the differences $(1, p, -p, 0)$ and $(p + 2, 0, -p, 0)$, which are linearly independent, and $\rho_0$ and $e_u$ are orthogonal to both. A point $\lambda \rho_0 + \nu e_u$ of $L$ lies in the orthant if and only if $\lambda, \nu \ge 0$, because the first three entries of $\rho_0$ are positive. So $L \cap \mathbb{R}^4_{\ge 0} = C_0 := \operatorname{cone}(\rho_0, e_u)$. Put
$$A = \frac{t^p}{x^{p + 1}}, \qquad \mu = \frac{x \beta}{t^2}, \qquad Y_1 = \frac{t}{x}, \qquad Y_2 = u.$$

**Proposition 12.37.3 (the orbit form).** Let $k$ be algebraically closed of characteristic $p \ge 3$.

1. The characters $Y_1, Y_2, A, \mu$ form a basis of $M = \mathbb{Z}^4$. The characters $A$ and $\mu$ are a basis of $L^\perp \cap M$, and $Y_1, Y_2$ restricted to $N_0 = L \cap N$ are the dual basis of the basis $\rho_0, e_u$ of $N_0$.
2. $x = Y_1^p A^{-1}$, $t = Y_1^{p + 1} A^{-1}$, $\beta = \mu Y_1^{p + 2} A^{-1}$ and $u = Y_2$. Also $h_0 = x^{p + 2} f(A, \mu) = Y_1^{p (p + 2)} A^{-(p + 2)} f(A, \mu)$ and $x^{p + 1} t u = Y_1^{(p + 1)^2} A^{-(p + 2)} Y_2$, with
$$f = \mu^p A^2 + A + 1 = \frac{(A + 2)^2}{4} + \Big( \mu^p - \frac14 \Big) A^2.$$
3. On the torus $\operatorname{Spec} k[A^{\pm 1}, \mu^{\pm 1}]$, $V(f)$ has exactly one singular point, $q = (A, \mu) = (-2, 1/4)$. Also $A = -2$ if and only if $P = 0$, and $\mu = 1/4$ if and only if $R = 0$, on the torus of $\mathbb{A}^4$. So the singular zeros of $h_0$ on the torus are the points with $(A, \mu) = q$, one orbit of the torus $T_{N_0}$.
4. With $a = A + 2$ and $m = \mu - 1/4$,
$$f = \frac{a^2}{4} + 4 m^p - 4 a m^p + a^2 m^p.$$

Lean: none.

Status: proved here.

*Proof.* Part 1. The exponent vectors are $Y_1 = (-1, 1, 0, 0)$, $Y_2 = (0, 0, 0, 1)$, $A = (-(p + 1), p, 0, 0)$ and $\mu = (1, -2, 1, 0)$. Expanding along the last column and then along the third column, the determinant is $\pm \det \begin{pmatrix} -1 & 1 \\ -(p + 1) & p \end{pmatrix} = \pm 1$. Next, $\langle \rho_0, A \rangle = -p (p + 1) + p (p + 1) = 0$ and $\langle \rho_0, \mu \rangle = p - 2 (p + 1) + (p + 2) = 0$, and both vanish at $e_u$. So $A, \mu \in L^\perp \cap M$. They are part of a basis of $M$ and $L^\perp \cap M$ has rank 2, so they are a basis of it. Finally $\langle \rho_0, Y_1 \rangle = -p + (p + 1) = 1$, $\langle e_u, Y_1 \rangle = 0$, $\langle \rho_0, Y_2 \rangle = 0$ and $\langle e_u, Y_2 \rangle = 1$.

Part 2. $Y_1^p A^{-1} = t^p x^{-p} \cdot x^{p + 1} t^{-p} = x$, and then $t = Y_1 x = Y_1^{p + 1} A^{-1}$ and $\beta = \mu t^2 / x = \mu Y_1^{p + 2} A^{-1}$. Next, $\mu^p A^2 = x^p \beta^p t^{-2 p} \cdot t^{2 p} x^{-2 p - 2} = \beta^p / x^{p + 2}$ and $A = x t^p / x^{p + 2}$, so $x^{p + 2} f = h_0$. Also $x^{p + 2} = Y_1^{p (p + 2)} A^{-(p + 2)}$ and $x^{p + 1} t u = Y_1^{p (p + 1) + (p + 1)} A^{-(p + 2)} Y_2$. For the second form of $f$, $(A + 2)^2 / 4 - A^2 / 4 = A + 1$.

Part 3. $\partial_\mu f = p \mu^{p - 1} A^2 = 0$, and $\partial_A f = 2 \mu^p A + 1$. At a singular point, $\mu^p A = -1/2$, so $f = -A/2 + A + 1 = A/2 + 1 = 0$, and $A = -2$, $\mu^p = 1/4$. Since $(1/4)^p = 1/4$ and the Frobenius map of $k$ is injective, $\mu = 1/4$. Conversely $f$, $\partial_A f$ and $\partial_\mu f$ vanish at $q$. Next, $A = -2$ means $t^p = -2 x^{p + 1}$, that is, $P = 0$, and $\mu = 1/4$ means $4 x \beta = t^2$, that is, $R = 0$. By part 1 the torus of $\mathbb{A}^4$ is $T_{N_0} \times \operatorname{Spec} k[A^{\pm 1}, \mu^{\pm 1}]$ with the coordinates $Y_1, Y_2, A, \mu$, and by part 2, $h_0$ is a monomial times $f$. So its singular zeros are the points with $(A, \mu) = q$, in agreement with Proposition 12.37.2, part 1.

Part 4. Since $(m + 1/4)^p = m^p + 1/4$, $\mu^p - 1/4 = m^p$. Also $A^2 = (a - 2)^2 = a^2 - 4 a + 4$. Put these into the second form of $f$. $\square$

So in the coordinates $(a, m)$ at $q$, the face $f$ has the lowest terms $a^2 / 4$ and $4 m^p$, and $a^2 / 4 + 4 m^p$ has no singular zero on the torus, because its derivative in $a$ is $a / 2$. This is the reason to translate both coordinates $A$ and $\mu$.

### The setting of Theorem D

We use the notation of Definition 12.27.2, parts 1 to 3, with $F = h$: $N = M = \mathbb{Z}^4$, the orthant $\Sigma_0$, $\operatorname{val}$, $\operatorname{in}_\omega h$, $g$, $\varphi$, $\mu$, the ideal $J$, G-side and D-side rays, reached fans, and $M(\tau)$ and $f_\tau$ of Lemma 12.25.3.

**Definition 12.37.4 (Setting D).** Let $k$ be algebraically closed of any characteristic.

1. $h \in k[x_1, \dots, x_4]$ is prime and divisible by no coordinate, and $\gamma \in \mathbb{Z}^4_{\ge 0}$ with $\gamma \ne 0$. Put $D = \operatorname{div} h$, $G = \operatorname{div} x^\gamma$ and $I = (h, x^\gamma)$. So (T0) of Definition 12.27.2 holds for $F = h$.
2. $L \subseteq N_{\mathbb{R}}$ is a rational plane of dimension 2. Put $N_0 = L \cap N$, and choose a complement $N_1$, so that $N = N_0 \oplus N_1$. Then $M = M_0 \oplus M_L$ with $M_0 = N_1^\perp \cap M$, the dual lattice of $N_0$, and $M_L = L^\perp \cap M$, the dual lattice of $N_1$. We write $n = n_0 + n_L$ for $n \in M$.
3. $A_1, A_2$ are the characters of a basis of $M_L$, and $q = (c_1, c_2) \in (k^*)^2$. Put $a_i = A_i - c_i$, and $\{A = q\} = \{a_1 = a_2 = 0\}$.
4. Write $h = \sum_n b_n \chi^n$, and $\chi^{n_L} = A_1^{k_1(n)} A_2^{k_2(n)}$. Let $c \in M_L$ be the element with $\chi^c = A_1^{\min k_1} A_2^{\min k_2}$, the minima over the exponents of $h$. Then $h^\natural = \chi^{-c} h$ lies in $k[M_0][A_1, A_2]$ and is divisible by neither $A_1$ nor $A_2$. Substitute $A_i = c_i + a_i$. Then $h^\natural \in k[M_0][a_1, a_2]$, and we call the products $\chi^{n_0} a_1^{k_1} a_2^{k_2}$ that occur in it with a nonzero coefficient the *monomials* of $h^\natural$.
5. Put $N' = N_0 \oplus \mathbb{Z} e_1 \oplus \mathbb{Z} e_2$, with the dual lattice $M_0 \oplus \mathbb{Z} a_1 \oplus \mathbb{Z} a_2$, and $T' = T_{N_0} \times \mathbb{G}_m^2$, with the coordinates $a_1, a_2$ on $\mathbb{G}_m^2$. So $h^\natural$ is a Laurent polynomial on $T'$. Write $\gamma = \gamma_0 + \gamma_L$. Let $J'$ be generated by $\chi^{\gamma_0}$ and the monomials of $h^\natural$. For $\omega' = (\omega_0, w_1, w_2) \in N'_{\mathbb{R}}$ let $\operatorname{val}'(\omega')$ be the minimal weight of a monomial of $h^\natural$, put $\varphi' = \langle \omega_0, \gamma_0 \rangle - \operatorname{val}'$ and $\mu' = \min(\langle \omega_0, \gamma_0 \rangle, \operatorname{val}')$, and let $I(\omega') = \{i : w_i = 0\}$.
6. For an exponent $n$ of $h$ put $N_n = \{\omega \in \mathbb{R}^4_{\ge 0} : \langle \omega, n \rangle = \operatorname{val}(\omega)\}$.

The conditions are these.

- (D0) For $\omega \in \mathbb{R}^4_{\ge 0} \setminus L$, $\operatorname{in}_\omega h$ has no singular zero on the torus $T_N$.
- (D1) For $\omega \in (L \cap \mathbb{R}^4_{\ge 0}) \setminus \{0\}$, $\operatorname{in}_\omega h$ is divisible neither by $A_1 - c_1$ nor by $A_2 - c_2$ in $k[M]$.
- (D2) For $\omega' = (\omega_0, w_1, w_2)$ with $\omega_0 \in (L \cap \mathbb{R}^4_{\ge 0}) \setminus \{0\}$ and $w_1, w_2 \ge 0$, the face $\operatorname{in}_{\omega'} h^\natural$ has no singular zero $\zeta$ on $T'$ with $A_i(\zeta) \ne 0$ for each $i \in I(\omega')$.
- (D3) For each exponent $n$ of $h$ with $N_n \cap L \ne \{0\}$, the image of $N_n$ in $N_{\mathbb{R}} / L$ contains no line.

Lean: none.

The weights of (D2) are the weights of the fan $\Sigma'_0$ below with $\omega_0 \ne 0$. Weights with $\omega_0 = 0$ are not needed: a cone with such a point in its relative interior lies in $\operatorname{cone}(e_1, e_2)$, where $\varphi' \le 0$, so it has no G-side ray, and the proof of Theorem 12.37.9 does not reach it. In (D2), $A_i(\zeta) = a_i(\zeta) + c_i$, and the condition $A_i(\zeta) \ne 0$ says that $\zeta$ lies over the torus of $\mathbb{A}^4$ in the $i$-th coordinate. For $\omega \in L$ the weight of $\chi^n$ at $\omega$ is $\langle \omega, n_0 \rangle$, so $\operatorname{in}_\omega h = \chi^c \sum_{n_0} \chi^{n_0} Q_{n_0}(A_1, A_2)$ with polynomials $Q_{n_0}$, and (D1) says that $Q_{n_0}(c_1, A_2) \ne 0$ for some $n_0$ and $Q_{n_0}(A_1, c_2) \ne 0$ for some $n_0$. In the examples one part $n_0$ occurs. If $L$ meets the orthant outside 0, then (D1) implies that no $a_i$ divides $h^\natural$: if $h^\natural = a_i g$, then $\operatorname{in}_\omega h^\natural = a_i \operatorname{in}_\omega g$ for $\omega \in L$, because $a_i$ has the weight 0 there.

Let $\Sigma_M$ be the fan of Proposition 12.27.7, part 1, for $F = h$, and $X_M = X_{\Sigma_M}$, with the pair $(D_M, G_M)$ of Lemma 12.16.68. The first sentence of that part and its proof do not use (T1'): they use (T0), Theorem 12.25.7 and Lemmas 12.25.3 and 12.27.4. Let $\Sigma^L$ be the set of the cones of $\Sigma_M$ that lie in $L$. It is a subfan, and $U_L = X_{\Sigma^L}$ is an open toric subvariety of $X_M$. Let $\Sigma'_0$ be the fan in $N'_{\mathbb{R}}$ whose cones are $\sigma + \kappa$ with $\sigma \in \Sigma^L$ and $\kappa$ a face of $\operatorname{cone}(e_1, e_2)$, and put $Y_L = X_{\Sigma'_0}(N')$.

**Lemma 12.37.5 (the second structure).** In this setting:

1. $U_L \cong X_{\Sigma^L}(N_0) \times T_{N_1}$, where $A_1, A_2$ are the coordinates of $T_{N_1}$. With the coordinates $a_1, a_2$ this identifies $U_L$ with the open set $\{A_1 A_2 \ne 0\}$ of $Y_L = X_{\Sigma^L}(N_0) \times \mathbb{A}^2_{a_1, a_2}$.
2. The fan $\Sigma'_0$ is regular, and $Y_L$ is quasi-projective over every field.
3. The generators of $J'$ are regular on $Y_L$. On $U_L$, $x^\gamma = \chi^{\gamma_L} \chi^{\gamma_0}$ and $h = \chi^c h^\natural$, where $\chi^{\gamma_L}$ and $\chi^c$ are units.

Lean: none.

Status: proved here.

*Proof.* Part 1. Let $\sigma \in \Sigma^L$. Since $\sigma \subseteq L$, each $m_L \in M_L$ vanishes on $\sigma$, so $\sigma^\vee \cap M = (\sigma^\vee \cap M_0) \oplus M_L$. So $U_\sigma = X_\sigma(N_0) \times T_{N_1}$, compatibly with the faces of $\sigma$, and the charts glue to $U_L = X_{\Sigma^L}(N_0) \times T_{N_1}$. The torus $T_{N_1} = \operatorname{Spec} k[A_1^{\pm 1}, A_2^{\pm 1}]$ is the open set $\{A_1 A_2 \ne 0\}$ of $\mathbb{A}^2$, and the translation $a_i = A_i - c_i$ identifies this $\mathbb{A}^2$ with $\mathbb{A}^2_{a_1, a_2}$, the toric variety of $\operatorname{cone}(e_1, e_2)$.

Part 2. The rays of a cone of $\Sigma^L$ are part of a basis of $N$, so the group that they generate is saturated in $N$, and so in $N_0$. So they are part of a basis of $N_0$, and with $e_1, e_2$ they are part of a basis of $N'$. The variety $X_M$ is a sequence of blowups of $\mathbb{A}^4$, so it is quasi-projective, and so is its open subset $U_L$. The set $U_L \cap \{A_1 = A_2 = 1\}$ is closed in $U_L$ and isomorphic to $X_{\Sigma^L}(N_0)$, so $X_{\Sigma^L}(N_0)$ and $Y_L = X_{\Sigma^L}(N_0) \times \mathbb{A}^2$ are quasi-projective. This is the argument of Lemma 12.27.8, part 1, and it holds over every field, in particular over $\bar{\mathbb{Q}}$.

Part 3. Let $\chi^{n_0} a^k$ be a monomial of $h^\natural$. Then $n_0$ is the $M_0$-part of an exponent $n$ of $h$. For $v$ in a cone of $\Sigma^L$, $v \in L \cap \mathbb{R}^4_{\ge 0}$, so $\langle v, n_0 \rangle = \langle v, n \rangle \ge 0$. The exponents of $a$ are at least 0, and $e_1, e_2$ pair with them to give numbers at least 0. So the monomial is regular on $Y_L$. In the same way $\langle v, \gamma_0 \rangle = \langle v, \gamma \rangle \ge 0$. The characters $\chi^{\gamma_L}$ and $\chi^c$ are Laurent monomials in $A_1, A_2$, which are units on $U_L$. $\square$

**Lemma 12.37.6 (the pair in the second structure).** In this setting, let $W \subseteq U_L$ be open. Let $\Sigma'$ be a regular fan obtained from $\Sigma'_0$ by star subdivisions, put $Y' = X_{\Sigma'}$, and let $X' \to X_M$ be a sequence of blowups that continues the sequence of Proposition 12.27.7 in the sense of Lemma 12.16.68. Assume that the preimage of $W$ in $X'$ is identified over $W$ with the preimage of $W$ in $Y'$.

1. Over $W$ the pair of Lemma 12.16.68 on $X'$ is
$$G' = \sum_{\varphi'(\rho) > 0} \varphi'(\rho) E_\rho, \qquad D' = H' + \sum_{\varphi'(\rho) < 0} (-\varphi'(\rho)) E_\rho,$$
where $H'$ is the closure in $Y'$ of $\operatorname{div}(h^\natural)|_{T'}$.
2. Let $\tau' \in \Sigma'$, and let $M'(\tau')$ be the set of the monomials of $h^\natural$ that attain $\operatorname{val}'$ at each ray of $\tau'$. Then $\mu'$ is not linear on $\tau'$ if and only if $\tau'$ has a ray with $\varphi' > 0$, and $\tau'$ has a ray with $\varphi' < 0$ or $M'(\tau') = \emptyset$. If $\mu'$ is not linear on $\tau'$, then $\dim \tau' \ge 2$, and over $W$, $V(\tau') \subseteq \operatorname{Supp} D' \cap \operatorname{Supp} G'$. If $\mu'$ is linear on $\tau'$ and $z \in O_{\tau'}$ lies over $W$ and in $\operatorname{Supp} D' \cap \operatorname{Supp} G'$, then $M'(\tau') \ne \emptyset$ and $D' = H'$ near $z$.
3. If no $a_i$ divides $h^\natural$, then $H'_0 \cap U_L = H_M \cap U_L$, where $H'_0$ is $H'$ for $\Sigma' = \Sigma'_0$, and $H_M$ is the closure of $\operatorname{div}(h)|_{T_N}$ in $X_M$.

Lean: none.

Status: proved here.

*Proof.* Part 1. As in Lemma 12.27.8, part 4. By Lemma 12.16.68, part 4, $G' - D'$ is the pullback of $G - D = \operatorname{div}(x^\gamma / h)$. By Lemma 12.37.5, part 3, over $W$ this is $\operatorname{div}(\chi^{\gamma_0}) - \operatorname{div}(h^\natural)$. By Lemma 12.25.3, part 1, for the Laurent polynomial $h^\natural$ on $T'$, $\operatorname{div} h^\natural = H' + \sum_\rho \operatorname{val}'(\rho) E_\rho$, and $\operatorname{div} \chi^{\gamma_0} = \sum_\rho \langle \rho, \gamma_0 \rangle E_\rho$. So $G' - D' = \sum_\rho \varphi'(\rho) E_\rho - H'$ over $W$. By Lemma 12.16.68, part 1, $G'$ and $D'$ are effective with no common component, and $H'$ is effective with no toric component. So $G'$ is the positive part and $D'$ is the negative part of this divisor.

Part 2. The proof of Lemma 12.27.4, parts 2 to 4, applies, with part 1 in place of Lemma 12.27.3. Here the generators of $J'$ other than $\chi^{\gamma_0}$ are all the monomials of $h^\natural$, so part 1 of Lemma 12.27.4 is not needed. The rays of $\Sigma'$ lie in the support of $\Sigma'_0$, where all generators have weights at least 0. Lemma 12.25.3, part 2, for $h^\natural$ gives $V(\tau') \subseteq H'$ when $M'(\tau') = \emptyset$.

Part 3. On $U_L$, $h = \chi^c h^\natural$ with a unit $\chi^c$. By Lemma 12.25.3, part 1, on $X_M$, $\operatorname{div} h = H_M + \sum \operatorname{val}(\rho) E_\rho$ over the rays of $\Sigma_M$, and on $Y_L$, $\operatorname{div} h^\natural = H'_0 + \sum \operatorname{val}'(\rho) E_\rho$ over the rays of $\Sigma'_0$. On $U_L$ the toric divisors of $\Sigma'_0$ are the $E_\rho$ with $\rho$ a ray of $\Sigma^L$, with $\operatorname{val}'(\rho, 0, 0) = \operatorname{val}(\rho)$ (Lemma 12.37.7, part 1, below, whose proof does not use this part), and the sets $\{a_i = 0\}$, with the coefficient $\operatorname{val}'(e_i)$. This is the least exponent of $a_i$ in a monomial of $h^\natural$, which is 0 since $a_i$ does not divide $h^\natural$. So $H'_0 \cap U_L = H_M \cap U_L$. $\square$

So, when no $a_i$ divides $h^\natural$, the divisor $H'_0$ is over $U_L$ the strict transform of $D$, which is a prime divisor because $h$ is prime, and it contains no set $\{a_i = 0\}$.

**Lemma 12.37.7 (linearity of $\mu'$).** Assume (D1).

1. $\mu'(\omega_0, 0, 0) = \mu(\omega_0)$ and $\operatorname{val}'(\omega_0, 0, 0) = \operatorname{val}(\omega_0)$ for $\omega_0 \in L \cap \mathbb{R}^4_{\ge 0}$. So $\mu'$ is linear on each cone $\sigma \in \Sigma^L$, as a cone of $\Sigma'_0$.
2. $\mu'$ is linear on $\sigma + \operatorname{cone}(e_i)$ for $\sigma \in \Sigma^L$ and $i = 1, 2$, and on $\operatorname{cone}(e_1, e_2)$.
3. Let $\Sigma'$ be obtained from $\Sigma'_0$ by star subdivisions, and let $\tau \in \Sigma'$ be a cone on which $\mu'$ is not linear. Then the smallest cone of $\Sigma'_0$ that contains $\tau$ is $\sigma' + \operatorname{cone}(e_1, e_2)$ with $\sigma' \in \Sigma^L$ and $\sigma' \ne \{0\}$, and the image of $V(\tau)$ in $Y_L$ lies in $V(\sigma') \times \{a_1 = a_2 = 0\}$.

Lean: none.

Status: proved here.

*Proof.* Part 1. Group the terms of $h$ by the part $n_0$ of their exponents: $h = \chi^c \sum_{n_0} \chi^{n_0} Q_{n_0}(A_1, A_2)$ with nonzero polynomials $Q_{n_0}$. A nonzero polynomial in $A_1, A_2$ stays nonzero in $a_1, a_2$. So the parts $n_0$ that occur in the monomials of $h^\natural$ are exactly the parts $n_0$ of the exponents of $h$. For $\omega_0 \in L$, the weight of $\chi^{n_0} a^k$ at $(\omega_0, 0, 0)$ is $\langle \omega_0, n_0 \rangle = \langle \omega_0, n \rangle$ for each exponent $n$ of $h$ with this part. So $\operatorname{val}'(\omega_0, 0, 0) = \operatorname{val}(\omega_0)$. Also $\langle \omega_0, \gamma_0 \rangle = \langle \omega_0, \gamma \rangle$, so $\mu'(\omega_0, 0, 0) = \mu(\omega_0)$. More precisely, $x^\gamma$ and $\chi^{\gamma_0}$ have the same weight at $(\omega_0, 0, 0)$, and so have $x^n$ and each monomial $\chi^{n_0} a^k$ of $h^\natural$ with the same part $n_0$. By Proposition 12.27.7, part 1, $\mu$ is linear on $\sigma$, so by the min-of-linear lemma a generator of $J$ attains $\mu$ at each ray of $\sigma$. A generator of $J'$ with the same weights at the points $(\omega_0, 0, 0)$ attains $\mu'$ at each ray of $\sigma$, so $\mu'$ is linear on $\sigma$.

Part 2. At the ray $e_i$ each generator of $J'$ has a weight at least 0, and $\chi^{\gamma_0}$ has the weight 0. So $\mu'(e_i) = 0$, and a generator attains $\mu'$ at $e_i$ if and only if its weight there is 0. On $\operatorname{cone}(e_1, e_2)$, $\chi^{\gamma_0}$ attains $\mu' = 0$ at both rays. Let $\sigma \in \Sigma^L$. If $\sigma$ has no G-side ray, then $g \le \operatorname{val}$ at each ray of $\sigma$, so by part 1, $\chi^{\gamma_0}$ attains $\mu'$ at each ray of $\sigma$ and at $e_i$. Let $\sigma$ have a G-side ray. Since $\mu$ is linear on $\sigma$, Lemma 12.27.4, part 2, shows that $\sigma$ has no D-side ray and $M(\sigma) \ne \emptyset$. So $\mu = \operatorname{val}$ at each ray of $\sigma$. Let $\omega$ be a point of the relative interior of $\sigma$. Then $\omega \ne 0$, and by Lemma 12.25.3, part 6, $f_\sigma = \operatorname{in}_\omega h$. The rays of $\sigma$ lie in $L$, so whether $x^n$ lies in $M(\sigma)$ depends only on $n_0$, and $\operatorname{in}_\omega h = \chi^c \sum_{n_0} \chi^{n_0} Q_{n_0}$, the sum over the parts $n_0$ of the monomials in $M(\sigma)$. By (D1), $\operatorname{in}_\omega h$ is not divisible by $a_i = A_i - c_i$, so $Q_{n_0}$ restricted to $a_i = 0$ is not 0 for some such $n_0$. So the expansion of $Q_{n_0}$ in $a_1, a_2$ has a monomial $a^k$ with $k_i = 0$. The monomial $\chi^{n_0} a^k$ of $h^\natural$ has the weight $\operatorname{val} = \mu = \mu'$ at each ray of $\sigma$, by part 1, and the weight 0 at $e_i$. So it attains $\mu'$ at each ray of $\sigma + \operatorname{cone}(e_i)$.

Part 3. Let $\kappa$ be the smallest cone of $\Sigma'_0$ that contains $\tau$. If $\mu'$ were linear on $\kappa$, it would be linear on $\tau$. By parts 1 and 2, $\kappa$ is not of the form $\sigma$, $\sigma + \operatorname{cone}(e_i)$ or $\operatorname{cone}(e_1, e_2)$. So $\kappa = \sigma' + \operatorname{cone}(e_1, e_2)$ with $\sigma' \ne \{0\}$. By Lemma 12.25.3, part 3, $Y' \to Y_L$ maps $V(\tau)$ into $V(\kappa)$. The cone $\kappa$ has the rays $e_1$ and $e_2$, so $a_1$ and $a_2$ vanish on $V(\kappa)$, and $V(\kappa) = V(\sigma') \times \{a_1 = a_2 = 0\}$. $\square$

**Lemma 12.37.8 (closedness).** Assume (D3). Let $\sigma' \in \Sigma^L$ with $\sigma' \ne \{0\}$. Then
$$S = V(\sigma') \cap U_L \cap \{A = q\} \cap \operatorname{Supp} G_M$$
is closed in $X_M$.

Lean: none.

Status: proved here.

*Proof.* Let $z$ be a point of the closure of $S$ in $X_M$, and let $z \in O_\tau$ with $\tau \in \Sigma_M$. Since $V(\sigma')$ and $\operatorname{Supp} G_M$ are closed, $z \in V(\sigma')$ and $z \in \operatorname{Supp} G_M$. So $\sigma'$ is a face of $\tau$, and by Lemma 12.27.3, $\tau$ has a G-side ray. Since $\mu$ is linear on $\tau$, Lemma 12.27.4, part 2, gives $M(\tau) \ne \emptyset$. Let $x^n \in M(\tau)$. Then $\langle \cdot, n \rangle - \operatorname{val}$ is convex, at least 0 on the orthant and 0 at the rays of $\tau$, so it is 0 on $\tau$, and $\tau \subseteq N_n$. Since $\{0\} \ne \sigma' \subseteq \tau \cap L$, $N_n \cap L \ne \{0\}$.

If $\tau \subseteq L$, then $z \in U_\tau \subseteq U_L$. The set $S$ is closed in $U_L$, because $\{A = q\}$ is closed in $U_L$. So $z \in S$.

Let $\tau \not\subseteq L$, and let $\bar\tau$ be the image of $\tau$ in $N_{\mathbb{R}} / L$. It is a rational polyhedral cone and not $\{0\}$. It lies in the image of $N_n$, a convex cone, which contains no line by (D3). So $\bar\tau$ contains no line, and its dual cone in $(N_{\mathbb{R}} / L)^* = L^\perp$ has interior points. Take a lattice point $n' \in M_L$ in this interior. Then $\langle \rho, n' \rangle \ge 0$ for each ray $\rho$ of $\tau$, with strict inequality for the rays not in $L$, and there is such a ray. So $\chi^{n'}$ is regular on $U_\tau$, and it vanishes on $O_\tau$, because $n' \notin \tau^\perp$. On the other hand, $\chi^{n'}$ is a Laurent monomial in $A_1, A_2$, so on $S \cap U_\tau$ it is the constant $\chi^{n'}(q) \ne 0$. The set $\{\chi^{n'} = \chi^{n'}(q)\}$ is closed in $U_\tau$, and $z$ lies in the closure of $S \cap U_\tau$ in $U_\tau$, so $\chi^{n'}(z) = \chi^{n'}(q) \ne 0$. This contradicts $z \in O_\tau$. $\square$

### Theorem D

**Theorem 12.37.9 (Theorem D, two translated coordinates).** Let $k$ be algebraically closed, and assume Setting D and (D0) to (D3). Then there is a finite sequence of blowups $X_N \to \mathbb{A}^4_k$ of Lemma 12.16.68 for $D$ and $G$, with centers that are regular and closed, such that $D_N$ is regular at each point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$. So K1 holds for $(\mathbb{A}^4_k, I)$ in the strong form $\mathrm{Princ}_4$. The proof does not use [Cut09, Theorem 5.6].

Lean: none.

Status: proved here, given Theorem 12.25.7 and Theorem 12.16.14.

*Proof.* We follow the proof of Theorem 12.27.13, with the second structure of Lemma 12.37.5 in place of the β-structure.

Step 1 (Stage M). Proposition 12.27.7, part 1, gives $X_M \to \mathbb{A}^4$, a sequence of Lemma 12.16.68 with centers that are regular and closed, and $\mu$ is linear on each cone of $\Sigma_M$.

Step 2 (the fans of Stage D). By Lemma 12.37.5, parts 2 and 3, Theorem 12.25.7 applies to $\Sigma'_0$ and the generators of $J'$. It gives star subdivisions at cones $\gamma_1, \dots, \gamma_t$ on which $\mu'$ is not linear, and a fan $\Sigma'$ on which $\mu'$ is linear. Let $Y_0 = Y_L, Y_1, \dots, Y_t = Y'$ be the toric varieties, so that $Y_{j + 1}$ is the blowup of $Y_j$ along $V(\gamma_{j + 1})$. By Lemma 12.37.7, part 3, the smallest cone of $\Sigma'_0$ that contains $\gamma_j$ is $\sigma'_j + \operatorname{cone}(e_1, e_2)$ with $\{0\} \ne \sigma'_j \in \Sigma^L$, and the image of $V(\gamma_j)$ in $Y_L$ lies in $V(\sigma'_j) \times \{a_1 = a_2 = 0\}$. Put
$$S_j = V(\sigma'_j) \cap U_L \cap \{A = q\} \cap \operatorname{Supp} G_M, \qquad K = S_1 \cup \dots \cup S_t.$$
By Lemma 12.37.8 each $S_j$ is closed in $X_M$, so $K$ is closed in $X_M$, and $K \subseteq U_L$.

Step 3 (Stage D and patching). Let $\Pi$ be the sequence of the blowups of the preimages of $U_L$ along the preimages of the sets $V(\gamma_j)$, $j = 1, \dots, t$. By induction on $j$, Lemma 12.37.6 applies to $W = U_L$ after $j$ blowups. Since $\mu'$ is not linear on $\gamma_j$, Lemma 12.37.6, part 2, shows that $\dim \gamma_j \ge 2$ and that over $U_L$ the set $V(\gamma_j)$ lies in the intersection of the supports of the pair. By Lemma 12.25.3, part 5, $V(\gamma_j)$ is closed, irreducible and regular of codimension $\dim \gamma_j \ge 2$, and so is its intersection with the open preimage of $U_L$, if this is not empty. If it is empty, we omit the blowup. So $\Pi$ is a sequence of Lemma 12.16.68 for $(U_L, D_M|_{U_L}, G_M|_{U_L})$. Its centers lie over $K$. Indeed, by Lemma 12.25.3, part 3, for the composite $Y_j \to Y_L$, and by step 2, the image of a center in $X_M$ lies in $V(\sigma'_j) \cap U_L \cap \{A = q\}$. A center lies in the intersection of the supports of the pair, which is the locus where the transform of $I$ is not invertible (Lemma 12.16.68, part 3). This locus maps into the locus where $I \mathcal{O}_{X_M}$ is not invertible, which is $\operatorname{Supp} D_M \cap \operatorname{Supp} G_M$ by the same part. So the image lies in $S_j \subseteq K$. Proposition 12.27.12, applied to $U = X_M$ with its pair, $s = 1$, $V_1 = U_L$ and $K_1 = K$, gives $X_N \to X_M$. The composite $X_N \to \mathbb{A}^4$ is a sequence of Lemma 12.16.68 with centers that are regular and closed. Over $U_L$, $X_N$ is the preimage of $U_L$ in $Y'$.

Step 4 (the end). Let $z$ be a closed point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$, and let $p$ be its image in $X_M$.

(i) Let $p \in U_L$. Then $z$ is a point of $Y'$, and $z \in O_\kappa$ for a cone $\kappa \in \Sigma'$. Since $\mu'$ is linear on $\kappa$, Lemma 12.37.6, part 2, gives $M'(\kappa) \ne \emptyset$ and $D_N = H'$ near $z$. Suppose that $H'$ is not regular at $z$. Let $\omega' = (\omega_0, w_1, w_2)$ be a point of the relative interior of $\kappa$. By Lemma 12.25.3, part 6, $f_\kappa = \operatorname{in}_{\omega'} h^\natural$, and by Lemma 12.25.3, part 4, the point $z^\circ$ of that part is a singular zero of $\operatorname{in}_{\omega'} h^\natural$ on $T'$. The rays of $\Sigma'$ lie in the support of $\Sigma'_0$, so $\omega_0 \in L \cap \mathbb{R}^4_{\ge 0}$ and $w_1, w_2 \ge 0$. If $\omega_0 = 0$, then $\kappa \subseteq \operatorname{cone}(e_1, e_2)$, where $\varphi' = -\operatorname{val}' \le 0$. Then $\kappa$ has no ray with $\varphi' > 0$, and by Lemma 12.37.6, part 1, $z \notin \operatorname{Supp} G_N$, which is false. So $\omega_0 \ne 0$. Let $i \in I(\omega')$. Then each ray of $\kappa$ has $w_i = 0$, so $a_i \in \kappa^\perp$, and in the coordinates of $U_\kappa$, $a_i$ is a monomial in the coordinates that are not set to 1 in $z^\circ$. So $a_i(z^\circ) = a_i(z)$ and $A_i(z^\circ) = A_i(z) = A_i(p) \ne 0$, because $p \in U_L$. This contradicts (D2). So $D_N$ is regular at $z$.

(ii) Let $p \notin U_L$. Then $p \notin K$, so $X_N \to X_M$ is an isomorphism near $p$, and the pair at $z$ is the pair of $X_M$ at $p$. Let $p \in O_\tau$ with $\tau \in \Sigma_M$. Then $\tau \not\subseteq L$. Since $\mu$ is linear on $\tau$, Lemma 12.27.4, part 4, shows that $\tau$ has a G-side ray, $M(\tau) \ne \emptyset$, and $D_M = H_M$ near $p$. Let $x^n \in M(\tau)$, so that $\tau \subseteq N_n$, as in the proof of Lemma 12.37.8, and let $\omega$ be a point of the relative interior of $\tau$. Suppose that $\omega \in L$. Then $\omega \ne 0$, so $N_n \cap L \ne \{0\}$. The image $\bar\tau$ of $\tau$ in $N_{\mathbb{R}} / L$ is not $\{0\}$, and 0 lies in its relative interior, so $\bar\tau$ is a linear subspace and contains a line. This contradicts (D3). So $\omega \notin L$. By Lemma 12.25.3, part 6, $f_\tau = \operatorname{in}_\omega h$, which has no singular zero on $T_N$ by (D0). By Lemma 12.25.3, part 4, $H_M$ is regular at $p$, so $D_N$ is regular at $z$.

Let $\xi$ be a point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ that is not closed. Its closure contains a closed point $z$, which lies in $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$. So $\mathcal{O}_{D_N, z}$ is regular, and its localization $\mathcal{O}_{D_N, \xi}$ is regular [Mat, Theorem 19.3]. Now Lemma 12.16.68, part 5, gives the conclusion of Theorem 12.16.14 for $(\mathbb{A}^4_k, I)$, that is, the strong form. Theorem 12.16.14 is proved from [CJS20, Theorem 0.3] and Lemma 12.7.26, and none of the results used here uses Section 12.21. $\square$

The face may have several singular points in the orbit coordinates. Then we run Stage D once for each point and patch the runs. The condition (D2) must then exclude the singular zeros that belong to the other points, and the next proposition says exactly which ones.

**Proposition 12.37.10 (several points).** Let $k$ be algebraically closed, and assume Setting D without the point $q$, with (D0) and (D3). Let $q_1, \dots, q_s \in (k^*)^2$ be pairwise different, $q_l = (c_1^{(l)}, c_2^{(l)})$. For each $l$ let $a_i^{(l)} = A_i - c_i^{(l)}$, and let (D1$_l$) be (D1) for $q_l$. In run $l$ the torus $T'$ has the coordinates $a_1^{(l)}, a_2^{(l)}$. Assume:

- (D1$_l$) for each $l$;
- (D2$_l$) for each $l$: for each $\omega' = (\omega_0, w_1, w_2)$ as in (D2), the face $\operatorname{in}_{\omega'} h^\natural$, written in $a_1^{(l)}, a_2^{(l)}$, has no singular zero $\zeta$ on $T'$ with $A_i(\zeta) \ne 0$ for each $i \in I(\omega')$, except possibly at points $\zeta$ with $\bar A^{(l)}(\zeta) \in \{q_{l'} : l' \ne l\}$. Here $\bar A^{(l)}(\zeta)$ is the point with the coordinate $A_i(\zeta)$ for $i \in I(\omega')$ and the coordinate $c_i^{(l)}$ for $i \notin I(\omega')$.

Then the conclusion of Theorem 12.37.9 holds.

Lean: none.

Status: proved here, given Theorem 12.25.7 and Theorem 12.16.14.

*Proof.* The element $c$ and $h^\natural$ of Definition 12.37.4 do not depend on the point. For each $l$, steps 1 to 3 of the proof of Theorem 12.37.9 for $q_l$ give the cones $\gamma_j^{(l)}$, the closed sets $S_j^{(l)}$ and $K_l = \bigcup_j S_j^{(l)}$, which is closed in $X_M$ and contained in $U_L \cap \{A = q_l\}$. So the sets $K_l$ are pairwise disjoint. Put $V_l = U_L \setminus \bigcup_{l' \ne l} K_{l'}$. It is open, it contains $K_l$, and $V_l \cap K_{l'} = \emptyset$ for $l' \ne l$. Let $\Pi_l$ be the sequence of run $l$ over $V_l$, as in step 3 with $W = V_l$. Its centers lie over $K_l$. Proposition 12.27.12 gives $X_N \to X_M$.

Let $z$ be a closed point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ over $p \in X_M$. If $p \notin U_L$, step 4 (ii) applies. Let $p \in U_L$. Choose $l$ as follows. If $p \in K_l$ for some $l$, this $l$ is unique. Otherwise, if $A(p) = q_l$ for some $l$, take this $l$, and if not, take any $l$. In each case $p \in V_l$, and over $V_l$, $X_N$ is the preimage of $V_l$ in the fan $\Sigma'_l$ of run $l$. Let $z \in O_\kappa$, $\omega'$ and $z^\circ$ be as in step 4 (i). As there, $\omega_0 \ne 0$, and $A_i(z^\circ) = A_i(p) \ne 0$ for $i \in I(\omega')$. For $i \notin I(\omega')$, some ray of $\kappa$ has $w_i > 0$, so $a_i^{(l)}$ vanishes on $O_\kappa$, and $A_i(p) = A_i(z) = c_i^{(l)}$. So $\bar A^{(l)}(z^\circ) = A(p)$. If $A(p) = q_{l'}$ for some $l'$, then $l' = l$ by the choice of $l$: if $p \in K_l$, then $A(p) = q_l$, and otherwise we chose $l$ with $A(p) = q_l$. So $z^\circ$ is not an excluded point, and (D2$_l$) gives a contradiction as in step 4 (i). The rest is the end of the proof of Theorem 12.37.9. $\square$

The exclusion must be stated with the point $\bar A^{(l)}(\zeta)$, and not coordinate by coordinate. If we excluded each $\zeta$ whose coordinates $A_i(\zeta)$, $i \in I(\omega')$, agree with those of some other $q_{l'}$, a point $p$ with $A(p) = (c_1^{(1)}, c_2^{(2)})$ could be excluded in each run, when $s = 2$ and $q_1$ and $q_2$ differ in both coordinates, and the proof would not cover it. That some exclusion is needed is shown by Proposition 12.37.14 and Exercise 6: for $G = x^2 + x^4$ the face at $w_1 = 0 < w_2$ has singular zeros over the other point.

### The example

**Corollary 12.37.11 (the face of Example 12.30.38).** Let $k$ be algebraically closed of characteristic $p \ge 3$, let $a, b, d, c \ge 0$ be integers that are not all 0, and let $\varepsilon \in \{0, 1\}$. Then K1 holds for $(\mathbb{A}^4_k, (h_\varepsilon, x^a t^b \beta^d u^c))$, with $h_\varepsilon$ as in (12.37.2), in the strong form $\mathrm{Princ}_4$. The proof does not use [Cut09, Theorem 5.6].

Lean: none.

Status: proved here, given Theorem 12.25.7 and Theorem 12.16.14.

*Proof.* We check Setting D and (D0) to (D3), and apply Theorem 12.37.9.

The setting. The polynomial $h_\varepsilon$ is monic of degree $p$ in $\beta$: $h_\varepsilon = \beta^p - c'$ with $c' = -(x t^p + x^{p + 2} + \varepsilon x^{p + 1} t u) \in k[x, t, u]$. In characteristic $p$, $\beta^p - c'$ is irreducible over $k(x, t, u)$ unless $c'$ is a $p$-th power there, and then $\partial_x c' = 0$. But $\partial_x c' = -(t^p + 2 x^{p + 1} + \varepsilon x^p t u) \ne 0$. So $h_\varepsilon$ is irreducible over $k(x, t, u)$, and by Gauss's lemma it is irreducible, so prime, in $k[x, t, u, \beta]$. No coordinate divides it: $x$, $t$ and $u$ do not divide $\beta^p$, and $\beta$ does not divide $x^{p + 2}$. Put $\gamma = (a, b, d, c) \ne 0$. Take $L = \operatorname{span}(\rho_0, e_u)$ and $N_1 = \mathbb{Z}(1, 1, 1, 0) \oplus \mathbb{Z}(0, 0, 1, 0)$. This is a complement: the vectors $\rho_0, e_u, (1, 1, 1, 0), (0, 0, 1, 0)$ have the determinant $\pm 1$. The characters $Y_1, Y_2$ vanish on $N_1$, so $M_0$ is spanned by $Y_1, Y_2$, and we take $A_1 = A$, $A_2 = \mu$ and $q = (-2, 1/4)$ (Proposition 12.37.3). Then $L \cap \mathbb{R}^4_{\ge 0} = C_0$. At $\omega = \lambda \rho_0 + \nu e_u \in C_0 \setminus \{0\}$ the monomials of $h_0$ have the weight $\lambda p (p + 2)$, and $x^{p + 1} t u$ has the weight $\lambda (p + 1)^2 + \nu > \lambda p (p + 2)$. So $\operatorname{in}_\omega h_\varepsilon = h_0$ there. By Proposition 12.37.3, part 2,
$$h_\varepsilon = A^{-(p + 2)} Y_1^{p (p + 2)} \big( f(A, \mu) + \varepsilon Y_1 Y_2 \big),$$
so $\chi^c = A^{-(p + 2)}$ and $h^\natural = Y_1^{p (p + 2)} (f(A, \mu) + \varepsilon Y_1 Y_2)$. It is divisible by neither $A$ nor $\mu$, because $f$ has the terms $1$ and $A$. In the coordinates $a = A + 2$ and $m = \mu - 1/4$, Proposition 12.37.3, part 4, gives
$$h^\natural = Y_1^{p (p + 2)} \Big( \frac{a^2}{4} + 4 m^p - 4 a m^p + a^2 m^p + \varepsilon Y_1 Y_2 \Big).$$

(D0). Let $\omega \in \mathbb{R}^4_{\ge 0} \setminus L$. The three monomials of $h_0$ have the same weight only on $L$, so $\operatorname{in}_\omega h_\varepsilon$ does not contain all three. If it contains $x^{p + 1} t u$ (so $\varepsilon = 1$), its derivative in $u$ is $x^{p + 1} t \ne 0$ on the torus. Otherwise it is a monomial, which has no zero on the torus, or the sum of two monomials of $h_0$. For $\beta^p + x t^p$ the derivative in $x$ is $t^p \ne 0$. For $\beta^p + x^{p + 2}$ it is $(p + 2) x^{p + 1} = 2 x^{p + 1} \ne 0$. For $x t^p + x^{p + 2} = x (t^p + x^{p + 1})$, a zero on the torus has $t^p = -x^{p + 1}$, and there the derivative in $x$ is $t^p + 2 x^{p + 1} = x^{p + 1} \ne 0$.

(D1). For $\omega \in C_0 \setminus \{0\}$, $\operatorname{in}_\omega h_\varepsilon = h_0 = x^{p + 2} f(A, \mu)$. Here $f(-2, \mu) = 4 \mu^p - 1 \ne 0$ and $f(A, 1/4) = (A + 2)^2 / 4 \ne 0$. So $h_0$ is divisible neither by $A + 2$ nor by $\mu - 1/4$.

(D2). Let $\omega' = (\omega_0, w_1, w_2)$ with $\omega_0 = \lambda \rho_0 + \nu e_u \ne 0$ and $w_1, w_2 \ge 0$. The weights of $Y_1$ and $Y_2$ are $\lambda$ and $\nu$. A singular zero of $Y_1^{p (p + 2)} g$ on $T'$ is a singular zero of $g$, so we drop the factor. The terms $a^2 / 4$, $4 m^p$, $-4 a m^p$, $a^2 m^p$ and $\varepsilon Y_1 Y_2$ have the weights $2 w_1$, $p w_2$, $w_1 + p w_2$, $2 w_1 + p w_2$ and $\lambda + \nu > 0$. If the face contains $Y_1 Y_2$, its derivative in $Y_2$ is $Y_1 \ne 0$, because no other term contains $Y_2$. Otherwise the face is a face of $f(a, m)$. The term $a m^p$ is never in it: its weight is larger than $p w_2$ if $w_1 > 0$, and larger than $2 w_1 = 0$ if $w_1 = 0 < w_2$, and if $w_1 = w_2 = 0$ all terms have the weight 0. If $w_1 = w_2 = 0$, the face is $f$, and $I(\omega') = \{1, 2\}$. By Proposition 12.37.3, part 3, the only singular point of $f$ with $A \mu \ne 0$ is $q$, that is, $a = m = 0$, which is not a point of $T'$. If $w_1 = 0 < w_2$, the face is $a^2 / 4$, whose derivative in $a$ is $a / 2 \ne 0$. If $w_1 > 0 = w_2$, the face is $4 m^p$, which has no zero on $T'$. If $w_1, w_2 > 0$, the face is $a^2 / 4$, $4 m^p$ or $a^2 / 4 + 4 m^p$, and none of them has a singular zero on $T'$.

(D3). Let $n$ be an exponent of $h_\varepsilon$ with $N_n \cap L \ne \{0\}$. Then $n$ is an exponent of $\operatorname{in}_\omega h_\varepsilon = h_0$ for some $\omega \in C_0 \setminus \{0\}$, so $n$ is a vertex of the triangle $\Delta$ of the exponents of $h_0$. Let $n', n''$ be the other two vertices. Then $N_n \subseteq \{\omega : \langle \omega, n' - n \rangle \ge 0, \ \langle \omega, n'' - n \rangle \ge 0\}$. Since $L = \{n' - n, n'' - n\}^\perp$, the two functionals $\langle \cdot, n' - n \rangle$ and $\langle \cdot, n'' - n \rangle$ are a basis of the dual of $N_{\mathbb{R}} / L$. So the image of $N_n$ lies in a simplicial cone of $N_{\mathbb{R}} / L$, which contains no line. $\square$

In the case $\varepsilon = 0$ and $c = 0$, the ideal is pulled back from $\mathbb{A}^3$ by the projection that forgets $u$, and Proposition 12.16.9 also gives K1. The other cases are not pulled back in this way, and for them Corollary 12.37.11 is new. In the language of the next part, $h_0 = \beta^p + C^p G(X)$ with $C = t^2 / x$, $X = x^{p + 1} / t^p = 1/A$ and $G(X) = X + X^2$ (Lemma 12.37.12, Example), and in the coordinates $A_1 = 1/A$ and $A_2 = \mu$ the face is $A^2 (\mu^p + X + X^2)$, which is of the form of Proposition 12.37.14 with $i = 1$ and $j = 2$.

### Degenerate faces of rank 1

Now we return to the model of Section 12.30. Keep the notation of Lemma 12.30.31: $M_P$ is a lattice of rank 3, $h = r^p + a_1 r + a_0$ with $a_0, a_1 \in k[M_P]$, and $k$ is algebraically closed of characteristic $p \ge 3$. Let $a_1$ be a monomial, and assume that $a_0$ has been cleaned by Theorem 12.30.33, part 1. By Lemma 12.30.31, a face of $h$ that contains the term of $a_1 r$ has no singular zero, and every other face is $\varepsilon r^p + B$ with $\varepsilon \in \{0, 1\}$ and $B$ a face of $a_0$. Let $d_F$ be the dimension of the Newton polytope of the face. Let $\varepsilon = 1$. If $d_F = 1$, the face is $r^p + b \chi^n$, and by Lemma 12.30.31, parts 2 and 3, it has a singular zero only if $n \in p M_P$. Then it is a hidden $p$-th power, which Theorem 12.30.33, part 2, excludes. So the first degenerate case is $\varepsilon = 1$ and $d_F = 2$. Then the exponents of $B$ lie on a line, and $B$ has at least two terms. Let $m \in M_P$ be a primitive vector along the line. Then
$$B = \chi^n g(\chi^m)$$
with $n \in M_P$ and a polynomial $g$ in one variable with $g(0) \ne 0$ and at least two terms. By Lemma 12.30.31, part 2, the singular zeros of $r^p + B$ on the torus lie over the torus points $\zeta$ with $dB(\zeta) = 0$ and $B(\zeta) \ne 0$.

**Lemma 12.37.12 (rank 1).** Let $B = \chi^n g(\chi^m)$ be as above, and let $\bar n, \bar m$ be the images of $n, m$ in $M_P / p M_P$.

1. If $\bar n$ and $\bar m$ are linearly independent over $\mathbb{F}_p$, then $r^p + B$ has no singular zero on the torus.
2. Otherwise $\bar n = \lambda \bar m$ for a unique integer $0 \le \lambda < p$. Put $X = \chi^m$, $C = \chi^{(n - \lambda m) / p}$ and $G(X) = X^\lambda g(X)$. Then $B = C^p G(X)$ and $dB = C^p G'(X) \, dX$. The singular zeros of $r^p + B$ on the torus are the points with $G'(X) = 0$, $G(X) \ne 0$ and $r^p = -B$. If we write $G = \sum_{i = 0}^{p - 1} X^i G_i(X^p)$, then $B = \sum_{i = 0}^{p - 1} X^i A_i^p$ with $A_i = C \, G_i^{(1/p)}(X)$, where $G_i^{(1/p)}$ is the polynomial whose coefficients are the $p$-th roots of those of $G_i$.
3. In case 2, let $\zeta$ be a singular zero with $X(\zeta) = x_0$, and let $e = \operatorname{ord}_{x_0} (G - G(x_0)) \ge 2$. Then the order of $r^p + B$ at $\zeta$ is $\min(p, e)$.

Lean: none.

Status: proved here.

*Proof.* We use the logarithmic differential: for a Laurent polynomial $F = \sum b_j \chi^{m_j}$ on the torus, $\operatorname{dlog}$-coordinates give $dF = \sum_j b_j \chi^{m_j} \bar m_j \in M_P \otimes k$, where $\bar m_j$ is the image of $m_j$, and $dF(\zeta) = 0$ if and only if this vector vanishes at $\zeta$. This is the computation of the proof of Lemma 12.30.31, part 3.

Part 1. With $X = \chi^m$, $dB = \chi^n (g(X) \bar n + X g'(X) \bar m)$. Vectors with entries in $\mathbb{F}_p$ that are independent over $\mathbb{F}_p$ are independent over $k$. So $dB(\zeta) = 0$ gives $g(X(\zeta)) = 0$, and then $B(\zeta) = 0$. So no torus point has $dB = 0$ and $B \ne 0$.

Part 2. Since $m$ is primitive, $m \notin p M_P$, so $\bar m \ne 0$, and if $\bar n, \bar m$ are dependent, then $\bar n = \lambda \bar m$ for a unique $\lambda$ with $0 \le \lambda < p$. Then $n - \lambda m \in p M_P$, so $C$ is a character, and $C^p X^\lambda = \chi^n$, so $B = C^p G(X)$. In characteristic $p$, $d(C^p) = p C^{p - 1} dC = 0$, so $dB = C^p G'(X) \, dX$. Here $dX = X \bar m \ne 0$ on the torus, and $C \ne 0$ there. So $dB(\zeta) = 0$ if and only if $G'(X(\zeta)) = 0$, and $B(\zeta) \ne 0$ if and only if $G(X(\zeta)) \ne 0$. The last claim holds because $G_i(X^p) = (G_i^{(1/p)}(X))^p$ in characteristic $p$, since $k$ is perfect.

Part 3. Since $\bar m \ne 0$, we can extend $m$ to a basis $m, m', m''$ of $M_P$, and $X - x_0$, $\chi^{m'} - \chi^{m'}(\zeta)$, $\chi^{m''} - \chi^{m''}(\zeta)$ and $\rho = r - r(\zeta)$ are local coordinates at $\zeta$. Put $C_0 = C(\zeta)$, $r_0 = r(\zeta)$ and $\delta = C - C_0$, a function that vanishes at $\zeta$. In characteristic $p$,
$$r^p + C^p G(X) = r_0^p + \rho^p + C^p G(x_0) + C^p (G(X) - G(x_0)) = \big( r_0^p + C_0^p G(x_0) \big) + \big( \rho^p + G(x_0) \delta^p \big) + C^p (G(X) - G(x_0)).$$
The first bracket is 0, because $r_0^p = -B(\zeta)$. The second bracket is $(\rho + G(x_0)^{1/p} \delta)^p$, and its part of degree $p$ is $(\rho + G(x_0)^{1/p} \ell)^p$, where $\ell$ is the linear part of $\delta$. This is not 0, because $\ell$ does not involve $\rho$. The last term is $C^p u (X - x_0)^e$ with a unit $u$, so it has the order $e$ and the leading form $C_0^p u(\zeta) (X - x_0)^e$. If $e < p$, the order is $e$. If $e > p$, the order is $p$. If $e = p$, the part of degree $p$ is $(\rho + G(x_0)^{1/p} \ell + C_0 u(\zeta)^{1/p} (X - x_0))^p \ne 0$. So the order is $\min(p, e)$. $\square$

So every degenerate face with $\varepsilon = 1$ and $d_F = 2$ is of *rank 1*: $B = \sum_{i = 0}^{p - 1} X^i A_i^p$ with one character $X$. The order at a singular zero is at most $p - 1$ unless $e \ge p$, that is, unless $G_i(x_0^p) = 0$ for each $i \ge 1$, which says that $A_i(\zeta) = 0$ for each $i \ge 1$. At such a point the face is $(r + A_0)^p + \sum_{i \ge 1} X^i A_i^p$ with all the $A_i$, $i \ge 1$, zero at the point, a hidden $p$-th power at the point that no toric change of coordinates removes. We do not treat this case.

We return to the face of Example 12.30.38. To write it in this form, use the characters $x, t$ of $M_P$, so that $B = x t^p + x^{p + 2}$. Then $n = (1, p)$, $m = (p + 1, -p)$, $g(X) = 1 + X$ and $\lambda = 1$. So $C = \chi^{(n - m)/p} = \chi^{(-1, 2)} = t^2 / x$, $X = x^{p + 1} / t^p = 1/A$ and $G(X) = X + X^2$. Indeed $C^p X = x t^p$ and $C^p X^2 = x^{p + 2}$. Here $G' = 1 + 2X$ vanishes at $X = -1/2$, that is, at $A = -2$, and $G(-1/2) = -1/4 \ne 0$. Since $G - G(-1/2) = (X + 1/2)^2$, $e = 2$, and the order is 2, as in Proposition 12.37.2.

**Proposition 12.37.13 (two terms).** In Lemma 12.37.12, case 2, let $G = c_1 X^i + c_2 X^j$ with $c_1 c_2 \ne 0$ and integers $i < j$. We allow $i < 0$, so that $G$ is a Laurent polynomial.

1. If $p \mid i$ and $p \mid j$, then the exponents of $B$ lie in $p M_P$, and the face $r^p + B$ is a hidden $p$-th power. After Theorem 12.30.33 this case does not occur (Theorem 12.30.33, part 2).
2. If $p \mid (j - i)$ and $p \nmid i$, then $G' = i G / X$, and the face has no singular zero on the torus.
3. If $p$ divides exactly one of $i$ and $j$, then $G'$ has no root in $k^*$, and the face has no singular zero on the torus.
4. If $p$ divides none of $i$, $j$ and $j - i$, then $G'$ has exactly $j - i$ roots in $k^*$. At each root $x_0$, $G(x_0) = c_1 x_0^i (j - i) / j \ne 0$ and $G''(x_0) = c_1 i (i - j) x_0^{i - 2} \ne 0$. So the face has singular zeros, and the order of $r^p + B$ at each of them is 2.

Lean: none.

Status: proved here.

*Proof.* The exponents of $B = C^p G(X)$ are $p e_C + i m$ and $p e_C + j m$, where $C = \chi^{e_C}$. Part 1. If $p \mid i$ and $p \mid j$, they lie in $p M_P$, and $r^p + B$ is a hidden $p$-th power. Theorem 12.30.33, part 2, says that no face of the cleaned polynomial is of this kind. Part 2. If $j \equiv i$ modulo $p$, then $G' = i c_1 X^{i - 1} + j c_2 X^{j - 1} = i X^{-1} (c_1 X^i + c_2 X^j)$. So each root of $G'$ in $k^*$ is a root of $G$, and Lemma 12.37.12, part 2, gives no singular zero. Part 3. If $p \mid i$ and $p \nmid j$, then $G' = j c_2 X^{j - 1}$, which has no root in $k^*$. The case $p \nmid i$, $p \mid j$ is the same. Part 4. Here $G' = X^{i - 1} (i c_1 + j c_2 X^{j - i})$, and its roots in $k^*$ are the roots of $X^{j - i} = -i c_1 / (j c_2)$. The right side is not 0, and $p \nmid j - i$, so there are $j - i$ distinct roots. At a root, $c_2 x_0^{j - i} = -i c_1 / j$, so
$$G(x_0) = x_0^i (c_1 + c_2 x_0^{j - i}) = c_1 x_0^i \Big( 1 - \frac{i}{j} \Big) = c_1 x_0^i \frac{j - i}{j} \ne 0,$$
$$G''(x_0) = x_0^{i - 2} \big( i (i - 1) c_1 + j (j - 1) c_2 x_0^{j - i} \big) = x_0^{i - 2} c_1 \big( i (i - 1) - i (j - 1) \big) = c_1 i (i - j) x_0^{i - 2} \ne 0.$$
Since $p \ge 3$, $G^{[2]}(x_0) = G''(x_0) / 2 \ne 0$, so $e = 2$, and Lemma 12.37.12, part 3, gives the order $\min(p, 2) = 2$. $\square$

The example is part 4 with $i = 1$ and $j = 2$. In parts 2 and 3 the face is not degenerate, although its exponents are dependent modulo $p$. So the condition of Theorem 12.30.33, part 3, is sufficient but not necessary.

**Proposition 12.37.14 (two-term faces in Setting D).** Let $k$ be algebraically closed of characteristic $p \ge 3$, and let $h$, $\gamma$, $L$, $N_1$, $A_1$ and $A_2$ be as in Definition 12.37.4, parts 1 to 3, without the point $q$. Let $G = c_1 X^i + c_2 X^j$ be as in Proposition 12.37.13, part 4, with $0 \le i < j$, and put $f(A_1, A_2) = A_2^p + G(A_1)$. Assume:

- (F) there is $e \in M$ with $\operatorname{in}_\omega h = \chi^e f(A_1, A_2)$ for each $\omega \in (L \cap \mathbb{R}^4_{\ge 0}) \setminus \{0\}$, and $\chi^{-e_L} h \in k[M_0][A_1, A_2]$.

Let $x_1, \dots, x_s$ be the roots of $G'$ in $k^*$, let $y_l \in k^*$ be the $p$-th root of $-G(x_l)$, and put $q_l = (x_l, y_l)$. Then:

1. $c = e_L$ and $h^\natural = \chi^{e_0} f + R$, where each term of $R$ has a part $n_0 \ne e_0$. The points $q_l$ are pairwise different, and they are the singular points of $f$ on $(k^*)^2$.
2. (D1$_l$) holds for each $l$.
3. Let $\omega' = (\omega_0, w_1, w_2)$ be as in (D2), and assume that no monomial of $R$, written in $a_1^{(l)}, a_2^{(l)}$, has the minimal weight at $\omega'$. Then the condition of (D2$_l$) of Proposition 12.37.10 holds at $\omega'$.

So if (D0) and (D3) hold, and if for each $l$ the condition of (D2$_l$) holds at the weights $\omega'$ at which a monomial of $R$ has the minimal weight, then Proposition 12.37.10 applies, and K1 holds for $(\mathbb{A}^4_k, (h, x^\gamma))$ in the strong form.

Lean: none.

Status: proved here, given Theorem 12.25.7 and Theorem 12.16.14 for the last sentence.

*Proof.* Part 1. Write $h = \sum_{n_0} \chi^{n_0} H_{n_0}$ with $H_{n_0} \in k[M_L]$. For $\omega \in L$ the weight of a term of $h$ depends only on its part $n_0$. Let $\omega \in (L \cap \mathbb{R}^4_{\ge 0}) \setminus \{0\}$. All the terms with the part $e_0$ have the weight of $\chi^e$ at $\omega$, so they lie in $\operatorname{in}_\omega h = \chi^e f$. Since $\chi^e f$ has only terms with the part $e_0$, $\chi^{e_0} H_{e_0} = \chi^e f$. By (F) all the terms of $h$ have $A$-exponents at least those of $\chi^{e_L}$, and $\chi^e f$ has terms with the exponents of $\chi^{e_L} A_2^p$ and $\chi^{e_L} A_1^i$, whose $A_1$-exponent and $A_2$-exponent, respectively, are those of $\chi^{e_L}$, because $i \ge 0$. So $c = e_L$, and $h^\natural = \chi^{-c} h = \chi^{e_0} f + R$, where $R$ collects the terms with the parts $n_0 \ne e_0$. The partial derivatives of $f$ are $\partial f / \partial A_1 = G'(A_1)$ and $\partial f / \partial A_2 = p A_2^{p - 1} = 0$. So a singular point of $f$ on $(k^*)^2$ has $A_1 = x_l$ for some $l$, and $A_2^p = -G(x_l)$, so $A_2 = y_l$. The $x_l$ are pairwise different, so the $q_l$ are. By Proposition 12.37.13, part 4, $G(x_l) \ne 0$, so $y_l \ne 0$.

Part 2. For $\omega$ as in (D1), $\operatorname{in}_\omega h = \chi^e f$. Here $f(x_l, A_2) = A_2^p + G(x_l) = A_2^p - y_l^p = (A_2 - y_l)^p \ne 0$, and $f(A_1, y_l) = G(A_1) - G(x_l) \ne 0$, because $G$ is not constant. So $\chi^e f$ is divisible neither by $A_1 - x_l$ nor by $A_2 - y_l$.

Part 3. Fix $l$, and write $a = A_1 - x_l$ and $m = A_2 - y_l$. Since $G'(x_l) = 0$,
$$f = (m + y_l)^p + G(x_l + a) = m^p + y_l^p + G(x_l) + \sum_{k \ge 1} G^{[k]}(x_l) a^k = m^p + \sum_{k \ge 2} G^{[k]}(x_l) a^k,$$
with $\kappa = G^{[2]}(x_l) \ne 0$ by Proposition 12.37.13, part 4. All the monomials of $\chi^{e_0} f$ have the same part $e_0$, so by the assumption on $R$ the face at $\omega'$ is $\chi^{e_0}$ times the face of $f$ at $(w_1, w_2)$. A singular zero of $\chi^{e_0} F$ on $T'$ is a singular zero of $F$, so we study the faces of $f$.

- $w_1 = w_2 = 0$. The face is $f$, and $I(\omega') = \{1, 2\}$. A singular zero $\zeta$ on $T'$ with $A_1(\zeta) A_2(\zeta) \ne 0$ is a singular point of $f$ on $(k^*)^2$ with $a, m \ne 0$, so $A(\zeta) = q_{l'}$ with $l' \ne l$. Then $\bar A^{(l)}(\zeta) = A(\zeta) = q_{l'}$, and $\zeta$ is excluded.
- $w_1 = 0 < w_2$. The face is $\sum_{k \ge 2} G^{[k]}(x_l) a^k = G(A_1) - G(x_l)$, and $I(\omega') = \{1\}$. At a singular zero $\zeta$, $G'(A_1(\zeta)) = 0$ and $G(A_1(\zeta)) = G(x_l)$, with $a(\zeta) \ne 0$. So $A_1(\zeta) = x_{l'}$ with $l' \ne l$ and $G(x_{l'}) = G(x_l)$. Then $y_{l'} = y_l$, because a $p$-th root is unique in characteristic $p$. So $\bar A^{(l)}(\zeta) = (x_{l'}, y_l) = q_{l'}$, and $\zeta$ is excluded.
- $w_2 = 0 < w_1$. The face is $m^p$, which has no zero on $T'$.
- $w_1, w_2 > 0$. Among the terms $a^k$, $k \ge 2$, the term $\kappa a^2$ has the least weight $2 w_1$. So the face is $m^p$, $\kappa a^2$ or $m^p + \kappa a^2$. The derivative in $a$ of the last two is $2 \kappa a \ne 0$ on $T'$, and $m^p$ has no zero there.

The last sentence follows from parts 2 and 3 and Proposition 12.37.10. $\square$

The second case of part 3 shows why Proposition 12.37.10 needs an exclusion. By the proof of Proposition 12.37.13, part 4, the critical points $x_l$ are the roots of $X^{j - i} = -i c_1 / (j c_2)$, so $x_{l'} = \eta x_l$ with $\eta^{j - i} = 1$, and $G(x_{l'}) = \eta^i G(x_l)$. So two critical points have the same critical value if and only if $\eta^i = 1$, and this happens for some $l' \ne l$ if and only if $\gcd(i, j - i) > 1$. For $G = X^2 + X^4$ the critical points are the two roots of $X^2 = -1/2$, and both critical values are $-1/4$ (Exercise 6).

Corollary 12.37.11 is the case $G = X + X^2$, with $A_1 = 1/A$, $A_2 = \mu$ and $\chi^e = A^{-p} Y_1^{p (p + 2)}$, since $h_0 = A^{-(p + 2)} Y_1^{p (p + 2)} f(A, \mu)$ and $f(A, \mu) = A^2 (\mu^p + A^{-1} + A^{-2})$. There $s = 1$. In the β-chart of Section 12.30 the face $r^p + C^p G(X)$ of Lemma 12.37.12 has the same form: with $A_1 = X$ and $A_2 = r / C$, $r^p + C^p G(X) = C^p (A_2^p + G(A_1))$. The characters $X$ and $r / C$ are a basis of the saturated lattice of the characters that vanish on the plane of weights of the face, because $m$ is primitive and $r$ has the coefficient 1. But Theorem 12.37.9 is stated on $\mathbb{A}^4$ with the orthant, and the β-chart of Theorem 12.30.27 is a chart of a toric variety over $X_M$. Theorem D inside that chart is open (Problem 12.37.17).

### What remains

**Remark 12.37.15 (the list of the faces).** Let $h = r^p + a_1 r + a_0$ be as in Lemma 12.30.31, with a monomial $a_1$ and with $a_0$ cleaned by Theorem 12.30.33.

- The faces that contain the term of $a_1 r$ have no singular zero (Lemma 12.30.31, part 1).
- $\varepsilon = 1$, $d_F = 1$: a face with a singular zero is a hidden $p$-th power, and Theorem 12.30.33, part 2, excludes it.
- $\varepsilon = 1$, $d_F = 2$: the face is of rank 1 (Lemma 12.37.12). If $B$ has two terms, Proposition 12.37.13 decides when it is degenerate, and when such a face occurs on $\mathbb{A}^4$ in the form (F), Proposition 12.37.14 reduces K1 to (D0), (D3) and (D2$_l$) at the weights where the other terms of $h$ enter the face. In general, a face with $d_F = 2$ has a normal cone of dimension 2, and with $L$ its span it is $\chi^{c + n_0} f(A_1, A_2)$ with one part $n_0$, because the weight of $\chi^n$ on $L$ depends only on $n_0$. Its singular zeros on the torus are $T_{N_0} \times (\operatorname{Sing} V(f) \cap T_{N_1})$. Let $f$ have no monomial factor. If $f$ is square-free, the reduced curve $V(f)$ over the perfect field $k$ is regular outside finitely many points, so the singular zeros form finitely many $T_{N_0}$-orbits. If $g^2 \mid f$ with $g$ not a monomial, every zero of $g$ on $T_{N_1}$, a curve, is a singular zero. So the singular zeros form finitely many $T_{N_0}$-orbits if and only if $f$ is square-free. Theorem D and Proposition 12.37.10 need this, because (D2) at $\omega' = (\omega_0, 0, 0)$ asks that the singular points of $f$ on $T_{N_1}$ are among the points $q_l$.
- $\varepsilon = 1$, $d_F \ge 3$: the normal cone is at most a ray, the orbit torus has dimension at least 3, and the singular zeros can form curves in it. Two translated coordinates do not isolate them. This case is open.
- $\varepsilon = 0$: the face is a face $B$ of $a_0$ alone, and it does not involve $r$. For two terms $c_1 \chi^{n_1} + c_2 \chi^{n_2}$ with $n_1 - n_2 \in p M_P$ the singular zeros are translates of a subtorus of codimension 1, and one translated coordinate should suffice, by analogy with Stage β of Theorem 12.25.18 and Procedure 2 of Theorem 12.27.21. These are two instances, not a general theorem, and we do not prove the general statement. The faces with three or more terms are open.
- Higher powers of $r$ and a non-monomial $a_1$ are outside the model (12.30.3) with a monomial $a_1$ (Problem 12.30.40, parts 2 and 3).

**Remark 12.37.16 (maximal contact).** For the face $h_0$, $x \partial_x h_0 = x (t^p + (p + 2) x^{p + 1}) = x P = x^{p + 2} (A + 2)$. So on the orbit $O_\sigma$ of a cone $\sigma \subseteq C_0$ the zero set of $x \partial_x h_0$, divided by the monomial, is $\{A = -2\}$, and it contains the singular locus of $\{f = 0\}$. Since $h_0$ has the order 2 along the singular locus (Proposition 12.37.2), the divisor of $x \partial_x h_0$, minus its toric part, is a natural candidate for a hypersurface of maximal contact for the stage of order 2. A route through it would use the scheme of Section 12.21, through Theorem 12.21.22 and Definition 12.21.14, and so [Cut09, Theorem 5.6], through Theorem 12.21.7. It would also need a contact for the stage of order 1, which is open, and a contact cover in the sense of Definition 12.33.8 (compare Question 12.33.17). For a general face of rank 1 one may ask whether $\binom{x \partial_x}{\mu - 1} h$ is a global logarithmic maximal contact at the points of order $\mu < p$. This is open: the local statement is easy, but a global argument off the face is missing. We do not use this route. Theorem D replaces it by a second toric structure.

**Problem 12.37.17 (open items).**

1. Theorem D inside the β-structure of Theorem 12.30.27, that is, a third toric structure over the chart of that theorem.
2. $\mathrm{RelPrinc}_{4, \rm closed}$ (Definition 12.32.20) at the points that Theorem 12.32.17 leaves, for faces where (D2) fails, so that Theorem 12.32.22 applies. For the pairs of Corollary 12.37.11 this is not needed: Theorem 12.37.9 gives the strong form directly, as in Remark 12.32.36.
3. Faces with $\varepsilon = 1$ and $d_F \ge 3$.
4. Faces with $\varepsilon = 0$, as a general statement.
5. Higher powers of $r$ and a non-monomial $a_1$ (Problem 12.30.40, parts 2 and 3).
6. The local hidden $p$-th power of rank 1: a singular zero of a face of rank 1 at which all $A_i$ with $i \ge 1$ vanish (after Lemma 12.37.12). Corollary 12.41.3 shows that this does not occur for the faces of a cleaned polynomial with a monomial $a_1$, because there $A_0 = 0$.
7. A contact for the stage of order 1 on the route of Remark 12.37.16, and the global Hasse form of maximal contact.

Lean: none.

Status: open.

**Remark 12.37.18 (computer checks).** No item of this section depends on these runs. Singular zeros on a torus were tested by a Gröbner basis over $\mathbb{F}_p$ of $f$, its partial derivatives (or the $x_i \partial_i f$) and $1 - T \prod_i x_i$, which is $\{1\}$ exactly when $f$ has no singular zero on the torus over the algebraic closure.

1. The author. Sympy 1.14.0 over $\mathbb{F}_p$ for $p = 3, 5, 7, 11, 13$. The identity of Lemma 12.37.1 holds. The chart of Proposition 12.37.3 gives $h_0 = Y_1^{p (p + 2)} A^{-(p + 2)} f$ and $x^{p + 1} t u = Y_1^{(p + 1)^2} A^{-(p + 2)} Y_2$, and both forms of $f$ hold. A lexicographic Gröbner basis of $(f, \partial_A f, 1 - T A \mu)$ gives the single point $(-2, 1/4)$. At the points $(x_0, -2 x_0^2, x_0^3)$ of the singular locus with $x_0 \in \mathbb{F}_p^*$, $h_0$ has the order 2 and the tangent cone $x_0^p (x - x_0)^2$. Among the 15 nonempty subsets of the four monomials of $h_1$, only $\{\beta^p, x t^p, x^{p + 2}\}$ has a singular zero on the torus, and 4000 random weights in the orthant and the weights of $C_0$ show that it is a face only on $C_0$. For (D2), 3000 random weights $\omega'$ gave 5 to 12 faces of $h^\natural$ for each $(p, \varepsilon)$, and none has a singular zero with the conditions of (D2). A test of the Hasse form of Remark 12.37.16 on random faces of rank 1 finished for $p = 5$ and not for $p = 7$.
2. The referee. Sympy 1.14.0 over $\mathbb{F}_p$ for $p = 3, 5, 7$, each prime in less than 10 seconds, with scripts that do not depend on the author's. The identity holds, multiplied by $4^p$. The chart holds exactly over $\mathbb{Z}$, and the exponent matrix of $(t/x, u, A, \mu)$ has the determinant 1. Both forms of $f$ hold. The Gröbner basis gives one point with $\mu = 1/4$, that is, $\mu = 1, 4, 2$ for $p = 3, 5, 7$. The order is 2 at the points above. All 15 subsets were tested; with 20000 random weights and the weights of $C_0$ there are 8 faces, and the degenerate subset occurs only on $C_0$. For (D2), random weights and the grid $\{0, \dots, 3\}^4$ give 6 classes of faces for $\varepsilon = 0$ and 13 for $\varepsilon = 1$, and none has a singular zero. For two-term faces, $120 + 120 + 70$ random samples and 45 samples for each prime on dependent lines (with 13, 23 and 31 degenerate cases) agree with Lemma 12.37.12 and Proposition 12.37.13. The choice $C = t^2 / x$ in the example after Lemma 12.37.12 works, and $C = t$ does not. For $G = X^2 + X^4$ the face at $w_1 = 0 < w_2$ has a singular zero over the other point.

### Exercises

1. Check Lemma 12.37.1 for $p = 3$ by expanding both sides. Hint: $4^{p - 1} = 1$ in $\mathbb{F}_p$, so $4 (t^2 / 4)^p = t^{2p}$.
2. Check that $f(-2, \mu) = 4 \mu^p - 1 = 4 (\mu - 1/4)^p$ and $f(A, 1/4) = (A + 2)^2 / 4$. Hint: $(1/4)^p = 1/4$ in $\mathbb{F}_p$.
3. Show that the vectors $(1, p, -p, 0)$ and $(p + 2, 0, -p, 0)$ vanish on $\rho_0$ and $e_u$, and deduce $L = \{n' - n, n'' - n\}^\perp$ in the proof of Corollary 12.37.11. Hint: $p + p (p + 1) - p (p + 2) = 0$.
4. In the example after Lemma 12.37.12, check that $C^p (X + X^2) = x t^p + x^{p + 2}$ for $C = t^2 / x$ and $X = x^{p + 1} / t^p$, and that $C = t$ does not work. Hint: compare the exponents of $x$.
5. Let $G = X + X^{p + 1}$. Show that $G' = (1 + X)^p$ and that the only root of $G'$ is a root of $G$. Which part of Proposition 12.37.13 applies? Hint: $(p + 1) X^p = X^p$.
6. Let $G = X^2 + X^4$ and $p \ge 3$. Find the two critical points $\pm x_1$, show that $G(\pm x_1) = -1/4$, and find the singular zeros of the face $G(A_1) - G(x_1)$ of Proposition 12.37.14 at $w_1 = 0 < w_2$. Over which point $q_{l'}$ do they lie? Hint: $x_1^2 = -1/2$.
7. Check that $x \partial_x h_0 = x^{p + 2} (A + 2)$. Hint: $p + 2 = 2$ in $k$.
8. In Proposition 12.37.13, part 4, take $i = 1$, $j = 3$, $c_1 = c_2 = 1$ and $p = 5$. Find the critical points and the critical values. Hint: $3 X^2 = -1$.

### What this section does not prove

- It does not apply Theorem D inside the β-structure of Theorem 12.30.27, so it does not settle Problem 12.30.40, part 3, in general (Problem 12.37.17, part 1).
- It does not treat the faces with $\varepsilon = 1$ and $d_F \ge 3$, the faces with $\varepsilon = 0$ in general, higher powers of $r$, or a non-monomial $a_1$.
- It does not prove the route through maximal contact of Remark 12.37.16, and it does not prove the global Hasse form of maximal contact.
- It does not check the snc clause of Section 12.29 for the pairs of Corollary 12.37.11, so it does not give $\mathrm{K1}^{\log}$ (Conjecture 12.16.37) for them.
- It does not prove K1 in general, nor Conjecture 12.16.24 or Conjecture 12.16.25.
- It works over an algebraically closed field. We do not do the descent to other fields here.

### Status

- Lemmas 12.37.1, 12.37.5 to 12.37.8 and 12.37.12, Propositions 12.37.2, 12.37.3 and 12.37.13, and parts 1 to 3 of Proposition 12.37.14 are proved here by hand.
- Theorem 12.37.9, Proposition 12.37.10, Corollary 12.37.11 and the last sentence of Proposition 12.37.14 are proved here, given Theorem 12.25.7 and Theorem 12.16.14, that is, given [Kol07, Theorem 68] and [CJS20, Theorem 0.3] through Lemma 12.16.68, part 5. They do not use [Cut09, Theorem 5.6], and they do not depend on a computer.
- Remarks 12.37.15 and 12.37.16 describe what remains. Problem 12.37.17 is open. Remark 12.37.18 describes computer checks, and no item depends on them.
- The results come from a research note of this project and from a referee report on it. The referee read the hand proofs and checked the computations by computer. While we checked the note, we corrected these points. (1) The note called the local form "the $A_{p - 1}$ equation". Proposition 12.37.2 says instead that $V(h_0)$ is the plane curve $y^2 + z^p$ times a regular surface. (2) Stage M is cited as Lemmas 12.27.3 and 12.27.4 and Proposition 12.27.7, part 1, and not through Section 12.25. (3) Setting D is on $\mathbb{A}^4$ with the orthant, and $h$ is divisible by no coordinate. (4) Theorem 12.25.7 needs a quasi-projective toric variety: Lemma 12.37.5, part 2, proves that $Y_L$ is quasi-projective. (5) The pair in the second structure is written out in Lemma 12.37.6. (6) The lemma on the cones where $\mu'$ is not linear, which involve both translated coordinates, is written out in Lemma 12.37.7, part 3, and the closedness of the centers in Lemma 12.37.8. (7) The note excluded, for several points, the singular zeros whose coordinates agree with another point. The referee replaced this by an exclusion with the coordinates $A_i$, $w_i = 0$, of another point. This wording can exclude a point $p$ with $A(p) = (c_1^{(1)}, c_2^{(2)})$ in every run when the points differ in both coordinates, and Proposition 12.37.10 states the exclusion with the point $\bar A^{(l)}(\zeta)$. (8) In the example after Lemma 12.37.12, $C = t^2 / x$, not $C = t$, and we write $X$ for the character $\chi^m$. (9) In Proposition 12.37.13 the case $p \mid i$, $p \mid j$ is named: it is a hidden $p$-th power, excluded by Theorem 12.30.33, part 2. (10) The face at $w_1 = 0 < w_2$ in Proposition 12.37.14 has singular zeros when $\gcd(i, j - i) > 1$, and Proposition 12.37.10 handles them. (11) The faces with $\varepsilon = 0$ are covered by analogy only (Remark 12.37.15). (12) The global Hasse form of maximal contact is open (Remark 12.37.16). (13) Corollary 12.37.11 settles one instance of Problem 12.30.40, part 3, which lists the critical points of faces of $a'_0$ with several terms.

### Notes and references

Section 12.30 removes the hidden $p$-th powers, and Example 12.30.38 shows a face that stays degenerate. Here we treat this face by the method of Stage β of Section 12.25 and of case (S) of Section 12.27, with two translated coordinates instead of one. The new difficulty is that the bad points lie on a plane of weights, not on a ray, so the closedness of the centers needs the condition (D3) on the other faces. The results are results of this project, not in a journal. A referee of this project checked them.

- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Mathematics 2270, Springer (2020). Used: Theorem 0.3, through Theorem 12.16.14 and Lemma 12.16.68, part 5.
- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009), 59-127, arXiv math/0606530. Not used. Cited only to say that the proofs here avoid Theorem 5.6, which enters Section 12.21 through Theorem 12.21.7.
- [Ful93] W. Fulton, Introduction to toric varieties, Annals of Mathematics Studies 131, Princeton University Press (1993). Used: fans, star subdivisions, orbits and the charts of regular cones, as in Section 12.25.
- [Kol07] J. Kollár, Lectures on Resolution of Singularities, Ann. of Math. Stud. 166 (2007), arXiv:math/0508332. Used: Theorem 68 (order reduction for ideals), through Theorem 12.25.7.
- [Mat] H. Matsumura, Commutative ring theory. Used: Theorem 19.3 (a localization of a regular local ring is regular), in Theorem 12.37.9.

### Appendix: reproducibility

All computations are exact: Gröbner bases over $\mathbb{F}_p$ and exact integer arithmetic in sympy. No floating point is used. No Lean was run. The programs and the logs belong to the research note and its referee report, and they are not in the repository. The folders on the servers are deleted.

**Part 1: the author.** Scripts in sympy 1.14.0 over $\mathbb{F}_p$, $p = 3, 5, 7, 11, 13$: the identity, the chart and the forms of $f$, the single point $q$, the order at the singular points, the faces of $h_1$ on random weights, and the faces of $h^\natural$ in the second structure.

**Part 2: the referee.** Scripts in sympy 1.14.0 over $\mathbb{F}_p$, $p = 3, 5, 7$: the identity, the chart over $\mathbb{Z}$, the forms of $f$, the point $q$, the order, the faces of $h_1$ on random weights, the faces of $h^\natural$ on random weights and on a grid, random two-term faces, the example after Lemma 12.37.12, and the face of $G = X^2 + X^4$.

**Summary.** The table lists each statement, its proof, and the independent check.

| statement | proof | independent check |
|---|---|---|
| Lemma 12.37.1 | by hand | author ($p = 3$ to $13$) and referee ($p = 3, 5, 7$) |
| Propositions 12.37.2 and 12.37.3 | by hand | author and referee (chart, forms of $f$, single point, order 2) |
| Lemmas 12.37.5 to 12.37.8 | by hand | referee read the proofs |
| Theorem 12.37.9 and Proposition 12.37.10 | by hand, given [Kol07, Theorem 68] and [CJS20, Theorem 0.3] | referee read the proofs |
| Corollary 12.37.11 | by hand, given Theorem 12.37.9 | author and referee ((D0) and (D2) on random weights) |
| Lemma 12.37.12 and its example | by hand | referee ($C = t^2 / x$) |
| Proposition 12.37.13 | by hand | referee (random two-term faces) |
| Proposition 12.37.14 | by hand, given Proposition 12.37.10 for the last sentence | referee ($G = X^2 + X^4$) |
| Problem 12.37.17 | open | none |
