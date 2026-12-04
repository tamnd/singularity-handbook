---
title: The monomial Jacobian statement for pairs of dimension four
nodes: []
sources: [Mat, Abh56, Kuh-book, CP08, CP09, Tem13]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The monomial Jacobian statement for pairs of dimension four

Sections 11.19 to 11.21 prove the conclusion of $\mathrm{MJ}$ for a family of pairs of $\mathcal{C}(3, k)$: for the field $M = F$, every model and every element (Theorem 11.20.6), and for a family of subfields (Theorem 11.21.9 and Corollary 11.21.11). This section moves the method to dimension 4. The family is $F = k(x, y, z, w)$ over the surface $K = k(x, y)$ of Section 11.18, with $z \mapsto y^N\psi$ and $w \mapsto y^{N'}\chi$ in the completion of $K$, where $\psi$ and $\chi$ are series in $y$ that are algebraically independent over $K$ (Definition 11.22.1). These pairs lie in $\mathcal{C}(4, k)$ with the value group $\mathbb{Z}[1/2]$ and the transcendence defect $s = 3$. So they lie in the cell 5, they are pairs of kernel K3, and neither Theorem 11.13.8 nor Theorem 11.14.12 applies to them (Proposition 11.22.2). We prove $\mathrm{MJ}_{\mathrm{top}}(F, \nu)$ (Theorem 11.22.5) and the statement of Definition 11.6.1 for its Frobenius images (Corollary 11.22.6). We also prove it for each subfield with an *admissible system* (Definition 11.22.7, Theorem 11.22.11). These subfields include the fields $k(x^{q_1}, y^{q_2}, z^{q_3}, w^{q_4})$ with $q_1$ odd and $\gcd(q_2, Nq_3, N'q_4) = 1$, and for odd $p$ the infinitely many fields $F^p(az + bw)$ (Corollary 11.22.12).

The idea is simple. The surface does not change: it is the surface of Section 11.18, or the surface field $L = k(x^{q_1}, s)$ of Section 11.21. Only the number of transversal parameters changes from one to two. The surface charts of Definition 11.19.1 allow $n - 2$ transversal parameters, and Theorem 11.19.7 and Corollary 11.19.9 hold for each $n$. Both transversal parameters are series in one uniformizer of the curve $k((y))$, so both can be refined at once with one integer $d'$ (Lemma 11.22.3). When both transversal derivatives of $f$ vanish, the bound of Lemma 11.20.5 or of Lemma 11.21.6 is a bound on the surface alone, and it does not see the dimension. For the subfields the only new point is a small lattice computation. Three generators $Y_1, Y_2, Y_3$ lie on the curve. A vector $\mathbf{a} \in \mathbb{Z}^3$ with $\mathbf{a} \cdot \mathbf{m} = 1$ for their orders $\mathbf{m}$ gives the surface parameter $s$, and a basis of the kernel of $\mathbf{c} \mapsto \mathbf{c} \cdot \mathbf{m}$ gives the two transversal parameters (Lemma 11.22.8).

The method stops at the fields that mix the surface generator $x$ with the curve. The fields $F^p(z + cx)$, $F^p(z + xw)$, $F^p(xz)$ and $F^p(x)$ have no admissible system, and for $p = 2$ no field without $x$ has one (Proposition 11.22.14). For these fields the method needs a new idea: a surface field that contains a generator such as $z + cx$, with an explicit quadratic sequence and a uniform bound like Lemma 11.21.6. The field $F^p(z + xw)$ is of a kind that has no analogue in dimension 3, because its generator is a product of the surface generator $x$ and a transversal generator. These questions are Problem 11.22.15.

We are honest about the value of the result. Local uniformization for the pairs of this section is elementary: it follows at once from Lemma 11.22.3 (Corollary 11.22.6, part 1). For $n = 3$ local uniformization is known in general [CP08], [CP09], and for $n = 4$ it is open in general (Problem 11.9.6), but the pairs here are too special to matter for that problem. So the section gives no new case of local uniformization, of kernel K3 or of Target T7. It does not prove $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$ or $\mathrm{MJ}(F, \nu)$. Its value is the method: in this handbook it is the first family of pairs of the cell 5 whose value group is not finitely generated for which the conclusion of $\mathrm{MJ}$ is proved for the field $M = F$, every model and every element, and for an infinite family of proper subfields that contain $F^p$.

### The setting

In this section $k$ is an algebraically closed field of characteristic $p > 0$. We use the class $\mathcal{C}(n, k)$ of Definition 11.1.1, the cells of Definition 11.1.4, the statement of Definition 11.6.1, the statements $\mathrm{MJ}_{\mathrm{top}}$ and $\mathrm{MJ}_{\mathrm{ins}}$ of Definition 11.20.1, part 2, the log Jacobian ideal $J_D(f)$ of Definition 11.4.2 with Lemmas 11.4.1 and 11.4.3, the quadratic sequence of Lemma 11.11.1, the sequence with divisors of Definition 11.11.2, and the surface charts, adapted elements and good stages of Section 11.19. We use the field $K = k(x, y)$ with the valuation $\nu$ of Proposition 11.18.6, the elements $u_j$ and the rings $S_j$ of Section 11.18, a completion $(\hat K, \hat\nu)$ of $(K, \nu)$, and the field $k((y)) \subseteq \hat K$ of Proposition 11.19.11, part 1, on which $\hat\nu = 2\operatorname{ord}_y$. As in Sections 11.20 and 11.21, the rings of the sequence of Definition 11.11.2 for a surface chart are called $Q_m$. Section 11.19 writes $w_1, w_2$ for the parameters of $Q_m$, $w = w_1$ when $D_m$ has one element, and $w^\alpha$ for a monomial in the elements of $D_m$. In this section $w$ is a generator of the field, so we write $\omega_1, \omega_2$, $\omega$ and $\omega^\alpha$ for them. The letters $q, q_1, q_2, q_3, q_4, q', q''$ always denote powers of $p$, and $q = 1$ is allowed. For $\mathbf{c} = (c_1, c_2, c_3) \in \mathbb{Z}^3$ and nonzero elements $Y_1, Y_2, Y_3$ of a field we write $Y^{\mathbf{c}} = Y_1^{c_1}Y_2^{c_2}Y_3^{c_3}$.

