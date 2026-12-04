---
title: The monomial Jacobian statement for a pair of dimension three
nodes: []
sources: [Mat, Abh56, Kuh-book, CP08, CP09, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The monomial Jacobian statement for a pair of dimension three

Section 11.19 proves the conclusion of $\mathrm{MJ}$ for one pair $(F, \nu)$ of $\mathcal{C}(3, k)$, but only in a narrow case: the field $M = F$, the one model $k[x, y, z]$, and the elements $f$ with $\partial_zf \ne 0$ (Proposition 11.19.12). Problem 11.19.15 asks for more. This section removes two of the three limits. For each pair of the family of Proposition 11.19.11 we prove the conclusion of $\mathrm{MJ}$ for the field $M = F$, for every affine model $A \subseteq \mathcal{O}_\nu$ and for every $f \in A \setminus F^p$ (Theorem 11.20.6). The third limit, the subfields $M$ of finite index, stays open in general. We prove it for an explicit family of subfields (Corollary 11.20.8), we show that only the subfields that contain some $F^q$ matter for local uniformization (Lemma 11.20.2), and we locate the obstruction for the other subfields (Proposition 11.20.9). Section 11.21 removes this obstruction for the field $M_1 = k(x^p, y^p, z)$ for each odd $p$ with another surface field (Corollary 11.21.11).

The proof has three ideas. They answer the three questions that Section 11.19 leaves open.

The first idea answers the question of models. A general model $A$ does not contain the chart $k[x, y, z_d]$ of Proposition 11.19.12. But each finite subset of $\mathcal{O}_\nu$ lies in a chart of the same kind deeper in the quadratic sequence of the surface: the ring $k[u_J, u_{J+1}, t]$ localized at the origin, where $t = z_d/u_J^e$ is the transversal parameter $z_d$ divided by a power of a surface parameter (Lemma 11.20.3). The transversal parameter can be refined without changing the local ring, and its value tends to $\infty$. So the surface contact above each model is infinite.

The second idea answers the case $\partial_zf \ne 0$ on these new charts. The derivation of the transversal parameter is $u_J^e\partial_z$, so the linear coefficient $f_1$ is close to $u_J^e\partial_zf$, and Corollary 11.19.9 applies as before.

The third idea answers the case $\partial_zf = 0$, which is part 3 of Problem 11.19.15. Then $f_1 = 0$ on each chart, and Theorem 11.19.7 needs a bound for the exponent $\alpha$ of $J_{D_m}(f_0)$ in terms of $f$ alone. Section 11.19 knew no such bound. We prove one: $\nu(w^\alpha) \le \lambda + 9$, where $\lambda$ is the least value of a derivative of $f$ along the surface (Lemma 11.20.5). The number $9$ comes from two facts on the surface of Section 11.18. Each regular parameter of a ring of its quadratic sequence has a value at most $5/2$, and the least values of the maximal ideals along the sequence have a finite sum. The derivatives of $f$ along the surface do not depend on the refinement of the chart, because $\partial_zf = 0$. So the refinement makes the contact larger than the bound.

We are honest about the value of the result. Local uniformization for $n = 3$ is known [CP08], [CP09]. For the pairs of this section it even follows at once from Lemma 11.20.3 (Corollary 11.20.7). So the result gives no new case of local uniformization or of Target T7. Its value is the method: it is the first family of pairs of $\mathcal{C}(3, k)$ with $s \ge 1$ and a value group that is not finitely generated for which this handbook proves the conclusion of $\mathrm{MJ}$ for the field $M = F$, every model and every element, by a proof that monomializes the log Jacobian ideal along a surface.

### The setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. We use the class $\mathcal{C}(n, k)$ of Definition 11.1.1, the statement $\mathrm{MJ}(F, \nu)$ of Definition 11.6.1, the log Jacobian ideal $J_D(f)$ of Definition 11.4.2 with Lemmas 11.4.1 and 11.4.3, the sequence with divisors of Definition 11.11.2, and the surface charts, adapted elements and good stages of Section 11.19 with its chain rule. We use the elements $u_j, v_j, w_j$ and the rings $S_j, S'_j$ of Section 11.18 for the field $K = k(x, y)$ with the valuation $\nu$ of Proposition 11.18.6. So $u_0 = y$, $u_1 = x/y^2$, $\nu(u_j) = 2^{1-j}$, $S_{j+1} = k[u_j, u_{j+1}]_{(u_j, u_{j+1})}$, and the quadratic sequence of $S_0$ along $\nu$ is $S_0, S'_0, S_1, S'_1, \dots$ (Proposition 11.18.6, part 4). The rings of the sequence of Definition 11.11.2 that Section 11.19 calls $S_m$ we call $Q_m$ here, to avoid a clash with the rings $S_j$ of Section 11.18.

**Definition 11.20.1 (the pairs and two parts of MJ).**

1. A *pair of Proposition 11.19.11* is a pair $(F, \nu)$ built there from an integer $N \ge 1$ and a series $\psi = \sum_i\psi_iy^i \in k[[y]]$ with $\psi(0) = 1$ that is transcendental over $K$. So $F = k(x, y, z)$, the valuation $\nu$ extends the valuation of $K$, and $z \mapsto y^N\psi$ under the embedding of $F$ into the completion $\hat K$. We write $P_d = \sum_{i \le d}\psi_iy^i$ and $z_d = z - y^NP_d(y)$, so $\nu(z_d) \ge 2(N + d + 1)$ by Proposition 11.19.11, part 4. We write $\partial_z$ for the derivation of $F$ over $K$ with $\partial_zz = 1$.
2. Let $(F, \nu) \in \mathcal{C}(n, k)$. The statement $\mathrm{MJ}_{\mathrm{top}}(F, \nu)$ is the statement of Definition 11.6.1 for the field $M = F$ only, with each $A$ and each $f$. The statement $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$ is the statement of Definition 11.6.1 for the fields $M$ with $F^q \subseteq M \subseteq F$ for some power $q$ of $p$, with each $A$ and each $f$.

This statement is not in Lean.

So $\mathrm{MJ}(F, \nu)$ implies $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$, and this implies $\mathrm{MJ}_{\mathrm{top}}(F, \nu)$. The statement of Definition 11.6.1 for one field $M$ depends only on $M$ and on the restriction of $\nu$ to $M$: the models, their centers, their local rings and the ideals $J_D(f)$ live in $M$. For $M = F$ the condition $[F : M] < \infty$ holds, and $\mathrm{MJ}_{\mathrm{top}}$ is the statement that Section 11.19 calls the conclusion of $\mathrm{MJ}$ for $M = F$. The fields $M$ with $F^q \subseteq M$ have $[F : M] \le [F : F^q] = q^n$, which is finite.

**Lemma 11.20.2 (the fields that Proposition 11.6.2 uses).** Let $(F, \nu) \in \mathcal{C}(n, k)$, and assume $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$. Then $\nu$ has local uniformization.

This statement is not in Lean. The Lean form of Proposition 11.6.2, `Singularity.hasLocalUniformization_of_monomialJacobian`, takes the full Prop `Singularity.MonomialJacobian` as its hypothesis.

Status: proved in this handbook from Proposition 11.6.2, which takes the theorem of Temkin [Tem13] as an input through Theorem 11.1.5. Result of this project, not in a journal. No outside referee has read this proof.

*Proof.* The proof of Proposition 11.6.2 applies $\mathrm{MJ}(F, \nu)$ only to the fields $M = M_{i-1}$ of the tower of Proposition 11.1.6. Each of them contains $K_0 = M_0$, and $F^q \subseteq K_0$ by Proposition 11.1.6, part 1. So each $M_{i-1}$ is a field with $F^q \subseteq M_{i-1} \subseteq F$, and $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$ gives the data that the proof uses. The rest of the proof does not change. $\square$

The tower is strictly increasing and ends at $M_r = F$, so each field $M_{i-1}$ that the proof uses is a proper subfield of $F$. So the proof of Proposition 11.6.2 never uses the case $M = F$, and $\mathrm{MJ}_{\mathrm{top}}(F, \nu)$ alone gives no step of it. Only proper subfields that contain some $F^q$, such as the fields of Corollary 11.20.8, can feed a step.

### Charts above each model

**Lemma 11.20.3 (surface charts above each model).** Let $(F, \nu)$ be a pair of Proposition 11.19.11, and let $G \subseteq \mathcal{O}_\nu$ be a finite set. There are integers $J \ge 0$, $e \ge 0$ and $d \ge 0$ with the following properties. Put $u = u_J$, $v = u_{J+1}$, $S = k[u, v]_{(u, v)}$, and for $d' \ge d$ put $t_{d'} = z_{d'}/u^e$.

1. $S = S_{J+1}$, and $\nu(t_{d'}) \ge 2(N + d' + 1) - e\nu(u) > 0$ for each $d' \ge d$. So $\nu(t_{d'}) \to \infty$ as $d' \to \infty$.
2. For each $d' \ge d$ the elements $u, v, t_{d'}$ are algebraically independent over $k$, and the ring $T = k[u, v, t_{d'}]_{(u, v, t_{d'})}$ does not depend on $d'$. It is a regular local ring of dimension 3 with residue field $k$, fraction field $F$ and the regular system of parameters $u, v, t_{d'}$, and $\nu$ dominates it.
3. $G \subseteq T$.
4. Let $A \subseteq \mathcal{O}_\nu$ be an affine model of $F/k$ that is generated by $G$, and let $d' \ge d$. There is an affine model $A_1$ of $F/k$ with $A \subseteq A_1 \subseteq T$ whose local ring at the center of $\nu$ is $T$. With $u, v$ and $y_1 = t_{d'}$ it is a surface chart in the sense of Definition 11.19.1, its surface pair is $(K, \nu)$, its surface ring is $S$, each element of $T$ is adapted to it, and $\eta = \nu(t_{d'})$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Write each $g \in G$ as $g = P_g/Q_g$ with $P_g, Q_g \in k[x, y, z]$ and $Q_g \ne 0$. Since $g \in \mathcal{O}_\nu$, $\nu(P_g) \ge \nu(Q_g)$. Choose $d$ with $2(N + d + 1) > \nu(Q_g)$ for each $g \in G$.

*The constant terms.* Since $z = z_d + y^NP_d(y)$, we have $k[x, y, z] = k[x, y, z_d]$. Write $P_g = P_{g,0} + z_dP'_g$ and $Q_g = Q_{g,0} + z_dQ'_g$ with $P_{g,0}, Q_{g,0} \in k[x, y]$ and $P'_g, Q'_g \in k[x, y, z]$. These elements have values at least $0$, so $\nu(Q_g - Q_{g,0}) \ge \nu(z_d) \ge 2(N + d + 1) > \nu(Q_g)$. Hence $\nu(Q_{g,0}) = \nu(Q_g)$, and $Q_{g,0} \ne 0$. In the same way $\nu(P_g - P_{g,0}) > \nu(Q_g)$, so $P_{g,0} = 0$ or $\nu(P_{g,0}) \ge \nu(Q_g)$.

*Monomials on the surface.* The nonzero elements $P_{g,0}$ and $Q_{g,0}$ lie in $k[x, y] \subseteq S_0$. Lemma 11.18.5, part 3, writes each of them as $u_0^{c_0} \cdots u_J^{c_J}\varepsilon$ with $\varepsilon$ a unit of $S_{J+1}$. As in the proof of Proposition 11.18.6, part 1, we can take one $J$ for all of them. By Lemma 11.18.5, part 4, $u_i = u_J^{2^{J-i}}\eta_i$ with $\eta_i \in S_{J+1}^\times$. So $Q_{g,0} = u^{a_g}\varepsilon_g$ and $P_{g,0} = u^{b_g}\varepsilon'_g$ (or $P_{g,0} = 0$) with units $\varepsilon_g, \varepsilon'_g$ of $S_{J+1}$ and $a_g, b_g \in \mathbb{N}$. Comparing values, $a_g\nu(u) = \nu(Q_g)$ and $b_g\nu(u) = \nu(P_{g,0}) \ge \nu(Q_g)$, so $b_g \ge a_g$. Let $e = \max_ga_g$. Then $e\nu(u) = \max_g\nu(Q_g) < 2(N + d + 1)$.

Part 1. By Lemma 11.18.5, part 2, $S_{J+1} = k[u_J, u_{J+1}]_{(u_J, u_{J+1})} = S$. For $d' \ge d$ we have $\nu(z_{d'}) \ge 2(N + d' + 1)$, so $\nu(t_{d'}) \ge 2(N + d' + 1) - e\nu(u) \ge 2(N + d + 1) - e\nu(u) > 0$.

Part 2. By Lemma 11.18.5, part 1, $k(u, v) = K$. The element $t_{d'}$ is transcendental over $K$, because $z$ is and $z = u^et_{d'} + y^NP_{d'}(y)$ with $u^e, y \in K$. So $u, v, t_{d'}$ are algebraically independent, $k(u, v, t_{d'}) = K(z) = F$, and $T$ is the localization of a polynomial ring in three variables at the origin. It is regular of dimension 3 with residue field $k$. The three parameters have positive values by part 1, so $\nu$ dominates $T$. Now let $d' \ge d$. We have
$$t_d - t_{d'} = \frac{z_d - z_{d'}}{u^e} = \frac{y^{N + d + 1}h(y)}{u^e}, \qquad h(y) = \sum_{d < i \le d'}\psi_iy^{i - d - 1} \in k[y].$$
Since $y = u_0 = u^{2^J}\eta_0$ with $\eta_0 \in S^\times$, this is $u^{2^J(N + d + 1) - e}\eta_0^{N + d + 1}h(y)$. Here $2^J\nu(u) = \nu(y) = 2$, so the exponent is $(2(N + d + 1) - e\nu(u))/\nu(u) > 0$. So $c = t_d - t_{d'}$ lies in $uS \subseteq \mathfrak{m}_S$. Hence $S[t_d] = S[t_{d'}]$, and the ideals $(\mathfrak{m}_S, t_d)$ and $(\mathfrak{m}_S, t_{d'})$ of this ring are equal. The ring $T$ is the localization of $S[t_{d'}]$ at $(\mathfrak{m}_S, t_{d'})$, so it does not depend on $d'$.

Part 3. Put $t = t_d$, so $z_d = u^et$. Then $z = u^et + y^NP_d(y) \in S[t]$, and $x, y \in S_0 \subseteq S$. So $P'_g, Q'_g \in S[t]$. Now
$$g = \frac{u^{b_g}\varepsilon'_g + u^etP'_g}{u^{a_g}\varepsilon_g + u^etQ'_g} = \frac{u^{b_g - a_g}\varepsilon'_g + u^{e - a_g}tP'_g}{\varepsilon_g + u^{e - a_g}tQ'_g},$$
with $\varepsilon'_g = 0$ if $P_{g,0} = 0$. The numerator lies in $S[t]$. The denominator lies in $\varepsilon_g + tS[t]$, and $\varepsilon_g$ is a unit of $S$, so the denominator is not in $(\mathfrak{m}_S, t)$ and is a unit of $T$. So $g \in T$.

Part 4. By part 3, $A = k[G] \subseteq T$. Write each $g \in G$ as $h_g/s_g$ with $h_g, s_g \in k[u, v, t_{d'}]$ and $s_g \notin (u, v, t_{d'})$, and put $A_1 = k[u, v, t_{d'}, 1/s_g : g \in G]$. Then $A \subseteq A_1 \subseteq T \subseteq \mathcal{O}_\nu$, and $A_1$ is an affine model of $F/k$. Its center is $P_1 = \mathfrak{m}_T \cap A_1$, because $\nu$ dominates $T$. The elements of $A_1 \setminus P_1$ are units of $T$, so the local ring $(A_1)_{P_1}$ lies in $T$. It contains $k[u, v, t_{d'}]_{(u, v, t_{d'})} = T$, because an element of $k[u, v, t_{d'}]$ outside $(u, v, t_{d'})$ has the value $0$. So the local ring is $T$. By part 2, $u, v, t_{d'}$ is a regular system of parameters of $T$, so we have a surface chart. Its surface field is $k(u, v) = K$, with the restriction of $\nu$, and its surface ring is $S$. Each element of $T$ is adapted, because $T$ is the localization of $k[u, v, t_{d'}]$ at the origin (Exercise 1 of Section 11.19). By definition $\eta = \nu(t_{d'})$. $\square$

So the surface contact $\kappa = \eta/\nu(\mathfrak{m}_S)$ of the charts of part 4 tends to $\infty$ with $d'$, for the same local ring $T$. The model $A_1$ changes with $d'$, because it contains $t_{d'}$, but its local ring at the center of $\nu$ is always $T$. This answers part 2 of Problem 11.19.15 for these pairs: $K(A) = \infty$ for each model $A$ (Corollary 11.20.7).

**Lemma 11.20.4 (the derivations on a chart).** In Lemma 11.20.3, part 4, let $\partial_u$, $\partial_v$ and $\partial_t$ be the derivations of $T$ for the regular system of parameters $u, v, t = t_{d'}$, extended to $F$. Let $D_u$, $D_v$ and $D_z = \partial_z$ be the derivations of $F = k(u, v, z)$ dual to the basis $du, dv, dz$ of $\Omega_{F/k}$. Put $Z = y^NP_{d'}(y) \in K$. Then for each $g \in F$,
$$\partial_ug = D_ug + \big(D_uZ + eu^{e-1}t\big)\partial_zg, \qquad \partial_vg = D_vg + (D_vZ)\,\partial_zg, \qquad \partial_tg = u^e\partial_zg.$$
In particular, if $\partial_zg = 0$, then $\partial_ug = D_ug$, $\partial_vg = D_vg$ and $\partial_tg = 0$, and these do not depend on $d'$.

This statement is not in Lean.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* The field $F = k(u, v, z)$ is purely transcendental over $k$, so $du, dv, dz$ is a basis of $\Omega_{F/k}$. So is $du, dv, dt$, because $\Omega_{T/k}$ has the basis $du, dv, dt$ (Lemma 11.4.1, part 1) and $\Omega_{F/k}$ is its localization. From $z = Z + u^et$ and $Z \in K = k(u, v)$ we get $dz = (D_uZ + eu^{e-1}t)\,du + (D_vZ)\,dv + u^e\,dt$. Put this into $dg = D_ug\,du + D_vg\,dv + \partial_zg\,dz$, and read off the coefficients of $du$, $dv$ and $dt$. The derivation $D_z$ kills $K$ and sends $z$ to $1$, so it is $\partial_z$. $\square$

### A bound on the surface

**Lemma 11.20.5 (a uniform bound on the surface of Section 11.18).** Let $J \ge 0$, $u = u_J$, $v = u_{J+1}$ and $S = S_{J+1}$, with the derivations $\partial_u$ and $\partial_v$ of $S$. Let $f_0 \in S \setminus K^p$, and put
$$\lambda_0 = \min\big(\nu(\partial_uf_0), \nu(\partial_vf_0)\big).$$
Let $D_0$ be a normal crossings divisor of $S$, and let $(Q_i, D_i)$ be the sequence of Definition 11.11.2 with $Q_0 = S$. Let $m \ge 0$ with $D_m \ne \emptyset$ and $J_{D_m}(f_0) = w^\alpha Q_m$, where $w^\alpha$ is a monomial in the elements of $D_m$. Then $\lambda_0 < \infty$ and
$$\nu(w^\alpha) \le \lambda_0 + 9.$$

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* *Finiteness.* By Lemma 11.4.3, part 4, $J_\emptyset(f_0) \ne 0$ in $S$, because $f_0 \notin K^p$. So $\partial_uf_0$ or $\partial_vf_0$ is not $0$, and $\lambda_0 < \infty$.

*The rings.* The quadratic sequence of a ring along $\nu$ depends only on the ring and on $\nu$. By Proposition 11.18.6, part 4, the sequence that starts at $S_{J+1}$ is $Q_{2i} = S_{J+1+i}$ and $Q_{2i+1} = S'_{J+1+i}$. The least value on the maximal ideal of $S_j$ is $\min(\nu(u_j), \nu(v_j)) = \min(2^{1-j}, 5 \cdot 2^{-j}) = 2^{1-j}$, and the least value on the maximal ideal of $S'_j$ is $\min(2^{1-j}, 3 \cdot 2^{-j}) = 2^{1-j}$ (Proposition 11.18.6, part 2).

*The parameters of $Q_m$.* Let $\{w_1, w_2\} = \{x_m, y_m\}$, with $D_m \subseteq \{w_1, w_2\}$. Let $Q_m \in \{S_j, S'_j\}$ with $j \ge J + 1 \ge 1$. Apply Lemma 11.18.3 to $Q_m$ with the regular system $u_j, v_j$ of $S_j$, or $u_j, w_j$ of $S'_j$. The value $\nu(u_j) = 2^{1-j}$ is the least value $a$ on the maximal ideal. The value $\nu(v_j) = \frac{5}{2}a$, or $\nu(w_j) = \frac{3}{2}a$, is not an integer multiple of $a$. So Lemma 11.18.3, part 3, gives $b = 5 \cdot 2^{-j}$ or $b = 3 \cdot 2^{-j}$, and part 2 gives $\nu(z) \le b \le 5 \cdot 2^{-j} \le 5/2$ for each $z \in \mathfrak{m} \setminus \mathfrak{m}^2$. So $\nu(w_1w_2) \le 5$.

*The determinant.* In $\Omega_{Q_m/k}$ write $du = P_{11}\,dw_1 + P_{12}\,dw_2$ and $dv = P_{21}\,dw_1 + P_{22}\,dw_2$ with $P_{ab} \in Q_m$, and let $\Delta = P_{11}P_{22} - P_{12}P_{21}$. We compute $\Delta$ step by step. At the step $i$, Definition 11.11.2 gives $y_i = x_i(z_i + c_i)$, so $dx_i = dx_i$ and $dy_i = (z_i + c_i)\,dx_i + x_i\,dz_i$. The matrix that writes $dx_i, dy_i$ in the basis $dx_i, dz_i$ has the determinant $x_i$. The pair $(x_{i+1}, y_{i+1})$ is $(x_i, z_i)$ or $(z_i, x_i)$, which changes the sign of the determinant at most. The basis $du, dv$ and the basis $dx_0, dy_0$ of $\Omega_{S/k}$ differ by an invertible matrix over $S$, and the same holds for $dx_m, dy_m$ and $dw_1, dw_2$. The determinant of a product of matrices is the product of the determinants. So $\Delta = \varepsilon\,x_0x_1 \cdots x_{m-1}$ with a unit $\varepsilon$ of $Q_m$. By Definition 11.11.2, $\nu(x_i) \le \nu(y_i)$, so $\nu(x_i)$ is the least value on the maximal ideal of $Q_i$. Hence
$$\nu(\Delta) = \sum_{i < m}\nu(x_i) \le 2\sum_{j \ge J + 1}2^{1-j} = 2^{2-J} \le 4.$$

*The comparison.* By the chain rule, $\partial_{w_1}f_0 = P_{11}\partial_uf_0 + P_{21}\partial_vf_0$ and $\partial_{w_2}f_0 = P_{12}\partial_uf_0 + P_{22}\partial_vf_0$. By Cramer's rule,
$$\Delta\,\partial_uf_0 = P_{22}\,\partial_{w_1}f_0 - P_{21}\,\partial_{w_2}f_0, \qquad \Delta\,\partial_vf_0 = -P_{12}\,\partial_{w_1}f_0 + P_{11}\,\partial_{w_2}f_0.$$
By Lemma 11.4.3, part 2, $J_{D_m}(f_0)$ is generated by $w_i\partial_{w_i}f_0$ for $w_i \in D_m$ and by $\partial_{w_i}f_0$ for $w_i \notin D_m$. So $w_1w_2\partial_{w_i}f_0 \in J_{D_m}(f_0)$ for $i = 1, 2$. Hence $g = w_1w_2\Delta\,\partial_uf_0$ and $g' = w_1w_2\Delta\,\partial_vf_0$ lie in $J_{D_m}(f_0) = w^\alpha Q_m$. Each element of $w^\alpha Q_m$ has a value at least $\nu(w^\alpha)$, because $\nu$ dominates $Q_m$. One of $g, g'$ has the value $\nu(w_1w_2) + \nu(\Delta) + \lambda_0 \le 5 + 4 + \lambda_0$. $\square$

The bound uses two properties of the surface of Section 11.18: the regular parameters of the rings $Q_m$ have bounded values, and the least values $\nu(\mathfrak{m}_{Q_i})$ have a finite sum. Exercise 4 asks for the second property in a general form.

### The main theorem

**Theorem 11.20.6 (MJ for the field $F$).** Let $(F, \nu)$ be a pair of Proposition 11.19.11. Then $\mathrm{MJ}_{\mathrm{top}}(F, \nu)$ holds. More exactly, let $A \subseteq \mathcal{O}_\nu$ be an affine model of $F/k$, and let $f \in A \setminus F^p$. Let $J$, $e$, $d$, $u$, $v$, $S$ and $T$ be as in Lemma 11.20.3 for a finite set $G$ of generators of $A$. Then there are $d' \ge d$, the surface chart $A_1 \supseteq A$ of Lemma 11.20.3, part 4, a normal crossings divisor $D_0$ of $S$, a good stage $m$ for $f$ and $\gamma$ that satisfy the assumptions of Theorem 11.19.7, part 2. So Theorem 11.19.7 gives an affine model $A''$ of $F/k$ with $A \subseteq A'' \subseteq \mathcal{O}_\nu$ whose local ring $R''$ at the center of $\nu$ is regular, and
$$J_{D_m}(f) = w^\mu R''.$$
In the case $\partial_zf \ne 0$ we can take $D_m = \{w\}$ with one element. In the case $\partial_zf = 0$ we can take $\gamma = \mu = \alpha$, where $J_{D_m}(f_0) = w^\alpha Q_m$, and each good stage $m$ works.

This statement is not in Lean. The statement $\mathrm{MJ}(F, \nu)$ is the Prop `Singularity.MonomialJacobian`, and the log Jacobian ideal is `Singularity.derivationIdeal`.

Status: result of this project, not in a journal. No outside referee has read this proof. It rests on Theorem 11.19.7, Corollary 11.19.9 and Lemma 11.19.6, which are results of this project, and through Lemma 11.19.6 on Theorem 11.11.9, which is a result of this project.

*Proof.* For each $d' \ge d$ let $A_1$, with $u, v$ and $t = t_{d'}$, be the surface chart of Lemma 11.20.3, part 4. Then $A \subseteq A_1$, the local ring $R = T$ contains $f$, and $f$ is adapted: $f - f_0 - f_1t \in t^2T$ with $f_0, f_1 \in S$. These coefficients depend on $d'$. The ring $T/tT$ is the localization of $k[u, v, t]/(t) = k[u, v]$ at $(u, v)$, so the map $S \to T/tT$ is an isomorphism, and $S \cap tT = 0$. The derivations $\partial_u$ and $\partial_v$ of $T$ kill $t$ and act on $S$ as the derivations of $S$, and $\partial_t$ kills $S$. So
$$\partial_tf \equiv f_1, \qquad \partial_uf \equiv \partial_uf_0, \qquad \partial_vf \equiv \partial_vf_0 \pmod{tT}. \qquad (1)$$
For instance $\partial_t(t^2h) = t(2h + t\partial_th) \in tT$, and $\partial_u(f - f_0) \in \partial_u(tT) \subseteq tT$. Each element of $tT$ has a value at least $\nu(t) = \eta$.

*Case $\partial_zf \ne 0$.* By Lemma 11.20.4, $\partial_tf = u^e\partial_zf$. This is a nonzero element of $T$, and it does not depend on $d'$. Let $\lambda_1 = \nu(u^e\partial_zf) < \infty$. By Lemma 11.20.3, part 1, there is $d' \ge d$ with $\nu(t_{d'}) > \lambda_1$. Then (1) gives $\nu(f_1 - u^e\partial_zf) \ge \eta > \lambda_1$, so $f_1 \ne 0$ and $\nu(f_1) = \lambda_1 < \eta$. The value group of $K$ has the rational rank one. Corollary 11.19.9, for this chart and each normal crossings divisor $D_0$ of $S$, gives a good stage $m$ with $D_m = \{w\}$, the integer $\gamma = b$ and $J_{\{w\}}(f) = w^{\min(a, 2b)}R''$. These are the assumptions and the conclusion of Theorem 11.19.7, part 2, with $\mu = \min(a, 2b)$.

*Case $\partial_zf = 0$.* By Lemma 11.20.4, $\partial_tf = 0$, and $\partial_uf = D_uf$ and $\partial_vf = D_vf$ do not depend on $d'$. By Lemma 11.4.3, part 4, for the ring $T$, the ideal $J_\emptyset(f) = (\partial_uf, \partial_vf, \partial_tf)T$ is not $0$, because $f \notin F^p$. So
$$\lambda = \min\big(\nu(D_uf), \nu(D_vf)\big) < \infty,$$
and $\lambda$ depends only on $f$ and on $u, v$, that is on $J$. By Lemma 11.20.3, part 1, choose $d' \ge d$ with $\nu(t_{d'}) > \lambda + 9$. Fix the chart for this $d'$.

First, $f_1 = 0$. Indeed (1) gives $f_1 \in \partial_tf + tT = tT$, and $f_1 \in S$, so $f_1 \in S \cap tT = 0$.

Second, $\min(\nu(\partial_uf_0), \nu(\partial_vf_0)) = \lambda$. Indeed, by (1), $\nu(\partial_uf_0 - \partial_uf) \ge \eta > \lambda$, and the same holds for $v$. So $\nu(\partial_uf_0) \ge \min(\nu(\partial_uf), \eta) \ge \lambda$, with equality if $\nu(\partial_uf) = \lambda$, and the same holds for $v$. One of $\nu(\partial_uf)$ and $\nu(\partial_vf)$ is $\lambda$. In particular $J_\emptyset(f_0) \ne 0$ in $S$, so $f_0 \notin K^p$ by Lemma 11.4.3, part 4.

Now take any normal crossings divisor $D_0$ of $S$. Lemma 11.19.6, part 1, gives $m_0 \ge 1$ such that each $m \ge m_0$ is a good stage for $f$. Let $m$ be such a stage. Since $f_0 \notin K^p$, $J_{D_m}(f_0) = w^\alpha Q_m$ with $\alpha \in \mathbb{N}^r$. Lemma 11.20.5, with $\lambda_0 = \lambda$, gives
$$\nu(w^\alpha) \le \lambda + 9 < \nu(t_{d'}) = \eta.$$
Take $\gamma = \alpha$. Since $f_1 = 0$, the set $E$ of Theorem 11.19.7, part 2, is $\{\alpha\}$. Its least element is $\mu = \alpha$, and $\alpha \le 2\gamma$. So Theorem 11.19.7, part 2, gives $J_{D_m}(f) = w^\alpha R''$ on the model $A'' = A^{(m)}[t/w^\alpha]$.

*The data of $\mathrm{MJ}$.* In both cases Theorem 11.19.7, part 1, gives $A \subseteq A_1 \subseteq A'' \subseteq \mathcal{O}_\nu$ with a regular local ring $R''$, and part 2 gives $J_{D_m}(f) = w^\mu R''$. Definition 11.6.1 asks also that the local ring of $A$ at the center of $\nu$ is regular. If it is, Theorem 11.19.7, part 3, with $A \subseteq A_1$ and $f \in A \setminus F^p$, says that these are the data of $\mathrm{MJ}$ for $M = F$, $A$ and $f$. In the first case this is also the last sentence of Corollary 11.19.9. So $\mathrm{MJ}_{\mathrm{top}}(F, \nu)$ holds. If the local ring of $A$ is not regular, Definition 11.6.1 asks nothing for $A$, and the same model $A''$ and the same ideal are a harmless extra. $\square$

By Lemma 11.19.6, part 3, we can also take $|D_m| = 1$ in the case $\partial_zf = 0$. The number $9$ is not optimal. Only the fact matters that it does not depend on $d'$.

**Corollary 11.20.7 (consequences for the pairs).** Let $(F, \nu)$ be a pair of Proposition 11.19.11.

1. Each finite subset of $\mathcal{O}_\nu$ lies in an affine model of $F/k$ whose local ring at the center of $\nu$ is regular. So $\nu$ has local uniformization.
2. For each affine model $A \subseteq \mathcal{O}_\nu$ of $F/k$, the supremum $K(A)$ of Problem 11.19.15, part 2, is $\infty$.
3. Parts 1 and 3 of Problem 11.19.15 have a positive answer for $(F, \nu)$ and $M = F$: for each model $A$, and for each $f \in A \setminus F^p$, in particular for each $f \in k[x, y, z^p] \setminus F^p$.

This statement is not in Lean.

Status: part 1 follows at once from Lemma 11.20.3, which is a result of this project, and it needs no theorem on $\mathrm{MJ}$. Parts 2 and 3 are results of this project, not in a journal. No outside referee has read these proofs.

*Proof.* Part 1. Lemma 11.20.3, part 4, for the finite set and the model $A = k[G]$, gives $A_1 \supseteq G$ with the regular local ring $T$ at the center.

Part 2. Let $G$ generate $A$. The charts of Lemma 11.20.3, part 4, lie above $A$, each element of $A$ is adapted to them, and their surface contact $\nu(t_{d'})/\nu(\mathfrak{m}_S)$ tends to $\infty$ with $d'$, while $S$ does not depend on $d'$.

Part 3. The proof of Theorem 11.20.6 gives the data of Problem 11.19.15, part 1. If $f \in k[x, y, z^p]$, then $\partial_zf = 0$, and this is the second case of the proof. $\square$

Part 1 shows that the value of Theorem 11.20.6 does not lie in local uniformization. For these pairs local uniformization is elementary, and for all pairs of $\mathcal{C}(3, k)$ it is known [CP08], [CP09].

### Subfields of finite index

Now let $M$ be a field with $k \subseteq M \subseteq F$ and $[F : M] < \infty$. The statement of Definition 11.6.1 for $M$ is a statement on the pair $(M, \nu|_M)$ alone. So it holds, by Theorem 11.20.6, when there is a ring isomorphism from a pair of Proposition 11.19.11 onto $M$ that maps $k$ onto $k$ and multiplies the valuation by a positive factor. This gives a family of subfields.

**Corollary 11.20.8 (a family of subfields).** Let $(F, \nu)$ be the pair of Proposition 11.19.11 for $N$ and $\psi$, and let $q$ and $q'$ be powers of $p$. Let $M = k(x^q, y^q, z^{qq'})$. Then $F^{qq'} \subseteq M$, $[F : M] < \infty$, and the statement of Definition 11.6.1 holds for $M$, each $A$ and each $f$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* *The field $F' = k(x, y, z^{q'})$.* Put $z' = z^{q'}$. It maps to $y^{Nq'}\psi^{q'}$ in $\hat K$. The series $\psi^{q'} = \sum_i\psi_i^{q'}y^{iq'}$ lies in $k[[y]]$ and has the constant term $1$. It is transcendental over $K$: otherwise $\psi$, a root of $X^{q'} - \psi^{q'}$, would be algebraic over $K$. So $(F', \nu|_{F'})$ is the pair of Proposition 11.19.11 for $Nq'$ and $\psi^{q'}$, with $z'$ in place of $z$. Theorem 11.20.6 gives $\mathrm{MJ}_{\mathrm{top}}(F', \nu|_{F'})$.

*The transport.* The map $\varphi(a) = a^q$ is a ring isomorphism from $F'$ onto $M$, because $\varphi(x) = x^q$, $\varphi(y) = y^q$ and $\varphi(z') = z^{qq'}$. It maps $k$ onto $k$, because $k$ is perfect, and $\nu(\varphi(a)) = q\nu(a)$. So it maps $\mathcal{O}_\nu \cap F'$ onto $\mathcal{O}_\nu \cap M$, affine models of $F'/k$ in $\mathcal{O}_\nu$ onto affine models of $M/k$ in $\mathcal{O}_\nu$, centers onto centers, regular local rings onto regular local rings, normal crossings divisors onto normal crossings divisors, and $F'^p$ onto $M^p$. For a regular local ring $R$ of a model and a $k$-derivation $\delta$ of $R$, the map $\varphi\delta\varphi^{-1}$ is a derivation of $\varphi(R)$ that kills $\varphi(k) = k$. So $\varphi$ maps the dual basis $\partial_{x_i}$ of Lemma 11.4.1, part 2, for the parameters $x_i$ onto the dual basis for the parameters $\varphi(x_i)$, and $J_{\varphi(D)}(\varphi(f)) = \varphi(J_D(f))$. A monomial goes to a monomial. So the data of $\mathrm{MJ}_{\mathrm{top}}(F', \nu|_{F'})$ for $\varphi^{-1}(A)$ and $\varphi^{-1}(f)$ go to data of Definition 11.6.1 for $M$, $A$ and $f$.

*The index.* $F^{qq'} = k(x^{qq'}, y^{qq'}, z^{qq'}) \subseteq M$, and $[F : F^{qq'}] = (qq')^3$ is finite. $\square$

The family contains $M = F$ and $M = F^q$, and it contains the fields $k(x, y, z^{q'})$. It does not contain all fields between $F^q$ and $F$. The next proposition shows where the method stops.

**Proposition 11.20.9 (the obstruction for the field $k(x^p, y^p, z)$).** Let $(F, \nu)$ be a pair of Proposition 11.19.11, assume that $p$ is odd and $p \nmid N$, and let $M_1 = k(x^p, y^p, z)$.

1. $F^p \subseteq M_1 \subseteq F$ and $[F : M_1] = p^2$. So $M_1$ is one of the fields of $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$.
2. $M_1 = K^p(z)$ with $K^p = k(x^p, y^p)$, and $z$ is transcendental over $K^p$.
3. $\nu(z - c) \le 2N$ for each $c \in K^p$.
4. Let $t \in M_1$ with $K^p(t) = M_1$. Then $\sup\{\nu(t - c) : c \in K^p\} < \infty$.
5. Let $A_1$ with $u, v, y_1$ be a surface chart for $(M_1, \nu|_{M_1})$ with $k(u, v) \subseteq K^p$, and assume that $z$ lies in its local ring and is adapted to it. Then $\eta = \nu(y_1) \le 2N$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. The proof is elementary.

*Proof.* Part 1. We have $F^p = k(x^p, y^p, z^p) \subseteq M_1$, and $F = M_1(x, y)$ with $x^p, y^p \in M_1$. The extension $F/F^p$ has the degree $p^3$, with the $p$-basis $x, y, z$. The element $z$ is not in $F^p$, because $\partial_zz = 1 \ne 0$, and $z^p \in F^p$, so $[M_1 : F^p] = p$. Hence $[F : M_1] = p^3/p = p^2$.

Part 2. Clear, because $x^p, y^p, z$ are algebraically independent.

Part 3. Let $c \in K^p$ with $\nu(z - c) > \nu(z) = 2N$. Then $\nu(c) = 2N$. But $\nu(c) \in p\Gamma_K = p\mathbb{Z}[1/2]$. If $2N = pa/2^s$ with $a \in \mathbb{Z}$, then $2^{s+1}N = pa$, so $p \mid N$, because $p$ is odd. This contradicts $p \nmid N$.

Part 4. Write $t = P(z)/Q(z)$ with coprime $P, Q \in K^p[X]$. Then $z$ is a root of $P(X) - tQ(X) \in K^p(t)[X]$. This polynomial is primitive and of degree 1 in $t$ in the ring $K^p[X][t]$, so it is irreducible there, and by the lemma of Gauss it is irreducible over $K^p(t)$. Its degree is $\max(\deg P, \deg Q)$, and it equals $[K^p(z) : K^p(t)] = 1$. So $t = (az + b)/(cz + d)$ with $a, b, c, d \in K^p$ and $ad - bc \ne 0$, because $t \notin K^p$. Then $z = (dt - b)/(a - ct)$, and $a - ct \ne 0$. Assume that $c_i \in K^p$ have $\nu(t - c_i) \to \infty$. For large $i$ we have $\nu(c(t - c_i)) > \nu(a - ct)$, so $a - cc_i \ne 0$ and $\nu(a - cc_i) = \nu(a - ct)$. Put $z_i = (dc_i - b)/(a - cc_i) \in K^p$. A direct computation gives
$$z - z_i = \frac{(ad - bc)(t - c_i)}{(a - ct)(a - cc_i)},$$
so $\nu(z - z_i) = \nu(ad - bc) + \nu(t - c_i) - 2\nu(a - ct) \to \infty$. This contradicts part 3.

Part 5. Since $z$ is adapted, $z - z_0 \in (y_1)$ with $z_0 \in S = k[u, v]_{(u, v)} \subseteq K^p$. So $\eta = \nu(y_1) \le \nu(z - z_0) \le 2N$ by part 3. $\square$

In the proof of Theorem 11.20.6 the surface field is $K$, the transversal parameter has values $\nu(t_{d'}) \to \infty$, and the bound of Lemma 11.20.5 does not depend on $d'$. For $M_1$ the natural surface field is $K^p$, because $(K^p, \nu)$ is isomorphic to $(K, p\nu)$ by $a \mapsto a^p$, and Lemma 11.20.5 holds for it. But part 5 bounds $\eta$ by $2N$ on each such chart that contains $z$. So the refinement step of Lemma 11.20.3 has no analogue, and the proof of Theorem 11.20.6 does not apply to $M_1$. This is the exact point where the method stops. It is not a counterexample to $\mathrm{MJ}$: another surface field of $M_1$, or a bound for $\nu(w^\alpha)$ below $2N$, may still give the data. Section 11.21 finds another surface field of $M_1$ for each odd $p$, the field $k(x^p, s)$ with an element $s$ that is a uniformizer of the completion of $k(y)$, and it proves the statement of Definition 11.6.1 for $M_1$ (Corollary 11.21.11).

### Worked example

**Example 11.20.10 (an element of $k[x, y, z^p]$).** Let $(F, \nu)$ be a pair of Proposition 11.19.11, $A = k[x, y, z]$ and $f = xz^p$. Then $df = z^p\,dx \ne 0$, so $f \notin F^p$, and $\partial_zf = 0$. So Proposition 11.19.12 does not apply, and this is part 3 of Problem 11.19.15.

1. *The chart.* Take $G = \{x, y, z\}$. Each $g \in G$ is a polynomial, so $Q_g = 1$. Here we do not need the monomials of the proof of Lemma 11.20.3: we check its conclusions directly for $J = 0$, $e = 0$ and each $d \ge 0$. Then $u = u_0 = y$, $v = u_1 = x/y^2$, $S = S_1$, $t = z_d$, and $T = k[u_0, u_1, z_d]_{(u_0, u_1, z_d)}$. The model $A_1 = k[u_0, u_1, z_d]$ contains $A$, because $x = u_0^2u_1$, $y = u_0$ and $z = z_d + u_0^NP_d(u_0)$. Its local ring at the origin is $T$, and $\nu(t) = \nu(z_d) \ge 2(N + d + 1)$. So parts 1 to 4 of Lemma 11.20.3 hold for $J = 0$, $e = 0$ and this $d$.
2. *The coefficients.* $z^p = z_d^p + u_0^{Np}P_d(u_0)^p$, so $f = u_0^{Np+2}u_1P_d(u_0)^p + u_0^2u_1z_d^p$. Hence $f_0 = u_0^{Np+2}u_1P_d(u_0)^p$ and $f_1 = 0$, as the proof of Theorem 11.20.6 predicts.
3. *The bound.* $D_{u_0}f = 2u_0u_1z^p$ and $D_{u_1}f = u_0^2z^p$, so $\lambda = 2Np + 3$ for $p$ odd and $\lambda = 2Np + 4$ for $p = 2$.
4. *The stage.* Take $D_0 = \{u_0, u_1\}$. Definition 11.11.2 starts with $x_0 = u_1$ and $y_0 = u_0$, because $\nu(u_1) = 1 < 2 = \nu(u_0)$. In $S_1$ the ideal $J_{D_0}(f_0)$ is generated by $u_0\partial_{u_0}f_0 = (Np + 2)f_0$ and $u_1\partial_{u_1}f_0 = f_0$, because $P_d(u_0)^p$ is a $p$-th power. The element $P_d(u_0)$ is a unit, because $P_d(0) = \psi_0 = 1$. So $J_{D_0}(f_0) = u_0^{Np+2}u_1S_1$, and the stage $0$ is good with $w_1 = u_0$, $w_2 = u_1$ and $\alpha = (Np + 2, 1)$. Here $\nu(w^\alpha) = 2Np + 5 \le \lambda + 9$, as Lemma 11.20.5 says.
5. *The division.* Take $\gamma = \alpha$. We need $\nu(w^\alpha) = 2Np + 5 < \eta = \nu(z_d)$. Since $\nu(z_d) \ge 2(N + d + 1)$, each $d \ge N(p - 1) + 2$ works. Then $A'' = k[u_0, u_1, y']$ with $y' = z_d/(u_0^{Np+2}u_1)$, and Theorem 11.19.7 gives $J_{\{u_0, u_1\}}(f) = u_0^{Np+2}u_1R''$.
6. *The check by hand.* In $A''$ we have $z_d = u_0^{Np+2}u_1y'$, so
$$f = u_0^2u_1\big(u_0^NP_d(u_0) + u_0^{Np+2}u_1y'\big)^p = u_0^{Np+2}u_1\,\theta^p, \qquad \theta = P_d(u_0) + u_0^{N(p-1)+2}u_1y'.$$
The element $\theta$ is a unit of $R''$, because its constant term is $1$. The generators of $J_{\{u_0, u_1\}}(f)$ are $u_0\partial_{u_0}f = (Np + 2)f$, $u_1\partial_{u_1}f = f$ and $\partial_{y'}f = 0$. So $J_{\{u_0, u_1\}}(f) = fR'' = u_0^{Np+2}u_1R''$. This confirms item 5.

On the chart $T$ itself the same divisor gives $J_{\{u_0, u_1\}}(f) = fT = u_0^2u_1z^pT$, and this is not a monomial ideal (Exercise 2). So for this divisor the division by $w^\alpha$ is needed. The divisor $\{u_0, u_1, z\}$ gives the monomial $fT$ on $T$ at once, so the example does not show that $T$ fails $\mathrm{MJ}$. It shows how the proof of Theorem 11.20.6 works when the transversal parameter is not in the divisor.

This statement is not in Lean.

### The open questions

**Problem 11.20.11 (the fields between $F^q$ and $F$).** Let $(F, \nu)$ be a pair of Proposition 11.19.11.

1. Prove $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$: the statement of Definition 11.6.1 for each field $M$ with $F^q \subseteq M \subseteq F$ for some $q$. Start with the field $M_1 = k(x^p, y^p, z)$ of Proposition 11.20.9.
2. Prove $\mathrm{MJ}(F, \nu)$: the same for each field $M$ with $k \subseteq M \subseteq F$ and $[F : M] < \infty$. Such a field need not contain any $F^q$. For example, $F$ is separable of degree 2 over $k(x, y + z, yz)$, and a separable element $y$ of $F$ outside this field cannot have a power $y^q$ in it.

Status: open in this handbook. Theorem 11.20.6 proves the case $M = F$, and Corollary 11.20.8 proves the case of the fields $k(x^q, y^q, z^{qq'})$. Theorem 11.21.9 and Corollaries 11.21.10 and 11.21.11 prove the case of the fields $k(x^{q_1}, y^{q_2}, z)$ with $q_1$ odd and $\gcd(N, q_2) = 1$, of their Frobenius images, and of $M_1$ for each odd $p$, with a new surface field. Theorem 11.23.7 and Corollaries 11.23.8 and 11.23.9 prove, for each odd $p$, the case of the fields $F^p(xP + Q)$ with $P, Q \in k(y, z)$ and $P \ne 0$, for example $F^p(z + cx)$, and of all the monomial subfields of index $p$ and $p^2$, with a surface field that needs no generators in $x, y, z$. Proposition 11.20.9 shows that the proof of Theorem 11.20.6 does not apply to $M_1$ with the surface field $K^p$. The other fields, for example $M_1$ for $p = 2$ and $y^N\psi \notin k[[y^2]]$, and the fields with no known surface system, for example $F^p(x + x^pz)$ for $N \ge 2$, stay open (Problems 11.21.13, 11.23.12 and 11.24.6). Theorem 11.24.2 and Corollary 11.24.3 prove, for each odd $p$, the case of more fields $F^p(h)$, among them $F^p(x + x^py)$. No pair gets all the fields $M$ with $F^p \subseteq M \subseteq F$. By Lemma 11.20.2, part 1 is enough for local uniformization of $\nu$, but local uniformization of $\nu$ is already known by Corollary 11.20.7, part 1, and by [CP08], [CP09]. So a solution would be a further test of the method, and not a new case of local uniformization. This statement is not in Lean.

The obstruction in part 1 is concrete. A proof along the lines of Theorem 11.20.6 needs, for each finite subset of $\mathcal{O}_\nu \cap M$, a regular chart $S'[t]$ over a surface ring $S'$ of $M$ with three properties: the transversal parameter $t$ can be refined to values above any bound without a change of the local ring, the surface sequence of $S'$ has regular parameters of bounded values, and its least values $\nu(\mathfrak{m}_{Q_i})$ have a finite sum. For $M = F$ the surface field $K$ and the transversal $z$ have all three properties. For $M_1$ the surface field $K^p$ has the last two, and the transversal $z$ fails the first by Proposition 11.20.9, part 5. For the fields of Theorem 11.21.9 the surface field of Definition 11.21.1 and the transversal $\zeta$ have all three properties. Section 11.23 abstracts these three properties into the surface system of Definition 11.23.1 and builds one for each field $F^p(xP + Q)$ with $p$ odd.

### Exercises

1. Let $(F, \nu)$ be a pair of Proposition 11.19.11. Use Lemma 11.20.3 to show directly that $\nu$ has local uniformization, without Theorem 11.1.5. Explain why this does not contradict the claim that $\mathrm{MJ}$ is the harder statement.
2. In Example 11.20.10, show that $J_{\{u_0, u_1\}}(f) = fT$ on the chart $T = k[u_0, u_1, z_d]_{(u_0, u_1, z_d)}$, and that $fT \ne u_0^au_1^bT$ for all $a, b \in \mathbb{N}$.
3. In Lemma 11.20.4, take $J = 0$, $e = 0$ and $g = y^2z + xz^p$. Compute $\partial_ug$, $\partial_vg$ and $\partial_tg$ in two ways: from the formulas of the lemma, and by writing $g$ as a polynomial in $u_0, u_1, z_d$.
4. Let $(M_0, \nu_0) \in \mathcal{C}(2, k)$, let $(R_i)$ be a quadratic sequence along $\nu_0$, and let $a_i$ be the least value on the maximal ideal of $R_i$. Show that $a_{i+1} \le a_i$ for each $i$. For the surface of Section 11.18 show that $\sum_ia_i = 8$ for the sequence that starts at $S_0$. Let $\phi \in tk[[t]]$ be transcendental over $k(t)$, and let $\nu$ be the valuation of $k(u, v)$ with $\nu(g) = \operatorname{ord}_tg(t, \phi(t))$. Show that $a_i = 1$ for each $i$ in the sequence that starts at $k[u, v]_{(u, v)}$, so $\sum_ia_i = \infty$. Which step of the proof of Lemma 11.20.5 fails for such a surface?
5. Let $(F, \nu)$ be the pair of Proposition 11.19.11 for $N$ and $\psi$, and let $q$ be a power of $p$. Show that $\sigma(a) = a^q$ is a ring isomorphism from $F$ onto $F^q$ with $\nu(\sigma(a)) = q\nu(a)$, and that it maps $\mathcal{O}_\nu$ onto $\mathcal{O}_\nu \cap F^q$. Write the image of $z^q$ in $\hat K$ as a series in $y^q$. Deduce the case $q' = 1$ of Corollary 11.20.8, that is the field $M = F^q$, from Theorem 11.20.6.

### What this section does not prove

- It does not prove $\mathrm{MJ}(F, \nu)$ for any pair of $\mathcal{C}(3, k)$ with $s \ge 1$ and a value group that is not finitely generated. Theorem 11.20.6 proves $\mathrm{MJ}_{\mathrm{top}}(F, \nu)$ for the pairs of Proposition 11.19.11, and Corollary 11.20.8 adds the fields $k(x^q, y^q, z^{qq'})$. Section 11.21 adds the fields of Theorem 11.21.9 and Corollaries 11.21.10 and 11.21.11. The other subfields of finite index stay open (Problems 11.20.11 and 11.21.13).
- It does not prove $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$ for these pairs. So Lemma 11.20.2 and Proposition 11.6.2 give nothing new for them.
- It gives no new case of local uniformization or of Target T7. For the pairs of this section local uniformization is elementary (Corollary 11.20.7, part 1), and for $n = 3$ it is known [CP08], [CP09].
- It does not show that $\mathrm{MJ}$ fails for the field $M_1$ of Proposition 11.20.9. It shows only that the proof of Theorem 11.20.6 does not apply with the surface field $K^p$. For odd $p$, Corollary 11.21.11 proves the statement of Definition 11.6.1 for $M_1$ with another surface field.
- It treats no pair of $\mathcal{C}(3, k)$ other than the pairs of Proposition 11.19.11. Lemma 11.20.5 uses the explicit values of the surface of Section 11.18, and Lemma 11.20.3 uses the explicit series $y^N\psi$.
- It does not prove Theorem 11.19.7, Corollary 11.19.9, Lemma 11.19.6, Theorem 11.11.9, Lemma 11.18.3, Lemma 11.18.5 or Proposition 11.18.6. It uses them.

### Status

- Lemma 11.20.2 is proved here from Proposition 11.6.2 and Proposition 11.1.6. It has the standing of Proposition 11.6.2, which takes the theorem of Temkin [Tem13] as an input. Result of this project, not in a journal. No outside referee has read this proof.
- Lemmas 11.20.3 and 11.20.5, Theorem 11.20.6, Corollaries 11.20.7 and 11.20.8 and Proposition 11.20.9 are results of this project, proved here in full. Result of this project, not in a journal. No outside referee has read this proof. Lemma 11.20.4 is elementary.
- Theorem 11.20.6 rests on Theorem 11.19.7, Corollary 11.19.9 and Lemma 11.19.6, which are results of this project, and through Lemma 11.19.6 on Theorem 11.11.9, which is a result of this project, and on Lemma 11.11.5. Lemmas 11.20.3 and 11.20.5 rest on Lemmas 11.18.3 and 11.18.5 and on Proposition 11.18.6, which are results of this project.
- Example 11.20.10 is an elementary computation, checked twice by hand: through Theorem 11.19.7 and by the direct computation in the coordinates $u_0, u_1, y'$. This check is part of this project. It is not an outside referee.
- Problem 11.20.11 is open in this handbook. Corollary 11.21.11 solves part 1 for the field $M_1$ for each odd $p$, and the rest of the problem stays open (Problem 11.21.13).
- Nothing in this section is in Lean. The statement $\mathrm{MJ}(F, \nu)$ is the Prop `Singularity.MonomialJacobian`, the log Jacobian ideal is `Singularity.derivationIdeal`, and the Lean form of Proposition 11.6.2 is `Singularity.hasLocalUniformization_of_monomialJacobian`.

### Notes and references

- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 14, regular local rings, through Lemma 11.4.1 and in Lemma 11.20.3.
- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956). Used: through the quadratic sequence of Lemma 11.11.1, in Lemma 11.20.5 and Theorem 11.20.6.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: through Proposition 11.19.11, the completion of $(K, \nu)$ and the series $\psi$.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013). Used: through Theorem 11.1.5 and Proposition 11.6.2, in Lemma 11.20.2.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Mentioned: local uniformization in dimension 3, in the introduction, Corollary 11.20.7 and Problem 11.20.11.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Mentioned: as for [CP08].
- The idea to dominate a general model by a chart deeper in the quadratic sequence of a surface, and to refine the transversal parameter by a better approximation of an analytic arc, is common in the theory of local uniformization. We do not cite a source for the form used here, and we do not claim that the idea is new.
