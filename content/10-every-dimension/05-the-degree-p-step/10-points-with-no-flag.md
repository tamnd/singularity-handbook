---
title: "Points with no flag: the point Q and the weighted blowup"
nodes: [SG000000BR, SG000000A7]
sources: [Mat, Jac, Eis95]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Points with no flag: the point Q and the weighted blowup

Sections 5.3 to 5.9 end a nilpotent point when it has a flag (Definition 5.3.1): the chain sequence of the flag gives a logarithmic field, and the tie lemma (Lemma 5.3.9) then ends it. Remark 5.9.20 found a point where this cannot start. Two point blowups of the point $D_7$ of Example 5.9.18 leave a point $Q$ of type $(2, 1, 1)$ with no flag, algebraic or formal, and Remark 5.9.20 left $Q$ open. This section ends $Q$ along every valuation with residue field $k$. The tool is a weighted blowup given by a $\mathbb{G}_m$ action, which we realize by two blowups of regular invariant centres. It is item G5.2-13 of the plan (tamnd/singularity-handbook#1491). The main results are these.

1. The field $D_7$ is weighted homogeneous for the weights $(2, 3, 4, 5)$, so its whole tower of blowups is equivariant for a $\mathbb{G}_m$ action (Lemma 5.10.4). At $Q$ the field is weighted homogeneous of degree $1$ for the weights $(1, 1, 1, 2)$. On a weighted chart with a coordinate of weight $1$ the transform is a logarithmic extension (Lemma 5.10.6), and terms of higher weight do not change the smooth and multiplicative points of the new divisor (Lemma 5.10.7).
2. The blowup of $Q$ and then of a surface $\Pi$ in the singular locus resolve the weighted blowup with the weights $(1, 1, 1, 2)$ (Propositions 5.10.9 and 5.10.10). After these two blowups every point over $Q$ is smooth or multiplicative, except one point $Q'$ (Proposition 5.10.11).
3. The point $Q'$ has type $(3, 1)$ and an algebraic flag. Its chain sequence and one more blowup end it (Theorem 5.10.15). So $Q$ ends after at most $5$ blowups (Theorem 5.10.17), and $D_7$ ends after at most $7$ blowups of regular invariant centres along each valuation with residue field $k$ (Corollary 5.10.18). The centres depend on the valuation. We construct no global sequence of blowups.
4. The class of $\operatorname{div}(D)$ on a smooth invariant curve is well defined modulo the ideal $(g)$ of the restricted field, and modulo no smaller ideal (Proposition 5.10.23). The class depends on the curve, so a test that uses it depends on the flag.
5. In the mixed case of type $(3, 1)$ flags, the point centre after the chain sequence has at most one bad point, and in the generic case a bad point needs $3\kappa = 1$ (Proposition 5.10.25).
6. For points of type $(3, 1)$ with no flag and for the perturbations $D_7 + E$ we give a lemma, an example, two conjectures and a question (Lemma 5.10.27 to Question 5.10.32).

The results come from research note 53, revised after its referee report, note 53a. As in Section 5.9, a claim is proved here, cited, computed, or open. A computed claim is an exact computation with polynomials over $\mathbb{F}_7$ by a named script. The scripts of note 53 are in the folder `~/n53` on server1, and the independent checks of the referee are in the folder `~/ref53/mine` on server1. They are not in a repository at the time of writing. Remark 5.10.12 explains why a Groebner basis computed over $\mathbb{F}_7$ gives a statement over $k$. We did not run Lean for this section.

### Setting

We keep the Setting of Section 5.3. So $k$ is an algebraically closed field of characteristic $p$, valuations have residue field $k$, $D_R$ is the saturation of $D$ on $R$ (Definition 5.2.4), and $D$ *ends* on $R$ if $D_R$ is smooth or multiplicative. A centre $V(I)$ is *invariant* if $D(I) \subseteq I$. A blowup along $\nu$ is as in Definition 5.2.13. The transform of a saturated $p$-closed field, divided by the largest power of the exceptional parameter of the chart that divides all its coefficients, is the saturated field on the new ring (Lemma 5.3.4 and the remark after it), and it is $p$-closed (Lemma 5.2.5). In this section $p = 7$ unless we say otherwise.

We recall the path of Remark 5.9.20. Let
$$D_7 = z_2\partial_1 + z_3\partial_2 + z_4\partial_3 + (z_1z_3 + 4z_2^2 + 2z_1^3)\partial_4$$
at the origin $P_0$ of $\mathbb{A}^4_k$. After the blowup of $P_0$ the only singular point over $P_0$ is $P_1$, the origin of the chart $z_1 = x$, $z_i = xy_i$, where
$$D(x) = xy_2, \quad D(y_2) = y_3 - y_2^2, \quad D(y_3) = y_4 - y_2y_3, \quad D(y_4) = 2x^2 - 3xy_2^2 + xy_3 - y_2y_4.$$
The point $P_1$ has type $(3, 1)$ and no flag. After the blowup of $P_1$ the singular points over $P_1$ form a line $C \cong \mathbb{P}^1$. In the chart $x$ of this blowup, with $u_0 = x$ and $u_i = y_i/x$, the points of $C$ are the points $u_1 = r$, $u_0 = u_2 = u_3 = 0$. The point $Q$ is the point of $C$ outside this chart, the origin of the parameters $(a, t, b, c) = (x/y_2, y_2, y_3/y_2, y_4/y_2)$ of the chart $y_2$.

### The point Q

**Proposition 5.10.1 (the field at $Q$).** At $Q$, in the parameters $(a, t, b, c)$,
$$D(a) = a(2t - b), \quad D(t) = t(b - t), \quad D(b) = c - b^2, \quad D(c) = -bc + ta(b + 4t + 2a).$$
Put $Z = c + 3a^2 + 3at + 3b^2$. Then $(a, t, b, Z)$ is a regular system of parameters at $Q$, and
$$D(a) = a(2t - b), \quad D(t) = t(b - t), \quad D(b) = Z - 3a^2 - 3at - 4b^2, \quad D(Z) = -2bZ.$$

1. $D$ is saturated and $p$-closed at $Q$, and $Q$ has type $(2, 1, 1)$.
2. Near $Q$ the line $C$ is $V(t, b, Z - 3a^2)$. It is invariant and lies in the singular locus.
3. The hypersurface $V(Z)$ is invariant, since $D(Z) = -2bZ$.

Node: SG000000BR · Lean: none

Status: proved here, with the formulas and part 1 computed (server1 `~/n53/q5.py` and `q1.py`; the field at $Q$ was first computed in note 51, Remark 5.9.20).

*Proof.* The first formulas come from the chart map $x = at$, $y_2 = t$, $y_3 = bt$, $y_4 = ct$ and the division by the common factor $t$; the script checks this identity and that no other common factor remains. Since $D(Z) = D(c) + 6aD(a) + 3tD(a) + 3aD(t) + 6bD(b)$, a direct expansion modulo $7$ gives $D(Z) = -2bZ$, and $D(b) = c - b^2 = Z - 3a^2 - 3at - 4b^2$. The linear part has $D(a), D(t) \in \mathfrak{m}^2$, $D(b) \equiv Z$ and $D(Z) \in \mathfrak{m}^2$, so it has rank $1$ and square $0$, which is type $(2, 1, 1)$. The identity $D^7 \wedge D = 0$ is checked over $\mathbb{F}_7$. For part 2, on $V(t, b, Z - 3a^2)$ we get $D(a) = 0$, $D(t) = 0$, $D(b) = 3a^2 - 3a^2 = 0$ and $D(Z) = 0$, so all coefficients vanish there, and an ideal on whose zero set all coefficients vanish is invariant. $\square$

**Remark 5.10.2 (why the flag strategy cannot start at $Q$).** Every method of Sections 5.3 to 5.9 starts from a flag. The chain sequence (Definition 5.3.2) blows up the centres $V(z_j, z_{j+1})$ of a flag, and these centres are invariant only because of the flag condition. The method of note 48 (Section 5.9) also starts from a flag of type $(4)$. At $Q$ the chain of the linear part is $b \mapsto Z$. The tail of this chain exists: $V(Z)$ is a smooth invariant hypersurface (Proposition 5.10.1, part 3). But no head exists: there is no parameter $z_1$ with linear part $\bar b$ such that $D(z_1) \in (z_1, Z)$ for some choice of tail, not even to degree $2$ (Remark 5.9.20, part 3). So $Q$ has no flag, algebraic or formal, and no block that starts from a flag can start at $Q$. Single blowups do not help either: none of $10$ regular invariant coordinate centres through $Q$ gives, after one blowup, only points that end or have a smaller type (Remark 5.9.20, part 3). Below the type even goes up, from $(2, 1, 1)$ at $Q$ to $(3, 1)$ at $Q'$. What replaces the flag is a symmetry of $D_7$: a $\mathbb{G}_m$ action. The $\mathbb{G}_m$ action gives a weighted blowup, and after it a flag appears at the one point that is left.

Status: proved here, from Remark 5.9.20.

### Weights and the $\mathbb{G}_m$ action

**Definition 5.10.3 (weighted homogeneous fields).** Let $x_1, \dots, x_n$ be parameters and $w_1, \dots, w_n \in \mathbb{Z}$ weights. A polynomial is *weighted homogeneous of weight $e$* if every monomial $x^a$ in it has $\sum_i a_iw_i = e$. A polynomial field $D$ is *weighted homogeneous of degree $d$* if every $D(x_i)$ is weighted homogeneous of weight $w_i + d$. For $\mu \in k^\times$ let $\sigma_\mu$ be the automorphism $x_i \mapsto \mu^{w_i}x_i$ of $k[x]$.

Status: a definition. The field $D$ is weighted homogeneous of degree $d$ if and only if $\sigma_\mu D\sigma_\mu^{-1} = \mu^dD$ for all $\mu \in k^\times$. Indeed $\sigma_\mu D\sigma_\mu^{-1}(x_i) = \mu^{-w_i}\sigma_\mu(D(x_i))$, and this is $\mu^dD(x_i)$ exactly when $D(x_i)$ has weight $w_i + d$. So each $\sigma_\mu$ maps the foliation $kD$ to itself.

**Lemma 5.10.4 (the weights of the tower of $D_7$).** Each field below is weighted homogeneous of degree $1$ for the weights shown.

1. $D_7$, for $(z_1, z_2, z_3, z_4) = (2, 3, 4, 5)$.
2. The field at $P_1$, for $(x, y_2, y_3, y_4) = (2, 1, 2, 3)$.
3. The field in the chart $x$ of the blowup of $P_1$, for $(u_0, u_1, u_2, u_3) = (2, -1, 0, 1)$.
4. The field at $Q$, for $(a, t, b, c) = (1, 1, 1, 2)$ and for $(a, t, b, Z) = (1, 1, 1, 2)$.

Node: SG000000BR · Lean: none

Status: proved here, with every monomial checked (server1 `~/n53/q5.py`, `q7.py` and `q1.py`).

*Proof.* 1. $D_7(z_i) = z_{i+1}$ has weight $w_{i+1} = w_i + 1$, and $z_1z_3$, $z_2^2$ and $z_1^3$ have weight $6 = w_4 + 1$. For parts 2 to 4, the chart maps are monomial, so the new parameters are weighted homogeneous: $y_i = z_i/z_1$ has weight $w_i - 2$, $u_i = y_i/x$ has weight $w(y_i) - 2$, and so on. The chart maps commute with $\sigma_\mu$, so the transform is weighted homogeneous of degree $1$ before saturation. In these charts the common factor of the coefficients is a monomial in the parameters, so the saturated transform is again weighted homogeneous of degree $1$. Finally $Z$ is weighted homogeneous of weight $2$. $\square$

**Corollary 5.10.5 (the $\mathbb{G}_m$ action on $C$).** The automorphism $\sigma_\mu(u_0, u_1, u_2, u_3) = (\mu^2u_0, \mu^{-1}u_1, u_2, \mu u_3)$ maps the foliation to itself and maps the point $u_1 = r$ of $C$ to the point $u_1 = \mu^{-1}r$. So all points $u_1 = r \ne 0$ of $C$ have isomorphic germs of foliations. The fixed points of the action on $C$ are $r = 0$ and $Q$.

Node: SG000000BR · Lean: none

Status: proved here.

*Proof.* Definition 5.10.3 and Lemma 5.10.4, part 3. $\square$

So a statement that is checked at one point $r \in \mathbb{F}_7^\times$ of $C$ holds at every $r \in k^\times$. The two fixed points $r = 0$ and $Q$ need their own computation.

**Lemma 5.10.6 (the weighted chart).** Let $D$ be a polynomial field in $x_1, \dots, x_n$, weighted homogeneous of degree $d$ for positive weights with $w_1 = 1$, and write $D(x_i) = g_i$. In the chart $x_1 = s$, $x_i = s^{w_i}y_i$ for $i \ge 2$,
$$D = s^d\big(h\,\theta_s + P\big), \qquad h(y) = g_1(1, y), \qquad P = \sum_{i \ge 2}\big(g_i(1, y) - w_iy_i\,g_1(1, y)\big)\partial_{y_i},$$
where $\theta_s = s\partial_s$ and $g_i(1, y)$ is $g_i$ at $x_1 = 1$, $x_i = y_i$. So the saturated transform is the logarithmic extension $h\theta_s + P$ of Definition 5.6.3, with $h$ and $P$ free of $s$, divided by the common factor of $h, P(y_2), \dots, P(y_n)$ in $k[y]$.

Node: SG000000BR · Lean: none

Status: proved here, elementary.

*Proof.* The polynomial $g_i$ has weight $w_i + d$, so $g_i(s, s^{w_2}y_2, \dots) = s^{w_i + d}g_i(1, y)$. Then $D(s) = g_1 = s^{1 + d}h$. And $D(y_i) = D(s^{-w_i}x_i) = s^{-w_i}g_i - w_iy_is^{-1}D(s) = s^d(g_i(1, y) - w_iy_ih)$. $\square$

The chart is regular because $w_1 = 1$. In it the transform is a product of the $\mathbb{G}_m$ direction $\theta_s$ and a field $P$ in $n - 1$ variables, twisted by $h$. The next lemma says that terms of higher weight do not change the smooth and multiplicative points of the new divisor.

**Lemma 5.10.7 (higher weight terms).** In the situation of Lemma 5.10.6, let $D_1 = D + E$, where every $E(x_i)$ is a polynomial whose monomials have weight greater than $w_i + d$. In the chart of Lemma 5.10.6, $D_1 = s^d(D' + sR)$ with $D' = h\theta_s + P$ and $R$ a polynomial field with $R(s) \in (s)$. Assume that $D'$ is saturated in $\widehat{\mathcal{O}}_q$ at every point $q \in V(s)$. Then:

1. $D' + sR$ is saturated at every point of $V(s)$;
2. at a point $q \in V(s)$, $D' + sR$ is singular if and only if $D'$ is singular;
3. at a singular point $q \in V(s)$ the linear parts of $D' + sR$ and $D'$ have the same eigenvalues, namely $h(q)$ and the eigenvalues of the linear part of $P$ at $q$.

So if $D_1$ is $p$-closed, the points of $V(s)$ that are smooth or multiplicative for $D'$ are smooth or multiplicative for $D' + sR$.

Node: SG000000BR · Lean: none

Status: proved here. The hypothesis on $D'$ holds when $h, P(y_2), \dots, P(y_n)$ have no common factor in $k[y]$: a common prime factor in $\widehat{\mathcal{O}}_q$ would give a component of codimension $1$ of their common zero set through $q$. Tested on $12$ random perturbations by the referee (server1 `~/ref53/mine/refC.py`).

*Proof.* A monomial of $E(x_i)$ of weight $w_i + d + e$ with $e \ge 1$ gives $s^{w_i + d + e}$ times a polynomial in $y$, so the computation of Lemma 5.10.6 gives the factor $s^{d + e}$, which is $s^{d + 1}$ times a polynomial. This is the term $s^d\,sR$, and $R(s) \in (s)$ because $E(x_1)$ contributes $s^{1 + d + e}$. Write $R(s) = sr$.

1. Work in $\widehat{\mathcal{O}}_q = k[[s, y - y(q)]]$ and let $\pi$ be a prime that divides all coefficients $s(h + sr)$ and $P(y_i) + sR(y_i)$. If $\pi$ is $s$ up to a unit, then $s$ divides every $P(y_i)$. These are free of $s$, so $P = 0$, and then $s$ divides all coefficients $sh, 0, \dots, 0$ of $D'$, against the saturation of $D'$. If $\pi \notin (s)$, then $\pi$ divides $h + sr$ and every $P(y_i) + sR(y_i)$. Its image $\bar\pi$ in $k[[y - y(q)]]$ is not zero and not a unit, and it divides $h$ and every $P(y_i)$. A prime factor of $\bar\pi$ then divides all coefficients of $D'$, against the saturation of $D'$.
2. At $q$ the coefficient of $\partial_s$ vanishes for both fields, and the coefficient of $\partial_{y_i}$ has the value $P(y_i)(q)$ for both, because $sR$ vanishes at $q$.
3. The row of $s$ in the linear part is $(h(q), 0, \dots, 0)$, because $(D' + sR)(s) = s(h + sr)$. The row of $y_i - y_i(q)$ is $dP(y_i)(q) + R(y_i)(q)\,ds$. So the matrix is block triangular, with the diagonal blocks $h(q)$ and the linear part of $P$.

The last sentence follows from Lemma 5.3.4 and Lemma 5.2.7, part 4. $\square$

**Remark 5.10.8 (the Jordan type can change).** Lemma 5.10.7 controls the eigenvalues, and not the Jordan type: the column of $s$ can change, so a point of type $(3, 1)$ of $D'$ can become a point of type $(4)$ of $D' + sR$. The referee check found this. For $12$ random perturbations $E$ of weight $w_v + 2$ to $w_v + 3$ of the field at $Q$, the point that deforms the point $Q'$ below stayed of type $(3, 1)$ in $11$ cases and became of type $(4)$ in $1$ case.

Status: computed (server1 `~/ref53/mine/refC.py`).

### The two centres $Q$ and $\Pi$

Let $E_1$ be the exceptional divisor of the blowup of $Q$, let $Z'$ be the strict transform of $V(Z)$, and put $\Pi = E_1 \cap Z'$ (note 53 calls it $S$). In the charts $a$, $t$ and $b$ of the blowup of $Q$ we use the parameters $(s, t_1, b_1, Z_1)$, where $s$ is the chosen coordinate and the other three are divided by it.

**Proposition 5.10.9 (the centres $Q$ and $\Pi$).**

1. $Q$ is a regular invariant centre that lies in the singular locus.
2. In the charts $a$, $t$ and $b$ of the blowup of $Q$, $\Pi = V(s, Z_1)$. The surface $\Pi$ does not meet the chart $Z$.
3. $E_1$, $Z'$ and $\Pi$ are invariant, $\Pi$ is regular, and $\Pi$ lies in the singular locus.
4. The singular points over $Q$ lie in $\Pi$. In particular the chart $Z$ has no singular point over $Q$.

Node: SG000000BR · Lean: none

Status: proved here, with the membership checks of parts 3 and 4 computed (server1 `~/n53/q5.py` and `q7.py`).

*Proof.* 1. $Q \in C$, and $C$ lies in the singular locus (Proposition 5.10.1, part 2). A point is always a regular centre, and it is invariant since all coefficients vanish there. 2. In the chart $a$, $Z = sZ_1$ and $E_1 = V(s)$, so $Z' = V(Z_1)$ and $\Pi = V(s, Z_1)$, which is regular. The same holds in the charts $t$ and $b$. In the chart $Z$ the strict transform $Z'$ is empty. 3. $E_1$ is invariant because $Q$ is invariant. $V(Z)$ is invariant because $D(Z) = -2bZ$, so $D(Z_1) = (D(Z) - Z_1D(s))/s \in (Z_1)$, and $Z'$ is invariant. A sum of invariant ideals is invariant. The script checks $D(s) \in (s)$, $D(Z_1) \in (Z_1)$ and that all four coefficients lie in $(s, Z_1)$, in the charts $a$, $t$ and $b$. 4. In the charts $a$, $t$ and $b$ the script checks that the zero set of the coefficients and of $s$ lies in $V(s, Z_1)$. In the chart $Z$ the Groebner basis of the coefficients and of $s$ is $\{1\}$. $\square$

The composite of the two blowups has $7$ charts. For $u \in \{a, t, b\}$ let $o_1, o_2$ be the other two of $a, t, b$.

- $W_u$: $u = s$, $o_1 = sx_1$, $o_2 = sx_2$, $Z = s^2x_3$. This is the chart $s$ of the blowup of $\Pi$ in the chart $u$. The new divisor $E_2$ is $V(s)$.
- $V_u$: $u = \sigma\zeta$, $o_1 = \sigma\zeta x_1$, $o_2 = \sigma\zeta x_2$, $Z = \sigma\zeta^2$, so $\sigma = u^2/Z$ and $\zeta = Z/u$. This is the chart $Z_1$ of the blowup of $\Pi$ in the chart $u$. The strict transform $E'_1$ of $E_1$ is $V(\sigma)$, and $E_2$ is $V(\zeta)$.
- $U_Z$: $Z = s$, $a = sx_1$, $t = sx_2$, $b = sx_3$. This is the chart $Z$ of the blowup of $Q$, where $E'_1 = V(s)$.

The *weighted blowup* of $Q$ with the weights $(a, t, b, Z) = (1, 1, 1, 2)$ has four charts. For $u \in \{a, t, b\}$ the chart $u$ is the affine space with the coordinates $(u, o_1/u, o_2/u, Z/u^2)$. The chart $Z$ is the quotient $\mathbb{A}^4/\mu_2$, where $\mu_2$ acts by $-1$ on the coordinates $(\xi, \eta_1, \eta_2, \eta_3)$ with $Z = \xi^2$, $a = \xi\eta_1$, $t = \xi\eta_2$, $b = \xi\eta_3$. Its ring is generated by $\xi^2$, $\xi\eta_i$ and $\eta_i\eta_j$, and it has one singular point, the origin.

**Proposition 5.10.10 (the two blowups resolve the weighted blowup).** The composite of the blowups of $Q$ and $\Pi$ is smooth, and it has a proper birational morphism onto the weighted blowup of $Q$ with the weights $(1, 1, 1, 2)$. This morphism is an isomorphism away from $E'_1$, and it contracts $E'_1$ to the singular point of the chart $Z$. The divisor $E_2$ maps onto the exceptional divisor of the weighted blowup.

Node: SG000000BR · Lean: none

Status: proved here.

*Proof.* The composite of two blowups of regular centres of a smooth variety is smooth. In $W_u$ the coordinates $(s, x_1, x_2, x_3) = (u, o_1/u, o_2/u, Z/u^2)$ are the coordinates of the chart $u$ of the weighted blowup, so $W_u$ maps isomorphically onto that chart, and $E_2 = V(s)$ maps onto its exceptional divisor $V(u)$. On $V_u$ and $U_Z$ the generators of the chart $Z$ are regular functions: on $V_a$, for example, $\xi^2 = Z = \sigma\zeta^2$, $\xi\eta_1 = a = \sigma\zeta$, $\eta_1^2 = a^2/Z = \sigma$, $\eta_1\eta_2 = at/Z = \sigma x_1$, and so on; on $U_Z$, $\xi^2 = s$, $\xi\eta_1 = sx_1$ and $\eta_i\eta_j = sx_ix_j$ with $x_1, x_2, x_3$ for $a, t, b$. These maps agree on overlaps, since all are the identity on the function field, so they glue to a birational morphism. It is proper because both sides are proper over $\mathbb{A}^4$. All generators vanish on $V(\sigma) \subset V_u$ and on $V(s) \subset U_Z$, so $E'_1$ maps to the origin of the chart $Z$. Away from $E'_1$: a point of $V_u$ with $\sigma \ne 0$ lies in $W_u$, since $x_3 = Z/u^2 = 1/\sigma$; and a point of $U_Z$ with $s \ne 0$ lies outside the exceptional locus, where both sides are isomorphic to $\mathbb{A}^4 \setminus \{Q\}$. So the complement of $E'_1$ is covered by the $W_u$ and by the complement of the exceptional locus, where the map is an isomorphism. $\square$

### The points over $Q$

**Proposition 5.10.11 (the points over $Q$).** After the blowups of $Q$ and $\Pi$:

1. The common factor removed from the transform is $s$ in the charts $W_u$, $\zeta$ in the charts $V_u$, and $1$ in $U_Z$.
2. $U_Z$ has no singular point over $Q$. In $V_a$ the coefficient of $\partial_{x_2}$ has the value $1$ at every point with $\sigma = 0$, so these points are smooth.
3. The only singular point over $Q$ with nilpotent linear part is the point $Q' = (s, x_1, x_2, x_3) = (0, 0, 0, 3)$ of $W_a$. It is the point $(\sigma, \zeta, x_1, x_2) = (-2, 0, 0, 0)$ of $V_a$, since $\sigma = 1/x_3 = 1/3 = -2$ in $\mathbb{F}_7$. In every other chart the Groebner basis of the coefficients, the exceptional equation and the coefficients of the characteristic polynomial of the Jacobian matrix is $\{1\}$.
4. Every point over $Q$ other than $Q'$ is smooth or multiplicative.

Node: SG000000BR · Lean: none

Status: parts 1 to 3 computed over $\mathbb{F}_7$ and valid over $k$ (server1 `~/n53/q2.py` and `q3.py`; reproduced by another route and in another chart by the referee, server1 `~/ref53/mine/refA.py`). Part 4 is proved here from parts 1 to 3.

*Proof.* Parts 1 to 3 are the outputs of the scripts. All the ideals are generated by polynomials over $\mathbb{F}_7$, and a Groebner basis over $\mathbb{F}_7$ is a Groebner basis over $k$ (Remark 5.10.12), so their zero sets over $k$ are read off from the bases. A point where all coefficients of the characteristic polynomial except the leading one vanish is a point where the linear part is nilpotent, and conversely. 4. By part 1 and the Setting, the transform divided by the removed factor is the saturated field, and it is $p$-closed. A point that is not singular is smooth. A singular point other than $Q'$ has a linear part that is not nilpotent, by part 3, so it is multiplicative by Lemma 5.3.4. $\square$

For example, in $V_b$ the origin is singular with linear part $\operatorname{diag}(2, -1, -1, -1)$, and in $V_t$ the point $(\sigma, \zeta, x_1, x_2) = (-1, 0, 0, -3)$ is singular with a linear part that is not nilpotent (server1 `~/n53/q2.py` and `q3.py`).

**Remark 5.10.12 (Groebner bases over $\mathbb{F}_7$ and over $k$).** The computed claims of this section are exact computations with polynomials over $\mathbb{F}_7$. Here is why they give statements over $k$, and what they do not give. The field $D_7$ has coefficients in $\mathbb{F}_7$, and so do all the chart maps. So every ideal that we compute has the form $I\,k[x]$ for an ideal $I$ of $\mathbb{F}_7[x]$ with explicit generators. By Buchberger's criterion [Eis95, Theorem 15.8], a finite set $G \subseteq I$ is a Groebner basis of $I$ if every S-polynomial of two elements of $G$ reduces to $0$ modulo $G$. Each of these reductions is a finite polynomial identity with coefficients in $\mathbb{F}_7$, so it also holds in $k[x]$. So $G$ is a Groebner basis of $I\,k[x]$ for the same monomial order. In particular, $G = \{1\}$ means that $I\,k[x]$ is the unit ideal: there is no point over $k$ at all, including points with coordinates outside $\mathbb{F}_7$. When the reduced basis is $\{s, x_1, x_2, x_3 - 3\}$, the zero set over $k$ is the one point $Q'$. The scripts do not search for points over $\mathbb{F}_7$. They compute ideals. What this does not give: the computations are runs of programs that use `sympy` 1.14.0, and they are not proofs checked by a proof assistant. To lower the risk of a program error, the referee of note 53 wrote independent checks that do not import the module `fp.py` of note 53, with other charts and another route, and found the same results (server1 `~/ref53/mine/refA.py` and `refB.py`). Also, a computation for $D_7$ says nothing about fields $D_7 + E$ with other coefficients (Conjecture 5.10.31).

Status: proved here, for the passage from $\mathbb{F}_7$ to $k$.

### The flag at $Q'$

We first record the logarithmic field that the chain sequence gives at a flag of type $(3, 1)$. It is the analogue of Lemma 5.3.15 for type $(4)$. Let $D_R$ be flag adapted of type $(3, 1)$ (Definition 5.3.1), with the chain $z_1, z_2, z_3$ and the singleton $w$:
$$D(z_1) = a_{11}z_1 + a_{12}z_2 + a_{13}z_3, \quad D(z_2) = a_{22}z_2 + a_{23}z_3, \quad D(z_3) = a_{33}z_3, \quad D(w) = bw,$$
with $a_{12}(0) = a_{23}(0) = 1$ and $a_{11}(0) = a_{13}(0) = a_{22}(0) = a_{33}(0) = b(0) = 0$. The surface $\Sigma = V(z_2, z_3)$ is invariant, with the parameters $x = z_1|_\Sigma$ and $w|_\Sigma$. The *restricted data* are $\psi_1 = a_{11}|_\Sigma$, $\psi_2 = a_{22}|_\Sigma$, $\psi_3 = a_{33}|_\Sigma$ and $\psi_w = b|_\Sigma$, power series in $x$ and $w$, and $J = (\psi_1, \psi_2, \psi_3, \psi_w)$. We write $\psi_v \equiv \alpha_vx + \beta_vw$ modulo $(x, w)^2$.

**Lemma 5.10.13 (the chain logarithmic field of type $(3, 1)$).** In this situation, let $\nu(z_1) < \nu(z_2) < \nu(z_3)$, so that the chain sequence ends in the toric chart $z_1 = u_1$, $z_2 = u_1u_2$, $z_3 = u_1u_2u_3$ (Theorem 5.3.7, part 3). There $D_R = G = f_1\theta_{u_1} + f_2\theta_{u_2} + f_3\theta_{u_3} + f_w\theta_w$ with
$$f_1 = a_{11} + a_{12}u_2 + a_{13}u_2u_3, \quad f_2 = a_{22} + a_{23}u_3 - f_1, \quad f_3 = a_{33} - a_{22} - a_{23}u_3, \quad f_w = b.$$

1. $F + (u_2, u_3) = (u_2, u_3) + J$, where $J$ is read with $x = u_1$.
2. The linear part matrix of $G$, in the columns $(u_1, u_2, u_3, w)$, is
$$m = \begin{pmatrix} \alpha_1 & 1 & 0 & \beta_1 \\ \alpha_2 - \alpha_1 & -1 & 1 & \beta_2 - \beta_1 \\ \alpha_3 - \alpha_2 & 0 & -1 & \beta_3 - \beta_2 \\ \alpha_w & 0 & 0 & \beta_w \end{pmatrix}.$$

Node: SG000000BR · Lean: none

Status: proved here. It is Lemma 2.2 of research note 51.

*Proof.* The formulas are Theorem 5.3.7, parts 3 and 4, with $g_1 = a_{11} + a_{12}u_2 + a_{13}u_2u_3$, $g_2 = a_{22} + a_{23}u_3$, $g_3 = a_{33}$ and $f_w = D(w)/w = b$. 1. Since $z_2, z_3 \in (u_2)$, every $a_{ij}$ is congruent to $a_{ij}(z_1, 0, 0, w)$ modulo $(u_2)$. So modulo $(u_2, u_3)$ we get $f_1 \equiv \psi_1$, $f_2 \equiv \psi_2 - \psi_1$, $f_3 \equiv \psi_3 - \psi_2$ and $f_w \equiv \psi_w$, and these generate $J$ modulo $(u_2, u_3)$. 2. The terms of $a_{ii}$ and $b$ in $z_2$ and $z_3$ have order at least $2$ in the $u$, so the linear part of $a_{ii}$ is $\alpha_iu_1 + \beta_iw$, and that of $b$ is $\alpha_wu_1 + \beta_ww$. With $a_{12}(0) = a_{23}(0) = 1$ this gives the rows. $\square$

**Proposition 5.10.14 (the point $Q'$).**

1. In $W_a$ the transform is the logarithmic extension
$$D = (2x_1 - x_2)\theta_s + P, \quad P = (-3x_1^2 + 2x_1x_2)\partial_{x_1} + (x_3 - 3 - 3x_1 - 2x_1x_2 - 3x_2^2)\partial_{x_2} + 3x_1x_3\partial_{x_3},$$
as Lemma 5.10.6 predicts.
2. Put $y = x_3 - 3$. The parameters $z_1 = x_2$, $z_2 = y - 3x_1$, $z_3 = 2x_1$, $w = s$ at $Q'$ give
$$D(z_1) = z_2 - 3z_1^2 - z_1z_3, \quad D(z_2) = z_3 - 3z_1z_3 - 2z_2z_3 + z_3^2, \quad D(z_3) = 2z_1z_3 + 2z_3^2, \quad D(w) = w(z_3 - z_1).$$
This is an algebraic flag of type $(3, 1)$, with $a_{11} = -3z_1$, $a_{12} = 1$, $a_{13} = -z_1$, $a_{22} = -2z_3$, $a_{23} = 1 - 3z_1 + z_3$, $a_{33} = 2z_1 + 2z_3$ and $b = z_3 - z_1$.
3. The restricted data are $\psi = (\psi_1, \psi_2, \psi_3, \psi_w) = (-3x, 0, 2x, -x)$. So $J \subseteq (x)$, $\alpha = (-3, 0, 2, -1)$ and $\beta = 0$.
4. $Q'$ has type $(3, 1)$, and it lies on the strict transform $V(x_1, x_2, x_3 - 3)$ of $C$.

Node: SG000000BR · Lean: none

Status: proved here, with the identities computed (server1 `~/n53/q4.py` and `q5.py`; referee check server1 `~/ref53/mine/refB.py`).

*Proof.* Parts 1 and 2 are polynomial identities, checked by the scripts. The flag conditions of Definition 5.3.1 are read off the formulas, with the coefficients $a_{ij}$ and $b$ as stated; their values at $Q'$ are $a_{12}(0) = a_{23}(0) = 1$ and $0$ for the others. 3. On $\Sigma = V(z_2, z_3)$, $\psi_1 = -3x$, $\psi_2 = 0$, $\psi_3 = 2x$ and $\psi_w = -x$. 4. The linear part is $z_1 \mapsto z_2 \mapsto z_3 \mapsto 0$, $w \mapsto 0$. The script checks that $V(x_1, x_2, x_3 - 3)$ is the strict transform of $C$ and is invariant. $\square$

**Theorem 5.10.15 ($Q'$ ends).** Let $\nu$ be a valuation centred at $Q'$ with residue field $k$. Run the chain sequence of the chain $z_1, z_2, z_3$ of Proposition 5.10.14 along $\nu$, and if it ends in the toric chart, blow up $V(u_1, u_2, u_3)$ along $\nu$. All centres are regular and invariant, and after at most $3$ blowups $D$ is smooth or multiplicative at the centre of $\nu$.

Node: SG000000BR · Lean: none

Status: proved here, from Theorem 5.3.7 and Lemma 5.3.9. It is the case $J \subseteq (x)$, $(\alpha_3, \alpha_w) \ne 0$ of Theorem 2.3 (c) of research note 51. The three blowups were also run directly (server1 `~/n53/q4.py`; referee check with independent charts, server1 `~/ref53/mine/refB.py`).

*Proof.* The point $Q'$ has $e = 1$ and a nilpotent linear part that is not $0$, and the flag of Proposition 5.10.14 is flag adapted. By Theorem 5.3.7, the centres of the chain sequence are invariant, the saturated field does not change, and a step gives a smooth ring unless $\nu(z_{j+1}) > \nu(z_j)$. So either $D$ is smooth after at most $2$ blowups, or $\nu(z_1) < \nu(z_2) < \nu(z_3)$ and we reach the toric chart. There Lemma 5.10.13 gives $G = D_R$ with
$$f_1 = u_2 - 3u_1 - u_1u_2u_3, \quad f_2 = u_3 - u_2 + 3u_1 - 3u_1u_3 - u_1u_2u_3 + u_1u_2u_3^2,$$
$$f_3 = 2u_1 - u_3 + 3u_1u_3 - 3u_1u_2u_3 - u_1u_2u_3^2, \quad f_w = -u_1 + u_1u_2u_3.$$
None of them contains $w$, and all lie in the maximal ideal, so $F \subseteq (u_1, u_2, u_3)$. Since $G$ is logarithmic, $V(u_1, u_2, u_3)$ is invariant, and it is regular. The linear part matrix is $m$ of Lemma 5.10.13 with $\alpha = (-3, 0, 2, -1)$ and $\beta = 0$:
$$m = \begin{pmatrix} -3 & 1 & 0 & 0 \\ 3 & -1 & 1 & 0 \\ 2 & 0 & -1 & 0 \\ -1 & 0 & 0 & 0 \end{pmatrix}.$$
Blow up $V(u_B)$ with $B = \{1, 2, 3\}$ along $\nu$. By Lemma 5.3.9, part 5, a bad branch needs a residue vector $\tau$ with $\tau_w = 0$, $\tau_{i_0} = 1$ for some $i_0 \in B$, and $m\tau = 0$. The last row gives $\tau_1 = 0$, then the first row gives $\tau_2 = 0$, and the third row gives $\tau_3 = 0$. This contradicts $\tau_{i_0} = 1$. So every branch is smooth or multiplicative. $\square$

**Remark 5.10.16 (the name of the second chain centre).** In the coordinates $(z_1, v_2, v_3, w)$ of the chart $z_2$ of the first blowup, with $z_2 = v_2$ and $z_3 = v_2v_3$, the second centre of the chain sequence is $V(z_1, v_2)$. It lies in the exceptional divisor $V(v_2)$. It is the intersection of the exceptional divisor with the strict transform of $V(z_1)$. The strict transform of $V(z_1, z_2)$ is a different surface, and it lies in the other chart. Definition 5.3.2 uses the original functions $z_j, z_{j+1}$ in the chart that continues, which is this centre. Note 51 calls this centre a strict transform, and note 53a corrects the name (53a F10). The scripts of note 53 and the referee check use the correct centre.

Status: a remark on names.

The direct run of the three blowups agrees with Theorem 5.10.15. After $V(z_2, z_3)$ the only nilpotent singular point over $Q'$ is the origin of the toric chart. After $V(z_1, v_2)$ the same holds. After $V(u_1, u_2, u_3)$ no chart has a nilpotent singular point over $Q'$ (server1 `~/n53/q4.py`). The referee repeated the three blowups with independent charts and found the matrix $m$ above (server1 `~/ref53/mine/refB.py`).

### $Q$ ends and $D_7$ ends

**Theorem 5.10.17 ($Q$ ends).** Let $\nu$ be a valuation centred at $Q$ with residue field $k$. Blow up $Q$. If the centre of $\nu$ lies on $\Pi$, blow up $\Pi$. If the centre of $\nu$ is then $Q'$, apply the three blowups of Theorem 5.10.15. All centres are regular and invariant, and $Q$ and $\Pi$ lie in the singular locus. After at most $5$ blowups $D$ is smooth or multiplicative at the centre of $\nu$. So $Q$ ends along every such $\nu$.

Node: SG000000BR · Lean: none

Status: proved here, with the Groebner bases of Propositions 5.10.9 and 5.10.11 computed over $\mathbb{F}_7$ and valid over $k$.

*Proof.* By Proposition 5.10.9, part 4, the centre of $\nu$ on the blowup of $Q$ is a smooth point or a point of $\Pi$. In the second case blow up $\Pi$, which is regular and invariant (Proposition 5.10.9, part 3). By Proposition 5.10.11, part 4, the centre of $\nu$ is then smooth or multiplicative, or it is $Q'$. At $Q'$ apply Theorem 5.10.15. $\square$

**Corollary 5.10.18 ($D_7$ ends).** Let $\nu$ be a valuation of $k(z_1, \dots, z_4)$ centred at the origin with residue field $k$. Then $D_7$ ends along $\nu$ after at most $7$ blowups of regular invariant centres.

Node: SG000000BR · Lean: none

Status: proved here, from Theorem 5.10.17, Theorem 5.3.16 and the computed Remark 5.9.20.

*Proof.* Blow up $P_0$. The only singular point over $P_0$ is $P_1$ (Remark 5.9.20, part 1), so either the centre of $\nu$ is smooth or it is $P_1$. Blow up $P_1$. The singular points over $P_1$ lie on $C$ (Remark 5.9.20, part 2). If the centre of $\nu$ is a point $u_1 = r$ of $C$, with $r \in k$, the field has a flag of type $(4)$ with $K = \infty$ (Remark 5.9.20, part 2, computed for a symbolic $r$; for $r \ne 0$ it also follows from $r = 1$ by Corollary 5.10.5). Since $p = 7 \ge 5$, Theorem 5.3.16, part 1, ends it after the chain sequence ($3$ blowups) and one blowup of $V(u_2, u_3, u_4)$, so after at most $2 + 4 = 6$ blowups in all. If the centre of $\nu$ is $Q$, Theorem 5.10.17 ends it after at most $2 + 5 = 7$ blowups. $\square$

**Remark 5.10.19 (a local statement).** Theorem 5.10.17 and Corollary 5.10.18 are statements along each valuation. The centres depend on $\nu$: after the blowup of $P_1$, the next centres are the chain centres of the flag at the centre of $\nu$ on $C$, or the point $Q$. So we do not construct one global sequence of blowups that makes $D_7$ smooth or multiplicative at every point, and we make no claim about one. This matches the form of target G5.2, which asks for an end along each valuation.

Status: a remark on the scope.

**Remark 5.10.20 (the divisor $E_2$ and the weights of $D_7$).** In $W_a$ the original coordinates are
$$z_1 = s^2x_1, \quad z_2 = s^3x_1^2, \quad z_3 = s^4x_1^2x_2, \quad z_4 = -s^5x_1^2(3 + 3x_1 + 3x_2^2 - x_3).$$
So the divisorial valuation of $E_2 = V(s)$ is the monomial valuation of $\mathbb{A}^4$ with the weights $(2, 3, 4, 5)$ in $(z_1, \dots, z_4)$. Indeed, write $z_i = s^{w_i}\bar u_i$ with $\bar u_i \in k(x_1, x_2, x_3)$ as displayed. If $f_0$ is a nonzero weighted homogeneous polynomial of weight $e$, then $f_0(z) = s^ef_0(\bar u)$, and $f_0(\bar u) \ne 0$ because the map $z \mapsto (s, x)$ is birational. So the value of a polynomial is the least weight of its monomials. In the same way $E_2$ is the divisor of the weighted blowup of $P_1$ with the weights $(2, 1, 2, 3)$. So the resolution of $Q$ passes through the divisor of the $\mathbb{G}_m$ weights of $D_7$. Also, by Lemma 5.10.6, the field on $W_a$ is a product of $\theta_s$ and a field $P$ in dimension $3$, twisted by $h$. The field $P$ is $p$-closed, and at $Q'$ it has type $(3)$, so $Q'$ is also in the setting of the logarithmic extensions of Section 5.6. We do not use this second route, because Theorem 5.10.15 applies directly.

Status: proved here, with the coordinates and the claims on $P$ computed (server1 `~/n53/q7.py`).

**Remark 5.10.21 (the block at $Q$ and the pair $\operatorname{inv}$).** Remark 5.9.15 asks for an invariant that drops at the end points of every block, and it notes that blocks are fixed only at flag adapted points. At a point of type $(2, 1, 1)$ with no flag, where the field is weighted homogeneous for a chosen weight vector, define the block as the weighted blowup of these weights, realized by regular invariant centres, followed by the flag blocks at the new nilpotent points. At $Q$ this block is the sequence of Theorem 5.10.17, and all its end points are smooth or multiplicative. So the variant of the pair $\operatorname{inv}$ in note 51, which also records a good flag at type $(3, 1)$, drops at $Q$ from $(2, 1, 1)$ to "good". This drop holds by the definition of the block. It is an observation, and we prove no theorem about an invariant here. Inside the block the type does not drop: it goes up from $(2, 1, 1)$ at $Q$ to $(3, 1)$ at $Q'$. The surface $\Pi$ is the plane $c = 0$ of singular points that note 51 found on the fibre of the blowup of $Q$. The $10$ centres tested at $Q$ in Remark 5.9.20 were single blowups, and the missing step was the blowup of this plane.

Status: a definition and an observation. No drop of an invariant is proved in general.

### The trace class on an invariant curve

The test of Corollary 2.6 of note 51 uses the divergence of $D$ restricted to an invariant curve. Here we show exactly how far this class is well defined. Let $z = (z_1, \dots, z_n)$ be a regular system of parameters of $\widehat{R}$, put $\omega_z = dz_1 \wedge \dots \wedge dz_n$ and $\operatorname{div}_z(D) = \sum_i\partial_{z_i}(D(z_i))$.

**Lemma 5.10.22 (the divergence).**

1. $L_D\omega_z = \operatorname{div}_z(D)\,\omega_z$, where $L_D$ is the Lie derivative on $\widehat{\Omega}^n$.
2. If $z'$ is another regular system of parameters and $U = \det(\partial z'_i/\partial z_j)$, then $\operatorname{div}_{z'}(D) = \operatorname{div}_z(D) + D(U)/U$.
3. $\operatorname{div}_z(uD) = u\operatorname{div}_z(D) + D(u)$ for $u \in \widehat{R}$.

These hold in every characteristic.

Node: SG000000A7 · Lean: none

Status: proved here, elementary.

*Proof.* 1. $L_D$ is a derivation of the exterior algebra that commutes with $d$, so $L_D\omega_z = \sum_i dz_1 \wedge \dots \wedge d(D(z_i)) \wedge \dots \wedge dz_n = \sum_i\partial_{z_i}(D(z_i))\,\omega_z$. 2. $\omega_{z'} = U\omega_z$, and $U$ is a unit. So $L_D\omega_{z'} = D(U)\omega_z + U\operatorname{div}_z(D)\omega_z = (D(U)/U + \operatorname{div}_z(D))\,\omega_{z'}$. 3. $\partial_{z_i}(uD(z_i)) = u\,\partial_{z_i}D(z_i) + D(z_i)\,\partial_{z_i}u$, and $\sum_iD(z_i)\,\partial_{z_i}u = D(u)$. $\square$

Let $\Gamma$ be a smooth invariant formal curve through the closed point, with ideal $I_\Gamma$ and $\mathcal{O}_\Gamma = \widehat{R}/I_\Gamma = k[[x]]$. Since $D(I_\Gamma) \subseteq I_\Gamma$, $D$ induces $D_\Gamma = g\,\partial_x$ on $\mathcal{O}_\Gamma$. For $f \in \widehat{R}$ write $f|_\Gamma$ for its image in $\mathcal{O}_\Gamma$. Then $D(f)|_\Gamma = g\cdot(f|_\Gamma)'$.

**Proposition 5.10.23 (the trace class modulo $(g)$).**

1. The class of $\operatorname{div}_z(D)|_\Gamma$ in $\mathcal{O}_\Gamma/(g)$ does not depend on $z$. In particular, if $g \in (x^{K + 1})$, the class modulo $x^{K + 1}$ does not depend on $z$. This is Lemma 2.5 of note 51.
2. The ideal $(g) = D_\Gamma(\mathfrak{m}_\Gamma)\mathcal{O}_\Gamma$ does not depend on the parameter $x$ of $\Gamma$. If $u$ is a unit, then $uD$ gives the same ideal $(g)$, and $\operatorname{div}(uD)|_\Gamma \equiv u|_\Gamma\operatorname{div}(D)|_\Gamma$ modulo $(g)$. So whether the class is $0$, and its order when it is not $0$, depend only on the foliation and on $\Gamma$.
3. Part 1 is sharp: no ideal smaller than $(g)$ works. If $n \ge 2$ and $g \ne 0$, some change of parameters changes $\operatorname{div}(D)|_\Gamma$ by an element of order exactly $\operatorname{ord}_x(g)$, and this element generates $(g)$. The exact set of changes is $g\cdot\operatorname{dlog}(\mathcal{O}_\Gamma^\times) = \{g\,v'/v : v \in \mathcal{O}_\Gamma^\times\}$, which is a proper additive subgroup of $(g)$ in characteristic $p$. For example, $g$ itself is never a change.
4. If $g = 0$, that is, all coefficients of $D$ vanish on $\Gamma$, then $\operatorname{div}(D)|_\Gamma$ does not depend on $z$.

Node: SG000000A7 · Lean: none

Status: proved here. Tested by `q6.py` (server1 `~/n53`) and by the referee with another method (server1 `~/ref53/mine/refD.py`), see Remark 5.10.24.

*Proof.* 1. By Lemma 5.10.22, part 2, the change is $(D(U)/U)|_\Gamma = g\,(U|_\Gamma)'/U|_\Gamma \in (g)$. 2. If $x' = xv$ with $v$ a unit, then $D_\Gamma(x') = g\,(xv)'$, and $(xv)'$ is a unit. By Lemma 5.10.22, part 3, $\operatorname{div}(uD) = u\operatorname{div}(D) + D(u)$, and $D(u)|_\Gamma \in (g)$. 3. Choose parameters with $z_1|_\Gamma = x$ and $z_2 \in I_\Gamma$, and put $z'_2 = (1 + z_1)z_2$ and $z'_i = z_i$ otherwise. Then $U = 1 + z_1$, $U|_\Gamma = 1 + x$, and the change is $g/(1 + x)$, which generates $(g)$. By the proof of part 1, every change has the form $g\,v'/v$ with $v = U|_\Gamma$ a unit, and every unit $v$ of $k[[x]]$ occurs, through $z'_2 = \tilde v z_2$ for a lift $\tilde v$ of $v$. Suppose that $g = g\,v'/v$, so $v' = v$. Write $v = \sum_na_nx^n$. The coefficient of $x^{p - 1}$ gives $pa_p = a_{p - 1}$, so $a_{p - 1} = 0$. Then $(n + 1)a_{n + 1} = a_n$ gives $a_n = 0$ for all $n < p - 1$, so $a_0 = 0$, and $v$ is not a unit. 4. The change is $g\cdot(\dots) = 0$. $\square$

So the class lives in $\mathcal{O}_\Gamma/(g)$, modulo no smaller ideal, and Lemma 2.5 of note 51 is correct as stated. Part 4 is the trace statement of Lemma 5.9.2, part 2, for curves in the singular locus.

**Remark 5.10.24 (the class depends on the curve, so the test depends on the flag).** At $Q'$, with the flag of Proposition 5.10.14, $\operatorname{div}_z(D) = (-6z_1 - z_3) + (-2z_3) + (2z_1 + 4z_3) + (z_3 - z_1) = -5z_1 + 2z_3$. On the head curve $V(z_2, z_3, w)$ we have $g = D(z_1)|_\Gamma = -3x^2$ and $\operatorname{div}(D)|_\Gamma = -5x = 2x$ modulo $x^2$. This agrees with the formula $((K + 1)c_1 + c_2 + c_3 + c_w)x^K$ of Corollary 2.6 of note 51, with $K = 1$ and $c = (-3, 0, 2, -1)$: $-6 + 0 + 2 - 1 = -5 = 2$. On the $w$ axis $V(z_1, z_2, z_3)$, which lies in the singular locus, the restriction of $\operatorname{div}(D)$ is $0$. So the class depends on the curve, and the test of Corollary 2.6 of note 51 is a test for one flag. The computed checks agree with Proposition 5.10.23. For three fields (the point $Q'$ with $p = 7$, $K = 1$; a field of the shape of Theorem 2.4 of note 51 with $p = 5$, $K = 2$; and one with $p = 7$, $K = 2$) and $40$ random changes of parameters $z' = Az + q(z)$ each, the class modulo $x^{K + 1}$ did not change in $40$ of $40$ cases, the coefficient of $x^{K + 1}$ changed in $34$, $33$ and $32$ of $40$ cases, and for $40$ random units $u$ the rule of part 2 held in $40$ of $40$ cases. This script computes $\operatorname{div}_{z'}(D) = \operatorname{tr}(J^{-1}N)$, with $J = (\partial z'_i/\partial z_j)$ and $N = (\partial D(z'_i)/\partial z_j)$, so it does not use Lemma 5.10.22. The referee used a method that does not use this chain rule formula: in $120$ of $120$ random cases the change lies in $(g)$ and equals $g\,(U|_\Gamma)'/U|_\Gamma$ to the working precision, and the change $z'_2 = (1 + z_1)z_2$ gives the order exactly $\operatorname{ord}g$ in $8$ of $8$ cases.

Status: proved here for $Q'$. The rest is computed evidence (server1 `~/n53/q6.py` and `q7.py`; server1 `~/ref53/mine/refD.py`).

### The mixed case

Return to Lemma 5.10.13, and let $M_2 = \begin{pmatrix} \alpha_3 & \beta_3 \\ \alpha_w & \beta_w \end{pmatrix}$. Theorem 5.10.15 used the case $J \subseteq (x)$, $(\alpha_3, \alpha_w) \ne 0$, where the centre $V(u_1, u_2, u_3)$ ends every branch. Note 51 (its Theorem 2.3) also ends the cases $J = 0$, $\det M_2 \ne 0$, and $J \subseteq (w)$ with $(\beta_3, \beta_w) \ne 0$, each with one coordinate centre. The *mixed case* is the remaining case: $\det M_2 = 0$, and $J$ lies neither in $(x)$ nor in $(w)$. Here we treat the part of it with $(\alpha_3, \beta_3) \ne 0$. Then $(\alpha_w, \beta_w) = \kappa(\alpha_3, \beta_3)$ for some $\kappa \in k$. (Note 53 writes $\lambda$ for $\kappa$. We use $\kappa$ because Lemma 5.3.9 uses $\lambda$ for $(m\tau)_{i_0}$.) All $f_v$ lie in the maximal ideal (Theorem 5.3.7, part 3), so the point centre $V(u_1, u_2, u_3, w)$ satisfies the hypothesis of Lemma 5.3.9.

**Proposition 5.10.25 (the mixed case).**

1. $\ker m = k\tau$ with $\tau = (\beta_3,\ \alpha_3\beta_1 - \alpha_1\beta_3,\ \alpha_3\beta_2 - \alpha_2\beta_3,\ -\alpha_3)$ in the columns $(u_1, u_2, u_3, w)$.
2. Blow up the point $V(u_1, u_2, u_3, w)$ along $\nu$. Every branch is smooth or multiplicative, except possibly the branch through the point $[\tau]$ of the exceptional $\mathbb{P}^3$.
3. Let $\beta_3 \ne 0$ and let all entries of $\tau$ be nonzero. In the chart $u_1$ the matrix $B(\tau)$ of Lemma 5.3.9 has
$$\operatorname{tr}B(\tau) = \frac{2\alpha_1\beta_3 + \alpha_2\beta_3 - \alpha_3\beta_1 - \alpha_3\beta_2 - \kappa\alpha_3\beta_3}{\beta_3}, \qquad \det B(\tau) = -\frac{\alpha_3(3\kappa - 1)(\alpha_1\beta_3 - \alpha_3\beta_1)(\alpha_2\beta_3 - \alpha_3\beta_2)}{\beta_3^2},$$
and the coefficient of $X$ in the characteristic polynomial $\det(X - B(\tau))$ is
$$\frac{3\alpha_1\alpha_2\beta_3^2 - 2\alpha_1\alpha_3\beta_2\beta_3 - 2\kappa\alpha_1\alpha_3\beta_3^2 - 2\alpha_2\alpha_3\beta_1\beta_3 - \kappa\alpha_2\alpha_3\beta_3^2 + \alpha_3^2\beta_1\beta_2 + 2\kappa\alpha_3^2\beta_1\beta_3 + \kappa\alpha_3^2\beta_2\beta_3}{\beta_3^2}.$$
So the branch through $[\tau]$ can be bad only if $3\kappa = 1$ in $k$ and the trace and the coefficient of $X$ also vanish. At $p = 3$ there is no bad branch in this case.

Node: SG000000BR · Lean: none

Status: proved here, with the formulas of part 3 computed as polynomial identities (server1 `~/n53/q8.py`; referee check server1 `~/ref53/mine/refE.py`).

*Proof.* 1. A direct check gives $m\tau = 0$. For example, the last row gives $\alpha_w\beta_3 - \beta_w\alpha_3 = \kappa(\alpha_3\beta_3 - \beta_3\alpha_3) = 0$, and the first row gives $\alpha_1\beta_3 + (\alpha_3\beta_1 - \alpha_1\beta_3) - \beta_1\alpha_3 = 0$. Conversely, let $mt = 0$. The first three rows give $t_2 = -(\alpha_1t_1 + \beta_1t_w)$, $t_3 = -(\alpha_2t_1 + \beta_2t_w)$ and $\alpha_3t_1 + \beta_3t_w = 0$, and the last row gives $\kappa(\alpha_3t_1 + \beta_3t_w) = 0$. Since $(\alpha_3, \beta_3) \ne 0$, the vector $(t_1, t_w)$ lies on a line, so $\ker m$ has dimension $1$. 2. By Lemma 5.3.9, part 5, a bad branch needs $m\tau = 0$, so its residue vector is proportional to $\tau$. 3. The formulas are polynomial identities in the entries. With all $\tau_j \ne 0$ the set $T$ of Lemma 5.3.9 is $\{2, 3, w\}$. The factors $\alpha_3$, $\alpha_1\beta_3 - \alpha_3\beta_1$ and $\alpha_2\beta_3 - \alpha_3\beta_2$ are $-\tau_w$, $-\tau_2$ and $-\tau_3$, so they are not $0$. So $\det B(\tau) = 0$ forces $3\kappa = 1$. A nilpotent $B(\tau)$ has $\det B(\tau) = 0$, trace $0$ and coefficient of $X$ equal to $0$. At $p = 3$, $3\kappa = 0 \ne 1$. $\square$

The constant coefficient of the cubic $\det(X - B(\tau))$ is $-\det B(\tau)$, and the script `q8.py` prints this constant coefficient. An earlier version of note 53 copied it as $\det B(\tau)$, without the change of sign, and note 53a corrects it (53a F3). The conclusion does not depend on the sign.

**Remark 5.10.26 (comparison with the data of note 51).** For the linear family $D(z_i) = z_{i + 1} + (\alpha_iz_1 + \beta_iw)z_i$, $D(w) = (\alpha_wz_1 + \beta_ww)w$ of note 51, the logarithmic field after the chain sequence is $G = \sum_v(mu)_v\,v\,\partial_v$, so the blowup of the point $V(u_1, u_2, u_3, w)$ is explicit. The referee compared the tie points and their Jordan types with the tie lists of note 51. All $51$ classes at $p = 5$ and all $3$ classes at $p = 3$ that use the point centre agree with Proposition 5.10.25. At $p = 5$ the $32$ generic classes, in the sense of part 3, have no tie, and none has $3\kappa = 1$. All $10$ tie classes lie outside the generic case: $8$ have $(\alpha_3, \beta_3) \ne 0$ and some $\tau_j = 0$, and $2$ have $\alpha_3 = \beta_3 = 0$. For the $8$, all $20$ recorded tie points are the point $[\tau]$ of part 1. So the data agree with Proposition 5.10.25, but the case $3\kappa = 1$ is not tested.

Status: computed (server1 `~/ref53/mine/refE.py` and `refE2.py`, against the lists `out_t31rest_p5.txt` and `out_t31rest_p3.txt` of note 51). The cases with some $\tau_j = 0$, with $\beta_3 = 0$, with $M_2 = 0$, and the tie points with $3\kappa = 1$ are open.

### Points of type (3, 1) with no flag

At a point of type $(3, 1)$ there are *companion parameters*: take $z_1$ with $L^2\bar z_1 \ne 0$, put $z_2 = D(z_1)$ and $z_3 = D(z_2)$, and take $w$ whose linear part lies in $\ker L$ and outside $k\bar z_3$. Then $D(z_1) = z_2$, $D(z_2) = z_3$, $D(z_3) = \varphi_3$ and $D(w) = \varphi_w$, with $\varphi_3, \varphi_w \in \mathfrak{m}^2$. Let $V = \langle z_1, z_2, z_3, w\rangle$, and let $\bar L$ be the derivation of $\operatorname{Sym}^2V$ with $z_1 \mapsto z_2 \mapsto z_3 \mapsto 0$ and $w \mapsto 0$.

**Lemma 5.10.27 (the tail obstruction of type $(3, 1)$).** Let $p \ne 2$. If the point has a flag of type $(3, 1)$, algebraic or formal, then the class of the quadratic part $\varphi_{3,2}$ of $\varphi_3$ in
$$Q_3 = \operatorname{Sym}^2V\big/\big(z_3V + \bar L\operatorname{Sym}^2V\big)$$
is $0$. The space $Q_3$ has dimension $3$, with basis $[z_1^2]$, $[z_1w]$, $[w^2]$.

Node: SG000000BR · Lean: none

Status: proved here, with $\dim Q_3 = 3$ also computed (server1 `~/n53/q7.py`).

*Proof.* In a flag the linear part of $z'_3$ is $L^2$ of the linear part of $z'_1$, so it lies in $k\bar z_3$ and is not $0$. After scaling, $z'_3 = z_3 + q$ with $q \in \mathfrak{m}^2$. The quadratic part of $D(z'_3)$ is $\varphi_{3,2} + \bar L(q_2)$, where $q_2$ is the quadratic part of $q$. Since $D(z'_3) = a_{33}z'_3$ with $a_{33}(0) = 0$, this quadratic part lies in $z_3V$. Modulo $z_3V = \langle z_1z_3, z_2z_3, z_3^2, z_3w\rangle$ we have $\bar L(z_1^2) = 2z_1z_2$, $\bar L(z_1z_2) = z_2^2 + z_1z_3 \equiv z_2^2$ and $\bar L(z_1w) = z_2w$, and the images of the other $7$ monomials lie in $z_3V$. Since $p \ne 2$, the space $z_3V + \bar L\operatorname{Sym}^2V$ has dimension $4 + 3 = 7$, and the quotient of the $10$ dimensional space $\operatorname{Sym}^2V$ has the stated basis. $\square$

A flag of type $(3, 1)$ needs two more conditions: $D(w') \in (w')$ for the singleton, and $D(z'_1) \in (z'_1, z'_2, z'_3)$ for the head. Lemma 5.10.27 tests only the tail. At $Q$ the obstruction is in the head (Remark 5.10.2).

**Example 5.10.28 (the point $P_1$).**

1. In the companion parameters $z_1 = y_2$, $z_2 = y_3 - y_2^2$, $z_3 = y_4 - 3y_2y_3 + 2y_2^3$, $w = x$ at $P_1$, the quadratic part of $D(z_3)$ is $3z_1z_3 - 3z_2^2 + z_2w + 2w^2$, and its class in $Q_3$ is $2[w^2] \ne 0$. So $P_1$ has no flag, algebraic or formal.
2. $F_8 = z_2z_4 + 3z_3^2 + 3z_1z_2^2 + 3z_1^4$ is a first integral of $D_7$: $D_7(F_8) = 0$. It is weighted homogeneous of weight $8$ for $(2, 3, 4, 5)$, and it spans the first integrals of weight $8$.
3. In the chart $z_1 = x$, $F_8 = x^2H$ with $H = y_2y_4 + 3x^2 + 3xy_2^2 + 3y_3^2$, and $D(H) = -2y_2H$. So $V(H)$ is an invariant hypersurface through $P_1$, of order $2$. It has an ordinary double point at $P_1$: its quadratic part $y_2y_4 + 3x^2 + 3y_3^2$ has rank $4$, so its tangent cone is a quadric cone of rank $4$. It is not a cone, since $H$ has the cubic term $3xy_2^2$.
4. In the chart $y_2$ of the blowup of $P_1$, $H = t^2Z$. So the smooth invariant hypersurface $V(Z)$ at $Q$, the tail of Remark 5.10.2, is the strict transform of $V(H)$.

Node: SG000000BR · Lean: none

Status: proved here, with the identities computed (server1 `~/n53/q7.py`; the span in part 2 by `q9.py`).

*Proof.* 1. In the basis of Lemma 5.10.27, $z_1z_3 \in z_3V$, $z_2^2 \equiv 0$ and $z_2w \equiv 0$ modulo $\bar L\operatorname{Sym}^2V$, so the class is $2[w^2]$; this does not vanish since $p \ne 2$. Parts 2 to 4 are polynomial identities, checked by the script. For part 3, $D(x^2) = 2x^2y_2$, so $D(H) = x^{-2}(D(F_8) - 2y_2F_8) = -2y_2H$. $\square$

So at $P_1$ the tail of the chain exists as a singular invariant hypersurface with an ordinary double point, and one blowup makes it smooth at $Q$. This agrees with Remark 5.9.20, part 1. Along the path of Corollary 5.10.18 the obstruction moves: $-3[z_1z_3]$ at $P_0$ (type $(4)$), $2[w^2]$ at $P_1$ (type $(3, 1)$), a head obstruction at $Q$ (type $(2, 1, 1)$), and none at $Q'$ (type $(3, 1)$ with a flag). We found no invariant built from these classes that drops at each step.

At $P_1$ the $\mathbb{G}_m$ weights $(x, y_2, y_3, y_4) = (2, 1, 2, 3)$ give the chain $y_2 \mapsto y_3 \mapsto y_4$ the weights $1, 2, 3$, so that the linear part has degree $1$, and the singleton $x$ the weight $2$, which the terms $xy_2$ and $2x^2$ fix. This suggests a weighted blowup adapted to the Jordan chain at points with no flag. We prove only a weak form of this.

**Definition 5.10.29 (reached).** The divisor of a weighted blowup is *reached by regular invariant centres* if it appears as an exceptional divisor on a model obtained by a sequence of blowups of regular invariant centres.

Status: a definition. By Remark 5.10.20 the divisor of the weighted blowup of $P_1$ with the weights $(2, 1, 2, 3)$ is $E_2$, so it is reached by the centres $P_1$, $Q$ and $\Pi$, and the path ends for $P_1$ and for $D_7$ (Corollary 5.10.18). We do not perform the weighted blowup of $P_1$, and we do not show that the model after $P_1$, $Q$ and $\Pi$ dominates it. So we do not claim that the weighted blowup of $P_1$ itself ends $P_1$.

**Proposition 5.10.30 (type $(4)$ points with an obstruction at $p = 7$).** Let $p = 7$, and let $P$ be a point of type $(4)$ of a saturated $p$-closed field $D$ with a nonzero degree $2$ obstruction (Lemma 5.9.17). Then there are companion parameters in which, after multiplication by a nonzero constant, $D = D_7 + E$, where $E(z_1) = E(z_2) = E(z_3) = 0$ and $E(z_4)$ has only monomials of weight at least $7 = w_4 + 2$ for the weights $(2, 3, 4, 5)$.

Node: SG000000BR · Lean: none

Status: proved here, from Proposition 5.9.19 and its proof.

*Proof.* Companion parameters give $D = z_2\partial_1 + z_3\partial_2 + z_4\partial_3 + \varphi\partial_4$ with $\varphi \in \mathfrak{m}^2$. By steps 1 and 2 of the proof of Proposition 5.9.19, which hold at $p = 7$, the coefficients $c_{11}$ of $z_1^2$ and $c_{12}$ of $z_1z_2$ in $\varphi$ are $0$. The monomials of weight $6$ are $z_1z_3$, $z_2^2$ and $z_1^3$, and all other monomials of $\varphi$ have weight at least $7$. By step 3 the initial form $J_4 + (c_{13}z_1z_3 + c_{22}z_2^2 + ez_1^3)\partial_4$ is $p$-closed, so $c_{22} = -3c_{13}$ and $e = 2c_{13}^2$, and the obstruction is $(c_{13} - c_{22})[z_1z_3] = 4c_{13}[z_1z_3]$. It is not $0$, so $c_{13} \ne 0$. Put $\mu = c_{13}^{-1}$, $z'_i = \mu^iz_i$ and $D' = \mu D$. Then $D'(z'_i) = z'_{i + 1}$ for $i \le 3$, and $D'(z'_4) = \mu^5\varphi$ has the weight $6$ part $z'_1z'_3 - 3z_2'^2 + 2\mu^2c_{13}^2z_1'^3 = z'_1z'_3 + 4z_2'^2 + 2z_1'^3$. The change is diagonal, so the other monomials keep weight at least $7$. $\square$

**Conjecture 5.10.31 (the perturbations of $D_7$).** Let $p = 7$. Every point as in Proposition 5.10.30 ends along every valuation with residue field $k$ after at most $7$ blowups of regular invariant centres.

Status: open.

The expected strategy, which is not part of the conjecture, follows the path of Corollary 5.10.18: the point, the new point $P_1$, then either a point of type $(4)$ with a good flag, or a point like $Q$ followed by the two centres of the weighted blowup $(1, 1, 1, 2)$ and a flag block at the point that deforms $Q'$. For a general $D_7 + E$ these objects are not defined: there may be no curve $C$ in the singular locus over $P_1$, there may be several points like $Q$ or none, and $\Pi$ needs an invariant hypersurface like $V(Z)$. Also the point that deforms $Q'$ can have type $(4)$ (Remark 5.10.8), so the last block can be the block of Theorem 5.3.16 and not only a block of type $(3, 1)$. The evidence is weak. All weights on the path are positive at $P_0$, $P_1$ and $Q$, so $E$ stays of higher weight in each chart. By Lemma 5.10.7 the smooth and multiplicative points of the last divisor in the charts $W_u$ stay smooth or multiplicative. Two steps are missing: that the centres $P_1$, $C$, $Q$ and $\Pi$ have regular invariant deformations for $D_7 + E$, and that the point that deforms $Q'$ has a flag with a block that ends. We know no $p$-closed example $D_7 + E$ in which $E$ does not come from a change of parameters or a unit multiple, so the conjecture is not tested. This leads to a sharper question.

**Question 5.10.32 (formal equivalence).** Is every saturated $p$-closed field $D_7 + E$ as in Proposition 5.10.30 formally equivalent to $uD_7$ for a unit $u$? That is, are there formal parameters $z'$ of $\widehat{R}$ and a unit $u$ of $\widehat{R}$ such that $D = uD_7$ in the parameters $z'$?

Status: open. A yes would reduce Conjecture 5.10.31 to Corollary 5.10.18, up to the use of formal instead of algebraic centres. A proof or a counterexample would settle Conjecture 5.10.31 in one direction.

**Conjecture 5.10.33 (type $(3, 1)$ points with no flag).** Let $P$ be a point of type $(3, 1)$ with no formal flag. Then there are companion parameters and positive weights $(w_1, w_1 + 1, w_1 + 2, w_w)$ for which the initial form of degree $1$ is not linear, and the divisor of the weighted blowup with these weights is reached by regular invariant centres (Definition 5.10.29), after which every point over $P$ is smooth, multiplicative, or flag adapted with a block that ends: a block for a flag of type $(3, 1)$ as in Theorem 2.3 or 2.4 of note 51, or the block of Theorem 5.3.16 at a flag of type $(4)$. Here the degree is taken for the chosen weights, and "not linear" means that the initial form of degree $1$ contains a monomial that is not linear.

Status: open. For $P_1$ it holds with the weights $(2, 1, 2, 3)$: the initial form contains $2x^2\partial_{y_4}$, the points $u_1 = r$ of $C$ other than $Q$ have flags of type $(4)$ and end by Theorem 5.3.16, part 1, and $Q'$ ends by Theorem 5.10.15 (Corollary 5.10.18). Without the flags of type $(4)$ in the statement, the instance at $P_1$ would be false (53a F2). We know no counterexample. Note 51 shows that $10$ single blowups at $Q$ do not make the type drop, and this section shows that the type can go up on a path that ends. So "the type drops at each blowup" is false along the path of Corollary 5.10.18, but this is no counterexample to an invariant at the level of blocks.

**Problem 5.10.34 (what stays open).**

1. Conjecture 5.10.31 and Question 5.10.32: the perturbations $D_7 + E$ at $p = 7$. The missing steps are the deformation of the centres $P_1$, $C$, $Q$, $\Pi$ to regular invariant centres of $D_7 + E$, and a block that ends at the point that deforms $Q'$, which can have type $(3, 1)$ or $(4)$.
2. Conjecture 5.10.33: points of type $(3, 1)$ with no formal flag in general. Only $P_1$ is done, in the sense of Definition 5.10.29. There is no general rule that picks the weights, and no general proof that the divisor of the weighted blowup is reached by regular invariant centres.
3. Points of type $(2, 1, 1)$ with no flag in general. Only $Q$ is done (Theorem 5.10.17).
4. An invariant that drops. The type goes up from $(2, 1, 1)$ to $(3, 1)$ on the path of Theorem 5.10.17. A drop holds only for blocks that contain the weighted blowup and the following flag block (Remark 5.10.21). A definition of such blocks at all points, and a proof that the pair $\operatorname{inv}$ or its variant drops with these blocks, are open.
5. The mixed case $\det M_2 = 0$: the cases with a zero entry of $\tau$, with $\beta_3 = 0$, with $M_2 = 0$, and the tie points with $3\kappa = 1$ (Proposition 5.10.25, Remark 5.10.26).
6. The $w$ direction in Theorem 2.4 of note 51, which this section does not treat.
7. A global sequence of blowups for $D_7$ (Remark 5.10.19).
8. A Lean proof of any result of this section.

Status: open.

### Exercises

1. From the formulas of Proposition 5.10.1, check $D(Z) = -2bZ$ by hand, modulo $7$.
2. Show that a field that is weighted homogeneous of degree $d$ satisfies $\sigma_\mu D\sigma_\mu^{-1} = \mu^dD$, and find the weights of $u_i = y_i/x$ in Lemma 5.10.4, part 3, from those of part 2.
3. In the chart $Z$ of the weighted blowup with the weights $(1, 1, 1, 2)$, show that the invariants of $\mu_2$ acting by $-1$ on $k[\xi, \eta_1, \eta_2, \eta_3]$ are generated by $\xi^2$, $\xi\eta_i$ and $\eta_i\eta_j$, and that the origin is the only singular point of the quotient.
4. Compute $f_1, f_2, f_3, f_w$ of Theorem 5.10.15 from Lemma 5.10.13 and the coefficients $a_{ij}$, $b$ of Proposition 5.10.14.
5. Show that $v' = v$ has no unit solution in $k[[x]]$ when $k$ has characteristic $p$, and find all solutions in characteristic $0$.
6. Check that the vector $\tau$ of Proposition 5.10.25 satisfies $m\tau = 0$, row by row.
7. Check that $\dim Q_3 = 3$ in Lemma 5.10.27, and that the classes of $z_1z_2$ and $z_2^2$ are $0$.

### What this section does not prove

- It does not end the perturbations $D_7 + E$ (Conjecture 5.10.31), and it does not answer Question 5.10.32.
- It does not end points of type $(3, 1)$ or $(2, 1, 1)$ with no flag in general (Conjecture 5.10.33, Problem 5.10.34).
- It does not give an invariant that drops at every block. The drop at $Q$ holds by the definition of the block (Remark 5.10.21).
- It does not perform the weighted blowup of $P_1$, and it does not show that the model after $P_1$, $Q$ and $\Pi$ dominates it.
- It gives no global sequence of blowups for $D_7$. Theorem 5.10.17 and Corollary 5.10.18 hold along each valuation.
- It does not treat the mixed case beyond the generic point centre.
- It gives no Lean proof.

### Status

- Proposition 5.10.1 is proved here, with the formulas computed (`q5.py`, `q1.py`). Remark 5.10.2 is proved here from Remark 5.9.20.
- Lemma 5.10.4 is proved here, with every monomial checked (`q5.py`, `q7.py`, `q1.py`). Corollary 5.10.5 and Lemmas 5.10.6 and 5.10.7 are proved here. Remark 5.10.8 is computed (`refC.py`).
- Propositions 5.10.9 and 5.10.11 are proved here, with Groebner bases computed over $\mathbb{F}_7$ and valid over $k$ (`q2.py`, `q3.py`, `q5.py`, `q7.py`; referee `refA.py`). Proposition 5.10.10 is proved here.
- Lemma 5.10.13 is proved here. Proposition 5.10.14 is proved here, with the identities computed (`q4.py`, `q5.py`; referee `refB.py`). Theorem 5.10.15 is proved here from Theorem 5.3.7 and Lemma 5.3.9, and the direct run of its three blowups is computed (`q4.py`; referee `refB.py`).
- Theorem 5.10.17 and Corollary 5.10.18 are proved here, along each valuation with residue field $k$, with the computed inputs named above and in Remark 5.9.20.
- Lemma 5.10.22 and Proposition 5.10.23 are proved here. Remark 5.10.24 is proved for $Q'$, and the rest is computed (`q6.py`, `q7.py`; referee `refD.py`).
- Proposition 5.10.25 is proved here, with the formulas of part 3 computed (`q8.py`; referee `refE.py`). Remark 5.10.26 is computed (`refE.py`, `refE2.py`).
- Lemma 5.10.27 and Example 5.10.28 are proved here, with the identities computed (`q7.py`, `q9.py`). Proposition 5.10.30 is proved here from Proposition 5.9.19.
- Conjectures 5.10.31 and 5.10.33, Question 5.10.32 and Problem 5.10.34 are open.

The scripts `q1.py` to `q9.py` and their module `fp.py` are in the folder `~/n53` on server1. They use `sympy` 1.14.0 in `~/n53/venv` and are run as `./venv/bin/python -I -B qN.py`. The referee reran all $9$ scripts in `~/ref53/orig` on server1 with equal outputs, and wrote the independent checks `rutil.py`, `refA.py` to `refE.py` and `refE2.py` in `~/ref53/mine` on server1. These do not import `fp.py`. None of the scripts is in a repository at the time of writing.

### Notes and references

- [Mat] H. Matsumura, Commutative Ring Theory (1986). Used: regular systems of parameters and completions.
- [Jac] N. Jacobson, Lectures in Abstract Algebra III. Used: derivations in characteristic $p$ and $p$-closed fields.
- [Eis95] D. Eisenbud, Commutative Algebra with a View Toward Algebraic Geometry, Springer, 1995. Used: Theorem 15.8 (Buchberger's criterion), in Remark 5.10.12.
- The results come from research note 53, with the fixes F1 to F10 of its referee report, note 53a. From note 53a we use: Conjecture 5.10.31 as a plain statement, with the expected strategy apart from it and Question 5.10.32 added (F1); Definition 5.10.29 and the weaker claim for $P_1$, and the flags of type $(4)$ in Conjecture 5.10.33 (F2); the sign of $\det B(\tau)$ and the coefficient of $X$ in Proposition 5.10.25 (F3); the resolution of the weighted blowup, the residue field $k$ and the local scope in Proposition 5.10.10 and Remark 5.10.19 (F4); the drop at $Q$ as a definition and an observation in Remark 5.10.21 (F5); "no smaller ideal" in Proposition 5.10.23 (F6); the ordinary double point of $V(H)$ in Example 5.10.28 (F7); the meaning of "saturated" in Lemma 5.10.7 (F8); the comparison with the data of note 51 in Remark 5.10.26 (F9); and the name of the second chain centre in Remark 5.10.16 (F10).
- The point $Q$, the line $C$ and the point $P_1$ come from research note 51 and note 51a (Remark 5.9.20). Lemma 5.10.13 is Lemma 2.2 of note 51, and Theorem 5.10.15 is the case (c) of its Theorem 2.3 at $Q'$. Proposition 5.10.23, part 1, is Lemma 2.5 of note 51. The formula of Corollary 2.6 of note 51 for the trace class is used only as a cross check in Remark 5.10.24.
