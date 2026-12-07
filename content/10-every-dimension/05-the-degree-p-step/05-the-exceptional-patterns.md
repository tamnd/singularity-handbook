---
title: "The exceptional patterns of type (4)"
nodes: [SG000000BR, SG000000A7]
sources: [Mat, Jac]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The exceptional patterns of type (4)

Theorem 5.3.16 ends every flag adapted field of Jordan type $(4)$ along every valuation with residue field $k$, except possibly at one tie point, and only if the data $(K, c)$ of the field satisfy one of three residue patterns: case 1 ($K \equiv -1$), case 2 ($K \equiv -1/2$) and case 3 ($K \equiv -1/3$) modulo $p$. The research notes call these patterns (i), (ii) and (iii). This section studies the tie point. It is part of item G5.2-9 of the plan (tamnd/singularity-handbook#1399) and answers part of open case 1 of Section 5.3 (tamnd/singularity-handbook#1301). The main results are these.

1. At the tie point, the restriction of the transform to the exceptional divisor is a universal quadratic field $P_{K,t}$ that depends only on $K \bmod p$ and on the residue vector $t$ (Proposition 5.5.1).
2. Case 3 never occurs for a $p$-closed field, for every $p \ge 5$ (Theorem 5.5.3). For $p \ge 7$ an argument on the exceptional divisor alone suffices (Proposition 5.5.2). For $p = 5$ the field $P_{K,t}$ is $p$-closed in case 3, and the proof uses the eigenvalue of the normal direction along a line of zeros of $P_{K,t}$.
3. In case 1 the tie point drops to Jordan type $(2, 1, 1)$, and in case 2 to type $(3, 1)$ (Corollary 5.5.5). In the pure family $D(z_i) = z_{i+1} + c_iz_1^Kz_i$ the tie point is flag adapted (Proposition 5.5.6).
4. For the perturbed case 1 family $D_d$ at $p = 5$, $K = 4$, the tie field is known exactly (Proposition 5.5.7), and one blowup of a line in its singular locus ends it (Theorem 5.5.8). So every $p$-closed member of the family ends along every valuation centred at the origin with residue field $k$, after at most $8$ blowups if $d \ne 0$ and at most $9$ if $d = 0$ (Corollary 5.5.9).
5. A member of this family that is not flag adapted, on which point blowups along a curve never end, and a second route to its resolution (Examples 5.5.11 and 5.5.12).

As in Section 5.4, a claim is proved here, open, or computed. The scripts of research notes 43 and 46 and of their referee reports (notes 43a and 46a) are not in a repository at the time of writing. An exact identity over a finite field, a Groebner basis with the residues as symbols, and a complete enumeration of a finite set prove what they compute. Other runs are evidence only. We did not run Lean for this section.

### Setting

We keep the Setting of Section 5.3 and the notation of Theorem 5.3.16. So $p \ge 5$, $D_R$ is flag adapted of type $(4)$ with the chain $z_1, \dots, z_4$, and $D_R(z_i) = \sum_{k \ge i}a_{ik}z_k$. The series $\psi_i \in k[[u_1]]$ is the image of $a_{ii}$ modulo $(z_2, z_3, z_4)$, $K = \min_i\operatorname{ord}\psi_i < \infty$, and $c_i$ is the coefficient of $u_1^K$ in $\psi_i$. The valuation $\nu$ follows the chain sequence to the logarithmic field $G$ of Lemma 5.3.15, and then $q = K - 1$ toric point blowups in the chart $u_1$. After them the field is the logarithmic field $\sum_vf^{(q)}_v\theta_v$ in the parameters $x = u_1$ and $Y_w = u_w/x^q$ for $w = 2, 3, 4$, with the linear part matrix $m^{(q)} = [\,E^qd^{(K)} \mid M\,]$, where $M = E^qM_A$. We assume $c_4 = 0$. Then $t = (t_2, t_3, t_4) = (-c_1, -c_2, -c_3)$ satisfies $m^{(q)}(1, t) = 0$, and the tie point of the next point blowup is the point $Y_w = x(t_w + y_w)$, $y_w = 0$, in the chart $x$. The matrix $C_K$ of the proof of Theorem 5.3.16 has row $w$ equal to row $w$ of $M$ minus row $1$ of $M$:
$$C_K = \begin{pmatrix} -1 - K & 1 & 0 \\ -K & -1 & 1 \\ -K & 0 & -1 \end{pmatrix}.$$
We write $A$ for the completion of the local ring at the tie point, with the parameters $x, y_2, y_3, y_4$, and $H$ for the field $D/x$ there. The valuation can have any rank, with residue field $k$.

### The universal tie field

**Proposition 5.5.1 (the universal tie field).** In the Setting, put $\varphi_v = f^{(q)}_v/x$. Then:

1. $\varphi_v \in A$ and $\varphi_v \equiv (My)_v \bmod x$, where $y = (y_2, y_3, y_4)$;
2. the transform at the tie point is $xH$ with
$$H(x) = x\varphi_1, \qquad H(y_w) = (t_w + y_w)(\varphi_w - \varphi_1) \quad (w = 2, 3, 4),$$
so $H(x) \in x\,\mathfrak{m}_A$ and
$$H \equiv P_{K,t} := \sum_{w = 2}^4 (t_w + y_w)\,(C_Ky)_w\,\partial_{y_w} \pmod{x};$$
3. $H$ is a multiple of the saturation $D_A$, and $H^p = gH$ with $g \in A$. So $P_{K,t}^p = \bar gP_{K,t}$ with $\bar g = g \bmod x \in k[[y]]$.

So the restriction of $H$ to the invariant exceptional divisor $x = 0$ depends only on $K \bmod p$ and $t$, and not on the terms of $D_R$ of higher order.

Node: SG000000BR · Lean: none

Status: proved here. Computed check: `c21.py` (note 43) compares $P_{K,t}$ with the actual blowups; `r1.py` (note 43a) recomputes the tie field of Example 5.5.11 and finds $P_{4, (4, 0, 0)}$ modulo $x$.

*Proof.* 1. Every $f^{(q)}_v$ is a power series in $x, Y$ without constant term, with the linear part $(m^{(q)}(x, Y))_v$. Under $Y = x(t + y)$ a monomial $x^aY^b$ becomes $x^{a + |b|}(t + y)^b$. So the part of degree $d$ in $(x, Y)$ becomes $x^d$ times a power series in $y$, and the linear part becomes $x\,(m^{(q)}(1, t + y))_v = x\,(My)_v$, because $m^{(q)}(1, t) = 0$. Hence $f^{(q)}_v = x\varphi_v$ with $\varphi_v \equiv (My)_v \bmod x$.

2. This is Lemma 5.3.9, part 2, with $B$ equal to all indices, $i_0 = 1$ and $\tau = (1, t)$. Since $(My)_1$ has no constant term, $\varphi_1 \in \mathfrak{m}_A$. Modulo $x$, $\varphi_w - \varphi_1 \equiv (My)_w - (My)_1 = (C_Ky)_w$.

3. The field $H$ is a derivation of $A$, so $H = hD_A$ with $h \in A$. Hochschild's formula [Jac] gives $(hD_A)^p = h^pD_A^p + (hD_A)^{p-1}(h)\,D_A$. Here $D_A^p = c'D_A$, and $(hD_A)^{j}(h) \in hA$ for $j \ge 1$, because $hD_A$ maps $hA$ into $hA$. So $H^p = gH$ with $g = h^{p-1}c' + (hD_A)^{p-1}(h)/h \in A$. Since $H(x) \in xA$, the field $H$ induces $P_{K,t}$ on $A/xA = k[[y]]$, and $H^p$ induces $P_{K,t}^p$. $\square$

### Case 3

In case 3 we have $3K + 1 \equiv 0$, $t_2t_3t_4 \ne 0$, $t_4 = -(1 + K)t_2 - t_3$ and $4t_2^2 + 9t_2t_3 + 9t_3^2 = 0$. With $K = -1/3$ the matrix $C_K$ has the diagonal $(-\frac23, -1, -1)$, the principal $2 \times 2$ minors $\frac13$, $\frac23$ and $1$, and $\det C_K = -1 - 3K = 0$. Its rank is $2$, and its kernel is spanned by $\kappa = (3, 2, 1)$. For $v \in k^3$ write $e_1(v)$ and $e_2(v)$ for the first two coefficients of the characteristic polynomial of $\operatorname{diag}(v)C_K$, so that
$$e_1(v) = -\tfrac23v_2 - v_3 - v_4, \qquad e_2(v) = \tfrac13v_2v_3 + \tfrac23v_2v_4 + v_3v_4.$$
Since $\operatorname{diag}(t)C_K$ is nilpotent, $e_1(t) = e_2(t) = 0$. So for $s \in k$,
$$e_1(t + s\kappa) = s\,e_1(\kappa) = -5s, \qquad e_2(t + s\kappa) = Bs + 6s^2, \qquad B = \tfrac43t_2 + 2t_3 + 4t_4 = -\tfrac43t_2 - 2t_3,$$
and $\det(\operatorname{diag}(t + s\kappa)C_K) = 0$. If $B = 0$, then $t_3 = -\frac23t_2$ and $4t_2^2 + 9t_2t_3 + 9t_3^2 = 2t_2^2 \ne 0$, a contradiction. So $B \ne 0$. This uses $p \ne 2, 3$ and $t_2 \ne 0$.

**Proposition 5.5.2 (case 3 is impossible for $p \ge 7$).** Let $p \ge 7$. If $D_R$ is $p$-closed, case 3 of Theorem 5.3.16 does not occur.

Node: SG000000BR · Lean: none

Status: proved here. Computed check: `c22.py` (note 43) finds that $P_{K,t}$ is not $p$-closed for all case 3 vectors over $\mathbb{F}_p$ for $p = 7, 11, 13, 23, 29, 37, 43$, while the case 1 and case 2 fields $P_{K,t}$ are $p$-closed for all $p$ tested ($5 \le p \le 43$).

*Proof.* Write $P = P_{K,t}$. It has polynomial coefficients, and by Proposition 5.5.1 the identities $P^p(y_i)P(y_j) = P^p(y_j)P(y_i)$ hold in $k[[y]]$, so they hold in $k[y]$. The three coefficients $(t_w + y_w)(C_Ky)_w$ have no common factor in $k[y]$: the three linear forms $(C_Ky)_w$ are pairwise independent, and each factor $t_w + y_w$ is irreducible, not homogeneous, and occurs in one coefficient only. So $\bar g = P^p(y_i)/P(y_i)$ does not depend on $i$ and lies in $k[y]$, and $P^p = \bar gP$ on $k[y]$.

The field $P$ vanishes on the line $\ell = \{y = s\kappa : s \in k\}$, because $C_K\kappa = 0$. At the point $y_0 = s\kappa$ its linear part is $L_s = \operatorname{diag}(t + s\kappa)C_K$. The linear part of a composite of fields that vanish at $y_0$ is the composite of the linear parts, so $L_s^p = \bar g(y_0)L_s$. Let $s \ne 0$. If $\bar g(y_0) = 0$, then $L_s$ is nilpotent, but its trace is $e_1 = -5s \ne 0$ because $p \ne 5$. So $\bar g(y_0) \ne 0$, $L_s$ is semisimple, and its nonzero eigenvalues $\lambda$ satisfy $\lambda^{p-1} = \bar g(y_0)$. So the ratio of two nonzero eigenvalues lies in $\mathbb{F}_p^\times$. The eigenvalues of $L_s$ are $0, \lambda_1, \lambda_2$ with $\lambda_1 + \lambda_2 = -5s$ and $\lambda_1\lambda_2 = s(B + 6s)$. For the $s \ne 0$ with $B + 6s \ne 0$ both $\lambda_i$ are nonzero, $\lambda_2 = \zeta\lambda_1$ with $\zeta \in \mathbb{F}_p^\times$, and
$$\frac{e_1^2}{e_2} = \frac{(1 + \zeta)^2}{\zeta} \in \mathbb{F}_p.$$
But $e_1^2/e_2 = 25s/(B + 6s)$ is a nonconstant rational function of $s$, because $B \ne 0$, so it takes infinitely many values on $k$. This is a contradiction. $\square$

For $p = 5$ we have $e_1(\kappa) = -5 = 0$, the eigenvalues along $\ell$ are $0, \pm\mu$, and the argument gives nothing. In fact $P_{K,t}$ is $p$-closed in this case: for $K \equiv 3$ and $t = \lambda(1, \omega, 1 - \omega)$ with $\omega^2 + \omega + 1 = 0$, the identity $P^5 \wedge P = 0$ holds over $\mathbb{F}_{25}$ for both roots $\omega$. The script `c25.py` (note 43) computes this exactly, and this computation proves it. So the restriction to the exceptional divisor cannot exclude case 3 at $p = 5$. The next theorem uses the normal direction $x$.

**Theorem 5.5.3 (case 3 is impossible for all $p \ge 5$).** Let $p \ge 5$. If $D_R$ is $p$-closed, case 3 of Theorem 5.3.16 does not occur.

Node: SG000000BR · Lean: none

Status: proved here, for every $p \ge 5$. The proof uses $p \ne 3$ twice (the entry $\frac13$ of $C_K$, and $3s \ne 0$) and $p \ne 2$ once ($B \ne 0$). Computed checks: `o2.py` (note 46) verifies over $\mathbb{F}_{25}[s]$ for both roots $\omega$ that $\operatorname{tr}A_s = 0$, $\det A_s = 0$, $e_2(A_s) = Bs + s^2$ with $B = 2(1 - \omega)$, and $s^4 - e_2^2 = -B^2s^2 - 2Bs^3$; on $6$ flag adapted fields with case 3 data (not $p$-closed) it also checks the structure of $H$ used in step 3. The script `r4_o2.py` (note 46a) checks on $6$ such fields with extra quadratic terms that the linear part of $H$ at each of the $25$ points of $\ell$ over $\mathbb{F}_{25}$ has the characteristic polynomial $T(T - 3s)(T^2 + Bs + s^2)$. These checks are evidence; the proof is by hand.

*Proof.* Let $r_1 = y_2 - 3y_4$ and $r_2 = y_3 - 2y_4$, the linear forms that vanish on $\kappa$ in a basis, and let $I = (x, r_1, r_2) \subset A$. Then $(x, r_1, r_2, y_4)$ is a regular system of parameters, $A/I \cong k[[s]]$ with $s = y_4$, and $V(I)$ is the line $\ell = \{x = 0,\ y = s\kappa\}$.

Step 1: $H^p = gH$ with $g \in A$. This is Proposition 5.5.1, part 3. Also $H$ is saturated: by Proposition 5.5.1 the linear part $L$ of $H$ satisfies $L(\bar y_w) = t_w(C_K\bar y)_w + \beta_w\bar x$ with $\beta_w \in k$. Since $t_2t_3t_4 \ne 0$ and $C_K$ has rank $2$, the matrix $\operatorname{diag}(t)C_K$ has rank $2$, so $L$ has rank at least $2$. A field $hD''$ with $h \in \mathfrak{m}_A$ has a linear part of rank at most $1$, because its image lies in $k\bar h$. So $H$ is not of this form, and $H$ is saturated.

Step 2: the conormal action. By Proposition 5.5.1, $H(x) = x\varphi_1 \in I$ and $H(y_w) = (t_w + y_w)(C_Ky)_w + xQ_w$ with $Q_w \in A$. Each $(C_Ky)_w$ is a linear form that vanishes on $\kappa$, so it lies in $I$. Hence $H(A) \subseteq I$, and in particular $H(I) \subseteq I$ and $H(I^2) \subseteq I^2$. So $H$ induces a map $\Lambda$ of $I/I^2$, which is a free $k[[s]]$-module with the basis $\bar x, \bar r_1, \bar r_2$. The map $\Lambda$ is $k[[s]]$-linear: for $a \in A$ and $f \in I$, $H(af) = aH(f) + fH(a)$, and $fH(a) \in I^2$ because $H(a) \in I$. From $H^p = gH$ we get $\Lambda^p = \bar g\Lambda$ with $\bar g = g \bmod I \in k[[s]]$.

Step 3: the matrix of $\Lambda$. Row $1$ of $M = E^qM_A$ is row $1$ of $M_A$, which is $(1, 0, 0)$ by Lemma 5.3.15. So $\varphi_1 \equiv y_2 \bmod x$ by Proposition 5.5.1, part 1, and $y_2 \equiv 3s \bmod I$. Hence $\Lambda(\bar x) = (\varphi_1 \bmod I)\,\bar x = 3s\,\bar x$. For a linear form $r = \rho\cdot y$ with $\rho\kappa = 0$, the class of $H(r) = \sum_w\rho_wH(y_w)$ is, modulo $k[[s]]\bar x$, the class of $\sum_w\rho_w(t_w + s\kappa_w)(C_Ky)_w = (\rho A_s)\cdot y$, where $A_s = \operatorname{diag}(t + s\kappa)C_K$. The space of row vectors $\rho$ with $\rho\kappa = 0$ is stable under $\rho \mapsto \rho A_s$, because $A_s\kappa = 0$, and the action on the quotient by this space is $0$. So the characteristic polynomial of $\Lambda$ is
$$(T - 3s)\,\frac{\chi_{A_s}(T)}{T} = (T - 3s)\,(T^2 - e_1T + e_2), \qquad e_1 = -5s, \quad e_2 = Bs + 6s^2.$$
Over an algebraic closure $\Omega$ of $k((s))$ let $\lambda_1, \lambda_2$ be the roots of the second factor, so $\lambda_1\lambda_2 = Bs + 6s^2$.

Step 4. Triangularize $\Lambda$ over $\Omega$. The diagonal entries of $\Lambda^p - \bar g\Lambda = 0$ give $\mu^p = \bar g\mu$ for every eigenvalue $\mu$. The eigenvalue $3s$ is not $0$, because $p \ne 3$. So $\bar g = (3s)^{p-1} \ne 0$. Every nonzero eigenvalue then satisfies $(\mu/3s)^{p-1} = 1$, and the roots of $X^{p-1} - 1$ in a field of characteristic $p$ are the elements of $\mathbb{F}_p^\times$. So $\lambda_1, \lambda_2 \in \mathbb{F}_p\cdot 3s$, with $0$ allowed, and $\lambda_1\lambda_2 \in \mathbb{F}_p\,s^2$. Comparing with $Bs + 6s^2$, the coefficient of $s$ gives $B = 0$. This contradicts $B \ne 0$. $\square$

The eigenvalue $3s$ of the normal direction does not depend on the terms of $D_R$ of higher order. It comes from row $1$ of $M_A$. For $p = 5$ the numbers are: $\frac13 = 2$, $B = 2(t_2 - t_3) = 2\lambda(1 - \omega)$, $e_1 = 0$, $e_2 = Bs + s^2$, and the contradiction reads $s^4 = s^2(B + s)^2$, that is $-Bs^2(B + 2s) = 0$. The argument also gives a new proof of Proposition 5.5.2.

**Corollary 5.5.4 (only two patterns).** Let $D_R$ be $p$-closed and flag adapted of type $(4)$ with $p \ge 5$. In Theorem 5.3.16, part 2, the tie point can be bad only in case 1 or case 2.

Node: SG000000BR · Lean: none

Status: proved here, from Theorem 5.5.3.

### Cases 1 and 2: the type drops

**Corollary 5.5.5 (the type drops).** In case 1 the tie point is nilpotent of type $(2, 1, 1)$. In case 2 it is nilpotent of type $(3, 1)$.

Node: SG000000BR · Lean: none

Status: proved here. Research note 37 expected a drop to flag adapted points of type $(3, 1)$ in all cases. Case 1 drops to $(2, 1, 1)$, and Example 5.5.11 shows that the point need not be flag adapted.

*Proof.* By Proposition 5.5.1, $L(\bar x) = 0$, because $\varphi_1(0) = 0$, and $L(\bar y_w) = t_w(C_K\bar y)_w + \beta_w\bar x$ with $\beta_w \in k$, and $\beta_w = 0$ if $t_w = 0$ (then $H(y_w) = y_w(\varphi_w - \varphi_1)$ has no linear term). Case 1: $K \equiv -1$ and $t = (t_2, 0, 0)$ with $t_2 \ne 0$. Row $2$ of $C_K$ is $(0, 1, 0)$, so $L(\bar y_2) = t_2\bar y_3 + \beta_2\bar x \ne 0$ and $L(\bar x) = L(\bar y_3) = L(\bar y_4) = 0$. So $L$ has rank $1$ and $L^2 = 0$: type $(2, 1, 1)$. Case 2: $K \equiv -\frac12$ and $t = (t_2, -t_2/2, 0)$. Then $L(\bar y_2) = t_2(-\frac12\bar y_2 + \bar y_3) + \beta_2\bar x$, $L(\bar y_3) = t_3(\frac12\bar y_2 - \bar y_3 + \bar y_4) + \beta_3\bar x$ and $L(\bar y_4) = L(\bar x) = 0$. With $t_3 = -t_2/2$ a direct computation gives $L^2(\bar y_2) = -\frac{t_2^2}{2}\bar y_4 + t_2(\beta_3 - \frac{\beta_2}{2})\bar x \ne 0$. Since $\bar x, \bar y_4 \in \ker L$, the kernel has dimension at least $2$, and with $L^2 \ne 0$ the type is $(3, 1)$. $\square$

**Proposition 5.5.6 (the pure family).**

1. In case 1, $P_{K,t}$ is flag adapted for the chain $y_2 \mapsto y_3$ and the singleton $y_4$. In case 2, $P_{K,t}$ is flag adapted for the chain $y_2 \mapsto z_2 \mapsto y_4$ with $z_2 = t_3y_2 + t_2y_3$.
2. If $f^{(q)}$ is linear in $(x, Y)$, then $H = x(My)_1\partial_x + P_{K,t}$, and $H$ is flag adapted, with the extra singleton $x$. This holds for the family $D(z_i) = z_{i+1} + c_iz_1^Kz_i$ ($z_5 = 0$).

Node: SG000000BR · Lean: none

Status: proved here. Computed evidence: in this family, Theorem 5.3.7 followed by one logarithmic centre ends the tie point for $(p, K) = (5, 2)$ and $(7, 3)$ in case 2 (`t30.py` of note 37) and for $(5, 4)$, $c = (1, 0, 0, 0)$ in case 1 (`c10.py` of note 43). Corollary 5.5.9 gives a proof for the case 1 family at $(5, 4)$.

*Proof.* 1. Case 1: $P(y_2) = (t_2 + y_2)y_3 \in (y_2, y_3)$, $P(y_3) \in (y_3)$, $P(y_4) \in (y_4)$, and $L(\bar y_2) = t_2\bar y_3$. Case 2: $L(\bar y_2) = \bar z_2$ and $L(\bar z_2) = -\frac{t_2^2}{2}\bar y_4$, by the proof of Corollary 5.5.5 with $\beta = 0$. The flag conditions are $P(y_4) \in (y_4)$, which is clear, and $P(z_2) \in (z_2, y_4)$. Modulo $(z_2, y_4)$ we have $y_3 = y_2/2$, so $(C_Ky)_2 = -\frac12y_2 + y_3 = 0$ and $(C_Ky)_3 = \frac12y_2 - y_3 + y_4 = 0$. Hence $P(z_2) = t_3P(y_2) + t_2P(y_3) \in (z_2, y_4)$.

2. If $f^{(q)} = m^{(q)}(x, Y)$, then $\varphi_v = (My)_v$ exactly, so $H(x) = x(My)_1$ and $H(y_w) = (t_w + y_w)(C_Ky)_w$. In the family, $g_i = u_{i+1} + c_iu_1^K$ exactly, so $f$ and $f^{(q)} = E^q(M_AY + d^{(K)}x)$ are linear. $\square$

### The perturbed family of case 1

From now on $p = 5$ and $K = 4$. For $d = (d_1, \dots, d_4) \in k^4$ let $D_d$ be the field on $k[z_1, \dots, z_4]_{(z)}$ with
$$D_d(z_1) = z_2 + z_1^5 + d_1z_1^6, \qquad D_d(z_i) = z_{i+1} + d_iz_1^5z_i \quad (i = 2, 3, 4,\ z_5 = 0).$$
So $a_{ii} = c_iz_1^4 + d_iz_1^5$ with $c = (1, 0, 0, 0)$. The field is saturated, flag adapted of type $(4)$ (because $D_d(z_i) \in (z_i, z_{i+1})$), and it is in case 1 of Theorem 5.3.16 with $K = 4 \equiv -1$ and $t = (-1, 0, 0) = (4, 0, 0)$. At the tie point we use the parameters $(x, a, b, c) = (x, y_2, y_3, y_4)$.

**Proposition 5.5.7 (the tie field of the family).** At the tie point the field is, exactly,
$$H_\delta:\quad H(x) = x(a + \delta_1x), \quad H(a) = -(b + \delta_2x)(1 - a), \quad H(b) = b(c - b + a + \delta_3x), \quad H(c) = c(a - c + \delta_4x),$$
with $\delta = (d_1,\ d_2,\ d_1 - d_2 + d_3,\ d_1 - d_3 + d_4)$. The map $d \mapsto \delta$ is unitriangular, so $d \ne 0$ if and only if $\delta \ne 0$.

Node: SG000000BR · Lean: none

Status: proved here. Computed checks: `e4.py` (note 46) runs the actual blowups with $d_1, \dots, d_4$ as symbols and finds this field, and `e3.py` prints it by degree; it has no terms of degree $3$ or more. Since the $d_i$ are symbols, this is an identity over $k$, and the computation also proves it.

*Proof.* In the toric chart of the chain sequence $z_i = u_1\cdots u_i$, so $g_i = D_d(z_i)/z_i = u_{i+1} + c_iu_1^4 + d_iu_1^5$ exactly ($u_5 = 0$). By Theorem 5.3.7, part 3, $f_v = g_v - g_{v-1}$, so $f = M_Au' + c'u_1^4 + d'u_1^5$ with $u' = (u_2, u_3, u_4)$, $c'_v = c_v - c_{v-1}$ and $d'_v = d_v - d_{v-1}$ ($c_0 = d_0 = 0$). The rows of $M_A$ are $(1, 0, 0)$, $(-1, 1, 0)$, $(0, -1, 1)$ and $(0, 0, -1)$. After $q = 3$ toric steps, $f^{(3)} = x^{-3}E^3f = E^3(M_AY + c'x + d'x^2)$. The tie condition is $M_At + c' = 0$: indeed $M_At = (-1, 1, 0, 0) = -c'$. With $Y = x(t + y)$ we get $f^{(3)} = x\,E^3(M_Ay + d'x)$, so $\varphi_v = (E^3v)_v$ exactly, with $v = M_Ay + d'x$. Row $1$ of $E^3$ is row $1$, so $\varphi_1 = v_1 = a + d_1x$. For $w \ge 2$, row $w$ of $E^3v$ is $v_w - 3v_1$, so $\varphi_w - \varphi_1 = v_w - 4v_1 = v_w + v_1$ in $\mathbb{F}_5$. This gives $\varphi_2 - \varphi_1 = b + d_2x$, $\varphi_3 - \varphi_1 = c - b + a + (d_1 - d_2 + d_3)x$ and $\varphi_4 - \varphi_1 = a - c + (d_1 - d_3 + d_4)x$. With $t_2 + y_2 = a - 1$ and $t_3 = t_4 = 0$, Proposition 5.5.1, part 2, gives $H_\delta$. $\square$

The line $\Gamma_a = V(x, b, c)$, the $a$ axis, is a regular curve through the tie point. All four coefficients of $H_\delta$ lie in $I = (x, b, c)$, so $\Gamma_a$ lies in the singular locus of $H_\delta$ and $H_\delta(I) \subseteq I$. On the exceptional divisor $x = 0$ it is a line on which $P_{4,t}$ vanishes.

**Theorem 5.5.8 (one blowup of the $a$ axis).** Let $\delta \in k^4$ and assume that $H_\delta$ is $p$-closed. Blow up $\Gamma_a$. If $\delta \ne 0$, then every closed point over the tie point is smooth or multiplicative for the saturated transform. If $\delta = 0$, the only other point is the origin of the chart $x$, which is nilpotent of type $(3, 1)$.

Node: SG000000BR · Lean: none

Status: proved here, for all residues in $k$. Computed checks: `e4.py` (note 46) computes the three charts with $d$ as symbols; `r2_thm22.py` (note 46a, independent code) tests all $625$ values $\delta \in \mathbb{F}_5^4$ and $150$ random $\delta \in \mathbb{F}_{25}^4$, with all $651$ points over the origin of $\Gamma_a$ with residues in $\mathbb{F}_{25}$, and finds no bad point for $\delta \ne 0$. These checks agree with the proof and do not replace it.

*Proof.* The fibre over the tie point is a projective plane with the coordinates $[x : b : c]$. The chart $x$ covers the points with $x \ne 0$, the chart $b$ covers the remaining points $[0 : 1 : C_0]$, and the chart $c$ covers the point $[0 : 0 : 1]$. At a point over the tie point, $a = 0$. We use the saturation dichotomy of Lemma 5.3.4: if $H'$ is singular with a linear part that is not nilpotent, then the saturation of $H'$ is smooth or multiplicative; if in addition two coefficients of $H'$ have independent linear parts, then $H'$ is saturated, because a field $hD''$ with $h \in \mathfrak{m}$ has a linear part of rank at most $1$, and then $H'$ is multiplicative.

Chart $x$ ($b = xB$, $c = xC$). Here $H_\delta = xH'$ with
$$H'(x) = a + \delta_1x, \quad H'(a) = -(B + \delta_2)(1 - a), \quad H'(B) = B(C - B + \delta_3 - \delta_1), \quad H'(C) = C(\delta_4 - \delta_1 - C).$$
At a point $(0, 0, B_0, C_0)$, $H'(a)$ is a unit unless $B_0 = -\delta_2$, and then the point is smooth. Let $B_0 = -\delta_2$, and assume the point is singular, so $B_0(C_0 - B_0 + \delta_3 - \delta_1) = 0$ and $C_0(\delta_4 - \delta_1 - C_0) = 0$. With $\beta = B - B_0$ and $\gamma = C - C_0$, the linear part is
$$\bar x \mapsto \delta_1\bar x + \bar a, \quad \bar a \mapsto -\bar\beta, \quad \bar\beta \mapsto (C_0 - 2B_0 + \delta_3 - \delta_1)\bar\beta + B_0\bar\gamma, \quad \bar\gamma \mapsto (\delta_4 - \delta_1 - 2C_0)\bar\gamma.$$
In the order $(x, a, \beta, \gamma)$ each image involves only the same or later coordinates. So the matrix is triangular with the diagonal $(\delta_1, 0, C_0 - 2B_0 + \delta_3 - \delta_1, \delta_4 - \delta_1 - 2C_0)$. If it is nilpotent, then $\delta_1 = 0$, $C_0 = 2B_0 - \delta_3 = -2\delta_2 - \delta_3$ and $\delta_4 = 2C_0$. The condition on $B_0$ becomes $-\delta_2(-\delta_2) = \delta_2^2 = 0$, so $\delta_2 = 0$ and $C_0 = -\delta_3$. The condition on $C_0$ becomes $-\delta_3(\delta_4 - C_0) = -\delta_3 \cdot (-\delta_3) = \delta_3^2 = 0$. So $\delta_3 = 0$, $C_0 = 0$ and $\delta_4 = 0$. Hence for $\delta \ne 0$ the linear part is not nilpotent. The coefficients $H'(x)$ and $H'(a)$ have the independent linear parts $\bar a + \delta_1\bar x$ and $-\bar\beta$, so the point is multiplicative. For $\delta = 0$ the origin of the chart is the only exception, and there the linear part is $\bar x \mapsto \bar a \mapsto -\bar\beta \mapsto 0$, $\bar\gamma \mapsto 0$, of type $(3, 1)$.

Chart $b$ ($x = bX$, $c = bC$). Here
$$H'(X) = X(1 - C - (\delta_3 - \delta_1)X), \quad H'(a) = -(1 - a)(1 + \delta_2X), \quad H'(b) = a - b + bC + \delta_3Xb, \quad H'(C) = C(1 - 2C + (\delta_4 - \delta_3)X).$$
At the points with $X = 0$ and $a = 0$, $H'(a) = -1$ is a unit, so they are smooth.

Chart $c$ ($x = cX$, $b = cB$). Here
$$H'(X) = X(1 - (\delta_4 - \delta_1)X), \quad H'(a) = -(1 - a)(B + \delta_2X), \quad H'(B) = B(2 - B - (\delta_4 - \delta_3)X), \quad H'(c) = a - c + \delta_4Xc.$$
The only point not in the other charts is the origin. There the linear part is $\bar X \mapsto \bar X$, $\bar B \mapsto 2\bar B$, $\bar a \mapsto -\bar B - \delta_2\bar X$, $\bar c \mapsto \bar a - \bar c$, triangular in the order $(X, B, a, c)$ with the diagonal $(1, 2, 0, -1)$. It is not nilpotent, and $H'(X)$ and $H'(c)$ have the independent linear parts $\bar X$ and $\bar a - \bar c$. So the point is multiplicative. $\square$

**Corollary 5.5.9 (the family ends).** Let $d \in k^4$ with $D_d$ $p$-closed, and let $\nu$ be a valuation centred at the origin with residue field $k$, of any rank. Then $D_d$ ends along $\nu$ after blowups of regular invariant centres through the centre of $\nu$: at most $8$ if $d \ne 0$, and at most $9$ if $d = 0$.

1. If $d \ne 0$: the $3$ chain centres, the $4$ point blowups of Theorem 5.3.16, and, if $\nu$ passes through the tie point, the line $\Gamma_a$.
2. If $d = 0$: the same $7$ centres, then the chain centre $V(a, b)$ at the tie point, and the coordinate centre $V(a, u_2, c)$ with $u_2 = b/a$.

Node: SG000000BR · Lean: none

Status: proved here, for every valuation centred at the origin with residue field $k$. It rests on Theorems 5.3.7, 5.3.16 and 5.5.8 and on Proposition 5.5.7. The proof for $d = 0$ is the one of the referee report, note 46a; research note 46 had only the computed check `c10.py` for it. Computed checks: `e5.py` (note 46) and `r1_pclosed.py` (note 46a) find exactly $97$ vectors $d \in \mathbb{F}_5^4$ with $D_d$ $p$-closed; for each, `e5.py` finds the tie point as the only bad point of the $4$th point blowup and no bad point after the blowup of $\Gamma_a$ for $d \ne 0$. The script `r3_d0.py` (note 46a) follows the route of part 2 with residues in $\mathbb{F}_5$. These are evidence. Valuations whose centre on some blowup is not a closed point have a transcendental residue field, and the corollary does not cover them.

*Proof.* The field is flag adapted of type $(4)$. Theorem 5.3.7 ends every branch of the chain sequence except the toric chart of the flag, and Theorem 5.3.16, part 2, ends every branch of the $4$ point blowups except the tie point. The chain centres are invariant by Theorem 5.3.7, part 1, and the points blown up are singular points, so they are invariant. Since the residue field of $\nu$ is $k$, the centre of $\nu$ on each blowup is a closed point, and the residues lie in $k$.

Let $d \ne 0$. At the tie point the field is $H_\delta$ with $\delta \ne 0$ (Proposition 5.5.7). It is a multiple of the saturation and $p$-closed in the sense of Proposition 5.5.1, part 3. The line $\Gamma_a$ lies in the singular locus, so it is invariant. Theorem 5.5.8 ends every branch.

Let $d = 0$. Then $H_0(x) = xa$, $H_0(a) = -b(1 - a)$, $H_0(b) = b(c - b + a)$ and $H_0(c) = c(a - c)$. Put $z_1 = a$ and $z_2 = -b$. Then $H_0(z_1) = (1 - a)z_2$ with $1 - a$ a unit, $H_0(z_2) = z_2(c + z_2 + a)$ with $c + z_2 + a \in \mathfrak{m}$, $H_0(x) \in (x)$ and $H_0(c) \in (c)$. So $H_0$ is saturated (its linear part $\bar a \mapsto -\bar b$ is not $0$, and it is not of the form $hD''$ with $h \in \mathfrak{m}$, since $H_0(a)$ and $H_0(b)$ have no common factor), and it is flag adapted for the chain $z_1 \mapsto z_2$ and the singletons $x, c$, with $e = 1$ and a nilpotent linear part of type $(2, 1, 1)$. By Theorem 5.3.7 the blowup of $V(a, b)$ is smooth on every branch except the chart $a$ with residue $0$. There, with $u_2 = b/a$, the field is the logarithmic field with
$$f_x = a, \qquad f_a = (a - 1)u_2, \qquad f_{u_2} = a + c + u_2 - 2au_2, \qquad f_c = a - c.$$
Since $1 - a$ is a unit, $F = (a, u_2, c)$, a coordinate ideal $(u_A)$ with $A = \{a, u_2, c\}$. Corollary 5.3.10, part 1, ends every branch of the blowup of $V(a, u_2, c)$. $\square$

So the strong form of G5.2 (resolution by blowups of regular invariant centres along every valuation with residue field $k$) holds for the whole family $D_d$. No invariant repeats: after the blowup of $\Gamma_a$ every point over the tie point is already smooth or multiplicative.

**Remark 5.5.10 (the $p$-closed vectors).** The scans `e5.py` and `r1_pclosed.py` show that the $97$ vectors $d \in \mathbb{F}_5^4$ with $D_d$ $p$-closed are $d = 0$ and the $96 = 4 \cdot 4 \cdot 3 \cdot 2$ vectors with $d_1 \ne 0$ and $d_1, d_2, d_3, d_4$ pairwise distinct. This is a complete enumeration of a finite set, so it is proved for $d \in \mathbb{F}_5^4$. Lemma 5.7.1 proves this description for every $p \ge 5$ and every $k$: the $p$-closed $d \in k^4$ are $d = 0$ and the $d$ with $d_1 \ne 0$ and $d_1, \dots, d_4$ pairwise distinct in $d_1\mathbb{F}_p$. For $p = 2, 3$ no $D_d$ is $p$-closed. Corollary 5.5.9 does not need this description.

Status: computed, by a complete enumeration of $\mathbb{F}_5^4$; proved for every $p$ and $k$ in Lemma 5.7.1.

### A tie point that is not flag adapted

The next example is the member $d = (1, 2, 0, 3)$ of the family. Before Corollary 5.5.9 it was the main example of a point that is not flag adapted inside the logarithmic half.

**Example 5.5.11 (a case 1 tie point that is not flag adapted).** Let $p = 5$ and $d = (1, 2, 0, 3)$, so $\delta = (1, 2, 4, 4)$. With $w = b + 2x$ the tie field is
$$D(x) = x(a + x), \quad D(a) = -w(1 - a), \quad D(w) = w(c - w + 3x + a) - 2xc, \quad D(c) = c(a - c - x).$$
It is $p$-closed and nilpotent of type $(2, 1, 1)$, with $L(\bar a) = -\bar w$. The hypersurfaces $x = 0$, $b = 0$ and $c = 0$ are invariant, and so are the curves $\Gamma = V(a, w, c)$ and $V(a, w, x)$.

1. No single chain step is possible, for any formal parameters. So the field is not flag adapted.
2. Point blowups along $\Gamma$ never end: the sequence of point blowups at the points where the strict transform of $\Gamma$ meets the exceptional divisor gives, at every step, a point of type $(2, 1, 1)$ that is not flag adapted, with the same obstruction $-2xc$.

Node: SG000000BR · Lean: none

Status: proved here. The $p$-closedness is an exact identity over $\mathbb{F}_5$; `r1.py` (note 43a) recomputes the field from the blowups and checks it exactly, and this proves it. Computed check: `c23.py` (note 43).

*Proof.* The formula for $D(w)$ is $D(b) + 2D(x)$ with $b = w - 2x$.

1. The kernel of $L$ is spanned by $\bar x, \bar w, \bar c$. A single chain step needs parameters $z_1, z_2$ with $L(\bar z_1) = \bar z_2$, $L(\bar z_2) = 0$ and $V(z_1, z_2)$ invariant. Then $\bar z_1 = \mu\bar a + (\text{kernel})$ with $\mu \ne 0$ and $\bar z_2 = -\mu\bar w$. So $S = V(z_1, z_2)$ is a regular surface germ with the conormal space spanned by $\bar a + \gamma\bar x + \epsilon\bar c$ and $\bar w$, that is, a graph $a = A(x, c)$, $w = W(x, c)$ with $W \in (x, c)^2$. On $S$ we have $\dot x = x(A + x)$ and $\dot c = c(A - c - x)$, both of order at least $2$, so $\dot W = W_x\dot x + W_c\dot c$ has order at least $3$. Invariance of $S$ needs $D(w)|_S = \dot W$, that is $W(c - W + 3x + A) - 2xc = \dot W$. The part of degree $2$ of the left side is $-2xc \ne 0$, and the right side has order at least $3$. This is a contradiction.

2. In the chart $x$ of the point blowup with residue $0$ ($a = xa'$, $w = xw'$, $c = xc'$), which contains the point of the strict transform of $\Gamma$ over the origin,
$$D(x) = x^2(1 + a'), \quad D(a') = -w'(1 - xa') - xa'(a' + 1), \quad D(w') = x(w'(c' - w' + 2) - 2c'), \quad D(c') = -xc'(c' + 2).$$
For $\kappa \in k$ say that a field $D$ in parameters $(x, a, w, c)$ has shape $S(\kappa)$ if $D(x) = x^2U$, $D(a) = -wV + xR$, $D(w) = x(wm_1 - \kappa c)$ and $D(c) = xcm_2$, with units $U, V$, $R \in (a, w, c)$ and $m_1, m_2 \in A$. The field above has shape $S(2)$, with $U = 1 + a'$, $V = 1 - xa'$ and $R = -a'(a' + 1)$. Blow up the origin of a field of shape $S(\kappa)$ and take the chart $x$ with residue $0$. The chain rule gives $D(x) = x^2U'$, $D(a') = -w'V' + x(R'' - a'U')$, $D(w') = x(w'(m'_1 - U') - \kappa c')$ and $D(c') = xc'(m'_2 - U')$, where a prime means the substitution $a = xa'$, $w = xw'$, $c = xc'$, and $R'' = R'/x \in (a', w', c')$. So the new field has shape $S(\kappa)$ again, with the same $\kappa$. A field of shape $S(\kappa)$ with $\kappa \ne 0$ is saturated, singular at the origin, of type $(2, 1, 1)$ with $L(\bar a) = -V(0)\bar w$, and it is not flag adapted: the argument of part 1 applies word for word, because on a chain surface $a = A(x, c)$, $w = W(x, c)$ with $W \in (x, c)^2$ the fields $D(x)$ and $D(c)$ have order at least $2$, and the part of degree $2$ of $D(w)|_S$ is $-\kappa xc \ne 0$. Hence every point of the sequence is of type $(2, 1, 1)$ and not flag adapted, and point blowups never end $D$ along the valuations that follow $\Gamma$. In the notation $D(w) = x(\mu w - \kappa c) + \cdots$ and $D(c) = -\nu xc + \cdots$, each step maps $(\mu, \kappa, \nu)$ to $(\mu - 1, \kappa, \nu + 1)$, starting from $(3, 2, 1)$. $\square$

