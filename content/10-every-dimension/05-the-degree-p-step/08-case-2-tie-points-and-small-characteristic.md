---
title: "Case 2 tie points and small characteristic"
nodes: [SG000000BR, SG000000A7]
sources: [Mat, Jac]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Case 2 tie points and small characteristic

Case 2 of Theorem 5.3.16 is the pattern $K \equiv -1/2 \bmod p$, $c_2 = -c_1/2$, $c_3 = c_4 = 0$. Its tie point is nilpotent of type $(3, 1)$ (Corollary 5.5.5). In the pure family it is flag adapted (Proposition 5.5.6), but with terms of higher order it need not be. This section studies the case 2 tie point for arbitrary higher terms, ends it in a perturbed family at $p = 5$, and then puts the results of Sections 5.5 to 5.7 together into one block statement. It also explains why the whole tie point problem is empty for $p = 2, 3$. It is part of item G5.2-11 of the plan (tamnd/singularity-handbook#1426). The main results are these.

1. For every case 2 tie point the singular locus contains a line $\ell_x$ in the exceptional divisor, and the points of $\ell_x$ other than the tie point are good for $p \ne 2, 3$ (Proposition 5.8.1). The blowup of $\ell_x$ is not the right centre (Remark 5.8.2).
2. In a perturbed family at $p = 5$ there are exactly $9$ $p$-closed members. Each of them is flag adapted of type $(3, 1)$ at its tie point after a change of parameters that can be non linear, with a coordinate logarithmic ideal, and so ends after at most $8$ blowups (Proposition 5.8.5).
3. After the chain sequence and $K$ point blowups (and the blowup of $\Gamma_a$ in case 1), every point is smooth, good, of type $(4)$ at an (S1) point, or of type $(3, 1)$ (Proposition 5.8.7).
4. For $p = 2, 3$ there are no type $(4)$ points, so the tie point problem is empty (Corollary 5.8.9).

As in Section 5.5, a claim is proved here, cited, computed, or open. The scripts of research note 47 are not in a repository at the time of writing. An exact identity over a finite field and a complete enumeration of a finite set prove what they compute. Other runs are evidence only. We did not run Lean for this section.

### The tie field and the singular line

We keep the Setting of Section 5.5, with $p \ge 5$, in case 2. Then $t = (t_2, t_3, t_4) = (-c_1, c_1/2, 0)$. Put $T = t_2 = -c_1 \ne 0$. With $K \equiv -1/2$ the matrix $C_K$ has the rows $(-\frac12, 1, 0)$, $(\frac12, -1, 1)$ and $(\frac12, 0, -1)$. In the parameters $(x, a, b, c) = (x, y_2, y_3, y_4)$, Proposition 5.5.1 gives the tie field
$$H(x) = x(a + x\rho_1), \quad H(a) = (T + a)\big(-\tfrac a2 + b + x\rho_2\big), \quad H(b) = \big(-\tfrac T2 + b\big)\big(\tfrac a2 - b + c + x\rho_3\big), \quad H(c) = c\big(\tfrac a2 - c + x\rho_4\big),$$
with power series $\rho_v$, as in Remark 5.5.14. We put $\delta_v = \rho_v(0)$ and $r = b - a/2$. Then $H(r) = H(b) - \frac12H(a)$, so
$$H(a) = (T + a)(r + x\rho_2), \qquad H(r) = \big(-\tfrac T2 + r + \tfrac a2\big)(c - r + x\rho_3) - \tfrac12(T + a)(r + x\rho_2).$$

**Proposition 5.8.1 (the singular line of a case 2 tie point).** Let $H$ be the case 2 tie field above, with arbitrary $\rho_v$ and $T \ne 0$, and $p \ne 2$.

1. The line $\ell_x = V(x, r, c)$ lies in the singular locus of $H$, and near the tie point it is the only curve of the singular locus inside $V(x)$.
2. At the point of $\ell_x$ with $a = s$, the action of $H$ on the conormal space $I/I^2$, $I = (x, r, c)$, is triangular in the order $(\bar x, \bar c, \bar r)$, with the eigenvalues $s$, $s/2$ and $-s$. For $s \ne 0$ these are pairwise distinct if and only if $p \ne 3$, and the point is good.
3. At the tie point the linear part is $\bar x \mapsto 0$, $\bar c \mapsto 0$, $\bar a \mapsto T(\bar r + \delta_2\bar x)$ and $\bar r \mapsto -\frac T2\big(\bar c + (\delta_2 + \delta_3)\bar x\big)$. It has the chain $\bar a \mapsto T(\bar r + \delta_2\bar x) \mapsto -\frac{T^2}{2}(\bar c + (\delta_2 + \delta_3)\bar x) \mapsto 0$ of length $3$ and the kernel vector $\bar x$.

Node: SG000000BR · Lean: none

Status: proved here.

*Proof.* 1. Every coefficient vanishes on $x = r = c = 0$. Conversely, let $x = 0$ near the tie point. Then $T + a$ is a unit, so $H(a) = 0$ gives $r = 0$. Then $H(r) = (-\frac T2 + \frac a2)c$, and $-\frac T2 + \frac a2$ is a unit, so $c = 0$.

2. Work modulo $I^2$ at $a = s$. Then $H(x) \equiv s\bar x$ and $H(c) \equiv \frac s2\bar c$. In $H(r)$ the first factor is $\frac{s - T}{2}$ modulo $I$, and
$$H(r) \equiv \frac{s - T}{2}\big(\bar c - \bar r + \rho_3(s)\bar x\big) - \frac{T + s}{2}\big(\bar r + \rho_2(s)\bar x\big),$$
where $\rho_v(s)$ is $\rho_v$ at $(0, s, 0, 0)$. The coefficient of $\bar r$ is $\frac{-s + T - T - s}{2} = -s$. So the matrix is triangular with the diagonal $(s, s/2, -s)$. For $s \ne 0$: $s \ne s/2$ always, $s \ne -s$ since $p \ne 2$, and $s/2 \ne -s$ if and only if $3s/2 \ne 0$, that is $p \ne 3$. The full linear part at this point has these three eigenvalues and the eigenvalue $0$ in the direction of $\ell_x$, so it is not nilpotent, and the point is good.

3. The coefficients $H(x)$ and $H(c)$ have order $2$. The linear parts of $H(a)$ and $H(r)$ follow from the two displayed formulas with $a = r = c = x = 0$ in the first factors: $\bar a \mapsto T(\bar r + \delta_2\bar x)$, and $\bar r \mapsto -\frac T2(\bar c - \bar r + \delta_3\bar x) - \frac T2(\bar r + \delta_2\bar x) = -\frac T2(\bar c + (\delta_2 + \delta_3)\bar x)$. $\square$

So, unlike case 3 (Theorem 5.5.3), the conormal eigenvalues along the singular line give no condition from $p$-closedness. By Lemma 5.2.7, part 4, the eigenvalues at a good point must lie in a line $\mathbb{F}_p\mu$, and the ratios $1 : \frac12 : -1$ lie in $\mathbb{F}_p$, so this holds for every realization.

**Remark 5.8.2 ($\ell_x$ is not the right centre).** For the pure member $d = 0$ at $p = 5$, $K = 2$, $c = (1, 2, 0, 0)$, the script `c2.py` (note 47) computes the blowups at the tie point exactly. The blowup of $\ell_x$ has division exponent $0$ in all three charts and leaves bad points of types $(2, 1, 1)$ and $(3, 1)$; in the chart $x$ the whole line $\{(0, (\kappa, 0)) : \kappa \in \mathbb{F}_5\}$ consists of $(3, 1)$ points. The single chain centre $V(r, c)$ is invariant for $d = 0$, and its blowup leaves one point of type $(2, 1, 1)$. A point blowup leaves five $(3, 1)$ points and one $(2, 1, 1)$ point.

Status: computed, by exact arithmetic over $\mathbb{F}_5$.

**Remark 5.8.3 (the chain surface).** In general the surface $V(r, c)$ is not invariant:
$$H(r) \equiv \frac x2\big((a - T)\rho_3 - (T + a)\rho_2\big) \pmod{(r, c)}.$$
By Proposition 5.8.1, part 3, a chain centre at the tie point must be tangent to $V(r + \delta_2x, c + (\delta_2 + \delta_3)x)$, and in general it is a non linear surface.

Status: proved here.

### A perturbed family at $p = 5$

**Example 5.8.4 (the perturbed case 2 family).** Let $p = 5$, $K = 2$ and $c = (1, 2, 0, 0)$, so $K \equiv -1/2$ and $c_2 = -c_1/2$, and consider
$$D(z_i) = z_{i+1} + (c_iz_1^2 + d_iz_1^3 + b_iz_2)z_i, \qquad (d, b) \in \mathbb{F}_5^8.$$
The scan `c2scan.py` (note 47, $249$ s) tests $p$-closedness exactly, first on the invariant flags and then on the whole field. Exactly $9$ members are $p$-closed: $d = b = 0$ and
$$(d \mid b) \in \{(1,2,1,2 \mid 1,0,1,2),\ (1,3,0,2 \mid 1,3,0,2),\ (2,1,0,4 \mid 2,1,0,4),\ (2,4,2,4 \mid 2,0,2,4),$$
$$(3,1,3,1 \mid 3,0,3,1),\ (3,4,0,1 \mid 3,4,0,1),\ (4,2,0,3 \mid 4,2,0,3),\ (4,3,4,3 \mid 4,0,4,3)\}.$$
These are $0$ and two orbits of $4$ under the scaling $(d, b) \mapsto \lambda(d, b)$ of Remark 5.7.2: the orbit of $(1, 3, 0, 2 \mid 1, 3, 0, 2)$ and the orbit of $(1, 2, 1, 2 \mid 1, 0, 1, 2)$. For $b = 0$ only $d = 0$ is $p$-closed (`c2.py`).

Status: computed, by a complete enumeration with exact arithmetic. So the list is proved.

**Proposition 5.8.5 (the case 2 tie points of the family end).** Let $\lambda \in \mathbb{F}_5$ and $\eta \in \{0, \lambda\}$. The $9$ $p$-closed members of Example 5.8.4 are the member $0$ ($\lambda = \eta = 0$), the members $\lambda(1, 3, 0, 2 \mid 1, 3, 0, 2)$ ($\eta = 0$) and the members $\lambda(1, 2, 1, 2 \mid 1, 0, 1, 2)$ ($\eta = \lambda$), with $\lambda \ne 0$. For each of them $T = -1$, and in the parameters $(x, a, s, c)$ with
$$s = b - \frac a2 + 2\eta x(1 + a)$$
the tie field is
$$H(x) = xa(1 + \lambda x), \quad H(a) = (a - 1)s, \quad H(s) = \tfrac12(1 + a)(1 + \eta x)c + s(c - s - a), \quad H(c) = c\big(\tfrac a2 - c - \eta xa\big).$$
This field is flag adapted of type $(3, 1)$ for the chain $z_1 = a$, $z_2 = -s$, $z_3 = -c/2$ and the singleton $w = x$. After its chain sequence the logarithmic ideal is the coordinate ideal $F = (u_1, u_2, u_3)$. So the chain sequence ($V(z_2, z_3) = V(s, c)$, then $V(z_1, z_2)$) and one blowup of $V(u_1, u_2, u_3)$ end every branch at the tie point, along every valuation centred there with residue field $k$. All $9$ members end after at most $3 + 2 + 3 = 8$ blowups of regular invariant centres.

Node: SG000000BR · Lean: none

Status: proved here, with Theorem 5.3.7 and Corollary 5.3.10, part 1. The tie fields are computed: `c2tie.py` (note 47) computes the $9$ tie fields in $(x, a, b, c)$, and `c2form.py` checks exactly that they agree with the displayed formulas.

*Proof.* Put $z_1 = a$, $z_2 = -s$, $z_3 = -c/2$ and $w = x$. Then $H(z_1) = (1 - z_1)z_2$. Since $-s(c - s - a) = z_2(c + z_2 - a)$ and $c = -2z_3$,
$$H(z_2) = (1 + z_1)(1 + \eta w)z_3 + z_2(z_2 - 2z_3 - z_1), \qquad H(z_3) = z_3\big(\tfrac{z_1}2 + 2z_3 - \eta wz_1\big), \qquad H(w) = w\,z_1(1 + \lambda w).$$
So the ideals $(z_3)$, $(z_2, z_3)$ and $(w)$ are invariant, $a_{12} = 1 - z_1$ and $a_{23} = (1 + z_1)(1 + \eta w)$ are $1$ at the origin, and the diagonal coefficients lie in the maximal ideal. This is Definition 5.3.1 for one chain of length $3$ and one singleton. The linear part is $\bar z_1 \mapsto \bar z_2 \mapsto \bar z_3 \mapsto 0$, $\bar w \mapsto 0$, of type $(3, 1)$ and of rank $2$. A field $hD''$ with $h$ in the maximal ideal has a linear part of rank at most $1$, so $H$ is saturated. By Proposition 5.5.1, part 3, $H$ is $p$-closed.

In the toric chart $z_1 = u_1$, $z_2 = u_1u_2$, $z_3 = u_1u_2u_3$, Theorem 5.3.7, part 3, gives
$$g_1 = (1 - u_1)u_2, \quad g_2 = (1 + u_1)(1 + \eta w)u_3 + u_1u_2 - 2u_1u_2u_3 - u_1, \quad g_3 = \tfrac{u_1}{2} + 2u_1u_2u_3 - \eta wu_1, \quad f_w = u_1(1 + \lambda w),$$
with $f_1 = g_1$, $f_2 = g_2 - g_1$ and $f_3 = g_3 - g_2$. Then $u_1 = f_w/(1 + \lambda w) \in F$, $u_2 = f_1/(1 - u_1) \in F$, and $f_2 \equiv (1 + \eta w)u_3 \bmod (u_1, u_2)$, so $u_3 \in F$. Conversely every $f_v$ lies in $(u_1, u_2, u_3)$. So $F = (u_1, u_2, u_3)$. By Theorem 5.3.7, the chain steps are invariant with division exponent $0$, every branch with a tie or a reversed inequality is smooth, and on the remaining branch $G = D_R$ is the saturated logarithmic field. Corollary 5.3.10, part 1, with $A = \{1, 2, 3\}$, ends every branch of the blowup of $V(u_1, u_2, u_3)$. Before the tie point there are the $3$ chain centres of the original chain and $K = 2$ point blowups. $\square$

**Remark 5.8.6 (non linear chain surfaces).**

1. For $\eta = 0$ the surface $V(s, c) = V(b - a/2, c)$ is linear, and it is the chain surface $V(r, c)$ of Remark 5.8.3. For $\eta = \lambda \ne 0$ it is the non linear surface $V(b - a/2 + 2\lambda x(1 + a), c)$, which is tangent to $V(r + \delta_2x, c + (\delta_2 + \delta_3)x)$ as Remark 5.8.3 requires. The surface comes from the factor $s$ of $H(a) = (T + a)s$.
2. The script `e8b.py` (note 47) runs the resolver `res2.resolve2` of note 47 (chain centres from a linear Jordan basis, logarithmic centres, an invariance test; depth at most $4$) at the tie point. For the $5$ members with $\eta = 0$ every branch ends after $2$ chain centres and $1$ logarithmic centre ($93$ end leaves each, all centres invariant), as Proposition 5.8.5 says. For the $4$ members with $\eta = \lambda \ne 0$ it fails, with $826$ candidate centres that are not invariant, because its chain centres are linear and $V(s, c)$ is not. Proposition 5.8.5 ends these members.
3. For an arbitrary case 2 tie point the natural candidate is $s := H(a)/(T + a) = r + x\rho_2$. Then $V(s, c)$ contains $\ell_x$, $H(c) \in (c)$, and a direct computation gives
$$H(s) \equiv x\Big[(\rho_2 + \rho_3)\Big(\frac{a - T}{2} - x\rho_2\Big) + (a + x\rho_1)\rho_2 + H(\rho_2)\Big] \pmod{(s, c)},$$
which is not zero in general. So $V(s, c)$ is invariant only under a condition on the $\rho_v$, which holds for the $9$ members above. Whether some other invariant chain surface always exists, and whether the logarithmic ideal is then a coordinate ideal, is open.

Status: parts 1 and 3 are proved here, except the last sentence of part 3, which is open. Part 2 is computed.

### The block of a type (4) point

We now put Sections 5.5 to 5.8 together.

**Proposition 5.8.7 (the block).** Let $p \ge 5$, let $D_R$ be $p$-closed and flag adapted of type $(4)$ with $K < \infty$, and let $\nu$ be a valuation centred at the origin with residue field $k$, of any rank. After the chain sequence and $K$ point blowups, at most $3 + K$ blowups of regular invariant centres, the saturated transform at the centre of $\nu$ is smooth, good, or one of these:

1. a case 1 tie point, of type $(2, 1, 1)$; after one more blowup, of $\Gamma_a$, the transform is smooth, good, an (S1) point of type $(4)$, or an (S2) point of type $(3, 1)$;
2. a case 2 tie point, of type $(3, 1)$.

Case 3 does not occur.

Node: SG000000BR · Lean: none

Status: proved here, from the results named.

*Proof.* Theorem 5.3.7 and Theorem 5.3.16, part 2, end every branch except the tie point in cases 1, 2 and 3. Theorem 5.5.3 excludes case 3. Corollary 5.5.5 gives the types of the tie points, and Theorem 5.7.3 gives the points after the blowup of $\Gamma_a$ in case 1. A good point is smooth or multiplicative by Lemma 5.3.4. $\square$

So every end point of the block is smooth, good, or of smaller Jordan type than the start point, except the (S1) points, which have type $(4)$ again. The type is not monotone inside the block: the case 1 tie point has type $(2, 1, 1)$, and the (S1) point after it has type $(4)$. Section 5.9 compares the (S1) points with the start point.

### Small characteristic

**Remark 5.8.8 (the size of the Jordan blocks).** Let $D_R$ be $p$-closed and singular with a nonzero nilpotent linear part $L$. By Lemma 5.2.7, part 4, $c_R(0) = 0$, and by part 2 of that lemma $L^p = c_R(0)L = 0$. So every Jordan block of $L$ has size at most $p$.

Status: proved here.

**Corollary 5.8.9 (the tie point problem for $p = 2, 3$).** Let $p \in \{2, 3\}$.

1. No nilpotent point of a $p$-closed field in dimension $4$ has Jordan type $(4)$. For $p = 2$ the nilpotent types are $(2, 2)$ and $(2, 1, 1)$; for $p = 3$ also $(3, 1)$.
2. The tie point problem of Theorem 5.3.16, which concerns type $(4)$ points, is empty.
3. The patterns degenerate: $K \equiv -1/2$ has no meaning for $p = 2$, and $K \equiv -1/3$ has none for $p = 3$. The family $D_d$ has no $p$-closed member (Lemma 5.7.1).

Node: SG000000BR · Lean: none

Status: proved here.

*Proof.* Part 1 is Remark 5.8.8, since a block of size $4$ needs $p \ge 4$ and a block of size $3$ needs $p \ge 3$. Part 2 follows. Part 3 is clear for the patterns, and Lemma 5.7.1 gives the family. $\square$

**Remark 5.8.10 (where $p \ge 5$ is used).** The steps of Sections 5.5 to 5.8 that use $p \ge 5$ or $p \ne 2, 3$ are: Lemma 5.7.1, part 2 (four distinct elements of $\mathbb{F}_p$); Proposition 5.8.1, part 2 (distinct conormal eigenvalues); and Theorem 5.5.3 ($p \ne 2$ and $p \ne 3$ in the polarization step). The following hold in every characteristic: Theorem 5.7.3, Corollary 5.7.4, Lemmas 5.7.5 and 5.7.6, Proposition 5.7.7 and Lemma 5.3.4. In the chart $c$ of Theorem 5.7.3 the eigenvalue $2$ vanishes for $p = 2$, but the eigenvalue $1$ remains, so the point is still good. For $p = 2, 3$ what is missing is the study of nilpotent points of types $(3, 1)$ (for $p = 3$), $(2, 2)$ and $(2, 1, 1)$ that are not linear. Theorem 5.3.12 covers the linear fields of types $(3, 1)$ for $p \ge 3$ and $(2, 2)$; we did not check whether its proof for type $(2, 2)$ uses $p \ge 3$. For $p = 2$ a multiplicative point has eigenvalues in $\mathbb{F}_2\lambda$, so a new kind of resonance appears. These cases are open.

Status: proved here for the list; the cases for $p = 2, 3$ are open.

### Exercises

1. Compute $C_K$ for $K \equiv -1/2$ and check the tie field of the Setting modulo $x$.
2. In Proposition 5.8.1, part 2, compute the off diagonal entries of the conormal matrix.
3. Show that $\Lambda^p = s^{p-1}\Lambda$ holds for the diagonal matrix $\operatorname{diag}(s, s/2, -s)$ for every $p \ge 5$.
4. Check the formula for $H(z_2)$ in the proof of Proposition 5.8.5.
5. For $\eta = \lambda = 1$, compute $H(r)$ modulo $(r, c)$ with $r = b - a/2$, and compare with Remark 5.8.3.
6. Show that for $p = 3$ a nilpotent $p$-closed field in dimension $4$ can have type $(3, 1)$, by giving a linear example.

### What this section does not prove

- It does not prove that every case 2 tie point ends. It proves this for the $9$ $p$-closed members of Example 5.8.4.
- It does not prove that every type $(3, 1)$ point of a $p$-closed field ends (Problem 5.9.16).
- It does not treat nilpotent points that are not linear for $p = 2, 3$.
- It gives no Lean proof.

### Status

- Proposition 5.8.1 and Remark 5.8.3 are proved here. Remark 5.8.2 is computed.
- Example 5.8.4 is a complete enumeration, so its list is proved. Proposition 5.8.5 is proved here, with the tie fields computed exactly.
- Remark 5.8.6 is proved here in parts 1 and 3, computed in part 2, and open in its last question.
- Proposition 5.8.7, Remark 5.8.8 and Corollary 5.8.9 are proved here. Remark 5.8.10 lists open cases for $p = 2, 3$.

### Notes and references

- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: regular systems of parameters and completions.
- [Jac] N. Jacobson, Lectures in Abstract Algebra III. Used: Hochschild's formula $(hD)^p = h^pD^p + (hD)^{p-1}(h)\,D$ for derivations in characteristic $p$.
- The results come from research note 47 (Sections 4 to 6), with the fixes F1 to F9 of its referee report, note 47a. Lemma 6.1 of note 47 is Lemma 5.2.7, part 2, so Remark 5.8.8 cites that lemma.
- The scripts `c2.py`, `c2scan.py`, `c2tie.py`, `c2form.py` and `e8b.py` of note 47 are kept in the working folder `g52gen`. They are pure Python 3 with exact arithmetic over $\mathbb{F}_5$ and are not in a repository at the time of writing.