**Definition 11.22.1 (the pairs of this section).** Let $N, N' \ge 1$ be integers, and let $\psi = \sum_i\psi_iy^i$ and $\chi = \sum_i\chi_iy^i$ be series in $k[[y]]$ with $\psi(0) = \chi(0) = 1$ that are algebraically independent over $K$. Let $F = k(x, y, z, w)$ with two variables $z, w$ over $K$, and consider the homomorphism $F \to \hat K$ over $K$ with $z \mapsto y^N\psi$ and $w \mapsto y^{N'}\chi$. Let $\nu$ also denote the restriction of $\hat\nu$ to $F$. The pair $(F, \nu)$ is the *pair of Definition 11.22.1 for $N, \psi, N', \chi$*. For $d \ge 0$ put
$$\psi_{\le d} = \sum_{i \le d}\psi_iy^i, \qquad \chi_{\le d} = \sum_{i \le d}\chi_iy^i, \qquad z_d = z - y^N\psi_{\le d}(y), \qquad w_d = w - y^{N'}\chi_{\le d}(y).$$
Let $\partial_x, \partial_y, \partial_z, \partial_w$ be the derivations of $F$ over $k$ dual to the basis $dx, dy, dz, dw$ of $\Omega_{F/k}$.

This statement is not in Lean.

Proposition 11.22.2 shows that such series exist and that the homomorphism is defined and injective. The derivation $\partial_z$ is the derivation of $F$ over $k(x, y, w)$ with $\partial_zz = 1$, and $\partial_w$ is the derivation of $F$ over $k(x, y, z)$ with $\partial_ww = 1$.

**Proposition 11.22.2 (the pairs lie in the cell 5).** Let $N, N' \ge 1$.

1. There are series $\psi, \chi \in k[[y]]$ with $\psi(0) = \chi(0) = 1$ that are algebraically independent over $K$.
2. For such series the homomorphism $F \to \hat K$ of Definition 11.22.1 is defined and injective. We have $\nu(z) = 2N$, $\nu(w) = 2N'$, $\Gamma_F = \mathbb{Z}[1/2]$ and $F\nu = k$. So $(F, \nu) \in \mathcal{C}(4, k)$, $\operatorname{rr}\Gamma_F = 1$, the transcendence defect is $s = 3$, and $\Gamma_F$ is not finitely generated.
3. $(F, \nu)$ lies in the cell 5 of Definition 11.1.4. It is a pair of Lemma 11.17.2 with $n = 4$. So it has no arc chart, and it is not in the complete case of Theorem 2.7.7. Local uniformization for it is an instance of kernel K3 (Problem 11.9.6). Proposition 11.9.2, Theorem 11.13.8 and Theorem 11.14.12 do not apply to it.
4. $\nu(z_d) \ge 2(N + d + 1)$ and $\nu(w_d) \ge 2(N' + d + 1)$ for each $d \ge 0$.
5. The image of $k(y, z, w)$ in $\hat K$ lies in $k((y))$, and $\nu = 2\operatorname{ord}_y$ on it.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It quotes facts on completions from [Kuh-book]. We do not claim that the pair is new.

*Proof.* Part 1. The field $k((y))$ has an infinite transcendence degree over $k(y)$ [Kuh-book], as in the proof of Proposition 11.19.11, part 2. Choose $\psi'_1, \psi'_2, \psi'_3 \in k((y))$ that are algebraically independent over $k(y)$. The field $K = k(y)(x)$ has the transcendence degree 1 over $k(y)$. The field $K(\psi'_1, \psi'_2, \psi'_3)$ has the transcendence degree at least 3 over $k(y)$, so it has the transcendence degree at least 2 over $K$. A transcendence basis over $K$ can be chosen among the generators. So two of the three elements, say $\psi'_1$ and $\psi'_2$, are algebraically independent over $K$. Write $\psi'_i = y^{-c_i}\psi''_i$ with $c_i \in \mathbb{Z}$ and $\psi''_i \in k[[y]]$, and put $\psi = 1 + y\psi''_1$ and $\chi = 1 + y\psi''_2$. Then $K(\psi, \chi) = K(\psi'_1, \psi'_2)$, so $\psi$ and $\chi$ are algebraically independent over $K$, and $\psi(0) = \chi(0) = 1$.

Part 2. We have $K(y^N\psi, y^{N'}\chi) = K(\psi, \chi)$, so $y^N\psi$ and $y^{N'}\chi$ are algebraically independent over $K$. So the homomorphism $K[z, w] \to \hat K$ with $z \mapsto y^N\psi$ and $w \mapsto y^{N'}\chi$ is injective, and it extends to $F = K(z, w)$. The element $\psi - 1$ lies in $yk[[y]]$, so $\hat\nu(\psi - 1) \ge 2 > 0$, $\hat\nu(\psi) = 0$ and $\nu(z) = 2N$. In the same way $\nu(w) = 2N'$. The value group of $F$ lies between $\Gamma_K = \mathbb{Z}[1/2]$ and $\Gamma_{\hat K} = \mathbb{Z}[1/2]$, and the residue field lies between $k$ and $\hat K\hat\nu = k$ (Proposition 11.19.11, part 1). So $\Gamma_F = \mathbb{Z}[1/2]$, $\nu$ has rank one, and $F\nu = k$. The field $F$ has the transcendence degree 4. So $(F, \nu) \in \mathcal{C}(4, k)$ with $\operatorname{rr}\Gamma_F = 1$ and $s = 4 - 1 = 3$. The group $\mathbb{Z}[1/2]$ is not finitely generated (Proposition 11.18.6, part 3).

Part 3. We have $n = 4$ and $s = 3 \ge 2$, so the pair lies in the cell 5. By part 2 it satisfies the assumptions of Lemma 11.17.2, and parts 3 and 5 of that lemma give the two claims. The pair has $r = 1 \le 2$, and it is not in the complete case, so its local uniformization is an instance of kernel K3. Proposition 11.9.2 and Theorem 11.14.12 need $\Gamma_F \cong \mathbb{Z}$, and $\mathbb{Z}[1/2]$ is not cyclic. Theorem 11.13.8 needs $s = 0$.

Part 4. In $\hat K$ we have $z_d = y^N(\psi - \psi_{\le d})$ with $\psi - \psi_{\le d} \in y^{d+1}k[[y]]$. So $\nu(z_d) \ge 2(N + d + 1)$, because $\hat\nu = 2\operatorname{ord}_y$ on $k((y))$. The same argument works for $w_d$.

Part 5. The images $y$, $y^N\psi$ and $y^{N'}\chi$ lie in the field $k((y))$. $\square$

The restriction of $\nu$ to $k(x, y, z)$ is the pair of Proposition 11.19.11 for $N$ and $\psi$, because $\psi$ is transcendental over $K$. In the same way $k(x, y, w)$ is the pair of Proposition 11.19.11 for $N'$ and $\chi$. So $F$ is a pair of Section 11.19 with one more transversal generator. The algebraic independence of $\psi$ and $\chi$ over $K$ is needed: if $\chi$ were algebraic over $K(\psi)$, the homomorphism of Definition 11.22.1 would not be injective.

### Charts above each model

The chart lemma is Lemma 11.20.3 with two transversal parameters. Both are refined with the same integer $d'$.

**Lemma 11.22.3 (surface charts with two transversal parameters).** Let $(F, \nu)$ be the pair of Definition 11.22.1 for $N, \psi, N', \chi$, let $N_0 = \min(N, N')$, and let $G \subseteq \mathcal{O}_\nu$ be a finite set. There are integers $J \ge 0$, $e \ge 0$ and $d \ge 0$ with the following properties. Put $u = u_J$, $v = u_{J+1}$, $S = k[u, v]_{(u, v)}$, and for $d' \ge d$ put $t_{1,d'} = z_{d'}/u^e$ and $t_{2,d'} = w_{d'}/u^e$.

1. $S = S_{J+1}$. For each $d' \ge d$ we have $\nu(t_{1,d'}) \ge 2(N + d' + 1) - e\nu(u) > 0$ and $\nu(t_{2,d'}) \ge 2(N' + d' + 1) - e\nu(u) > 0$. So $\min(\nu(t_{1,d'}), \nu(t_{2,d'})) \ge 2(N_0 + d' + 1) - e\nu(u)$, and this tends to $\infty$ as $d' \to \infty$.
2. For each $d' \ge d$ the elements $u, v, t_{1,d'}, t_{2,d'}$ are algebraically independent over $k$, and the ring $T = k[u, v, t_{1,d'}, t_{2,d'}]_{(u, v, t_{1,d'}, t_{2,d'})}$ does not depend on $d'$. It is a regular local ring of dimension 4 with residue field $k$, fraction field $F$ and the regular system of parameters $u, v, t_{1,d'}, t_{2,d'}$, and $\nu$ dominates it.
3. $G \subseteq T$.
4. Let $A \subseteq \mathcal{O}_\nu$ be an affine model of $F/k$ that is generated by $G$, and let $d' \ge d$. There is an affine model $A_1$ of $F/k$ with $A \subseteq A_1 \subseteq T$ whose local ring at the center of $\nu$ is $T$. With $u, v$ and $y_1 = t_{1,d'}$, $y_2 = t_{2,d'}$ it is a surface chart in the sense of Definition 11.19.1. Its surface field is $K$, its surface ring is $S$, each element of $T$ is adapted to it, and $\eta = \min(\nu(t_{1,d'}), \nu(t_{2,d'}))$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* The proof follows the proof of Lemma 11.20.3. Write each $g \in G$ as $g = P_g/Q_g$ with $P_g, Q_g \in k[x, y, z, w]$ and $Q_g \ne 0$. Since $g \in \mathcal{O}_\nu$, $\nu(P_g) \ge \nu(Q_g)$. Choose $d$ with $2(N_0 + d + 1) > \nu(Q_g)$ for each $g \in G$.

*The constant terms.* Since $z = z_d + y^N\psi_{\le d}(y)$ and $w = w_d + y^{N'}\chi_{\le d}(y)$, we have $k[x, y, z, w] = k[x, y, z_d, w_d]$. Write $P_g = P_{g,0} + z_dP'_g + w_dP''_g$ and $Q_g = Q_{g,0} + z_dQ'_g + w_dQ''_g$ with $P_{g,0}, Q_{g,0} \in k[x, y]$ and $P'_g, P''_g, Q'_g, Q''_g \in k[x, y, z, w]$. All these elements have values at least $0$. By Proposition 11.22.2, part 4, $\nu(z_d)$ and $\nu(w_d)$ are at least $2(N_0 + d + 1) > \nu(Q_g)$. So $\nu(Q_g - Q_{g,0}) > \nu(Q_g)$, hence $\nu(Q_{g,0}) = \nu(Q_g)$ and $Q_{g,0} \ne 0$. In the same way $P_{g,0} = 0$ or $\nu(P_{g,0}) \ge \nu(Q_g)$.

*Monomials on the surface.* The nonzero elements $P_{g,0}$ and $Q_{g,0}$ lie in $k[x, y] \subseteq S_0$. Exactly as in the proof of Lemma 11.20.3, Lemma 11.18.5, parts 3 and 4, gives one $J$ for all of them, with $Q_{g,0} = u^{c_g}\varepsilon_g$ and $P_{g,0} = u^{c'_g}\varepsilon'_g$ (or $P_{g,0} = 0$), where $\varepsilon_g, \varepsilon'_g$ are units of $S_{J+1}$ and $c_g, c'_g \in \mathbb{N}$. Comparing values, $c_g\nu(u) = \nu(Q_g)$ and $c'_g\nu(u) \ge \nu(Q_g)$, so $c'_g \ge c_g$. Let $e = \max_gc_g$. Then $e\nu(u) = \max_g\nu(Q_g) < 2(N_0 + d + 1)$.

Part 1. By Lemma 11.18.5, part 2, $S_{J+1} = S$. For $d' \ge d$, Proposition 11.22.2, part 4, gives $\nu(t_{1,d'}) \ge 2(N + d' + 1) - e\nu(u) \ge 2(N_0 + d + 1) - e\nu(u) > 0$, and the same for $t_{2,d'}$ with $N'$.

Part 2. By Lemma 11.18.5, part 1, $k(u, v) = K$. Put $Z = y^N\psi_{\le d'}(y)$ and $W = y^{N'}\chi_{\le d'}(y)$ in $K$. Then $z = Z + u^et_{1,d'}$ and $w = W + u^et_{2,d'}$, so $K(t_{1,d'}, t_{2,d'}) = K(z, w) = F$. This field has the transcendence degree 4, so $u, v, t_{1,d'}, t_{2,d'}$ are algebraically independent, and $T$ is the localization of a polynomial ring in four variables at the origin. It is regular of dimension 4 with residue field $k$, and $\nu$ dominates it by part 1. Now let $d' \ge d$. We have
$$t_{1,d} - t_{1,d'} = \frac{y^{N + d + 1}h_1(y)}{u^e}, \qquad h_1(y) = \sum_{d < i \le d'}\psi_iy^{i - d - 1} \in k[y].$$
By Lemma 11.18.5, part 4, $y = u_0 = u^{2^J}\eta_0$ with $\eta_0 \in S^\times$. So $t_{1,d} - t_{1,d'} = u^{2^J(N + d + 1) - e}\eta_0^{N + d + 1}h_1(y)$. Here $2^J\nu(u) = \nu(y) = 2$, so the exponent is $(2(N + d + 1) - e\nu(u))/\nu(u) > 0$. So $t_{1,d} - t_{1,d'} \in uS$. In the same way $t_{2,d} - t_{2,d'} \in uS$, with $N'$ and the coefficients $\chi_i$. Hence $S[t_{1,d}, t_{2,d}] = S[t_{1,d'}, t_{2,d'}]$, and the ideals $(\mathfrak{m}_S, t_{1,d}, t_{2,d})$ and $(\mathfrak{m}_S, t_{1,d'}, t_{2,d'})$ of this ring are equal. So $T$ does not depend on $d'$.

Part 3. Put $t_1 = t_{1,d}$ and $t_2 = t_{2,d}$. Then $z = u^et_1 + y^N\psi_{\le d}(y)$ and $w = u^et_2 + y^{N'}\chi_{\le d}(y)$ lie in $S[t_1, t_2]$, and $x, y \in S_0 \subseteq S$. So $P'_g, P''_g, Q'_g, Q''_g \in S[t_1, t_2]$, and
$$g = \frac{u^{c'_g}\varepsilon'_g + u^e(t_1P'_g + t_2P''_g)}{u^{c_g}\varepsilon_g + u^e(t_1Q'_g + t_2Q''_g)} = \frac{u^{c'_g - c_g}\varepsilon'_g + u^{e - c_g}(t_1P'_g + t_2P''_g)}{\varepsilon_g + u^{e - c_g}(t_1Q'_g + t_2Q''_g)},$$
with $\varepsilon'_g = 0$ if $P_{g,0} = 0$. The denominator lies in $\varepsilon_g + (t_1, t_2)S[t_1, t_2]$, so it is a unit of $T$, and $g \in T$.

Part 4. This is word for word the proof of Lemma 11.20.3, part 4, with the four parameters $u, v, t_{1,d'}, t_{2,d'}$. Each element of $T$ is adapted, because $T$ is the localization of $k[u, v, t_{1,d'}, t_{2,d'}]$ at the origin (Exercise 1 of Section 11.19). $\square$

**Lemma 11.22.4 (the derivations on a chart).** In Lemma 11.22.3, part 4, let $\partial_u$, $\partial_v$, $\partial_{t_1}$ and $\partial_{t_2}$ be the derivations of $T$ for the regular system of parameters $u, v, t_1 = t_{1,d'}, t_2 = t_{2,d'}$, extended to $F$. Let $D_u, D_v, D_z, D_w$ be the derivations of $F = k(u, v, z, w)$ dual to the basis $du, dv, dz, dw$ of $\Omega_{F/k}$. Put $Z = y^N\psi_{\le d'}(y)$ and $W = y^{N'}\chi_{\le d'}(y)$ in $K$. Then $D_z = \partial_z$ and $D_w = \partial_w$, and for each $g \in F$,
$$\partial_ug = D_ug + \big(D_uZ + eu^{e-1}t_1\big)\partial_zg + \big(D_uW + eu^{e-1}t_2\big)\partial_wg, \qquad \partial_vg = D_vg + (D_vZ)\,\partial_zg + (D_vW)\,\partial_wg,$$
$$\partial_{t_1}g = u^e\partial_zg, \qquad \partial_{t_2}g = u^e\partial_wg.$$
In particular, if $\partial_zg = \partial_wg = 0$, then $\partial_ug = D_ug$, $\partial_vg = D_vg$ and $\partial_{t_1}g = \partial_{t_2}g = 0$, and these do not depend on $d'$.

This statement is not in Lean.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new.

*Proof.* The field $F = K(z, w) = k(u, v, z, w)$ is purely transcendental over $k$, so $du, dv, dz, dw$ is a basis of $\Omega_{F/k}$. So is $du, dv, dt_1, dt_2$, because $\Omega_{T/k}$ has this basis (Lemma 11.4.1, part 1) and $\Omega_{F/k}$ is its localization. From $z = Z + u^et_1$, $w = W + u^et_2$ and $Z, W \in K = k(u, v)$ we get
$$dz = (D_uZ + eu^{e-1}t_1)\,du + (D_vZ)\,dv + u^e\,dt_1, \qquad dw = (D_uW + eu^{e-1}t_2)\,du + (D_vW)\,dv + u^e\,dt_2.$$
Put this into $dg = D_ug\,du + D_vg\,dv + D_zg\,dz + D_wg\,dw$, and read off the coefficients of $du$, $dv$, $dt_1$ and $dt_2$. The derivation $D_z$ kills $u$, $v$ and $w$, so it kills $K = k(u, v)$ and $w$, and $D_zz = 1$. The derivation $\partial_z$ has the same values on $x, y, z, w$, so $D_z = \partial_z$. In the same way $D_w = \partial_w$. $\square$

### The main theorem

**Theorem 11.22.5 (MJ for the field $F$ in dimension four).** Let $(F, \nu)$ be a pair of Definition 11.22.1. Then $\mathrm{MJ}_{\mathrm{top}}(F, \nu)$ holds. More exactly, let $A \subseteq \mathcal{O}_\nu$ be an affine model of $F/k$, and let $f \in A \setminus F^p$. Let $J$, $e$, $d$, $u$, $v$, $S$ and $T$ be as in Lemma 11.22.3 for a finite set $G$ of generators of $A$. Then there are $d' \ge d$, the surface chart $A_1 \supseteq A$ of Lemma 11.22.3, part 4, a normal crossings divisor $D_0$ of $S$, a good stage $m$ for $f$ and $\gamma$ that satisfy the assumptions of Theorem 11.19.7, part 2. So Theorem 11.19.7 gives an affine model $A''$ of $F/k$ with $A \subseteq A'' \subseteq \mathcal{O}_\nu$ whose local ring $R''$ at the center of $\nu$ is regular, and
$$J_{D_m}(f) = \omega^\mu R''.$$
In the case $(\partial_zf, \partial_wf) \ne (0, 0)$ we can take $D_m = \{\omega\}$ with one element. In the case $\partial_zf = \partial_wf = 0$ we can take $\gamma = \mu = \alpha$, where $J_{D_m}(f_0) = \omega^\alpha Q_m$, and each good stage $m$ works.

This statement is not in Lean. The statement $\mathrm{MJ}(F, \nu)$ is the Prop `Singularity.MonomialJacobian`, and the log Jacobian ideal is `Singularity.derivationIdeal`.

Status: result of this project, not in a journal. No outside referee has read this proof. It rests on Theorem 11.19.7, Corollary 11.19.9, Lemma 11.19.6 and Lemma 11.20.5, which are results of this project, and through Lemma 11.19.6 on Theorem 11.11.9, which is a result of this project.

*Proof.* For each $d' \ge d$ let $A_1$, with $u, v$ and $t_1 = t_{1,d'}$, $t_2 = t_{2,d'}$, be the surface chart of Lemma 11.22.3, part 4, and write $(t) = (t_1, t_2)T$. Then $A \subseteq A_1$, and $f \in T$ is adapted: $f - f_0 - f_1t_1 - f_2t_2 \in (t)^2$ with $f_0, f_1, f_2 \in S$. These coefficients depend on $d'$. The ring $T/(t)$ is the localization of $k[u, v]$ at $(u, v)$, so the map $S \to T/(t)$ is an isomorphism, and $S \cap (t) = 0$. The derivations $\partial_u$ and $\partial_v$ kill $t_1$ and $t_2$ and act on $S$ as the derivations of $S$. The derivations $\partial_{t_l}$ kill $S$, and $\partial_{t_l}t_{l'}$ is $1$ for $l = l'$ and $0$ otherwise. So
$$\partial_{t_1}f \equiv f_1, \qquad \partial_{t_2}f \equiv f_2, \qquad \partial_uf \equiv \partial_uf_0, \qquad \partial_vf \equiv \partial_vf_0 \pmod{(t)}. \qquad (1)$$
For instance $\partial_{t_1}(t_1t_2h) = t_2h + t_1t_2\partial_{t_1}h \in (t)$. Each element of $(t)$ has a value at least $\eta = \min(\nu(t_1), \nu(t_2))$.

*Case $(\partial_zf, \partial_wf) \ne (0, 0)$.* By Lemma 11.22.4, $\partial_{t_1}f = u^e\partial_zf$ and $\partial_{t_2}f = u^e\partial_wf$. These elements of $T$ do not depend on $d'$, and one of them is not $0$. Let
$$\lambda_1 = \min\big(\nu(u^e\partial_zf), \nu(u^e\partial_wf)\big) < \infty.$$
By Lemma 11.22.3, part 1, there is $d' \ge d$ with $\eta > \lambda_1$. Fix the chart for this $d'$. If $\partial_{t_l}f = 0$, then (1) gives $f_l \in S \cap (t) = 0$. If $\partial_{t_l}f \ne 0$, then (1) gives $\nu(f_l - \partial_{t_l}f) \ge \eta > \lambda_1$, so $\nu(f_l) \ge \lambda_1$, with equality when $\nu(\partial_{t_l}f) = \lambda_1$. So some $f_l$ is not $0$, and
$$\nu_1 = \min\{\nu(f_l) : f_l \ne 0\} = \lambda_1 < \eta.$$
The value group of the surface field $K$ has the rational rank one. Corollary 11.19.9, with $n = 4$, for this chart and each normal crossings divisor $D_0$ of $S$, gives a good stage $m$ with $D_m = \{\omega\}$, the integer $\gamma = b$ and $J_{\{\omega\}}(f) = \omega^{\min(a, 2b)}R''$. These are the assumptions and the conclusion of Theorem 11.19.7, part 2, with $\mu = \min(a, 2b)$.

*Case $\partial_zf = \partial_wf = 0$.* By Lemma 11.22.4, $\partial_{t_1}f = \partial_{t_2}f = 0$, and $\partial_uf = D_uf$ and $\partial_vf = D_vf$ do not depend on $d'$. By Lemma 11.4.3, part 4, for the ring $T$, the ideal $J_\emptyset(f) = (\partial_uf, \partial_vf, \partial_{t_1}f, \partial_{t_2}f)T$ is not $0$, because $f \notin F^p$. So
$$\lambda = \min\big(\nu(D_uf), \nu(D_vf)\big) < \infty,$$
and $\lambda$ depends only on $f$ and on $J$. By Lemma 11.22.3, part 1, choose $d' \ge d$ with $\eta > \lambda + 9$, and fix the chart for this $d'$. First, (1) gives $f_1, f_2 \in S \cap (t) = 0$. Second, as in the proof of Theorem 11.20.6, (1) gives $\min(\nu(\partial_uf_0), \nu(\partial_vf_0)) = \lambda$. In particular $f_0 \notin K^p$ by Lemma 11.4.3, part 4. Take any normal crossings divisor $D_0$ of $S$. Lemma 11.19.6, part 1, gives $m_0 \ge 1$ such that each $m \ge m_0$ is a good stage for $f$. Let $m$ be such a stage. Then $J_{D_m}(f_0) = \omega^\alpha Q_m$ with $\alpha \in \mathbb{N}^r$, and Lemma 11.20.5 for $S = S_{J+1}$ and $\lambda_0 = \lambda$ gives
$$\nu(\omega^\alpha) \le \lambda + 9 < \eta.$$
Take $\gamma = \alpha$. Since $f_1 = f_2 = 0$, the set $E$ of Theorem 11.19.7, part 2, is $\{\alpha\}$. Its least element is $\mu = \alpha$, and $\alpha \le 2\gamma$. So Theorem 11.19.7, part 2, gives $J_{D_m}(f) = \omega^\alpha R''$ on the model $A'' = A^{(m)}[t_1/\omega^\alpha, t_2/\omega^\alpha]$.

*The data.* In both cases Theorem 11.19.7, part 1, gives $A \subseteq A_1 \subseteq A'' \subseteq \mathcal{O}_\nu$ with a regular local ring $R''$. If the local ring of $A$ at the center of $\nu$ is regular, Theorem 11.19.7, part 3, says that these are the data of Definition 11.6.1 for $M = F$, $A$ and $f$. If it is not regular, Definition 11.6.1 asks nothing for $A$. So $\mathrm{MJ}_{\mathrm{top}}(F, \nu)$ holds. $\square$

The proof is the proof of Theorem 11.20.6 with two transversal parameters. Theorem 11.19.7 and Corollary 11.19.9 are stated for each $n$, and Lemma 11.20.5 is a statement on the surface alone. So none of them depends on the number of transversal parameters. The only new point is that both parameters must have a large value on the same chart, and Lemma 11.22.3 refines both with one integer $d'$.

**Corollary 11.22.6 (consequences for the pairs).** Let $(F, \nu)$ be the pair of Definition 11.22.1 for $N, \psi, N', \chi$.

1. Each finite subset of $\mathcal{O}_\nu$ lies in an affine model of $F/k$ whose local ring at the center of $\nu$ is regular. So $\nu$ has local uniformization.
2. Let $q, q_3, q_4$ be powers of $p$, and let $M = k(x^q, y^q, z^{qq_3}, w^{qq_4})$. Then $F^{q_0} \subseteq M$ for $q_0 = q\max(q_3, q_4)$, and the statement of Definition 11.6.1 holds for $M$, each $A$ and each $f$.

This statement is not in Lean.

Status: part 1 follows at once from Lemma 11.22.3, which is a result of this project, and it needs no theorem on $\mathrm{MJ}$. Its proof is elementary. Part 2 is a result of this project, not in a journal. No outside referee has read this proof.

*Proof.* Part 1. Lemma 11.22.3, part 4, for the finite set $G$ and the model $A = k[G]$ gives $A_1 \supseteq G$ with the regular local ring $T$ at the center.

Part 2. Put $z' = z^{q_3}$, $w' = w^{q_4}$ and $F' = k(x, y, z', w')$. In $\hat K$, $z' \mapsto y^{Nq_3}\psi^{q_3}$ and $w' \mapsto y^{N'q_4}\chi^{q_4}$. The series $\psi^{q_3}$ and $\chi^{q_4}$ lie in $k[[y]]$ and have the constant term $1$. They are algebraically independent over $K$: the field $K(\psi, \chi)$ is algebraic over $K(\psi^{q_3}, \chi^{q_4})$, because $\psi$ is a root of $T^{q_3} - \psi^{q_3}$ and $\chi$ is a root of $T^{q_4} - \chi^{q_4}$, so both fields have the transcendence degree 2 over $K$. So $(F', \nu|_{F'})$ is the pair of Definition 11.22.1 for $Nq_3, \psi^{q_3}, N'q_4, \chi^{q_4}$, with $z', w'$ in place of $z, w$. Theorem 11.22.5 gives $\mathrm{MJ}_{\mathrm{top}}(F', \nu|_{F'})$. The map $a \mapsto a^q$ is a ring isomorphism from $F'$ onto $M$ that maps $k$ onto $k$ and multiplies $\nu$ by $q$. The transport argument of the proof of Corollary 11.20.8 carries the data for $F'$ to data for $M$. Finally $x^{q_0}$, $y^{q_0}$, $z^{q_0} = (z^{qq_3})^{q_0/(qq_3)}$ and $w^{q_0} = (w^{qq_4})^{q_0/(qq_4)}$ lie in $M$. $\square$

Part 1 shows that the value of Theorem 11.22.5 does not lie in local uniformization. For these pairs local uniformization is elementary.

### Subfields

Now let $M$ be a field with $k \subseteq M \subseteq F$ and $[F : M] < \infty$. Section 11.21 treats the fields $k(x^{q_1}, y^{q_2}, z)$ with the surface field $L = k(x^{q_1}, s)$, where $s = z^aY^b$ is a uniformizer of $k((y))$ built from the two generators on the curve, with $aN + bq_2 = 1$. In dimension 4 there are three generators on the curve. The integers $a, b$ become a vector of $\mathbb{Z}^3$, and the one transversal parameter becomes a basis of a lattice of rank 2.

**Definition 11.22.7 (admissible systems).** Let $(F, \nu)$ be a pair of Definition 11.22.1, and let $M$ be a field with $k \subseteq M \subseteq F$. An *admissible system* for $M$ is a tuple $(q_1, Y_1, Y_2, Y_3)$ with the following properties.

1. $q_1$ is an odd power of $p$. So $q_1 = 1$ or $p$ is odd. We put $X = x^{q_1}$.
2. $Y_1, Y_2, Y_3$ are nonzero elements of $k(y, z, w)$. The elements $X, Y_1, Y_2, Y_3$ lie in $M$, they are algebraically independent over $k$, and $M = k(X, Y_1, Y_2, Y_3)$.
3. Let $m_i = \operatorname{ord}_yY_i \in \mathbb{Z}$ be the order of the image of $Y_i$ in $k((y))$ (Proposition 11.22.2, part 5), and let $\mathbf{m} = (m_1, m_2, m_3)$. Then $\gcd(m_1, m_2, m_3) = 1$.

For an admissible system fix $\mathbf{a} \in \mathbb{Z}^3$ with $\mathbf{a} \cdot \mathbf{m} = 1$, and a basis $\mathbf{b}_1, \mathbf{b}_2$ of the group $\Lambda = \{\mathbf{c} \in \mathbb{Z}^3 : \mathbf{c} \cdot \mathbf{m} = 0\}$. In $k((y))$ write $Y_i = \kappa_iy^{m_i}\theta_i$ with $\kappa_i \in k^\times$ and $\theta_i \in 1 + yk[[y]]$, and put $\kappa^{\mathbf{c}} = \prod_i\kappa_i^{c_i}$ and $\theta^{\mathbf{c}} = \prod_i\theta_i^{c_i}$ for $\mathbf{c} \in \mathbb{Z}^3$. Put
$$s = Y^{\mathbf{a}}/\kappa^{\mathbf{a}}, \qquad \zeta_j = Y^{\mathbf{b}_j}/\kappa^{\mathbf{b}_j} \quad (j = 1, 2), \qquad L = k(X, s), \qquad e_1 = (q_1 - 1)/2.$$
Define the elements $\sigma_j, \tau_j \in L$ and the local rings $R_{(i)}$, $P_{j,i}$ and $P'_j$ by the formulas of Definition 11.21.1, with these $X$ and $s$.

This statement is not in Lean.

The vector $\mathbf{a}$ exists by the theorem of Bézout, because $\gcd(m_1, m_2, m_3) = 1$. The group $\Lambda$ is the kernel of a homomorphism from $\mathbb{Z}^3$ onto $\mathbb{Z}$, so it is free of rank 2. The orders $m_i$ may be $0$ or negative. For $q_1 = 1$ and $(Y_1, Y_2, Y_3) = (y, z, w)$ we get $M = F$, $\mathbf{m} = (1, N, N')$, and we may take $\mathbf{a} = (1, 0, 0)$, $\mathbf{b}_1 = (-N, 1, 0)$ and $\mathbf{b}_2 = (-N', 0, 1)$. Then $s = y$, $\zeta_1 = z/y^N$ and $\zeta_2 = w/y^{N'}$.

**Lemma 11.22.8 (the generators of an admissible system).** In the setting of Definition 11.22.7:

1. $\mathbf{a}, \mathbf{b}_1, \mathbf{b}_2$ is a basis of $\mathbb{Z}^3$. We have $M = k(X, s, \zeta_1, \zeta_2)$, and these four elements are algebraically independent over $k$. So $L$ has the transcendence degree 2, and $\zeta_1, \zeta_2$ are algebraically independent over $L$.
2. In $k((y))$ we have $s = y\theta^{\mathbf{a}}$ and $\zeta_j = \theta^{\mathbf{b}_j}$, and $\theta^{\mathbf{a}}, \theta^{\mathbf{b}_j} \in 1 + yk[[y]]$. So $\nu(s) = 2$, $\nu(\zeta_j) = 0$, $\nu(\theta^{\mathbf{a}} - 1) \ge 2$ and $\nu(X) = 5q_1$.
3. Let $\rho(T) = T\theta^{\mathbf{a}}(T) \in k[[T]]$, let $\rho^{-1} \in Sk[[S]]$ be its inverse for the composition of series, and put $\phi_j = \theta^{\mathbf{b}_j} \circ \rho^{-1} \in k[[S]]$. Then $\phi_j(0) = 1$ and $\zeta_j = \phi_j(s)$. For $d \ge 0$ let $\phi_{j,\le d}$ be the sum of the terms of $\phi_j$ of degree at most $d$, and put $\zeta_{j,d} = \zeta_j - \phi_{j,\le d}(s) \in M$. Then $\nu(\zeta_{j,d}) \ge 2(d + 1)$, and for $d' \ge d$ we have $\zeta_{j,d} - \zeta_{j,d'} = s^{d+1}h_j(s)$ with $h_j \in k[S]$.
4. $[F : M] < \infty$, and $(M, \nu|_M) \in \mathcal{C}(4, k)$. Its value group lies in $\mathbb{Z}[1/2]$, has the rational rank one, and is not finitely generated.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. The proof is elementary.

*Proof.* Part 1. For $\mathbf{c} \in \mathbb{Z}^3$ the vector $\mathbf{c} - (\mathbf{c} \cdot \mathbf{m})\mathbf{a}$ lies in $\Lambda$. So $\mathbb{Z}^3 = \mathbb{Z}\mathbf{a} + \Lambda$. The sum is direct, because $l\mathbf{a} \in \Lambda$ gives $l = l(\mathbf{a} \cdot \mathbf{m}) = 0$. So $\mathbf{a}, \mathbf{b}_1, \mathbf{b}_2$ is a basis. The map $\mathbf{c} \mapsto Y^{\mathbf{c}}$ is a homomorphism from $\mathbb{Z}^3$ to $M^\times$. Each unit vector is an integer combination of $\mathbf{a}, \mathbf{b}_1, \mathbf{b}_2$, so each $Y_i$ is a monomial with integer exponents in $Y^{\mathbf{a}}, Y^{\mathbf{b}_1}, Y^{\mathbf{b}_2}$, and conversely. The constants $\kappa^{\mathbf{c}}$ lie in $k$. So $k(Y_1, Y_2, Y_3) = k(s, \zeta_1, \zeta_2)$ and $M = k(X, s, \zeta_1, \zeta_2)$. The field $M$ has the transcendence degree 4, because $X, Y_1, Y_2, Y_3$ are algebraically independent. So $X, s, \zeta_1, \zeta_2$ are algebraically independent.

Part 2. In $k((y))$ we have $Y^{\mathbf{c}} = \kappa^{\mathbf{c}}y^{\mathbf{c} \cdot \mathbf{m}}\theta^{\mathbf{c}}$. For $\mathbf{c} = \mathbf{a}$ the exponent is $1$, and for $\mathbf{c} = \mathbf{b}_j$ it is $0$. The series $\theta_i$ are units of $k[[y]]$ with the constant term $1$, so each $\theta^{\mathbf{c}}$ lies in $1 + yk[[y]]$, also for negative exponents. Since $\nu = 2\operatorname{ord}_y$ on $k((y))$, we get $\nu(s) = 2$, $\nu(\zeta_j) = 0$ and $\nu(\theta^{\mathbf{a}} - 1) \ge 2$. Finally $\nu(X) = q_1\nu(x) = 5q_1$.

Part 3. This is the proof of Lemma 11.21.2, part 4. The series $\rho$ has no constant term and the linear coefficient $1$, so $\rho^{-1}$ exists. Since $\operatorname{ord}_ys = 1$, the map $g \mapsto g(s)$ is a homomorphism $k[[S]] \to k[[y]]$, and $\rho^{-1}(s) = \rho^{-1}(\rho(y)) = y$. So $\phi_j(s) = \theta^{\mathbf{b}_j}(y) = \zeta_j$, and $\phi_j(0) = \theta^{\mathbf{b}_j}(0) = 1$. Then $\zeta_{j,d} = s^{d+1}g_j(s)$ with $g_j \in k[[S]]$, so $\operatorname{ord}_y\zeta_{j,d} \ge d + 1$ and $\nu(\zeta_{j,d}) \ge 2(d + 1)$. Finally $\zeta_{j,d} - \zeta_{j,d'}$ is the sum of the terms of $\phi_j(s)$ of degree between $d + 1$ and $d'$.

Part 4. The field $F$ is finitely generated over $M$, and it is algebraic over $M$, because both fields have the transcendence degree 4. So $[F : M] < \infty$. By Proposition 11.22.2, part 2, and Lemma 11.17.2, part 1, $\Gamma_M$ has the rational rank one and is not finitely generated. The residue field of $M$ lies between $k$ and $F\nu = k$, and $\nu|_M$ has rank one. $\square$

**Lemma 11.22.9 (the surface field of an admissible system).** In the setting of Definition 11.22.7, Lemma 11.21.4, Proposition 11.21.5 and Lemma 11.21.6 hold word for word, with the elements $X$ and $s$ of Definition 11.22.7 and with $\theta^{\mathbf{a}}$ in place of the series $\theta$ of Lemma 11.21.2. In particular $\Gamma_L = \mathbb{Z}[1/2]$, $\nu(\sigma_j) = 2^{1-j}$ and $\nu(\tau_j) = q_12^{-j}$, the quadratic sequence of $R_{(0)}$ is the sequence of Proposition 11.21.5, part 2, and for $J \ge 0$, $u = \sigma_J$, $v = \tau_J$ and $S = P_{J,0}$ the bound $\nu(\omega^\alpha) \le \lambda_0 + C_{q_1}$ of Lemma 11.21.6 holds for each $f_0 \in S \setminus L^p$.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. It rests on the proofs of Lemmas 11.21.4 and 11.21.6 and Proposition 11.21.5, which are results of this project.

*Proof.* We list what the proofs of Lemma 11.21.4, Proposition 11.21.5 and Lemma 11.21.6 use. They use (i) that $q_1$ is an odd power of $p$ and $X = x^{q_1}$; (ii) that $X$ and $s$ are algebraically independent over $k$, which is Lemma 11.21.2, part 1, there; (iii) that $s = y\theta$ in $\hat K$ with $\theta \in 1 + yk[[y]]$, so $\nu(\theta - 1) \ge 2$, which is Lemma 11.21.2, part 3, there; (iv) the elements $u_j$ of Section 11.18, which lie in $K \subseteq F$, and the embedding $F \to \hat K$ over $K$; (v) $\Gamma_F = \mathbb{Z}[1/2]$ and $F\nu = k$. Lemma 11.21.2 enters the proofs only through (ii) and (iii). The rest of the proofs concerns the valued field $(L, \nu|_L)$ alone, through Lemma 11.21.3, Lemma 11.11.1, Lemma 11.11.5, Definition 11.11.2, Lemma 11.18.3 and Lemma 11.4.3. In our setting (i) holds by Definition 11.22.7, (ii) holds by Lemma 11.22.8, part 1, (iii) holds by Lemma 11.22.8, part 2, with $\theta = \theta^{\mathbf{a}}$, and (iv) and (v) hold by Definition 11.22.1 and Proposition 11.22.2, part 2. So the proofs apply without change. $\square$

**Lemma 11.22.10 (surface charts for an admissible system).** In the setting of Definition 11.22.7 let $G \subseteq \mathcal{O}_\nu \cap M$ be a finite set. There are integers $J \ge 0$, $e \ge 0$ and $d \ge 0$ with the following properties. Put $u = \sigma_J$, $v = \tau_J$, $S = P_{J,0} = k[u, v]_{(u, v)}$, and for $d' \ge d$ and $j = 1, 2$ put $t_{j,d'} = \zeta_{j,d'}/u^e$.

1. $\nu(t_{j,d'}) \ge 2(d' + 1) - e\nu(u) > 0$ for each $d' \ge d$ and $j = 1, 2$.
2. For each $d' \ge d$ the elements $u, v, t_{1,d'}, t_{2,d'}$ are algebraically independent over $k$, and the ring $T = k[u, v, t_{1,d'}, t_{2,d'}]_{(u, v, t_{1,d'}, t_{2,d'})}$ does not depend on $d'$. It is a regular local ring of dimension 4 with residue field $k$, fraction field $M$ and the regular system of parameters $u, v, t_{1,d'}, t_{2,d'}$, and $\nu$ dominates it.
3. $G \subseteq T$.
4. Let $A \subseteq \mathcal{O}_\nu$ be an affine model of $M/k$ that is generated by $G$, and let $d' \ge d$. There is an affine model $A_1$ of $M/k$ with $A \subseteq A_1 \subseteq T$ whose local ring at the center of $\nu$ is $T$. With $u, v$ and $y_1 = t_{1,d'}$, $y_2 = t_{2,d'}$ it is a surface chart for $(M, \nu|_M)$ in the sense of Definition 11.19.1. Its surface field is $L$, its surface ring is $S$, each element of $T$ is adapted to it, and $\eta = \min(\nu(t_{1,d'}), \nu(t_{2,d'}))$.
5. Let $\partial_u, \partial_v, \partial_{t_1}, \partial_{t_2}$ be the derivations of $T$ for the regular system of parameters $u, v, t_1 = t_{1,d'}, t_2 = t_{2,d'}$, extended to $M$. Let $D_u, D_v, D_{\zeta_1}, D_{\zeta_2}$ be the derivations of $M = k(u, v, \zeta_1, \zeta_2)$ dual to the basis $du, dv, d\zeta_1, d\zeta_2$ of $\Omega_{M/k}$, and put $Z_j = \phi_{j,\le d'}(s) \in L$. Then for each $g \in M$,
$$\partial_ug = D_ug + \sum_{j=1}^2\big(D_uZ_j + eu^{e-1}t_j\big)D_{\zeta_j}g, \qquad \partial_vg = D_vg + \sum_{j=1}^2(D_vZ_j)\,D_{\zeta_j}g, \qquad \partial_{t_j}g = u^eD_{\zeta_j}g.$$

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof. Part 5 is elementary.

*Proof.* Parts 1 to 4 follow the proof of Lemma 11.22.3, with $k[X, s, \zeta_1, \zeta_2]$ in place of $k[x, y, z, w]$, and with Lemma 11.22.9 in place of Lemma 11.18.5, as in the proof of Lemma 11.21.7. We give the steps. By Lemma 11.22.8, part 1, write each $g \in G$ as $P_g/Q_g$ with $P_g, Q_g \in k[X, s, \zeta_1, \zeta_2]$ and $Q_g \ne 0$, and choose $d$ with $2(d + 1) > \nu(Q_g)$ for each $g$. Since $k[X, s, \zeta_1, \zeta_2] = k[X, s, \zeta_{1,d}, \zeta_{2,d}]$, write $P_g = P_{g,0} + \zeta_{1,d}P'_g + \zeta_{2,d}P''_g$ and $Q_g = Q_{g,0} + \zeta_{1,d}Q'_g + \zeta_{2,d}Q''_g$ with $P_{g,0}, Q_{g,0} \in k[X, s]$. The elements $X, s, \zeta_{1,d}, \zeta_{2,d}$ have nonnegative values, and $\nu(\zeta_{j,d}) \ge 2(d + 1) > \nu(Q_g)$ by Lemma 11.22.8, part 3. So $\nu(Q_{g,0}) = \nu(Q_g)$, and $P_{g,0} = 0$ or $\nu(P_{g,0}) \ge \nu(Q_g)$. The nonzero elements $P_{g,0}$ and $Q_{g,0}$ lie in $k[X, s] \subseteq R_{(0)}$. Proposition 11.21.5, part 4, through Lemma 11.22.9, gives one $J$ with $Q_{g,0} = u^{c_g}\varepsilon_g$ and $P_{g,0} = u^{c'_g}\varepsilon'_g$, where $\varepsilon_g, \varepsilon'_g \in S^\times$ and $c'_g \ge c_g$. Let $e = \max_gc_g$. Then $e\nu(u) < 2(d + 1)$, and part 1 follows from Lemma 11.22.8, part 3.

For part 2, Lemma 11.21.4, part 1, through Lemma 11.22.9, gives $k(u, v) = L$. Since $\zeta_j = u^et_{j,d'} + \phi_{j,\le d'}(s)$ with $u^e, s \in L$, we get $L(t_{1,d'}, t_{2,d'}) = L(\zeta_1, \zeta_2) = M$, which has the transcendence degree 4. Next, $t_{j,d} - t_{j,d'} = s^{d+1}h_j(s)/u^e$. By Proposition 11.21.5, part 5, $s = \sigma_0 = u^{2^J}\eta_0$ with $\eta_0 \in S^\times$, and $2^J\nu(u) = \nu(s) = 2$. So $t_{j,d} - t_{j,d'} = u^{2^J(d+1) - e}\eta_0^{d+1}h_j(s) \in uS$, because the exponent is $(2(d + 1) - e\nu(u))/\nu(u) > 0$. So $T$ does not depend on $d'$. For part 3, the elements $X$ and $s$ lie in $R_{(0)} \subseteq S$, because the inclusions of the quadratic sequence are local, and $\zeta_j = u^et_{j,d} + \phi_{j,\le d}(s) \in S[t_{1,d}, t_{2,d}]$. The formula for $g$ in the proof of Lemma 11.22.3, part 3, shows that $g \in T$. Part 4 is word for word the proof of Lemma 11.20.3, part 4.

Part 5. The field $M = L(\zeta_1, \zeta_2) = k(u, v, \zeta_1, \zeta_2)$ is purely transcendental over $k$, by Lemma 11.22.8, part 1, and Lemma 11.21.4, part 1. The rest is the proof of Lemma 11.22.4, with $\zeta_j = Z_j + u^et_j$ in place of $z = Z + u^et_1$ and $w = W + u^et_2$. $\square$

The derivation $D_{\zeta_1}$ is the derivation of $M$ over $L(\zeta_2)$ with $D_{\zeta_1}\zeta_1 = 1$, and $D_{\zeta_2}$ is the derivation of $M$ over $L(\zeta_1)$ with $D_{\zeta_2}\zeta_2 = 1$. They do not depend on $J$ or on $d'$, because $L = k(\sigma_J, \tau_J)$ for each $J$.

**Theorem 11.22.11 (MJ for the fields with an admissible system).** Let $(F, \nu)$ be a pair of Definition 11.22.1, and let $M$ be a field with $k \subseteq M \subseteq F$ that has an admissible system $(q_1, Y_1, Y_2, Y_3)$. Then the statement of Definition 11.6.1 holds for $M$, each $A$ and each $f$. More exactly, let $A \subseteq \mathcal{O}_\nu$ be an affine model of $M/k$, and let $f \in A \setminus M^p$. Let $J$, $e$, $d$, $u$, $v$, $S$ and $T$ be as in Lemma 11.22.10 for a finite set $G$ of generators of $A$. Then there are $d' \ge d$, the surface chart $A_1 \supseteq A$ of Lemma 11.22.10, part 4, a normal crossings divisor $D_0$ of $S$, a good stage $m$ for $f$ and $\gamma$ that satisfy the assumptions of Theorem 11.19.7, part 2. So Theorem 11.19.7 gives an affine model $A''$ of $M/k$ with $A \subseteq A'' \subseteq \mathcal{O}_\nu$ whose local ring $R''$ at the center of $\nu$ is regular, and
$$J_{D_m}(f) = \omega^\mu R''.$$
In the case $(D_{\zeta_1}f, D_{\zeta_2}f) \ne (0, 0)$ we can take $D_m = \{\omega\}$ with one element. In the case $D_{\zeta_1}f = D_{\zeta_2}f = 0$ we can take $\gamma = \mu = \alpha$, where $J_{D_m}(f_0) = \omega^\alpha Q_m$, and each good stage $m$ works.

This statement is not in Lean. The statement $\mathrm{MJ}(F, \nu)$ is the Prop `Singularity.MonomialJacobian`, and the log Jacobian ideal is `Singularity.derivationIdeal`.

Status: result of this project, not in a journal. No outside referee has read this proof. It rests on Theorem 11.19.7, Corollary 11.19.9 and Lemma 11.19.6, which are results of this project, through Lemma 11.22.9 on Lemmas 11.21.4 and 11.21.6 and Proposition 11.21.5, which are results of this project, and through Lemma 11.19.6 on Theorem 11.11.9, which is a result of this project.

*Proof.* The proof is the proof of Theorem 11.22.5, with four changes. Lemma 11.22.10 replaces Lemmas 11.22.3 and 11.22.4. The derivations $D_{\zeta_1}$ and $D_{\zeta_2}$ replace $\partial_z$ and $\partial_w$. The surface field $L$ and the field $M^p$ replace $K$ and $F^p$. The bound of Lemma 11.21.6 with the constant $C_{q_1}$, through Lemma 11.22.9, replaces Lemma 11.20.5 with the constant $9$. We give the two cases. Write $t_j = t_{j,d'}$ and $(t) = (t_1, t_2)T$. The congruences (1) of the proof of Theorem 11.22.5 hold, because $T$ is again the localization of $k[u, v, t_1, t_2]$ at the origin.

*Case $(D_{\zeta_1}f, D_{\zeta_2}f) \ne (0, 0)$.* By Lemma 11.22.10, part 5, $\partial_{t_j}f = u^eD_{\zeta_j}f$, and these elements do not depend on $d'$. Let $\lambda_1$ be the least of their values. Choose $d'$ with $\eta > \lambda_1$ by Lemma 11.22.10, part 1. As in the proof of Theorem 11.22.5, some $f_j$ is not $0$, and $\nu_1 = \lambda_1 < \eta$. The value group of $L$ has the rational rank one (Lemma 11.22.9). So Corollary 11.19.9 gives a good stage $m$ with $D_m = \{\omega\}$, $\gamma = b$ and $J_{\{\omega\}}(f) = \omega^{\min(a, 2b)}R''$. Here $a$ and $b$ are the exponents of Corollary 11.19.8, not the vectors of Definition 11.22.7.

*Case $D_{\zeta_1}f = D_{\zeta_2}f = 0$.* By Lemma 11.22.10, part 5, $\partial_{t_1}f = \partial_{t_2}f = 0$, and $\partial_uf = D_uf$ and $\partial_vf = D_vf$ do not depend on $d'$. Since $f \notin M^p$, Lemma 11.4.3, part 4, gives $\lambda = \min(\nu(D_uf), \nu(D_vf)) < \infty$, and $\lambda$ depends only on $f$ and on $J$. Choose $d'$ with $\eta > \lambda + C_{q_1}$. Then (1) gives $f_1 = f_2 = 0$ and $\min(\nu(\partial_uf_0), \nu(\partial_vf_0)) = \lambda$, so $f_0 \notin L^p$. Take any normal crossings divisor $D_0$ of $S$ and a good stage $m \ge m_0$ of Lemma 11.19.6, part 1. Then $J_{D_m}(f_0) = \omega^\alpha Q_m$, and Lemma 11.21.6, through Lemma 11.22.9, gives $\nu(\omega^\alpha) \le \lambda + C_{q_1} < \eta$. With $\gamma = \alpha$ the set $E$ is $\{\alpha\}$, and Theorem 11.19.7, part 2, gives $J_{D_m}(f) = \omega^\alpha R''$.

*The data* are as in the proof of Theorem 11.22.5, with $M$ in place of $F$. $\square$

For $q_1 = 1$ and $(Y_1, Y_2, Y_3) = (y, z, w)$, with the vectors after Definition 11.22.7, we get $M = F$, $L = K$, $\theta^{\mathbf{a}} = 1$, $\sigma_j = u_j$ and $\tau_j = u_{j+1}$ (Exercise 2 of Section 11.21), and $C_1 = 9$. Then $\zeta_1 = z/y^N$ maps to $\psi$, and $\zeta_{1,d} = z_d/y^N$. So the theorem is Theorem 11.22.5 again, with the transversal parameters $z_{d'}/(y^Nu^e)$ and $w_{d'}/(y^{N'}u^e)$ in place of $z_{d'}/u^e$ and $w_{d'}/u^e$.

**Corollary 11.22.12 (two families of subfields).** Let $(F, \nu)$ be the pair of Definition 11.22.1 for $N, \psi, N', \chi$, and let $q''$ be a power of $p$.

1. Let $q_1, q_2, q_3, q_4$ be powers of $p$ with $q_1$ odd and $\gcd(q_2, Nq_3, N'q_4) = 1$, and let $M = k(x^{q_1}, y^{q_2}, z^{q_3}, w^{q_4})$. Then $F^q \subseteq M$ for $q = \max(q_1, q_2, q_3, q_4)$, and $[F : M] = q_1q_2q_3q_4$. The statement of Definition 11.6.1 holds for $M$ and for $M^{q''}$, each $A$ and each $f$.
2. Let $(a, b) \in k^2$ with $(a, b) \ne (0, 0)$, let $h = az + bw$, and let $M_h = F^p(h)$. Assume that $p$ is odd, or that the image of $h$ in $k[[y]]$ lies in $k[[y^p]]$. Then $F^p \subseteq M_h$ and $[F : M_h] = p^3$, and the statement of Definition 11.6.1 holds for $M_h$ and for $M_h^{q''}$, each $A$ and each $f$. For $h' = a'z + b'w$ with $(a', b') \ne (0, 0)$ we have $M_h = M_{h'}$ if and only if $(a', b') \in k^\times(a, b)$. So for odd $p$ part 2 gives infinitely many pairwise distinct fields.

This statement is not in Lean.

Status: result of this project, not in a journal. No outside referee has read this proof.

*Proof.* The statement for a field depends only on the field and on the restriction of $\nu$ to it (Section 11.20, after Definition 11.20.1). So it is carried along each isomorphism of valued fields over $k$, and along the map $a \mapsto a^{q''}$, by the transport argument of the proof of Corollary 11.20.8. This gives the claims for $M^{q''}$ and $M_h^{q''}$ once they hold for $M$ and $M_h$.

Part 1. The tuple $(q_1, y^{q_2}, z^{q_3}, w^{q_4})$ is an admissible system for $M$. Indeed $q_1$ is odd, the three elements lie in $k(y, z, w) \cap M$ and are algebraically independent, and their orders are $\mathbf{m} = (q_2, Nq_3, N'q_4)$ with $\gcd = 1$. Theorem 11.22.11 gives the statement for $M$. The inclusion $F^q \subseteq M$ is clear. For a field $E$ and a variable $t$ the extension $E(t)/E(t^{q'})$ has the degree $q'$ (proof of Lemma 11.21.2, part 2). Four such steps give $[F : M] = q_1q_2q_3q_4$.

Part 2. *The degree.* The derivations $\partial_z$ and $\partial_w$ kill $F^p$, and $\partial_zh = a$ and $\partial_wh = b$, so $h \notin F^p$. Since $h^p \in F^p$, $[M_h : F^p] = p$. We have $[F : F^p] = p^4$ [Mat, Section 26]. So $[F : M_h] = p^3$. If $b \ne 0$, then $w^p = (h^p - a^pz^p)/b^p$, so $M_h = k(x^p, y^p, z^p, h)$. If $b = 0$, then $M_h = k(x^p, y^p, w^p, z)$. Write the image of $h$ in $k[[y]]$ as $\sum_nc_ny^n$. It is not $0$, and $c_n = 0$ for $n < \min(N, N')$.

*Case 1: some $n$ with $c_n \ne 0$ has $p \nmid n$.* Then the image of $h$ is not in $k[[y^p]]$, so $p$ is odd by the assumption. Let $n_1$ be the least such $n$, put $g = \sum_{n < n_1}c_ny^n$ and $h_1 = (h - g)/c_{n_1}$. Each $n < n_1$ with $c_n \ne 0$ is divisible by $p$, so $g \in k[y^p] \subseteq M_h$, and $M_h = k(x^p, y^p, Y, h_1)$ with $Y = z^p$ if $b \ne 0$ and $Y = w^p$ if $b = 0$. We claim that $(p, y^p, Y, h_1)$ is an admissible system for $M_h$. The number $p$ is odd. The three elements lie in $k(y, z, w) \cap M_h$. If $b \ne 0$, then $w = (c_{n_1}h_1 + g - az)/b$, so $k(y, z, w) = k(y, z, h_1)$, which is algebraic over $k(y^p, z^p, h_1)$. So $y^p, z^p, h_1$ are algebraically independent, and so are $x^p, y^p, z^p, h_1$. The case $b = 0$ is the same with $z$ and $w$ exchanged. The orders are $(p, pN, n_1)$ or $(p, pN', n_1)$, and $\gcd(p, n_1) = 1$. Theorem 11.22.11 gives the statement for $M_h$.

*Case 2: each $n$ with $c_n \ne 0$ is divisible by $p$.* This case does not use that $p$ is odd. Let $\tilde h = \sum_nc_n^{1/p}y^{n/p} \in k[[y]]$. Then $\tilde h^p$ is the image of $h$, because $k$ is perfect. Let $N'' = \operatorname{ord}_y\tilde h \ge 1$, and let $\kappa$ be the leading coefficient of $\tilde h$. Assume first $b \ne 0$, and put $\tilde\chi = \tilde h/(\kappa y^{N''}) \in 1 + yk[[y]]$. Then $\tilde\chi^p = (ay^N\psi + by^{N'}\chi)/(\kappa^py^{pN''})$, so $K(\psi, \tilde\chi^p) = K(\psi, \chi)$, because $b \ne 0$. The field $K(\psi, \tilde\chi)$ is algebraic over $K(\psi, \tilde\chi^p)$, so $\psi$ and $\tilde\chi$ are algebraically independent over $K$. Let $\tilde F = k(x, y, z, \tilde w)$ be the pair of Definition 11.22.1 for $N, \psi, N'', \tilde\chi$, with $\tilde w \mapsto y^{N''}\tilde\chi$. The image of $\tilde F^p = k(x^p, y^p, z^p, \tilde w^p)$ in $\hat K$ is the field generated by the images of $x^p, y^p, z^p$ and $h/\kappa^p$. This is the image of $M_h = k(x^p, y^p, z^p, h)$. So $(M_h, \nu|_{M_h})$ and $(\tilde F^p, \nu|_{\tilde F^p})$ are isomorphic valued fields over $k$. Corollary 11.22.6, part 2, for $\tilde F$ with $q = pq''$ and $q_3 = q_4 = 1$ gives the statement for $\tilde F^{pq''}$, so for $M_h^{q''}$ and, with $q'' = 1$, for $M_h$. If $b = 0$, the same argument with $\tilde z \mapsto y^{N''}\tilde\psi$, $\tilde\psi = \tilde h/(\kappa y^{N''})$, and the pair for $N'', \tilde\psi, N', \chi$ works, because then $K(\tilde\psi^p, \chi) = K(\psi, \chi)$.

*Distinct fields.* If $(a', b') \in k^\times(a, b)$, then $h' \in k^\times h$ and $M_{h'} = M_h$. Otherwise $(a, b)$ and $(a', b')$ are a basis of $k^2$, so $z$ and $w$ are $k$-linear combinations of $h$ and $h'$. If $M_h = M_{h'}$, this field contains $F^p(z, w) = k(x^p, y^p, z, w)$, which has the degree $p^2$ over $F^p$. This contradicts $[M_h : F^p] = p$. The field $k$ is infinite, so there are infinitely many lines $k^\times(a, b)$. $\square$

For $p = 2$ part 2 covers the fields $M_h$ for which the image of $h$ lies in $k[[y^2]]$. By Exercise 3 this holds for all $(a, b)$ or for the points of at most one line $k^\times(a, b)$. For odd $p$ and $(a, b) = (1, 0)$ part 2 gives the field $k(x^p, y^p, z, w^p)$, which is also a field of part 1 when $p \nmid N$.

### Worked example

**Example 11.22.13 (two computations in dimension four).**

1. *The field $M = F$ and $f = zw$.* Let $p$ be odd, let $(F, \nu)$ be the pair of Definition 11.22.1 for $N = N' = 1$, $\psi$ and $\chi$, let $A = k[x, y, z, w]$ and $f = zw$. Then $\partial_zf = w \ne 0$, so $f \notin F^p$. For $G = \{x, y, z, w\}$ we check the conclusions of Lemma 11.22.3 directly with $J = 0$, $e = 0$ and each $d \ge 0$. So $u = u_0 = y$, $v = u_1 = x/y^2$, $S = S_1$, $t_1 = z_d$ and $t_2 = w_d$. Put $P = \psi_{\le d}(u_0)$ and $Q = \chi_{\le d}(u_0)$, units of $S$. Then $x = u_0^2u_1$, $y = u_0$, $z = u_0P + t_1$ and $w = u_0Q + t_2$, so $A \subseteq k[u_0, u_1, t_1, t_2]$, and $\eta \ge 2(d + 2)$. Now $f = u_0^2PQ + u_0Q\,t_1 + u_0P\,t_2 + t_1t_2$, so $f_0 = u_0^2PQ$, $f_1 = u_0Q$ and $f_2 = u_0P$. We have $\partial_{t_1}f = w$ and $\partial_{t_2}f = z$, so $\lambda_1 = 2 < \eta$. Take $D_0 = \{u_0\}$. Definition 11.11.2 takes $x_0 = u_1$ and $y_0 = u_0$, because $\nu(u_1) = 1 < 2 = \nu(u_0)$. At the stage $0$, $J_{\{u_0\}}(f_0)$ is generated by $u_0\partial_{u_0}f_0 = u_0^2(2PQ + u_0(PQ)')$ and $\partial_{u_1}f_0 = 0$. Since $p$ is odd, $2PQ + u_0(PQ)'$ is a unit. So $J_{\{u_0\}}(f_0) = u_0^2S$, $a = 2$, and $f_1, f_2$ give $b = 1$. So the stage $0$ is good with $D_0 = \{\omega\}$, $\omega = u_0$, and Corollary 11.19.8 with $c_0 = \min(1, 1) = 1$ and $c = 1$ needs $\nu(u_0) = 2 < \eta$, which holds for each $d$. Then $A'' = A_1[t_1/u_0, t_2/u_0]$ and $J_{\{u_0\}}(f) = u_0^{\min(2, 2)}R'' = u_0^2R''$. Check by hand: with $t_l = u_0t'_l$ we get $f = u_0^2(P + t'_1)(Q + t'_2)$. The second factor $\varepsilon = (P + t'_1)(Q + t'_2)$ is a unit of $R''$. So $u_0\partial_{u_0}f = u_0^2(2\varepsilon + u_0\partial_{u_0}\varepsilon)$, $\partial_{u_1}f = 0$, $\partial_{t'_1}f = u_0^2(Q + t'_2)$ and $\partial_{t'_2}f = u_0^2(P + t'_1)$, and $J_{\{u_0\}}(f) = u_0^2R''$.
2. *The field $F^3(z + w)$.* Let $p = 3$, let $(F, \nu)$ be the pair for $N = 1$, $\psi$, $N' = 2$ and $\chi$, and let $h = z + w$ and $M = M_h = k(X, Y_1, Y_2, Y_3)$ with $X = x^3$, $Y_1 = y^3$, $Y_2 = z^3$ and $Y_3 = h$. The image of $h$ is $y(\psi + y\chi)$, of order $1$, so Case 1 of Corollary 11.22.12 applies with $n_1 = 1$, $g = 0$ and $h_1 = h$. The orders are $\mathbf{m} = (3, 3, 1)$, and we take $\mathbf{a} = (0, 0, 1)$, $\mathbf{b}_1 = (1, 0, -3)$ and $\mathbf{b}_2 = (0, 1, -3)$. Here $\kappa_i = 1$, $\theta_1 = 1$, $\theta_2 = \psi^3$ and $\theta_3 = \psi + y\chi$. So $s = h$, $\zeta_1 = y^3/h^3$, $\zeta_2 = z^3/h^3$ and $\theta^{\mathbf{a}} = \psi + y\chi$. The elements $\zeta_j$ are cubes in $F$, so $\theta^{\mathbf{b}_j}$ is a cube in $k[[y]]$, $\phi_j$ is a cube in $k[[S]]$, and $\phi_j \in k[[S^3]]$. We check the conclusions of Lemma 11.22.10 directly with $J = 0$, $e = 0$ and each $d \ge 0$. Then $u = s$, $v = \tau_0 = X/s^6$ with $\nu(v) = 15 - 12 = 3$, $S = P_{0,0}$ and $t_j = \zeta_{j,d}$. The model $A_1 = k[u, v, t_1, t_2]$ contains $A = k[X, Y_1, Y_2, Y_3]$, because
$$X = u^6v, \qquad Y_1 = u^3\big(\phi_{1,\le d}(u) + t_1\big), \qquad Y_2 = u^3\big(\phi_{2,\le d}(u) + t_2\big), \qquad Y_3 = u.$$
Let $f = Y_1 = y^3$. Then $f = s^3\zeta_1$, so $D_{\zeta_1}f = u^3 \ne 0$, and $f \notin M^3$. Here $f_0 = u^3\phi_{1,\le d}(u)$, $f_1 = u^3$ and $f_2 = 0$. Take $D_0 = \{u\}$. Definition 11.11.2 takes $x_0 = u$, because $\nu(u) = 2 < 3 = \nu(v)$. The element $f_0$ is a cube, so $J_{\{u\}}(f_0) = 0$ and $a = \infty$, and $f_1 = u^3$ gives $b = 3$. Corollary 11.19.8 with $c = 3$ needs $3\nu(u) = 6 < \eta$, which holds for $d \ge 3$. Then $A'' = A_1[t_1/u^3, t_2/u^3]$ and $J_{\{u\}}(f) = u^6R''$. Check by hand: with $t_1 = u^3t'_1$ we get $f = u^3\phi_{1,\le d}(u) + u^6t'_1$. Each exponent of $u$ in $f$ is divisible by $3$, so $u\partial_uf = 0$. Also $\partial_vf = 0$, $\partial_{t'_1}f = u^6$ and $\partial_{t'_2}f = 0$. So $J_{\{u\}}(f) = u^6R''$.

This statement is not in Lean.

In part 1 the ideal $J_{\{u_0\}}(f)$ in the ring $T$ itself is $(z, w)T$, which is not principal (Exercise 4). The blow-up $t_l \mapsto u_0t'_l$ of both transversal parameters at once makes it principal. In part 2 the element $f = y^3$ is a cube in $F$ but not in $M$. On the surface $L = k(x^3, z + w)$ it is a monomial in $u$ times a cube, and the transversal parameter $\zeta_{1,d}$, a refinement of $y^3/(z + w)^3$, carries the part that is not a cube.

### Where the method needs a new idea

For $\mathrm{MJ}_{\mathrm{top}}$ the step from dimension 3 to dimension 4 needs no new idea (Theorem 11.22.5). For the subfields the method needs an admissible system: the generator $x^{q_1}$ with $q_1$ odd, and three generators on the curve whose orders have the greatest common divisor $1$. The next proposition shows which fields have none.

**Proposition 11.22.14 (the fields with no admissible system).** Let $(F, \nu)$ be a pair of Definition 11.22.1.

1. The element $x$ is transcendental over $k((y))$ in $\hat K$. An element of $F$ has its image in $k((y))$ if and only if it lies in $k(y, z, w)$.
2. Let $(q_1, Y_1, Y_2, Y_3)$ be an admissible system for a field $M$. If $q_1 = 1$, then $x \in M$. If $q_1 \ge p$, then $M \subseteq k(x^p, y, z, w)$, so $\partial_x$ kills $M$.
3. Let $h \in F$ with $\partial_xh \ne 0$ and $(\partial_yh, \partial_zh, \partial_wh) \ne (0, 0, 0)$. Then $x \notin F^p(h)$, and $F^p(h)$ has no admissible system. This holds for $h = z + cx$ with $c \in k^\times$, for $h = z + xw$ and for $h = xz$.
4. $F^p(x) \cap k(y, z, w) = k(y^p, z^p, w^p)$, and $F^p(x)$ has no admissible system.
5. Let $p = 2$. Then each admissible system has $q_1 = 1$. So a field $M$ with $x \notin M$ has no admissible system. This holds for $k(x^2, y^2, z, w)$ and for each field $F^2(az + bw)$ with $(a, b) \ne (0, 0)$.

This statement is not in Lean.

Status: proved in this handbook. The statement is elementary, and we do not claim that it is new. Part 1 quotes the fundamental inequality from [Kuh-book].

*Proof.* Part 1. Assume that $x$ is algebraic over $k((y))$, and let $E = k((y))(x) \subseteq \hat K$. Then $E$ is a finite extension of $k((y))$, which is complete with the value group $2\mathbb{Z}$. By the fundamental inequality [Kuh-book], $e = (\Gamma_E : 2\mathbb{Z}) \le [E : k((y))]$ is finite. Then $e\Gamma_E \subseteq 2\mathbb{Z}$, so $\Gamma_E \subseteq (2/e)\mathbb{Z}$ is cyclic. But $E$ contains $K = k(x, y)$, so $\Gamma_E$ contains $\mathbb{Z}[1/2]$, which is not cyclic. This is a contradiction. For the second claim, the image of $k(y, z, w)$ lies in $k((y))$ by Proposition 11.22.2, part 5. Conversely let $f \in F$ have its image in $k((y))$. Write $f = P(x)/Q(x)$ with polynomials $P, Q$ over $k(y, z, w)$ and $Q \ne 0$. In $\hat K$ the polynomial $P - fQ$, with coefficients in $k((y))$, vanishes at $x$. Since $x$ is transcendental over $k((y))$, all its coefficients vanish. Choose a coefficient $Q_i \ne 0$ of $Q$. Then $f = P_i/Q_i$ in $\hat K$, and $f = P_i/Q_i \in k(y, z, w)$, because $F \to \hat K$ is injective.

Part 2. If $q_1 = 1$, then $X = x \in M$. If $q_1 \ge p$, then $X = x^{q_1} \in k(x^p)$ and $Y_i \in k(y, z, w)$, so $M \subseteq k(x^p, y, z, w)$, and $\partial_x$ kills this field.

Part 3. Since $\partial_xh \ne 0$, $h \notin F^p$, and $[F^p(h) : F^p] = p$. Assume that $x \in F^p(h)$. Then $F^p(x) \subseteq F^p(h)$. Both fields have the degree $p$ over $F^p$, because $x \notin F^p$, so they are equal. Then $h \in F^p(x) = k(x, y^p, z^p, w^p)$, which $\partial_y$, $\partial_z$ and $\partial_w$ kill. This contradicts the assumption. So $x \notin F^p(h)$. By part 2 an admissible system for $F^p(h)$ has $q_1 \ge p$, and then $\partial_x$ kills $F^p(h)$. This contradicts $\partial_xh \ne 0$. For $h = z + cx$ we have $\partial_xh = c$ and $\partial_zh = 1$. For $h = z + xw$ we have $\partial_xh = w$ and $\partial_zh = 1$. For $h = xz$ we have $\partial_xh = z$ and $\partial_zh = x$.

Part 4. Let $E_0 = k(y^p, z^p, w^p)$, so $F^p(x) = E_0(x)$, and $E_0 \subseteq F^p(x) \cap k(y, z, w)$. Let $f \in E_0(x) \cap k(y, z, w)$, and write $f = P(x)/Q(x)$ with polynomials $P, Q$ over $E_0$ and $Q \ne 0$. The element $x$ is transcendental over $k(y, z, w)$, and $P - fQ$ is a polynomial over $k(y, z, w)$ that vanishes at $x$. So $P_i = fQ_i$ for each $i$, and $f = P_i/Q_i \in E_0$ for a coefficient $Q_i \ne 0$. Now let $(q_1, Y_1, Y_2, Y_3)$ be an admissible system for $F^p(x)$. Then $Y_i \in E_0$. The images of $y^p$, $z^p$ and $w^p$ are $p$-th powers in $k((y))$, and the $p$-th powers form the subfield $k((y^p))$, because $k$ is perfect. So each $m_i$ is divisible by $p$, and $\gcd(m_1, m_2, m_3) \ne 1$.

Part 5. The only odd power of $2$ is $1$. So $q_1 = 1$, and $x \in M$ by part 2. The derivation $\partial_x$ kills $k(x^2, y^2, z, w)$ and $F^2(az + bw)$, and $\partial_xx = 1$. So $x$ lies in neither field. $\square$

We now describe the gaps one by one.

*The case $p = 2$.* Definition 11.21.1, and so Lemma 11.22.9, needs $q_1$ odd. For $p = 2$ the method covers only the fields that contain $x$, and the fields that it reaches by Case 2 of Corollary 11.22.12. If both $y^N\psi$ and $y^{N'}\chi$ lie in $k[[y^2]]$, write $\psi = \tilde\psi^2$ and $\chi = \tilde\chi^2$. Then $k(x^2, y^2, z, w)$ is $\tilde F^2$ for the pair $\tilde F$ for $N/2, \tilde\psi, N'/2, \tilde\chi$, and Corollary 11.22.6, part 2, covers it. Otherwise $k(x^2, y^2, z, w)$ stays open, as $k(x^2, y^2, z)$ does in Section 11.21. A proof needs a surface field for $q_1 = 2$. Definition 11.21.1 needs $q_1$ odd, so that $e_1 = (q_1 - 1)/2$ is an integer and the values in Lemma 11.21.6 are not integer multiples of the least value (the remark after Lemma 11.21.4).

*The fields $F^p(z + cx)$ with $c \in k^\times$.* Here $M = k(z + cx, y^p, z^p, w^p)$, because $x^p = ((z + cx)^p - z^p)/c^p$. The transversal side works: with $s = y^p$, the elements $z^p/s^N$ and $w^p/s^{N'}$ map to $\psi^p$ and $\chi^p$, which are series in $s$, so they can be refined as in Lemma 11.22.8, part 3. The missing piece is the surface field $L' = k(z + cx, y^p)$ with the restriction of $\nu$. Its parameter $s = y^p$ has the value $2p$, and its other generator $z + cx$ is not of the form $x^{q_1}$. In $\hat K$ the element $z + cx$ is not in $k((y))$ (Proposition 11.22.14, part 1). We do not know the quadratic sequence of $(L', \nu|_{L'})$. Without it we have neither the monomials of Proposition 11.21.5, parts 4 and 5, which the chart lemma uses, nor a uniform bound like Lemma 11.21.6, which the case of vanishing transversal derivatives uses.

*The fields $F^p(z + xw)$ and $F^p(xz)$.* These fields are of a kind that has no analogue in dimension 3. Their generators are products of the surface generator $x$ with a transversal generator. For instance $\nu(z + xw) = \min(2N, 2N' + 5)$, because $2N \ne 2N' + 5$. The leading term comes from the curve when $N \le N' + 2$ and from the surface when $N \ge N' + 3$. A surface field for these fields must contain an element that mixes the surface and the transversal directions.

*The field $F^p(x)$.* It contains $x$, but its elements on the curve lie in $k((y^p))$ (Proposition 11.22.14, part 4). So no uniformizer of $k((y))$ is available on the curve. A surface field with the parameter $y^p$ has a value group of index at least $p$ in the value group of the curve, and the transversal parameters must be series in $y^p$.

*The fields with no $F^q$ and other pairs.* The method says nothing on the fields of finite index that contain no $F^q$. It also needs the pair to embed into the completion of the explicit surface of Section 11.18, with the transversal generators in $k((y))$. Other pairs of $\mathcal{C}(4, k)$ with the rational rank one, and the pairs of the cell 5 with the rational rank two, need a different surface or a different method.

So the new idea that dimension 4 asks for is a surface field that is not generated by $x^{q_1}$ and an element of the curve, together with an explicit description of its quadratic sequence and a uniform bound on the surface. In dimension 3 the analogous gap is part 3 of Problem 11.21.13.

### The open questions

**Problem 11.22.15 (the remaining fields in dimension four).** Let $(F, \nu)$ be a pair of Definition 11.22.1.

1. Let $p = 2$. Prove the statement of Definition 11.6.1 for $k(x^2, y^2, z, w)$ when $y^N\psi \notin k[[y^2]]$ or $y^{N'}\chi \notin k[[y^2]]$, and for $F^2(az + bw)$ when the image of $az + bw$ is not in $k[[y^2]]$.
2. Prove it for the fields $k(x^{q_1}, y^{q_2}, z^{q_3}, w^{q_4})$ that Corollaries 11.22.6 and 11.22.12 do not cover, for example $k(x, y^p, z^p, w^p) = F^p(x)$.
3. Prove it for $F^p(z + cx)$ with $c \in k^\times$, for $F^p(z + xw)$ and for $F^p(xz)$. More generally, prove $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$.
4. Prove it for the fields $M$ with $[F : M] < \infty$ that contain no $F^q$. Together with part 3 this is $\mathrm{MJ}(F, \nu)$.
5. Prove $\mathrm{MJ}_{\mathrm{top}}$ for other pairs of $\mathcal{C}(4, k)$ with the rational rank one, and for pairs of the cell 5 with the rational rank two.

This statement is not in Lean.

Status: open in this handbook. Theorem 11.22.11 and Corollaries 11.22.6 and 11.22.12 prove the cases that they state. Proposition 11.22.14 shows that the fields of parts 1 to 3 have no admissible system, except the fields $k(x^{q_1}, y^{q_2}, z^{q_3}, w^{q_4})$ of part 2 that contain $x$. By Lemma 11.20.2, part 3 is enough for local uniformization of $\nu$, but local uniformization of $\nu$ is already known (Corollary 11.22.6, part 1).

### Exercises

1. Let $(F, \nu)$ be a pair of Definition 11.22.1. Show that it lies in the cell 5 and is a pair of kernel K3, that Theorem 11.14.12 does not apply to it, and that the restriction of $\nu$ to $k(x, y, z)$ is a pair of Proposition 11.19.11.
2. In Example 11.22.13, part 2, check that $\mathbf{a}, \mathbf{b}_1, \mathbf{b}_2$ is a basis of $\mathbb{Z}^3$, write the unit vectors in this basis, and deduce $y^3 = s^3\zeta_1$, $z^3 = s^3\zeta_2$ and $w^3 = s^3(1 - \zeta_2)$. Show that $\phi_1, \phi_2 \in k[[S^3]]$.
3. Let $p = 2$. Show that the set of $(a, b) \in k^2$ for which the image of $az + bw$ lies in $k[[y^2]]$ is a $k$-subspace of $k^2$. Deduce that the image lies in $k[[y^2]]$ for all $(a, b)$, or for the points of at most one line $k^\times(a, b)$.
4. In Example 11.22.13, part 1, show that $J_{\{u_0\}}(f) = (z, w)T$ in the ring $T$, and that this ideal is not principal. Show that $u_0, u_1, z, w$ is a regular system of parameters of $T$, that $D = \{u_0, z, w\}$ is a normal crossings divisor of $T$, and that $J_D(f) = fT$.
5. Let $N = N'$, and let $h = z - w$. Show that Case 2 of the proof of Corollary 11.22.12 occurs for $h$ if and only if $y^N(\psi - \chi) \in k[[y^p]]$. Show that if $\psi_1 \ne \chi_1$ and $p \nmid N + 1$, then Case 1 occurs with $n_1 = N + 1$ and $g = 0$.

### What this section does not prove

- It does not prove $\mathrm{MJ}_{\mathrm{ins}}(F, \nu)$ or $\mathrm{MJ}(F, \nu)$ for any pair of $\mathcal{C}(4, k)$. It proves $\mathrm{MJ}_{\mathrm{top}}(F, \nu)$ for the pairs of Definition 11.22.1, and the statement of Definition 11.6.1 for the fields of Corollary 11.22.6, Theorem 11.22.11 and Corollary 11.22.12. The other fields of finite index, for example $F^p(z + cx)$, $F^p(z + xw)$, $F^p(xz)$ and $F^p(x)$, stay open (Problem 11.22.15).
- So Lemma 11.20.2 and Proposition 11.6.2 give nothing new for these pairs.
- It gives no new case of local uniformization, of kernel K3 or of Target T7. For the pairs of Definition 11.22.1 local uniformization is elementary (Corollary 11.22.6, part 1).
- It does not treat the fields $k(x^2, y^2, z, w)$ and $F^2(az + bw)$ for $p = 2$, except in Case 2 of Corollary 11.22.12 and in the remark on $p = 2$ after Proposition 11.22.14.
- It treats no pair of $\mathcal{C}(4, k)$ other than the pairs of Definition 11.22.1. Lemma 11.22.9 uses the explicit surface of Section 11.18, and Lemma 11.22.8 uses the explicit series in $k((y))$.
- It does not prove Theorem 11.19.7, Corollary 11.19.9, Lemma 11.19.6, Theorem 11.11.9, Lemma 11.11.5, Lemma 11.18.3, Lemma 11.18.5, Proposition 11.18.6, Lemma 11.20.5, Corollary 11.20.8, Lemma 11.21.4, Proposition 11.21.5 or Lemma 11.21.6. It uses them. Lemma 11.22.9 transfers the proofs of Section 11.21 to the new setting, and it does not prove them again.

### Status

- Proposition 11.22.2, Lemmas 11.22.3, 11.22.8, 11.22.9 and 11.22.10, Theorems 11.22.5 and 11.22.11, part 2 of Corollary 11.22.6 and Corollary 11.22.12 are results of this project, proved here in full. Result of this project, not in a journal. No outside referee has read this proof. Lemma 11.22.4, part 1 of Corollary 11.22.6 and Proposition 11.22.14 are elementary.
- Theorem 11.22.5 rests on Theorem 11.19.7, Corollary 11.19.9, Lemma 11.19.6 and Lemma 11.20.5, which are results of this project, and through Lemma 11.19.6 on Theorem 11.11.9, which is a result of this project, and on Lemma 11.11.5. Lemma 11.22.3 rests on Lemma 11.18.5, a result of this project. Theorem 11.22.11 also rests, through Lemma 11.22.9, on Lemmas 11.21.4 and 11.21.6 and on Proposition 11.21.5, which are results of this project. Proposition 11.22.2 and Proposition 11.22.14 quote facts on completions and the fundamental inequality from [Kuh-book].
- The lattice bases of Lemma 11.22.8 for six vectors $\mathbf{m}$, the identities and the bounds of Lemma 11.22.8, part 3, for the field $F^3(z + w)$ of Example 11.22.13, part 2, with five series over $\mathbb{F}_3$, the chain rule of Lemma 11.22.4, the computation of Example 11.22.13, part 1, for $p = 3, 5, 7$, and the derivatives in Proposition 11.22.14, part 3, were checked by a computer with sympy and with truncated power series. The identities are formal, so the check does not need the series to be transcendental. This check is part of this project. It is not an outside referee.
- Example 11.22.13 is an elementary computation, checked twice by hand: through Corollary 11.19.8 and Theorem 11.19.7, and by the direct computation in the coordinates of $R''$. This check is part of this project. It is not an outside referee.
- Problem 11.22.15 is open in this handbook.
- No referee check of this project has read this section yet.
- Nothing in this section is in Lean. The statement $\mathrm{MJ}(F, \nu)$ is the Prop `Singularity.MonomialJacobian`, $\mathrm{MJ}(n, k)$ is the Prop `Singularity.MonomialJacobianInDim`, the log Jacobian ideal is `Singularity.derivationIdeal`, and the Lean form of Proposition 11.6.2 is `Singularity.hasLocalUniformization_of_monomialJacobian`.

### Notes and references

- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Section 14, regular local rings, through Lemma 11.4.1 and in Lemmas 11.22.3 and 11.22.10, and Section 26, $[F : F^p] = p^n$, in Corollary 11.22.12.
- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956). Used: through the quadratic sequence of Lemma 11.11.1 and Lemma 11.11.5, in Lemmas 11.22.9 and 11.22.10.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the completion of $(K, \nu)$ and the infinite transcendence degree of $k((y))$ over $k(y)$, in Proposition 11.22.2, and the fundamental inequality for finite extensions of a complete field of rank one, in Proposition 11.22.14.
- [Tem13] M. Temkin, Inseparable local uniformization, J. Algebra 373 (2013). Mentioned: through Lemma 11.20.2 and Proposition 11.6.2, in Problem 11.22.15.
- [CP08] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic I, J. Algebra 320 (2008). Mentioned: local uniformization in dimension 3, in the introduction, as a contrast with dimension 4.
- [CP09] V. Cossart and O. Piltant, Resolution of singularities of threefolds in positive characteristic II, J. Algebra 321 (2009). Mentioned: as for [CP08].
- The use of several transversal parameters that are series in one uniformizer of a curve, and of a lattice basis to choose them, is a common device in the theory of local uniformization. We do not cite a source for the form used here, and we do not claim that the idea is new.
