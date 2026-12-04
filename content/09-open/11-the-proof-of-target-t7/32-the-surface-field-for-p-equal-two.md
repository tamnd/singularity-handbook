---
title: The surface field for p equal two
nodes: []
sources: [Abh56, Mat, Kuh-book, CP08, CP09, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The surface field for p equal two

Part 1 of Problem 11.30.9 asks, for $p = 2$, for the statement of Definition 11.6.1 for the fields that contain no uniformizer of the curve $k((y))$, for example $F^2(x)$, $F^2(z + xw)$ and $F^2(x + x^2z)$, and for the fields of Problem 11.22.15, part 1. The remark before that problem names the obstruction: for $p = 2$ the natural surface field of these fields has two generators of the same value, the form $q_1 = 2$ of Definition 11.23.1, and its quadratic sequence and a bound like Lemma 11.21.6 were not known. This section gives both. It defines surface systems of type 2 (Definition 11.32.1), computes their quadratic sequence by a recursion with two steps of the index (Proposition 11.32.3), and proves the bound with the constant $C_2 = 11$ (Lemma 11.32.4). With this, the proofs of Sections 11.23, 11.26 and 11.30 go through for $p = 2$ in dimension three and in dimension four (Theorem 11.32.5). We first do dimension three, which is part 1 of Problem 11.23.12, and then dimension four by the method of Section 11.30. We prove the statement for the fields $F^2(xP + Q)$ (Corollary 11.32.8), for all the monomial fields of index $2$ and $4$ in dimension three (Corollary 11.32.9), for the fields of Problem 11.22.15, part 1, and Problem 11.21.13, part 1 (Corollary 11.32.10), and for the fields $F^2(x + G)$ (Corollary 11.32.11).

The idea is simple. For $p = 2$ the field $F^2(x)$ contains $x$ and $Y = y^2$, and in $\hat K$ we have $x/Y = u_1$ and $Y^5/x^4 - 1 = u_2^2$ exactly. So the surface field is $k(u_1, u_2^2)$. Its two generators have the same value $1$, and their quotient is $1 + u_3$, so the quadratic sequence first takes a residue $1$ and then descends four times along $u_3$. After five quadratic transforms it reaches the ring $k[u_3, u_4^2]$ of the same form, with all values divided by $4$. So the recursion moves the index $j$ by $2$, not by $1$. In characteristic 2 the identity $(1 + u)^2 = 1 + u^2$ keeps the second generator a square up to a unit, and this makes the recursion work. For odd $p$ the same recursion breaks after one step (Exercise 3).

We are honest about the value of the result. Local uniformization for the pairs of Proposition 11.19.11 and Definition 11.22.1 is already known: it is elementary (Corollary 11.20.7, part 1, and Corollary 11.22.6, part 1), and it is known for all threefolds [CP08], [CP09]. So the section gives no new case of local uniformization, of kernel K3, of the cell 5 or of Target T7. It does not prove $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$ for any pair, not even at the level $q = 2$, because other fields of finite index stay open, for example $F^4(x)$, $F^2(y + x^2z)$ and $F^2(x + x^2z/y)$ (Problem 11.32.13). Its value is the method: the surface systems, the transfer and the bounded depth all work for $p = 2$ once the surface field of type 2 has an explicit quadratic sequence and a uniform bound.

### The setting

In this section $k$ is an algebraically closed field of characteristic $p = 2$. The pair $(F, \nu)$ is the pair of Proposition 11.19.11 for $N$ and $\psi$, with $F = k(x, y, z)$, or the pair of Definition 11.22.1 for $N, \psi, N', \chi$, with $F = k(x, y, z, w)$. We put $\kappa = \operatorname{trdeg}_kF - 2$, so $\kappa = 1$ or $\kappa = 2$ is the number of transversal generators. We write $X = x^2$, $Y = y^2$, $Z = z^2$ and $W = w^2$. We use the field $K = k(x, y)$ with the valuation of Proposition 11.18.6, its completion $\hat K$, the elements $u_j$ of Section 11.18 with $u_0 = y$, $u_1 = x/y^2$, $\nu(u_j) = 2^{1-j}$ and
$$u_j = u_{j+1}^2(1 + u_{j+2}) \quad (j \ge 0),$$
and the field $k((y)) \subseteq \hat K$, on which $\nu = 2\operatorname{ord}_y$. So $y = u_1^2(1 + u_2)$ and $x = y^2u_1 = u_1^5(1 + u_2)^2$ in $\hat K$. The images of $k(y, z)$ and of $k(y, z, w)$ in $\hat K$ lie in $k((y))$ (Proposition 11.22.2, part 5, and the definition of the pair of Proposition 11.19.11). In characteristic 2 we use often that $(1 + a)^2 = 1 + a^2$ and $(1 + a)^{-4} - 1 = ((1 + a)^{-1} - 1)^4$.

We use the notions of Section 11.25: a regular model, the numbers $\lambda_R(f)$ and $\nu(\mathfrak{m}_R)$, the depth $\rho(R_0, R'', D, \alpha)$ of Definition 11.25.3, an MJ datum, and the properties (LU) and (BD). We use the sequence $(Q_i, D_i)$ of Definition 11.11.2 with its property (P), and the surface charts of Definition 11.19.1. For a regular local ring $R$ of dimension 2 we write $k[a, b]_{\mathrm{loc}}$ for the localization of $k[a, b]$ at the ideal $(a, b)$.

### Surface systems of type 2

**Definition 11.32.1 (a surface system of type 2).** Let $p = 2$, let $(F, \nu)$ be as in the setting, and let $M$ be a field with $k \subseteq M \subseteq F$ and $\operatorname{trdeg}_kM = \kappa + 2$. A *surface system of type 2* for $M$ is the following data:

1. an integer $j_0 \ge 0$;
2. elements $\sigma, \tau, \zeta_1, \dots, \zeta_\kappa \in M$ with $M = k(\sigma, \tau, \zeta_1, \dots, \zeta_\kappa)$, such that $\sigma$ and $\tau$ are algebraically independent over $k$ and $\zeta_1, \dots, \zeta_\kappa$ are algebraically independent over $L = k(\sigma, \tau)$;
3. under the embedding of $F$ into $\hat K$, two units $A, B$ of the valuation ring of $\hat K$ with
$$\sigma = u_{j_0}A, \qquad \tau = u_{j_0 + 1}^2B, \qquad \nu(A - 1) \ge 2^{-j_0}, \qquad \nu(B - 1) \ge 2^{-j_0};$$
4. an integer $r \ge 1$ and a unit $\varepsilon$ of $k[\sigma, \tau]_{\mathrm{loc}}$ with $s := \sigma^r\varepsilon$, and series $\phi_1, \dots, \phi_\kappa \in k[[S]]$ with $\zeta_i = \phi_i(s)$ in $\hat K$.

Put $\sigma_{j_0} = \sigma$ and $\tau_{j_0} = \tau$, and for $j \ge j_0$ with $j \equiv j_0 \pmod 2$ put
$$\sigma_{j+2} = \frac{\sigma_j}{\tau_j} - 1, \qquad \tau_{j+2} = \frac{\tau_j}{\sigma_{j+2}^4} - 1.$$
Put $\beta_j = 2^{-j-1}$, and define the local rings
$$P_{j,0} = k[\sigma_j, \tau_j]_{\mathrm{loc}}, \qquad P_{j,i} = k\big[\sigma_{j+2}, \tau_j/\sigma_{j+2}^{i-1}\big]_{\mathrm{loc}} \quad (1 \le i \le 4).$$
For $d \ge 0$ let $\phi_{i,\le d}$ be the sum of the terms of $\phi_i$ of degree at most $d$, and put $\zeta_{i,d} = \zeta_i - \phi_{i,\le d}(s) \in M$. For $\kappa = 1$ we write $\zeta = \zeta_1$, $\phi = \phi_1$ and $\zeta_d = \zeta_{1,d}$.

This statement is not in Lean.

Status: a definition of this project.

Lemma 11.32.2 shows that the elements are defined and nonzero. In the rest of the section the index $j$ of $\sigma_j$, $\tau_j$ and $P_{j,i}$ runs over $j_0 + 2\mathbb{N}$. The name refers to the exponent $q_1 = 2$ in part 3: the definition is Definition 11.23.1 and Definition 11.30.1 with $q_1 = 2$ in place of an odd $q_1$, and with a new recursion. The recursion of Definition 11.23.1 needs the integer $e_1 = (q_1 - 1)/2$, so it has no form for $q_1 = 2$.

**Lemma 11.32.2 (the values on the surface field).** Let a surface system of type 2 for $M$ be given, with $L = k(\sigma, \tau)$. Then for each $j \ge j_0$ with $j \equiv j_0 \pmod 2$:

1. The elements $\sigma_j$ and $\tau_j$ are defined and nonzero, $k(\sigma_j, \tau_j) = L$, and
$$\sigma_j = \tau_j(1 + \sigma_{j+2}), \qquad \tau_j = \sigma_{j+2}^4(1 + \tau_{j+2}).$$
2. In $\hat K$ write $\sigma_j = u_jA_j$ and $\tau_j = u_{j+1}^2B_j$. Then $\nu(A_j - 1) \ge 2^{-j}$ and $\nu(B_j - 1) \ge 2^{-j}$. In particular $\nu(\sigma_j) = \nu(\tau_j) = 2^{1-j} = 4\beta_j$.
3. $\Gamma_L = \mathbb{Z}[1/2]$, and $(L, \nu|_L) \in \mathcal{C}(2, k)$ with the rational rank one. The field $M$ has $[F : M] < \infty$ and $(M, \nu|_M) \in \mathcal{C}(\kappa + 2, k)$ with $\Gamma_M = \mathbb{Z}[1/2]$, and $\nu(s) = r2^{1-j_0}$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* We prove parts 1 and 2 together by induction on $j$. For $j = j_0$ part 2 is part 3 of Definition 11.32.1, and $k(\sigma_{j_0}, \tau_{j_0}) = L$. Let $j$ satisfy part 2. Then $\tau_j \ne 0$, so $\sigma_{j+2}$ is defined. Since $u_j/u_{j+1}^2 = 1 + u_{j+2}$,
$$\sigma_{j+2} = (1 + u_{j+2})\frac{A_j}{B_j} - 1 = u_{j+2} + (1 + u_{j+2})\Big(\frac{A_j}{B_j} - 1\Big).$$
Here $A_j/B_j - 1 = ((A_j - 1) - (B_j - 1))/B_j$ has a value at least $2^{-j}$. So $\sigma_{j+2} = u_{j+2}A_{j+2}$ with $A_{j+2} - 1 = (1 + u_{j+2})(A_j/B_j - 1)/u_{j+2}$, of value at least $2^{-j} - 2^{-j-1} = 2^{-j-1} \ge 2^{-j-2}$. In particular $\sigma_{j+2} \ne 0$, so $\tau_{j+2}$ is defined. Since $u_{j+1}/u_{j+2}^2 = 1 + u_{j+3}$ and $(1 + u_{j+3})^2 = 1 + u_{j+3}^2$,
$$\tau_{j+2} = (1 + u_{j+3}^2)\frac{B_j}{A_{j+2}^4} - 1 = u_{j+3}^2 + (1 + u_{j+3}^2)\big(B_jA_{j+2}^{-4} - 1\big).$$
Here $A_{j+2}^{-4} - 1 = (A_{j+2}^{-1} - 1)^4$ has a value at least $4 \cdot 2^{-j-1}$, so $B_jA_{j+2}^{-4} - 1 = (B_j - 1)A_{j+2}^{-4} + (A_{j+2}^{-4} - 1)$ has a value at least $2^{-j}$. So $\tau_{j+2} = u_{j+3}^2B_{j+2}$ with $\nu(B_{j+2} - 1) \ge 2^{-j} - \nu(u_{j+3}^2) = 2^{-j-1} \ge 2^{-j-2}$. This is part 2 for $j + 2$. The two identities of part 1 are the definitions of $\sigma_{j+2}$ and $\tau_{j+2}$, solved for $\sigma_j$ and $\tau_j$. So $\sigma_{j+2}, \tau_{j+2} \in k(\sigma_j, \tau_j)$ and $\sigma_j, \tau_j \in k(\sigma_{j+2}, \tau_{j+2})$, and $k(\sigma_{j+2}, \tau_{j+2}) = L$. The values follow from $\nu(u_j) = 2^{1-j}$ and $\nu(u_{j+1}^2) = 2^{1-j}$.

Part 3. The group $\Gamma_L$ contains $2^{1-j}$ for each $j \in j_0 + 2\mathbb{N}$. These elements generate $2^{1-j_0}\mathbb{Z}[1/4] = \mathbb{Z}[1/2]$. It lies in the value group $\mathbb{Z}[1/2]$ of $\hat K$. The residue field of $L$ lies between $k$ and the residue field $k$ of $\hat K$, and $\operatorname{trdeg}_kL = 2$ by part 2 of the definition. So $(L, \nu|_L) \in \mathcal{C}(2, k)$ with $\Gamma_L = \mathbb{Z}[1/2]$. The field $M$ lies in $F$, both have the transcendence degree $\kappa + 2$, and $F$ is finitely generated, so $[F : M] < \infty$. The value group and the residue field of $M$ lie between those of $L$ and of $\hat K$, so $(M, \nu|_M) \in \mathcal{C}(\kappa + 2, k)$ with $\Gamma_M = \mathbb{Z}[1/2]$. The values of $\sigma$ and $\tau$ are positive, so $\nu$ dominates $P_{j_0,0}$, the unit $\varepsilon$ of $P_{j_0,0}$ has the value $0$, and $\nu(s) = r\nu(\sigma) = r2^{1-j_0}$. $\square$

**Proposition 11.32.3 (the quadratic sequence of a surface field of type 2).** In the setting of Lemma 11.32.2, let $J \ge j_0$ with $J \equiv j_0 \pmod 2$. Each index $j$ below satisfies $j \ge J$ and $j \equiv J \pmod 2$.

1. The rings $P_{j,i}$ for $0 \le i \le 4$ are regular local rings of dimension 2 with residue field $k$ and fraction field $L$, and $\nu$ dominates them. Their two generators have the values $(4\beta_j, 4\beta_j)$ for $i = 0$ and $(\beta_j, (5 - i)\beta_j)$ for $1 \le i \le 4$.
2. The quadratic sequence of $P_{J,0}$ along $\nu|_L$ is
$$P_{J,0}, P_{J,1}, P_{J,2}, P_{J,3}, P_{J,4}, P_{J+2,0}, P_{J+2,1}, \dots$$
3. The least value on the maximal ideal is $4\beta_j$ on $P_{j,0}$ and $\beta_j$ on $P_{j,i}$ for $1 \le i \le 4$.
4. Let $(Q_i, D_i)$ be the sequence of Definition 11.11.2 with $Q_0 = P_{J,0}$, $D_0 = \{\sigma_J\}$ and $(x_0, y_0) = (\sigma_J, \tau_J)$. For each $j$ put $m = 5(j - J)/2$. Then $Q_m = P_{j,0}$ and $D_m = \{\omega_j\}$ with $x_m = \omega_j$, for an element $\omega_j \in \sigma_jP_{j,0}^\times$, and $\omega_J = \sigma_J$. So $J_{\{\omega_j\}} = J_{\{\sigma_j\}}$ on each regular local ring that contains $P_{j,0}$ and in which $\sigma_j$ is a parameter. For each $0 \ne h \in P_{J,0}$ there is $J_0$ such that for each $j \ge J_0$ we have $h = \sigma_j^c\eta$ with $c \in \mathbb{N}$ and $\eta \in P_{j,0}^\times$.
5. For each $i \le j$ with $i \ge j_0$ and $i \equiv j \pmod 2$ there are $\eta_i, \eta'_i \in P_{j,0}^\times$ with $\sigma_i = \sigma_j^{2^{j-i}}\eta_i$ and $\tau_i = \sigma_j^{2^{j-i}}\eta'_i$ if $i < j$.
6. Let $u = \sigma_J$, $v = \tau_J$, $S = P_{J,0}$, and let $j \ge J + 2$. Put $b = 2^{j-J}$. Then $b \ge 4$, $u$ and $v$ are $\omega_j^b$ times units of $P_{j,0}$, $\mathfrak{m}_SP_{j,0} = \omega_j^bP_{j,0}$, and $b\nu(\omega_j) = \nu(\mathfrak{m}_S) = \nu(u) = \nu(v) = 2^{1-J}$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. By Lemma 11.32.2, part 1, $k(\sigma_{j+2}, \tau_j) \ni \tau_j(1 + \sigma_{j+2}) = \sigma_j$, so $k(\sigma_{j+2}, \tau_j/\sigma_{j+2}^{i-1}) = k(\sigma_j, \tau_j) = L$. So the two generators of each ring are algebraically independent, because $\operatorname{trdeg}_kL = 2$, and each ring is the localization of a polynomial ring in two variables at the origin. It is regular of dimension 2 with residue field $k$ and fraction field $L$. By Lemma 11.32.2, part 2, $\nu(\sigma_j) = \nu(\tau_j) = 4\beta_j$ and $\nu(\sigma_{j+2}) = 4\beta_{j+2} = \beta_j$, so $\tau_j/\sigma_{j+2}^{i-1}$ has the value $(5 - i)\beta_j$. These values are positive, so $\nu$ dominates the rings.

Part 2. We apply Lemma 11.21.3 to each ring, with $a$ the generator of the smaller value. On $P_{j,0}$ take $a = \tau_j$ and $b = \sigma_j$. Then $b/a = 1 + \sigma_{j+2}$ has the residue $1$, $z = \sigma_{j+2}$, and the next ring is $k[\tau_j, \sigma_{j+2}]_{\mathrm{loc}} = P_{j,1}$. On $P_{j,i}$ with $1 \le i \le 3$ take $a = \sigma_{j+2}$ and $b = \tau_j/\sigma_{j+2}^{i-1}$. Then $b/a = \tau_j/\sigma_{j+2}^i$ has the value $(4 - i)\beta_j > 0$ and the residue $0$, and the next ring is $P_{j,i+1}$. On $P_{j,4}$ take $a = \sigma_{j+2}$ and $b = \tau_j/\sigma_{j+2}^3$, both of value $\beta_j$. Then $b/a = \tau_j/\sigma_{j+2}^4 = 1 + \tau_{j+2}$ has the residue $1$, $z = \tau_{j+2}$, and the next ring is $k[\sigma_{j+2}, \tau_{j+2}]_{\mathrm{loc}} = P_{j+2,0}$.

Part 3. In a regular local ring of dimension 2 dominated by $\nu$, the least value on the maximal ideal is the least value of two generators (proof of Lemma 11.18.3, part 1). Part 1 gives the values.

Part 4. We prove by induction on $j$ that $Q_m = P_{j,0}$, $D_m = \{\omega_j\}$ and $x_m = \omega_j$ with $\omega_j \in \sigma_jP_{j,0}^\times$. For $j = J$ this is the start: $\nu(\sigma_J) = \nu(\mathfrak{m}_{Q_0})$ by part 3, so part 1 of Definition 11.11.2 takes $x_0 = \sigma_J$, and $\omega_J = \sigma_J$. Let the claim hold for $j$, write $\omega = \omega_j$ and $y = y_m$. By part 2, $Q_{m+i} = P_{j,i}$ for $1 \le i \le 4$ and $Q_{m+5} = P_{j+2,0}$. We follow the rules of Definition 11.11.2.

- Step $m$. The element $y$ is not in $D_m = \{\omega\}$, so $D_{m+1} = \{\omega\}$. The pair $\omega, z_m$ is a regular system of parameters of $P_{j,1}$, so the least value $\beta_j$ of $P_{j,1}$ is $\min(\nu(\omega), \nu(z_m))$. Since $\nu(\omega) = 4\beta_j$, we get $\nu(z_m) = \beta_j < \nu(\omega)$. So $(x_{m+1}, y_{m+1}) = (z_m, \omega)$, and $D_{m+1} = \{y_{m+1}\}$.
- Step $m + 1$. By (P), $c_{m+1} = 0$ and $D_{m+2} = \{z_m, \omega/z_m\}$. The values are $\beta_j$ and $3\beta_j$, so $(x_{m+2}, y_{m+2}) = (z_m, \omega/z_m)$.
- Steps $m + 2$ and $m + 3$. The quotients $\omega/z_m^2$ and $\omega/z_m^3$ have the values $2\beta_j$ and $\beta_j$, so their residues are $0$. The element $y$ lies in the divisor each time, so $D_{m+3} = \{z_m, \omega/z_m^2\}$ and $D_{m+4} = \{z_m, \omega/z_m^3\}$, and $(x_{m+4}, y_{m+4}) = (z_m, \omega/z_m^3)$, because $\nu(z_m) \le \nu(\omega/z_m^3)$.
- Step $m + 4$. The quotient $\omega/z_m^4$ has the value $0$, so its residue $c_{m+4}$ is not $0$, and $D_{m+5} = \{z_m\}$. The least value of $P_{j+2,0}$ is $4\beta_{j+2} = \beta_j = \nu(z_m)$, so $x_{m+5} = z_m$.

Put $\omega_{j+2} = z_m$. It lies in the maximal ideal of $P_{j,1} = k[\sigma_{j+2}, \tau_j]_{\mathrm{loc}}$, so $z_m = a\sigma_{j+2} + b'\tau_j$ with $a, b' \in P_{j,1}$. If $a$ were in the maximal ideal, then $\nu(z_m) \ge \min(\nu(a) + \beta_j, 4\beta_j) > \beta_j$. So $a$ is a unit. By Lemma 11.32.2, part 1, $\tau_j = \sigma_{j+2}^4(1 + \tau_{j+2})$, so $z_m = \sigma_{j+2}\big(a + b'\sigma_{j+2}^3(1 + \tau_{j+2})\big)$, and the second factor is a unit of $P_{j+2,0}$, because $P_{j,1} \subseteq P_{j+2,0}$ is a local inclusion. So $\omega_{j+2} \in \sigma_{j+2}P_{j+2,0}^\times$. This proves the induction step, and $m + 5 = 5(j + 2 - J)/2$.

The ideal $J_D(f)$ is generated by $w\partial_wf$ for $w \in D$ and by the derivative along the other parameter, and the logarithmic derivations along $\omega_j$ depend only on the ideal $\omega_jR = \sigma_jR$. So $J_{\{\omega_j\}} = J_{\{\sigma_j\}}$. For the last claim, Lemma 11.11.5 gives $m_1$ such that $h$ is a unit times a monomial in $D_i$ for each $i \ge m_1$. For $i = 5(j - J)/2 \ge m_1$ we get $h = \omega_j^c\eta'' = \sigma_j^c\eta$ with units $\eta'', \eta$ of $P_{j,0}$.

Part 5. By Lemma 11.32.2, part 1, $\sigma_i = \sigma_{i+2}^4(1 + \tau_{i+2})(1 + \sigma_{i+2})$ and $\tau_i = \sigma_{i+2}^4(1 + \tau_{i+2})$, where the factors $1 + \tau_{i+2}$ and $1 + \sigma_{i+2}$ are units of $P_{i+2,0}$. By induction on $(j - i)/2$, $\sigma_i$ is $\sigma_j^{4^{(j-i)/2}} = \sigma_j^{2^{j-i}}$ times a unit of $P_{j,0}$, and so is $\tau_i$ for $i < j$, because $P_{i+2,0} \subseteq P_{j,0}$ is a local inclusion.

Part 6. By part 5 with $i = J$, $u$ and $v$ are $\sigma_j^b$ times units of $P_{j,0}$, because $j > J$. By part 4, $\sigma_j$ is $\omega_j$ times a unit. So $\mathfrak{m}_SP_{j,0} = (u, v)P_{j,0} = \omega_j^bP_{j,0}$. Also $b \ge 2^2 = 4$, and $b\nu(\omega_j) = 2^{j-J}2^{1-j} = 2^{1-J} = \nu(u) = \nu(v)$. $\square$

So the quadratic sequence has a period of five rings, and the index $j$ moves by $2$ in each period. One period of Definition 11.11.2 from $P_{j,0}$ was also followed by a computer for the system of $F^2(x)$, with the residues $1, 0, 0, 0, 1$ and the divisors of sizes $1, 2, 2, 2, 1$. At $j = J$ the ideal $\mathfrak{m}_S$ is not principal in $P_{J,0}$, so part 6 needs $j \ge J + 2$.

### The bound on the surface

**Lemma 11.32.4 (a uniform bound for type 2).** In the setting of Lemma 11.32.2, let $J \ge j_0$ with $J \equiv j_0 \pmod 2$, $u = \sigma_J$, $v = \tau_J$ and $S = P_{J,0}$, with the derivations $\partial_u$ and $\partial_v$ of $S$. Let $f_0 \in S \setminus L^2$, and put $\lambda_0 = \min(\nu(\partial_uf_0), \nu(\partial_vf_0))$. Let $D_0$ be a normal crossings divisor of $S$, and let $(Q_i, D_i)$ be the sequence of Definition 11.11.2 with $Q_0 = S$. Let $m \ge 0$ with $D_m \ne \emptyset$ and $J_{D_m}(f_0) = w^\alpha Q_m$, where $w^\alpha$ is a monomial in the elements of $D_m$. Then $\lambda_0 < \infty$ and
$$\nu(w^\alpha) \le \lambda_0 + \frac{127}{12}2^{-J} \le \lambda_0 + C_2, \qquad C_2 = 11.$$

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* The proof is the proof of Lemma 11.21.6, with new estimates. *Finiteness* is as there, by Lemma 11.4.3, part 4.

*The parameters of $Q_m$.* By Proposition 11.32.3, part 2, $Q_m$ is a ring $P_{j,i}$ with $j \ge J$. We apply Lemma 11.18.3 to $(L, \nu|_L)$ with a regular system $u', v'$ of $Q_m$ in which $u'$ has the least value $a'$ and $\nu(v')$ is not an integer multiple of $a'$. Then part 3 of that lemma gives $b = \nu(v')$, and part 2 gives $\nu(z) \le b$ for each $z \in \mathfrak{m} \setminus \mathfrak{m}^2$. We use Lemma 11.32.2, part 1, at $j$ and at $j + 2$.

- On $P_{j,0}$ take $u' = \tau_j$ and $v' = \sigma_j - \tau_j = \tau_j\sigma_{j+2}$. Then $a' = 4\beta_j$ and $\nu(v') = 5\beta_j$. So $b = 5\beta_j \le \frac{5}{2}2^{-J}$.
- On $P_{j,i}$ with $1 \le i \le 4$ write $\sigma = \sigma_{j+2}$. We have $\tau_j/\sigma^{i-1} = \sigma^{5-i}(1 + \tau_{j+2})$ and $\tau_{j+2} = \sigma - \tau_{j+2}\sigma_{j+4}$, so
$$v' := \frac{\tau_j}{\sigma^{i-1}} - \sigma^{5-i} - \sigma^{6-i} = -\sigma^{5-i}\tau_{j+2}\sigma_{j+4}.$$
Take $u' = \sigma$ and this $v'$. Then $a' = \beta_j$ and $\nu(v') = (5 - i)\beta_j + \beta_j + \beta_j/4 = (25/4 - i)\beta_j$. So $b = (25/4 - i)\beta_j \le \frac{21}{4}\beta_j \le \frac{21}{8}2^{-J}$.

With $\{w_1, w_2\} = \{x_m, y_m\}$ we get $\nu(w_1w_2) \le \frac{21}{4}2^{-J}$.

*The determinant.* As in the proof of Lemma 11.20.5, the determinant $\Delta$ of the matrix that writes $du, dv$ in the basis $dw_1, dw_2$ is $\varepsilon x_0x_1 \cdots x_{m-1}$ with a unit $\varepsilon$ of $Q_m$, and $\nu(x_i)$ is the least value on the maximal ideal of $Q_i$. By Proposition 11.32.3, parts 2 and 3, for each $j$ the five rings $P_{j,0}, \dots, P_{j,4}$ contribute $4\beta_j + 4\beta_j = 8\beta_j = 4 \cdot 2^{-j}$. So
$$\nu(\Delta) \le \sum_{t \ge 0}4 \cdot 2^{-J-2t} = \frac{16}{3}2^{-J}.$$

*The comparison* is word for word as in the proof of Lemma 11.20.5: one of $w_1w_2\Delta\,\partial_uf_0$ and $w_1w_2\Delta\,\partial_vf_0$ lies in $w^\alpha Q_m$ and has the value $\nu(w_1w_2) + \nu(\Delta) + \lambda_0$. So $\nu(w^\alpha) \le \lambda_0 + (\frac{21}{4} + \frac{16}{3})2^{-J} = \lambda_0 + \frac{127}{12}2^{-J}$, and $\frac{127}{12} < 11$. $\square$

The values of $v'$ are not integer multiples of $a'$, because the ratios $5/4$ and $25/4 - i$ are not integers. This is where the second step of the recursion enters: on $P_{j,i}$ the obvious second generator $\tau_j/\sigma_{j+2}^{i-1}$ has the value $(5 - i)\beta_j$, an integer multiple of $\beta_j$, and we must subtract two terms to reach the true contact.

### Bounded depth and the transfer

**Theorem 11.32.5 (bounded depth for surface systems of type 2).** Let $p = 2$, and let $M_0 \subseteq F$ be a field with a surface system of type 2, with the data of Definition 11.32.1.

1. The statement of Definition 11.6.1 holds for $M_0$, each affine model $A$ of $M_0/k$ and each $f \in A \setminus M_0^2$.
2. Let $\mathcal{A}$ be the set of the affine models $A_0$ of Lemma 11.26.1, part 3, for $\kappa = 1$, or of Lemma 11.30.2, part 3 (c), for $\kappa = 2$, for all the triples $(J, e, d)$ with $J \ge j_0$, $J \equiv j_0 \pmod 2$ and $e\nu(\sigma_J) < (d + 1)\nu(s)$, with $u = \sigma_J$, $v = \tau_J$ and $S = P_{J,0}$. Then $\mathcal{A}$ is a set of regular models of $M_0$ with the properties (LU) and (BD) of Definition 11.25.3, with
$$\sigma_{A_0}(\lambda) = 1 + \left\lfloor\frac{2\lambda + 11}{\nu(\mathfrak{m}_S)}\right\rfloor, \qquad \nu(\mathfrak{m}_S) = 2^{1-J}.$$
More exactly, let $A_0 \in \mathcal{A}$ and $f \in A_0 \setminus M_0^2$. There are $j \ge J + 2$ with $j \equiv J \pmod 2$, a good stage at the ring $P_{j,0}$ and an MJ datum $(A'', \{\omega\}, \mu)$ for $f$ over $A_0$, with $\omega = \omega_j$ of Proposition 11.32.3, part 4, such that $\nu(\omega^\mu) \le 2\lambda_T(f) + 11$ and $\rho(T, R'', \{\omega\}, \mu) \le \sigma_{A_0}(\lambda_T(f))$.
3. Let $M$ be a field with $M_0 \subseteq M \subseteq F$ such that $M/M_0$ is finite and separable and $M$ lies in the henselization of $(M_0, \nu|_{M_0})$. Then the statement of Definition 11.6.1 holds for $M$, each affine model $A$ of $M/k$ and each $f \in A \setminus M^2$.

This statement is not in Lean. The statement $\mathrm{MJ}(F, \nu)$ is the Prop `Singularity.MonomialJacobian`, and the log Jacobian ideal is `Singularity.derivationIdeal`.

Status: result of this project, not in a journal. No outside referee has read this proof. It rests on Lemma 11.32.2, Proposition 11.32.3 and Lemma 11.32.4, and on the proofs of Sections 11.21, 11.23, 11.26 and 11.30, which are results of this project.

*Proof.* For $\kappa = 1$ we repeat the proofs of Lemma 11.23.2, part 4, Theorem 11.23.3, Lemma 11.26.1, Theorem 11.26.3 and Corollary 11.26.4. For $\kappa = 2$ we repeat the proofs of Lemma 11.30.2, parts 2 to 5, Theorem 11.30.3 and Corollary 11.30.4. These proofs, with the proofs of Lemmas 11.21.7 and 11.21.8 that they call, use the surface system only through the following facts.

- (i) $L = k(\sigma_J, \tau_J)$ for each admissible $J$, $\Gamma_L = \mathbb{Z}[1/2]$ with the rational rank one, $\nu(\sigma_J) = 2^{1-J}$, $[F : M_0] < \infty$, $(M_0, \nu|_{M_0}) \in \mathcal{C}(\kappa + 2, k)$ and $\nu(s) = r2^{1-j_0}$. Here this is Lemma 11.32.2.
- (ii) Each nonzero element of $P_{j_0,0}$ is a power of $\sigma_J$ times a unit of $P_{J,0}$ for all large $J$, and $\sigma = \sigma_J^{2^{J-j_0}}\eta_0$ with $\eta_0 \in P_{J,0}^\times$. Here this is Proposition 11.32.3, parts 4 and 5, with $J$ in $j_0 + 2\mathbb{N}$.
- (iii) The bound of Lemma 11.21.6 on $P_{J,0}$ with a constant $C$. Here this is Lemma 11.32.4 with $C = C_2 = 11$.
- (iv) Lemma 11.26.2: a stage $m$ with $Q_m = P_{j,0}$ and $D_m$ of one element for each large $j$, with $\mathfrak{m}_SP_{j,0} = \omega^bP_{j,0}$ and $b\nu(\omega) = \nu(\mathfrak{m}_S)$. Here this is Proposition 11.32.3, parts 4 and 6, with $m = 5(j - J)/2$, $j \ge J + 2$, $j \equiv J \pmod 2$, and $\omega_j$ in place of $\sigma_j$.
- (v) Parts 2 and 4 of the data: $M_0 = L(\zeta_1, \dots, \zeta_\kappa)$ with $\zeta_i = \phi_i(s)$ and $s = \sigma^r\varepsilon$. These are parts 2 and 4 of Definition 11.32.1.

The proofs do not use that $q_1$ is odd or the form of the recursion, except through (i) to (iv). We give the changes. In the proofs of the charts, $J$ runs over $j_0 + 2\mathbb{N}$, and the monomialization of (ii) gives such a $J$. In Step 1 of the proofs of Theorems 11.26.3 and 11.30.3 we choose $j \ge J + 2$ with $j \equiv J \pmod 2$ and $m = 5(j - J)/2 \ge m_0$. Then $Q_m = P_{j,0}$ and $D_m = \{\omega\}$ with $\omega = \omega_j$, and Corollary 11.19.9 and Theorem 11.19.7 apply at this good stage, because the value group of $L$ has the rational rank one. In the case of vanishing transversal derivatives, Lemma 11.32.4 gives $\nu(\omega^\alpha) \le \lambda_T + 11$. In Step 2, $u, v \in \omega^bP_{j,0}$ with $b = 2^{j-J}$ (Proposition 11.32.3, part 6), and each $t_i = \omega^\gamma y'_i$. So $\mathfrak{m}_TR'' \subseteq \omega^{\min(b, \gamma)}R''$, and Lemma 11.25.4 gives $\rho = 1$ if $\gamma = 0$, $\rho \le 1 + \lfloor\mu/\gamma\rfloor \le 3$ if $1 \le \gamma < b$, and $\rho \le 1 + \lfloor\mu/b\rfloor = 1 + \lfloor\nu(\omega^\mu)/\nu(\mathfrak{m}_S)\rfloor \le \sigma_{A_0}(\lambda_T)$ if $\gamma \ge b$. Finally $\nu(\mathfrak{m}_S) = 2^{1-J} \le 2$, so $\sigma_{A_0}(\lambda) \ge 1 + \lfloor 11/2\rfloor = 6 > 3$ for each $\lambda \ge 0$. This gives parts 1 and 2. Part 3 follows from part 2 and Theorem 11.25.5 with $n = \kappa + 2$, because $[F : M] < \infty$ and $(F, \nu) \in \mathcal{C}(\kappa + 2, k)$. $\square$

So the depth step and the transfer are not the obstruction for $p = 2$, as the remark before Problem 11.30.9 says. Once the surface field has an explicit sequence with stages where one exceptional curve passes through the center, and a uniform bound, the rest of the method needs no change.

### Surface systems from one generator

**Lemma 11.32.6 (Lemmas A2 and B2).** Let $p = 2$, let $(F, \nu)$ be as in the setting, and let $Y = y^2$. Let $\zeta_1, \dots, \zeta_\kappa \in F$ with $\zeta_i = \phi_i(Y)$ in $\hat K$ for series $\phi_i \in k[[S]]$.

1. (A2) Let $m \in \mathbb{Z}$ and $n = 2m + 5$, and let $h \in F$ with $h = xy^m\Theta$ in $\hat K$, where $\Theta$ is a unit with $\nu(\Theta - 1) \ge 1$. Assume that $M := k(h, Y, \zeta_1, \dots, \zeta_\kappa)$ has $\operatorname{trdeg}_kM = \kappa + 2$. Choose $a', b' \in \mathbb{Z}$ with $a'n + 4b' = 1$, and put
$$\sigma = h^{a'}Y^{b'}, \qquad \tau = \frac{Y^n}{h^4} - 1.$$
Then $\sigma = u_1(1 + u_2)^\ell\Theta^{a'}$ with $\ell = a'(m + 2) + 2b'$ and $2\ell + a' = 1$, and $\tau = u_2^2 + (1 + u_2^2)(\Theta^{-1} - 1)^4$. The data $j_0 = 1$, $\sigma$, $\tau$, $\zeta_1, \dots, \zeta_\kappa$, $r = 4$, $\varepsilon = (1 + \tau)^{a'}$ and $s = Y = \sigma^4(1 + \tau)^{a'}$ form a surface system of type 2 for $M$, with $h = \sigma^n(1 + \tau)^{-b'}$.
2. (B2) Let $h \in F$ with $h = \lambda y^\mu\theta_Q + xy^m\theta_P$ in $\hat K$, where $\lambda \in k^\times$, $m, \mu \in \mathbb{Z}$, $\mu$ is odd, $\delta := m + 2 - \mu \ge 0$, and $\theta_P, \theta_Q$ are units of $k[[y]]$ with $\theta_P(0) = \theta_Q(0) = 1$. Assume that $M := k(h, Y, \zeta_1, \dots, \zeta_\kappa)$ has $\operatorname{trdeg}_kM = \kappa + 2$. Choose $\alpha, \gamma$ with $\alpha\mu + 2\gamma = 1$, and define $\phi_Q$, $\Phi$, $\sigma_0$, $\rho_1$ and $\tau_0$ by the formulas of Lemma 11.23.5 with $q = 2$. Then the data $j_0 = 0$, $\sigma = \sigma_0$, $\tau = \tau_0$, $\zeta_1, \dots, \zeta_\kappa$, $r = 2$, $\varepsilon = \rho_1^{-\alpha}$ and $s = Y$ form a surface system of type 2 for $M$, with $\nu(B - 1) \ge 2$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. The integer $n$ is odd, so $a', b'$ exist. In $\hat K$, $h = u_1^5(1 + u_2)^2u_1^{2m}(1 + u_2)^m\Theta = u_1^n(1 + u_2)^{m+2}\Theta$ and $Y = u_1^4(1 + u_2)^2 = u_1^4(1 + u_2^2)$. So
$$\sigma = u_1^{a'n + 4b'}(1 + u_2)^{a'(m+2) + 2b'}\Theta^{a'} = u_1(1 + u_2)^\ell\Theta^{a'},$$
and $2\ell + a' = a'(2m + 5) + 4b' = 1$. Also $Y^n/h^4 = (1 + u_2)^{2n - 4m - 8}\Theta^{-4} = (1 + u_2)^2\Theta^{-4} = (1 + u_2^2)\Theta^{-4}$, so
$$\tau = (1 + u_2^2)\Theta^{-4} - 1 = u_2^2 + (1 + u_2^2)(\Theta^{-1} - 1)^4.$$
So $\sigma = u_1A$ with $A = (1 + u_2)^\ell\Theta^{a'}$ and $\nu(A - 1) \ge \min(\nu(u_2), \nu(\Theta - 1)) \ge 1/2 = 2^{-1}$, and $\tau = u_2^2B$ with $B - 1 = (1 + u_2^2)(\Theta^{-1} - 1)^4/u_2^2$ of value at least $4 - 1 = 3$. This is part 3 of Definition 11.32.1 with $j_0 = 1$. We have $1 + \tau = Y^nh^{-4}$, so
$$\sigma^4(1 + \tau)^{a'} = h^{4a'}Y^{4b'}Y^{na'}h^{-4a'} = Y, \qquad \sigma^n(1 + \tau)^{-b'} = h^{a'n}Y^{b'n}Y^{-nb'}h^{4b'} = h.$$
So $L = k(\sigma, \tau) = k(h, Y)$. The $\kappa + 2$ generators of $M$ are algebraically independent, because $\operatorname{trdeg}_kM = \kappa + 2$. So $\sigma, \tau$ are algebraically independent, and $\zeta_1, \dots, \zeta_\kappa$ are algebraically independent over $L$. This is part 2. The element $\varepsilon = (1 + \tau)^{a'}$ is a unit of $k[\sigma, \tau]_{\mathrm{loc}}$, $s = Y = \sigma^4\varepsilon$, and $\zeta_i = \phi_i(Y) = \phi_i(s)$. This is part 4.

Part 2. The computations in the proof of Lemma 11.23.5 work word for word for $q = 2$. That proof uses an odd $q$ only at two places. It needs $\gcd(\mu, q) = 1$, which holds here because $\mu$ is odd. And its conclusion is a surface system of Definition 11.23.1, which needs an odd $q_1$. This is why the remark before Problem 11.30.9 says that the lemma does not apply with $q = 2$. All its other steps use only the Frobenius map for $q$, the values in $\hat K$ and the series $\Phi$, and these hold for $q = 2$. They give $\sigma_0 = u_0A$ with $\nu(A - 1) \ge 1$ and $\tau_0 = u_1^2B$ with $\nu(B - 1) \ge q = 2$, and $L = k(\sigma_0, \tau_0) = k(h, Y)$. This is part 3 of Definition 11.32.1 with $j_0 = 0$. The element $\rho_1$ lies in $k[\sigma_0, \tau_0]$ with the constant term $1$, so $\varepsilon = \rho_1^{-\alpha}$ is a unit and $s = Y = \sigma_0^2\varepsilon$. Parts 2 and 4 follow as in part 1. $\square$

We take $a' = 1$ if $n \equiv 1 \pmod 4$ and $a' = -1$ if $n \equiv 3 \pmod 4$. For $h = x$ we have $m = 0$, $n = 5$, $a' = 1$ and $b' = -1$, so $\sigma = x/Y = u_1$ and $\tau = Y^5/x^4 - 1 = u_2^2$ exactly. Then $\sigma_j = u_j$ and $\tau_j = u_{j+1}^2$ for each odd $j$ (Exercise 1).

**Theorem 11.32.7 (the fields $k(h, Y, \zeta_1, \dots, \zeta_\kappa)$ for $p = 2$).** Let $p = 2$, let $(F, \nu)$ be as in the setting, and let $P, Q \in k(y, z)$ for $\kappa = 1$, or $P, Q \in k(y, z, w)$ for $\kappa = 2$, with $P \ne 0$. Put $h = xP + Q$ and write $P \mapsto \lambda_Py^m\theta_P$ and $Q \mapsto \sum_ic_iy^i$ in $k((y))$, with $\lambda_P \in k^\times$, $m \in \mathbb{Z}$ and $\theta_P \in k[[y]]$ with $\theta_P(0) = 1$. Let $Y = y^2$, and let $\zeta_1, \dots, \zeta_\kappa \in F$ with $\zeta_i \mapsto \phi_i(Y)$ for series $\phi_i \in k[[S]]$, such that $M = k(h, Y, \zeta_1, \dots, \zeta_\kappa)$ has the transcendence degree $\kappa + 2$. Let $\mu_0$ be the least odd $i$ with $c_i \ne 0$, or $\mu_0 = \infty$ if no such $i$ exists.

1. If $\mu_0 \le m + 2$, then Lemma 11.32.6, part 2, applies to $h' = (h - \sum_{i < \mu_0}c_iY^{i/2})/\lambda_P$, and gives a surface system of type 2 for $M$.
2. If $\mu_0 > m + 2$, then Lemma 11.32.6, part 1, applies to $h' = (h - \sum_{i \le m+2}c_iY^{i/2})/\lambda_P$, and gives a surface system of type 2 for $M$.

So in each case Theorem 11.32.5 gives the statement of Definition 11.6.1 for $M$, and a set of regular models of $M$ with (LU) and (BD).

This statement is not in Lean. The statement $\mathrm{MJ}(F, \nu)$ is the Prop `Singularity.MonomialJacobian`.

Status: result of this project, not in a journal. No outside referee has read this proof. Unlike Theorem 11.23.7, part 2, there is no gap: the two cases cover every $P, Q$.

*Proof.* The images of $P$ and $Q$ lie in $k((y))$, so $Q$ has only finitely many $c_i \ne 0$ with $i < 0$, and the sums are finite. In both cases each index $i$ of the sum with $c_i \ne 0$ is even, because $i < \mu_0$. So the sum is $\sum c_iy^i \in k[Y, Y^{-1}]$, and $k(h', Y, \zeta_1, \dots) = M$.

Part 1. Here $\mu_0$ is finite and odd, and $h' = \lambda y^{\mu_0}\theta_Q + xy^m\theta_P$ in $\hat K$ with $\lambda = c_{\mu_0}/\lambda_P$ and $\theta_Q = \sum_{i \ge \mu_0}c_iy^{i - \mu_0}/c_{\mu_0}$, so $\theta_Q(0) = 1$. Also $\delta = m + 2 - \mu_0 \ge 0$. This is the hypothesis of Lemma 11.32.6, part 2, with $\mu = \mu_0$.

Part 2. Here $h' = xy^m\Theta$ with
$$\Theta = \theta_P + \frac{1}{\lambda_P}\sum_{i > m + 2}c_i\frac{y^{i-m}}{x} = \theta_P + \frac{1}{\lambda_Pu_1}\sum_{i > m+2}c_iy^{i-m-2},$$
because $x = y^2u_1$. The series has a value at least $2$ and $\nu(u_1) = 1$, and $\nu(\theta_P - 1) \ge 2$. So $\nu(\Theta - 1) \ge 1$, and Lemma 11.32.6, part 1, applies. $\square$

### The fields of Problem 11.30.9, part 1

**Corollary 11.32.8 (the fields $F^2(xP + Q)$).** Let $p = 2$, let $(F, \nu)$ be as in the setting, and let $P, Q \in k(y, z)$ for $\kappa = 1$, or $P, Q \in k(y, z, w)$ for $\kappa = 2$, with $P \ne 0$. Put $h = xP + Q$ and $M = F^2(h)$. Then the statement of Definition 11.6.1 holds for $M$, each affine model $A$ of $M/k$ and each $f \in A \setminus M^2$. Here $[F : M] = 4$ for $\kappa = 1$ and $[F : M] = 8$ for $\kappa = 2$. This holds in particular for $F^2(x)$, $F^2(xz)$ and $F^2(z + cx)$ with $c \in k^\times$, and for $\kappa = 2$ also for $F^2(z + xw)$.

This statement is not in Lean. The statement $\mathrm{MJ}(F, \nu)$ is the Prop `Singularity.MonomialJacobian`.

Status: result of this project, not in a journal. No outside referee has read this proof. It rests on Theorem 11.32.7 and Theorem 11.32.5.

*Proof.* This is the proof of Corollary 11.30.6, part 1, for $p = 2$. Put $\zeta_1 = Z/Y^N$, and for $\kappa = 2$ also $\zeta_2 = W/Y^{N'}$. In $\hat K$, $\zeta_1 = \psi^2 = \phi_1(Y)$ with $\phi_1(S) = \sum_i\psi_i^2S^i$, and $\zeta_2 = \chi^2 = \phi_2(Y)$ with $\phi_2(S) = \sum_i\chi_i^2S^i$. Then $h^2 = XP^2 + Q^2$ with $P^2, Q^2 \in k(Y, Z, W)$ and $P^2 \ne 0$, so $X \in k(h, Y, \zeta_1, \dots)$ and $M = k(h, Y, \zeta_1, \dots, \zeta_\kappa)$. The derivation $\partial_x$ of $F$ over $k(y, z, w)$ has $\partial_xh = P \ne 0$, so $h \notin F^2$ and $[M : F^2] = 2$. Since $[F : F^2] = 2^{\kappa + 2}$ [Mat, Section 26], $[F : M] = 2^{\kappa + 1}$, and $M$ has the transcendence degree $\kappa + 2$. Theorem 11.32.7 gives a surface system of type 2, and Theorem 11.32.5, part 1, gives the statement. For $F^2(z + xw)$ take $P = w \mapsto y^{N'}\chi$ and $Q = z$, so $m = N'$. $\square$

**Corollary 11.32.9 (the monomial fields for $p = 2$ in dimension three).** Let $p = 2$, and let $(F, \nu)$ be the pair of Proposition 11.19.11 for $N$ and $\psi$. Then the statement of Definition 11.6.1 holds for each field $M$ with $F^2 \subseteq M \subseteq F$ that is generated over $F^2$ by monomials $x^ay^bz^c$, each affine model and each $f \notin M^2$. There are seven such fields of index $2$ and seven of index $4$. This includes $F^2(x)$, $k(x^2, y, z)$, $k(x^2, y, z^2)$ and $F^2(xz)$ of part 1 of Problem 11.23.12.

This statement is not in Lean. The statement $\mathrm{MJ}(F, \nu)$ is the Prop `Singularity.MonomialJacobian`.

Status: result of this project, not in a journal. No outside referee has read this proof. It rests on Corollary 11.32.8, Corollary 11.32.10, Theorem 11.32.5, Theorem 11.23.7, part 1, Corollary 11.21.11, Theorem 11.20.6 and Corollary 11.20.8.

*Proof.* We follow the case analysis of the proof of Corollary 11.23.9 for $p = 2$. The monomial fields correspond to the subspaces $V$ of $\mathbb{F}_2^3$ of the exponent vectors $(a, b, c)$ modulo $2$. The field of index $1$ is $F$, and the statement holds for it by Theorem 11.20.6. The field of index $8$ is $F^2$, and the statement holds for it by Corollary 11.20.8. There are $7$ lines and $7$ planes in $\mathbb{F}_2^3$, so $7$ fields of index $4$ and $7$ of index $2$.

*Index $4$.* If $a$ is odd, then $M = F^2(xy^{b'}z^{c'})$, which is $F^2(xP)$, and Corollary 11.32.8 applies. If $a$ is even and $c$ is odd, then $M = k(X, Y, \tilde z)$ with $\tilde z = y^{b'}z \mapsto y^{N + b'}\psi$. If $y^{N + b'}\psi \in k[[y^2]]$, Corollary 11.21.11 for the pair $N + b'$ applies, because it allows $p = 2$ in this case. Otherwise Corollary 11.32.10 with $g = \tilde z$ applies. If $a$ and $c$ are even and $b$ is odd, then $M = F^2(y) = k(X, y, Z)$. Put $\sigma = y$, $\tau = X/y^4$ and $\zeta = Z/y^{2N} \mapsto \psi^2 \in k[[y]]$. In $\hat K$, $\sigma = u_0$ and $\tau = u_1^2$ exactly, because $X = u_1^{10}(1 + u_2)^4$ and $y^4 = u_1^8(1 + u_2)^4$. With $j_0 = 0$, $r = 1$, $\varepsilon = 1$ and $s = y$ this is a surface system of type 2 for $M = k(\sigma, \tau, \zeta)$, because $k[[y]] = k[[s]]$. Theorem 11.32.5 applies.

*Index $2$.* If $V$ is the plane $\{a \equiv 0\}$, then $M = k(X, y, z)$. Put $\sigma = y$, $\tau = X/y^4 = u_1^2$ and $\zeta = z/y^N \mapsto \psi$, with $j_0 = 0$, $r = 1$ and $\varepsilon = 1$. This is a surface system of type 2 (Exercise 2), and Theorem 11.32.5 applies. Otherwise $V$ contains a vector $(1, f, g)$, and $h = xy^fz^g$. In case (i) of the proof of Corollary 11.23.9, $M = F^2(h, y)$, and Theorem 11.23.7, part 1, applies for each $p$. In case (ii), $M = k(h, Y, \tilde z)$ with $\tilde z = y^{b_0}z$. If $y^{N + b_0}\psi \notin k[[y^2]]$, the element $z_1$ of that proof gives Theorem 11.23.7, part 1, as the remark after Corollary 11.23.9 says. If $y^{N + b_0}\psi \in k[[y^2]]$, then $\tilde z \mapsto \phi(Y)$, and Theorem 11.32.7 with $P = y^{f - gb_0}\tilde z^g$, $Q = 0$ and $\zeta = \tilde z$ applies.

Each monomial field falls in one of these cases. $\square$

**Corollary 11.32.10 (a uniformizer from a transversal generator).** Let $p = 2$, let $(F, \nu)$ be as in the setting, and let $g \in F$ with an image $\sum_ic_iy^i \in k((y)) \setminus k((y^2))$. Let $n_1$ be the least odd $i$ with $c_i \ne 0$, put $g_1 = \sum_{i < n_1}c_iY^{i/2} \in k[Y, Y^{-1}]$ and $z_1 = (g - g_1)/c_{n_1}$, so that $z_1 \mapsto y^{n_1}\theta$ with $\theta \in k[[y]]$ and $\theta(0) = 1$. Choose $a_1, b_1$ with $a_1n_1 + 2b_1 = 1$, and put
$$s = z_1^{a_1}Y^{b_1}, \qquad \zeta_1 = \frac{Y^{n_1}}{z_1^2}.$$
For $\kappa = 1$ let $M = k(X, Y, g)$. For $\kappa = 2$ let $\zeta_2 \in F$ with an image in $k[[y]]$, and let $M = k(X, Y, g, \zeta_2)$. Assume that $\operatorname{trdeg}_kM = \kappa + 2$. Then $j_0 = 0$, $\sigma = s$, $\tau = X/s^4$, $\zeta_1, \dots, \zeta_\kappa$, $r = 1$ and $\varepsilon = 1$ form a surface system of type 2 for $M$, and the statement of Definition 11.6.1 holds for $M$. This applies to:

1. $k(x^2, y^2, y^{b'}z)$ when $y^{N + b'}\psi \notin k[[y^2]]$, with $g = y^{b'}z$, for $\kappa = 1$. For $b' = 0$ this is Problem 11.21.13, part 1.
2. $k(x^2, y^2, z, w)$ when $y^N\psi \notin k[[y^2]]$, with $g = z$ and $\zeta_2 = w/s^{N'}$, or when $y^{N'}\chi \notin k[[y^2]]$, with $g = w$ and $\zeta_2 = z/s^N$, for $\kappa = 2$.
3. $F^2(az + bw)$ with $a, b \in k$ when the image of $az + bw$ is not in $k[[y^2]]$, with $g = az + bw$, and $\zeta_2 = Z/Y^N$ if $b \ne 0$, and $\zeta_2 = W/Y^{N'}$ if $b = 0$, for $\kappa = 2$.

This statement is not in Lean. The statement $\mathrm{MJ}(F, \nu)$ is the Prop `Singularity.MonomialJacobian`.

Status: result of this project, not in a journal. No outside referee has read this proof. Parts 2 and 3 are part 1 of Problem 11.22.15.

*Proof.* Each $i < n_1$ with $c_i \ne 0$ is even, so $g_1 \in k[Y, Y^{-1}]$, and $g - g_1 \mapsto \sum_{i \ge n_1}c_iy^i$. In $\hat K$, $s \mapsto y\theta^{a_1}$ and $\zeta_1 \mapsto \theta^{-2} \in k[[y]]$. The exponents of $z_1$ and $Y$ in $s$ and $\zeta_1$ form a matrix of determinant $a_1n_1 + 2b_1 = 1$, and $Y = s^2\zeta_1^{a_1}$, $z_1 = s^{n_1}\zeta_1^{-b_1}$. So $k(s, \zeta_1) = k(Y, z_1) = k(Y, g)$, and $M = k(X, s, \zeta_1, \dots, \zeta_\kappa)$. In $\hat K$, $X = u_1^{10}(1 + u_2)^4$ and $s^4 = u_1^8(1 + u_2)^4\theta^{4a_1}$, so
$$\sigma = s = u_0\theta^{a_1}, \qquad \tau = \frac{X}{s^4} = u_1^2\theta^{-4a_1}.$$
Here $\nu(\theta^{a_1} - 1) \ge 2$ and $\theta^{-4a_1} - 1 = (\theta^{-a_1} - 1)^4$ has a value at least $8$. This is part 3 of Definition 11.32.1 with $j_0 = 0$. Since $\theta^{a_1}(0) = 1$, $k[[y]] = k[[s]]$, so $\zeta_1$ and $\zeta_2$ are series in $s$. This is part 4 with $r = 1$ and $\varepsilon = 1$. We have $k(\sigma, \tau) = k(X, s)$, and the $\kappa + 2$ generators $X, s, \zeta_1, \dots$ of $M$ are algebraically independent. This is part 2. Theorem 11.32.5 gives the statement.

Part 1. Here $M = k(X, Y, \tilde z)$ with $\tilde z = y^{b'}z \mapsto y^{N + b'}\psi$. Part 2. Let $g = z$. Then $\zeta_2 = w/s^{N'} \mapsto \chi\theta^{-a_1N'} \in k[[y]]$, and $k(X, Y, z, w) = k(X, Y, g, \zeta_2)$, because $s \in k(Y, g)$. The case $g = w$ is the same with $z$ and $w$ exchanged. Part 3. We have $M = F^2(g) = k(X, Y, Z, W, g)$. If $b \ne 0$, then $W = (g^2 - a^2Z)/b^2$, so $M = k(X, Y, g, \zeta_2)$ with $\zeta_2 = Z/Y^N \mapsto \psi^2$. If $b = 0$, then $a \ne 0$, $Z = g^2/a^2$, and $M = k(X, Y, g, \zeta_2)$ with $\zeta_2 = W/Y^{N'} \mapsto \chi^2$. In each case $M$ contains $F^2$, so it has the transcendence degree $\kappa + 2$. $\square$

The surface field $k(X, s)$ is of type 2 even though $s$ is a uniformizer of the curve, because $M$ contains $X = x^2$ and no element $xP + Q$ with $P \ne 0$: the derivation $\partial_x$ kills $M$. So Theorem 11.23.7, part 1, does not apply to these fields.

**Corollary 11.32.11 (the fields $F^2(x + G)$).** Let $p = 2$, let $(F, \nu)$ be as in the setting, and let $G \in k[X, y, z]_{(X, y, z)}$ for $\kappa = 1$, or $G \in k[X, y, z, w]_{(X, y, z, w)}$ for $\kappa = 2$, with $\nu(G) \ge 6$. Put $h = x + G$. Then the statement of Definition 11.6.1 holds for $M = F^2(h)$, each affine model and each $f \notin M^2$. This holds in particular for $h = x + x^2z$, $h = x + x^2y$ and, for $\kappa = 2$, $h = x + x^2w$.

This statement is not in Lean. The statement $\mathrm{MJ}(F, \nu)$ is the Prop `Singularity.MonomialJacobian`.

Status: result of this project, not in a journal. No outside referee has read this proof. It rests on Lemma 11.25.1, Lemma 11.32.6, part 1, and Theorem 11.32.5, part 3.

*Proof.* This is the proof of Corollary 11.30.7, part 1, for $p = 2$. Write $G = P/Q$ with $P, Q \in k[X, y, z, w]$ and $Q(0) \ne 0$, so $\nu(Q) = 0$. Put $\Theta = 1 + G/x$. Then $h = x\Theta$ and $\nu(\Theta - 1) = \nu(G) - 5 \ge 1$. Put $M_0 = k(h, Y, \zeta_1, \dots, \zeta_\kappa)$ with $\zeta_1 = Z/Y^N$ and $\zeta_2 = W/Y^{N'}$, so $M_0 = k(h, Y, Z, \dots)$. Let $g(T) = Q^{(2)}(T, Y, Z, W)(T - h^2) + P^{(2)}(T, Y, Z, W)$ with the notation $E^{(2)}$ of that proof. Then $g(X) = 0$. The coefficients of $g$ are polynomials in $h^2, Y, Z, W$ over $k$, so they lie in $M_0$ and have values at least $0$, and $\nu(X) = 10 > 0$. Also $g' = Q^{(2)}$, because $T$ occurs in $Q^{(2)}$ and $P^{(2)}$ only through $T^2$. So $g'(X) = Q^2$ has the value $0$, and $X$ is a simple root of $g$. Since $M = k(X, Y, Z, \dots, h) = M_0(X)$, $M/M_0$ is finite and separable, $\operatorname{trdeg}_kM_0 = \kappa + 2$, and $M$ lies in the henselization of $M_0$ by Lemma 11.25.1, (c) implies (a). Lemma 11.32.6, part 1, with $m = 0$, $n = 5$, $a' = 1$ and $b' = -1$ gives a surface system of type 2 for $M_0$, and Theorem 11.32.5, part 3, gives the statement for $M$. For $h = x + x^2z$ we have $G = Xz$ of value $10 + 2N$ and $g = ZT^2 + T - h^2$. For $h = x + x^2y$, $G = Xy$ of value $12$ and $g = YT^2 + T - h^2$. For $h = x + x^2w$, $g = WT^2 + T - h^2$. $\square$

So Corollaries 11.32.8 and 11.32.11 prove the three fields $F^2(x)$, $F^2(z + xw)$ and $F^2(x + x^2z)$ that part 1 of Problem 11.30.9 names, and Corollary 11.32.10 proves the fields of Problem 11.22.15, part 1. In dimension three they prove part 1 of Problem 11.23.12 (Corollaries 11.32.8 and 11.32.9) and the examples $F^2(x + x^2y)$ and $F^2(x + x^2z)$ of part 1 of Problem 11.26.7.

### An example

**Example 11.32.12 (the field $F^2(x)$ in dimension four).** Let $p = 2$, let $(F, \nu)$ be the pair of Definition 11.22.1 for $N = 1$, $\psi$, $N'$ and $\chi$, and let $M_0 = F^2(x) = k(x, Y, Z, W)$. Lemma 11.32.6, part 1, with $m = 0$, $n = 5$, $a' = 1$ and $b' = -1$ gives
$$\sigma = \frac{x}{Y} = u_1, \qquad \tau = \frac{Y^5}{x^4} - 1 = u_2^2, \qquad x = \sigma^5(1 + \tau), \qquad s = Y = \sigma^4(1 + \tau),$$
with $j_0 = 1$, $r = 4$, $\varepsilon = 1 + \tau$, $\zeta_1 = Z/Y$ and $\zeta_2 = W/Y^{N'}$. So $\nu(\sigma) = \nu(\tau) = 1$ and $\nu(s) = 4$. Write $c = \psi_1^2$, so $\phi_{1,\le 1}(S) = 1 + cS$.

1. Take $J = 1$, $e = 0$ and $d = 0$. Let $A_0 = k[\sigma, \tau, (1 + \tau)^{-1}, \zeta_{1,0}, \zeta_{2,0}]$. It contains $x$, $Y$, $Z = Y(\zeta_{1,0} + 1)$ and $W = Y^{N'}(\zeta_{2,0} + 1)$. Here $u = \sigma$, $v = \tau$, $\nu(\mathfrak{m}_S) = 1$ and $\sigma_{A_0}(\lambda) = 12 + \lfloor 2\lambda\rfloor$. At the stage $P_{3,0}$, with $m = 5$ and $b = 4$, Lemma 11.32.2, part 1, gives
$$u = \sigma_3^4(1 + \tau_3)(1 + \sigma_3), \qquad v = \sigma_3^4(1 + \tau_3).$$
By Proposition 11.32.3, part 4, we may compute with $\omega = \sigma_3$, of value $1/4$.
2. Let $f = x$. Then $D_{\zeta_1}x = D_{\zeta_2}x = 0$, $D_\sigma x = 5\sigma^4(1 + \tau) = \sigma^4(1 + \tau)$ of value $4$ and $D_\tau x = \sigma^5$ of value $5$. So $\lambda_T(x) = 4$, and the bound is $\sigma_{A_0}(4) = 20$. The proof takes $d'$ with $\eta > 4 + 11$, for example $d' = 3$, since $\eta \ge 4(d' + 1) = 16$. At $P_{3,0}$, $x = \sigma_1^5(1 + \tau_1) = \omega^{20}E$ with $E = (1 + \tau_3)^5(1 + \sigma_3)^5(1 + \sigma_3^4(1 + \tau_3))$. In characteristic 2, $\omega\partial_\omega x = \omega^{21}\partial_\omega E$ and $\partial_{\tau_3}x = \omega^{20}\partial_{\tau_3}E = \omega^{20}(1 + \sigma_3)^5(1 + \tau_3)^4$. So $J_{\{\omega\}}(x) = \omega^{20}P_{3,0}$, the stage is good, and $\nu(\omega^{20}) = 5 \le 15$. With $\gamma = \mu = 20 \ge b$ we get $\mathfrak{m}_TR'' = \omega^4R''$, and the depth is $1 + 20/4 = 6 \le 20$.
3. Let $f = Z$. With $d' = 1$ and $t_1 = \zeta_{1,1}$ we have $Z = s(1 + cs + t_1)$, and $\eta \ge 2\nu(s) = 8$. In characteristic 2, $\partial_us = 0$ and $\partial_vs = \sigma^4$. So $\partial_uZ = 0$, $\partial_vZ = \sigma^4(1 + t_1)$ has the value $4$, $\partial_{t_1}Z = s$ has the value $4$, and $\partial_{t_2}Z = 0$. So $\lambda_T(Z) = 4$ and the bound is $20$. Here $f_0 = s + cs^2$, $f_1 = s$, $f_2 = 0$ and $\lambda_1 = 4 < \eta$. At $P_{3,0}$,
$$s = \sigma_1^4(1 + \tau_1) = \omega^{16}\varepsilon', \qquad \varepsilon' = (1 + \tau_3)^4(1 + \sigma_3)^4\big(1 + \sigma_3^4(1 + \tau_3)\big) \in P_{3,0}^\times.$$
In characteristic 2, $\omega\partial_\omega s = 0$ and $\partial_{\tau_3}s = \sigma_1^4\sigma_3^4 = \omega^{20}(1 + \sigma_3)^4(1 + \tau_3)^4$, and $cs^2$ has the derivatives $0$. So $J_{\{\omega\}}(f_0) = \omega^{20}P_{3,0}$, the stage is good with $a = 20$ and $b_1 = 16$, and $\gamma = 16$ has $\nu(\omega^{16}) = 4 < 8 \le \eta$. Theorem 11.19.7 gives $J_{\{\omega\}}(Z) = \omega^{20}R''$ with $\mu = \min(20, 32) = 20$. Its generators are $\omega\partial_\omega Z = 0$, $\partial_{\tau_3}Z = \omega^{20}$ times a unit, $\partial_{y'_1}Z = \omega^{16}s = \omega^{32}\varepsilon'$ and $\partial_{y'_2}Z = 0$. We have $\nu(\omega^{20}) = 5 \le 2\lambda_T(Z) = 8$, $\mathfrak{m}_TR'' = \omega^4R''$, and the depth is $1 + \lfloor 20/4\rfloor = 6 \le 20$.

This statement is not in Lean.

The identities of the example were checked by a computer (Status). In part 2 the coefficient $5$ of $D_\sigma x$ is $1$ in characteristic 2, and the first derivative that survives at $P_{3,0}$ is the derivative along $\tau_3$. In part 3 the element $s = Y$ is a square, so $\omega\partial_\omega s = 0$, and again only the derivative along $\tau_3$ survives. This is typical for $p = 2$: the values $\nu(\sigma_j) = \nu(\tau_j)$ are equal, and the derivative along $\tau_j$ carries the information that the derivative along the divisor loses.

### The open questions

**Problem 11.32.13 (what stays open for $p = 2$).** Let $p = 2$, and let $(F, \nu)$ be a pair of Proposition 11.19.11 or of Definition 11.22.1.

1. Let $q \ge 4$ be a power of $2$. Prove the statement of Definition 11.6.1 for the fields whose natural surface field is of type $q$, that is, has generators $\sigma = u_{j_0}A$ and $\tau = u_{j_0+1}^qB$ in $\hat K$. The smallest example is $F^4(x) = k(x, y^4, z^4)$ in dimension three. Here $\sigma = Y^2/x^3 = u_1(1 + u_2^2)$ and $\tau = Y^5/x^8 - 1 = u_2^4$ with $Y = y^4$. Corollary 11.21.10 does not cover it, because it needs $q_1$ odd and $q_2 = 1$ or $q' = 1$. A first step is the quadratic sequence of $k(u_1, u_2^4)$ and a bound like Lemma 11.32.4.
2. Prove the statement for the fields $M$ with $F^2 \subseteq M \subseteq F$ that the corollaries of this section do not reach, for example $F^2(y + x^2z)$, $F^2(x + x^2z/y)$, and $F^2(x + x^2y, z)$ when $y^N\psi \notin k[[y^2]]$, as for odd $p$ in part 2 of Problem 11.30.9.
3. Prove $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$, and prove the statement for the fields of finite index that contain no $F^q$.

This statement is not in Lean.

Status: open in this handbook. For $p = 2$, parts 1 of Problems 11.23.12, 11.22.15 and 11.21.13 are solved by Corollaries 11.32.8 to 11.32.10. Part 1 of Problem 11.30.9 is solved for the fields that it names (Corollaries 11.32.8, 11.32.10 and 11.32.11), but not for each field with no uniformizer of the curve (part 2 below). Corollary 11.32.11 also proves the examples of part 1 of Problem 11.26.7. By Lemma 11.20.2 a proof of $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$ would give local uniformization of $\nu$ [Tem13], but this is already known (Corollary 11.20.7, part 1, and Corollary 11.22.6, part 1).

### Exercises

1. Let $h = x$ in Lemma 11.32.6, part 1, so $\sigma = u_1$ and $\tau = u_2^2$. Show that $\sigma_j = u_j$ and $\tau_j = u_{j+1}^2$ for each odd $j$, and that $A_j = B_j = 1$ in Lemma 11.32.2.
2. Let $M = k(x^2, y, z)$ in dimension three, with $\sigma = y$, $\tau = X/y^4$ and $\zeta = z/y^N$. Show that this is a surface system of type 2 with $j_0 = 0$, that $\sigma_j = u_j$ and $\tau_j = u_{j+1}^2$ for each even $j$, and that $\nu(\mathfrak{m}_S) = 2$ and $\sigma_{A_0}(\lambda) = 1 + \lfloor(2\lambda + 11)/2\rfloor$ for $J = 0$.
3. Let $p$ be odd, and define $\sigma_1 = u_1$, $\tau_1 = u_2^2$ and $\sigma_3, \tau_3, \sigma_5$ by the recursion of Definition 11.32.1. Show that $\sigma_3 = u_3$ and $\tau_3 = 2u_4 + u_4^2$ of value $1/8$, and that $\sigma_5$ has the value $0$. Conclude that the recursion fails for odd $p$.
4. Check the values $b = 5\beta_j$ on $P_{j,0}$ and $b = (25/4 - i)\beta_j$ on $P_{j,i}$ in the proof of Lemma 11.32.4, and the sum $\frac{21}{4} + \frac{16}{3} = \frac{127}{12}$. Show that for $J = j_0 = 1$ the constant of the lemma is $127/24$.
5. Let $h = xy$ in dimension three. Write down the surface system of Lemma 11.32.6, part 1: show that $a' = -1$, $b' = 2$, $\sigma = Y^2/h = u_1(1 + u_2)$, $\tau = Y^7/h^4 - 1 = u_2^2$, $h = \sigma^7(1 + \tau)^{-2}$ and $Y = \sigma^4(1 + \tau)^{-1}$.

### What this section does not prove

- It does not prove $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$ or $\mathrm{MJ}(F, \nu)$ for any pair of Proposition 11.19.11 or Definition 11.22.1, not even $\mathrm{MJ}_{\mathrm{ins}}$ at the level $q = 2$. The fields of Problem 11.32.13 stay open. So Lemma 11.20.2 and Proposition 11.6.2 give nothing new, and the section gives no new case of local uniformization, of kernel K3, of the cell 5 or of Target T7. Local uniformization for these pairs is elementary (Corollary 11.20.7, part 1, and Corollary 11.22.6, part 1).
- It treats only surface fields of type 2. The fields with $Y = y^q$ for $q \ge 4$, for example $F^4(x)$, stay open.
- It does not prove every field of index $2$ or $4$ for $p = 2$. It proves the fields $F^2(xP + Q)$, $F^2(x + G)$, the monomial fields in dimension three and the fields of Corollary 11.32.10.
- It proves (BD) only for the surface charts of Theorem 11.32.5, not for the set of all regular models of $M_0$.
- It does not prove Theorem 11.19.7, Corollary 11.19.9, Lemma 11.21.3, Lemma 11.18.3, Lemma 11.25.4, Theorem 11.25.5, Lemma 11.25.1 or the proofs of Sections 11.23, 11.26 and 11.30 that Theorem 11.32.5 repeats. It uses them.

### Status

- Lemma 11.32.2, Proposition 11.32.3, Lemma 11.32.4, Theorem 11.32.5, Lemma 11.32.6, Theorem 11.32.7, Corollaries 11.32.8 to 11.32.11 and Example 11.32.12 are results of this project, proved here in full. Result of this project, not in a journal. No outside referee has read this proof.
- They rest on Lemma 11.21.3, Lemma 11.18.3, Lemma 11.11.5, Theorem 11.19.7, Corollary 11.19.9, Lemma 11.19.6, on the proofs of Lemmas 11.20.5, 11.21.6 to 11.21.8, Lemma 11.23.2, Theorem 11.23.3, Lemma 11.23.5, Lemma 11.26.1, Theorem 11.26.3, Lemma 11.30.2 and Theorem 11.30.3, and on Lemma 11.25.4, Theorem 11.25.5 and Lemma 11.25.1. These are results of this project that no outside referee has read.
- For $p = 2$, part 1 of Problem 11.30.9 is solved for the fields that it names, and so are part 1 of Problem 11.23.12, part 1 of Problem 11.22.15 and part 1 of Problem 11.21.13. Part 1 of Problem 11.26.7 is solved for its examples $F^2(x + x^2y)$ and $F^2(x + x^2z)$. Problem 11.32.13 is open in this handbook.
- The recursion and its inverse, the identities of Lemma 11.32.6, part 1, for $-2 \le m \le 11$, the constants $21/4$, $16/3$ and $127/12$, the derivatives of Example 11.32.12 and the identity of Exercise 3 were checked by a computer with sympy. The values of Lemma 11.32.2 for the systems of $F^2(x)$, $F^2(xy)$, $k(x^2, y, z)$, of Lemma 11.32.6 for random $\Theta$, $\psi$ and $\theta$, the values $b$ of Lemma 11.32.4, one period of the sequence of Definition 11.11.2 and the exponents $b$ of Proposition 11.32.3, part 6, were checked in a model of $\hat K$ by power series over $\mathbb{F}_2$ to a high precision. A second script, written for the review of this section, checked these values again, Lemma 11.32.6, part 2, for four choices of $\mu$, $m$ and $\theta_Q$, the relation $g' = Q^{(2)}$ of Corollary 11.32.11 and the count of the subspaces of $\mathbb{F}_2^3$ in Corollary 11.32.9. These checks are part of this project. It is not an outside referee.
- Nothing in this section is in Lean. The statement $\mathrm{MJ}(F, \nu)$ is the Prop `Singularity.MonomialJacobian`, and the log Jacobian ideal is `Singularity.derivationIdeal`.

### Notes and references

- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956). Used: through the quadratic sequence of Lemma 11.21.3 and Lemma 11.11.5, in Proposition 11.32.3.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 14, regular local rings, in Proposition 11.32.3; Section 26, $p$-bases, in Corollary 11.32.8.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: through Proposition 11.22.2, the completion of $(K, \nu)$, and through Section 3.45, the henselization in Theorem 11.32.5, part 3, and Corollary 11.32.11.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Mentioned: local uniformization in dimension 3, which contains the pairs of Proposition 11.19.11.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Mentioned: as for [CP08].
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013). Mentioned: through Lemma 11.20.2, in Problem 11.32.13.
- The quadratic sequence of a surface field with two generators of the same value, and the choice of a stage where one exceptional curve passes through the center, are standard for surfaces. We do not cite a source for the form used here, and we do not claim that the idea is new.
