---
title: The rational subfield by monomial transforms
nodes: []
sources: [Mat, KK05, KK09, Cut20, CP19, CJS20, Har, Ful93, Kap42, Kuh10]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The rational subfield by monomial transforms

When $G$ is not finitely generated, the last step of the proof of Theorem 5.1.1 needs the property M for the rational subfield $E' = k(x, W)$ of Lemma 5.5.6 (Corollary 5.9.4, part 2). Section 5.5 gets it from Proposition 5.5.8, and so from the toric chart of Propositions 3.47.5 and 3.47.7. Section 5.9 writes out the same chart again (Theorem 5.9.1). For an infinite chain the project knows no literature support for this chart (Section 5.1, the quoted input, item 7). This section does three things. First, it gives a referee report on Propositions 3.47.5 and 3.47.7 and on Theorem 5.9.1 (Remarks 5.13.1 and 5.13.2). Second, it compares M($E'$) with the published theorems on local uniformization (Lemma 5.13.3, Proposition 5.13.4 and Remark 5.13.5). Third, it gives a second proof of M($E'$) that does not use the toric chart (Theorem 5.13.11). The proof goes up the chain one level at a time. At each level one monomial transform of a regular local ring of dimension $m + 1$ makes the next key polynomial a monomial times a regular parameter (Theorem 5.13.10). The regularity of each transform comes from two published theorems on flat local homomorphisms (Lemma 5.13.7). The proof uses no box monomials, no relations of Lemma 3.46.10, no dimension formula and no subdivision of cones.

### The setting of the section

We use Setting RF (Definition 3.46.1). So $k$ is algebraically closed of characteristic $p > 0$, $E = K_0(y)$ with $K_0 = k(u_1, \dots, u_m)$, the valuation $\nu$ has rank one and the residue field $k$, and $\nu(u_1), \dots, \nu(u_m)$ are linearly independent over $\mathbb{Q}$. We write $\Gamma_0 = \bigoplus_i\mathbb{Z}\nu(u_i)$ and $L_0 = k[u_1^{\pm 1}, \dots, u_m^{\pm 1}]$. For $\gamma = \sum_in_i\nu(u_i) \in \Gamma_0$ we put $u^\gamma = \prod_iu_i^{n_i}$, so $\nu(u^\gamma) = \gamma$. An element of $L_0[y]$ is an element of $E$, and we write $\nu(f)$ for its value. In the situation of Lemma 5.5.6 we have $u_i = x_i$, $y = W$, $\Gamma_0 = \Gamma$ and $E = E'$.

**Setting C (the chain).** In Setting RF, let $Q_1, Q_2, \dots$ be an infinite sequence of monic polynomials in $L_0[y]$. Put $d_l = \deg Q_l$, $\gamma_l = \nu(Q_l)$, $\Gamma_l = \Gamma_{l - 1} + \mathbb{Z}\gamma_l$ and $e_l = (\Gamma_l : \Gamma_{l - 1})$. We assume these three properties.

- (P1) $d_1 = 1$, that is, $Q_1 = y - b_1$ with $b_1 \in L_0$.
- (P2) For each $l \ge 1$, $\gamma_l \notin \Gamma_{l - 1}$ and $e_l < \infty$.
- (P3) For each $l \ge 1$, $d_{l + 1} = e_ld_l$.

Status: a setting of this section.

Lean: not in Lean (tamnd/singularity-lean#580)

By (P2), $e_l \ge 2$, so $d_{l + 1} \ge 2^l$. Each $\Gamma_l$ is a finitely generated subgroup of $\mathbb{R}$ that contains $\Gamma_0$ with finite index, so it is free of rank $m$. The number $e_l$ is the order of $\gamma_l$ modulo $\Gamma_{l - 1}$.

### The referee report

**Remark 5.13.1 (referee report on Propositions 3.47.5 and 3.47.7).** We read Lemmas 3.47.3 and 3.47.4, Proposition 3.47.5, Lemma 3.47.6 and Proposition 3.47.7 line by line, given Section 3.46.

1. Lemma 3.47.3 (the lattice of the values) and Lemma 3.47.4 (the cone) are correct. Lemma 5.5.7 replaces the cited subdivision of Lemma 3.47.4 by a written proof.
2. Proposition 3.47.5, part 1. The ring $A = k[\xi, \zeta^{\pm 1}]$ maps into $\mathcal{O}_\nu$, and the image has the fraction field $E$, because the image contains $u_1, \dots, u_m$ and $Q_1$. This step is correct.
3. Proposition 3.47.5, part 2. The ideal $P = P_0$ is maximal with residue field $k$, because each residue $c_l$ is not $0$. The ring $A_P$ is regular, as the local ring of a polynomial ring at a rational point. The relations $h_l = \zeta_l - c_l - G_l$ lie in the kernel, and $G_l$ lies in the ideal of the $\xi_i$, so the change from the parameters of $A_P$ to the $\xi_i$, the $h_l$ and one $\zeta_n - c_n$ is unitriangular modulo the square of the maximal ideal. So the quotient by the $h_l$ is regular of dimension $m + 1$. The surjection onto $R$ has the kernel $0$, by the dimension formula [Har, Chapter I, Theorem 1.8A] for the finitely generated domain with the fraction field $E$. The parameter $t$ and the domination follow. Each step is correct.
4. Proposition 3.47.5, parts 3 and 4, and Lemma 3.47.6 are correct.
5. Proposition 3.47.7. The level $i$ with $d_{i + 1}$ larger than each degree exists, because $d_l \to \infty$. Property (R3) follows from the box expansion of Lemma 3.46.8 and the basis of the lattice. Property (R4) follows from the linearity of the exponent map $b$ and the choice of the finite set of differences. Each step is correct.
6. The inputs are Lemmas 3.46.8 to 3.46.10 and the maximality of each $\gamma_l$ in $S(d_l)$. For the chain of Lemma 5.5.6 the maximality is Lemma 5.5.6, part 3.
7. We tried to build a counterexample. We looked for a residue $c_l = 0$, for a fraction field smaller than $E$, and for a nonzero kernel of the surjection onto $R$. A residue $c_l = 0$ is not possible, because the value of $Q_l^{e_l}/M_l$ is $0$. The other two need a failure of the dimension formula, and this formula is a published theorem whose hypotheses hold. We computed the first three values of the chain for $m = 1$, $\Gamma = \mathbb{Z}$, $G^* = \mathbb{Z}[1/3]$ and $p = 2$ (Example 5.13.12), and they agree with the values that the proofs use. We did not compute an example with $m = 2$. We found no counterexample. Theorem 5.13.11 proves the conclusion M($E$) again by another method, so a counterexample to this conclusion would also refute Theorem 5.13.11.

Status: a referee report inside the project. It found no false step and no gap, given Section 3.46 and the cited theorems. The reader of this report is not independent of the project.

Lean: not in Lean (tamnd/singularity-lean#580)

**Remark 5.13.2 (referee report on Theorem 5.9.1).** We read the seven steps of the proof of Theorem 5.9.1.

1. Step 1. The degree bound exists because $e_l \ge 2$. The four kinds of elements of $S$ are $\ge 0$, by Lemma 3.46.9, part (iv), Lemma 3.46.10 and the choice of the least exponents. Correct.
2. Step 2. The basis of $\mathbb{Z}^{m + n}$ comes from the split exact sequence of Lemma 3.47.3 and the basis of Lemma 3.48.5. Correct.
3. Step 3. The ring $\mathcal{A}$ maps into $\mathcal{O}_\nu$, and $\mathfrak{p}$ is maximal with $\mathcal{A}/\mathfrak{p} = k$. Correct.
4. Step 4. Since $G_l \in (\xi_1, \dots, \xi_m)\mathcal{A}$, the element $G_l$ is a $k$-linear combination of the $\xi_i$ modulo $\mathfrak{n}^2$, so the change of parameters is unitriangular. Correct.
5. Step 5. The fraction field of $A_0$ is $E'$, because it contains $x_1, \dots, x_m$ and $Q_1(W)$. The dimension formula gives $\dim A = m + 1$, and a nonzero prime kernel would give $\dim S_1 \ge m + 2$. Correct.
6. Steps 6 and 7. The bracket is a unit, because each exponent difference has a value in $S \setminus \{0\}$, and the order follows because the $h_i$ are a basis. Correct.

Theorem 5.9.1 has the same relations, parameters and count of dimensions as Proposition 3.47.5. So the two proofs stand or fall together, as Remark 5.9.5 says.

Status: a referee report inside the project. It found no false step and no gap.

Lean: not in Lean (tamnd/singularity-lean#580)

### The published theorems and the property M

**Lemma 5.13.3 (the field is not Abhyankar).** In Setting C, let $E_0 \subseteq E$ be a subfield that contains $k$.

1. The value group $\Gamma = \nu(E^\times)$ is $\bigcup_l\Gamma_l$, its rational rank is $m$, and it is not finitely generated. The field $E$ has the transcendence degree $m + 1$ over $k$, and its residue field is $k$. So $\nu$ is not an Abhyankar valuation of $E/k$: the Abhyankar inequality $m + 0 \le m + 1$ is strict.
2. If $E$ lies in the completion of $E_0$, then $\nu$ is not an Abhyankar valuation of $E_0/k$.

Status: elementary. It uses Volume 3, Corollary 2.2.4, and Theorem 5.13.10, part 2, below. We give the proof.

Lean: not in Lean (tamnd/singularity-lean#580)

*Proof.* (1) Each $f \in L_0[y] \setminus \{0\}$ has a value in some $\Gamma_n$, by Theorem 5.13.10, part 2, and $E$ is the fraction field of $L_0[y]$. So $\Gamma = \bigcup_l\Gamma_l$. Each $\Gamma_l$ has rank $m$, so $\Gamma \subseteq \mathbb{Q}\Gamma_0$ has rational rank $m$. The chain of the $\Gamma_l$ increases strictly, by (P2), so $\Gamma$ is not finitely generated: a finite set of generators would lie in one $\Gamma_l$. An Abhyankar valuation has a finitely generated value group (Volume 3, Corollary 2.2.4). So $\nu$ is not Abhyankar on $E$. (2) Let $z \in E^\times$. Since $z$ is a limit of elements of $E_0$, there is $z_0 \in E_0$ with $\nu(z - z_0) > \nu(z)$, and then $\nu(z_0) = \nu(z)$. So $\nu(E_0^\times) = \Gamma$, which is not finitely generated. The field $E_0$ is a subfield of a finitely generated field over $k$, so it is finitely generated over $k$. Volume 3, Corollary 2.2.4, again shows that $\nu$ is not Abhyankar on $E_0$. $\square$

So the published theorems on Abhyankar valuations do not apply to $E'$. [KK05, Theorem 1.1] (Volume 5, Theorem 2.2.1) assumes an Abhyankar valuation with a separable residue field extension. [Cut20] assumes an Abhyankar valuation and no separability. [KK09, Theorem 1.5] assumes that the function field lies in the completion of a subfunction field on which the place is Abhyankar, and part 2 excludes this for $E'$. Proposition 5.13.4 gives M($E'$) for $m \le 2$ from the literature, through Section 3.48.

**Proposition 5.13.4 (the cases $m \le 2$).** In Setting RF with $m \le 2$, M($E$) holds.

Status: a result of this project, from Theorem 3.48.7, with its cited input [CP19, Theorem 1.1] and [CJS20, Corollary 0.4]. It needs no chain.

Lean: not in Lean (tamnd/singularity-lean#580)

*Proof.* Theorem 3.48.7 has these hypotheses: $k$ is a field, $(E, \nu)$ is a valued function field over $k$, and $\operatorname{trdeg}_kE \le 3$; the rank of $\nu$ is arbitrary. Here $\operatorname{trdeg}_kE = m + 1 \le 3$. So Theorem 3.48.7 gives M($E$). $\square$

For $m \ge 3$ the field $E'$ has transcendence degree at least $4$. We know no published theorem that gives local uniformization or M for it. Theorem 5.13.11 below covers each $m$.

**Remark 5.13.5 (what M asks beyond local uniformization).** Local uniformization asks, for a finite set $Z \subseteq \mathcal{O}_\nu$, for one regular local ring essentially of finite type over $k$ that contains $Z$ and is dominated by $\nu$ (Lemma 3.45.6). The property M (Definition 3.47.1) asks for more, in three points.

1. Monomials. The elements of a finite set $\Sigma \subseteq E^\times$ must be monomials in one part $D$ of a regular system of parameters, up to units. So the product of the elements of $\Sigma$ defines a divisor with normal crossings at the center. This is a form of embedded local uniformization.
2. Order. $\Sigma$ must be totally ordered by divisibility.
3. Later states. The new state must contain a given state $(A_0, D_0)$, and the elements of $D_0$ must stay monomials.

Point 3 follows from points 1 and 2 by Lemma 5.9.3, applied to a larger finite set. Point 2 follows from point 1 by one toric step (Lemma 3.48.6). So the core of M beyond local uniformization is point 1, the simultaneous monomialization of finitely many elements with respect to one regular system of parameters. Section 3.45 needs M and not only local uniformization, because M goes up inside the henselization (Lemma 3.45.8), and the proof of Theorem 5.1.1 uses this step. Theorem 5.13.10 proves point 1 for $E'$, and it proves point 2 in the same chart. Theorem 5.13.11 then gives M($E'$).

Status: a comparison of definitions inside the project.

Lean: not in Lean (tamnd/singularity-lean#580)

### The values of the chain

**Lemma 5.13.6 (the values of the chain of Lemma 5.5.6).** In the situation of Lemma 5.5.6, put $\gamma_l = \nu(Q_l(W))$ and $e_l = (H_l : H_{l - 1})$. Then for each $l \ge 1$
$$\gamma_{l + 1} = e_l\gamma_l + a_{j_{l + 1}} - a_{j_l}.$$
In particular $\gamma_{l + 1} > e_l\gamma_l$.

Status: a result of this project. It is a short consequence of the proof of Lemma 5.5.6. The proof is new, and it is not yet in a journal.

Lean: not in Lean (tamnd/singularity-lean#580)

*Proof.* Let $\mathcal{G}_l$ be the Galois group of $K_{H_{l - 1}}$ over $k(x)$. By the proof of Lemma 5.5.6, part 2, $\gamma_l = a_{j_l} + \sum_{\sigma \in \mathcal{G}_l, \sigma \ne 1}a_{i_\sigma}$, where $i_\sigma$ is the least $i < j_l$ with $\chi_\sigma(a_i) \ne 1$. The fields $k(x) \subseteq K_{H_{l - 1}} \subseteq K_{H_l}$ are Galois over $k(x)$, by fact (α) of that proof. So the restriction $\mathcal{G}_{l + 1} \to \mathcal{G}_l$ is surjective, and its kernel has $[K_{H_l} : K_{H_{l - 1}}] = e_l$ elements, by the degrees in (α). The character of $\tau \in \mathcal{G}_{l + 1}$ restricts to the character of its image $\sigma$ on $H_{l - 1}$. Let $\tau \ne 1$ with image $\sigma$. If $\sigma \ne 1$, then $\chi_\tau(a_i) = \chi_\sigma(a_i)$ for $i < j_l$, and some such $i$ has $\chi_\sigma(a_i) \ne 1$. So $i_\tau = i_\sigma$. If $\sigma = 1$, then $\chi_\tau(a_i) = 1$ for each $i < j_l$. The character $\chi_\tau$ is not trivial (fact (β)), and $H_l = H_{l - 1} + \mathbb{Z}a_{j_l}$, so $\chi_\tau(a_{j_l}) \ne 1$, and $i_\tau = j_l < j_{l + 1}$. Each $\sigma \ne 1$ has $e_l$ preimages, and $\sigma = 1$ has $e_l - 1$ preimages $\tau \ne 1$. So
$$\gamma_{l + 1} = a_{j_{l + 1}} + e_l\sum_{\sigma \ne 1}a_{i_\sigma} + (e_l - 1)a_{j_l} = a_{j_{l + 1}} + e_l(\gamma_l - a_{j_l}) + (e_l - 1)a_{j_l},$$
which is the formula. Since $j_{l + 1} > j_l$ and the $a_i$ increase strictly, $\gamma_{l + 1} > e_l\gamma_l$. $\square$

For each admissible sequence, Lemma 3.46.9, part (iv), with the maximality of $\gamma_{l + 1}$ gives the inequality $\gamma_{l + 1} > e_l\gamma_l$. The proof of Theorem 5.13.10 gets it in a third way, from (P2) alone.

### The monomial transform

**Lemma 5.13.7 (a monomial transform).** Let $F$ be a function field over $k$ of transcendence degree $m + 1$. Let $R \subseteq F$ be a regular local ring, essentially of finite type over $k$, with the residue field $k$, the fraction field $F$ and a regular system of parameters $\eta_1, \dots, \eta_{m + 1}$. For $a \in \mathbb{Z}^{m + 1}$ put $\eta^a = \prod_i\eta_i^{a_i}$. Let $w_1, \dots, w_m, r$ be a basis of $\mathbb{Z}^{m + 1}$, and put $z'_q = \eta^{w_q}$ and $s = \eta^r$. Write $\eta_i = z'^{B_i}s^{\theta_i}$ with $B_i \in \mathbb{Z}^m$ and $\theta_i \in \mathbb{Z}$, and assume that $B_i \in \mathbb{N}^m \setminus \{0\}$ for each $i$. Let $c \in k^\times$. Put $R_1 = R[z'_1, \dots, z'_m, s, s^{-1}] \subseteq F$ and $\mathfrak{n} = (\mathfrak{m}_R, z'_1, \dots, z'_m, s - c)R_1$.

1. $\mathfrak{n}$ is a maximal ideal of $R_1$ with $R_1/\mathfrak{n} = k$. The ring $R' = (R_1)_{\mathfrak{n}}$ is a regular local ring of dimension $m + 1$, essentially of finite type over $k$, with the fraction field $F$ and the regular system of parameters $z'_1, \dots, z'_m, s - c$. Also $R \subseteq R'$, and $\mathfrak{m}_RR' \subseteq (z'_1, \dots, z'_m)R'$.
2. Let $\nu$ be a valuation of $F$ that dominates $R$, with $\nu(z'_q) > 0$ for each $q$, $\nu(s) = 0$, and the residue of $s$ equal to $c$. Then $\nu$ dominates $R'$.

Status: a result of this project. It is a special case of Steps 2 to 4 of the proof of Lemma 3.48.6. The proof below is a second proof, by flatness: it uses [Mat, Theorems 14.4, 15.1, 17.8, 23.1 and 23.7] and no dimension formula. The proof is not yet in a journal.

Lean: `Singularity.T2MonomialTransform.monomialTransform` (tamnd/singularity-lean#675), in the form with a valuation as in part 2, by a second proof that uses flatness only for a polynomial extension (Section 5.17, Theorem 5.17.6)

*Proof.* Step 1: the base ring. The $\eta_i$ are algebraically independent over $k$. Indeed, $\operatorname{gr}_{\mathfrak{m}_R}(R)$ is the polynomial ring over $k$ in the classes of the $\eta_i$ [Mat, Theorem 14.4]. If $\Phi(\eta) = 0$ for a nonzero polynomial $\Phi$ with the homogeneous part $\Phi_d$ of least degree $d$, then $\Phi_d(\eta) \in \mathfrak{m}_R^{d + 1}$, so the class of $\Phi_d(\eta)$ in $\mathfrak{m}_R^d/\mathfrak{m}_R^{d + 1}$ is $0$, which is false. Let $P_0 = k[\eta]_{(\eta)}$, a regular local ring of dimension $m + 1$. A polynomial in $\eta$ with a nonzero constant term is a unit of $R$, so $P_0 \subseteq R$, and $P_0 \to R$ is a local homomorphism.

Step 2: flatness. The ring $R$ is regular, so it is Cohen-Macaulay [Mat, Theorem 17.8]. We have $\dim R = m + 1 = \dim P_0 + \dim R/\eta R$, because $R/\eta R = k$. So $R$ is flat over $P_0$ [Mat, Theorem 23.1].

Step 3: the ring $C$. Let $B_0 = k[z'_1, \dots, z'_m, s, s^{-1}]$. The matrix with the rows $w_1, \dots, w_m, r$ is invertible over $\mathbb{Z}$, so $k[z'^{\pm 1}, s^{\pm 1}] = k[\eta^{\pm 1}]$, and $z'_1, \dots, z'_m, s$ are algebraically independent over $k$. Each $\eta_i = z'^{B_i}s^{\theta_i}$ lies in $B_0$, because $B_i \in \mathbb{N}^m$. Let $\mathfrak{q} = (z'_1, \dots, z'_m, s - c)B_0$, a maximal ideal with $B_0/\mathfrak{q} = k$, because $c \ne 0$. Each $\eta_i$ lies in $\mathfrak{q}$, because $B_i \ne 0$. So $\mathfrak{q} \cap k[\eta] = (\eta)$, and $P_0 \to (B_0)_{\mathfrak{q}}$ is a local homomorphism. The ring $(B_0)_{\mathfrak{q}}$ is regular of dimension $m + 1$, with the regular system of parameters $z', s - c$, and it lies in $k(\eta) = \operatorname{Frac}P_0$. Let $C = R \otimes_{P_0}(B_0)_{\mathfrak{q}}$. Since $R$ is flat over $P_0$, the map $C \to R \otimes_{P_0}k(\eta)$ is injective. The ring $R \otimes_{P_0}k(\eta)$ is the localization of $R$ at $P_0 \setminus \{0\}$, a subring of $F$. So $C$ is the subring of $F$ generated by $R$ and $(B_0)_{\mathfrak{q}}$, that is, the localization of $R_1$ at the image of $B_0 \setminus \mathfrak{q}$.

Step 4: the fiber. We have $C/\mathfrak{q}C = R \otimes_{P_0}((B_0)_{\mathfrak{q}}/\mathfrak{q}) = R \otimes_{P_0}k$, where $P_0 \to k$ is the residue map, because $\mathfrak{q} \cap P_0$ is the maximal ideal of $P_0$. So $C/\mathfrak{q}C = R/\eta R = k$. So $\mathfrak{q}C$ is a maximal ideal of $C$. It contains $\mathfrak{m}_RC = \eta C$. Its contraction to $R_1$ contains $\mathfrak{n}$, and $R_1/\mathfrak{n}$ is generated over $R/\mathfrak{m}_R = k$ by the images of $z'_q$ and $s^{\pm 1}$, which are $0$ and $c^{\pm 1}$. So $R_1/\mathfrak{n} = k$, $\mathfrak{n}$ is maximal, and $\mathfrak{n} = \mathfrak{q}C \cap R_1$. So $R' = (R_1)_{\mathfrak{n}} = C_{\mathfrak{q}C}$.

Step 5: regularity. The ring $C$ is flat over $(B_0)_{\mathfrak{q}}$, as a base change of the flat map $P_0 \to R$, and $R'$ is a localization of $C$. So $(B_0)_{\mathfrak{q}} \to R'$ is a flat local homomorphism. Its fiber is $R'/\mathfrak{q}R' = (C/\mathfrak{q}C)_{\mathfrak{q}C} = k$, a regular ring. So $R'$ is regular [Mat, Theorem 23.7], of dimension $\dim(B_0)_{\mathfrak{q}} + 0 = m + 1$ [Mat, Theorem 15.1]. The maximal ideal of $R'$ is $\mathfrak{q}R'$, which is generated by the $m + 1$ elements $z', s - c$. So they form a regular system of parameters. The ring $R'$ is a localization of $R_1$, which is finitely generated over $R$, so $R'$ is essentially of finite type over $k$. We have $R \subseteq R_1 \subseteq R' \subseteq F$, so the fraction field of $R'$ is $F$. Each $\eta_i = z'^{B_i}s^{\theta_i}$ with $B_i \ne 0$ lies in $(z')R'$, so $\mathfrak{m}_RR' \subseteq (z')R'$. This proves part 1.

(2) The generators of $R_1$ over $R$ have values $\ge 0$, so $\nu \ge 0$ on $R_1$. The set $\mathfrak{p} = \{a \in R_1 : \nu(a) > 0\}$ is a prime ideal of $R_1$, and it does not contain $1$. It contains $\mathfrak{m}_R$, because $\nu$ dominates $R$, the $z'_q$, and $s - c$, because the residue of $s$ is $c$. So $\mathfrak{p} \supseteq \mathfrak{n}$, and $\mathfrak{p} = \mathfrak{n}$ since $\mathfrak{n}$ is maximal. So the elements of $R_1 \setminus \mathfrak{n}$ have the value $0$, $\nu \ge 0$ on $R'$, and $\nu > 0$ on $\mathfrak{n}R' = \mathfrak{m}_{R'}$. $\square$

### Charts along the chain

**Lemma 5.13.8 (two sources of chains).** The following sequences satisfy Setting C.

1. The sequence $Q_1, Q_2, \dots$ of Lemma 5.5.6, for $E = E'$, $u_i = x_i$ and $y = W$. Here $\Gamma_l = H_l$.
2. Each infinite admissible sequence in $L_0[y]$ (Definition 3.46.7) in Setting RF. In case (a) of Theorem 3.47.2 such a sequence exists, by Theorem 3.46.15 and Lemma 3.46.12.

Status: a result of this project, from Lemma 5.5.6 and Section 3.46. We give the proof.

Lean: not in Lean (tamnd/singularity-lean#580)

*Proof.* (1) By Lemma 5.5.6, part 2, $Q_l \in L_0[y]$ is monic of degree $(H_{l - 1} : \Gamma)$. For $l = 1$ this is $1$, and $b_1 = W_{(j_1 - 1)}$ lies in $L_0$, because $a_i \in \Gamma$ for $i < j_1$. Part 3 of Lemma 5.5.6 gives $\Gamma_l = H_l$, and $\gamma_l - a_{j_l} \in H_{l - 1}$ with $a_{j_l} \notin H_{l - 1}$, so $\gamma_l \notin \Gamma_{l - 1}$. The index $e_l = (H_l : H_{l - 1})$ is finite because $G \subseteq \mathbb{Q}\Gamma$, and $d_{l + 1} = (H_l : \Gamma) = e_ld_l$. (2) Definition 3.46.7 gives (P1), (P3) and $e_l < \infty$, and Lemma 3.46.9, part (iii), gives $\gamma_l \notin \Gamma_{l - 1}$. In case (a), Theorem 3.46.15 gives an infinite admissible sequence, and Lemma 3.46.12 lets us take it in $L_0[y]$. $\square$

The proofs below use only (P1) to (P3). They do not use that $\gamma_l$ is the largest value in its degree.

**Definition 5.13.9 (a chart of level $n$).** In Setting C, let $n \ge 0$, let $Z \subseteq L_0[y] \setminus \{0\}$ be a finite set of polynomials of degree $< d_{n + 1}$, and let $S \subseteq \Gamma_n$ be a finite set of elements $\ge 0$. A *chart of level $n$ for $(Z, S)$* is a triple $(R, z, t)$ with $z = (z_1, \dots, z_m)$ and these properties.

- (C1) $R \subseteq E$ is a regular local ring, essentially of finite type over $k$, with the residue field $k$ and the fraction field $E$, dominated by $\nu$, and $(z_1, \dots, z_m, t)$ is a regular system of parameters of $R$.
- (C2) $\nu(z_1), \dots, \nu(z_m)$ is a basis of $\Gamma_n$.
- (C3) $Q_{n + 1} = z^\beta vt$ with $\beta \in \mathbb{Z}^m$ and $v \in R^\times$.
- (C4) Each $f \in Z$ is $f = z^{b(f)}v_f$ with $b(f) \in \mathbb{Z}^m$ and $v_f \in R^\times$, and $S \subseteq \mathbb{N}\nu(z_1) + \cdots + \mathbb{N}\nu(z_m)$.

Status: a definition of this section.

Lean: not in Lean (tamnd/singularity-lean#580)

Units of $R$ have the value $0$, because $\nu$ dominates $R$. So (C2) and (C4) give $\nu(f) = \sum_ib(f)_i\nu(z_i) \in \Gamma_n$, and $b(f)$ is the vector of the coordinates of $\nu(f)$ in the basis $\nu(z)$.

**Theorem 5.13.10 (charts at each level).** In Setting C, let $n \ge 0$.

1. For each finite set $Z \subseteq L_0[y] \setminus \{0\}$ of polynomials of degree $< d_{n + 1}$ and each finite set $S \subseteq \Gamma_n$ of elements $\ge 0$, there is a chart of level $n$ for $(Z, S)$.
2. Each $f \in L_0[y] \setminus \{0\}$ of degree $< d_{n + 1}$ has $\nu(f) \in \Gamma_n$.

Status: a result of this project. The proof is new, and it is not yet in a journal. It uses Lemma 3.48.5, which is known (Volume 5, Lemma 2.1.4), and Lemma 5.13.7, with its cited input [Mat]. It does not use Section 3.47, Lemmas 3.46.8 and 3.46.10, Theorem 5.9.1 or [Har]. The text had no check by a reader of the project who did not write it, and no outside expert has read it.

Lean: not in Lean (tamnd/singularity-lean#580)

*Proof.* Part 2 follows from part 1 for $Z = \{f\}$ and $S = \emptyset$, by the remark after Definition 5.13.9. We prove part 1 by induction on $n$.

The level $0$. Here $d_1 = 1$, so $Z \subseteq L_0 \setminus \{0\}$. Write $f \in Z$ as $f = \sum_ac_au^a$ with $c_a \in k^\times$. The values $\nu(u^a)$ are pairwise different, so there is one exponent $a_0(f)$ of least value. Let
$$S_0 = S \cup \{\nu(u^a) - \nu(u^{a_0(f)}) : f \in Z,\ a \text{ an exponent of } f\}.$$
Its elements are $\ge 0$ and lie in $\Gamma_0$. Lemma 3.48.5 gives a basis $h_1, \dots, h_m$ of $\Gamma_0$ with each $h_i > 0$ and $S_0 \subseteq \sum_i\mathbb{N}h_i$. Put $z_i = u^{h_i}$. The change from $\nu(u)$ to $h$ is invertible over $\mathbb{Z}$, so $k[z^{\pm 1}] = L_0$ and $k(z) = K_0$. By (P1), $Q_1 = y - b_1$ with $b_1 \in L_0$. Choose $g \in \Gamma_0$ with $g < \gamma_1$, and put $t = (y - b_1)u^{-g}$. Then $k(z, t) = K_0(y) = E$, so $z_1, \dots, z_m, t$ are algebraically independent over $k$. Let $R = k[z, t]_{(z, t)}$, a regular local ring of dimension $m + 1$ with the residue field $k$, the fraction field $E$ and the regular system of parameters $(z, t)$. The values $\nu(z_i) = h_i$ and $\nu(t) = \gamma_1 - g$ are $> 0$, so $\nu \ge 0$ on $k[z, t]$ and $\nu > 0$ on $(z, t)$, and $\nu$ dominates $R$. This gives (C1) and (C2). Write $g = \sum_i\beta_ih_i$. Then $Q_1 = z^\beta t$, which is (C3) with $v = 1$. For $f \in Z$,
$$f = c_{a_0}u^{a_0}\Big(1 + \sum_{a \ne a_0}\frac{c_a}{c_{a_0}}u^{a - a_0}\Big),$$
and each $u^{a - a_0}$ with $a \ne a_0$ is $z^\lambda$ with $\lambda \in \mathbb{N}^m \setminus \{0\}$, because its value is in $S_0 \setminus \{0\}$. So the bracket is a unit of $R$, and $u^{a_0} = z^{b(f)}$ for the coordinates $b(f)$ of $\nu(u^{a_0})$ in the basis $h$. This gives (C4).

The step from $n$ to $n + 1$. Let $Z$ be a finite set of nonzero polynomials of degree $< d_{n + 2}$, and let $S \subseteq \Gamma_{n + 1}$ be a finite set of elements $\ge 0$. Write $Q = Q_{n + 1}$, $d = d_{n + 1}$, $e = e_{n + 1}$ and $\gamma = \gamma_{n + 1}$, so $d_{n + 2} = ed$ by (P3).

(a) The expansions. Division with remainder by the monic polynomial $Q \in L_0[y]$ writes each $f \in Z$ as $f = \sum_{j < e}f_jQ^j$ with $f_j \in L_0[y]$ and $\deg f_j < d$. The polynomial $Q_{n + 2} - Q^e$ has degree $< ed$, because both terms are monic of degree $ed$. So $Q_{n + 2} - Q^e = \sum_{j < e}g_jQ^j$ with $g_j \in L_0[y]$ and $\deg g_j < d$. Let $Z^\flat$ be the set of the nonzero $f_j$ and $g_j$. By the induction hypothesis there is a chart $(R, z, t)$ of level $n$ for $(Z^\flat, \emptyset)$. So $Q = z^\beta vt$, and $h = z^{b(h)}v_h$ for $h \in Z^\flat$, with $\nu(h) \in \Gamma_n$.

(b) The values. For nonzero $h_j$ of degree $< d$, the values $\nu(h_jQ^j) = \nu(h_j) + j\gamma$ with $0 \le j < e$ lie in pairwise different classes modulo $\Gamma_n$, because $e$ is the order of $\gamma$ modulo $\Gamma_n$. So the value of $\sum_jh_jQ^j$ is the least of these values, it lies in $\Gamma_{n + 1}$, and exactly one $j$ gives it. If $Q_{n + 2} = Q^e$, then $\gamma_{n + 2} = e\gamma \in \Gamma_{n + 1}$, which (P2) excludes. So we can apply this to $\sum_jg_jQ^j = Q_{n + 2} - Q^e \ne 0$, with the value $\mu \in \Gamma_{n + 1}$. If $\mu \ne e\gamma$, then $\gamma_{n + 2} = \nu(Q^e + (Q_{n + 2} - Q^e)) = \min(e\gamma, \mu) \in \Gamma_{n + 1}$, which (P2) excludes. So $\mu = e\gamma$. This class modulo $\Gamma_n$ is $0$, so the index at the minimum is $j = 0$: $g_0 \ne 0$, $\nu(g_0) = e\gamma$, and $\nu(g_j) + j\gamma > e\gamma$ for each $j \ge 1$ with $g_j \ne 0$. Also $\gamma_{n + 2} \ge e\gamma$, and equality is excluded by (P2), so $\gamma_{n + 2} > e\gamma$. For $f \in Z$, let $j_0(f)$ be the index at the minimum of $\nu(f_jQ^j)$. Then $\nu(f) = \nu(f_{j_0})+ j_0\gamma \in \Gamma_{n + 1}$.

(c) The lattice. Put $\eta = (z_1, \dots, z_m, t)$ and $\varphi(a) = \nu(\eta^a)$ for $a \in \mathbb{Z}^{m + 1}$. Since $\nu(t) = \gamma - \sum_i\beta_i\nu(z_i)$, the image of $\varphi$ is $\Gamma_n + \mathbb{Z}\gamma = \Gamma_{n + 1}$, and $e$ is the order of $\nu(t)$ modulo $\Gamma_n$. Write $e\nu(t) = \sum_i\beta'_i\nu(z_i)$ with $\beta' \in \mathbb{Z}^m$, and put $r = (-\beta', e)$. If $\varphi(a) = 0$, then $a_{m + 1}\nu(t) \in \Gamma_n$, so $a_{m + 1} = ek$ for an integer $k$, and $a - kr$ has the last coordinate $0$ and the value $0$, so $a = kr$ by (C2). So the kernel of $\varphi$ is $\mathbb{Z}r$. Let $S'$ be the union of $S$ and of these elements of $\Gamma_{n + 1}$:

- $\nu(z_1), \dots, \nu(z_m)$ and $\nu(t)$;
- $\nu(g_j) + j\gamma - e\gamma$ for $1 \le j < e$ with $g_j \ne 0$;
- $\nu(f_j) + j\gamma - \nu(f)$ for $f \in Z$ and $j \ne j_0(f)$ with $f_j \ne 0$.

By (b) all these elements are $> 0$. Lemma 3.48.5 gives a basis $h'_1, \dots, h'_m$ of $\Gamma_{n + 1}$ with each $h'_q > 0$ and $S' \subseteq \sum_q\mathbb{N}h'_q$. Choose $w_q \in \mathbb{Z}^{m + 1}$ with $\varphi(w_q) = h'_q$. Since $\varphi$ induces an isomorphism $\mathbb{Z}^{m + 1}/\mathbb{Z}r \to \Gamma_{n + 1}$, the vectors $w_1, \dots, w_m, r$ form a basis of $\mathbb{Z}^{m + 1}$. Write $a = \sum_qc_q(a)w_q + \theta(a)r$. Then $\varphi(a) = \sum_qc_q(a)h'_q$, so $c(a)$ is the vector of the coordinates of $\varphi(a)$ in the basis $h'$. If $\varphi(a) \in S'$ and $\varphi(a) > 0$, then $c(a) \in \mathbb{N}^m \setminus \{0\}$.

(d) The new ring. Put $z'_q = \eta^{w_q}$ and $s = \eta^r = t^ez^{-\beta'}$. Then $\nu(z'_q) = h'_q > 0$ and $\nu(s) = 0$. Let $c \in k^\times$ be the residue of $s$. Each $\eta_i = z'^{c(\varepsilon_i)}s^{\theta(\varepsilon_i)}$, where $\varepsilon_i$ is the unit vector, and $c(\varepsilon_i) \in \mathbb{N}^m \setminus \{0\}$, because $\varphi(\varepsilon_i) = \nu(\eta_i)$ lies in $S'$ and is $> 0$. Lemma 5.13.7 gives the regular local ring $R'$, essentially of finite type over $k$, with the residue field $k$, the fraction field $E$, the regular system of parameters $z', s - c$, dominated by $\nu$, with $R \subseteq R'$ and $\mathfrak{m}_RR' \subseteq (z')R'$. For $a \in \mathbb{Z}^{m + 1}$ with $\varphi(a) \in S'$ and $\varphi(a) > 0$ we have $\eta^a = z'^{c(a)}s^{\theta(a)} \in (z')R'$, because $s$ is a unit of $R'$.

(e) The next key polynomial. By (b), $\nu(g_0) = e\gamma = e\sum_i\beta_i\nu(z_i) + e\nu(t) = \nu(z^{e\beta + \beta'})$, so $b(g_0) = e\beta + \beta'$, and $z^{e\beta}t^e = z^{b(g_0)}s$. So
$$Q_{n + 2} = Q^e + \sum_{j < e}g_jQ^j = z^{b(g_0)}\Psi, \qquad \Psi = v^es + v_{g_0} + \sum_{1 \le j < e,\ g_j \ne 0}\eta^{a_j}v_{g_j}v^j,$$
with $a_j = (b(g_j) + j\beta - b(g_0), j)$. Here $\varphi(a_j) = \nu(g_j) + j\gamma - e\gamma$ lies in $S'$ and is $> 0$, so $\eta^{a_j} \in (z')R'$. So $\Psi \in R'$. The units $v$ and $v_{g_0}$ of $R$ are congruent to their residues $v(0), v_{g_0}(0) \in k^\times$ modulo $\mathfrak{m}_R$, and $\mathfrak{m}_RR' \subseteq (z')R'$. So $\Psi \equiv v(0)^es + v_{g_0}(0)$ modulo $(z')R'$. The value $\nu(\Psi) = \gamma_{n + 2} - e\gamma$ is $> 0$ by (b), so $\Psi \in \mathfrak{m}_{R'}$, and since $s \equiv c$ modulo $\mathfrak{m}_{R'}$ we get $v(0)^ec + v_{g_0}(0) = 0$. So $\Psi \equiv v(0)^e(s - c)$ modulo $(z')R'$, and $(z', \Psi) = (z', s - c) = \mathfrak{m}_{R'}$. Put $t' = \Psi$. Then $(z'_1, \dots, z'_m, t')$ is a regular system of parameters of $R'$. Each $z_i = \eta_i$ is $z'^{c(\varepsilon_i)}s^{\theta(\varepsilon_i)}$, so $z^{b(g_0)} = z'^{\beta^+}s^{\theta^+}$ with $\beta^+ \in \mathbb{Z}^m$ and $\theta^+ \in \mathbb{Z}$. So $Q_{n + 2} = z'^{\beta^+}s^{\theta^+}t'$, and $s^{\theta^+}$ is a unit of $R'$.

(f) The polynomials of $Z$. Let $f \in Z$ and $j_0 = j_0(f)$. With $a'_j = (b(f_j) + j\beta, j)$,
$$f = \sum_{j < e,\ f_j \ne 0}\eta^{a'_j}v_{f_j}v^j = \eta^{a'_{j_0}}v_{f_{j_0}}v^{j_0}\Big(1 + \sum_{j \ne j_0}\eta^{a'_j - a'_{j_0}}\frac{v_{f_j}v^j}{v_{f_{j_0}}v^{j_0}}\Big).$$
Each $\varphi(a'_j - a'_{j_0}) = \nu(f_j) + j\gamma - \nu(f)$ lies in $S'$ and is $> 0$, so the bracket is $1$ plus an element of $(z')R'$, a unit of $R'$. Also $\eta^{a'_{j_0}} = z'^{c(a'_{j_0})}s^{\theta(a'_{j_0})}$. So $f = z'^{b'(f)}v'_f$ with $b'(f) = c(a'_{j_0}) \in \mathbb{Z}^m$ and $v'_f \in R'^\times$.

(g) The conclusion. $(R', z', t')$ has (C1) by (d) and (e), (C2) because $h'$ is a basis of $\Gamma_{n + 1}$, (C3) by (e) for $Q_{n + 2}$, and (C4) by (f) and $S \subseteq S' \subseteq \sum_q\mathbb{N}h'_q$. So it is a chart of level $n + 1$ for $(Z, S)$. $\square$

The proof keeps the chart small. At each level it adds one monomial transform of dimension $m + 1$, and it never adds a variable. The relation of Lemma 3.46.10 appears only in the form of step (b): the term $g_0$ of $Q_{n + 2} - Q_{n + 1}^{e}$ has the value $e\gamma_{n + 1}$, and the other terms have larger values. Its residue gives the residue $c$ of $s$.

**Theorem 5.13.11 (the property M without the toric chart).** In Setting C:

1. For each finite set $\Sigma \subseteq E^\times$ there is a state $(R, D)$ of $E$ with $D = \{z_1, \dots, z_m\}$, $\dim R = m + 1$, such that each element of $\Sigma$ is a monomial of $(R, D)$, $\Sigma$ is totally ordered by divisibility in $R$, and $\sigma/\tau \in R^\times$ for $\sigma, \tau \in \Sigma$ with $\nu(\sigma) = \nu(\tau)$.
2. M($E$) holds, and $\nu$ has local uniformization on $E$.
3. In particular, in the situation of Lemma 5.5.6, M($E'$) holds. In Setting RF in case (a), M($E$) holds.

Status: a result of this project. The proof is new, and it is not yet in a journal. Its inputs are Theorem 5.13.10, Lemma 5.9.3 and Lemma 3.45.6, which are elementary or have written proofs here, Lemma 3.48.5, which is known, and [Mat, Theorems 14.4, 15.1, 17.8, 23.1 and 23.7]. For part 3 it adds Lemma 5.13.8, so Lemma 5.5.6 or Section 3.46. It does not use the toric chart of Propositions 3.47.5 and 3.47.7 or Theorem 5.9.1. The text had no check by a reader of the project who did not write it, and no outside expert has read it.

Lean: not in Lean (tamnd/singularity-lean#580)

*Proof.* (1) The field $E$ is the fraction field of $k[u_1, \dots, u_m][y] \subseteq L_0[y]$. So each $\sigma \in \Sigma$ is $\sigma = F_\sigma/G_\sigma$ with $F_\sigma, G_\sigma \in L_0[y] \setminus \{0\}$. Choose $n$ with $d_{n + 1}$ larger than the degrees of all $F_\sigma$ and $G_\sigma$. This is possible because $d_{n + 1} \ge 2^n$. Let $Z$ be the set of the $F_\sigma$ and $G_\sigma$. By Theorem 5.13.10, part 2, each $\nu(\sigma)$ lies in $\Gamma_n$. Let $S = \{\nu(\sigma) - \nu(\tau) : \sigma, \tau \in \Sigma,\ \nu(\sigma) \ge \nu(\tau)\}$. Theorem 5.13.10, part 1, gives a chart $(R, z, t)$ of level $n$ for $(Z, S)$. By (C1), $(R, D)$ is a state of $E$ of dimension $m + 1$. Each $\sigma = z^{b_\sigma}v_\sigma$ with $b_\sigma = b(F_\sigma) - b(G_\sigma)$ and $v_\sigma = v_{F_\sigma}/v_{G_\sigma} \in R^\times$, so $\sigma$ is a monomial of $(R, D)$, and $b_\sigma$ is the vector of the coordinates of $\nu(\sigma)$ in the basis $\nu(z)$. Let $\nu(\sigma) \ge \nu(\tau)$. Then $\nu(\sigma) - \nu(\tau) \in S \subseteq \sum_i\mathbb{N}\nu(z_i)$, and the coordinates in a basis are unique, so $b_\sigma - b_\tau \in \mathbb{N}^m$, and $\sigma/\tau = z^{b_\sigma - b_\tau}v_\sigma/v_\tau \in R$. If $\nu(\sigma) = \nu(\tau)$, then $b_\sigma = b_\tau$, and $\sigma/\tau \in R^\times$. (2) Part 1 gives the hypothesis of Lemma 5.9.3, so M($E$) holds. Lemma 3.45.6 gives local uniformization. (3) Lemma 5.13.8 gives Setting C in both situations. $\square$

**Example 5.13.12 (the first levels for $G^* = \mathbb{Z}[1/3]$).** Let $m = 1$, let $p \ne 3$, and let $E = k(x, W)$ inside the field of Hahn series $k((x^{\mathbb{Q}}))$ with the $x$-adic valuation, $\nu(x) = 1$, where
$$W = \sum_{i \ge 1}x^{a_i}, \qquad a_i = \frac{1 - 3^{-i}}{2}, \qquad a_1 = \frac13,\ a_2 = \frac49,\ a_3 = \frac{13}{27}.$$
The group $\mathbb{Z} + \sum_i\mathbb{Z}a_i = \mathbb{Z}[1/3]$ is not finitely generated, so $W$ is transcendental over $k(x)$, and $E$ is in Setting RF. The construction of Lemma 5.5.6 gives $H_l = 3^{-l}\mathbb{Z}$, $j_l = l$, $e_l = 3$, $Q_1 = Y$, $Q_2 = Y^3 - x$, and $Q_3 = \prod_{\zeta^9 = 1}(Y - \zeta^3x^{1/3} - \zeta^4x^{4/9})$. Lemma 5.13.6 gives $\gamma_1 = 1/3$, $\gamma_2 = 3 \cdot \frac13 + \frac49 - \frac13 = \frac{10}{9}$ and $\gamma_3 = 3 \cdot \frac{10}{9} + \frac{13}{27} - \frac49 = \frac{91}{27}$. A computer check with exact arithmetic in $\mathbb{Z}[\zeta_9]$, with $W$ cut after five terms and the exponents in $\frac{1}{243}\mathbb{Z}$, gave the same three values in characteristic $0$ and in characteristic $2$. The charts of Theorem 5.13.10 for $Z = S = \emptyset$ begin as follows.

- Level $0$: $g = 0$, $z = x$, $t = W$, $R_0 = k[x, W]_{(x, W)}$, and $Q_1 = t$.
- Level $1$: $\nu(t) = \frac13$, $3\nu(t) = \nu(x)$, so $r = (-1, 3)$ and $s_1 = W^3/x$, with the residue $1$, because $W^3 = x + 3x^{10/9} + \cdots$. The basis of $\Gamma_1 = \frac13\mathbb{Z}$ is $h' = \frac13$, with $w = (0, 1)$, so $z' = W$ and $x = W^3s_1^{-1}$. Here $Q_2 - Q_1^3 = -x = g_0$, and $\Psi = s_1 - 1$. So $R_1 = k[W, s_1^{\pm 1}]_{(W, s_1 - 1)}$, $t_1 = (W^3 - x)/x$ with $\nu(t_1) = \frac19$, and $Q_2 = W^3s_1^{-1}t_1$.
- Level $2$: $3\nu(t_1) = \nu(W)$, so $s_2 = t_1^3/W$. The same computer check gives $Q_3 = Q_2^3 + g_1Q_2 + g_0$ with $g_1 = -18x^2W$ and $g_0 = -x^3(x + 27W + 9W^2)$. In $R_1$ we have $x = W^3s_1^{-1}$, so $g_1 = -18W^7s_1^{-2}$ and $g_0 = -W^{10}s_1^{-3}(27 + 9W + W^2s_1^{-1})$. The bracket is a unit of $R_1$ because $p \ne 3$. So $R_1$ is a chart of level $1$ for $Z^\flat = \{g_0, g_1\}$, with $v = s_1^{-1}$ and the residue $v_{g_0}(0) = -27$. Step (e) gives $c = -v_{g_0}(0)/v(0)^3 = 27$. This agrees with the direct computation: $t_1 = 3x^{1/9} + \cdots$, so the residue of $s_2$ is $27$, which is not $0$ because $p \ne 3$. The term $g_1Q_2$ has the value $\frac{31}{9} > 3\gamma_2 = \frac{10}{3}$ when $p \ne 2$, and $g_1 = 0$ when $p = 2$. The new parameter is $z'' = t_1$, and $R_2 = k[t_1, s_2^{\pm 1}]_{(t_1, s_2 - 27)}$. The next parameter $t_2$ has the value $\gamma_3 - 3\gamma_2 = \frac{1}{27}$.

For $m = 1$ each step is a monomial transform of a regular local ring of dimension $2$, as in the Perron algorithm of Volume 5, Section 2.3, followed by a change of the parameter. The proof of Theorem 5.13.10 does not use that algorithm.

**Remark 5.13.13 (the status of Theorem 5.1.1).** When $G$ is not finitely generated, steps (iv) and (v) of the proof of Theorem 5.1.1 (Section 5.5) apply Lemma 5.5.6 to $W = t'$ or $W = V''$, and they get M($E'$) for $E' = k(x, W)$ from Proposition 5.5.8. Proposition 5.5.8 rests on the toric chart of Propositions 3.47.5 and 3.47.7, with [Har, Chapter I, Theorem 1.8A]. Theorem 5.13.11, part 3, gives M($E'$) for the same field in the same situation by another proof. So in steps (iv) and (v) the citation of Proposition 5.5.8 can be replaced by Theorem 5.13.11, and then this case of the proof no longer rests on the toric chart or on [Har, Chapter I, Theorem 1.8A]. In its place it uses Lemma 5.13.7, with [Mat, Theorems 14.4, 15.1, 17.8, 23.1 and 23.7], and the known Lemma 3.48.5. The rest of steps (iv) and (v) stays: Lemma 3.45.8 moves M from $E'$ to $F$, and Lemma 3.45.6 gives local uniformization. Corollary 5.9.4, part 2, can take M($E'$) from Theorem 5.13.11 in the same way. Lemma 5.5.6 does not use [Kuh10] (its Status), so this replacement adds no use of [Kuh10] to the route of Remark 5.12.6. The other outside inputs of Theorem 5.1.1 stay as they are: when $G$ is finitely generated, Theorem 3.47.2, case (b), at the level $0$, through Proposition 3.50.7, with [Nar21], [NN, Section 7], [Ful93, Section 2.6] and [Har, Chapter I, Theorem 1.8A]; and in both cases [Kap42, Theorem 3], [Har, Chapter I, Theorem 4.8A, and Chapter II, Theorem 8.6A], [Mat, Section 26] and the standard facts of Section 5.1, the quoted input, items 3 to 5. Theorem 5.1.1 is a result of this project with no outside check. This remark does not claim that Target T2 or the open problem is solved. Section 5.5 now makes this replacement in step (vi) of the proof, and Corollary 5.9.4 now cites Theorem 5.13.11. Section 5.14 removes the inputs of the finitely generated case that this remark lists (Remark 5.14.8).

Status: a reading of the proof of Theorem 5.1.1 inside the project. It had no second reader.

Lean: not in Lean (tamnd/singularity-lean#580)

### What this section does not prove

- It does not give a proof that an outside expert has read. The referee reports of Remarks 5.13.1 and 5.13.2 come from inside the project. The text of Theorems 5.13.10 and 5.13.11 had no check by a reader of the project who did not write it.
- It does not find a published theorem that gives M($E'$) for $m \ge 3$. The published theorems on Abhyankar valuations do not apply (Lemma 5.13.3). For $m \le 2$, Proposition 5.13.4 rests on Theorem 3.48.7, which is a result of this project from [CP19] and [CJS20].
- It does not remove the other outside input of Chapter 5. It only removes the toric chart from the proof of M($E'$). In particular it does not treat the case of a finitely generated $G$, where an earlier proof of Theorem 5.1.1 used Theorem 3.47.2, case (b), at the level $0$, with [Nar21], [NN, Section 7] and [Ful93, Section 2.6]. Setting C needs an infinite chain, and that case has none. Section 5.14 treats that case (Corollary 5.14.6).
- It does not itself rewrite the proof of Theorem 5.1.1 in Section 5.5. Remark 5.13.13 gives the replacement, and Section 5.5 now makes it in step (vi). Proposition 5.5.8 and Theorem 5.9.1 still use the toric chart, as second routes.
- It does not treat the wild case, and it does not prove local uniformization in positive characteristic in general.
- It does not claim that Target T2 or the open problem is solved.

### Status

- Remarks 5.13.1 and 5.13.2 are referee reports inside the project. They found no false step and no gap in Propositions 3.47.5 and 3.47.7 and in Theorem 5.9.1, given Section 3.46 and the cited theorems. We found no counterexample.
- Lemma 5.13.3, Proposition 5.13.4 and Remark 5.13.5 compare M($E'$) with the literature. The field $E'$ has the transcendence defect $1$, so it is not Abhyankar, and it lies in no completion of an Abhyankar subfield. For $m \le 2$ the literature gives M($E'$) through Theorem 3.48.7.
- Lemmas 5.13.6, 5.13.7 and 5.13.8, Theorem 5.13.10 and Theorem 5.13.11 are results of this project with full written proofs. Their cited inputs are [Mat, Theorems 14.4, 15.1, 17.8, 23.1 and 23.7], with the known Lemma 3.48.5. They give M($E'$) for the field of Lemma 5.5.6 for each $m$, and M($E$) in case (a) of Theorem 3.47.2, without the toric chart of Section 3.47.
- So the gap that this section addresses is closed by a result of this project, with no outside check. Remark 5.13.13 says how this changes the inputs of Theorem 5.1.1. The text had no check by a reader of the project who did not write it, no outside expert has read it, and it is not in a journal.
- Lemma 5.13.7 is in Lean only in the form with a valuation as in part 2 (Theorem 5.17.6). Theorems 5.13.10 and 5.13.11 are in Lean only through the statements `ChartStep` and `ChainM` of the formal proof (`T2ChartStep.chartStep_of_monomialTransform` and `T2ChartStep.chainM_of_monomialTransform`, Corollary 5.17.8). The other statements of this section are not in Lean. The map has no nodes for these statements yet.

### Notes and references

The section comes from the research notes on the toric chart and from a referee reading of Sections 3.47 and 5.9. The notes build the chart of Propositions 3.47.5 and 3.47.7 at one level $n$ with all relations at the same time, and they check it by a count of dimensions. Here we go up the chain one level at a time instead. Each level adds one monomial transform, and flatness gives its regularity, so no count of dimensions is needed. The value formula of Lemma 5.13.6 is new in this text, and Example 5.13.12 checks it on the first three levels.

- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge University Press, 1986. Used: Theorem 14.4 (a Noetherian local ring $(A, \mathfrak{m}, K)$ of dimension $d$ is regular if and only if $\operatorname{gr}_{\mathfrak{m}}(A)$ is a polynomial ring over $K$ in $d$ variables); Theorem 17.8 (a regular local ring is Cohen-Macaulay); Theorem 15.1 (for a flat local homomorphism $A \to B$ of Noetherian local rings, $\dim B = \dim A + \dim B/\mathfrak{m}_AB$); Theorem 23.1 (a local homomorphism $A \to B$ of Noetherian local rings with $A$ regular, $B$ Cohen-Macaulay and $\dim B = \dim A + \dim B/\mathfrak{m}_AB$ is flat); Theorem 23.7 (for a flat local homomorphism $A \to B$ of Noetherian local rings, if $A$ and $B/\mathfrak{m}_AB$ are regular, then $B$ is regular). All in Lemma 5.13.7.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833-846. Theorem 1.1: an Abhyankar place of a function field with a separable residue field extension admits local uniformization. Named in Lemma 5.13.3; it does not apply.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), arXiv math/0702856. Theorem 1.5, for a function field in the completion of a subfunction field on which the place is Abhyankar. Named in Lemma 5.13.3; it does not apply.
- [Cut20] S. D. Cutkosky, Local uniformization of Abhyankar valuations, Michigan Math. J. 71 (2022), 859-891, arXiv 2003.06374. Local uniformization of Abhyankar valuations with no separability condition. Named in Lemma 5.13.3; it does not apply.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. Used through Theorem 3.48.7 in Proposition 5.13.4.
- [CJS20] V. Cossart, U. Jannsen and S. Saito, Canonical embedded and non-embedded resolution of singularities for excellent two-dimensional schemes, Lecture Notes in Math. 2270. Used through Theorem 3.48.7 in Proposition 5.13.4.
- [Har] R. Hartshorne, Algebraic Geometry. Chapter I, Theorem 1.8A, the dimension formula. Named in Remarks 5.13.1 and 5.13.2, where Propositions 3.47.5 and Theorem 5.9.1 use it. The proofs of this section do not use it.
- [Ful93] W. Fulton, Introduction to Toric Varieties. Named because Lemma 3.47.4 cites it. The proofs of this section do not use it; Lemma 3.48.5 is the known lattice lemma of Volume 5.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942). Theorem 3, and [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010). Named in Remark 5.13.13 for the inputs of Theorem 5.1.1. The proofs of this section do not use them. [Nar21] and [NN, Section 7] are the sources that Section 3.46 cites for Theorem 3.46.5; they are named in Remark 5.13.13 only.