This is the char $p$ form of the mechanism of Sancho and Sanz (Proposition 5.4.16). The point is an E-field for the divisor $x = 0$ whose free coefficient $D(w)$ does not lie in $(x)^2$, which is the situation of Remark 5.4.15. Corollary 5.5.9 ends it with one blowup of $\Gamma_a = V(x, w, c)$ (note that $V(x, w, c) = V(x, b, c)$). The next example gives the first route that was found. It uses the curve $\Gamma$ on which the chain and the obstruction vanish.

**Example 5.5.12 (a resolution through $\Gamma$).** The field of Example 5.5.11 ends along every valuation centred at the origin with residue field $k$ after at most $4$ blowups of regular invariant centres through the centre of $\nu$: first $\Gamma = V(a, w, c)$; then in the chart $c$ a single chain step and the blowup of a curve in the singular locus; or in the chart $a$ a point blowup, a single chain step and one logarithmic centre.

Node: SG000000BR · Lean: none

Status: proved here. The hand argument covers general residues. The script `r2.py` (note 43a) computes, for every step and every chart, a Groebner basis of the ideal in the residue symbols of the conditions "singular, and all coefficients of the characteristic polynomial of the linear part vanish". The residues are symbols, so this exact computation covers every residue in $k$, and it proves every step. Its results are in the table below. The claim that the intermediate point of step 2 is not flag adapted for every $\alpha \notin \{0, 1\}$ is fix F6 of note 43a; note 43 had it for $\alpha \in \{2, 3, 4\}$ only, as a computed check (`c30.py`). Earlier checks: `c30.py`, `c33.py` and `c34.py` (note 43), with residues in $\mathbb{F}_5$.

