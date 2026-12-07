---
title: "General case 1 tie points"
nodes: [SG000000BR, SG000000A7]
sources: [Mat, Jac]
status: drafted
drafted_by: writer
reviewed_by: []
---
## General case 1 tie points

Section 5.5 ended every tie point of case 1 in the family $D_d$ at $p = 5$ with one blowup of the line $\Gamma_a$ (Theorem 5.5.8). Its proof used the triangular form of the tie field of that family, and Remark 5.5.14 noted that this form is lost for a general field. This section studies the blowup of $\Gamma_a$ at an arbitrary case 1 tie point. It is part of item G5.2-11 of the plan (tamnd/singularity-handbook#1426) and answers the question of open case 1 of Section 5.6. The main results are these.

1. The family $D_d$ is $p$-closed exactly for $d = 0$ and for the $d$ with $d_1 \ne 0$ and $d_1, \dots, d_4$ pairwise distinct in the line $d_1\mathbb{F}_p$. Over $\mathbb{F}_p$ there are $1 + (p - 1)^2(p - 2)(p - 3)$ such $d$, which is $97$ for $p = 5$ (Lemma 5.7.1). This proves Remark 5.5.10 for every $p$ and every field $k$.
2. For every case 1 tie point, in every characteristic, one blowup of $\Gamma_a$ leaves at most two points that are not smooth or good: a point (S1) of Jordan type $(4)$ and a point (S2) of Jordan type $(3, 1)$ (Theorem 5.7.3). Explicit conditions on the Taylor coefficients of the original field decide when they occur (Proposition 5.7.7).
3. Both points occur for $p$-closed fields. In an extended family at $p = 5$ all $817$ $p$-closed members end, and all (S1) and (S2) points of this family are flag adapted, with $K = \infty$ or of type $(3, 1)$ with a coordinate logarithmic ideal (Propositions 5.7.10 to 5.7.12, Corollary 5.7.13).
4. In a larger family with off diagonal terms that depend on $z_1$, every (S2) point and every (S1) point of class A ends, for every $p \ge 5$ (Propositions 5.7.15 and 5.7.16). At the (S1) points of class B the singular locus is a smooth curve along which the trace of the linear part does not vanish, so the point has no flag with $K = \infty$ (Proposition 5.7.18). Section 5.9 ends these points.

As in Section 5.5, a claim is proved here, cited, computed, or open. The scripts of research note 47 and of its referee report, note 47a, are not in a repository at the time of writing. An exact identity over a finite field, a computation with the parameters as symbols, and a complete enumeration of a finite set prove what they compute. Other runs are evidence only. We did not run Lean for this section.

### Setting

We keep the Setting of Section 5.3: $k$ is algebraically closed of characteristic $p$, $D$ is $p$-closed, $D_R$ is its saturation, and $\nu$ is a valuation centred at $\mathfrak{m}$ with residue field $k$, of any rank. Then the centre of $\nu$ on every blowup is a closed point, and all residues lie in $k$. All centres in this section are regular and invariant.

We call a singular point *good* for a field $H$ that is a multiple of the saturation $D_{R'}$ if the linear part of $H$ there is not nilpotent. By Lemma 5.3.4, $D_{R'}$ is then smooth or multiplicative. If $H$ has a unit coefficient at a point, then so has $D_{R'}$, and the point is smooth.

Let $D_R$ be flag adapted of type $(4)$ with the chain $z_1, \dots, z_4$, $D_R(z_i) = \sum_{k \ge i}a_{ik}z_k$, and let $\psi_i$, $K$ and $c_i$ be as in Theorem 5.3.16. Case 1 of that theorem is $K \equiv -1 \bmod p$ and $c = (c_1, 0, 0, 0)$ with $c_1 \ne 0$. Put $t = -c_1 \ne 0$ and $N = K + 1$, so $N \equiv 0 \bmod p$. In the parameters $(x, a, b, c) = (x, y_2, y_3, y_4)$ of Section 5.5 we have $z_1 = x$, $z_2 = x^N(t + a)$, $z_3 = x^{2N - 1}(t + a)b$ and $z_4 = x^{3N - 2}(t + a)bc$ at the tie point. The letter $c$ is both the fourth parameter and the vector of the $c_i$; the context decides. By Remark 5.5.14, renamed with $\rho_1 = \psi_1$ and $\rho_w = \psi'_w$ there, the transform at the tie point is $xH$ with
$$H(x) = x(a + x\rho_1), \quad H(a) = (t + a)(b + x\rho_2), \quad H(b) = b(a - b + c + x\rho_3), \quad H(c) = c(a - c + x\rho_4),$$
with power series $\rho_v$ in $(x, a, b, c)$. By Proposition 5.5.1, part 3, $H$ is a multiple of the saturation and $H^p = gH$. The tie point is nilpotent of type $(2, 1, 1)$ (Corollary 5.5.5). The line $\Gamma_a = V(x, b, c)$ lies in the singular locus of $H$, and $H$ maps the ideal $(x, b, c)$ into itself, so $\Gamma_a$ is invariant. We put $\delta_v = \rho_v(0)$.

### The $p$-closed members of the family $D_d$

We first close the question of Remark 5.5.10. For any prime $p$, any field $k$ of characteristic $p$ and $d \in k^4$, let $D_d$ be the field on $k[z_1, \dots, z_4]$ with
$$D_d(z_1) = z_2 + z_1^p + d_1z_1^{p+1}, \qquad D_d(z_i) = z_{i+1} + d_iz_1^pz_i \quad (i = 2, 3, 4,\ z_5 = 0).$$
For $p = 5$ this is the family of Section 5.5. The field is flag adapted of type $(4)$ with $K = p - 1$ and $c = (1, 0, 0, 0)$, so it is in case 1.

**Lemma 5.7.1 (the $p$-closed members of $D_d$).** The field $D_d$ is $p$-closed if and only if one of these holds:

1. $d = 0$ and $p \ge 5$;
2. $d_1 \ne 0$, $d_i/d_1 \in \mathbb{F}_p$ for $i = 2, 3, 4$, and $d_1, d_2, d_3, d_4$ are pairwise distinct.

Condition 2 needs $p \ge 5$. Over $\mathbb{F}_p$ the number of $p$-closed $d$ is $1 + (p - 1)^2(p - 2)(p - 3)$, which is $97$ for $p = 5$. For $p = 2, 3$ no $D_d$ is $p$-closed.

Node: SG000000BR · Lean: none

Status: proved here, for every prime $p$ and every field $k$ of characteristic $p$. Computed checks for $p = 5$ in Remark 5.7.2.

*Proof.* Put $x = z_1$ and $z_i = x^{(i-1)p}v_i$ for $i = 2, 3, 4$. This is a birational change of coordinates, and $D_d(x^{(i-1)p}) = 0$. Then $D_d(x) = x^p(1 + d_1x + v_2)$, and for $i \ge 2$, $D_d(v_i) = D_d(z_i)/x^{(i-1)p} = x^p(d_iv_i + v_{i+1})$ with $v_5 = 0$. So $D_d = x^pY$ with the affine linear field
$$Y(x) = 1 + d_1x + v_2, \qquad Y(v_i) = d_iv_i + v_{i+1} \quad (i = 2, 3, 4).$$
In the column $u = (x, v_2, v_3, v_4)^T$ this reads $Y(u) = Mu + \mathbf{e}_1$, where $M$ is upper bidiagonal with the diagonal $(d_1, d_2, d_3, d_4)$ and all superdiagonal entries $1$, and $\mathbf{e}_1 = (1, 0, 0, 0)^T$. By induction, $Y^m(u) = M^mu + M^{m-1}\mathbf{e}_1$ for $m \ge 1$.

Since $Y(x^p) = 0$, Lemma 5.2.3 gives $D_d^p = x^{p^2}Y^p$. So $D_d^p$ is a multiple of $D_d$ if and only if $Y^p$ is a multiple of $Y$. The coefficients $Y(x) = 1 + d_1x + v_2$ and $Y(v_2) = d_2v_2 + v_3$ have no common factor. So if $Y^p = gY$ with $g$ rational, then $g$ is a polynomial, and comparing degrees in $Y^p(x) = gY(x)$, where both $Y^p(x)$ and $Y(x)$ have degree at most $1$ and $Y(x)$ has degree $1$, gives $g \in k$. So $D_d$ is $p$-closed if and only if, for some $g \in k$,
$$M^p = gM \qquad \text{and} \qquad M^{p-1}\mathbf{e}_1 = g\mathbf{e}_1.$$
The first column of $M$ is $d_1\mathbf{e}_1$, so $M^{p-1}\mathbf{e}_1 = d_1^{p-1}\mathbf{e}_1$ and $g = d_1^{p-1}$.

If $d_1 = 0$, then $g = 0$ and $M^p = 0$. So $M$ is nilpotent, and its eigenvalues $d_i$ vanish: $d = 0$. Conversely, for $d = 0$, $M = J_4$, and $J_4^p = 0$ if and only if $p \ge 4$.

If $d_1 \ne 0$, then the minimal polynomial of $M$ divides $X^p - d_1^{p-1}X = \prod_{\mu \in \mathbb{F}_p}(X - \mu d_1)$, which has distinct roots. So $M$ is diagonalizable over $\bar k$ with eigenvalues in $d_1\mathbb{F}_p$. The vector $\mathbf{e}_4$ is cyclic for $M$, because the superdiagonal entries are $1$. So $M$ is nonderogatory, and a nonderogatory matrix is diagonalizable if and only if its eigenvalues are distinct. Its eigenvalues are $d_1, \dots, d_4$. So the $d_i$ lie in $d_1\mathbb{F}_p$ and are pairwise distinct. Conversely, let $d_i = \mu_id_1$ with pairwise distinct $\mu_i \in \mathbb{F}_p$ and $\mu_1 = 1$. Then $M$ is diagonalizable, and each eigenvalue $\lambda = \mu_id_1$ satisfies $\lambda^p = \mu_id_1^p = d_1^{p-1}\lambda$. So $M^p = d_1^{p-1}M$, and $M^{p-1}\mathbf{e}_1 = d_1^{p-1}\mathbf{e}_1$ holds as shown above. Four distinct elements of $\mathbb{F}_p$ exist only for $p \ge 5$.

Count over $\mathbb{F}_p$: $d_1 \in \mathbb{F}_p^\times$ gives $p - 1$ choices, and $(d_2, d_3, d_4)$ distinct from each other and from $d_1$ gives $(p - 1)(p - 2)(p - 3)$ choices. Add $d = 0$. $\square$

**Remark 5.7.2 (scaling and checks).**

1. For $\sigma \in k^\times$ the substitution $z_1 = \sigma z_1'$, $z_i = \sigma^{1 + (i-1)(p-1)}z_i'$ takes $D_d$ to $\sigma^{p-1}D_{\sigma d}$. So the set of $p$-closed $d$ is stable under scaling, which explains the factor $p - 1$ in the count. The same substitution scales all the parameters of the families below.
2. A direct check of necessity: for $d_1 \ne 0$ the point $x = -1/d_1$, $v = 0$ is a zero of $Y$ with linear part $M$, so $M$ must be semisimple with eigenvalues in a line $\mathbb{F}_p\lambda$ by Lemma 5.2.7, part 4.
3. The scans `e5.py` (note 46) and `r1_pclosed.py` (note 46a) find the $97$ vectors at $p = 5$, and the scan `ysc.py` (note 47) finds the same $97$ as the members with $b = 0$ of the family of Example 5.7.9, by an independent test through $Y$.

Status: proved here (parts 1 and 2). Part 3 is computed and agrees with Lemma 5.7.1.

### One blowup of $\Gamma_a$

The theorem below holds for any $\rho_v$. The idea of the proof is simple: the blowup of $\Gamma_a$ has division exponent $1$, the new field in the chart $x$ has the same shape as the field $H_\delta$ of Proposition 5.5.7 on the exceptional divisor, and the terms of $\rho_v$ of positive order only change the linear parts through their linear terms in $x$ and $a$.

**Theorem 5.7.3 (one blowup of $\Gamma_a$).** Let $H$ be as in the Setting, with arbitrary power series $\rho_v$ and $t \ne 0$, over a field of any characteristic. Blow up $\Gamma_a$ and consider the points over the tie point.

1. Charts $b$ and $c$. Every such point outside the chart $x$ is smooth, except the origin of the chart $c$, where the linear part is triangular with the diagonal $(1, 2, 0, -1)$. So that point is good.
2. Chart $x$, with $b = xB$ and $c = xC$. Here $H = xH'$ with
$$H'(x) = a + x\rho_1, \quad H'(a) = (t + a)(B + \rho_2), \quad H'(B) = B(C - B + \rho_3 - \rho_1), \quad H'(C) = C(\rho_4 - \rho_1 - C),$$
where the $\rho_v$ are evaluated at $(x, a, xB, xC)$. The points over the tie point are $P = (0, 0, B_0, C_0)$. The field $H'$ is singular at $P$ if and only if
$$B_0 = -\delta_2, \qquad B_0(C_0 - B_0 + \delta_3 - \delta_1) = 0, \qquad C_0(\delta_4 - \delta_1 - C_0) = 0,$$
and it is smooth at the other points.
3. Let $\ell_v = \ell_{v,x}\bar x + \ell_{v,a}\bar a$ be the linear part at $0$ of $\rho_v(x, a, B_0x, C_0x)$. At a singular point $P$, with $\beta = B - B_0$ and $\gamma = C - C_0$, the linear part $L$ of $H'$ is
$$\bar x \mapsto \delta_1\bar x + \bar a, \quad \bar a \mapsto t(\bar\beta + \ell_2), \quad \bar\beta \mapsto \mu_\beta\bar\beta + B_0\bar\gamma + B_0(\ell_3 - \ell_1), \quad \bar\gamma \mapsto \mu_\gamma\bar\gamma + C_0(\ell_4 - \ell_1),$$
with $\mu_\beta = C_0 - 2B_0 + \delta_3 - \delta_1$ and $\mu_\gamma = \delta_4 - \delta_1 - 2C_0$.
4. Consequently:
    - (S1) If $\delta_2 \ne 0$, there is at most one singular point, $P_1 = (0, 0, -\delta_2, \delta_1 - \delta_2 - \delta_3)$. It is singular if and only if $C_0 = \delta_1 - \delta_2 - \delta_3$ is $0$ or equals $\delta_4 - \delta_1$. If $L$ is nilpotent at $P_1$, it is of type $(4)$.
    - (S2) If $\delta_2 = 0$, the singular points are $(0, 0, 0, 0)$ and $(0, 0, 0, \delta_4 - \delta_1)$. The second one, if it differs from the first, is good. The origin is nilpotent if and only if $\delta_3 = \delta_4 = \delta_1$, $\delta_1 + t\ell_{2,a} = 0$ and $t\ell_{2,x} = -\delta_1^2$, and then $L$ is of type $(3, 1)$. Here $\ell_2$ is the linear part of $\rho_2(x, a, 0, 0)$.

Every other point over the tie point is smooth or good.

Node: SG000000BR · Lean: none

Status: proved here, in every characteristic, for every residue in $k$. Computed checks in Remark 5.7.8.

*Proof.* The fibre over the tie point is the projective plane with the coordinates $[x : b : c]$, and $a = 0$ on it.

1. Chart $b$: $x = bX$, $c = bC$. Then $H(a) = (t + a)b(1 + X\rho_2)$ and $H(b) = b(a - b + bC + bX\rho_3)$, and the formulas of Lemma 5.2.14 show that every coefficient is divisible by $b$. So $H = bH'$ with $H'(a) = (t + a)(1 + X\rho_2)$. The points over the tie point outside the chart $x$ have $X = 0$ and $a = 0$, and there $H'(a) = t$ is a unit. So they are smooth. Chart $c$: $x = cX$, $b = cB$. Then
$$H(X) = \frac{H(x) - XH(c)}{c} = cX(1 + X(\rho_1 - \rho_4)), \qquad H(B) = \frac{H(b) - BH(c)}{c} = cB(2 - B + X(\rho_3 - \rho_4)),$$
$H(a) = c(t + a)(B + X\rho_2)$ and $H(c) = c(a - c + cX\rho_4)$. So $H = cH'$ with $H'(X) = X(1 + X(\rho_1 - \rho_4))$, $H'(B) = B(2 - B + X(\rho_3 - \rho_4))$, $H'(a) = (t + a)(B + X\rho_2)$ and $H'(c) = a - c + cX\rho_4$. The only point over the tie point that is not in the other charts is the origin. There the linear part is $\bar X \mapsto \bar X$, $\bar B \mapsto 2\bar B$, $\bar a \mapsto t(\bar B + \delta_2\bar X)$ and $\bar c \mapsto \bar a - \bar c$. It is triangular in the order $(X, B, a, c)$ with the diagonal $(1, 2, 0, -1)$. It is not nilpotent because of the entry $1$, so the point is good. This holds in every characteristic.

2. Substitute $b = xB$, $c = xC$. Then $H(B) = (H(b) - BH(x))/x = xB(C - B + \rho_3 - \rho_1)$, $H(C) = (H(c) - CH(x))/x = xC(\rho_4 - \rho_1 - C)$, $H(x) = x(a + x\rho_1)$ and $H(a) = x(t + a)(B + \rho_2)$. So the division exponent is $1$ and $H'$ is as stated. On the fibre $x = a = 0$ the arguments $(x, a, xB, xC)$ vanish, so $\rho_v = \delta_v$ there. $H'(x)$ vanishes on the fibre. $H'(a) = t(B_0 + \delta_2)$ vanishes if and only if $B_0 = -\delta_2$, and otherwise it is a unit. The other two conditions say $H'(B) = H'(C) = 0$ at $P$; if one of them fails, that coefficient is a unit.

3. Differentiate at $P$. The linear part of $H'(x) = a + x\rho_1$ is $\bar a + \delta_1\bar x$. In $H'(a) = (t + a)(B + \rho_2)$ the second factor vanishes at $P$, so the linear part is $t(\bar\beta + \ell_2)$. The terms of $\rho_v(x, a, xB, xC)$ that contain $\beta$ or $\gamma$ also contain $x$, so they have order at least $2$ at $P$. Write $H'(B) = B\Phi$ with $\Phi = C - B + \rho_3 - \rho_1$. Its linear part is $\Phi(P)\bar\beta + B_0(\bar\gamma - \bar\beta + \ell_3 - \ell_1)$, and $\Phi(P) = C_0 - B_0 + \delta_3 - \delta_1$, which gives $\mu_\beta$. Write $H'(C) = C\Psi$ with $\Psi = \rho_4 - \rho_1 - C$. Its linear part is $\Psi(P)\bar\gamma + C_0(\ell_4 - \ell_1 - \bar\gamma)$, which gives $\mu_\gamma$.

4. (S1). If $\delta_2 \ne 0$, then $B_0 = -\delta_2 \ne 0$. The second condition forces $C_0 = B_0 - \delta_3 + \delta_1 = \delta_1 - \delta_2 - \delta_3$, and the third says $C_0 = 0$ or $C_0 = \delta_4 - \delta_1$. In the basis $(\bar x, \bar a, \bar\beta, \bar\gamma)$ the image of each vector involves only earlier vectors and the next one, and the coefficients of the next one are $1$, $t$ and $B_0$, all nonzero. So $\bar x, L\bar x, L^2\bar x, L^3\bar x$ is a basis, $\bar x$ is a cyclic vector, and $L$ is nonderogatory. A nilpotent nonderogatory $4 \times 4$ matrix is one Jordan block.

(S2). If $\delta_2 = 0$, then $B_0 = 0$ and $C_0 \in \{0, \delta_4 - \delta_1\}$, and $L(\bar\beta) = \mu_\beta\bar\beta$. The subspaces $\langle\bar\beta\rangle \subset \langle\bar x, \bar a, \bar\beta\rangle$ are $L$-stable, and $L$ acts on the quotient of the whole space by $\langle\bar x, \bar a, \bar\beta\rangle$ by $\mu_\gamma$. If $C_0 = \delta_4 - \delta_1 \ne 0$, then $\mu_\gamma = -C_0 \ne 0$, so $L$ is not nilpotent. If $C_0 = 0$, then $L$ is nilpotent if and only if $\mu_\beta = \delta_3 - \delta_1 = 0$, $\mu_\gamma = \delta_4 - \delta_1 = 0$, and the map induced on $\langle\bar x, \bar a, \bar\beta\rangle/\langle\bar\beta\rangle$ is nilpotent. That map has the matrix
$$\begin{pmatrix} \delta_1 & 1 \\ t\ell_{2,x} & t\ell_{2,a} \end{pmatrix}$$
(rows are images), so it is nilpotent if and only if the trace $\delta_1 + t\ell_{2,a}$ and the determinant $\delta_1t\ell_{2,a} - t\ell_{2,x}$ vanish. With the trace condition, the determinant condition is $t\ell_{2,x} = -\delta_1^2$. Then $L(\bar\beta) = L(\bar\gamma) = 0$, and the image of $L$ is spanned by $\delta_1\bar x + \bar a$ and $t(\bar\beta + \ell_2)$. So $L$ has rank $2$, and $L^2(\bar x) = \delta_1L(\bar x) + t\bar\beta + t\ell_2$ has the $\bar\beta$ coefficient $t \ne 0$. A nilpotent $4 \times 4$ matrix of rank $2$ with $L^2 \ne 0$ has type $(3, 1)$. $\square$

**Corollary 5.7.4 (when one blowup of $\Gamma_a$ suffices).** In the Setting, the blowup of $\Gamma_a$ makes every point over the tie point smooth or good, so the saturated transform ends there along every $\nu$, in each of these cases:

1. $\delta_2 \ne 0$ and $\delta_1 - \delta_2 - \delta_3 \notin \{0, \delta_4 - \delta_1\}$ (then there is no singular point at all);
2. $\delta_2 = 0$ and $(\delta_3, \delta_4) \ne (\delta_1, \delta_1)$;
3. the $\rho_v$ are constants and $\delta \ne 0$.

Node: SG000000BR · Lean: none

Status: proved here. Part 3 is Theorem 5.5.8 again, with a second proof.

*Proof.* Parts 1 and 2 are Theorem 5.7.3, part 4. For part 3, $\ell_v = 0$. At $P_1$ the second singularity condition gives $\mu_\beta = -B_0$, so the matrix of part 3 of the theorem is triangular with the diagonal $(\delta_1, 0, -B_0, \mu_\gamma)$, and $-B_0 = \delta_2 \ne 0$. At the origin in case (S2) nilpotency needs $\delta_1 = 0$ (the trace), $\delta_2 = 0$ and $\delta_3 = \delta_4 = \delta_1$, so $\delta = 0$. $\square$

So for an arbitrary case 1 tie point, one blowup of $\Gamma_a$ fails only where (S1) exists and is nilpotent, or where (S2) is nilpotent. The point (S1) exists only under the open condition $\delta_2 \ne 0$ and the closed condition $C_0 \in \{0, \delta_4 - \delta_1\}$; then nilpotency is four polynomial conditions on $\delta$ and the $\ell_v$, the vanishing of the coefficients of the characteristic polynomial. The point (S2) is nilpotent exactly under five conditions: $\delta_2 = 0$, $\delta_3 = \delta_1$, $\delta_4 = \delta_1$, and the trace and determinant conditions. Proposition 5.7.7 writes them in terms of $D_R$.

### The weighted factorization and the dictionary

To decide when (S1) and (S2) occur for a given $D_R$, we need $\delta$ and $\ell_2$ in terms of the Taylor coefficients of the $a_{ik}$. The proof of Lemma 5.7.1 suggests the tool: since $N \equiv 0 \bmod p$, the powers $x^{(i-1)N}$ are constants for $D$, and a weighted change of coordinates divides $D$ by $x^N$.

**Lemma 5.7.5 (the weighted factorization).** Let $D_R$ be flag adapted of type $(4)$ in case 1 with $N = K + 1$. Put $x = z_1$ and $v_i = z_i/x^{(i-1)N}$ for $i = 2, 3, 4$, and let $W$ be the chart with the coordinates $(x, v_2, v_3, v_4)$, with the ring $k[v_2, v_3, v_4][[x]]$ in the formal case. Then $D_R = x^NY$ with $Y$ regular on $W$, and
$$Y(x)|_{x=0} = c_1 + v_2, \qquad Y(v_i)|_{x=0} = (d_i + \beta_iv_2)v_i + v_{i+1} \quad (v_5 = 0),$$
where $d_i = [z_1^N]a_{ii}$ and $\beta_i = [z_2]a_{ii}$. The terms linear in $x$ are $xR_1$ in $Y(x)$ with $R_1 = d_1 + (\beta_1 + \gamma_1)v_2$, and $xR_i$ in $Y(v_i)$ with $R_i = (d'_i + \beta'_iv_2)v_i + \gamma_iv_{i+1}$, where $d'_i = [z_1^{N+1}]a_{ii}$, $\beta'_i = [z_1z_2]a_{ii}$ and $\gamma_i = [z_1]a_{i,i+1}$.

Node: SG000000BR · Lean: none

Status: proved here.

*Proof.* Since $N \equiv 0 \bmod p$, $D(x^{(i-1)N}) = 0$, so $D(v_i) = D(z_i)/x^{(i-1)N} = \sum_{k \ge i}a_{ik}x^{(k-i)N}v_k$. After the substitution, every term of $a_{ik}$ that contains $z_2$, $z_3$ or $z_4$ lies in $(x^N)$. In case 1, $\psi_1$ has order $K$ and $\psi_i$ has order at least $N$ for $i \ge 2$, because $c_2 = c_3 = c_4 = 0$. So $a_{11}x \in (x^N)$ and $a_{ii} \in (x^N)$ for $i \ge 2$, and $Y = D/x^N$ is regular:
$$Y(x) = \frac{a_{11}}{x^K} + a_{12}v_2 + a_{13}x^Nv_3 + a_{14}x^{2N}v_4, \qquad Y(v_i) = \frac{a_{ii}}{x^N}v_i + a_{i,i+1}v_{i+1} + x^N(\cdots).$$
Read off the coefficients of $1$ and $x$: $a_{11}/x^K = c_1 + x([z_1^N]a_{11} + \beta_1v_2) + O(x^2)$; $a_{12} = 1 + \gamma_1x + O(x^2)$, because its terms in $z_2$ are $O(x^N)$; $a_{ii}/x^N = d_i + \beta_iv_2 + x(d'_i + \beta'_iv_2) + O(x^2)$; and $a_{i,i+1} = 1 + \gamma_ix + O(x^2)$. $\square$

The chart $x$ of the blowup of $\Gamma_a$ maps to $W$ by
$$(x, a, B, C) \mapsto (x,\ t + a,\ (t + a)B,\ (t + a)BC),$$
because $v_2 = t + a$, $v_3 = (t + a)b/x = (t + a)B$ and $v_4 = (t + a)bc/x^2 = (t + a)BC$. Near the fibre over the tie point $t + a$ is a unit. So this chart is an open part of the chart $v_3$ of the blowup $W'$ of $W$ along $V(v_3, v_4)$, with the coordinates $(x, v_2, v_3, C = v_4/v_3)$ and $B = v_3/v_2$.

**Lemma 5.7.6 (the chart and the unit).** The surface $V(v_3, v_4)$ is invariant for $Y$, so $Y$ has a regular transform $\hat Y$ on $W'$. Near the fibre over the tie point, $H' = u\hat Y$ with a unit $u$ that is $1$ on the fibre. Also $\delta_2 = e_2$, where $e_i = d_i + t\beta_i$.

Node: SG000000BR · Lean: none

Status: proved here. Computed check: `wcheck.py` (note 47) finds, for $6$ random flag adapted case 1 fields at $p = 5$, $K = 4$, that the chart $x$ field of the blowup of $\Gamma_a$ is proportional to $\hat Y$, with division exponent $1$ and $H'(x) = Y(x)$ exactly.

*Proof.* By Lemma 5.7.5, $Y(v_3) \in (v_3, v_4)$ and $Y(v_4) \in (v_4)$, so $V(v_3, v_4)$ is invariant, and by Lemma 5.2.14 with division exponent $0$ the transform $\hat Y$ is regular. Both $H'$ and $\hat Y$ are multiples of the transform of $D_R$, so $H' = u\hat Y$ with $u$ rational. The field $\hat Y$ is saturated near the fibre: $\hat Y(x) = Y(x) = a + x(\cdots)$ is a regular parameter, and on the fibre $x = a = 0$ we have $\hat Y(a) = Y(v_2) = t(e_2 + B)$ by Lemma 5.7.5, which does not vanish on the fibre, so $\hat Y(a) \notin (a + x(\cdots))$. Since $H'$ is regular, $u$ is regular near the fibre. On the fibre, which is the plane with the coordinates $(B, C)$, we have $H'(a) = t(B + \delta_2)$ and $\hat Y(a) = t(B + e_2)$, so $u|_{\text{fibre}} \in k[B, C]$ satisfies $u|_{\text{fibre}}(B + e_2) = B + \delta_2$. By degree, $u|_{\text{fibre}} = 1$ and $\delta_2 = e_2$. So $u$ has no zero on the fibre and is a unit near it. For power series the same argument works in the completed local rings along the fibre. $\square$

**Proposition 5.7.7 (the dictionary).** With $e_i = d_i + t\beta_i$ for $i = 2, 3, 4$,
$$\delta_1 = d_1 + t(\beta_1 + \gamma_1), \quad \delta_2 = e_2, \quad \delta_3 - \delta_1 = e_3 - e_2, \quad \delta_4 - \delta_1 = e_4 - e_3,$$
and at the origin of the chart $x$, $\ell_{2,a} = \beta_2$ and $\ell_{2,x} = d'_2 + t\beta'_2$. So:

1. (S1) is the point $(B, C) = (-e_2, -e_3)$, and it needs $e_2 \ne 0$ and $e_3e_4 = 0$;
2. (S2) is nilpotent if and only if $e_2 = e_3 = e_4 = 0$, $d_1 + t(\beta_1 + \gamma_1 + \beta_2) = 0$ and $t(d'_2 + t\beta'_2) = -(d_1 + t(\beta_1 + \gamma_1))^2$.

Node: SG000000BR · Lean: none

Status: proved here. Computed check: `gcheck.py` (note 47) tests $900$ random fields of the form of `wcheck.py`, in six blocks of $150$ (fully random, $e_2 = e_3 = e_4 = 0$ forced, an (S1) point forced, and the (S2) conditions forced in two blocks). For each field it compares the singular points over the tie point in the chart $x$, the nilpotency of the origin and the Jordan types with Theorem 5.7.3 and this proposition. It finds no mismatch. Nilpotent points occur in $5$ fields of the second block and in all $300$ fields of the last two blocks, always at the origin and of type $(3, 1)$.

*Proof.* By Lemma 5.7.6, $H' = u\hat Y$ with $u = 1$ on the fibre, so the values of $H'$ and $\hat Y$ on the fibre agree, and so do their linear parts at points of the fibre where they vanish. On the fibre, $x = 0$, $v_2 = t$, $v_3 = tB$ and $v_4 = tBC$, and Lemma 5.7.5 gives $\hat Y(a) = Y(v_2) = t(e_2 + B)$,
$$\hat Y(B) = \frac{Y(v_3) - BY(v_2)}{v_2} = B(e_3 + C) - B(e_2 + B) = B(C - B + e_3 - e_2), \qquad \hat Y(C) = \frac{Y(v_4) - CY(v_3)}{v_3} = C(e_4 - e_3 - C).$$
Comparing with Theorem 5.7.3, part 2, gives $\delta_2$, $\delta_3 - \delta_1$ and $\delta_4 - \delta_1$. For $\delta_1$: $\hat Y(x) = Y(x) = c_1 + v_2 + xR_1 + O(x^2) = a + xR_1 + O(x^2)$, whose linear part at a point of the fibre is $\bar a + R_1(t)\bar x$ with $R_1(t) = d_1 + t(\beta_1 + \gamma_1)$; in Theorem 5.7.3 it is $\bar a + \delta_1\bar x$. For $\ell_2$ at the origin, where $e_2 = 0$:
$$\hat Y(a) = Y(v_2) = \Big(e_2 + \beta_2a + x(d'_2 + t\beta'_2) + \cdots\Big)(t + a) + (1 + \gamma_2x + \cdots)(t + a)B,$$
whose linear part is $t(\bar B + \beta_2\bar a + (d'_2 + t\beta'_2)\bar x)$; in Theorem 5.7.3 it is $t(\bar\beta + \ell_2)$. Parts 1 and 2 follow from Theorem 5.7.3, part 4. $\square$

**Remark 5.7.8 (how the scripts test Theorem 5.7.3).** Theorem 5.7.3 and Proposition 5.7.7 are formal statements: they do not use $p$-closedness. So the scripts `wcheck.py` and `gcheck.py` test them on random fields that need not be $p$-closed. The random (S1) points of `gcheck.py` are never nilpotent, so there the claim on type $(4)$ is checked only in the form "if nilpotent, then type $(4)$". Nilpotent (S1) points of $p$-closed fields appear in the families below.

Status: computed.

### The extended family at $p = 5$

Do the points (S1) and (S2) occur for $p$-closed fields? The family $D_d$ of Section 5.5 is too small: by Corollary 5.7.4, part 3, its $p$-closed members never have them, except the origin for $d = 0$. We add the term $b_iz_2$ to the diagonal coefficients.

**Example 5.7.9 (the extended family).** Let $p = 5$ and
$$D(z_i) = z_{i+1} + (c_iz_1^4 + d_iz_1^5 + b_iz_2)z_i, \qquad c = (1, 0, 0, 0), \quad (d, b) \in \mathbb{F}_5^8.$$
By Lemma 5.7.5, which is exact here, $D = x^5Y$ with
$$Y(x) = 1 + d_1x + v_2 + b_1xv_2, \qquad Y(v_i) = (d_i + b_iv_2)v_i + v_{i+1} \quad (v_5 = 0),$$
and $D$ is $p$-closed if and only if $Y$ is, as in the proof of Lemma 5.7.1. Here $t = -1$, $\gamma = d' = \beta' = 0$ and $\beta_i = b_i$, so $e_i = d_i - b_i$ and $\delta_1 = d_1 - b_1$. The scan `ysc.py` (note 47; server3, $8$ processes, $191$ s) tests the exact identity $Y^5 \wedge Y = 0$ for all $(d, b)$, first on the invariant flags $V(v_3, v_4)$ and $V(v_4)$ and then on $W$. It finds $817$ $p$-closed members: the $97$ with $b = 0$ of Lemma 5.7.1 and $720$ with $b \ne 0$. The script `e6.py` (note 47, $73$ s) runs for all $817$ members the chain sequence, the $4$ point blowups with all residues in $\mathbb{F}_5$ (only the tie point is bad, of type $(2, 1, 1)$), and the blowup of $\Gamma_a$ at the tie point with all points of the three charts over $\mathbb{F}_5$. It finds:

1. $784$ members with no bad point, so $\Gamma_a$ ends the tie point;
2. $17$ members with one bad point, the origin of the chart $x$, of type $(3, 1)$: these are $(d \mid b) = (\lambda, 0, \mu, 2\mu \mid \lambda, 0, \mu, 2\mu)$ with $\lambda, \mu \in \mathbb{F}_5^\times$, and $d = b = 0$; they are (S2) points;
3. $16$ members with one bad point $(B, C) = (B_0, 0)$ in the chart $x$, $B_0 \ne 0$, of type $(4)$: these are $(d \mid b) = (\lambda, 2\beta, 0, 4\beta \mid \lambda, \beta, 0, 4\beta)$ with $\lambda, \beta \in \mathbb{F}_5^\times$, for example $(1, 1, 0, 2 \mid 1, 3, 0, 2)$ with $B_0 = 2$; they are (S1) points with $e_2 = \beta$, $e_3 = e_4 = 0$ and $B_0 = -\beta$.

All data agree with Theorem 5.7.3 and Proposition 5.7.7. By these results the singular points over the tie point have coordinates in $\mathbb{F}_5$ for these members, so the scan over $\mathbb{F}_5$ sees all of them.

Status: computed, by complete enumerations of finite sets with exact arithmetic. So the lists are proved.

The two kinds of exceptional points end, and in a uniform way: each one is flag adapted, and the tools of Section 5.3 apply.

**Proposition 5.7.10 (the (S1) points are off the divisor).** Let $D$ be a $p$-closed field of the shape of Example 5.7.9 with $p \ge 5$ in place of $5$ (so $z_1^{p-1}$ and $z_1^p$ in place of $z_1^4$ and $z_1^5$), over $k$. Let $P_1$ be an (S1) point at which the linear part is nilpotent. Then $P_1$ lies off the exceptional divisor of $W' \to W$, $\delta_1 = 0$, and near $P_1$
$$Y = (1 + b_1x)w\,\partial_x + Y', \qquad w = v_2 + 1,$$
where $Y'$ is a field in $(v_2, v_3, v_4)$ alone that vanishes at $P_1$.

Node: SG000000BR · Lean: none

Status: proved here.

*Proof.* At $P_1$, $B_0 = -e_2 \ne 0$, so $v_3 = tB_0 \ne 0$ and $W' \to W$ is a local isomorphism at $P_1$. So the germ of $H'$ at $P_1$ is a unit times the germ of $Y$ at the point $v^* = (0, t, tB_0, tB_0C_0)$ of $W$. In this family $Y(v_i)$ does not depend on $x$, and $Y(x) = (1 + v_2) + x(d_1 + b_1v_2) = w + x(\delta_1 + b_1w)$. So the subspace $\langle\bar w, \bar v_3, \bar v_4\rangle$ of the cotangent space is stable under the linear part, and the linear part acts on the quotient by $\delta_1$. Nilpotency gives $\delta_1 = 0$, and then $Y(x) = (1 + b_1x)w$. $\square$

**Proposition 5.7.11 (the (S1) points have $K = \infty$).** Let $p = 5$ and $(d \mid b) = (\lambda, 2\beta, 0, 4\beta \mid \lambda, \beta, 0, 4\beta)$ with $\lambda, \beta \in k^\times$. This contains the $16$ (S1) members of Example 5.7.9. In the coordinates $X = x$, $w = v_2 + 1$, $U = v_3 - \beta$ and $v_4$ at $v^* = (0, -1, \beta, 0)$,
$$Y = (1 + \lambda X)w\,\partial_X + (U + \beta w^2)\,\partial_w + v_4\,\partial_U - \beta wv_4\,\partial_{v_4}.$$
This field is flag adapted of type $(4)$ for the chain $X, w, U, v_4$, with $a_{11} = 0$, $a_{22} = \beta w$, $a_{33} = 0$ and $a_{44} = -\beta w$. So all $\psi_i$ vanish and $K = \infty$. These points end after at most $4$ more blowups of regular invariant centres, and the members end after at most $12$.

Node: SG000000BR · Lean: none

Status: proved here, with Theorem 5.3.16, part 1.

*Proof.* Here $e_2 = 2\beta - \beta = \beta$, $e_3 = e_4 = 0$, $\delta_1 = 0$, $v_3^* = tB_0 = e_2 = \beta$ and $v_4^* = tB_0C_0 = 0$. With $v_2 = w - 1$:
$$Y(v_2) = (2\beta + \beta(w - 1))(w - 1) + v_3 = \beta(w + 1)(w - 1) + U + \beta = \beta w^2 + U,$$
$Y(v_3) = v_4$, $Y(v_4) = (4\beta + 4\beta v_2)v_4 = 4\beta wv_4 = -\beta wv_4$, and $Y(x) = (1 + \lambda x)w$ by Proposition 5.7.10. The tail ideals $(v_4)$, $(U, v_4)$ and $(w, U, v_4)$ are invariant, $a_{12} = 1 + \lambda X$, $a_{23} = a_{34} = 1$, and all $a_{i,i+1}(0) = 1$. On $\Gamma = V(w, U, v_4)$ all $a_{ii}$ vanish, so $K = \infty$. The field $Y$ is saturated (its linear part has rank $3$, and a field $hD''$ with $h \in \mathfrak{m}$ has a linear part of rank at most $1$) and $p$-closed. By Lemma 5.7.6, $H'$ is a unit times $Y$, with the value $u(P_1) \ne 0$; we rescale $w$, $U$ and $v_4$ by powers of $u(P_1)$ so that $a_{i,i+1}(0) = 1$ for $H'$ (Lemma 5.9.1). By Theorem 5.3.16, part 1, the chain sequence ($3$ centres) and one blowup of $V(u_2, u_3, u_4)$ end every branch. Before $P_1$ there are $3$ chain centres, $4$ point blowups and $\Gamma_a$, so $8 + 4 = 12$ in all. $\square$

Example: for $(d \mid b) = (1, 1, 0, 2 \mid 1, 3, 0, 2)$ we have $\lambda = 1$ and $\beta = 3$, and $Y = (1 + X)w\,\partial_X + (U + 3w^2)\,\partial_w + v_4\,\partial_U + 2wv_4\,\partial_{v_4}$.

**Proposition 5.7.12 (the (S2) points have a coordinate logarithmic ideal).** Let $p \ge 5$ and $(d \mid b) = (\lambda, 0, \mu, 2\mu \mid \lambda, 0, \mu, 2\mu)$ with $\lambda, \mu \in k$, with $z_1^{p-1}$ and $z_1^p$ in the family. This contains the $17$ (S2) members of Example 5.7.9. At the origin of the chart $x$ of the blowup of $\Gamma_a$, with $t = -1$,
$$H'(x) = a(1 + \lambda x), \quad H'(a) = (a - 1)B, \quad H'(B) = B(\mu a + C - B), \quad H'(C) = C(\mu a - C).$$
This field is flag adapted of type $(3, 1)$ for the chain $z_1 = x$, $z_2 = a$, $z_3 = -B$ and the singleton $w = C$. After its chain sequence the logarithmic ideal is the coordinate ideal $F = (u_2, u_3, w)$. So the chain sequence ($V(z_2, z_3)$, then $V(z_1, z_2)$) and one blowup of $V(u_2, u_3, w)$ end every branch, and these members end after at most $8 + 3 = 11$ blowups of regular invariant centres.

Node: SG000000BR · Lean: none

Status: proved here, with Theorem 5.3.7 and Corollary 5.3.10, part 1.

*Proof.* On the chart $x$, $v_2 = a - 1$, $v_3 = v_2B$ and $v_4 = v_2BC$. Here $Y(x) = 1 + \lambda x + v_2 + \lambda xv_2 = a(1 + \lambda x)$, $Y(v_2) = v_3 = v_2B$, $Y(v_3) = \mu(1 + v_2)v_3 + v_4 = \mu av_3 + v_4$ and $Y(v_4) = 2\mu(1 + v_2)v_4 = 2\mu av_4$. Hence $\hat Y(a) = Y(v_2) = (a - 1)B$,
$$\hat Y(B) = \frac{Y(v_3) - BY(v_2)}{v_2} = B(\mu a + C - B), \qquad \hat Y(C) = \frac{Y(v_4) - CY(v_3)}{v_3} = 2\mu aC - \mu aC - C^2 = C(\mu a - C).$$
Here these are exact, and $u = 1$ in Lemma 5.7.6. In the new parameters
$$H'(z_1) = (1 + \lambda z_1)z_2, \quad H'(z_2) = (1 - a)z_3, \quad H'(z_3) = z_3(\mu z_2 + w + z_3), \quad H'(w) = w(\mu z_2 - w),$$
so the tail ideals are invariant, $a_{12}(0) = a_{23}(0) = 1$, and the diagonal coefficients lie in $\mathfrak{m}$. The linear part is $\bar z_1 \mapsto \bar z_2 \mapsto \bar z_3 \mapsto 0$, $\bar w \mapsto 0$, of type $(3, 1)$ and of rank $2$, so $H'$ is saturated; it is $p$-closed by Lemma 5.2.3. In the toric chart $z_1 = u_1$, $z_2 = u_1u_2$, $z_3 = u_1u_2u_3$, Theorem 5.3.7, part 3, gives
$$g_1 = (1 + \lambda u_1)u_2, \quad g_2 = (1 - u_1u_2)u_3, \quad g_3 = \mu u_1u_2 + w + u_1u_2u_3, \quad f_w = \mu u_1u_2 - w,$$
with $f_1 = g_1$, $f_2 = g_2 - g_1$ and $f_3 = g_3 - g_2$. Then $u_2 = f_1/(1 + \lambda u_1) \in F$, $u_3 \equiv f_2/(1 - u_1u_2) \bmod (u_2)$, so $u_3 \in F$, and $w \equiv f_3 \bmod (u_2, u_3)$, so $w \in F$. Conversely every $f_v$ lies in $(u_2, u_3, w)$. So $F = (u_2, u_3, w)$. By Theorem 5.3.7, the chain steps keep the saturated field and end every branch except the toric chart, where the field is the logarithmic field $G = D_R$. Corollary 5.3.10, part 1, applied to $F = (u_A)$ with $A = \{2, 3, w\}$, ends every branch of the blowup of $V(u_2, u_3, w)$. $\square$

For $\lambda = \mu = 0$ this is a second proof for $d = b = 0$, through $\Gamma_a$, with $11$ blowups; the proof of Corollary 5.5.9, part 2, avoids $\Gamma_a$ and needs $9$.

**Corollary 5.7.13 (the extended family ends).** Every $p$-closed member of the family of Example 5.7.9 ends along every valuation centred at the origin with residue field $k$, after at most $12$ blowups of regular invariant centres: at most $8$ for the $784$ members where $\Gamma_a$ suffices, at most $12$ for the $16$ (S1) members, and at most $11$ for the $17$ (S2) members.

Node: SG000000BR · Lean: none

Status: proved here, with the lists of Example 5.7.9 computed. Computed check: `e7.py` (note 47) gives the bad point of each of the $33$ exceptional members to the resolver `res2.resolve2` of note 47 (chain centres from a linear Jordan basis, logarithmic centres, an invariance test for every centre and a record of the division exponents), with depth at most $4$ and all residues in $\mathbb{F}_5$. The $17$ (S2) points end after $2$ chain centres and $1$ logarithmic centre ($93$ end leaves each), and the $16$ (S1) points after $3$ chain centres and $1$ logarithmic centre ($102$ end leaves each). Every centre is invariant and every division exponent is at least $0$. This agrees with the proofs step by step.

*Proof.* Theorem 5.3.7, Theorem 5.3.16, part 2, and Corollary 5.5.4 end every branch of the chain sequence and the $4$ point blowups except the tie point. At the tie point, Theorem 5.7.3 and the lists of Example 5.7.9 leave only the (S1) and (S2) points, and Propositions 5.7.11 and 5.7.12 end them. $\square$

### Off diagonal terms that depend on $z_1$

In Example 5.7.9 the off diagonal coefficients are $1$, so $\gamma = d' = \beta' = 0$. To test Theorem 5.7.3 when they depend on $z_1$, we take a larger family.

**Example 5.7.14 (the $\gamma$ family).** Let $p = 5$ and
$$D(z_i) = (1 + \gamma_iz_1)z_{i+1} + (c_iz_1^4 + d_iz_1^5 + b_iz_2)z_i, \qquad c = (1, 0, 0, 0), \quad (d, b, \gamma_1, \gamma_2, \gamma_3) \in \mathbb{F}_5^{11}.$$
By Lemma 5.7.5, which is exact here, $D = x^5Y$ with
$$Y(x) = 1 + d_1x + (1 + \varepsilon x)v_2, \qquad Y(v_i) = (d_i + b_iv_2)v_i + (1 + \gamma_ix)v_{i+1} \quad (v_5 = 0,\ \gamma_4 = 0),$$
where $\varepsilon = \gamma_1 + b_1$. Here $t = -1$, $e_i = d_i - b_i$ and $\delta_1 = d_1 - b_1 - \gamma_1$ (Proposition 5.7.7). The scan `gsc.py` (note 47, $775$ s) finds exactly $13965$ $p$-closed members, with the exact test of `ysc.py`: the $817$ members of Example 5.7.9 and $13148$ members with $\gamma \ne 0$. The scaling of Remark 5.7.2 acts by $(d, b, \gamma) \mapsto \sigma(d, b, \gamma)$ and permutes the points over $\mathbb{F}_5$ of every blowup, so one member of each orbit is enough. The script `e9b.py` (note 47, $236$ s) runs the pipeline of `e6.py` on the $3287$ orbit representatives with first nonzero entry $1$ of the $13148$ members. At the $4$th point blowup the tie point is the only bad point, of type $(2, 1, 1)$. After the blowup of $\Gamma_a$:

1. $3029$ representatives ($12116$ members) have no bad point;
2. $131$ representatives ($524$ members) have one bad point, a nilpotent (S1) point of type $(4)$ at $(B, C) = (-e_2, -e_3)$;
3. $127$ representatives ($508$ members) have one bad point, the origin of the chart $x$, a nilpotent (S2) point of type $(3, 1)$; all have $e_2 = e_3 = e_4 = 0$, $\delta_1 = 0$ and $b_2 = 0$, as Proposition 5.7.7 predicts.

Status: computed, by complete enumerations with exact arithmetic over $\mathbb{F}_5$.

**Proposition 5.7.15 (the (S2) points of the $\gamma$ family).** Let $p \ge 5$, let $D$ be a $p$-closed member of the family of Example 5.7.14 with $z_1^{p-1}$ and $z_1^p$ in place of $z_1^4$ and $z_1^5$, and assume that its (S2) point is nilpotent. By Proposition 5.7.7, with $d' = \beta' = 0$, this means $\delta_1 = 0$, $b_2 = d_2 = 0$, $d_3 = b_3 =: \mu_3$ and $d_4 = b_4 =: \mu_4$. Put $\lambda = d_1 = \varepsilon$. Then at the origin of the chart $x$ of the blowup of $\Gamma_a$, $H' = u\hat Y$ with a unit $u$, $u(0) = 1$, and
$$\hat Y(x) = a(1 + \lambda x), \quad \hat Y(a) = (1 + \gamma_2x)(a - 1)B,$$
$$\hat Y(B) = B\big(\mu_3a + (1 + \gamma_3x)C - (1 + \gamma_2x)B\big), \quad \hat Y(C) = C\big((\mu_4 - \mu_3)a - (1 + \gamma_3x)C\big).$$
This field is flag adapted of type $(3, 1)$ for the chain $z_1 = x$, $z_2 = a$, $z_3 = -(1 + \gamma_2x)B$ and the singleton $w = C$, and after its chain sequence the logarithmic ideal is $F = (u_2, u_3, w)$. So these members end after at most $8 + 3 = 11$ blowups of regular invariant centres, along every $\nu$. For $\gamma = 0$ this is Proposition 5.7.12.

Node: SG000000BR · Lean: none

Status: proved here, for every $p \ge 5$, with Theorem 5.3.7 and Corollary 5.3.10, part 1. Computed check: `e9c.py` (note 47) runs `res2.resolve2` (depth at most $4$) at the bad points; all $127$ (S2) points end after $2$ chain centres and $1$ logarithmic centre ($93$ end leaves each, all centres invariant).

*Proof.* As in Proposition 5.7.12, $v_2 = a - 1$, $v_3 = v_2B$ and $v_4 = v_2BC$, and $Y(x) = 1 + \lambda x + v_2(1 + \lambda x) = a(1 + \lambda x)$, $Y(v_2) = (1 + \gamma_2x)v_3$, $Y(v_3) = \mu_3av_3 + (1 + \gamma_3x)v_4$ and $Y(v_4) = \mu_4av_4$. The formulas $\hat Y(a) = Y(v_2)$, $\hat Y(B) = (Y(v_3) - BY(v_2))/v_2$ and $\hat Y(C) = (Y(v_4) - CY(v_3))/v_3$ give the stated field. With $B = -z_3/(1 + \gamma_2x)$ we get
$$\hat Y(z_1) = (1 + \lambda z_1)z_2, \qquad \hat Y(z_2) = (1 - a)z_3, \qquad \hat Y(w) = w\big((\mu_4 - \mu_3)a - (1 + \gamma_3x)w\big),$$
$$\hat Y(z_3) = z_3\Big(\frac{\gamma_2a(1 + \lambda x)}{1 + \gamma_2x} + \mu_3a + (1 + \gamma_3x)w + z_3\Big).$$
So the tail ideals are invariant, $a_{12}(0) = a_{23}(0) = 1$, and the diagonal coefficients lie in $\mathfrak{m}$. The linear part $\bar z_1 \mapsto \bar z_2 \mapsto \bar z_3 \mapsto 0$, $\bar w \mapsto 0$ has rank $2$, so the field is saturated. In the toric chart $z_1 = u_1$, $z_2 = u_1u_2$, $z_3 = u_1u_2u_3$:
$$g_1 = (1 + \lambda u_1)u_2, \quad g_2 = (1 - u_1u_2)u_3, \quad g_3 = u_1u_2\Big(\frac{\gamma_2(1 + \lambda u_1)}{1 + \gamma_2u_1} + \mu_3\Big) + (1 + \gamma_3u_1)w + u_1u_2u_3,$$
and $f_w = (\mu_4 - \mu_3)u_1u_2 - (1 + \gamma_3u_1)w$. Then $u_2 \in F$ from $f_1 = g_1$, $u_3 \in F$ from $f_2 = g_2 - g_1$ modulo $u_2$, and $w \in F$ from $f_3 = g_3 - g_2$ modulo $(u_2, u_3)$; conversely all $f_v$ lie in $(u_2, u_3, w)$. Multiplication by the unit $u$ with $u(0) = 1$ changes neither the flag condition nor $F$, and $H'$ is $p$-closed by Lemma 5.2.3. Theorem 5.3.7 and Corollary 5.3.10, part 1, apply as in Proposition 5.7.12. $\square$

The (S1) points of this family split into two classes. The script `s1check.py` (note 47) sorts the $131$ (S1) representatives: $76$ have $e_3 = 0$ and $\delta_1 = 0$ (class A: $36$ with $\gamma_2 = 0$ and $40$ with $\gamma_2 \ne 0$), and $55$ have $e_3 \ne 0$ or $\delta_1 \ne 0$ (class B, in $11$ classes of $5$ with the same value of $(e_2, e_3, \delta_1, \gamma_2, \gamma_3)$, $220$ members). For all of class B, $e_4 = 0$ and $d_4 = b_4 = 0$, so $Y(v_4) = 0$. The run `e9c.py` was stopped after $136$ of the $258$ points: the $9$ (S1) points it had finished, all with $\gamma_2 = 0$, end after $3$ chain centres and $1$ logarithmic centre; the (S1) points with $\gamma_2 \ne 0$ did not finish within $15$ minutes each, because their first chain centre is not linear (Proposition 5.7.16), and `res2` tries only linear chain centres.

**Proposition 5.7.16 (the (S1) points of class A).** Let $D$ be as in Proposition 5.7.15 ($p \ge 5$), and let $P_1$ be an (S1) point with $e_3 = 0$ and $\delta_1 = 0$ at which the linear part is nilpotent. Then $e_4 = 0$, $b_2 = e_2$, $b_3 = -\gamma_2$, and $p$-closedness forces $\kappa := \gamma_2(\varepsilon - \gamma_2) = 0$. In the coordinates
$$X = x, \qquad W = v_2 + 1, \qquad U = (1 + \gamma_2x)v_3 - e_2, \qquad V = v_4$$
at $P_1 = (0, -1, e_2, 0)$ we have
$$Y(X) = (1 + \varepsilon X)W, \quad Y(W) = U + b_2W^2, \quad Y(U) = (1 + \gamma_2X)(1 + \gamma_3X)V, \quad Y(V) = b_4WV.$$
So $Y$ is flag adapted of type $(4)$ for the chain $X, W, U, V$ with $a_{11} = a_{33} = 0$, $a_{22} = b_2W$ and $a_{44} = b_4W$, all $\psi_i$ vanish, and $K = \infty$. These points end after at most $4$ more blowups of regular invariant centres, and the members after at most $12$. The first centre $V(U, V)$ is not linear in $(x, v_2, v_3, v_4)$ when $\gamma_2 \ne 0$.

Node: SG000000BR · Lean: none

Status: proved here, for every $p \ge 5$, with Theorem 5.3.16, part 1. Computed check: `s1check.py` (note 47) checks for all $76$ representatives of class A the conditions $e_4 = 0$, $b_2 = e_2$, $b_3 = -\gamma_2$, $\kappa = 0$ and the four identities, exactly.

*Proof.* At $P_1$, $B_0 = -e_2$ and $C_0 = -e_3 = 0$, so $v_3 = tB_0 = e_2$ and $v_4 = 0$, and the germ of $H'$ is a unit times the germ of $Y$ (proof of Proposition 5.7.10). Write $w = v_2 + 1$. Then $Y(x) = w + x(\delta_1 + \varepsilon w) = (1 + \varepsilon x)w$, $Y(v_2) = (e_2 + b_2w)(w - 1) + (1 + \gamma_2x)v_3$, $Y(v_3) = (e_3 + b_3w)v_3 + (1 + \gamma_3x)v_4 = b_3wv_3 + (1 + \gamma_3x)v_4$ and $Y(v_4) = (e_4 + b_4w)v_4$. Since $(1 + \gamma_2x)v_3 = U + e_2$,
$$Y(W) = U + w(e_2 - b_2 + b_2w), \qquad Y(U) = \gamma_2Y(x)v_3 + (1 + \gamma_2x)Y(v_3) = wv_3\big(\gamma_2(1 + \varepsilon x) + b_3(1 + \gamma_2x)\big) + (1 + \gamma_2x)(1 + \gamma_3x)v_4.$$
The linear part $A$ at $P_1$ is $\bar X \mapsto \bar W$, $\bar W \mapsto (e_2 - b_2)\bar W + \bar U$, $\bar U \mapsto e_2(\gamma_2 + b_3)\bar W + \bar V$ and $\bar V \mapsto e_4\bar V$. The span of $\bar W, \bar U, \bar V$ is $A$-stable, $\bar V$ is an eigenvector, and $A$ is $0$ on the quotient by that span. So the characteristic polynomial is $T(T - e_4)(T^2 - (e_2 - b_2)T - e_2(\gamma_2 + b_3))$. Nilpotency and $e_2 \ne 0$ give $e_4 = 0$, $b_2 = e_2$ and $b_3 = -\gamma_2$. Then $Y(W) = U + b_2W^2$, $Y(V) = b_4WV$, and $Y(U) = \kappa xwv_3 + \mu V$ with $\mu = (1 + \gamma_2x)(1 + \gamma_3x)$, because $\gamma_2(1 + \varepsilon x) - \gamma_2(1 + \gamma_2x) = \kappa x$.

It remains to show $\kappa = 0$. We use the eigenvalues along a line in the singular locus, as in the proof of Theorem 5.5.3. The line $\ell = V(W, U, V)$ lies in the singular locus of $Y$. The field $Y$ is saturated near $P_1$, because $Y(X)$ and $Y(W)$ have no common factor, and it is $p$-closed. So $Y^p = gY$ with $g$ regular near $\ell$, and, by the argument of Lemma 5.2.7, part 2, the linear part $A_s$ at the point $P_s \in \ell$ with $X = s$ satisfies $A_s^p = g(P_s)A_s$. Take $s \ne 0$ with $1 + \varepsilon s \ne 0$ and $1 + \gamma_2s \ne 0$. On $\ell$, $v_3 = e_2/(1 + \gamma_2s)$, and $A_s$ is
$$\bar X \mapsto (1 + \varepsilon s)\bar W, \quad \bar W \mapsto \bar U, \quad \bar U \mapsto \kappa_s\bar W + \mu(s)\bar V, \quad \bar V \mapsto 0, \qquad \kappa_s = \frac{\kappa se_2}{1 + \gamma_2s},$$
with $\mu(s) \ne 0$ for $s$ near $0$. If $\kappa_s \ne 0$, then $A_s$ has rank $3$, its image being spanned by $\bar W$, $\bar U$ and $\bar V$, and its characteristic polynomial is $T^2(T^2 - \kappa_s)$. So the eigenvalue $0$ has algebraic multiplicity $2$ and geometric multiplicity $1$, and $A_s$ is neither nilpotent nor semisimple. But $A_s^p = g(P_s)A_s$ makes $A_s$ nilpotent if $g(P_s) = 0$, and semisimple if $g(P_s) \ne 0$, because $T^p - g(P_s)T$ then has distinct roots. So $\kappa_s = 0$, and $\kappa = 0$ since $s$ and $e_2$ are not zero. This gives the four formulas. The coordinates $(X, W, U, V)$ are regular parameters at $P_1$ (the Jacobian with respect to $(x, w, v_3, v_4)$ is triangular with a unit diagonal). The tail ideals $(V)$, $(U, V)$ and $(W, U, V)$ are invariant, $a_{12} = 1 + \varepsilon X$, $a_{23} = 1$, $a_{34} = \mu$, all equal to $1$ at $P_1$, and the diagonal coefficients vanish on $V(W, U, V)$. The field is saturated (rank $3$) and $p$-closed. Theorem 5.3.16, part 1, gives the chain sequence and one blowup of $V(u_2, u_3, u_4)$. $\square$

### The class B points

For the class B points Proposition 5.7.16 does not apply. When $\delta_1 \ne 0$, $Y(x) = w + x(\delta_1 + \varepsilon w)$ does not vanish on the line $V(w, U, v_4 - v_4^*)$, and when $e_3 \ne 0$, $P_1 = (0, -1, e_2, -e_2e_3)$ lies off the invariant hypersurface $V(v_4)$. The next proposition shows that the obstruction is real: the singular locus is a curve along which the trace of the linear part is not zero, and a flag with $K = \infty$ forces the trace to vanish.

**Proposition 5.7.17 (the singular curve at a class B point).** Let $D$ be a $p$-closed member of the family of Example 5.7.14 with $p \ge 5$ and $K = p - 1$, and let $P_1$ be an (S1) point at which the linear part is nilpotent, with $e_4 = b_4 = 0$. Then near $P_1$ the singular locus of $Y$ is a smooth curve $\Sigma$ through $P_1$ with the parameter $x$, and on $\Sigma$
$$w = -\frac{\delta_1x}{1 + \varepsilon x}.$$
At the point of $\Sigma$ with $x = s$ the linear part $A_s$ of $Y$ has the trace
$$\operatorname{tr}A_s = -\frac{(\varepsilon + 2b_2 + b_3)\delta_1s}{1 + \varepsilon s}.$$
If $\delta_1(\varepsilon + 2b_2 + b_3) \ne 0$, then $P_1$ is not flag adapted with $K = \infty$ for any regular system of parameters, algebraic or formal.

Node: SG000000BR · Lean: none

Status: proved here. Section 5.9 sharpens the last claim: every flag at such a point has $K = 1$ (Corollary 5.9.5).

*Proof.* As in the proof of Proposition 5.7.10, $B_0 = -e_2 \ne 0$, so the germ of $H'$ at $P_1$ is a unit times the germ of $Y$ at $v^* = (0, -1, e_2, -e_2e_3)$. With $w = v_2 + 1$,
$$Y(x) = w + x(\delta_1 + \varepsilon w), \quad Y(v_2) = (e_2 + b_2w)(w - 1) + (1 + \gamma_2x)v_3, \quad Y(v_3) = (e_3 + b_3w)v_3 + (1 + \gamma_3x)v_4,$$
and $Y(v_4) = (e_4 + b_4w)v_4 = 0$. So the singular locus is $V(Y(x), Y(v_2), Y(v_3))$. At $P_1$ the differentials of these three functions are $dw + \delta_1dx$, $(e_2 - b_2)dw + dv_3 + \gamma_2e_2dx$ and $b_3e_2dw + e_3dv_3 + dv_4 + (\cdots)dx$. Their matrix with respect to $(w, v_3, v_4)$ is triangular with the diagonal $(1, 1, 1)$. So the singular locus is a smooth curve $\Sigma$ with the parameter $x$, and $Y(x) = 0$ gives $w(1 + \varepsilon x) = -\delta_1x$ on $\Sigma$.

The trace of the Jacobian matrix of $Y$ in the coordinates $(x, v_2, v_3, v_4)$ is
$$\partial_xY(x) + \partial_{v_2}Y(v_2) + \partial_{v_3}Y(v_3) + \partial_{v_4}Y(v_4) = (\delta_1 + \varepsilon w) + (e_2 - b_2 + 2b_2w) + (e_3 + b_3w) + 0.$$
At $P_1$, where $w = 0$, the linear part is nilpotent, so $\delta_1 + e_2 - b_2 + e_3 = 0$, and on $\Sigma$ the trace is $(\varepsilon + 2b_2 + b_3)w$, which gives the formula. The linear part of $uY$ at a zero of $Y$ is $u(P_s)A_s$, so the unit does not change whether the trace vanishes.

Now suppose that $P_1$ is flag adapted with $K = \infty$ for parameters $z_1, \dots, z_4$, so $D(z_i) = \sum_{k \ge i}a_{ik}z_k$ and every $a_{ii}$ vanishes on the curve $\Gamma = V(z_2, z_3, z_4)$. Then the field vanishes on $\Gamma$, so $\Gamma$ lies in the singular locus and $\Gamma = \Sigma$ near $P_1$. Let $I = I_\Sigma$ and $\mathcal{O}_\Sigma \cong k[[s]]$. The field maps $\mathfrak{m}$ into $I$, so for $f \in I$ and $g \in I$ we get $D(fg) \in I \cdot I + I \cdot I$, and $D$ induces an $\mathcal{O}_\Sigma$-linear endomorphism of the free module $I/I^2$ of rank $3$. Its trace is an element of $k[[s]]$ that does not depend on the basis. In the basis $\bar z_2, \bar z_3, \bar z_4$ the endomorphism is $\bar z_i \mapsto a_{ii}|_\Sigma\bar z_i + \sum_{k > i}a_{ik}|_\Sigma\bar z_k$ with $a_{ii}|_\Sigma = 0$, so its trace is $0$. In the basis from $(w, v_3, v_4)$ it is the trace of the Jacobian matrix along $\Sigma$ minus the entry on the tangent direction of $\Sigma$, and that entry vanishes because $D(\mathfrak{m}) \subseteq I$. So the trace is $-(\varepsilon + 2b_2 + b_3)\delta_1s/(1 + \varepsilon s) \ne 0$, a contradiction. The argument uses only $\mathcal{O}_\Sigma$, so it holds for algebraic and for formal parameters. $\square$

**Proposition 5.7.18 (one class B with $K = \infty$).** Let $D$ be as in Proposition 5.7.17 with $e_2 = -1$, $e_3 = 0$, $\delta_1 = 1$, $\varepsilon = b_2 = b_3 = 0$ and $\gamma_2 = \gamma_3 = 1$. At $p = 5$ this is the class $(e_2, e_3, \delta_1, \gamma_2, \gamma_3) = (4, 0, 1, 1, 1)$ of class B, with the $5$ representatives $(d \mid b \mid \gamma_1, \gamma_2, \gamma_3) = (1, 4, 0, 0 \mid \beta, 0, 0, 0 \mid -\beta, 1, 1)$, $\beta \in \mathbb{F}_5$. In the coordinates
$$X = x, \qquad W = w + x, \qquad U = (1 + x)(1 + v_3), \qquad V = v_4$$
at $P_1 = (0, -1, -1, 0)$,
$$Y(X) = W, \qquad Y(W) = U, \qquad Y(U) = \frac{W}{1 + X}\,U + (1 + X)^2V, \qquad Y(V) = 0.$$
So $P_1$ is flag adapted of type $(4)$ for the chain $X, W, U, V$ with $K = \infty$. These points end after at most $4$ more blowups of regular invariant centres, and the $20$ members of the class after at most $12$. The first centre $V(U, V) = V(1 + v_3, v_4)$ is linear in $(x, v_2, v_3, v_4)$, and not in the chart coordinates $(x, a, B, C)$.

Node: SG000000BR · Lean: none

Status: proved here, with Theorem 5.3.16, part 1, for the representatives. The scaled members are reduced to the representatives in the proof.

*Proof.* Here $Y(x) = w + x = W$. With $e_2 = -1$ and $b_2 = 0$, $Y(W) = Y(v_2) + Y(x) = -(w - 1) + (1 + x)v_3 + w + x = (1 + x)(1 + v_3) = U$. Since $e_3 = b_3 = 0$ and $\gamma_3 = 1$, $Y(v_3) = (1 + x)v_4$, so $Y(U) = Y(x)(1 + v_3) + (1 + x)Y(v_3) = WU/(1 + x) + (1 + x)^2v_4$, and $Y(v_4) = 0$. At $P_1$, $v_2 = -1$, $v_3 = e_2 = -1$ and $v_4 = -e_2e_3 = 0$, so $X, W, U, V$ vanish there, and they form a regular system of parameters (the Jacobian with respect to $(x, w, v_3, v_4)$ is triangular with a unit diagonal). The tail ideals $(V)$, $(U, V)$ and $(W, U, V)$ are invariant, $a_{12} = a_{23} = 1$, $a_{34} = (1 + X)^2$, and the diagonal coefficients $0, 0, W/(1 + X), 0$ vanish on $V(W, U, V)$, so all $\psi_i = 0$. The field is saturated, since $Y(X) = W$ is a parameter, and $H' = uY$ is $p$-closed by Lemma 5.2.3. Theorem 5.3.16, part 1, ends the point. The $5$ representatives give the same $Y$, because $Y$ depends on $b_1$ and $\gamma_1$ only through $\varepsilon$. The scaled member $\sigma \cdot r$ of a representative $r$ has $\gamma_2 = \sigma$; in the coordinates $x = x'/\sigma$, $v_3 = \sigma v_3'$, $v_4 = \sigma^2v_4'$ its field is $\sigma$ times the field of $r$, and a constant factor does not change the resolution. $\square$

**Remark 5.7.19 (the conormal data and the linear resolver).** The script `s1conormal.py` (note 47) computes, for each class B representative, the curve $\Sigma$ as power series in $s$ modulo $s^{14}$, the action $M(s)$ of $Y$ on the conormal space of $\Sigma$, and the orders of its trace, second symmetric function and determinant. It checks the trace formula of Proposition 5.7.17 and $\delta_1 + e_2 - b_2 + e_3 = 0$. For the $50$ representatives with $e_3 \ne 0$ ($10$ classes of $5$), $\delta_1(\varepsilon + 2b_2 + b_3) \ne 0$, the three orders are $(1, 2, 3)$, and the conormal eigenvalues at $P_s$ are $\lambda s + O(s^2)$ with $\{\lambda\}$ one of $\{1, 2, 3\}$, $\{1, 3, 4\}$ and $\{2, 3, 4\}$, pairwise distinct and nonzero, as $p$-closedness requires. The first integral $v_4 - v_4(P_1)$ has order exactly $4$ along $\Sigma$. For the $5$ representatives of the class $(4, 0, 1, 1, 1)$, $M(s)$ is nilpotent modulo $s^{14}$ and $v_4 = 0$ on $\Sigma$, in agreement with Proposition 5.7.18; $M(s)$ is not zero, since its entry in row $U$ and column $W$ is $1 + \gamma_2s$. The script `e9d.py` (note 47) runs `res2.resolve2` (depth at most $4$, time limit $1200$ s) at one representative of each of the $11$ classes: all $11$ return "not resolved" after $371$ to $642$ s, and $820$ to $910$ of the proposed centres are rejected as not invariant. The resolver tries only centres that are linear in the chart coordinates $(x, a, B, C)$, and the natural centres are not, since $v_3 = v_2B$ and $v_4 = v_2BC$. For the class $(4, 0, 1, 1, 1)$ the failure is therefore an artefact of the resolver, and Section 5.9 shows the same for the other $10$ classes.

Status: computed. The data are evidence; the proofs are Propositions 5.7.17 and 5.7.18 and Section 5.9.

The data of Remark 5.7.19 look like a flag adapted point of type $(4)$ with $K = 1$ and $c_4 = 0$: for the model $D(z_i) = z_{i+1} + c_iz_1z_i$ with $c_4 = 0$, $z_4$ is a first integral, the singular locus is a curve on which $z_i$ has order $i$, and the conormal eigenvalues along it are $s$ times constants. Section 5.9 proves this and ends the $200$ members of the $10$ classes with $e_3 \ne 0$.

### Exercises

1. In the proof of Lemma 5.7.1, compute $Y^p(x)$ for $p = 5$ and $d = (1, 2, 3, 4)$, and check that $Y^5 = Y$.
2. Show that for $p = 7$ the number of $p$-closed $d \in \mathbb{F}_7^4$ is $721$, and list the vectors with $d_1 = 1$ and $d_2 = 2$.
3. In Theorem 5.7.3, compute the chart $b$ field $H'$ completely and find its singular points off the fibre over the tie point.
4. For $\delta_2 \ne 0$ and $C_0 = 0$ in Theorem 5.7.3, write the characteristic polynomial of $L$ at $P_1$ in terms of $\delta$ and the $\ell_v$.
5. Check the formula for $\hat Y(C)$ in the proof of Proposition 5.7.7.
6. Verify the flag of Proposition 5.7.11 for $\lambda = 1$, $\beta = 3$, and compute the first chain centre in the coordinates $(x, a, B, C)$.
7. In Proposition 5.7.16, compute $Y^5(X)$ modulo $(W, U, V)^2$ for $\kappa \ne 0$ and see where $p$-closedness fails.

### What this section does not prove

- It does not prove that every (S1) or (S2) point of an arbitrary case 1 tie point ends. It proves this for the families of Examples 5.7.9 and 5.7.14, except the $200$ members of class B with $e_3 \ne 0$, which Section 5.9 treats.
- It does not show that the bounds $8$, $11$ and $12$ of Corollary 5.7.13 are sharp.
- It gives no Lean proof.

### Status

- Lemma 5.7.1 is proved here for every $p$ and every field of characteristic $p$. It proves Remark 5.5.10.
- Theorem 5.7.3, Corollary 5.7.4, Lemmas 5.7.5 and 5.7.6 and Proposition 5.7.7 are proved here, in every characteristic; `wcheck.py` and `gcheck.py` agree with them.
- Examples 5.7.9 and 5.7.14 are complete enumerations of finite sets with exact arithmetic, so their lists are proved.
- Propositions 5.7.10 to 5.7.12 and Corollary 5.7.13 are proved here, with the lists of Example 5.7.9.
- Propositions 5.7.15 to 5.7.18 are proved here, for every $p \ge 5$ where stated. Remarks 5.7.8 and 5.7.19 are computed evidence.

### Notes and references

- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: regular systems of parameters, completions and the implicit function theorem for formal power series.
- [Jac] N. Jacobson, Lectures in Abstract Algebra III. Used: Hochschild's formula $(hD)^p = h^pD^p + (hD)^{p-1}(h)\,D$ for derivations in characteristic $p$.
- The results come from research note 47 (Sections 1 to 3), with the fixes F1 to F9 of its referee report, note 47a. From note 47a we use: the saturation dichotomy for good points; the formal form of the trace argument in Proposition 5.7.17; the bound $11$ and the saturation of the logarithmic field in Propositions 5.7.12 and 5.7.15; and the scope "every valuation centred at the origin with residue field $k$".
- The scripts `ysc.py`, `e6.py`, `e7.py`, `wcheck.py`, `gcheck.py`, `gsc.py`, `e9b.py`, `e9c.py`, `e9d.py`, `s1check.py` and `s1conormal.py` of note 47 and the libraries `poly.py`, `pclosed.py`, `jc.py`, `linch.py`, `resolver.py`, `res2.py` and `mp.py` are kept in the working folder `g52gen`. They are pure Python 3 with exact arithmetic over $\mathbb{F}_5$ and are not in a repository at the time of writing.
