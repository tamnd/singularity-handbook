---
title: "Single chain steps and points that are not flag adapted"
nodes: [SG000000BR, SG000000A7]
sources: [Mat, Pos24]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Single chain steps and points that are not flag adapted

This section continues Section 5.3 on target G5.2, the valuative reduction of $p$-closed vector fields in dimension $4$. Section 5.3 needs the full flag condition of Definition 5.3.1 to run a whole chain sequence. Here we show that one step of a chain sequence needs much less, and we use this single step to end the two fields that Section 5.3 left as examples of points that are not flag adapted: the cusp field of Example 5.2.21 and the field of Example 5.3.19. This is part of item G5.2-9 of the plan (tamnd/singularity-handbook#1399). It answers parts of open cases 2 and 3 of Section 5.3 (tamnd/singularity-handbook#1300 and #1302). The main results are these.

1. The single chain step (Lemma 5.4.4). If $L(\bar z_1) = \bar z_2$, $L(\bar z_2) = 0$ and $V(z_1, z_2)$ is invariant, then the blowup of $V(z_1, z_2)$ keeps the saturated field, gives a smooth ring unless $\nu(z_2) > \nu(z_1)$, and on the remaining branch makes the exceptional divisor invariant.
2. Two tools for fields with an invariant divisor: fields with a unit logarithmic coefficient end (Lemma 5.4.2), and logarithmic fields whose ideal is a monomial pencil $(u_s, M)$ end after $|\beta|$ coordinate blowups (Lemma 5.4.6).
3. The cusp field $2z_2\partial_1 + 3z_1^2\partial_2$ ends along every valuation after three blowups of invariant surfaces, for every $p \ge 5$ (Theorem 5.4.7).
4. The field of Example 5.3.19 ends along every valuation with residue field $k$ after at most $8$ blowups of regular invariant surfaces (Theorem 5.4.9, Lemma 5.4.10, Theorem 5.4.11, Corollary 5.4.12). On one branch the right centre is the strict transform of a component of the singular locus, and it becomes a chain centre only after two coordinate blowups.
5. A tie lemma to all orders for fields with an invariant divisor (Lemma 5.4.13).
6. The $p$-closed members of the family of Sancho and Sanz end after three blowups, through a single chain step at a curve in the singular locus (Proposition 5.4.16). These points are not flag adapted.

We mark each claim as proved here, open, or computed. A computed claim is a computation by a script of research note 43 or of its referee report (note 43a). These scripts are not in a repository at the time of writing. For each such claim we say what the script computes, and whether the computation is exact. An exact identity over $\mathbb{F}_p$, a Groebner basis computed with the residues as symbols, and a complete enumeration of a finite set prove the finite or exact statement that they compute. Other runs are evidence only. We did not run Lean for this section.

### Setting

We keep the Setting of Sections 5.2 and 5.3. So $k$ is algebraically closed of characteristic $p$, $R$ is a regular local ring of dimension $4$ dominated by $\mathcal{O}_\nu$ with residue field $k$, $D_R$ is the saturation of a $p$-closed derivation $D$, and $L$ is its linear part when $e(R) = 1$. We say that $D$ *ends* on $R$ if $D_R$ is smooth or multiplicative. Blowups along $\nu$, charts, residues and the division exponent $a$ are as in Definition 5.2.13 and Lemma 5.2.14. The valuation $\nu$ is centred at $\mathfrak{m}$, has residue field $k$, and can have any rank, unless we say otherwise. Lemmas 5.4.2, 5.4.4, 5.4.6 and 5.4.13 do not use the dimension, and we use them also for the fields in dimension $3$ below. A field in dimension $3$ becomes a field in dimension $4$ if we add one parameter $w$ with $D(w) = 0$. This does not change any claim below.

### Fields with an invariant divisor

Every centre in Sections 5.2, 5.3 and this section is invariant. After the blowup of an invariant centre with division exponent $0$, the exceptional divisor is invariant. So the points that we meet have a divisor of invariant hypersurfaces and some free directions. The next definition names this structure.

**Definition 5.4.1 (E-field, log-elementary).** Let $u_1, \dots, u_r, w_1, \dots, w_s$ be a regular system of parameters of a regular local ring, with $r + s = n$, and put $\theta_{u_i} = u_i\partial_{u_i}$. An *E-field* for these parameters is a derivation
$$H = \sum_{i \le r} f_i\,\theta_{u_i} + \sum_{j \le s} g_j\,\partial_{w_j}, \qquad f_i, g_j \in R.$$
The hypersurfaces $u_i = 0$ are invariant, and the $w_j$ are *free*. A logarithmic field (Definition 5.3.3) is an E-field with $s = 0$. The E-field $H$ is *log-elementary* if some $f_i(0) \ne 0$, or some $g_j(0) \ne 0$, or the linear part of $H$ is not nilpotent.

Status: a definition. It comes from research note 43, Definition 1.2.

**Lemma 5.4.2 (log-elementary points end).** Let $H$ be an E-field and a multiple of $D_R$. If $H$ is log-elementary, then $D_R$ is smooth or multiplicative.

Node: SG000000A7 · Lean: none

Status: proved here, elementary.

*Proof.* If some $g_j(0) \ne 0$, then $H$ is not singular, so $H$ is a unit times $D_R$, and $D_R$ is smooth. Let all $g_j(0) = 0$ and let some $f_i(0) \ne 0$. Then $H$ is singular, and its linear part maps $\bar u_i$ to $f_i(0)\bar u_i$, so it is not nilpotent. In the remaining case the linear part is not nilpotent by hypothesis. In both cases the linear part of $H$ is not $0$, so if $H$ is singular, Lemma 5.3.4 applies to $H = gD_R$: either $D_R$ is smooth, or $g$ is a unit and $D_R$ is multiplicative. $\square$

**Remark 5.4.3 (the condition of Cano, Roche and Spivakovsky).** Cano, Roche and Spivakovsky [CRS14] call a point log-elementary if some element of the foliation has the form $\sum_{i \le e}a_iz_i\partial_{z_i} + \sum_{i > e}a_i\partial_{z_i}$ with some $a_j \notin \mathfrak{m}^2$. That condition allows an $a_j$ with $a_j(0) = 0$ and a nonzero linear part, and then the linear part of the field can be nilpotent. Definition 5.4.1 is stronger. Example: the logarithmic field $G = u_2\theta_1 + (u_3 - u_2)\theta_2 - u_3\theta_3$ of type $(3, 1)$ in Theorem 5.3.12 satisfies the condition of [CRS14] ($a_1 = u_2 \notin \mathfrak{m}^2$), but $e(G) = 2$, and $G$ is not multiplicative. So the target "log order at most $1$" of characteristic $0$ is too weak for G5.2, and it must be followed by the logarithmic half of Section 5.3.

Status: proved here for the example. The statement on [CRS14] is a citation of Remark 1.4 of [CRS14] as given in research note 43; we did not check it against [CRS14].

### The single chain step

**Lemma 5.4.4 (single chain step).** Let $e(R) = 1$ and let $L \ne 0$ be nilpotent. Let $z_1, z_2$ be part of a regular system of parameters with $L(\bar z_1) = \bar z_2$ and $L(\bar z_2) = 0$, and assume that $C = V(z_1, z_2)$ is invariant. Blow up $C$ along $\nu$. Then:

1. the division exponent is $0$, and $D_{R'} = D_R$;
2. $D_{R'}$ is smooth unless $\nu(z_2) > \nu(z_1)$;
3. if $\nu(z_2) > \nu(z_1)$, then in the chart $x = z_1$, $u = z_2/z_1$ (residue $0$) the exceptional divisor $E = V(x)$ is invariant: write $D_R(z_1) = az_1 + bz_2$ with $a \in \mathfrak{m}$ and $b(0) = 1$; then $D_R(x) = x(a + bu)$ and $D_R(u) = (D_R(z_2) - uD_R(z_1))/x$.

Node: SG000000BR · Lean: none

Status: proved here, elementary. It holds for every valuation with residue field $k$ and in every dimension $n \ge 2$. The flag condition of Definition 5.3.1 is not needed.

*Proof.* Since $C$ is invariant, $D_R(z_1) = az_1 + bz_2$ and $D_R(z_2) = cz_1 + dz_2$ with $a, b, c, d \in R$. The condition $L(\bar z_1) = \bar z_2$ gives $a(0) = 0$ and $b(0) = 1$, and $L(\bar z_2) = 0$ gives $c(0) = d(0) = 0$. By Lemma 5.2.15, part 2, $D_R$ is a derivation of $R'$.

Chart $z_2$. Put $z_1 = z_2v$, where $v$ can have any residue $\sigma$. Then $D_R(v) = (D_R(z_1) - vD_R(z_2))/z_2 = av + b - v(cv + d)$. Its value at the closed point is $b(0) = 1$. So $D_R$ has a unit coefficient on $R'$, it is saturated there, and $D_{R'} = D_R$ is smooth.

Chart $z_1$. Put $x = z_1$ and $z_2 = xu$, where $u$ has the residue $\rho$. Then $D_R(u) = (D_R(z_2) - uD_R(z_1))/x = c + (d - a)u - bu^2$. Its value at the closed point is $-\rho^2$. If $\rho \ne 0$, then $D_{R'} = D_R$ is smooth. Let $\rho = 0$. Then $D_R(x) = az_1 + bxu = x(a + bu)$, so $E$ is invariant. The ring $R'/xR'$ is a localization of $(R/(z_1, z_2))[u]$, and $D_R(u) \bmod x = \bar c + (\bar d - \bar a)u - \bar bu^2$ with $\bar b$ a unit. This is not $0$, so $x$ does not divide all coefficients of $D_R$. By the proof of Lemma 5.2.14, no other height one prime of $R'$ divides all of them. So $D_{R'} = D_R$, and the division exponent is $0$. The case $\rho = 0$ in the chart $z_1$ is exactly the case $\nu(z_2) > \nu(z_1)$. $\square$

The lemma is the step of Theorem 5.3.7 for one Jordan block of size $2$. It also follows from Theorem 5.2.22, part 2, applied to $N = \langle\bar z_1, \bar z_2\rangle$. The direct proof above is the one of the referee report, note 43a.

**Remark 5.4.5 (why one step is not enough in dimension $3$ and $4$).** After a singular chain step, $D_{R'}(x) = x(a + bu)$ with $a + bu \in \mathfrak{m}'$, so $\bar x \in \ker L'$. If $L' \ne 0$ is nilpotent on a space of dimension $2$, then $\ker L' = \operatorname{im} L'$, so $\bar x$ spans the image, and $x$ is the tail of a chain with an invariant hypersurface. This is why the method works for plane fields. In dimension $3$ and $4$ the kernel of $L'$ can be larger than its image, and $x$ need not be a tail. Example 5.3.19 shows that this happens.

Status: proved here, elementary.

### Monomial pencils

**Lemma 5.4.6 (monomial pencil).** Let $G = \sum_v f_v\theta_v$ be a logarithmic field in parameters $u_1, \dots, u_n$, and assume that $G$ is a multiple of $D_R$. So the foliation of $G$ is $p$-closed, and the claims below are about the saturations of the transforms. Assume that the ideal of $G$ is $F = (u_s, M)$, where $M = \prod_{w \ne s}u_w^{\beta_w}$ is a monomial with $|\beta| = \sum_w\beta_w \ge 1$. Then along every $\nu$ at most $|\beta|$ blowups of coordinate centres of codimension $2$ end $D$. The centres are $V(u_s, u_w)$ with $\beta_w \ge 1$.

Node: SG000000BR · Lean: none

Status: proved here, elementary. It holds for every valuation with residue field $k$. The hypothesis that $G$ is a multiple of $D_R$ is fix F1 of note 43a: it is needed for Lemmas 5.3.6 and 5.3.9.

*Proof.* Each transform of $G$ is a multiple of the saturation of $D$ on the new ring, so Lemmas 5.3.4, 5.3.6 and 5.3.9 apply to it. (The proof of Lemma 5.3.9, part 5, uses only $H = gD_{R'}$.)

Write $f_v = a_vu_s + b_vM$ with $a_v, b_v \in R$. The elements $u_s$ and $M$ are a minimal system of generators of $F$, because $M \notin (u_s)$ and $u_s \notin (M)$. So $F/\mathfrak{m}F$ has dimension $2$, and the classes of the $f_v$ span it. Hence the vectors $a(0) = (a_v(0))_v$ and $b(0) = (b_v(0))_v$ are linearly independent.

If $|\beta| = 1$, say $M = u_w$, then $F = (u_s, u_w)$, the columns $s$ and $w$ of $m$ are $a(0)$ and $b(0)$, and the other columns are $0$. So $\ker m \cap k^{\{s, w\}} = 0$, and Corollary 5.3.10, part 1, says that the blowup of $V(u_s, u_w)$ ends $D$.

Let $|\beta| \ge 2$ and choose $w$ with $\beta_w \ge 1$. Then $M \in \mathfrak{m}^2$, so the only nonzero column of $m$ is $a(0)$, in the position $s$. Blow up $V(u_s, u_w)$, which contains $F$. A tie branch has a residue vector $\tau$ with $\tau_s \ne 0$, so $m\tau = \tau_sa(0) \ne 0$, and the branch ends by Lemma 5.3.9, part 5. In the toric chart $u_s$ (with $u_w = u_su'_w$) we have $M \in u_sR'$, so $FR' = (u_s)$ is principal by Lemma 5.3.5, and the branch ends by Lemma 5.3.6. In the toric chart $u_w$ (with $u_s = u_wu'_s$), Lemma 5.3.5 gives $FR' = u_w\,(u'_s, M/u_w)$. So $G = u_wG''$, where $G''$ is a logarithmic field in the new parameters with ideal $(u'_s, M/u_w)$, and $M/u_w$ is a monomial of degree $|\beta| - 1$ in the parameters other than $u'_s$. The field $G''$ is again a multiple of the saturation. Induction on $|\beta|$ ends the proof. $\square$

Proposition 5.3.11 is the case $M = u_t^K$ with the other parameters in $F$. Lemma 5.4.6 allows any monomial and puts no condition on $S$.

### The cusp

**Theorem 5.4.7 (the cusp field).** Let $p \ge 5$ and $D = 2z_2\partial_{z_1} + 3z_1^2\partial_{z_2}$ on $R = k[z_1, \dots, z_4]_{(z)}$, the field of Example 5.2.21. For every valuation $\nu$ centred at the origin with residue field $k$, the following three blowups along $\nu$ end $D$.

1. $C_1 = V(z_1, z_2)$.
2. On the only singular branch of step 1 (chart $x = z_1$, $y = z_2/z_1$, residue $0$): $C_2 = V(y, x)$.
3. On the only singular branch of step 2 (chart $y$, $u = x/y$, residue $0$): $C_3 = V(y, u)$.

Each centre is a regular surface through the centre of $\nu$, invariant, and contained in the singular locus of the field on the current ring.

Node: SG000000BR · Lean: none

Status: proved here. It holds for every valuation with residue field $k$, of any rank. Computed check: `c1.py` (note 43) follows all branches with residues in $\mathbb{F}_p$ for $p = 5, 7, 11$ and finds the pattern of the proof: one singular branch after step 1, of type $(2, 1, 1)$, one after step 2, with $e = 2$, and none after step 3.

*Proof.* The field is saturated and kills $f = z_2^2 - z_1^3$, $z_3$ and $z_4$. It is $p$-closed: it kills the field $K_0 = k(z_1^p, z_2^p, f, z_3, z_4)$, and $[K : K_0] = p$ for $K = k(z_1, \dots, z_4)$, because $K_0$ contains $k(z_1^p, z_2^p, z_3, z_4)$, which has degree $p^2$ below $K$, and $f$ does not lie in it. The derivations of $K$ over $K_0$ form a $K$-vector space of dimension $1$, and it contains $D$ and $D^p$. Also $e = 1$ and $L = 2\bar z_2\partial_{\bar z_1}$ is nilpotent of type $(2, 1, 1)$.

Step 1. $D(z_1) = 2z_2$ and $D(z_2) = 3z_1^2$ lie in $(z_1, z_2)$, so $C_1$ is invariant. Lemma 5.4.4 for the pair $(z_1, 2z_2)$ shows that the result is smooth unless $\nu(z_2) > \nu(z_1)$. In the chart $z_1 = x$, $z_2 = xy$ we get
$$D(x) = 2xy, \qquad D(y) = \frac{3x^2 - 2xy^2}{x} = 3x - 2y^2, \qquad D(z_3) = D(z_4) = 0,$$
and these coefficients are coprime. So $D_{R'} = 2xy\partial_x + (3x - 2y^2)\partial_y$. Its linear part is $\bar y \mapsto 3\bar x \mapsto 0$. Now $D_{R'}$ is flag adapted for the chain $(y, 3x)$ and the singletons $z_3, z_4$: $D(3x) = 3x \cdot 2y$, $D(y) \in (y, 3x)$ and $D(z_3) = D(z_4) = 0$. The tail $x$ is the exceptional divisor, as in Remark 5.4.5.

Step 2. By Theorem 5.3.7 for the chain $(y, 3x)$, the blowup of $V(y, x)$ is smooth unless $\nu(x) > \nu(y)$. Then, in the chart $y$ with $x = yu$, part 3 of Theorem 5.3.7 gives $g_1 = D(y)/y = 3u - 2y$, $g_2 = D(x)/x = 2y$, and the logarithmic field
$$G = (3u - 2y)\,\theta_y + (4y - 3u)\,\theta_u, \qquad D(z_3) = D(z_4) = 0.$$
The coefficients $y(3u - 2y)$ and $u(4y - 3u)$ are coprime, so $G$ is saturated, and $e(G) = 2$.

Step 3. The linear part matrix of $G$ on the columns $y, u$ is $\begin{pmatrix} -2 & 3 \\ 4 & -3 \end{pmatrix}$, with determinant $-6 \ne 0$ because $p \ge 5$. The columns $z_3, z_4$ are $0$. So $F = (y, u) = (u_A)$ with $A = \{y, u\}$, and Corollary 5.3.10, part 1, says that the blowup of $V(y, u)$ ends $D$.

The branches are separated by conditions on $\nu$ only, so the proof covers every $\nu$. $\square$

The degree $2$ obstruction of Example 5.3.19 does not survive the blowup: the term $3z_1^2$ in $D(z_2)$ becomes the linear term $3x$ in $D(y)$. So the cusp is not flag adapted, but it is flag adapted after one blowup of an invariant centre in the singular locus. The reason is the product structure: $D$ comes from the plane, $z_3$ and $z_4$ are first integrals, and in the plane Remark 5.4.5 applies.

### The field of Example 5.3.19

In this part $p = 5$ and $D$ is the field of Example 5.3.19:
$$D(u_0) = u_1(1 - u_0), \quad D(u_1) = u_2^2 + 2u_1u_2 - 2u_1^2 - u_0u_1, \quad D(u_2) = -u_2(2u_2 + u_0), \quad D(u_3) = u_3(u_0 - 2u_1 + 2u_2).$$

**Proposition 5.4.8 (the structure of Example 5.3.19).**

1. $D = D_3 + h\,\theta_{u_3}$, where $D_3$ is a derivation of $k[[u_0, u_1, u_2]]$ and $h = u_0 - 2u_1 + 2u_2$. The field $D_3$ is saturated and $p$-closed with the same multiplier as $D$. Its linear part is $\bar u_0 \mapsto \bar u_1$, of type $(2, 1)$, and $D_3$ is not flag adapted for any formal parameters.
2. The line $\Gamma = V(u_1, u_2)$ is the singular locus of $D_3$ near the origin. It is invariant, and $D_3$ acts on $I_\Gamma/I_\Gamma^2$ as multiplication by $-u_0$. The planes $u_2 = 0$, $u_1 + u_2 = 0$ and $u_1 + 2u_2 = 0$ are invariant.
3. In dimension $3$, one blowup of $\Gamma$ makes $D_3$ smooth at every point over the origin.
4. In dimension $4$, the blowup of $C_1 = V(u_1, u_2)$ has division exponent $0$.

Node: SG000000BR · Lean: none

Status: proved here. The $p$-closedness of $D$ and $D_3$ is an exact identity over $\mathbb{F}_5$; the script `r3.py` of note 43a computes it, and this computation proves it. The other claims are proved by hand, and `r3.py` also checks part 3 (the ideal of singular points of the transform is $(1)$ in both charts).

*Proof.* 1. The coefficients of $\partial_{u_0}, \partial_{u_1}, \partial_{u_2}$ do not involve $u_3$, and $D(u_3) = u_3h$. A prime that divides the three coefficients of $D_3$ divides $u_1(1 - u_0)$, so it is $u_1$, and $u_1$ does not divide $u_2(2u_2 + u_0)$. So $D_3$ is saturated. The ring $k[[u_0, u_1, u_2]]$ is stable under $D$, so $D^p = cD$ gives $D_3^p = cD_3$, and $c = D_3^p(u_0)/D_3(u_0)$ lies in $k[[u_0, u_1, u_2]]$. The obstruction to the flag condition in the proof of Example 5.3.19 uses only the term $u_2^2$ of $D(u_1)$ and the map $\bar L = u_1\partial_{u_0}$, so it holds for $D_3$.

2. Modulo $I_\Gamma^2$ we have $D_3(u_1) \equiv -u_0u_1$ and $D_3(u_2) \equiv -u_0u_2$. The singular locus is cut out by $u_1(1 - u_0)$, $D(u_1)$ and $u_2(2u_2 + u_0)$; near the origin the first gives $u_1 = 0$, and then the second gives $u_2 = 0$. For the planes, $D(u_1 + \alpha u_2) \equiv (1 + 2\alpha - 2\alpha^2)u_2^2 \bmod (u_1 + \alpha u_2)$, and $1 + 2\alpha - 2\alpha^2 = 0$ for $\alpha = 1, 2$ in $\mathbb{F}_5$. The plane $u_2 = 0$ is invariant because $D(u_2) \in (u_2)$.

3. In the chart $u_2$, put $u_1 = u_2V$ with $V = v + \rho$, where $\rho$ is the residue. Then
$$D_3(u_0) = u_2V(1 - u_0), \qquad D_3(u_2) = -u_2(2u_2 + u_0), \qquad D_3(v) = \frac{D_3(u_1) - VD_3(u_2)}{u_2} = u_2\,q(V), \quad q(V) = 1 + 4V - 2V^2.$$
All three are divisible by $u_2$. The quotient $Y$ has $Y(u_0) = V(1 - u_0)$ and $Y(v) = q(V)$. At the closed point these are $\rho$ and $q(\rho)$, and they do not both vanish, because $q(0) = 1$. In the chart $u_1$, put $u_2 = u_1w$ (the residue of $w$ is $0$; the other points lie in the chart $u_2$). Then $D_3(u_0) = u_1(1 - u_0)$, $D_3(u_1) = u_1(u_1w^2 + 2u_1w - 2u_1 - u_0)$ and $D_3(w) = -u_1w(4w + w^2 - 2)$. All are divisible by $u_1$, and the quotient has the unit $1 - u_0$ as its $\partial_{u_0}$-coefficient. In the terms of Lemma 5.2.15 the normal part along $\Gamma$ is radial, $-u_0\operatorname{Id}$, and the division exponent is $1$.

4. The coefficient $u_3h$ of $\partial_{u_3}$ does not lie in $I = (u_1, u_2)$, because $h \equiv u_0 \bmod I$. By Lemma 5.2.15, part 3, the blowup is not dicritical, and by part 2 the centre is invariant, so $a = 0$. $\square$

So points that are not flag adapted already occur in dimension $3$. There they are harmless, by part 3. In dimension $4$ the term $h\theta_{u_3}$ prevents the division, every point over the origin is again nilpotent (computed: `c2.py`), and the next theorem follows these points.

**Theorem 5.4.9 (the blowup of $C_1$).** Blow up $C_1 = V(u_1, u_2)$ along $\nu$. Let $\rho$ be the residue of $u_1/u_2$ when $\nu(u_1) \ge \nu(u_2)$.

1. If $\nu(u_1) = \nu(u_2)$, so $\rho \ne 0$, then two more blowups of invariant regular surfaces end $D$: first $C_2 = V(u_0, u_2)$, and on its singular branch $C_3 = V(u_0, t)$ with $t = u_2/u_0$.
2. If $\nu(u_2) > \nu(u_1)$ (chart $u_1$, $u_2 = u_1w$), the new point is flag adapted, and the chain centre $V(u_0, u_1)$ followed by $V(u_0, s)$ with $s = u_1/u_0$ ends $D$.
3. If $\nu(u_1) > \nu(u_2)$ (chart $u_2$, $u_1 = u_2v$, residue $0$), the new point is
$$D(u_0) = vu_2(1 - u_0), \quad D(v) = u_2(1 - v - 2v^2), \quad D(u_2) = -u_2(2u_2 + u_0), \quad D(u_3) = u_3(u_0 + 2u_2 - 2vu_2).$$
It is nilpotent of type $(2, 1, 1)$, the chain $v \mapsto u_2$ has an invariant tail and an invariant chain centre $V(v, u_2)$, but $D(u_0) \notin (u_0)$, so the parameter $u_0$ is not a singleton of a flag. Theorem 5.4.11 ends this branch.

Node: SG000000BR · Lean: none

Status: proved here, for every valuation with residue field $k$. Exact check: `r3.py` (note 43a) computes, with the residues as symbols, the Groebner bases of the conditions "singular with nilpotent linear part" on every branch. For part 1 the ideals are $(r_1\rho)$, $(\rho)$, $(1)$ and $(r_1^2, 2r_1 + \rho)$, where $r_1$ is the residue of the next blowup, so no point with $\rho \ne 0$ is bad. For part 2 all ideals are $(1)$ except the singular branch $(r_1)$, which is the chain step of the proof. Since the residues are symbols, this computation covers every residue in $k$, and it proves the claims on bad points.

*Proof.* 1. By the formulas of Proposition 5.4.8, part 3, with the extra coefficient $D(u_3)$, the field in the chart $u_2$ is
$$D(u_0) = u_2V(1 - u_0), \quad D(v) = u_2q(V), \quad D(u_2) = -u_2(2u_2 + u_0), \quad D(u_3) = u_3(u_0 + 2u_2 - 2u_2V).$$
These coefficients are coprime, so this is $D_{R'}$. Its linear part maps $\bar u_0 \mapsto \rho\bar u_2$ and $\bar v \mapsto q(\rho)\bar u_2$, and kills $\bar u_2, \bar u_3$. Since $\rho \ne 0$, Lemma 5.4.4 applies to $(z_1, z_2) = (u_0, \rho u_2)$: the centre $C_2 = V(u_0, u_2)$ is invariant, and the result is smooth unless $\nu(u_2) > \nu(u_0)$. In the chart $u_2 = u_0t$,
$$\frac{D(u_0)}{u_0} = tV(1 - u_0), \quad \frac{D(t)}{t} = -2u_0t - u_0 - tV(1 - u_0), \quad \frac{D(u_3)}{u_3} = u_0(1 + 2t - 2tV), \quad D(v) = u_0t\,q(V).$$
This is an E-field with the log parameters $u_0, t, u_3$ and the free parameter $v$, with $e = 2$. The centre $C_3 = V(u_0, t)$ is invariant and lies in the singular locus. In the chart $t$, with $u_0 = tw$, Lemma 5.3.5 (the free term $D(v)\partial_v$ is unchanged) gives $D = tH$ with $H(t)/t = -2tw - w - V(1 - tw)$ and $H(w)/w = 2V(1 - tw) + 2tw + w$, of values $-\rho$ and $2\rho$; the coefficients of $\theta_{u_3}$ and $\partial_v$ in $H$ vanish at the point. So $H$ is log-elementary, and Lemma 5.4.2 ends $D$. In the chart $u_0$, with $t = u_0(t' + \sigma)$, we get $D = u_0H$, and $H(t')$ has the constant term $-\sigma(1 + 2\rho\sigma)$. If it is not $0$, $H$ is smooth. If it is $0$, then $H(u_3) = u_3(1 + \cdots)$, so $H$ is log-elementary, and Lemma 5.4.2 ends $D$.

2. In the chart $u_1$, $D(u_0) = u_1(1 - u_0)$, $D(u_1) = -u_1(2u_1 + u_0 - 2u_1w - u_1w^2)$, $D(w) = u_1w(2 + w - w^2)$ and $D(u_3) = u_3(u_0 - 2u_1 + 2u_1w)$. The chain is $u_0 \mapsto u_1$, the tail $u_1$ is the exceptional divisor and is invariant, $V(u_0, u_1)$ is invariant, and the singletons $w, u_3$ are invariant. So $D$ is flag adapted (Definition 5.3.1). Theorem 5.3.7 gives, on the singular branch $u_1 = u_0s$, the logarithmic field with $f_{u_0} = s(1 - u_0)$, $f_s = -u_0 - s + \cdots$, $f_w = u_0s(2 + w - w^2)$ and $f_{u_3} = u_0 + \cdots$, where the dots are terms of order $2$. The columns $u_0$ and $s$ of its linear part matrix are $(0, -1, 0, 1)$ and $(1, -1, 0, 0)$, and the columns $w, u_3$ are $0$. So $\ker m = k^S$ with $S = \{w, u_3\}$, and $F = (u_0, s)$ by Nakayama's lemma. Corollary 5.3.10, part 1, ends every branch with the centre $V(u_0, s)$.

3. The formulas are the chain rule, with $D(v) = (D(u_1) - vD(u_2))/u_2$. The linear part maps $\bar v \mapsto \bar u_2$ and kills the other classes. $\square$

On the branch of part 3 the naive centres fail. The chain step $V(v, u_2)$ gives an E-field with the free parameter $u_0$ and $D(u_0) = v^2s(1 - u_0) \notin (u_0)$, and the blowup of the invariant centre $V(u_0, s)$ in the singular locus does not divide and gives nilpotent points again (computed: `c5.py`). A search over coordinate centres with small linear changes finds no resolution of depth at most $2$ (computed: `c8.py`, $386$ nodes). The next lemma gives better parameters.

**Lemma 5.4.10 (an invariant cubic and a first integral).** Let $p = 5$.

1. The cubic $G_3 = u_0u_2^3 + 2u_1^2u_2 + 3u_1^3$ satisfies $D(G_3) = (2u_0 - u_1 - u_2)\,G_3$.
2. On the branch of Theorem 5.4.9, part 3, put $W = u_0 + 2v^2 + 3v^3$, the strict transform of $G_3$. Then $D(W) = -vu_2W$. In the parameters $(W, v, u_2, u_3)$ the field is flag adapted, with the chain $v \mapsto u_2$ and the singletons $W$ and $u_3$.
3. The chain step $V(v, u_2)$ is smooth unless $\nu(u_2) > \nu(v)$, and on its singular branch $u_2 = vs$ the field is the logarithmic field $G$ in $(W, v, s, u_3)$ with
$$f_v = s(1 - v - 2v^2), \quad f_s = -X - s(1 + v - 2v^2), \quad f_W = -v^2s, \quad f_{u_3} = X + 2vs - 2v^2s, \qquad X = W - 2v^2 + 2v^3.$$
Its ideal is $F = (s, X)$, and it is nondegenerate with $S = \{v, u_3\}$.
4. Put $\psi = (1 - 2v)(1 + v)^2$. Then $D(W/\psi) = 0$. The surface $\Sigma = V(s, X)$ is a regular component of the singular locus. It is invariant, $D(X) = v^2s(1 - X)$, and the normal linear part along $\Sigma$ is $\bar X \mapsto v^2\bar s$, which is nilpotent.

Node: SG000000BR · Lean: none

Status: proved here. Parts 1 and 4 are also exact identities over $\mathbb{F}_5$ checked by `r3.py` (note 43a), and `c12.py` (note 43) checks part 1. Note 43 has a misprint in $f_s$ (an extra term $-2vs$); the formula above is the corrected one, and it agrees with the formula of Theorem 5.4.9, part 3.

*Proof.* 1. Expand both sides; this is a finite computation over $\mathbb{F}_5$.

2. With $D(u_0) = vu_2(1 - u_0)$ and $D(v) = u_2(1 - v - 2v^2)$, we get $D(W) = vu_2(1 - u_0) + (4v + 4v^2)u_2(1 - v - 2v^2)$. In $\mathbb{F}_5$, $(4v + 4v^2)(1 - v - 2v^2) = 4v + 3v^3 + 2v^4$, so $D(W) = vu_2(-u_0 + 3v^2 + 2v^3) = -vu_2W$. The hypersurfaces $u_2 = 0$, $W = 0$ and $u_3 = 0$ are invariant, $D(v) \in (u_2)$, and the linear part maps $\bar v \mapsto \bar u_2$. So the flag condition holds. We found $W$ by solving $D(u_0 - \varphi(v)) \in (u_0 - \varphi(v))$, which is the linear equation $\varphi' = v(1 - \varphi)/(1 - v - 2v^2)$. Its solution $1 - \varphi = (1 - 2v)^{1/6}(1 + v)^{1/3}$ is the polynomial $(1 - 2v)(1 + v)^2$, because $1/6 = 1$ and $1/3 = 2$ in $\mathbb{F}_5$.

3. The first claim is Theorem 5.3.7, part 2. On the branch $u_2 = vs$: $f_v = D(v)/v$, $f_W = D(W)/W = -v^2s$, $f_s = D(u_2)/u_2 - f_v = -2vs - u_0 - s(1 - v - 2v^2) = -u_0 - s(1 + v - 2v^2)$ and $f_{u_3} = u_0 + 2vs - 2v^2s$. In $\mathbb{F}_5$, $u_0 = W - 2v^2 - 3v^3 = W - 2v^2 + 2v^3 = X$. The linear parts are $s$, $-W - s$, $0$ and $W$, so the columns $s$ and $W$ of $m$ are independent and the columns $v, u_3$ are $0$. Since $f_v = s \cdot(\text{unit})$ and $f_{u_3} \equiv X \bmod s$, the ideal is $(s, X)$.

4. Since $1 - v - 2v^2 = (1 - 2v)(1 + v)$, we have $D(\psi)/\psi = D(v)\,(-2/(1 - 2v) + 2/(1 + v)) = vs\,(-2(1 + v) + 2(1 - 2v)) = -6v^2s = -v^2s = f_W$ in $\mathbb{F}_5$. So $D(W/\psi) = 0$. Since $X = u_0$, $D(X) = vu_2(1 - u_0) = v^2s(1 - X)$. The coefficients of $G$ vanish on $V(s, X)$, and modulo $(s, X)^2$ the normal action is $\bar X \mapsto v^2\bar s$, $\bar s \mapsto 0$. $\square$

So $G = sE + u_3f_{u_3}\partial_{u_3}$, where $E$ is the derivation of $k[[W, v, s]]$ with $E(W) = -v^2W$, $E(v) = v(1 - 2v)(1 + v)$ and $E(s) = -X - s(1 + v - 2v^2)$. The linear part of $E$ has the eigenvalues $0, 1, -1$, so the difficulty comes from the factor $s$ and the term in $u_3$. The ideal $F = (s, X)$ is a coordinate ideal only up to the term $-2v^2$ in $X$. The centre $\Sigma$ is tangent to the hyperplane $W = 0$ at the origin, and it becomes a chain centre in the sense of Lemma 5.4.4 only after two blowups. This is the content of the next theorem.

**Theorem 5.4.11 (the branch $\rho = 0$).** Let $G$ be the logarithmic field of Lemma 5.4.10, part 3, with the log parameters $(W, v, s, u_3)$ and $F = (s, X)$. Then $G$ ends along every $\nu$ centred at its origin with residue field $k$, after at most $6$ blowups of regular invariant surfaces through the centre of $\nu$. First blow up $C = V(W, v)$. Then:

1. Chart $W$, $v = W(\lambda + v_1)$.
    1. If $\lambda = 0$, then $X = W \cdot(\text{unit})$, $F = (s, W)$, and the blowup of $V(s, W)$ ends $D$.
    2. If $\lambda \ne 0$, the point is nilpotent of type $(2, 1, 1)$ with $D(v_1) = \lambda s + \cdots$. The single chain step $V(v_1, s)$ gives, on its singular branch $s = v_1t$, a logarithmic field with $F = (t, W)$, and the blowup of $V(t, W)$ ends $D$.
2. Chart $v$, $W = vW_1$. Then $X = vY$ with $Y = W_1 - 2v + 2v^2$, and $F = (s, vY)$. Blow up $V(W_1, v)$.
    1. Chart $v$, $W_1 = vW_2$: $X = v^2(W_2 - 2 + 2v)$, so $F = (s, v^2)$, and Lemma 5.4.6 ends $D$ in $2$ more steps.
    2. Chart $W_1$, $v = W_1(\mu + v_2)$, with $\mu \ne \frac12$. If $\mu = 0$, then $F = (s, W_1^2v_2)$, and Lemma 5.4.6 ends $D$ in $3$ steps. If $\mu \ne 0$, then $X = W_1^2 \cdot (\text{unit})$ and $D(v_2) = 2\mu s + \cdots$; the single chain step $V(v_2, s)$ gives a logarithmic field with $F = (t, W_1^2)$, and Lemma 5.4.6 ends $D$ in $2$ steps.
    3. Chart $W_1$ with $\mu = \frac12$. Then $X = W_1^2Z$ with $Z = (\frac12 + v_2)(-2v_2 + 2W_1(\frac12 + v_2)^2) = -v_2 + \frac14W_1 + \cdots$, a regular parameter, and $V(s, Z)$ is the strict transform of $\Sigma$. The single chain step $V(Z, s)$ gives, on its singular branch $s = Zt$, a logarithmic field in $(W_1, Z, t, u_3)$ with $F = (t, W_1^2Z)$, and Lemma 5.4.6 ends $D$ in $3$ steps.

Node: SG000000BR · Lean: none

Status: proved here for parts 1, 2.1 and 2.2, and for the chain step of part 2.3, for every valuation with residue field $k$. For the last logarithmic step of part 2.3 (the ideal $F = (t, W_1^2Z)$ and the three steps of Lemma 5.4.6 after it), the referee of note 43 did not redo the computation by hand. The proof below gives our own computation of $F$ from the formulas of Lemma 5.4.10. Computed checks: `c18.py` (note 43) follows every branch with residues in $\mathbb{F}_5$ and ends all of them except part 2.3, where the naive chain centre $V(v_2, s)$ loops; `c19.py` uses the centre $V(Z, s)$ of part 2.3 and finds that all ten branches of its blowup are smooth except the toric chart $Z$, which has $F = (t, W_1^2Z)$ and ends after $V(W_1, t)$, $V(W_1, t')$ and $V(Z, t'')$. These runs are evidence, not proofs.

*Proof.* Case split. Every $\nu$ falls in exactly one case: part 1 is $\nu(W) \le \nu(v)$; part 2.1 is $\nu(W) > 2\nu(v)$; parts 2.2 and 2.3 are $\nu(v) < \nu(W) \le 2\nu(v)$, split by the residue $\mu$ of $v^2/W$. Only the conditions $\lambda = 0$, $\mu = 0$ and $\mu = \frac12$ enter, so the argument does not depend on residues in $\mathbb{F}_p$. All centres are coordinate centres of the current log parameters, or chain centres of Lemma 5.4.4, so they are invariant. By Lemma 5.3.5, a toric change $u_j = xy_j$ replaces $f_x$ by $f_{i_0}$ and $f_{y_j}$ by $f_j - f_{i_0}$, and keeps the ideal.

Part 1. The parameters are $(W, v_1, s, u_3)$, with $f_W$, $f_{v_1} = f_v - f_W$, $f_s$, $f_{u_3}$. If $\lambda = 0$, then $X = W(1 - 2Wv_1^2 + 2W^2v_1^3)$, so $F = (s, W)$. The linear parts are $0$, $s$, $-W - s$ and $W$, so the columns $s$ and $W$ of $m$ are independent and $\ker m \cap k^{\{s, W\}} = 0$. Corollary 5.3.10, part 1, applies. If $\lambda \ne 0$, the parameter $v_1 = v/W - \lambda$ is free, and $D(v_1) = (\lambda + v_1)(f_v - f_W) = (\lambda + v_1)\,s\,(1 - v - v^2)$. So $D(v_1) \in (s)$, $D(s) \in (s)$, and the linear part maps $\bar v_1 \mapsto \lambda\bar s$ and kills the other classes. Lemma 5.4.4 applies to $(v_1, \lambda s)$. On the branch $s = v_1t$, $f_{v_1} = (\lambda + v_1)t(1 - v - v^2)$, so $t \in F$, and $f_{u_3} \equiv X \equiv W \cdot (\text{unit}) \bmod t$. So $F = (t, W)$. The linear parts of $f_{v_1}$, $f_t = f_s - f_{v_1}$, $f_W$ and $f_{u_3}$ are $\lambda t$, $-W - \lambda t$, $0$ and $W$, so $\ker m \cap k^{\{t, W\}} = 0$, and Corollary 5.3.10, part 1, applies.

Part 2. In the chart $v$ with residue $0$, $X = vW_1 - 2v^2 + 2v^3 = vY$, and the centre $V(W_1, v)$ is a coordinate centre, so it is invariant. Part 2.1: in the chart $v$ with $W_1 = vW_2$ and residue $0$, the factor $W_2 - 2 + 2v$ is a unit. The coefficient $f_v = s(1 - v - 2v^2)$ is $s$ times a unit, and $f_{u_3} \equiv X \bmod s$, so $F = (s, v^2)$, a monomial pencil with $|\beta| = 2$. Part 2.2: here $W = W_1^2(\mu + v_2)$ and
$$X = W_1^2(\mu + v_2)\big(1 - 2(\mu + v_2) + 2W_1(\mu + v_2)^2\big).$$
The new coefficients are $f_{W_1} = f_W - f_v$ and $f_{v_2} = 2f_v - f_W = s(2 - 2v - 4v^2 + v^2)$, which is $s$ times a unit. If $\mu = 0$, then $X = W_1^2v_2 \cdot (\text{unit})$, so $F = (s, W_1^2v_2)$, with $|\beta| = 3$. If $\mu \ne 0, \frac12$, then $v_2$ is free, $X = W_1^2 \cdot (\text{unit})$, and $D(v_2) = (\mu + v_2)(2f_v - f_W) = 2\mu s + \cdots$. Lemma 5.4.4 applies to $(v_2, 2\mu s)$. On the branch $s = v_2t$, $f_{v_2} = (\mu + v_2)\,t\,(2 - 2v - 3v^2)$ is $t$ times a unit, and $f_{u_3} \equiv W_1^2 \cdot (\text{unit}) \bmod t$. So $F = (t, W_1^2)$, with $|\beta| = 2$.

Part 2.3. The parameter $Z$ has the linear part $-v_2 + \frac14W_1$, so $(W_1, Z, s, u_3)$ is a regular system of parameters. From $D(X) = v^2s(1 - X)$, $D(W_1^2) = 2W_1^2(f_W - f_v)$ and $v^2/W_1^2 = (\frac12 + v_2)^2$ we get
$$D(Z) = \frac{D(X) - Z\,D(W_1^2)}{W_1^2} = s\Big((\tfrac12 + v_2)^2(1 - X) - 2Z\,\frac{f_W - f_v}{s}\Big),$$
and $(f_W - f_v)/s = -v^2 - (1 - v - 2v^2)$ lies in $R$. So $D(Z) = s\varphi$ with $\varphi(0) = \frac14$. The centre $V(Z, s)$ is invariant, $L(\bar Z) = \frac14\bar s$, $L(\bar s) = 0$, and Lemma 5.4.4 applies to $(Z, \frac14 s)$: every branch is smooth except the chart $Z$ with $s = Zt$. There $Z$ becomes a log parameter with $f_Z = D(Z)/Z = t\varphi$, and $f_t = f_s - f_Z$. Since $\varphi$ is a unit, $t \in F$. Modulo $t$ we have $s \equiv 0$, so $f_{W_1} = f_W - f_v \equiv 0$, $f_Z \equiv 0$, $f_t \equiv f_s \equiv -X = -W_1^2Z$ and $f_{u_3} \equiv X = W_1^2Z$. So $F = (t, W_1^2Z)$, a monomial pencil in the log parameters $(W_1, Z, t, u_3)$ with $|\beta| = 3$.

In each case the transform of $G$ is a multiple of the saturation of $D$, so Lemma 5.4.6 applies. Count: $C$, then at most $2$ blowups in part 1, and in part 2 the centre $V(W_1, v)$ followed by at most $4$ more (part 2.3: one chain step and three steps of Lemma 5.4.6). This gives at most $6$. $\square$

**Corollary 5.4.12 (Example 5.3.19 ends).** The field of Example 5.3.19 ends along every valuation centred at the origin with residue field $k$, after at most $8$ blowups of regular invariant surfaces through the centre of $\nu$: the centre $C_1 = V(u_1, u_2)$; then Theorem 5.4.9, part 1 or 2; or, on the branch $\rho = 0$, the chain centre $V(v, u_2)$ of Lemma 5.4.10 followed by Theorem 5.4.11.

Node: SG000000BR · Lean: none

Status: proved here, from Theorems 5.4.9 and 5.4.11 and Lemma 5.4.10, with the reservation on the last step of Theorem 5.4.11, part 2.3, stated there.

*Proof.* Parts 1 and 2 of Theorem 5.4.9 use $3$ blowups. On the branch $\rho = 0$ we use $C_1$, the chain step and at most $6$ more. $\square$

The lesson for the general case: on the branch $\rho = 0$ the right chain centre is not a coordinate subspace of the given parameters. It is the strict transform of a component $\Sigma$ of the singular locus with nilpotent normal action, and $\Sigma$ must first be separated from the hypersurface $W = 0$ that it touches to order $2$.

### The order $d$ tie lemma

Lemma 5.3.9 uses only the linear part of the $f_v$ along the centre. The same proof works to any order, and for E-fields if the free coefficients vanish to one more order.

**Lemma 5.4.13 (the order $d$ tie lemma for E-fields).** Let $H = \sum_{i \le r}f_i\theta_{u_i} + \sum_{j \le s}g_j\partial_{w_j}$ be an E-field that is a multiple of $D_R$. Let $B \subseteq \{1, \dots, r\}$ with $|B| \ge 2$, let $d \ge 1$, and assume that $f_v \in (u_B)^d$ for all $v$ and $g_j \in (u_B)^{d+1}$ for all $j$. Let $\operatorname{in}(f_v) \in k[u_B]_d$ be the class of $f_v$ in $(u_B)^d/\mathfrak{m}(u_B)^d$. Blow up the invariant centre $V(u_B)$ along $\nu$, with chart $x = u_{i_0}$ and residue vector $\tau$, $\tau_{i_0} = 1$. Put $T = \{j \in B \setminus \{i_0\} : \tau_j \ne 0\}$, $\Phi_v = \operatorname{in}(f_v)(\tau)$ and
$$B_d(\tau) = \big(\tau_j\,\partial_k(\operatorname{in}(f_j) - \operatorname{in}(f_{i_0}))(\tau)\big)_{j, k \in T}.$$

1. $H = x^dH'$, where $H'$ is given by the formula of Lemma 5.3.9, part 2, with $\varphi_v = f_v/x^d$, plus the terms $(g_j/x^d)\partial_{w_j}$, and $g_j/x^d \in xR'$.
2. $H'$ is singular if and only if $\Phi_j = \Phi_{i_0}$ for all $j \in T$.
3. If $H'$ is singular, the eigenvalues of its linear part are $\Phi_{i_0}$, the numbers $\Phi_j - \Phi_{i_0}$ for $j \in B \setminus (T \cup \{i_0\})$, the numbers $\Phi_l$ for $l \notin B$, $0$ with multiplicity $s$, and the eigenvalues of $B_d(\tau)$.
4. So $D_{R'}$ is smooth or multiplicative unless $\Phi = 0$ and $B_d(\tau)$ is nilpotent.

Node: SG000000BR · Lean: none

Status: proved here, elementary. It holds for every valuation with residue field $k$. For $d = 1$ and $s = 0$ it is Lemma 5.3.9, with $\operatorname{in}(f_v) = (mu)_v$.

*Proof.* Write $f_v = \sum_{|\alpha| = d}u_B^\alpha h_{v\alpha}$ and $g_j = \sum_{|\beta| = d + 1}u_B^\beta k_{j\beta}$. With $u_a = xY_a$ for $a \in B$, $Y_{i_0} = 1$ and $Y_a = \tau_a + y_a$, we get $\varphi_v = \sum_\alpha Y^\alpha h_{v\alpha}$, $\varphi_v(0) = \Phi_v$, and $g_j/x^d = x\sum_\beta Y^\beta k_{j\beta} \in xR'$. The chain rule gives part 1 as in Lemma 5.3.9, because the $\partial_{w_j}$ do not change. Part 2 is Lemma 5.3.9, part 3, with $(m\tau)_v$ replaced by $\Phi_v$; the new coefficients $g_j/x^d$ vanish at the closed point. For part 3, order the parameters as $x$, the $w_j$, the $y_j$ with $j \in B \setminus (T \cup \{i_0\})$, the $u_l$ with $l \notin B$, and then the $y_j$ with $j \in T$. The span $U$ of all but the last group is stable under the linear part: $\bar x \mapsto \Phi_{i_0}\bar x$, $\bar w_j \mapsto \gamma_j\bar x$ with $\gamma_j = \sum_\beta\tau^\beta k_{j\beta}(0)$, $\bar y_j \mapsto (\Phi_j - \Phi_{i_0})\bar y_j$ and $\bar u_l \mapsto \Phi_l\bar u_l$. So the eigenvalues on $U$ are the listed ones and $s$ zeros. On the quotient, by part 2, the matrix is $(\tau_j\,\partial_{y_k}(\varphi_j - \varphi_{i_0})(0))_{j, k \in T}$, and $\partial_{y_k}\varphi_v(0) = \sum_\alpha\partial_k(Y^\alpha)(\tau)\,h_{v\alpha}(0) = \partial_k\operatorname{in}(f_v)(\tau)$, because $\partial_{y_k}h_{v\alpha} = x\,\partial h_{v\alpha}/\partial u_k$ vanishes at the closed point. Part 4 follows as in Lemma 5.3.9, part 5, with Lemma 5.3.4. $\square$

**Corollary 5.4.14.** In the situation of Lemma 5.4.13, the bad points of the blowup lie over the common zeros $\tau \in \mathbb{P}^{|B| - 1}(k)$ of the forms $\operatorname{in}(f_1), \dots, \operatorname{in}(f_r)$ at which $B_d(\tau)$ is nilpotent. In particular, if these forms have no common zero, one blowup of $V(u_B)$ ends $D$ along every $\nu$.

Node: SG000000BR · Lean: none

Status: proved here, from Lemma 5.4.13.

By the Euler relation $\sum_{k \in B}\tau_k\partial_k\operatorname{in}(f_v)(\tau) = d\operatorname{in}(f_v)(\tau)$, at a common zero we get $\sum_{k \in T}\tau_k\partial_k(\operatorname{in}f_j - \operatorname{in}f_{i_0})(\tau) = -\partial_{i_0}(\operatorname{in}f_j - \operatorname{in}f_{i_0})(\tau)$. So a bad point is a common zero of $r$ forms of degree $d$ with one more degeneracy. For $|B| = 2$ there are finitely many common zeros unless the forms have a common factor, and Lemma 5.4.6 is the case where the forms are monomials.

**Remark 5.4.15 (the gap for E-fields).** Lemma 5.4.13 needs $g_j \in (u_B)^{d+1}$. If a free coefficient lies only in $(u_B)^d$, then $g_j/x^d$ can have a nonzero value or a linear part in the $\bar w$, and the free directions enter the matrix. The natural centres are then $V(u_B, w_C)$, which are not monomial in the divisor, and one needs a Newton polyhedron for the pair (divisor part, free part). This problem contains the points with $e = 1$ that are not flag adapted. For example the point of Example 5.5.11 is an E-field for the divisor $x = 0$, and its free coefficient $D(w) = w(\cdots) - 2xc$ does not lie in $(x)^2$. So open case 3 of Section 5.3 (points with $e \ge 2$ that are not logarithmic fields) is not independent of open cases 1 and 2. The E-field problem is their common generalization. Every centre used in Sections 5.2 to 5.6 is invariant, and the chain and logarithmic centres are not dicritical, so along these procedures every point is an E-field for the exceptional divisor through it.

Status: proved here for the claims on the example and on the centres. The general problem is open. Computed evidence: the points with $e = 2$ that appear in the trees of this section (`c15.py`, `c16.py`, `c18.py` of note 43) were all ended by chain steps and logarithmic steps.

### The family of Sancho and Sanz

In characteristic $0$ the family of Sancho and Sanz is the model of a nilpotent point that ordinary blowups with centres in the singular locus do not make elementary along a suitable valuation [Pan06, Section 1.4]. In characteristic $p$ the $p$-closed members behave differently.

**Proposition 5.4.16 (the $p$-closed Sancho and Sanz fields).** Let $p \ge 3$ and consider, on $k[x, y, z]_{(x, y, z)}$ (with a fourth parameter $w$ and $X(w) = 0$ in dimension $4$), the field
$$X = x\,(a_0x\partial_x - \alpha y\partial_y - \beta z\partial_z) + xz\partial_y + (y - \lambda x)\partial_z, \qquad a_0, \alpha, \beta \in \mathbb{F}_p,\ \lambda \in \mathbb{F}_p^\times.$$

1. A point blowup in the chart $x$, followed by the translation to the singular point $(y/x, z/x) = (\lambda, (\alpha + a_0)\lambda)$, gives the same family with $(a_0, \alpha, \beta, \lambda) \mapsto (a_0, \alpha + a_0, \beta + a_0, \lambda(\alpha + a_0)(\beta + a_0))$. For $a_0 \ne 0$, $\lambda$ becomes $0$ after at most $p$ steps. The field $X_{\lambda = 0}$ admits a single chain step at the invariant curve $V(y, z)$ (Lemma 5.4.4). It is not flag adapted for any parameters.
2. If $a_0 = 0$ and $\beta = -\alpha$, then $X$ is $p$-closed. For $p = 5$ these are the only $p$-closed members. For $a_0 = 0$, $\alpha \ne 0$ the point is nilpotent of type $(2, 1)$, the linear chain centre $V(y - \lambda x, z - \alpha\lambda x)$ is not invariant, and part 1 gives $\lambda \mapsto -\alpha^2\lambda \ne 0$, so point blowups never end $X$ along the valuations that follow the curve $\Sigma$ of part 3. The point is not flag adapted, but in the parameters of part 3 the singular curve $\Sigma$ is an invariant chain centre, and the single chain step of Lemma 5.4.4 applies.
3. Let $a_0 = 0$ and $\beta = -\alpha$. Then $X(x) = 0$, and the singular locus contains the regular curve $\Sigma$: $y = \lambda x/(1 + \alpha^2x)$, $z = \alpha y$. In the parameters $x$, $\tilde y = y - \lambda x/(1 + \alpha^2x)$, $\tilde z = z - \alpha\lambda x/(1 + \alpha^2x)$,
$$X = x(-\alpha\tilde y + \tilde z)\,\partial_{\tilde y} + (\tilde y + \alpha x\tilde z)\,\partial_{\tilde z}.$$
The following $3$ blowups end $X$ along every $\nu$ centred at the origin with residue field $k$: the chain step at $\Sigma = V(\tilde z, \tilde y)$; in the chart $\tilde z$ (with $\tilde y = \tilde zu$) the chain step at $V(u, x)$; in the chart $u$ (with $x = ut$) the blowup of $V(u, t)$.

Node: SG000000BR · Lean: none

Status: parts 1 and 3 are proved here. In part 2, the $p$-closedness of the members with $a_0 = 0$, $\beta = -\alpha$ is proved here for every $p \ge 3$. The claim that there are no other $p$-closed members is a complete enumeration of all $5^4$ parameter values at $p = 5$ by `c28.py` (note 43), which proves it for $p = 5$ only; for other $p$ it is open. The rest of part 2 is proved here. In parts 1 and 2 the phrase "admits a single chain step" replaces the phrase "flag adapted" of note 43; this is fix F7 of note 43a. The formula of part 1 is the computation of Rebelo and Reis [RR23, proof of Proposition 4.2] with $a_0$ kept general; we did not check the citation.

*Proof.* 1. In the chart $x$, with $y = xu$ and $z = xv$, we get $X(x) = a_0x^2$, $X(u) = x(v - (\alpha + a_0)u)$ and $X(v) = u - \lambda - (\beta + a_0)xv$. The translation $u = \lambda + u'$, $v = (\alpha + a_0)\lambda + v'$ gives the family with the new parameters. For $a_0 \ne 0$ the factors $\alpha + ja_0$, $j = 1, \dots, p$, run through all of $\mathbb{F}_p$, so one of them is $0$. For $\lambda = 0$: $X(x) = a_0x^2$, $X(y) = x(z - \alpha y)$ and $X(z) = y - \beta xz$. So $L(\bar z) = \bar y$, $L(\bar y) = 0$, the curve $V(y, z)$ is invariant, and Lemma 5.4.4 applies to $(z, y)$. The flag condition needs a tail with an invariant hypersurface. The tail has the linear part $\bar y$, because $L(\bar x) = 0$ and the image of $L$ is spanned by $\bar y$. So the tail is $y + q + (\text{order} \ge 3)$ with $q$ quadratic, and the part of degree $2$ of $X(y + q)$ is $xz + y\,\partial_zq$. This is not a multiple of $y$, because $xz$ is not. So $X_{\lambda = 0}$ is not flag adapted.

2. Assume $a_0 = 0$, $\beta = -\alpha$. In the parameters of part 3 the field acts on $(\tilde y, \tilde z)$ by the matrix $N(x) = \begin{pmatrix} -\alpha x & x \\ 1 & \alpha x \end{pmatrix}$ over $k[[x]]$, and $X(x) = 0$. Then $N(x)^2 = (x + \alpha^2x^2)\,I$, so $N(x)^p = (x + \alpha^2x^2)^{(p - 1)/2}N(x)$, and $X^p = (x + \alpha^2x^2)^{(p - 1)/2}X$. So $X$ is $p$-closed. The other claims follow from part 1 with $a_0 = 0$: the map is $\lambda \mapsto \lambda\alpha(-\alpha)$, and the linear part at the origin maps $\bar z \mapsto \bar y - \lambda\bar x$ and $\bar y \mapsto 0$, $\bar x \mapsto 0$; the curve $V(y - \lambda x, z - \alpha\lambda x)$ is not invariant, because $X(y - \lambda x) = x(z - \alpha y)$ vanishes on it, but $X(z - \alpha\lambda x) = y - \lambda x + \alpha xz$ restricts to $\alpha^2\lambda x^2 \ne 0$ on it. The point is not flag adapted by the argument of part 1, applied to $\tilde y, \tilde z$: $X(\tilde y) = x(\tilde z - \alpha\tilde y) \notin (\tilde y)$, and the degree $2$ part $x\tilde z$ is not a multiple of $\tilde y$.

3. The singular locus is cut out by $x(z - \alpha y)$ and $\alpha xz + y - \lambda x$. On $z = \alpha y$ the second gives $y(1 + \alpha^2x) = \lambda x$. The identities $z_\Sigma = \alpha y_\Sigma$ and $\alpha xz_\Sigma + y_\Sigma - \lambda x = 0$ remove the constant terms, and since $X(x) = 0$ the shift by functions of $x$ does not change the form of the field. Lemma 5.4.4 applies to $(\tilde z, \tilde y)$, and the result is smooth unless $\nu(\tilde y) > \nu(\tilde z)$. In the chart $\tilde z$, with $\tilde y = \tilde zu$:
$$X(x) = 0, \qquad X(u) = x - 2\alpha xu - u^2, \qquad X(\tilde z) = \tilde z(u + \alpha x).$$
This field is flag adapted, with the chain $u \mapsto x$ and the singleton $\tilde z$: $X(x) = 0$, $X(u) \in (u, x)$, $X(\tilde z) \in (\tilde z)$. By Theorem 5.3.7 the blowup of $V(u, x)$ is smooth unless $\nu(x) > \nu(u)$, and in the chart $u$, with $x = ut$, it gives the logarithmic field
$$f_u = t - u - 2\alpha ut, \qquad f_t = -f_u, \qquad f_{\tilde z} = u(1 + \alpha t),$$
because $X(u) = u(t - 2\alpha ut - u)$ and $X(t) = (X(x) - tX(u))/u = -tf_u$. Since $f_{\tilde z} = u \cdot (\text{unit})$ and then $f_u \equiv t \bmod u$, the ideal is $F = (u, t)$. The linear part matrix has the rows $(-1, 1, 0)$, $(1, -1, 0)$ and $(1, 0, 0)$ in the columns $u, t, \tilde z$, so $\ker m = ke_{\tilde z} = k^S$. Corollary 5.3.10, part 1, ends $D$ with the blowup of $V(u, t)$. $\square$

For $a_0 \ne 0$ the singular locus is $V(x, y)$: $x \cdot a_0x = 0$ forces $x = 0$, and then $X(z) = y$ forces $y = 0$. Its conormal space does not contain the chain top $\bar z$, so it is not a chain centre. In the $p$-closed members the singular curve $\Sigma$ is a chain centre. Whether this is the whole reason for the difference with characteristic $0$ is open. The mechanism is the one of Theorem 5.4.11: the right centre is a component of the singular locus, after a change of parameters that makes it a coordinate subspace.

### Exercises

1. Prove Lemma 5.4.4 from Theorem 5.2.22, part 2, and compare with the direct proof.
2. In Theorem 5.4.7, compute the transform in the chart $z_2$ of step 1 and check that it is smooth at every point.
3. Check the formula $D_3(w) = -u_1w(4w + w^2 - 2)$ in the proof of Proposition 5.4.8, part 3.
4. In Theorem 5.4.9, part 1, compute the field $H$ in the chart $t$ of the blowup of $C_3$, and find the eigenvalues of its linear part.
5. Show that the logarithmic field of Theorem 5.4.11, part 2.1, satisfies the hypothesis of Lemma 5.4.6 after the toric change, and write the two blowups.
6. In Proposition 5.4.16, part 2, compute $N(x)^2$, and deduce the multiplier of $X^p$.
7. For the logarithmic field $G$ of Remark 5.4.3, compute the linear part matrix $m$ and its kernel, and check that $e(G) = 2$.

### What this section does not prove

- It does not prove Conjecture 5.2.11 in general. It ends two families of points that are not flag adapted: the cusp and Example 5.3.19, and the $p$-closed Sancho and Sanz fields.
- It does not give a general procedure for points that are not flag adapted. In each example the right centre is found from the structure of the field.
- It does not solve the E-field problem of Remark 5.4.15.
- It gives no Lean proof.

### Status

- Definition 5.4.1 is a definition.
- Lemmas 5.4.2, 5.4.4, 5.4.6 and 5.4.13, Corollary 5.4.14 and Remark 5.4.5 are proved here, elementary.
- Theorem 5.4.7 is proved here, with the computed check `c1.py`.
- Proposition 5.4.8 and Theorem 5.4.9 are proved here. The $p$-closedness and the claims on bad points in Theorem 5.4.9 are also exact computations (`r3.py`), which prove them.
- Lemma 5.4.10 is proved here; parts 1 and 4 are also exact identities (`r3.py`).
- Theorem 5.4.11 is proved here, except that the last logarithmic step of part 2.3 rests on our hand computation and on `c19.py`, and was not independently checked by the referee. Corollary 5.4.12 depends on it.
- Proposition 5.4.16 is proved here, except the claim that $a_0 = 0$, $\beta = -\alpha$ are the only $p$-closed members, which is a complete enumeration at $p = 5$ (`c28.py`) and open for other $p$.
- Remark 5.4.3 is proved here for the example and is a citation for the definition of [CRS14]. Remark 5.4.15 states an open problem.

### Notes and references

- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: Nakayama's lemma, and the facts on regular local rings of the Setting of Section 5.2.
- [Pos24] Q. Posva, arXiv:2405.05735, version 2 (2025). Used: only in the comparison of Section 5.6. See Theorem 3.6.1 for the scope of its results.
- [CRS14] F. Cano, C. Roche, M. Spivakovsky, Reduction of singularities of three-dimensional line foliations, RACSAM 108 (2014), arXiv:1009.1348. Used: the notion of a log-elementary point in Remark 5.4.3.
- [Pan06] D. Panazzolo, Resolution of singularities of real-analytic vector fields in dimension three, Acta Math. 197 (2006). Used: the family of Sancho and Sanz, Section 1.4 of that paper.
- [RR23] J. Rebelo, H. Reis, arXiv:2301.05534. Used: the chart formula of Proposition 5.4.16, part 1. Citation not checked.
- The results of this section come from research note 43 of the programme (Sections 1, 2, 3, 6 and 7.3), with the corrections of its referee report (note 43a). The report found no wrong result. It added the hypothesis of $p$-closedness to Lemma 5.4.6 (fix F1), replaced "flag adapted" by "admits a single chain step" for the Sancho and Sanz points (fix F7), gave the direct proof of Lemma 5.4.4, and noted that the last step of Theorem 5.4.11, part 2.3, was not independently redone.
- The scripts `c1.py` to `c19.py` and `c28.py` of note 43 and the scripts `lib.py` and `r1.py` to `r3.py` of note 43a are pure Python 3. They are kept in the working folders `g52c` and `ref43` of the project and are not in a repository at the time of writing.