*Proof.* The centre of $\nu$ on the blowup of $\Gamma$ lies over the origin, so $x = 0$ there.

Step 1, chart $w$ ($a = wa_1$, $c = wc_1$). Then $D(a_1) = (D(a) - a_1D(w))/w = -1 + \cdots$, so the field is smooth.

Step 2, chart $c$ ($a = ca_1$, $w = cw_1$). The chain rule gives
$$D(x) = x(ca_1 + x), \quad D(c) = c(c(a_1 - 1) - x), \quad D(a_1) = -w_1 + ca_1w_1 - ca_1(a_1 - 1) + a_1x, \quad D(w_1) = -2x - xw_1 + 2cw_1 - cw_1^2.$$
Over the origin ($x = c = 0$) the field is singular exactly on the line $w_1 = 0$, $a_1 = \alpha$, $\alpha \in k$. Put $u = a_1 - \alpha$ and $\kappa = \alpha(\alpha - 1)$. The linear part is $\bar u \mapsto -\bar w_1 - \kappa\bar c + \alpha\bar x$ and $\bar w_1 \mapsto -2\bar x$, so the type is $(3, 1)$. The surface $V(x, w_1)$ is invariant, and Lemma 5.4.4 applies to $(w_1, -2x)$. The result is smooth unless $\nu(x) > \nu(w_1)$, and then in the chart $x = w_1x'$, with $s = w_1$,
$$D(s) = s\,m_0, \quad D(x') = x'\,n_0, \quad D(c) = c\,q_0, \quad D(u) = -s - \kappa c - c(u^2 + (2\alpha - 1)u) + s(\alpha x' + \alpha c + cu + ux'),$$
with $m_0 = -2x' + 2c - x's - cs$, $n_0 = (\alpha - 2)c + 2x' + cu + 2x's + cs$ and $q_0 = (\alpha - 1)c + cu - sx'$. This point is nilpotent of type $(2, 1, 1)$, with the chain top $u$ and the tail $-(\bar s + \kappa\bar c)$.

If $\kappa \ne 0$, that is $\alpha \notin \{0, 1\}$, no single chain step is possible (F6). A chain surface is $u = U(x', c)$, $s = -\kappa c + S_2(x', c)$ with $S_2 \in (x', c)^2$. On it $\dot x' = x'n_0$ and $\dot c = cq_0$ have order at least $2$, so $\dot S_2$ has order at least $3$. Invariance needs $(sm_0 + \kappa cq_0)|_S = \dot S_2$. The part of degree $2$ of the left side is $2\kappa x'c + \kappa(\alpha - 3)c^2$, and its coefficient $2\kappa$ of $x'c$ is not $0$. This is a contradiction.

The regular curve $\Sigma' = V(x', s, c)$ (the $u$ axis) lies in the singular locus, because $m_0, n_0, q_0 \in (x', s, c)$ and $D(u) \in (s, c)$. So it is invariant. Blow it up. In a chart with the exceptional parameter $t_0 \in \{x', s, c\}$ the field is $t_0\tilde D$, and the row of $t_0$ in the linear part of $\tilde D$ at a point over the origin is $\hat o(0)\bar t_0$ alone, where $\hat o$ is $m_0/t_0$, $n_0/t_0$ or $q_0/t_0$. So $\hat o(0)$ is an eigenvalue. In the chart $s$, a singular point has $1 + \kappa\hat c_0 = 0$ and $2\hat x'_0 = (3 - \alpha)\hat c_0$, then $\alpha \in \{2, 3\}$, and the eigenvalue is $(\alpha - 1)\hat c_0 \ne 0$. In the chart $c$ the eigenvalue is $\alpha - 1$, and for $\alpha = 1$ the singular points have the eigenvalue $-1$ or $1$ in the row of $\hat x'$. In the chart $x'$ the remaining points have the eigenvalue $2$. So every point over the origin is smooth or has a linear part that is not nilpotent, and Lemma 5.4.2 or Lemma 5.3.4 ends it.

Step 3, chart $a$ ($w = aw_1$, $c = ac_1$). Over the origin the only singular point that is not in the chart $c$ is the origin, where
$$D(x) = x(a + x), \quad D(a) = -aw_1(1 - a), \quad D(w_1) = w_1^2 + aw_1 - 2xc_1 - 2xw_1 + aw_1c_1 - 2aw_1^2, \quad D(c_1) = c_1(w_1 + a - x - ac_1 - aw_1),$$
with $e = 2$. Blow up the origin. A point of the exceptional divisor in the direction $v$ can be bad only if the quadratic part $Q_2$ of the field satisfies $Q_2(v) = 0$, because if $Q_2(v) = \lambda v$, then $\lambda$ is an eigenvalue. The common zeros of $x(a + x)$, $aw_1$, $w_1^2 + aw_1 - 2xc_1 - 2xw_1$ and $c_1(w_1 + a - x)$ in $\mathbb{P}^3(k)$ are $[0 : 0 : 0 : 1]$, $[0 : 1 : 0 : 0]$ and $[1 : -1 : 0 : 0]$ in the coordinates $(x, a, w_1, c_1)$. The last two points are smooth or multiplicative. At the first one (the chart $c_1$ with residue $0$, exceptional parameter $t_1$), the field in the parameters $(x, a, w, t_1)$ is
$$D(x) = x(-w + 2x + at_1 + awt_1), \quad D(a) = a(-2w - a + x + at_1 + 2awt_1), \quad D(w) = -2x - xw + 2awt_1 - aw^2t_1, \quad D(t_1) = t_1(w + a - x - at_1 - awt_1).$$
It is of type $(2, 1, 1)$ with the chain $w \mapsto -2x$, and $V(x, w)$ is invariant. Lemma 5.4.4 at $V(x, w)$ leaves only the chart $x = wx''$, where the field is a logarithmic field with $F = (x'', a, w)$. Its linear part matrix on the rows and columns $x'', a, w$ is $\begin{pmatrix} 2 & 0 & -1 \\ 0 & -1 & -2 \\ -2 & 0 & 0 \end{pmatrix}$, with determinant $2 \ne 0$. So $\ker m \cap k^{\{x'', a, w\}} = 0$, and Corollary 5.3.10, part 1, ends every branch of the blowup of $V(x'', a, w)$.

Count: $3$ blowups in the chart $c$, $4$ in the chart $a$. $\square$

The exact computation `r2.py` gives these ideals of bad points. The ideal $(1)$ means that no point of the chart, over any extension field of $\mathbb{F}_5$, is bad. The symbols $r_1, r_2, r_3$ are the residues of the chart.

| Step | Ideal of bad points |
|---|---|
| Blowup of $\Gamma$, chart $w$ | $(1)$ |
| Blowup of $\Gamma$, charts $a$ and $c$ | $(r_2)$: only the points of steps 2 and 3 |
| Chart $c$ at $(\alpha, 0)$, chain step at $V(x, w_1)$ | chart $x$: $(1)$; chart $w_1$: $(r_1)$, the singular branch |
| Blowup of $\Sigma'$, all three charts, $\alpha$ symbolic | $(1)$ |
| Chart $a$, origin, point blowup | charts $x$, $a$, $w_1$: $(1)$; chart $c_1$: $(r_3^2, r_1, r_2 + 2r_3)$, only the origin |
| Chain step at $V(x, w)$ at that origin | chart $x$: $(1)$; chart $w$: $(r_1)$ |
| Logarithmic centre $V(x'', a, w)$, all charts | $(1)$ |

**Remark 5.5.13 (the other perturbations).** For $d = (1, 2, 3, 4)$ and $d = (1, 2, 4, 3)$ we get $\delta = (1, 2, 2, 2)$ and $\delta = (1, 2, 3, 0)$. These were the two points that research note 43 left open. The change $c' = c - x$ takes the first tie field to the second: $D(c') = c(a - c + 2x) - x(a + x) = c'(a - c')$ with $c = c' + x$, and $D(b) = b(c' - b + a + 3x)$. It fixes $\Gamma_a$, because $V(x, b, c) = V(x, b, c')$. Both fields are not flag adapted, by the degree $2$ test of Example 5.5.11, part 1, with the obstructions $-x(2c + x)$ and $-2cx + 2x^2$ in the parameters $(x, a, w = b + 2x, c)$. Neither has a formal invariant curve $a = A(x)$, $w = W(x)$, $c = C(x)$ with $A, W, C \in (x)$: for $d = (1, 2, 3, 4)$, the equation for $a$ gives $W_1 = 0$, the equation for $w$ in degree $2$ gives $C_1 = 2$, and then the equation for $c$ in degree $2$ needs $C_1^2 - C_1 = 0$, which fails; for $d = (1, 2, 4, 3)$ the equation for $w$ forces $C_1 = 1$, and the equation for $c$ needs $C_1^2 + C_1 = 0$, which fails. Corollary 5.5.9 ends both points.

Status: proved here. The identity is also checked by `e2.py` (note 46). Note 43 also found, with `resolver4.py` over residues in $\mathbb{F}_5$, that the vectors $(1, 2, 0, 4)$, $(1, 3, 0, 2)$ and $(1, 3, 0, 4)$ end by the route of Example 5.5.12, and that $(1, 2, 3, 0)$ and $(1, 2, 4, 0)$ become the fields of $(1, 2, 0, 3)$ and $(1, 2, 0, 4)$ after a change $c + \gamma x$ (`c35.py`, `c36.py`). These runs are evidence only. Corollary 5.5.9 now proves that all these points end.

**Remark 5.5.14 (general case 1 tie points).** For any flag adapted $D_R$ of type $(4)$ in case 1, so $K \equiv -1$ and $t = (t_2, 0, 0)$, Proposition 5.5.1 gives, with $\varphi_v = (My)_v + x\psi_v$ and power series $\psi_v$,
$$H(x) = x(y_2 + x\psi_1), \quad H(y_2) = (t_2 + y_2)(y_3 + x\psi'_2), \quad H(y_3) = y_3(y_2 - y_3 + y_4 + x\psi'_3), \quad H(y_4) = y_4(y_2 - y_4 + x\psi'_4),$$
with $\psi'_w = \psi_w - \psi_1$. So the line $\Gamma_a = V(x, y_3, y_4)$ lies in the singular locus for every field of case 1, and its blowup has division exponent $1$ in the chart $x$. In the family $D_d$ the $\psi$ are constants and the linear parts in the chart $x$ are triangular. In general the linear terms of the $\psi$ enter the rows of $a$, $B$ and $C$, and the triangular form is lost, so the proof of Theorem 5.5.8 does not apply. Along $\Gamma_a$ the conormal action is $y_2 \cdot \operatorname{Id}$, which gives no condition of the kind used in Theorem 5.5.3.

Status: proved here for the formulas. Theorem 5.7.3 answers the question of Section 5.6, open case 1, in part: one blowup of $\Gamma_a$ leaves at most an (S1) point of type $(4)$ and an (S2) point of type $(3, 1)$. Sections 5.7 and 5.9 end these points in two larger families at $p = 5$; in general they are open.

### Exercises

1. Compute the principal minors of $C_K$ at $K = -1/3$ and check that $e_1(\kappa) = -5$ and $e_2(\kappa) = 6$.
2. Check the formula for $B$ by polarizing $e_2$, and show that $B \ne 0$ in case 3 for $p \ge 5$.
3. In the proof of Theorem 5.5.3, write the matrix of $\Lambda$ in the basis $\bar x, \bar r_1, \bar r_2$ for $p = 5$, $t = (1, \omega, 1 - \omega)$.
4. In case 2, compute $L^2(\bar y_2)$ and check the formula of Corollary 5.5.5.
5. Compute the tie field $H_\delta$ for $d = (1, 0, 0, 0)$, and the bad points of the blowup of $\Gamma_a$.
6. For $\delta = 0$, find the logarithmic field at the origin of the chart $x$ of the blowup of $\Gamma_a$ and compare with Corollary 5.5.9, part 2.
7. In Example 5.5.11, compute the chart $c$ of the point blowup with residue $0$ and show that it is smooth or has the same obstruction.

### What this section does not prove

- It does not prove that every case 1 or case 2 tie point ends. It proves this for the pure family (with the computed checks of Proposition 5.5.6 for case 2) and for the perturbed case 1 family $D_d$ at $p = 5$, $K = 4$.
- It does not decide which $d \in k^4$ give a $p$-closed $D_d$; Lemma 5.7.1 does this.
- It does not give an invariant that drops along the routes of Corollary 5.5.9 and Example 5.5.12.
- It gives no Lean proof.

### Status

- Proposition 5.5.1, Proposition 5.5.2, Theorem 5.5.3, Corollaries 5.5.4 and 5.5.5, and Proposition 5.5.6 are proved here.
- Proposition 5.5.7 is proved here, and the symbolic run `e4.py` also proves it.
- Theorem 5.5.8 and Corollary 5.5.9 are proved here, for every valuation centred at the origin with residue field $k$.
- Remark 5.5.10 is a complete enumeration over $\mathbb{F}_5$, proved over $k$ in Lemma 5.7.1.
- Example 5.5.11 is proved here. Example 5.5.12 is proved here by hand and by the exact computation `r2.py`.
- Remark 5.5.13 is proved here, with computed evidence for the routes of note 43. Remark 5.5.14 is proved here for the formulas, and its question is answered in part by Theorem 5.7.3 and Sections 5.7 and 5.9.

### Notes and references

- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: regular systems of parameters, completions and Nakayama's lemma.
- [Jac] N. Jacobson, Lectures in Abstract Algebra III. Used: Hochschild's formula $(hD)^p = h^pD^p + (hD)^{p-1}(h)\,D$ for derivations in characteristic $p$.
- The results come from research note 43 (Section 5) and research note 46 (Sections 2 and 3), with the corrections of their referee reports, notes 43a and 46a. From note 46a we use: the saturation dichotomy in the proof of Theorem 5.5.8 (the referee showed that a nonzero linear part alone does not make a field saturated); the scope of Corollary 5.5.9 (valuations centred at the origin with residue field $k$); the proof for $d = 0$, which makes the statement for the whole family a proof; the rank $2$ argument in step 1 of Theorem 5.5.3; and the places where $p \ne 2, 3$ is used. From note 43a we use fix F6 (Example 5.5.12 for all $\alpha \notin \{0, 1\}$) and the exact table of `r2.py`.
- The scripts `c10.py` to `c36.py` of note 43 are kept in the working folder `g52c`, the scripts `lib.py` and `r1.py` to `r3.py` of note 43a in `ref43`, the scripts `e1.py` to `e5.py` and `o2.py` of note 46 in `g52o1`, and the scripts `r1_pclosed.py`, `r2_thm22.py`, `r3_d0.py` and `r4_o2.py` of note 46a in `g52o1-ref`. They are pure Python 3 and are not in a repository at the time of writing.
