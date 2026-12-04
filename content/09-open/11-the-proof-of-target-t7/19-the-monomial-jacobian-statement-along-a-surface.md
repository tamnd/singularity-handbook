---
title: The monomial Jacobian statement along a surface
nodes: []
sources: [Mat, Abh56, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The monomial Jacobian statement along a surface

Section 11.18 shows that the criterion of Theorem 11.17.5 can fail on every regular chart above a model. The reason is the curve. Theorem 11.17.5 fixes one parameter $t$ and the curve $y = 0$, and it compares two orders along this curve with the contact $\theta = \min_l\nu(y_l)/\nu(t)$. In the pair of Section 11.18 the contact stays at most $5/2$, and the orders of $f = xy^4$ grow without bound. But the same pair has data of $\mathrm{MJ}$ for $f = xy^4$ on the first ring: $J_{\{y\}}(xy^4) = y^4S_0$ (Corollary 11.18.8, part 4). These data do not come from the criterion of Theorem 11.17.5, part 4. They come from the theory of surfaces in Section 11.11, where the divisor follows the quadratic sequence and the log Jacobian ideal becomes a monomial.

This section takes that idea to dimension $n \ge 3$. We replace the curve by a surface. A *surface chart* is a regular system of parameters $u, v, y_1, \dots, y_{n-2}$. The parameters $u, v$ span a surface field $M_0 = k(u, v)$, and $(M_0, \nu_0)$, with the restriction $\nu_0$ of $\nu$ to $M_0$, is a pair of $\mathcal{C}(2, k)$ (Lemma 11.19.2). For an element $f$ that is *adapted* to the chart, we write $f \equiv f_0 + \sum_lf_ly_l$ modulo $(y)^2$, with $f_0$ and $f_l$ on the surface. We run the sequence of Definition 11.11.2 on the surface. At a *good stage* the log Jacobian ideal of $f_0$ and the coefficients $f_l$ are monomials in the divisor $D_m$ of the surface (Definition 11.19.5). We lift the surface model to dimension $n$ (Lemma 11.19.4). Then we divide the transversal parameters $y_l$ by a monomial in $D_m$, as in Theorem 11.17.5.

The main result, Theorem 11.19.7, gives $J_{D_m}(f) = w^\mu R''$ on the new model when a simple condition on exponents holds. The divisor $D_m$ may have one or two components, and its parameters are not parameters of the chart: the surface sequence produces them. In rational rank one there are good stages with one component (Lemma 11.19.6), and the condition becomes a comparison of two values on the chart: if the least value of a nonzero coefficient $f_l$ is less than the least value of a parameter $y_l$, then the data of $\mathrm{MJ}$ exist (Corollary 11.19.9). For $n = 2$ and $R = S$ the theorem gives the data of Section 11.11, and it covers the data $J_{\{y\}}(xy^4) = y^4S_0$ of Section 11.18 (Example 11.19.13). We build a pair of $\mathcal{C}(3, k)$ over the pair of Section 11.18 (Proposition 11.19.11). For it we prove the conclusion of $\mathrm{MJ}$ for the field $M = F$, the model $k[x, y, z]$ and each $f$ with $\partial_zf \ne 0$ (Proposition 11.19.12). Example 11.19.14 works out one such $f$ by hand, where the chart of Theorem 11.17.5 fails.

We are honest about the limits. The criterion has an obstruction of the same kind as Corollary 11.18.2: an element deep in the maximal ideal fails it unless a *surface contact* is large (Proposition 11.19.10). Adapted charts need not exist above a general model. This section does not prove $\mathrm{MJ}(F, \nu)$ for any new pair, and it gives no new case of local uniformization or of Target T7.

### The setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. We use the class $\mathcal{C}(n, k)$ of Definition 11.1.1, the statement $\mathrm{MJ}(F, \nu)$ of Definition 11.6.1, the log Jacobian ideal $J_D(f)$ of Definition 11.4.2 with Lemmas 11.4.1 and 11.4.3, and the sequence with divisors of Definition 11.11.2. For a regular local ring $R$ with residue field $k$ and a regular system of parameters $z_1, \dots, z_d$, we write $\partial_{z_i}$ for the derivations of Lemma 11.4.1, part 2. Then $dg = \sum_i\partial_{z_i}(g)\,dz_i$ in $\Omega_{R/k}$ for each $g \in R$, and the $dz_i$ are a basis of $\Omega_{R/k}$ (Lemma 11.4.1, part 1). We use this basis to compare the derivations of two rings. If $R \subseteq R'$ are two such rings, the map $\Omega_{R/k} \to \Omega_{R'/k}$ sends $dg$ to $dg$. So if $z'$ is a regular system of parameters of $R'$ and $g \in R$, then $\partial_{z'_j}g$ is the coefficient of $dz'_j$ in $\sum_i\partial_{z_i}(g)\,dz_i$, written in the basis $dz'$. We call this the *chain rule*. For $\alpha \in \mathbb{N}^r$ and elements $w_1, \dots, w_r$ we write $w^\alpha = w_1^{\alpha_1} \cdots w_r^{\alpha_r}$, and we order $\mathbb{N}^r$ by $\alpha \le \beta$ if $\alpha_i \le \beta_i$ for each $i$. If $w_1, \dots, w_r$ are part of a regular system of parameters of a regular local ring, then $w^\alpha$ divides $w^\beta$ if and only if $\alpha \le \beta$, because the $w_i$ are prime elements of a factorial ring that are not associate.

**Definition 11.19.1 (surface charts and adapted elements).** Let $(M, \nu) \in \mathcal{C}(n, k)$ with $n \ge 2$. A *surface chart* is an affine model $A_1 \subseteq \mathcal{O}_\nu$ of $M/k$ whose local ring $R$ at the center of $\nu$ is regular, with a regular system of parameters $u, v, y_1, \dots, y_{n-2}$ of $R$. We write $(y)$ for the ideal $(y_1, \dots, y_{n-2})R$, and
$$M_0 = k(u, v), \qquad \nu_0 = \nu|_{M_0}, \qquad S = k[u, v]_{(u, v)}, \qquad \eta = \min_l\nu(y_l),$$
with $\eta = \infty$ if $n = 2$. An element $f \in R$ is *adapted* to the chart if there are $f_0, f_1, \dots, f_{n-2} \in S$ with
$$f - f_0 - \sum_lf_ly_l \in (y)^2.$$
The *surface contact* of the chart is $\kappa = \eta/\nu(\mathfrak{m}_S)$, where $\nu(\mathfrak{m}_S) = \min(\nu(u), \nu(v))$ is the least value on the maximal ideal $\mathfrak{m}_S$ of $S$.

This statement is not in Lean.

Lemma 11.19.2 shows that $S \subseteq R$, so the definition makes sense, and that $f_0$ and $f_l$ are unique. For $n = 2$ each $f \in R$ with $f \in S$ is adapted, with $f_0 = f$. If $R$ is the localization of a polynomial ring $k[u, v, y]$ at the origin, then each element of $R$ is adapted (Exercise 1). In general each element of $R$ is adapted if and only if $S \to R/(y)$ is onto (Exercise 1).

### The surface field and the lifting of models

**Lemma 11.19.2 (the surface field).** Let $A_1$, $R$ and $u, v, y$ be a surface chart for $(M, \nu) \in \mathcal{C}(n, k)$.

1. The elements $u, v, y_1, \dots, y_{n-2}$ are algebraically independent over $k$.
2. $k[u, v] \cap \mathfrak{m}_R = (u, v)$. So $S \subseteq R$, and $\mathfrak{m}_R \cap S = \mathfrak{m}_S$. The ring $k[u, v]$ is an affine model of $M_0/k$ in $\mathcal{O}_{\nu_0}$, with the center $(u, v)$ and the local ring $S$ at the center.
3. $(M_0, \nu_0) \in \mathcal{C}(2, k)$, and $\Gamma_{M_0} \subseteq \Gamma_M$. If $\operatorname{rr}\Gamma_M = 1$, then $\operatorname{rr}\Gamma_{M_0} = 1$.
4. The completion of $R$ is $\hat R = k[[U, V, Y]]$, with $u, v, y_l$ sent to $U, V, Y_l$, and the inclusion $S \subseteq R$ extends to the inclusion $\hat S = k[[U, V]] \subseteq k[[U, V, Y]]$. Write $f \in R$ as $f = \sum_JF_J(U, V)Y^J$ in $\hat R$. If $f$ is adapted, then $f_0 = F_0$ and $f_l = F_{e_l}$. In particular $f_0$ and $f_l$ are unique.

This statement is not in Lean.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* Part 1. Write $z = (u, v, y)$, a family of $n$ elements. Assume that some nonzero $P \in k[X_1, \dots, X_n]$ has $P(z) = 0$, and take such a $P$ of least degree. Then $0 = d(P(z)) = \sum_i(\partial P/\partial X_i)(z)\,dz_i$ in $\Omega_{R/k}$. The $dz_i$ are a basis (Lemma 11.4.1, part 1), so $(\partial P/\partial X_i)(z) = 0$ for each $i$. Each $\partial P/\partial X_i$ has a degree less than $\deg P$, so it is the zero polynomial. So $P$ is a polynomial in $X_1^p, \dots, X_n^p$. Since $k$ is perfect, $P = Q^p$ for some $Q \in k[X]$. Then $Q(z)^p = 0$, so $Q(z) = 0$, and $0 < \deg Q < \deg P$. This contradicts the choice of $P$.

Part 2. By part 1, $k[u, v]$ is a polynomial ring in two variables, and $(u, v)$ is a maximal ideal of it. The ideal $k[u, v] \cap \mathfrak{m}_R$ is proper and contains $u$ and $v$, so it is $(u, v)$. So each element of $k[u, v] \setminus (u, v)$ is a unit of $R$, and $S \subseteq R$. The maximal ideal of $R$ meets $S$ in a proper ideal that contains $\mathfrak{m}_S = (u, v)S$, so it is $\mathfrak{m}_S$. The ring $k[u, v]$ is generated by two elements and has the fraction field $M_0$. It lies in $R \subseteq \mathcal{O}_\nu$, so it lies in $\mathcal{O}_{\nu_0} = \mathcal{O}_\nu \cap M_0$. Since $\nu$ dominates $R$, the center of $\nu_0$ on $k[u, v]$ is $\mathfrak{m}_\nu \cap k[u, v] = \mathfrak{m}_R \cap k[u, v] = (u, v)$.

Part 3. By part 1, $M_0$ has the transcendence degree 2 over $k$. The group $\Gamma_{M_0}$ is a subgroup of $\Gamma_M$, and it is not zero, because $\nu(u) > 0$. By the theorem of Hölder [Kuh-book], $\Gamma_M$ is isomorphic as an ordered group to a subgroup of $\mathbb{R}$, because $\nu$ has rank one. So $\Gamma_{M_0}$ is a nonzero subgroup of $\mathbb{R}$, and $\nu_0$ has rank one. The residue field of $\nu_0$ contains $k$ and lies in $M\nu = k$, so it is $k$. So $(M_0, \nu_0) \in \mathcal{C}(2, k)$. A nonzero subgroup of a group of rational rank one has the rational rank one.

Part 4. The ring $\hat R$ is a complete regular local ring with residue field $k$, so $\hat R = k[[U, V, Y]]$ with $u, v, y$ sent to $U, V, Y$ by the theorem of Cohen [Mat, Section 29]. In the same way $\hat S = k[[U, V]]$. The inclusion $S \subseteq R$ is local by part 2, so it extends to a continuous homomorphism $\hat S \to \hat R$ of $k$-algebras. It sends $U$ to $U$ and $V$ to $V$, so it is the inclusion of $k[[U, V]]$ in $k[[U, V, Y]]$. The map $S \to \hat S$ is injective [Mat, Sections 7 and 8]. In $\hat R$ we have $f = f_0 + \sum_lf_lY_l + h$ with $h \in (Y)^2\hat R$. The elements of $(Y)^2\hat R$ are the series $\sum_{|J| \ge 2}G_JY^J$ with $G_J \in k[[U, V]]$. So the coefficient of $Y^0$ in $f$ is $f_0$, and the coefficient of $Y_l$ is $f_l$. These coefficients depend only on $f$, and $S \to \hat S$ is injective. $\square$

**Lemma 11.19.3 (a test for a regular system of parameters).** Let $(M, \nu) \in \mathcal{C}(n, k)$, let $B \subseteq \mathcal{O}_\nu$ be an affine model of $M/k$, and let $R_B$ be its local ring at the center of $\nu$. Let $g_1, \dots, g_n \in R_B$ with $\nu(g_i) > 0$, and let $I = (g_1, \dots, g_n)R_B$. If $B \subseteq k + I$, then $I$ is the maximal ideal of $R_B$, and $R_B$ is a regular local ring with residue field $k$ and the regular system of parameters $g_1, \dots, g_n$.

This statement is not in Lean.

Status: proved in this handbook. It is the argument of the proof of Theorem 11.17.5, part 1. We do not claim that it is new.

*Proof.* The ring $\nu$ dominates $R_B$, and each $g_i$ has a positive value, so $I \subseteq \mathfrak{m}_{R_B}$. Let $a/b \in \mathfrak{m}_{R_B}$ with $a, b \in B$ and $b$ outside the center. Then $\nu(b) = 0$ and $\nu(a) > 0$. Write $a = a_0 + i$ with $a_0 \in k$ and $i \in I$. Then $a_0 = a - i$ has a positive value, so $a_0 = 0$. So $a \in I$, and $a/b \in I$ because $b$ is a unit of $R_B$. So $\mathfrak{m}_{R_B} = I$. By Proposition 11.2.5, part 4, for the pair $(M, \nu)$, the residue field of $R_B$ is $k$ and $\dim R_B = n$. The maximal ideal has $n$ generators, so $R_B$ is regular with the regular system of parameters $g_1, \dots, g_n$ [Mat, Section 14]. $\square$

**Lemma 11.19.4 (lifting a model of the surface).** Let $A_1$, $R$ and $u, v, y$ be a surface chart for $(M, \nu) \in \mathcal{C}(n, k)$. Let $B$ be an affine model of $M_0/k$ with $k[u, v] \subseteq B \subseteq \mathcal{O}_{\nu_0}$, whose local ring $T$ at the center of $\nu_0$ is regular of dimension 2 with a regular system of parameters $w_1, w_2$. Let $A_B = A_1[B]$ be the $k$-subalgebra of $M$ generated by $A_1$ and $B$, and let $R_B$ be its local ring at the center of $\nu$.

1. $A_B$ is an affine model of $M/k$ with $A_1 \subseteq A_B \subseteq \mathcal{O}_\nu$. The ring $R_B$ contains $R$ and $T$, and it is regular with residue field $k$ and the regular system of parameters $w_1, w_2, y_1, \dots, y_{n-2}$.
2. For $h \in T$, the derivations of $R_B$ for these parameters give $\partial_{y_l}h = 0$, and $\partial_{w_i}h$ is the derivation $\partial_{w_i}h$ of $T$ for the parameters $w_1, w_2$.
3. If $f \in R$ is adapted to the chart, then $f - f_0 - \sum_lf_ly_l \in (y)^2R_B$, with $f_0, f_l \in S \subseteq T$.

This statement is not in Lean.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* Part 1. The algebra $A_B$ is generated by the finitely many generators of $A_1$ and of $B$. It contains $A_1$, so its fraction field is $M$, and it lies in $\mathcal{O}_\nu$, because $A_1$ and $B$ do. The center of $\nu$ on $A_1$ is the trace of the center on $A_B$, so the elements of $A_1$ outside the center are units of $R_B$, and $R \subseteq R_B$. In the same way the center of $\nu_0$ on $B$ is the trace of the center of $\nu$ on $A_B$, because $\mathfrak{m}_{\nu_0} = \mathfrak{m}_\nu \cap M_0$, so $T \subseteq R_B$. Let $I = (w_1, w_2, y)R_B$. The elements $w_1$, $w_2$ and $y_l$ have positive values. The elements $u$ and $v$ lie in $B$ and have positive values, so they lie in $\mathfrak{m}_T = (w_1, w_2)T \subseteq I$. So $\mathfrak{m}_RR_B = (u, v, y)R_B \subseteq I$. The residue fields of $R$ and of $T$ are $k$ (Proposition 11.2.5, part 4). So $A_1 \subseteq R = k + \mathfrak{m}_R \subseteq k + I$ and $B \subseteq T = k + \mathfrak{m}_T \subseteq k + I$. The set $k + I$ is a subring of $R_B$, so $A_B \subseteq k + I$. Lemma 11.19.3 gives the claim.

Part 2. Let $h \in T$. In $\Omega_{T/k}$ we have $dh = \partial_{w_1}h\,dw_1 + \partial_{w_2}h\,dw_2$, with the derivations of $T$. The map $\Omega_{T/k} \to \Omega_{R_B/k}$ keeps this formula. The elements $dw_1, dw_2, dy_1, \dots, dy_{n-2}$ are a basis of $\Omega_{R_B/k}$ (Lemma 11.4.1, part 1), so the coefficients of $dh$ in this basis are unique. This gives the claim.

Part 3. We have $(y)^2 = (y)^2R \subseteq (y)^2R_B$, and $S \subseteq T$ because $k[u, v] \subseteq B$ and the center of $\nu_0$ on $k[u, v]$ is the trace of its center on $B$. $\square$

### Good stages

Let $A_1$, $R$ and $u, v, y$ be a surface chart for $(M, \nu) \in \mathcal{C}(n, k)$. By Lemma 11.19.2, $(M_0, \nu_0) \in \mathcal{C}(2, k)$, and $S$ is the regular local ring at the center of the affine model $k[u, v]$. Let $D_0$ be a normal crossings divisor of $S$, and let $(S_j, D_j)_{j \ge 0}$ be the sequence of Definition 11.11.2 for $(M_0, \nu_0)$, with $R_0 = S$, the parameters $x_j, y_j$ and the residues $c_j$. We write $S_j$ in place of $R_j$, because $R$ is the ring of the chart. By Definition 11.11.2, $D_j \subseteq \{x_j, y_j\}$, and $D_j$ has one or two elements for $j \ge 1$.

**Definition 11.19.5 (good stages).** Let $f \in R$ be adapted to the chart, with $f_0, f_l \in S$. Let $m \ge 0$ with $D_m \ne \emptyset$, and let $r = |D_m| \in \{1, 2\}$. Write $\{x_m, y_m\} = \{w_1, w_2\}$ with $D_m = \{w_1, \dots, w_r\}$. If $r = 1$ we also write $w = w_1$. The index $m$ is a *good stage* for $f$ if the following hold, in the ring $S_m$:

1. $J_{D_m}(f_0) = 0$ or $J_{D_m}(f_0) = w^\alpha S_m$ with $\alpha \in \mathbb{N}^r$;
2. for each $l$, $f_l = 0$ or $f_l = \varepsilon_lw^{\beta_l}$ with $\varepsilon_l \in S_m^\times$ and $\beta_l \in \mathbb{N}^r$.

Let $B_m$ be an affine model of $M_0/k$ with $k[u, v] \subseteq B_m \subseteq \mathcal{O}_{\nu_0}$ whose local ring at the center is $S_m$. It exists by Lemma 11.11.1, part 3, for $A_0 = k[u, v]$. Let $A^{(m)} = A_1[B_m]$, and let $R^{(m)}$ be its local ring at the center of $\nu$. By Lemma 11.19.4 it is regular with the regular system of parameters $w_1, w_2, y_1, \dots, y_{n-2}$.

This statement is not in Lean.

By Lemma 11.4.3, part 4, $J_{D_m}(f_0) = 0$ if and only if $f_0 \in M_0^p$, because $M_0$ is the fraction field of $S_m$. The exponents $\alpha$ and $\beta_l$ are unique, by the remark on divisibility in the setting.

**Lemma 11.19.6 (good stages exist).** In this situation, let $f \in R$ be adapted to the chart.

1. There is $m_0 \ge 1$ such that each $m \ge m_0$ is a good stage for $f$.
2. If $\operatorname{rr}\Gamma_{M_0} = 1$, then $c_j \ne 0$ for infinitely many $j$. For each such $j$ the divisor $D_{j+1}$ has one element.
3. So, if $\operatorname{rr}\Gamma_{M_0} = 1$, for example if $\operatorname{rr}\Gamma_M = 1$, there are infinitely many good stages $m$ for $f$ with $|D_m| = 1$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Part 1 rests on Theorem 11.11.9, which is a result of this project, and on Lemma 11.11.5, which is proved in this handbook as a standard consequence of the theorem of Abhyankar [Abh56].

*Proof.* Part 1. First the condition 1 of Definition 11.19.5. If $f_0 \in M_0^p$, then $J_{D_m}(f_0) = 0$ for each $m$. Otherwise write $f_0 = g/s$ with $g, s \in k[u, v]$ and $s \notin (u, v)$, and let $A = k[u, v, 1/s]$. It is an affine model of $M_0/k$ in $\mathcal{O}_{\nu_0}$, because $\nu(s) = 0$, and its local ring at the center is $S$. Apply Theorem 11.11.9 to the pair $(M_0, \nu_0) \in \mathcal{C}(2, k)$, with $M_0$ in place of both $F$ and $M$, to $A$, to $f_0 \in A \setminus M_0^p$ and to $D_0$. The sequence of the theorem is the sequence $(S_j, D_j)$. It gives $m_1$ such that $J_{D_i}(f_0)$ is generated by a monomial in $D_i$ for each $i \ge m_1$. Next the condition 2. For each $l$ with $f_l \ne 0$, Lemma 11.11.5 with $j = 0$ gives $m_l$ such that $f_l$ is a unit of $S_i$ times a monomial in $D_i$ for each $i \ge m_l$. Let $m_0$ be the largest of $1$, $m_1$ and the $m_l$. For $m \ge m_0$ the divisor $D_m$ is not empty, so $m$ is a good stage.

Part 2. By the theorem of Hölder [Kuh-book] and $\operatorname{rr}\Gamma_{M_0} = 1$, the group $\Gamma_{M_0}$ is isomorphic as an ordered group to a subgroup of $\mathbb{Q}$. Assume that $c_j = 0$ for each $j \ge j_0$. Let $j \ge j_0$. By Definition 11.11.2, $\nu(x_j) \le \nu(y_j)$, and $c_j = 0$ means $\nu(y_j) > \nu(x_j)$ (Lemma 11.11.1, part 2). Then $z_j = y_j/x_j$ has $\nu(z_j) = \nu(y_j) - \nu(x_j)$, and $\{x_{j+1}, y_{j+1}\} = \{x_j, z_j\}$. So
$$\sigma_{j+1} = \nu(x_{j+1}) + \nu(y_{j+1}) = \nu(y_j) < \nu(x_j) + \nu(y_j) = \sigma_j.$$
By induction, all the values $\nu(x_j)$ and $\nu(y_j)$ for $j \ge j_0$ lie in the subgroup $G$ generated by $\nu(x_{j_0})$ and $\nu(y_{j_0})$. A finitely generated subgroup of $\mathbb{Q}$ is cyclic, so $G = \mathbb{Z}\gamma$ with $\gamma > 0$. Then $(\sigma_j)_{j \ge j_0}$ is a strictly decreasing sequence of positive elements of $\mathbb{Z}\gamma$. This is impossible. So $c_j \ne 0$ for infinitely many $j$. For such $j$, Definition 11.11.2, part 3, gives $D_{j+1} = \{x_j\}$.

Part 3. Part 2 gives infinitely many $m$ with $|D_m| = 1$, and part 1 shows that those with $m \ge m_0$ are good stages. If $\operatorname{rr}\Gamma_M = 1$, then $\operatorname{rr}\Gamma_{M_0} = 1$ by Lemma 11.19.2, part 3. $\square$

Rational rank one is needed in part 2. For the monomial valuation with $\nu(u) = 1$ and $\nu(v) = \sqrt 2$ each residue $c_j$ is $0$, and $D_j$ has two elements for each $j \ge 2$ (Exercise 4).

### The main theorem

**Theorem 11.19.7 (MJ along a surface).** Let $A_1$, $R$ and $u, v, y_1, \dots, y_{n-2}$ be a surface chart for $(M, \nu) \in \mathcal{C}(n, k)$ with $n \ge 2$. Let $D_0$ be a normal crossings divisor of $S$, let $f \in R$ be adapted to the chart, and let $m$ be a good stage for $f$, with the notation of Definition 11.19.5. Let $\gamma \in \mathbb{N}^r$ with $\nu(w^\gamma) < \eta$. Put $y'_l = y_l/w^\gamma$ and $A'' = A^{(m)}[y'_1, \dots, y'_{n-2}]$.

1. $A''$ is an affine model of $M/k$ with $A_1 \subseteq A^{(m)} \subseteq A'' \subseteq \mathcal{O}_\nu$. Its local ring $R''$ at the center of $\nu$ contains $R$ and $S_m$, and it is regular with residue field $k$ and the regular system of parameters $w_1, w_2, y'_1, \dots, y'_{n-2}$. The set $D_m$ is a normal crossings divisor of $R''$.
2. Let $E \subseteq \mathbb{N}^r$ be the set that contains $\alpha$ if $J_{D_m}(f_0) \ne 0$, and $\beta_l + \gamma$ for each $l$ with $f_l \ne 0$. Assume that $E$ has a least element $\mu$ and that $\mu \le 2\gamma$. Then, for the log Jacobian ideal in $R''$,
$$J_{D_m}(f) = w^\mu R''.$$
3. Let $A \subseteq A_1$ be an affine model of $M/k$ whose local ring at the center of $\nu$ is regular, and let $f \in A \setminus M^p$. Under the assumption of part 2, $A''$, $R''$, $D = D_m$ and the exponent $\mu$ give the conclusion of Definition 11.6.1 for $M$, $A$ and $f$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. By Lemma 11.19.4, part 1, for $B = B_m$ and $T = S_m$, the ring $A^{(m)}$ is an affine model of $M/k$ in $\mathcal{O}_\nu$ that contains $A_1$, and $R^{(m)}$ contains $R$ and $S_m$ and is regular with the regular system of parameters $w_1, w_2, y$. Each $y'_l$ lies in $M$, and $\nu(y'_l) = \nu(y_l) - \nu(w^\gamma) > 0$. So $A''$ is generated over $k$ by finitely many elements, it contains $A^{(m)}$, and it lies in $\mathcal{O}_\nu$. As in the proof of Lemma 11.19.4, $R^{(m)} \subseteq R''$. Let $I = (w_1, w_2, y')R''$. Since $y_l = w^\gamma y'_l$, we have $\mathfrak{m}_{R^{(m)}} = (w_1, w_2, y)R^{(m)} \subseteq I$. So $A^{(m)} \subseteq k + \mathfrak{m}_{R^{(m)}} \subseteq k + I$, and each $y'_l$ lies in $I$. The set $k + I$ is a subring, so $A'' \subseteq k + I$. Lemma 11.19.3 gives the claim. The elements of $D_m$ are members of the regular system of parameters $w_1, w_2, y'$.

Part 2. *The derivations.* We write $\partial_{w_i}$ and $\partial_{y_l}$ for the derivations of $R^{(m)}$ for the parameters $w_1, w_2, y$, and $\partial''_{w_i}$ and $\partial''_{y'_l}$ for those of $R''$ for the parameters $w_1, w_2, y'$. Let $h \in R^{(m)}$. In $\Omega_{R''/k}$ we have $dy_l = w^\gamma dy'_l + y'_l\,d(w^\gamma)$ and $w_i\,\partial''_{w_i}(w^\gamma) = \gamma_iw^\gamma$, where $\gamma_2 = 0$ if $r = 1$. The chain rule gives
$$w_i\partial''_{w_i}h = w_i\partial_{w_i}h + \gamma_i\sum_ly_l\partial_{y_l}h, \qquad \partial''_{y'_l}h = w^\gamma\partial_{y_l}h.$$
In particular $\partial''_{w_2}h = \partial_{w_2}h$ if $r = 1$. We write $\delta_i = w_i\partial_{w_i}$.

*The generators.* By Lemma 11.4.3, part 2, $J_{D_m}(f)$ in $R''$ is generated by $G_i = w_i\partial''_{w_i}f$ for $i \le r$, by $G'_2 = \partial''_{w_2}f$ if $r = 1$, and by $H_l = \partial''_{y'_l}f$ for each $l$. By Lemma 11.19.4, part 3, $f = f_0 + \sum_lf_ly_l + h$ with $h \in (y)^2R^{(m)}$. By Lemma 11.19.4, part 2, the derivations $\partial_{y_l}$ kill $f_0$ and each $f_l$, and $\delta_i$ and $\partial_{w_2}$ act on them as the derivations of $S_m$. Write $h = \sum_{i \le j}y_iy_jh_{ij}$ with $h_{ij} \in R^{(m)}$. Then $\delta_ih$, $y_l\partial_{y_l}h$ and $\partial_{w_2}h$ lie in $(y)^2R^{(m)}$, and $\partial_{y_l}h \in (y)R^{(m)}$. In $R''$ we have $(y)^2R^{(m)} \subseteq w^{2\gamma}(y')^2R''$ and $(y)R^{(m)} \subseteq w^\gamma(y')R''$. So
$$G_i = \delta_if_0 + w^\gamma\sum_l(\delta_if_l + \gamma_if_l)y'_l + w^{2\gamma}\rho_i,$$
$$G'_2 = \partial_{w_2}f_0 + w^\gamma\sum_l\partial_{w_2}f_l\,y'_l + w^{2\gamma}\rho'_2, \qquad H_l = w^\gamma f_l + w^{2\gamma}\rho''_l,$$
with $\rho_i, \rho'_2 \in (y')^2R''$ and $\rho''_l \in (y')R''$.

*The terms.* By Lemma 11.4.3, part 2, in $S_m$, the ideal $J_{D_m}(f_0)$ is generated by the $\delta_if_0$ for $i \le r$ and by $\partial_{w_2}f_0$ if $r = 1$. So each of these elements lies in $w^\alpha S_m$ if $J_{D_m}(f_0) = w^\alpha S_m$, and each of them is $0$ if $J_{D_m}(f_0) = 0$. If $f_l = \varepsilon_lw^{\beta_l}$, then $\delta_if_l = w^{\beta_l}(\beta_{l,i}\varepsilon_l + \delta_i\varepsilon_l)$, and if $r = 1$ then $\partial_{w_2}f_l = w^{\beta_l}\partial_{w_2}\varepsilon_l$, because $\partial_{w_2}w_1 = 0$. So the terms of $G_i$ and of $G'_2$ lie in $w^\alpha R''$, in $w^{\beta_l + \gamma}R''$ and in $w^{2\gamma}R''$, and the terms of $H_l$ lie in $w^{\beta_l + \gamma}R''$ and in $w^{2\gamma}R''$. The monomial $w^\mu$ divides each of them, because $\mu \le e$ for each $e \in E$ and $\mu \le 2\gamma$. So $J_{D_m}(f) \subseteq w^\mu R''$.

*The reverse inclusion.* Let $\mathfrak{m}''$ be the maximal ideal of $R''$. If $\mu = \beta_{l_0} + \gamma$ for some $l_0$, then $2\gamma - \mu \in \mathbb{N}^r$, and
$$H_{l_0} = w^\mu\big(\varepsilon_{l_0} + w^{2\gamma - \mu}\rho''_{l_0}\big).$$
Here $\rho''_{l_0} \in (y') \subseteq \mathfrak{m}''$, so the factor in brackets is a unit, and $w^\mu \in J_{D_m}(f)$. Otherwise $\mu = \alpha$. Choose $s_1, \dots, s_r$, and $s'_2$ if $r = 1$, in $S_m$ with $\sum_is_i\delta_if_0 + s'_2\partial_{w_2}f_0 = w^\alpha$, where $s'_2 = 0$ if $r = 2$. The same combination of the $G_i$ and of $G'_2$ is
$$w^\alpha + w^\gamma\sum_l\big(\textstyle\sum_is_i(\delta_if_l + \gamma_if_l) + s'_2\partial_{w_2}f_l\big)y'_l + w^{2\gamma}\big(\textstyle\sum_is_i\rho_i + s'_2\rho'_2\big).$$
The middle sum lies in $\sum_lw^{\beta_l + \gamma}(y')R''$, where only the $l$ with $f_l \ne 0$ occur, and the last term lies in $w^{2\gamma}(y')R''$. The monomial $w^\alpha$ divides $w^{\beta_l + \gamma}$ and $w^{2\gamma}$, because $\alpha = \mu$. So the combination is $w^\alpha(1 + g)$ with $g \in (y')R'' \subseteq \mathfrak{m}''$, and $w^\alpha \in J_{D_m}(f)$. In both cases $J_{D_m}(f) = w^\mu R''$.

Part 3. By part 1, $A \subseteq A_1 \subseteq A'' \subseteq \mathcal{O}_\nu$, the ring $R''$ is regular, and $D_m$ is a normal crossings divisor of $R''$. Part 2 gives $J_{D_m}(f) = w^\mu R''$. $\square$

The proof is the proof of Theorem 11.17.5, part 2, with two changes. The coefficients $f_0$ and $f_l$ are not series in one variable $t$. They are elements of the surface ring $S_m$, and the good stage makes them monomials. The divisor parameters $w_1, w_2$ are not chosen in the chart. The quadratic sequence of the surface chooses them. If $r = 2$ the condition on $E$ asks that the monomials $w^\alpha$ and $w^{\beta_l + \gamma}$ have a least one for divisibility. If $r = 1$ this always holds, and the condition takes a simple form.

**Corollary 11.19.8 (one component).** In Theorem 11.19.7, let $r = 1$, so $D_m = \{w\}$. Let $a = \alpha$ if $J_{\{w\}}(f_0) \ne 0$ and $a = \infty$ otherwise. Let $b = \min\{\beta_l : f_l \ne 0\}$, with $b = \infty$ if each $f_l$ is $0$. Let $c_0 = \min(\lceil a/2\rceil, b)$, with $\lceil\infty/2\rceil = \infty$. Let $c \in \mathbb{N}$ with $c\nu(w) < \eta$, and take $\gamma = c$.

1. If $c_0 < \infty$, the set $E$ has the least element $\min(a, b + c)$, and $\min(a, b + c) \le 2c$ if and only if $c \ge c_0$.
2. If $c \ge c_0$, then $J_{\{w\}}(f) = w^{\min(a, b + c)}R''$.
3. Such a $c$ exists if and only if $c_0 < \infty$ and $c_0\nu(w) < \eta$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. If $c_0 < \infty$, then $a < \infty$ or $b < \infty$, so $E \subseteq \mathbb{N}$ is not empty. Its least element is $\min(a, b + c)$. We have $\min(a, b + c) \le 2c$ if and only if $a \le 2c$ or $b \le c$. Since $c$ is an integer, $a \le 2c$ holds if and only if $\lceil a/2\rceil \le c$. So the condition is $c_0 \le c$.

Part 2. Part 1 and Theorem 11.19.7, part 2.

Part 3. If $c_0 < \infty$ and $c_0\nu(w) < \eta$, take $c = c_0$. Conversely, if $c \ge c_0$ and $c\nu(w) < \eta$, then $c_0 \le c < \infty$ and $c_0\nu(w) \le c\nu(w) < \eta$. $\square$

**Corollary 11.19.9 (a value criterion in rational rank one).** Let $A_1$, $R$ and $u, v, y_1, \dots, y_{n-2}$ be a surface chart for $(M, \nu) \in \mathcal{C}(n, k)$ with $n \ge 3$ and $\operatorname{rr}\Gamma_{M_0} = 1$, for example with $\operatorname{rr}\Gamma_M = 1$. Let $f \in R$ be adapted to the chart, assume that some $f_l$ is not $0$, and let
$$\nu_1 = \min\{\nu(f_l) : f_l \ne 0\}.$$
If $\nu_1 < \eta$, then for each normal crossings divisor $D_0$ of $S$ there is a good stage $m$ with $D_m = \{w\}$. For each such stage, with $a$ and $b$ as in Corollary 11.19.8, we have $b\nu(w) = \nu_1$, the integer $c = b$ satisfies $c\nu(w) < \eta$ and $c \ge c_0$, and
$$J_{\{w\}}(f) = w^{\min(a, 2b)}R''.$$
If also $f \in A \setminus M^p$ for an affine model $A \subseteq A_1$ as in Definition 11.6.1, these are data of $\mathrm{MJ}$ for $M$, $A$ and $f$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Lemma 11.19.6, part 3, gives the good stage $m$ with $D_m = \{w\}$. At this stage each nonzero $f_l$ is $\varepsilon_lw^{\beta_l}$ with a unit $\varepsilon_l$, so $\nu(f_l) = \beta_l\nu(w)$, and $\nu_1 = b\nu(w)$. Then $c = b$ has $c\nu(w) = \nu_1 < \eta$, and $c_0 \le b = c$. Corollary 11.19.8, part 2, gives $J_{\{w\}}(f) = w^{\min(a, b + b)}R''$. The last claim is Theorem 11.19.7, part 3. $\square$

The condition $\nu_1 < \eta$ does not depend on $D_0$ or on the stage. It compares two values on the chart: the least value of a linear coefficient $f_l$, which lives on the surface, and the least value of a transversal parameter. Compare it with Theorem 11.17.5. There the linear coefficients are series in one variable $t$, and the orders $\beta_0$ and $\beta_1$ are measured along the curve $y = 0$. Here the coefficients may involve two variables, and only the parameters $y_l$ outside the surface must have a large value. In Example 11.19.14 the parameter $x$ lies on the surface. Its value $5$ bounds the contact of Theorem 11.17.5 by $5/2$, but it does not enter the condition of Corollary 11.19.9.

### An obstruction

The criterion has an obstruction of the same kind as Corollary 11.18.2. It comes from the power of the maximal ideal that contains $f$.

**Proposition 11.19.10 (the surface contact bounds the criterion).** Let $A_1$, $R$ and $u, v, y$ be a surface chart for $(M, \nu) \in \mathcal{C}(n, k)$, with the surface contact $\kappa$. Let $f \in R$ be adapted to the chart, and let $f \in \mathfrak{m}_R^N$ with $N \ge 1$.

1. $f_0 \in \mathfrak{m}_S^N$ and $f_l \in \mathfrak{m}_S^{N-1}$ for each $l$.
2. Let $D_0$, a good stage $m$ and $\gamma$ satisfy the assumptions of Theorem 11.19.7, part 2. Then $(N - 1)\nu(\mathfrak{m}_S) \le \nu(w^\mu) < 2\eta$.
3. If $N \ge 1 + 2\kappa$, then no $D_0$, good stage $m$ and $\gamma$ satisfy the assumptions of Theorem 11.19.7, part 2, for $f$ on this chart.
4. Let $A \subseteq \mathcal{O}_\nu$ be an affine model of $M/k$ with the center $P$ of $\nu$, and let $K$ be the supremum of $\kappa$ over all surface charts $A_1 \supseteq A$. If $K < \infty$ and $f \in P^N$ with $N \ge 1 + 2K$, then Theorem 11.19.7, part 2, applies to $f$ on no surface chart above $A$ to which $f$ is adapted.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. The proof is elementary.

*Proof.* Part 1. By Lemma 11.19.2, part 4, $f_0 = F_0$ and $f_l = F_{e_l}$ in $\hat R = k[[U, V, Y]]$. Since $f \in (U, V, Y)^N$, each monomial $U^iV^jY^J$ of $f$ has $i + j + |J| \ge N$. So $f_0 \in (U, V)^N\hat S$ and $f_l \in (U, V)^{N-1}\hat S$. The ring $\hat S$ is faithfully flat over $S$, so $\mathfrak{m}_S^N\hat S \cap S = \mathfrak{m}_S^N$ [Mat, Sections 7 and 8]. This gives the claim.

Part 2. Each element of $\mathfrak{m}_S^{N-1}S_m$ has a value at least $(N - 1)\nu(\mathfrak{m}_S)$, because $S_m \subseteq \mathcal{O}_\nu$. If $f_l \ne 0$, then $\nu(w^{\beta_l}) = \nu(f_l) \ge (N - 1)\nu(\mathfrak{m}_S)$ by part 1. If $J_{D_m}(f_0) = w^\alpha S_m$, then $w^\alpha \in J_{D_m}(f_0) \subseteq J_\emptyset(f_0)$ by Lemma 11.4.3, part 5, in $S_m$. The ideal $J_\emptyset(f_0)$ of $S_m$ is generated by $\partial_{w_1}f_0$ and $\partial_{w_2}f_0$. By the chain rule for $S \subseteq S_m$, $\partial_{w_i}f_0 = \partial_uf_0\,\partial_{w_i}u + \partial_vf_0\,\partial_{w_i}v$, where $\partial_u$ and $\partial_v$ are the derivations of $S$. They map $\mathfrak{m}_S^N$ into $\mathfrak{m}_S^{N-1}$ by the rule of Leibniz. So $w^\alpha \in \mathfrak{m}_S^{N-1}S_m$, and $\nu(w^\alpha) \ge (N - 1)\nu(\mathfrak{m}_S)$. The element $\mu$ of $E$ is $\alpha$ or some $\beta_l + \gamma$, so $\nu(w^\mu) \ge (N - 1)\nu(\mathfrak{m}_S)$. Since $\mu \le 2\gamma$, $\nu(w^\mu) \le 2\nu(w^\gamma) < 2\eta$.

Part 3. If the assumptions held, part 2 would give $(N - 1)\nu(\mathfrak{m}_S) < 2\eta = 2\kappa\nu(\mathfrak{m}_S)$, so $N < 1 + 2\kappa$.

Part 4. For a surface chart above $A$ the center $P$ lies in $\mathfrak{m}_R$, so $f \in \mathfrak{m}_R^N$, and $N \ge 1 + 2K \ge 1 + 2\kappa$. Part 3 applies. $\square$

For $n = 2$ the surface contact is $\infty$, and there is no obstruction. For $n \ge 3$ the question is whether $K$ can be finite. Corollary 11.18.2 has the same form, with the contact $\Theta(A)$ of curves. Proposition 11.19.12 below shows that $K = \infty$ for the pair of Proposition 11.19.11 and the model $k[x, y, z]$. On one chart of Example 11.19.14 the criterion of Theorem 11.17.5 fails, and the surface criterion holds. We do not know a pair with $n \ge 3$ and $K < \infty$.

### A pair of dimension 3 over the pair of Section 11.18

**Proposition 11.19.11 (a pair of $\mathcal{C}(3, k)$).** Let $K = k(x, y)$ with the valuation $\nu$ of Proposition 11.18.6, so $\nu(y) = 2$, $\nu(x) = 5$ and $\Gamma_K = \mathbb{Z}[1/2]$. Let $(\hat K, \hat\nu)$ be a completion of $(K, \nu)$, and let $N \ge 1$.

1. $\hat K$ has the value group $\mathbb{Z}[1/2]$ and the residue field $k$. The closure of $k(y)$ in $\hat K$ is a field $k((y))$ of Laurent series, and $\hat\nu = 2\operatorname{ord}_y$ on it.
2. There is $\psi \in k[[y]]$ with $\psi(0) = 1$ that is transcendental over $K$.
3. Let $F = k(x, y, z)$ with a variable $z$. The homomorphism $F \to \hat K$ over $K$ with $z \mapsto y^N\psi$ is defined and injective. Let $\nu$ also denote the restriction of $\hat\nu$ to $F$. Then $\nu(z) = 2N$, $\Gamma_F = \mathbb{Z}[1/2]$ and $F\nu = k$. So $(F, \nu) \in \mathcal{C}(3, k)$ is a pair of Lemma 11.17.2 with $n = 3$.
4. Write $\psi = \sum_{i \ge 0}\psi_iy^i$, and let $P_d = \sum_{i \le d}\psi_iy^i$ for $d \ge 0$. Then $z_d = z - y^NP_d(y)$ has $\nu(z_d) \ge 2(N + d + 1)$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It quotes two facts on completions from [Kuh-book]. We do not claim that the pair is new.

*Proof.* Part 1. A completion of a valued field of rank one has the same value group and the same residue field [Kuh-book]. The restriction of $\nu$ to $k(y)$ is $2\operatorname{ord}_y$: a polynomial $g = y^eg_1$ with $g_1(0) \ne 0$ has $\nu(g_1) = 0$, because $g_1 - g_1(0)$ lies in $yk[y] \subseteq \mathfrak{m}_\nu$, so $\nu(g) = 2e$. The closure of $k(y)$ in $\hat K$ is complete, and $k(y)$ is dense in it. So it is a completion of $(k(y), 2\operatorname{ord}_y)$, and completions are unique up to a unique isomorphism over $k(y)$ [Kuh-book]. The field $k((y))$ with $2\operatorname{ord}_y$ is such a completion.

Part 2. The field $k((y))$ has an infinite transcendence degree over $k(y)$ [Kuh-book], as in Example 11.2.11. The field $K$ has the transcendence degree 1 over $k(y)$. If each element of $k((y))$ were algebraic over $K$, then $k((y))$ would lie in the algebraic closure of $K$ in $\hat K$, which has the transcendence degree 1 over $k(y)$. This is false. So some $\psi_1 \in k((y))$ is transcendental over $K$. Write $\psi_1 = y^{-e}\psi_2$ with $\psi_2 \in k[[y]]$. Then $\psi_2$ and $\psi = 1 + y\psi_2$ are transcendental over $K$, and $\psi(0) = 1$.

Part 3. Since $y^N\psi$ is transcendental over $K$, the map $K[z] \to \hat K$ with $z \mapsto y^N\psi$ is injective, and it extends to $F = K(z)$. The element $y\psi_2$ lies in $k[[y]]$ with $\hat\nu(y\psi_2) \ge 2 > 0$, so $\hat\nu(\psi) = 0$ and $\nu(z) = 2N$. The value group of $F$ lies between $\Gamma_K = \mathbb{Z}[1/2]$ and $\Gamma_{\hat K} = \mathbb{Z}[1/2]$, and the residue field lies between $k$ and $k$. So $\Gamma_F = \mathbb{Z}[1/2]$, $\nu$ has rank one, $F\nu = k$, and $F$ has the transcendence degree 3. The group $\mathbb{Z}[1/2]$ has the rational rank one, and it is not finitely generated (Proposition 11.18.6, part 3).

Part 4. In $\hat K$ we have $z_d = y^N(\psi - P_d)$, and $\psi - P_d \in y^{d+1}k[[y]]$. So $\nu(z_d) \ge 2N + 2(d + 1)$ by part 1. $\square$

**Proposition 11.19.12 (MJ for the pair when $\partial_zf \ne 0$).** Let $(F, \nu)$ be the pair of Proposition 11.19.11, let $M = F$ and $A = k[x, y, z]$.

1. $A \subseteq \mathcal{O}_\nu$, the center of $\nu$ on $A$ is $(x, y, z)$, and its local ring $R_0 = k[x, y, z]_{(x, y, z)}$ is regular. For each $d \ge 0$, $A_1 = A$ with the parameters $u = y$, $v = x$ and $y_1 = z_d$ is a surface chart. Its surface pair is the pair $(K, \nu)$ of Proposition 11.18.6, and $S = S_0$. Each element of $A$ is adapted to it, and its surface contact is at least $N + d + 1$.
2. Let $f \in A$ with $\partial_zf \ne 0$. Then $f \notin F^p$, and there are an affine model $A''$ of $F/k$ with $A \subseteq A'' \subseteq \mathcal{O}_\nu$ whose local ring $R''$ at the center is regular, an element $w$ of a regular system of parameters of $R''$, and $\mu \in \mathbb{N}$ with $J_{\{w\}}(f) = w^\mu R''$. So the conclusion of $\mathrm{MJ}$ holds for $M = F$, this $A$ and each $f \in A$ with $\partial_zf \ne 0$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. The values $\nu(x) = 5$, $\nu(y) = 2$ and $\nu(z) = 2N$ are positive. So $A \subseteq \mathcal{O}_\nu$, and the center is a maximal ideal that contains $x, y, z$, so it is $(x, y, z)$. Since $z = z_d + y^NP_d(y)$, we have $A = k[x, y, z_d]$, and $y, x, z_d$ generate the maximal ideal of $R_0$. So they are a regular system of parameters. The surface field is $k(y, x) = K$, with the restriction of $\nu$, and $S = k[x, y]_{(x, y)} = S_0$. Each $f \in A$ is $\sum_ig_i(x, y)z_d^i$ with $g_i \in k[x, y] \subseteq S$, so $f$ is adapted with $f_0 = g_0$ and $f_1 = g_1$. The least value on $\mathfrak{m}_S$ is $\nu(y) = 2$, and $\eta = \nu(z_d) \ge 2(N + d + 1)$ by Proposition 11.19.11, part 4. So $\kappa \ge N + d + 1$.

Part 2. The derivation $\partial_z$ of $F = k(x, y, z)$ kills $F^p$, so $f \notin F^p$. Let $g = \partial_zf \in A$. By the Taylor formula in $z$, the coefficient $f_1 = g_1$ of $z_d$ in $f = f(x, y, z_d + y^NP_d(y))$ is $g(x, y, y^NP_d(y))$. In $k[x, y, Z, Z_0]$ the element $Z - Z_0$ divides $g(x, y, Z) - g(x, y, Z_0)$, and the quotient has values at least $0$ at $Z = z$ and $Z_0 = y^NP_d(y)$. So $\nu(g - f_1) \ge \nu(z_d) \ge 2(N + d + 1)$. Since $g \ne 0$, its value is finite. Choose $d$ with $2(N + d + 1) > \nu(g)$. Then $f_1 \ne 0$ and $\nu(f_1) = \nu(g) < 2(N + d + 1) \le \eta$. Corollary 11.19.9, for this chart and $\operatorname{rr}\Gamma_K = 1$, gives the data. $\square$

Proposition 11.19.12 is a partial result. It covers one model $A$, the field $M = F$, and the elements $f$ with $\partial_zf \ne 0$. It does not cover the elements $f \in k[x, y, z^p] \setminus F^p$, other models above or beside $A$, or the subfields $M$ of finite index. So it does not prove $\mathrm{MJ}(F, \nu)$. Section 11.20 removes the first two limits (Theorem 11.20.6), and the third stays open (Problem 11.20.11).

### Worked examples

**Example 11.19.13 (the case $n = 2$ and the data of Section 11.18).** Let $n = 2$. A surface chart is a regular system of parameters $u, v$ of $R$, and there are no $y_l$. The ring $S = k[u, v]_{(u, v)}$ lies in $R$, but it need not be equal to $R$, and $M_0$ need not be equal to $M$. For example, if $R = k[u, t]_{(u, t)}$ and $v = t(t - 1)$, then $u, v$ is a regular system of parameters of $R$, and $t \notin M_0 = k(u, v)$. An element $f \in R$ is adapted if and only if $f \in S$, and then $f_0 = f$. Now assume that $R = S$. Then $M_0 = M$, $\nu_0 = \nu$, and each $f \in R$ is adapted. The ring $A^{(m)} = A_1[B_m]$ lies in $S_m$, because $A_1 \subseteq R = S \subseteq S_m$ and $B_m \subseteq S_m$. So $R^{(m)} \subseteq S_m$, and $R^{(m)} = S_m$ by Lemma 11.19.4, part 1. At a good stage with $J_{D_m}(f) = w^\alpha S_m$, take $\gamma = \alpha$. Then $E = \{\alpha\}$ and $\alpha \le 2\gamma$, so Theorem 11.19.7 gives $J_{D_m}(f) = w^\alpha S_m$. This is the conclusion of Theorem 11.11.9 at the stage $m$, and Lemma 11.19.6, part 1, finds the stage by Theorem 11.11.9.

Now let $(F, \nu)$ be the pair of Proposition 11.18.6, $A_1 = k[x, y]$, $u = y$, $v = x$ and $f = xy^4$. Here $R = S_0 = S$. Take $D_0 = \{y\}$. Definition 11.11.2 starts with $x_0 = y$ and $y_0 = x$, because $\nu(y) = 2 < 5 = \nu(x)$. So $D_0 = \{w\}$ with $w = y$ and $w_2 = x$. In $S_0$ the ideal $J_{\{y\}}(xy^4)$ is generated by $y\partial_y(xy^4) = 4xy^4$ and $\partial_x(xy^4) = y^4$, so it is $y^4S_0$. So the stage $0$ is good with $\alpha = 4$, and Theorem 11.19.7 gives $J_{\{y\}}(xy^4) = y^4S_0$ on $A'' = A_1$. These are the data of Corollary 11.18.8, part 4. By Corollary 11.18.8, part 2, the criterion of Theorem 11.17.5 fails on each regular chart above $A_1$ for this $f$.

This statement is not in Lean.

**Example 11.19.14 (a pair of dimension 3 where a curve chart fails and the surface works).** Let $N \ge 3$, let $(F, \nu)$ be the pair of Proposition 11.19.11, $A = k[x, y, z]$ with the local ring $R_0$ at the center, and
$$f = xy^4 + z(x + y^3).$$
We use the notation $u_j, v_j, w_j, S_j, S'_j$ of Section 11.18 for the surface $K = k(x, y)$.

1. *The element.* $\partial_zf = x + y^3 \ne 0$, so $f \notin F^p$, and Proposition 11.19.12 applies.
2. *No data on $R_0$ for $D = \emptyset$ or $D = \{y\}$.* The ideal $J_{\{y\}}(f)$ of $R_0$ is generated by $y\partial_yf = 4xy^4 + 3zy^3$, $\partial_xf = y^4 + z$ and $\partial_zf = x + y^3$. All three lie in the maximal ideal. If $J_{\{y\}}(f) = gR_0$, then $g$ is not a unit and divides $x + y^3$ and $z + y^4$. These are two members of the regular system of parameters $y, x + y^3, z + y^4$, so they are prime elements that are not associate. This is impossible. The same argument works for $J_\emptyset(f)$, which is generated by $4xy^3 + 3zy^2$, $y^4 + z$ and $x + y^3$.
3. *The curve fails on this chart.* Take $t = y$, $y_1 = x$ and $y_2 = z$ in Theorem 11.17.5. Then $\theta = \min(5, 2N)/2 = 5/2$. In $k[[T, X, Z]]$ we have $f = T^4X + T^3Z + XZ$. The coefficient $f_0$ of $X^0Z^0$ is $0$, so $\beta_0 = \infty$. The linear coefficients are $T^4$ for $X$ and $T^3$ for $Z$, so $\beta_1 = \min(4, 3) = 3$. Then $\min(\lceil\beta_0/2\rceil, \beta_1) = 3 > 5/2$, and Theorem 11.17.5, part 4, does not apply to this chart.
4. *The surface chart.* Take $u = y$, $v = x$ and $y_1 = z$. This is a surface chart, by the proof of Proposition 11.19.12, part 1, with $z$ in place of $z_d$. Each element of $A$ is adapted to it. Then $f_0 = xy^4$, $f_1 = x + y^3$ and $\eta = 2N$. The value $\nu(f_1) = \min(5, 6) = 5$ is less than $\eta$, because $N \ge 3$. So Corollary 11.19.9 applies.
5. *The surface sequence.* Take $D_0 = \{y\}$. We follow Definition 11.11.2 and use Proposition 11.18.6, part 4, and Lemma 11.18.5, part 1.

| $j$ | ring | $x_j$ | $y_j$ | $D_j$ | $c_j$ |
| --- | --- | --- | --- | --- | --- |
| 0 | $S_0$ | $u_0$ | $v_0$ | $\{u_0\}$ | $0$ |
| 1 | $S'_0$ | $u_0$ | $w_0$ | $\{u_0\}$ | $0$ |
| 2 | $S_1$ | $u_1$ | $u_0$ | $\{u_0\}$ | $0$ |
| 3 | $S'_1$ | $u_1$ | $u_1 + w_1$ | $\{u_1, u_1 + w_1\}$ | $1$ |
| 4 | $S_2$ | $u_2$ | $u_1$ | $\{u_1\}$ | |

At $j = 0$, $y_0/x_0 = w_0$ has the value $3$, so $c_0 = 0$, and $y_0 \notin D_0$, so $D_1 = \{u_0\}$. At $j = 1$, $y_1/x_1 = u_1$ has the value $1 < 2 = \nu(u_0)$, so the parameters are exchanged, and $D_2 = \{u_0\} = \{y_2\}$. At $j = 2$, $y_2/x_2 = u_0/u_1 = u_1 + w_1$ has the value $1$, so $c_2 = 0$, and $y_2 \in D_2$. So $D_3 = \{u_1, u_1 + w_1\}$. At $j = 3$, $y_3/x_3 = 1 + u_2$, so $c_3 = 1$ and $z_3 = u_2$, with $\nu(u_2) = 1/2 < 1$. So $D_4 = \{u_1\}$, and $x_4 = u_2$, $y_4 = u_1$.
6. *The stage 4 is good.* In $S_2$ we have $u_0 = u_1^2(1 + u_2)$, $y = u_0$ and $x = u_0^2u_1$. So $f_0 = u_0^6u_1 = u_1^{13}(1 + u_2)^6$, and $J_{\{u_1\}}(f_0)$ is generated by $13u_1^{13}(1 + u_2)^6$ and $6u_1^{13}(1 + u_2)^5$. Since $13$ and $6$ are coprime, one of them is a unit of $k$, so $a = 13$. Next $f_1 = u_1^5(1 + u_2)^2 + u_1^6(1 + u_2)^3 = u_1^5(1 + u_2)^2(1 + u_1 + u_1u_2)$, so $b = 5$. Here $w = u_1$, $\nu(w) = 1$, and $b\nu(w) = 5 = \nu(f_1)$. Corollary 11.19.8 gives $c_0 = \min(7, 5) = 5$, and $5 < 2N$. With $c = 5$ we get $J_{\{u_1\}}(f) = u_1^{\min(13, 10)}R'' = u_1^{10}R''$.
7. *The models, by hand.* We can take $B_4 = k[u_1, u_2]$. It contains $x = u_1^5(1 + u_2)^2$ and $y = u_1^2(1 + u_2)$, and its local ring at the center is $S_2$ by Lemma 11.18.5, part 2. So $A^{(4)} = k[u_1, u_2, z]$ and $A'' = k[u_1, u_2, z']$ with $z' = z/u_1^5$ and $\nu(z') = 2N - 5 > 0$. In $A''$,
$$f = u_1^{13}(1 + u_2)^6 + u_1^{10}z'\varepsilon, \qquad \varepsilon = (1 + u_2)^2(1 + u_1 + u_1u_2).$$
The generator $\partial_{z'}f = u_1^{10}\varepsilon$ is $u_1^{10}$ times a unit of $R''$, and $u_1\partial_{u_1}f$ and $\partial_{u_2}f$ lie in $u_1^{10}R''$. This confirms $J_{\{u_1\}}(f) = u_1^{10}R''$.

The stages $0$, $1$ and $2$ are not good, and the stage $3$ is good with two components (Exercise 5). The data of item 7 do not contradict item 2: they live on the model $A''$ above $A$, with the divisor $\{u_1\}$, and $u_1 = x/y^2$ does not lie in $R_0$.

This statement is not in Lean.

### The open questions

**Problem 11.19.15 (surface charts above a model).** Let $(F, \nu)$ be a pair of Lemma 11.17.2 with $n \ge 3$, and let $M$, $A$ and $f$ be as in Definition 11.6.1.

1. Find a surface chart $A_1 \supseteq A$ to which $f$ is adapted, a divisor $D_0$, a good stage $m$ and $\gamma$ that satisfy the assumptions of Theorem 11.19.7, part 2.
2. Let $K(A)$ be the supremum of the surface contact over the surface charts above $A$ to which each element of $A$ is adapted. Is $K(A) = \infty$ for each pair and each $A$?
3. For the pair of Proposition 11.19.11 and $A = k[x, y, z]$, find the data of $\mathrm{MJ}$ for each $f \in k[x, y, z^p] \setminus F^p$.

Status: open in this handbook. By Proposition 11.19.10, part 4, part 1 for each $f$ above $A$ needs charts of large surface contact. Proposition 11.19.12 solves part 1 for the pair of Proposition 11.19.11, the model $k[x, y, z]$, $M = F$ and each $f$ with $\partial_zf \ne 0$, and its proof gives $K(A) = \infty$ for this pair and this model. Section 11.20 solves parts 1 and 3 for the pairs of Proposition 11.19.11 and $M = F$, for each model $A$ and each $f \in A \setminus F^p$ (Theorem 11.20.6), and it shows $K(A) = \infty$ for these pairs and each $A$ (Corollary 11.20.7). For these pairs part 1 stays open for the subfields $M$ of finite index outside the family of Corollary 11.20.8 (Problem 11.20.11), and for the other pairs of Lemma 11.17.2 all three parts stay open. These results of Section 11.20 are results of this project, and no outside referee has read their proofs. This statement is not in Lean.

Part 3 is the case where each linear coefficient $f_l$ is $0$ on the charts of Proposition 11.19.12. Then the criterion needs $\lceil a/2\rceil\nu(w) < \eta$, and the exponent $a$ depends on the chart and on the stage. This section knows no bound for $a\nu(w)$ in terms of $f$ alone. Lemma 11.20.5 gives one for the pairs of Proposition 11.19.11. Part 1 also needs adapted charts. If $R$ is not a localization of a polynomial ring in $u, v, y$, the map $S \to R/(y)$ need not be onto, and an element of $R$ need not be adapted.

### Exercises

1. Let $A_1$, $R$ and $u, v, y$ be a surface chart. Show that each element of $R$ is adapted if and only if the map $S \to R/(y)$ is onto, and that this map is then an isomorphism. Show that it is onto if $R$ is the localization of $k[u, v, y_1, \dots, y_{n-2}]$ at the origin.
2. In the pair of Proposition 11.18.6 with $u = y$, $v = x$ and $f = xy^4$, take $D_0 = \emptyset$. Show that the stage $0$ is not good, that $D_1 = \{u_0\}$, and that the stage $1$ is good with $a = 5$ and $J_{\{u_0\}}(f) = u_0^5S'_0$.
3. In Corollary 11.19.8 assume that $c_0 < \infty$ and that $f = f_0 + \sum_lf_ly_l$ exactly, that is, $h = 0$. Show that $J_{\{w\}}(f) = w^{\min(a, b + c)}R''$ for each $c \in \mathbb{N}$ with $c\nu(w) < \eta$, also when $c < c_0$. In Example 11.19.14 with $N \ge 4$, at the stage $4$, compute the exponent for $c = 4$, $c = 6$ and $c = 7$.
4. Let $M_0 = k(u, v)$ with the monomial valuation $\nu(u) = 1$ and $\nu(v) = \sqrt 2$, and let $D_0 = \emptyset$ on $S = k[u, v]_{(u, v)}$. Show that $c_j = 0$ for each $j$, and that $D_j$ has two elements for each $j \ge 2$. Deduce that Lemma 11.19.6, part 2, fails without the hypothesis of rational rank one.
5. In Example 11.19.14, show that the stages $0$, $1$ and $2$ are not good. Show that the stage $3$ is good with $D_3 = \{u_1, s\}$, where $s = u_1 + w_1$, $\alpha = (7, 6)$ and $\beta_1 = (3, 2)$. Show that Theorem 11.19.7 applies with $\gamma = (3, 2)$, and that it gives $J_{\{u_1, s\}}(f) = u_1^6s^4R''$.

### What this section does not prove

- It does not prove $\mathrm{MJ}(F, \nu)$ for any new pair. Proposition 11.19.12 gives the conclusion of $\mathrm{MJ}$ for one model, the field $M = F$ and the elements $f$ with $\partial_zf \ne 0$, for one pair of $\mathcal{C}(3, k)$.
- It does not prove that a surface chart above a given model exists to which a given $f$ is adapted (Problem 11.19.15, part 1).
- It does not treat the case where each linear coefficient $f_l$ is $0$ beyond Corollary 11.19.8. Then the criterion needs $\lceil a/2\rceil\nu(w) < \eta$, and we give no bound for $a$ (Problem 11.19.15, part 3).
- It does not decide whether the supremum $K(A)$ of the surface contact can be finite for $n \ge 3$ (Problem 11.19.15, part 2).
- For $\operatorname{rr}\Gamma_{M_0} = 2$ the divisors $D_m$ can have two components for each $m \ge 2$ (Exercise 4 shows this for one example). Theorem 11.19.7 covers this case, but we give no value criterion like Corollary 11.19.9 for it.
- It does not show that Theorem 11.17.5 fails on every chart of Example 11.19.14. It shows the failure on one chart only.
- It gives no new case of local uniformization or of Target T7. Problems 11.17.8 and 11.18.9 stay open for $n \ge 3$.
- It does not prove Theorem 11.11.9, Lemma 11.11.5, the theorem of Cohen, faithful flatness of completions, the theorem of Hölder, or the facts on completions and Laurent series from [Kuh-book]. It uses them.

### Status

- Lemmas 11.19.2, 11.19.3 and 11.19.4 are elementary, and they are proved here in full. We do not claim that they are new.
- Lemma 11.19.6, Theorem 11.19.7, Corollaries 11.19.8 and 11.19.9, and Propositions 11.19.10, 11.19.11 and 11.19.12 are results of this project, proved here in full. Result of this project, not in a journal. No outside referee has read this proof.
- Lemma 11.19.6, part 1, rests on Theorem 11.11.9, which is a result of this project, and on Lemma 11.11.5, which is proved in this handbook and is not new. So Corollary 11.19.9 and Proposition 11.19.12 rest on them too. Theorem 11.19.7 does not use them: it starts from a good stage.
- Proposition 11.19.11 quotes facts on completions and on the transcendence degree of $k((y))$ over $k(y)$ from [Kuh-book].
- Examples 11.19.13 and 11.19.14 are elementary computations, checked by hand. In Example 11.19.14 the exponents $a = 13$, $b = 5$ and $\mu = 10$ were checked twice: through Corollary 11.19.8, and by the direct computation in the coordinates $u_1, u_2, z'$. This check is part of this project. It is not an outside referee.
- Problem 11.19.15 is open in this handbook.
- Nothing in this section is in Lean. The log Jacobian ideal is in Lean as `Singularity.derivationIdeal`, and the statement $\mathrm{MJ}(F, \nu)$ is the Prop `Singularity.MonomialJacobian`.

### Notes and references

- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 14, regular local rings, in Lemma 11.19.3. Sections 7 and 8, faithful flatness of the completion, in Lemma 11.19.2 and Proposition 11.19.10. Section 29, the theorem of Cohen, in Lemma 11.19.2.
- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956). Used: through Lemma 11.11.1 and the quadratic sequence of Volume 5, Section 1.2, in Lemma 11.19.6 and the examples.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the theorem of Hölder, in Lemmas 11.19.2 and 11.19.6. The value group and the residue field of a completion, the uniqueness of completions, and the transcendence degree of $k((y))$ over $k(y)$, in Proposition 11.19.11.
- The idea to split the parameters into a surface and transversal parameters, and to monomialize the coefficients of $f$ on the surface first, is a form of the reduction to lower dimension that is common in the theory of resolution. We do not cite a source for the form used here, and we do not claim that the idea is new.
