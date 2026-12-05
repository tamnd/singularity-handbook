---
title: A coordinate system with distances in two cosets
nodes: []
sources: [Gir83, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## A coordinate system with distances in two cosets

This section studies a base field $\mathbb{F}_0$ of rational rank one and the fields $\mathbb{F} = \mathbb{F}_0\langle z\rangle$ with spectator coordinates of Section 6.16. Its main result is a coordinate theorem. Assume the readings (G1) to (G4) of Section 6.13, and assume that the set $D_0$ of the distances of $\mathbb{F}_0$ meets two different cosets of the value group $\Gamma_0$. Then $\mathbb{F}_0$ has a rational coordinate system $(t, x)$, a system in either order, whose two distances lie in different cosets of $\Gamma_0$ (Theorem 6.24.5). The proof runs Corollary 6.13.10 on one element and uses a type of each differential, defined by the coset of its norm (Lemmas 6.24.2 to 6.24.4). The section also gives the structure of the ties over such a base (Proposition 6.24.1), a property of pairs of directions (Definition 6.24.6, Corollary 6.24.9), the ties with two terms (Theorem 6.24.12, Propositions 6.24.13 and 6.24.14), the ties with three terms under a value condition (Proposition 6.24.15), a final statement for the fields $\mathbb{F}_0\langle z\rangle$ (Corollary 6.24.18), and the case $\Gamma_0 \ne p\Gamma_0$ (Lemma 6.24.20 to Proposition 6.24.23).

Problem 6.11.13 asks for (UP) for rational complete fields of rational rank $m \ge 3$. For $|J| \ge 2$ the fields $\mathbb{F}_0\langle z\rangle$ have rational rank $m = 1 + |J| \ge 3$, so they are test cases in the range of the problem. Theorem 6.16.10 reduces (UP) for them to the elements with a tie, and Section 6.21 decides many ties under the conditions (B1) to (B3) on a fixed coordinate system of the base. Theorem 6.24.5 gives the coordinate condition (B2) of Section 6.21 from (G) and the condition that $D_0$ meets two cosets of $\Gamma_0$. This condition holds for each pure tie and each tie with three terms (Proposition 6.24.1). The value condition (B3') of this section replaces the divisibility of (B3). Under (G), (B1) and (U2), the section reduces the elements of $\mathbb{F}_0\langle z\rangle$ that stay undecided to the ties with three terms of one special kind (Corollary 6.24.18). Without (U2), some ties with two terms also stay undecided (Remark 6.24.19).

The section does not do more than this. It treats only the special fields $\mathbb{F}_0\langle z\rangle$ over a base of rational rank one, and its positive statements depend on named hypotheses, chiefly the readings (G) of Section 6.13. It gives no case of (UP) for a general field of rational rank $m \ge 3$. Theorem 7.14.1 solves Problem 6.11.13 by another route. It proves no case of local uniformization or of resolution of singularities.

### The setting and the notation

We use the conventions of Sections 6.11, 6.16, 6.19, 6.21 and 6.22. So $k$ is algebraically closed of characteristic $p > 0$, and $\mathbb{F}_0$ is a rational complete field of rational rank one of the analytic regime (Definition 6.11.7), with the valuation $\nu$, the value group $\Gamma_0 \subseteq \mathbb{R}$ and the residue field $k$. For $g \in \mathbb{F}_0$ we put $d_0(g) = \operatorname{dist}(g, \mathbb{F}_0^p)$, and $D_0 = \{d_0(g) : g \in \mathbb{F}_0 \setminus \mathbb{F}_0^p\}$ is the set of the distances of $\mathbb{F}_0$, as in Sections 6.16 and 6.19. For $m = 1$ a rational coordinate system of $\mathbb{F}_0$ is a pair $(T, X)$ of elements that are algebraically independent over $k$, with $\nu(X) \ne 0$ and with $k(T, X)$ dense in $\mathbb{F}_0$. We say that $(T, X)$ is a *system in either order* if $(T, X)$ and $(X, T)$ are both rational coordinate systems, that is, if also $\nu(T) \ne 0$. A positive rational coordinate system is a system in either order (Section 6.13). A rational coordinate system is a $p$-basis (Lemma 6.11.9, part 1), so its members are not in $\mathbb{F}_0^p$.

The field $\mathbb{F}_0$ is complete with real values and $[\mathbb{F}_0 : \mathbb{F}_0^p] = p^2$, so the results of Section 6.19 apply to it with $N = 2$. We write $\Omega_{\mathbb{F}_0}$ for its space of differentials ((K2) of Section 6.19), $|\omega|$ for the norm of a form $\omega \in \Omega_{\mathbb{F}_0}$ (Definition 6.19.2), and $\parallel$ for the relation of Definition 6.22.1 on $\mathbb{F}_0 \setminus \mathbb{F}_0^p$. We use (D1) and (D2) of Section 6.15, (E1) to (E3) of Section 6.16, Corollary 6.15.5, (K1) to (K3) of Section 6.19, Proposition 6.19.3 and Lemma 6.19.4, and the fact (P5) of Section 6.13: if $s \notin \mathbb{F}_0^p$, then $[\mathbb{F}_0^p(s) : \mathbb{F}_0^p] = p$, and $\mathbb{F}_0^p(s') = \mathbb{F}_0^p(s)$ for each $s' \in \mathbb{F}_0^p(s) \setminus \mathbb{F}_0^p$.

Let $J$ be a finite set that is not empty, and let $w \in \mathbb{R}^J$ be independent modulo $\Gamma_0 \otimes \mathbb{Q}$. As in Section 6.21 we write $\mathbb{F} = \mathbb{F}_0\langle z\rangle$, with $z = (z_j)_{j \in J}$, for the field of Definition 6.16.2. Section 6.16 writes $y$ for the spectator coordinates, and its statements hold with $z$ in place of $y$. So $\mathbb{F}$ is a rational complete field of rational rank $m = 1 + |J|$ of the analytic regime, and $\Gamma = \Gamma_0 \oplus \bigoplus_j\mathbb{Z}w_j$ (Proposition 6.16.4, parts 1 and 2). We use the coefficients $g_a = c_a(s)$, the numbers $e_a(s)$, the set $A(s)$ and the ties of Section 6.16 (Proposition 6.16.3, Lemma 6.16.7, Definition 6.16.9). For $a \in \mathbb{Z}^J$ we put $z^a = \prod_jz_j^{a_j}$, and for $u \in (\mathbb{F}_0^\times)^J$ we put $u^a = \prod_ju_j^{a_j}$. A tie *with two terms* or *with three terms* is a tie with $|A(s)| = 2$ or $|A(s)| = 3$. A vector of $\mathbb{Z}^J$ is *primitive* if its entries have the greatest common divisor $1$. By Section 6.16, Lemma 6.16.1, Propositions 6.16.3 and 6.16.4 and Lemma 6.16.7 hold for each choice of the data of Definition 6.16.2, so for another rational coordinate system of $\mathbb{F}_0$ and for other weights.

We name the hypotheses that the statements use.

- (G) The readings (G1) to (G4) of Section 6.13. Under (G), Corollary 6.13.10 holds, with its status: it depends on the quoted Theorem 6.13.4 and Proposition 6.13.5 and on these readings, through Theorem 6.13.9.
- (B1) $\Gamma_0 = p\Gamma_0$, as in Section 6.21. Since the rational rank of $\mathbb{F}_0$ is $1$, (B1) says that $\mathbb{F}_0$ is in the open class of Section 6.12.
- (U2) (UP) for $m = 2$, in the form of Remark 6.11.14, part 2: each rational complete field of rational rank $2$ of the analytic regime has $\mathcal{S} = \mathbb{F} \setminus \mathbb{F}^p$. Its status is that of Remark 6.11.14, part 2: a consequence of Theorem 3.48.7, Proposition 3.50.7 and Theorem 6.11.10, part 3. Theorem 3.48.7 depends on the results of Cossart and Piltant and of Cossart, Jannsen and Saito that Section 3.48 quotes. The step from HR to a good ring in Proposition 3.50.7 uses Theorem 3.47.2 in case (a) when the value group is not finitely generated (see the status of Proposition 6.11.11). The remark is new in this text and had no check by a second person.

Each statement names the hypotheses that it uses. A statement without (G), (B1) or (U2) uses none of them.

### The structure of the ties

**Proposition 6.24.1 (the structure of a tie over a base of rational rank one).** Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a tie, and put $A = A(s)$ and $A_p = A \cap p\mathbb{Z}^J$.

1. $|A| \in \{2, 3\}$.
2. If the tie is pure, then $A = \{pa, pb\}$ with $a \ne b$, and $d_0(g_{pa}) - d_0(g_{pb}) = p(b - a) \cdot w \notin \Gamma_0 \otimes \mathbb{Q}$. So $D_0$ meets two different cosets of $\Gamma_0 \otimes \mathbb{Q}$, and so two different cosets of $\Gamma_0$.
3. If $|A| = 3$, then $A = \{pa, pb, a_1\}$ with $a \ne b$ and $a_1 \notin p\mathbb{Z}^J$. The numbers $d_0(g_{pa})$ and $d_0(g_{pb})$ are not in $\Gamma_0 \otimes \mathbb{Q}$, and they lie in different cosets of $\Gamma_0 \otimes \mathbb{Q}$. So $D_0$ meets two different cosets of $\Gamma_0$.
4. If the tie is mixed and $|A| = 2$, then $A = \{pa, a_1\}$ with $a_1 \notin p\mathbb{Z}^J$, and $d_0(g_{pa}) \notin \Gamma_0 \otimes \mathbb{Q}$. Conversely, let $g \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ with $d_0(g) \notin \Gamma_0 \otimes \mathbb{Q}$. For $J = \{1\}$ and the weight $w = d_0(g)$, the element $g + z_1$ has a mixed tie with two terms.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Propositions 6.16.18, 6.16.19 and 6.19.14, with their status.

This statement is not in Lean.

*Proof.* (1) By Proposition 6.19.14, part 2, with $m_0 = 1$, $|A| \le 3$, and $|A| \ge 2$ because $s$ has a tie.

(2) By Proposition 6.19.14, part 3, a pure tie has exactly two terms, so $A = \{pa, pb\}$ with $a \ne b$. The numbers $e_{pa}(s) = d_0(g_{pa}) + pa \cdot w$ and $e_{pb}(s) = d_0(g_{pb}) + pb \cdot w$ are both $d(s)$, which is finite (Lemma 6.16.7). So $g_{pa}, g_{pb} \notin \mathbb{F}_0^p$, and $d_0(g_{pa}) - d_0(g_{pb}) = p(b - a) \cdot w$. Since $p(b - a) \ne 0$ and $w$ is independent modulo $\Gamma_0 \otimes \mathbb{Q}$, this number is not in $\Gamma_0 \otimes \mathbb{Q}$.

(3) By Proposition 6.16.18, part 1, at most one index of $A$ lies outside $p\mathbb{Z}^J$, so $|A_p| \ge 2$. By Proposition 6.19.14, part 2, $|A_p| \le 2$. So $|A_p| = 2$, and the third index $a_1$ is not in $p\mathbb{Z}^J$. By Proposition 6.19.14, part 1, the two distances $d_0(g_{pa})$ and $d_0(g_{pb})$ lie in different cosets of $\Gamma_0 \otimes \mathbb{Q}$. The tie is mixed, so by Proposition 6.16.18, part 3, each of them is outside $\Gamma_0 \otimes \mathbb{Q}$.

(4) By Proposition 6.16.18, part 1, one index of $A$ lies in $p\mathbb{Z}^J$, and the other does not, because the tie is mixed. Proposition 6.16.18, part 3, gives $d_0(g_{pa}) \notin \Gamma_0 \otimes \mathbb{Q}$. The converse is Proposition 6.16.19, part 2. The tie of $g + z_1$ has two terms, because the coefficients of $g + z_1$ at the indices other than $0$ and $1$ are $0$. $\square$

Parts 2 and 3 show that a pure tie and a tie with three terms need $D_0$ to meet two different cosets of $\Gamma_0$. A mixed tie with two terms needs only one distance outside $\Gamma_0 \otimes \mathbb{Q}$, by part 4, and such a distance gives such a tie for a suitable weight. So the need for two cosets holds for the pure ties and for the ties with three terms. We do not prove it for the mixed ties with two terms. We do not know whether some base field $\mathbb{F}_0$ has $D_0$ in one coset of $\Gamma_0$ that is not in $\Gamma_0 \otimes \mathbb{Q}$. For a general base field of Theorem 6.20.15 we do not know whether pure ties occur (Corollary 6.20.16, part 3). Over the bases of the disjunctive sequences they occur (Corollary 6.21.20, part 3).

### Types and the monomial lemma

In this subsection we assume that $D_0$ meets two different cosets $C_1$ and $C_2$ of $\Gamma_0$ in $\mathbb{R}$. We use no other hypothesis.

**Lemma 6.24.2 (the types).** Assume that $D_0$ meets the two different cosets $C_1$ and $C_2$ of $\Gamma_0$.

1. Each nonzero $\omega \in \Omega_{\mathbb{F}_0}$ has $|\omega| \in C_1 \cup C_2$. We call the index $\tau(\omega) \in \{1, 2\}$ with $|\omega| \in C_{\tau(\omega)}$ the *type* of $\omega$. For $g \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ we put $\tau(g) = \tau(dg)$, the type of $g$. Then $d_0(g) \in C_{\tau(g)}$.
2. Let $h_1, h_2 \in \mathbb{F}_0$ with $d_0(h_l) \in C_l$, and put $e_l = dh_l$. Then $e_1, e_2$ is a basis of $\Omega_{\mathbb{F}_0}$, and $|\alpha e_1 + \beta e_2| = \min(\nu(\alpha) + |e_1|, \nu(\beta) + |e_2|)$ for all $\alpha, \beta \in \mathbb{F}_0$.
3. (T1) If $g, g' \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ and $\mathbb{F}_0^p(g') = \mathbb{F}_0^p(g)$, then $\tau(g') = \tau(g)$.
4. (T2) If $g \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ and $\nu(g' - g) > d_0(g)$, then $g' \notin \mathbb{F}_0^p$, $d_0(g') = d_0(g)$ and $\tau(g') = \tau(g)$.
5. $\tau(f\omega) = \tau(\omega)$ for $f \in \mathbb{F}_0^\times$ and $\omega \ne 0$. For $g \notin \mathbb{F}_0^p$, $c \in \mathbb{F}_0^\times$ and $\lambda \in k$ we have $\tau(c^pg) = \tau(g)$ and $\tau(g - \lambda) = \tau(g)$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Proposition 6.19.3, Lemma 6.19.4, Theorem 6.19.5, Proposition 6.19.8 and Lemma 6.16.17, part 3, with their status.

This statement is not in Lean.

*Proof.* (1) By Theorem 6.19.5, part 1, with $N = 2$, the norms of the nonzero forms lie in at most two cosets of $\Gamma_0$. For $g \notin \mathbb{F}_0^p$ we have $dg \ne 0$ by (K3), and $|dg| = d_0(g)$ by Proposition 6.19.3, part 3. So the norms meet $C_1$ and $C_2$, and they lie in $C_1 \cup C_2$. The two cosets are disjoint, so the type is well defined, and $d_0(g) = |dg| \in C_{\tau(g)}$.

(2) Since $d_0(h_l) \in C_l$ is finite, $h_l \notin \mathbb{F}_0^p$ by (E1), so $e_l \ne 0$ by (K3). The norms of $e_1$ and $e_2$ lie in the different cosets $C_1$ and $C_2$. By Proposition 6.19.3, parts 1 and 2, the norm has the properties that Lemma 6.19.4 asks for, and Lemma 6.19.4 gives the formula and the linear independence of $e_1, e_2$. By (K1) the space of the derivations of $\mathbb{F}_0$ has dimension $N = 2$, so $\Omega_{\mathbb{F}_0}$ has dimension $2$, and $e_1, e_2$ is a basis.

(3) By (P5), $\mathbb{F}_0^p(g)$ has degree $p$ over $\mathbb{F}_0^p$, so $g' = \sum_{i < p}c_i^pg^i$ with $c_i \in \mathbb{F}_0$. By Proposition 6.19.8, $d_0(g') = \nu(f) + d_0(g)$ with $f = \sum_{1 \le i < p}ic_i^pg^{i-1}$. Since $g' \notin \mathbb{F}_0^p$, $d_0(g')$ is finite by (E3), so $f \ne 0$ and $\nu(f) \in \Gamma_0$. So $d_0(g')$ and $d_0(g)$ lie in the same coset of $\Gamma_0$.

(4) By Lemma 6.16.17, part 3, for $L = \mathbb{F}_0$, $d_0(g') = d_0(g + (g' - g)) = d_0(g)$. This number is finite, so $g' \notin \mathbb{F}_0^p$ by (E1).

(5) By Proposition 6.19.3, part 1, $|f\omega| = \nu(f) + |\omega|$ with $\nu(f) \in \Gamma_0$. By (K2) and (K3), $d(c^pg) = c^p\,dg$, and $d(g - \lambda) = dg$, because $\lambda \in k = k^p \subseteq \mathbb{F}_0^p$. $\square$

**Lemma 6.24.3 (the graded lemma).** Assume that $D_0$ meets the two different cosets $C_1$ and $C_2$ of $\Gamma_0$. Let $l \in \{1, 2\}$, and let $\omega_1, \omega_2 \in \Omega_{\mathbb{F}_0}$ with $|\omega_1| = |\omega_2| = \gamma \in C_l$. Then there is $\rho \in k^\times$ with $|\omega_2 - \rho\omega_1| > \gamma$, where $|0| = \infty$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.24.2.

This statement is not in Lean.

*Proof.* Let $l'$ be the other index, and take $e_l, e_{l'}$ as in Lemma 6.24.2, part 2. Write $\omega_j = \alpha_je_l + \beta_je_{l'}$ for $j = 1, 2$. By Lemma 6.24.2, part 2, $\gamma = \min(\nu(\alpha_j) + |e_l|, \nu(\beta_j) + |e_{l'}|)$. The second entry lies in $C_{l'} \cup \{\infty\}$, so it is not $\gamma$. So $\nu(\alpha_j) + |e_l| = \gamma$ and $\nu(\beta_j) + |e_{l'}| > \gamma$. In particular $\nu(\alpha_1) = \nu(\alpha_2)$, and $\alpha_2/\alpha_1$ has the value $0$. Let $\rho \in k^\times$ be its residue. Then $\nu(\alpha_2 - \rho\alpha_1) > \nu(\alpha_1)$, and $\nu(\beta_2 - \rho\beta_1) \ge \min(\nu(\beta_2), \nu(\beta_1))$ because $\nu(\rho) = 0$. By Lemma 6.24.2, part 2, both entries for $\omega_2 - \rho\omega_1$ are larger than $\gamma$, so $|\omega_2 - \rho\omega_1| > \gamma$. $\square$

**Lemma 6.24.4 (the monomial lemma).** Let $(y_1, y_2)$ be a rational coordinate system of $\mathbb{F}_0$, let $a, b, c, d$ be integers with $ad - bc = 1$, and put $N = y_1^ay_2^b$ and $N' = y_1^cy_2^d$. Assume $\nu(N) \ne 0$.

1. $k(N', N) = k(y_1, y_2)$, and $(N', N)$ is a rational coordinate system of $\mathbb{F}_0$. Put $N'' = N'$ if $\nu(N') \ne 0$, and $N'' = N' - \lambda$ with $\lambda \in k^\times$ the residue of $N'$ if $\nu(N') = 0$. Then $\nu(N'') \ne 0$, $dN'' = dN'$, and $(N, N'')$ is a rational coordinate system of $\mathbb{F}_0$ in either order.
2. Assume also that $D_0$ meets the two different cosets $C_1$ and $C_2$ of $\Gamma_0$, that $\tau(y_1) = \tau(y_2) = 1$, that $N \notin \mathbb{F}_0^p$ and that $\tau(N) = 2$. Then $p \nmid a$, $p \nmid b$, $N' \notin \mathbb{F}_0^p$ and $\tau(N') = \tau(N'') = 1$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemmas 6.24.2 and 6.24.3 and on Remark 6.12.5, part 2.

This statement is not in Lean.

*Proof.* (1) The exponent matrix has the determinant $1$, and $y_1 = N^dN'^{-b}$ and $y_2 = N^{-c}N'^a$. So $k(N', N) = k(y_1, y_2)$, which is dense in $\mathbb{F}_0$ and has the transcendence degree $2$ over $k$. So $N'$ and $N$ are algebraically independent over $k$, and with $\nu(N) \ne 0$ the pair $(N', N)$ is a rational coordinate system (Remark 6.12.5, part 2). In particular $N' \notin k$. If $\nu(N') = 0$, its residue $\lambda$ is in $k^\times$, because the residue field is $k$, and $\nu(N' - \lambda) > 0$; and $N' - \lambda \ne 0$ because $N' \notin k$. So $\nu(N'') \ne 0$ in both cases. Also $k(N, N'') = k(N, N')$ and $dN'' = dN'$, because $d\lambda = 0$ by (K3). Since $\nu(N) \ne 0$ and $\nu(N'') \ne 0$, Remark 6.12.5, part 2, shows that $(N, N'')$ and $(N'', N)$ are rational coordinate systems.

(2) The elements $y_1, y_2$ are not $0$. Put $\omega_l = dy_l/y_l$. By Lemma 6.24.2, part 5, $\tau(\omega_l) = \tau(y_l) = 1$, so $|\omega_l| = d_0(y_l) - \nu(y_l) \in C_1$. By (K2), $dN/N = a\omega_1 + b\omega_2$, where the integers act through their images in $k$, and $|dN/N| = d_0(N) - \nu(N) \in C_2$. If $p \mid a$, then $p \nmid b$, because $ad - bc = 1$, and $dN/N = b\omega_2$ with $b$ a unit of $k$, so $|dN/N| = |\omega_2| \in C_1$, which is false. So $p \nmid a$, and in the same way $p \nmid b$. Then $|a\omega_1| = |\omega_1|$ and $|b\omega_2| = |\omega_2|$. If $|\omega_1| \ne |\omega_2|$, the norm of the sum is the smaller of the two (the first step of the proof of Lemma 6.19.4), which lies in $C_1$, and this is false. So $|\omega_1| = |\omega_2| = \gamma \in C_1$. Take $\rho \in k^\times$ as in Lemma 6.24.3 with $|\omega_2 - \rho\omega_1| > \gamma$. Then
$$a\omega_1 + b\omega_2 = (a + b\rho)\omega_1 + b(\omega_2 - \rho\omega_1).$$
If $a + b\rho \ne 0$ in $k$, the first term has the norm $\gamma$ and the second has a norm larger than $\gamma$, so the sum has the norm $\gamma \in C_1$, which is false. So $\rho = -a/b$ in $k$. Now $dN'/N' = c\omega_1 + d\omega_2 = (c + d\rho)\omega_1 + d(\omega_2 - \rho\omega_1)$, and $c + d\rho = (bc - ad)/b = -1/b \ne 0$ in $k$. So $|dN'/N'| = \gamma$. Hence $dN' \ne 0$, $N' \notin \mathbb{F}_0^p$ by (K3), and $d_0(N') = |dN'| = \nu(N') + \gamma \in C_1$, that is, $\tau(N') = 1$. Since $dN'' = dN'$ by part 1, also $\tau(N'') = 1$. $\square$

### The main theorem

**Theorem 6.24.5 (a coordinate system with distances in two cosets).** Assume (G), and assume that $D_0$ meets two different cosets of $\Gamma_0$. Then $\mathbb{F}_0$ has a rational coordinate system $(t, x)$ that is a system in either order, with $d_0(t) - d_0(x) \notin \Gamma_0$. The hypothesis $\Gamma_0 = p\Gamma_0$ is not used.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It has the status of Corollary 6.13.10: a claim with a written proof that depends on the quoted Theorem 6.13.4 and Proposition 6.13.5 and on the readings (G1) to (G4), through Theorem 6.13.9. It also depends on Lemmas 6.13.1 and 6.13.2 and on Lemmas 6.24.2 to 6.24.4, with their status.

This statement is not in Lean.

*Proof.* Let $C_1$ and $C_2$ be two different cosets of $\Gamma_0$ that $D_0$ meets, and use the types of Lemma 6.24.2. As in the text before Lemma 6.12.3, $\mathbb{F}_0$ has a positive rational coordinate system $(\xi, \eta)$, and it is a system in either order. If $\tau(\xi) \ne \tau(\eta)$, then $d_0(\xi)$ and $d_0(\eta)$ lie in different cosets of $\Gamma_0$, and $(t, x) = (\xi, \eta)$ has the properties. Otherwise we number the cosets so that $\tau(\xi) = \tau(\eta) = 1$.

Choose $h \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ with $d_0(h) \in C_2$. Since $k(\xi, \eta)$ is dense, there is $s_1 \in k(\xi, \eta)$ with $\nu(h - s_1) > d_0(h)$. By (T2), $s_1 \notin \mathbb{F}_0^p$ and $\tau(s_1) = 2$. Write $s_1 = P/Q$ with $P, Q \in k[\xi, \eta]$ and $Q \ne 0$, and put $s = Q^ps_1 = Q^{p-1}P \in k[\xi, \eta]$. By Lemma 6.24.2, part 5, $\tau(s) = 2$, and $s \notin \mathbb{F}_0^p$. Since $k[\xi^p, \eta^p] \subseteq \mathbb{F}_0^p$, also $s \notin k[\xi^p, \eta^p]$. Let $(\xi_j, \eta_j)$, $R_j$, $\mathfrak{m}_j$ and $A_j = k[[\xi_j, \eta_j]]$ be as in Lemma 6.13.1 for the start $(\xi, \eta)$. By (G), Corollary 6.13.10 gives an $n$ for which its case 1 or its case 2 holds for $s$.

The reduction. By Lemma 6.13.1, part 1, each $(\xi_j, \eta_j)$ is a positive rational coordinate system in either order, so its members are not in $\mathbb{F}_0^p$, and they have types. If for some $j \le n$ the two members of $(\xi_j, \eta_j)$ have different types, then $(t, x) = (\xi_j, \eta_j)$ has the properties. So we can assume that for each $j \le n$ the two members have the same type. Then all $\xi_j$ and $\eta_j$ with $j \le n$ have the type $1$, by induction on $j$: by the definition of the sequence, $\xi_{j+1} = \xi_j$ or $\eta_{j+1} = \eta_j$, so the pairs with the indices $j$ and $j + 1$ have a common member, of type $1$. The elements $\xi_n, \eta_n$ generate $\mathfrak{m}_n$, and by Lemma 6.13.1, part 4, they generate the maximal ideal of $A_n$. The rings $R_n$ and $A_n$ are regular local rings of dimension $2$ with the residue field $k$ (Lemma 6.13.1, part 1, and Lemma 6.12.3). So in each of the two rings the classes of $\xi_n$ and $\eta_n$ are a basis of the cotangent space, which has dimension $2$.

Case 1 of Corollary 6.13.10. There is a regular system of parameters $(x_*, y_*)$ of $R_n$ with $\mathbb{F}_0^p(s) = \mathbb{F}_0^p(y_*)$. The element $y_*$ is a member of a rational coordinate system, so $y_* \notin \mathbb{F}_0^p$, and $\tau(y_*) = \tau(s) = 2$ by (T1). The class of $y_*$ in $\mathfrak{m}_n/\mathfrak{m}_n^2$ is not $0$, so for some $\zeta \in \{\xi_n, \eta_n\}$ the classes of $y_*$ and $\zeta$ are a basis. By the lemma of Nakayama, $(y_*, \zeta)$ is a regular system of parameters of $R_n$. By Lemma 6.13.2, part 1, it is a positive rational coordinate system in either order. Its members have the types $2$ and $1$, and $(t, x) = (y_*, \zeta)$ has the properties.

Case 2 of Corollary 6.13.10. There are a regular system of parameters $(y_1, y_2)$ of $A_n$ and $n_1, n_2 \in \{1, \dots, p - 1\}$ with $\mathbb{F}_0^p(s) = \mathbb{F}_0^p(y_1^{n_1}y_2^{n_2})$. By Lemma 6.13.2, part 1, for the ring $k[[\xi_n, \eta_n]]$, $(y_1, y_2)$ is a positive rational coordinate system in either order. If $\tau(y_1) \ne \tau(y_2)$, then $(t, x) = (y_1, y_2)$ has the properties. If $\tau(y_1) = \tau(y_2) = 2$, the argument of Case 1 in the ring $A_n$ gives $\zeta \in \{\xi_n, \eta_n\}$ such that $(y_1, \zeta)$ is a regular system of parameters of $A_n$, so a positive rational coordinate system in either order, with members of the types $2$ and $1$. Let $\tau(y_1) = \tau(y_2) = 1$. Put $n_0 = \gcd(n_1, n_2)$, $a = n_1/n_0$, $b = n_2/n_0$, $N = y_1^ay_2^b$ and $M = N^{n_0} = y_1^{n_1}y_2^{n_2}$. Since $s \notin \mathbb{F}_0^p$, the field $\mathbb{F}_0^p(s) = \mathbb{F}_0^p(M)$ has the degree $p$ over $\mathbb{F}_0^p$ by (P5), so $M \notin \mathbb{F}_0^p$. Then $N \notin \mathbb{F}_0^p$, and $M \in \mathbb{F}_0^p(N)$, so (P5) for $N$ gives $\mathbb{F}_0^p(N) = \mathbb{F}_0^p(M) = \mathbb{F}_0^p(s)$. By (T1), $\tau(N) = 2$. Also $\nu(N) = a\nu(y_1) + b\nu(y_2) > 0$, and $a, b$ are coprime. Choose integers $c, d$ with $ad - bc = 1$. Lemma 6.24.4 gives the rational coordinate system $(N, N'')$ in either order, with $\tau(N) = 2$ and $\tau(N'') = 1$, and $(t, x) = (N, N'')$ has the properties.

In each case the two distances lie in $C_1$ and in $C_2$, so their difference is not in $\Gamma_0$. The proof uses neither (B1) nor any hypothesis on $\Gamma_0$ beyond the rational rank one. $\square$

The system of Theorem 6.24.5, with $\xi_0 = t$ as the member $T$ and $\xi_1 = x$ as the member $X_1$, satisfies (B2) of Section 6.21, and $\nu(\xi_0) \ne 0$, which is the first half of (B3). It does not give the divisible groups of (B3). Without (G) we do not know whether $D_0$ can meet two cosets of $\Gamma_0$ while each rational coordinate system has its two distances in one coset.

### Pairs of directions

**Definition 6.24.6 (the property of pairs of directions).** The field $\mathbb{F}_0$ has the *property of pairs of directions* if for all $g, h \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ with $d_0(g) - d_0(h) \notin \Gamma_0$ there is a rational coordinate system $(y_0, y_1)$ of $\mathbb{F}_0$ that is a system in either order, with $g \parallel y_0$ and $h \parallel y_1$ (Definition 6.22.1 for $\mathbb{F}_0$).

This statement is not in Lean.

If $D_0$ lies in one coset of $\Gamma_0$, no pair $g, h$ satisfies the condition, and $\mathbb{F}_0$ has the property.

**Proposition 6.24.7 (the property gives a coordinate system).** Assume that $\mathbb{F}_0$ has the property of pairs of directions and that $D_0$ meets two different cosets of $\Gamma_0$. Then $\mathbb{F}_0$ has a rational coordinate system $(y_0, y_1)$ in either order with $d_0(y_0) - d_0(y_1) \notin \Gamma_0$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.22.2, with its status.

This statement is not in Lean.

*Proof.* Take $g, h \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ with $d_0(g) - d_0(h) \notin \Gamma_0$, and let $(y_0, y_1)$ be as in Definition 6.24.6. By Lemma 6.22.2, part 1, $d_0(g) - d_0(y_0)$ and $d_0(h) - d_0(y_1)$ lie in $p\Gamma_0 \subseteq \Gamma_0$. So $d_0(y_0) - d_0(y_1) \notin \Gamma_0$. $\square$

**Proposition 6.24.8 (a coordinate system gives the property).** Assume (B1). Let $(t, x)$ be a rational coordinate system of $\mathbb{F}_0$ in either order with $d_0(t) - d_0(x) \notin \Gamma_0$. Then each $s \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ has $s \parallel t$ or $s \parallel x$, and not both. So $\mathbb{F}_0$ has the property of pairs of directions, with $(y_0, y_1) = (t, x)$ or $(y_0, y_1) = (x, t)$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemmas 6.21.12 and 6.22.2, with their status.

This statement is not in Lean.

*Proof.* Lemma 6.21.12 applies to $\mathbb{F}_0$ with $m = 1$ and $\zeta = (t, x)$, because the two distances lie in different cosets of $\Gamma_0$. By its part 2, which uses $\Gamma_0 = p\Gamma_0$, each $s \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ is $s = c^p\zeta_i + h'$ with $i \in \{0, 1\}$, $c \in \mathbb{F}_0^\times$ and $d_0(h') > d_0(s)$. So $d_0(s - c^p\zeta_i) > d_0(s)$, and $s \parallel \zeta_i$ by Definition 6.22.1. If $s \parallel t$ and $s \parallel x$, then $t \parallel x$ by Lemma 6.22.2, part 2, and $d_0(t) - d_0(x) \in p\Gamma_0$ by part 1 of that lemma, which is false. Now let $g, h \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ with $d_0(g) - d_0(h) \notin \Gamma_0$, and let $g \parallel \zeta_i$ and $h \parallel \zeta_j$. By Lemma 6.22.2, part 1, $d_0(g) - d_0(\zeta_i)$ and $d_0(h) - d_0(\zeta_j)$ lie in $\Gamma_0$. If $i = j$, then $d_0(g) - d_0(h) \in \Gamma_0$, which is false. So $\{i, j\} = \{0, 1\}$, and $(y_0, y_1) = (\zeta_i, \zeta_j)$ is a rational coordinate system in either order. $\square$

**Corollary 6.24.9 (the property of pairs of directions under (G)).** Assume (G) and (B1). Then $\mathbb{F}_0$ has the property of pairs of directions. If $D_0$ meets two different cosets of $\Gamma_0$, there is a rational coordinate system $(t, x)$ in either order such that each $s \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ has the direction of exactly one of $t$ and $x$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Theorem 6.24.5, so it has the status of Corollary 6.13.10, and on Proposition 6.24.8.

This statement is not in Lean.

*Proof.* If $D_0$ lies in one coset of $\Gamma_0$, the property holds by the text after Definition 6.24.6. Otherwise Theorem 6.24.5 gives $(t, x)$, and Proposition 6.24.8 gives the rest. $\square$

**Remark 6.24.10 (the form with a fixed pair is not new).** Assume (B1), and let $(t, x)$ be as in Proposition 6.24.8. The statement that each $s \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ has the direction of $t$ or of $x$ is Theorem 6.22.5, part 2, with Corollary 6.22.8, and it is not new. What Proposition 6.24.8 and Theorem 6.24.5 add is that the pair can be a rational coordinate system in either order. If $D_0$ lies in one coset of $\Gamma_0$, Corollary 6.22.8 gives one direction or a projective line $\mathbb{P}^1(k)$ of directions, as a distance basis of $\mathbb{F}_0$ has one or two members.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Theorem 6.22.5 and Corollary 6.22.8, with their status.

This statement is not in Lean.

*Proof.* By (B1), $\mathbb{F}_0$ satisfies (A) of Section 6.22 with $\kappa = k$. The forms $dt$ and $dx$ are not $0$ (K3), and their norms $d_0(t)$ and $d_0(x)$ lie in different cosets of $\Gamma_0$, so they are orthogonal by Lemma 6.19.4. A family of $N = 2$ elements with orthogonal differentials has property 2 of Definition 6.22.4, and property 3 holds because $d_0(t) - d_0(x) \notin \Gamma_0$. So $t, x$ is a distance basis with the two classes $\{t\}$ and $\{x\}$. By Theorem 6.22.5, part 2, each $s$ has $s \parallel \lambda\zeta$ with $\zeta \in \{t, x\}$ and $\lambda \in k^\times$, and $\lambda = \mu^p$ with $\mu \in k^\times$, so $\lambda\zeta \parallel \zeta$. Corollary 6.22.8 gives exactly two directions. If $D_0$ lies in one coset, each distance basis has one class $C$, with $|C| \le 2$, and Corollary 6.22.8 gives the set $\mathbb{P}(k^C)$, which is a point or $\mathbb{P}^1(k)$. $\square$

### Ties with two terms

Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a tie, and put $\delta = d(s)$, $A = A(s)$ and $s_A = \sum_{a \in A}g_az^a$. By Proposition 6.16.18, part 2, $s \in \mathcal{S}(\mathbb{F})$ if and only if $s_A \in \mathcal{S}(\mathbb{F})$, and $s_A \notin \mathbb{F}^p$, $d(s_A) = \delta$ and $A(s_A) = A$. The coefficient of $s_A$ at $a \in A$ is $g_a$ (Proposition 6.16.3, parts 3 and 4), and its other coefficients are $0$. We use this step to remove a term of larger distance. Let $pb \in A \cap p\mathbb{Z}^J$, and let $g_{pb} = c^py + r_0$ with $c \in \mathbb{F}_0^\times$, $y \in \mathbb{F}_0$ and $d_0(r_0) > d_0(g_{pb})$. Put $r_1 = r_0z^{pb}$. Then $e_{pb}(r_1) = d_0(r_0) + pb \cdot w > \delta$ and $e_a(r_1) = \infty$ for $a \ne pb$. By Lemma 6.16.7, parts 3 and 4, $\operatorname{dist}(r_1, \mathbb{F}^p) > \delta$, and by (D2), Corollary 6.15.5 and Lemma 6.16.17, part 4, $s_A - r_1 \notin \mathbb{F}^p$, $d(s_A - r_1) = \delta$, $A(s_A - r_1) = A$, and $s_A - r_1 \in \mathcal{S}(\mathbb{F})$ if and only if $s_A \in \mathcal{S}(\mathbb{F})$. This is Step 1 of the proof of Theorem 6.21.16 for one index.

**Lemma 6.24.11 (the direction of an element of the base).** Assume (G) and (B1). Let $g \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$. Then there is a rational coordinate system $(y, y')$ of $\mathbb{F}_0$ in either order with $g \parallel y$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It has the status of Corollary 6.13.10, and it depends on Lemmas 6.22.2 and 6.22.3 and on Lemma 6.24.4, part 1. It uses (B1) through Lemma 6.22.3.

This statement is not in Lean.

*Proof.* Let $(\xi, \eta)$ be a positive rational coordinate system of $\mathbb{F}_0$. Since $k(\xi, \eta)$ is dense, there is $s_1 \in k(\xi, \eta)$ with $\nu(g - s_1) > d_0(g)$. By Lemma 6.16.17, part 3, $d_0(s_1) = d_0(g)$, so $s_1 \notin \mathbb{F}_0^p$, and $d_0(g - s_1) \ge \nu(g - s_1) > d_0(g)$, so $g \parallel s_1$ with $c = 1$. Write $s_1 = P/Q$ with $P, Q \in k[\xi, \eta]$, and put $s_2 = Q^ps_1 \in k[\xi, \eta]$. Then $s_1 - Q^{-p}s_2 = 0$, so $s_1 \parallel s_2$, and $s_2 \notin \mathbb{F}_0^p$, so $s_2 \notin k[\xi^p, \eta^p]$. By Lemma 6.22.2, part 2, $g \parallel s_2$.

First let $y \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ with $\mathbb{F}_0^p(s_2) = \mathbb{F}_0^p(y)$. We show $s_2 \parallel y$. By (P5), $s_2 = \sum_{i < p}c_i^py^i$ with $c_i \in \mathbb{F}_0$, so $ds_2 = f\,dy$ with $f = \sum_{1 \le i < p}ic_i^py^{i-1}$, by (K2) and (K3). Since $ds_2 \ne 0$, $f \ne 0$. By (B1), $\mathbb{F}_0$ satisfies (A) of Section 6.22 with $\kappa = k$, and Lemma 6.22.3 gives $f = c^p(1 + u)$ with $c \in \mathbb{F}_0^\times$ and $\nu(u) > 0$. Then $d(s_2 - c^py) = c^pu\,dy$, and Proposition 6.19.3, parts 1 and 3, gives $d_0(s_2) = |ds_2| = p\nu(c) + d_0(y)$ and $d_0(s_2 - c^py) = p\nu(c) + \nu(u) + d_0(y) > d_0(s_2)$. So $s_2 \parallel y$.

By (G), Corollary 6.13.10 applies to $s_2$. In its case 1 there is a regular system of parameters $(x_*, y_*)$ of some $R_n$ with $\mathbb{F}_0^p(s_2) = \mathbb{F}_0^p(y_*)$, and $(y_*, x_*)$ is a positive rational coordinate system, so a system in either order. Then $y_* \notin \mathbb{F}_0^p$, $s_2 \parallel y_*$, and we take $(y, y') = (y_*, x_*)$. In its case 2 there are a positive rational coordinate system $(y_1, y_2)$ and $n_1, n_2 \in \{1, \dots, p - 1\}$ with $\mathbb{F}_0^p(s_2) = \mathbb{F}_0^p(y_1^{n_1}y_2^{n_2})$. Put $n_0 = \gcd(n_1, n_2)$, $a = n_1/n_0$, $b = n_2/n_0$ and $N = y_1^ay_2^b$. As in Case 2 of the proof of Theorem 6.24.5, which here uses only (P5), $N \notin \mathbb{F}_0^p$ and $\mathbb{F}_0^p(N) = \mathbb{F}_0^p(s_2)$. So $s_2 \parallel N$. Also $\nu(N) > 0$. Choose integers $c', d'$ with $ad' - bc' = 1$. Lemma 6.24.4, part 1, which needs no types, gives $N''$ such that $(N, N'')$ is a rational coordinate system in either order, and we take $(y, y') = (N, N'')$. In both cases $g \parallel s_2 \parallel y$, so $g \parallel y$ by Lemma 6.22.2, part 2. $\square$

**Theorem 6.24.12 (ties with two terms and a primitive vector).** Assume (G) and (B1). Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a tie with two terms.

1. Let the tie be mixed, $A(s) = \{pb, a_1\}$ with $a_1 \notin p\mathbb{Z}^J$, and assume that $v = a_1 - pb$ is primitive. Then $s \in \mathcal{S}(\mathbb{F})$.
2. Let the tie be pure, $A(s) = \{pb, pb'\}$, and assume that $v = b' - b$ is primitive. Then $s \in \mathcal{S}(\mathbb{F})$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It has the status of Corollary 6.13.10, through Lemma 6.24.11 and Theorem 6.24.5, and it depends on Proposition 6.24.1, Lemma 6.21.12, Lemmas 6.16.7 and 6.16.17, Propositions 6.16.4, 6.16.18 and 6.16.19, Corollary 6.15.5, Remark 6.12.5 and Proposition 6.11.11, with their status. It does not use (U2), and so it does not use Theorem 3.48.7.

This statement is not in Lean.

*Proof.* (1) Put $\delta = d(s)$. By the text before Lemma 6.24.11 it is enough to show $s_A \in \mathcal{S}(\mathbb{F})$. Since $e_{pb}(s) = \delta$ is finite, $g_{pb} \notin \mathbb{F}_0^p$, and since $e_{a_1}(s)$ is finite, $g_{a_1} \ne 0$. Lemma 6.24.11 gives a rational coordinate system $(y, y')$ of $\mathbb{F}_0$ in either order and $c \in \mathbb{F}_0^\times$ with $d_0(g_{pb} - c^py) > d_0(g_{pb})$. Remove the term $r_1 = (g_{pb} - c^py)z^{pb}$ as in the text before Lemma 6.24.11. Then
$$s_A - r_1 = c^pyz^{pb} + g_{a_1}z^{a_1} = (cz^b)^p(y + qz^v), \qquad q = g_{a_1}/c^p \in \mathbb{F}_0^\times.$$
The element $s_A - r_1$ is not in $\mathbb{F}^p$, so $s_* = y + qz^v$ is not in $\mathbb{F}^p$, and by Proposition 6.11.11, part 3, $s_A - r_1 \in \mathcal{S}$ if and only if $s_* \in \mathcal{S}$. Since $v$ is primitive, there is $\kappa \in \mathbb{Z}^J$ with $v \cdot \kappa = 1$. Put $Z_j = q^{\kappa_j}z_j$ and $w'_j = w_j + \kappa_j\nu(q)$. By Proposition 6.16.19, part 3, $w'$ is independent modulo $\Gamma_0 \otimes \mathbb{Q}$ and $\mathbb{F} = \mathbb{F}_0\langle Z\rangle$ with the weights $w'$. Also $Z^v = q^{v \cdot \kappa}z^v = qz^v$, so $s_* = y + Z^v$. By Proposition 6.16.4, part 1, for the data $\mathbb{F}_0$, $(y, y')$, $w'$ and $Z$, the family $(y, y', Z)$ is a rational coordinate system of $\mathbb{F}$, with $T = y$. Since $Z^v \in k(Z)$, $k(s_*, y', Z) = k(y, y', Z)$, and the values $\nu(y')$ and $w'_j$ are those of the system $(y, y', Z)$, so they are linearly independent over $\mathbb{Q}$. By Remark 6.12.5, part 2, $(s_*, y', Z)$ is a rational coordinate system of $\mathbb{F}$ with $T = s_*$, and $s_* \in \mathcal{S}$ by Proposition 6.11.11, part 4. So $s \in \mathcal{S}(\mathbb{F})$.

(2) By Proposition 6.24.1, part 2, $D_0$ meets two different cosets of $\Gamma_0$. Theorem 6.24.5 gives a rational coordinate system $(\xi_0, \xi_1)$ in either order with $\delta_0 - \delta_1 \notin \Gamma_0$, where $\delta_l = d_0(\xi_l)$. So Lemma 6.21.12 applies to $\mathbb{F}_0$ with $m = 1$ and $\zeta = (\xi_0, \xi_1)$, and each $h \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ has a type $i \in \{0, 1\}$ in the sense of that lemma, with $d_0(h) \in \delta_i + \Gamma_0$. The distances $d_0(g_{pb})$ and $d_0(g_{pb'})$ lie in different cosets of $\Gamma_0 \otimes \mathbb{Q}$ (Proposition 6.24.1, part 2), so $g_{pb}$ has a type $i$ and $g_{pb'}$ has the other type $i'$. By Lemma 6.21.12, part 2, which uses (B1), $g_{pb} = c^p\xi_i + h_1$ and $g_{pb'} = e^p\xi_{i'} + h_2$ with $c, e \in \mathbb{F}_0^\times$, $d_0(h_1) > d_0(g_{pb})$ and $d_0(h_2) > d_0(g_{pb'})$. Remove the two terms $h_1z^{pb}$ and $h_2z^{pb'}$ one after the other, as in the text before Lemma 6.24.11. This gives
$$(cz^b)^p\bigl(\xi_i + q^p\xi_{i'}z^{pv}\bigr), \qquad q = e/c,$$
and as in part 1 it is enough to show $s_* = \xi_i + q^p\xi_{i'}z^{pv} \in \mathcal{S}$. Take $\kappa$ with $v \cdot \kappa = 1$ and $Z_j = q^{\kappa_j}z_j$. Then $Z^{pv} = q^pz^{pv}$ and $s_* = \xi_i + \xi_{i'}Z^{pv}$. The pair $(\xi_i, \xi_{i'})$ is a rational coordinate system, because $(\xi_0, \xi_1)$ is one in either order. As in part 1, $(\xi_i, \xi_{i'}, Z)$ and then $(s_*, \xi_{i'}, Z)$ are rational coordinate systems of $\mathbb{F}$, and $s_* \in \mathcal{S}$ by Proposition 6.11.11, part 4. $\square$

**Proposition 6.24.13 (ties with two terms and a vector that is not primitive).** Assume (G) and (B1). Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a tie with two terms, let $v$ be as in Theorem 6.24.12, and let $v = nv_0$ with $v_0$ primitive and $n \ge 2$.

1. Let the tie be mixed. Then $p \nmid n$. Let $(y, y')$, $c$ and $q = g_{a_1}/c^p$ be as in the proof of Theorem 6.24.12, part 1. If $\nu(q) \in n\Gamma_0 + \mathbb{Z}\nu(y')$, then $s \in \mathcal{S}(\mathbb{F})$.
2. Let the tie be pure, and let $\xi_i$, $\xi_{i'}$, $c$, $e$ and $q = e/c$ be as in the proof of Theorem 6.24.12, part 2. If $\nu(q) \in n\Gamma_0 + \mathbb{Z}\nu(\xi_{i'})$ or $\nu(q) \in n\Gamma_0 + \mathbb{Z}\nu(\xi_i)$, then $s \in \mathcal{S}(\mathbb{F})$.
3. Write $n = p^hn'$ with $p \nmid n'$. Then $n\Gamma_0 = n'\Gamma_0$. In particular, if $n$ is a power of $p$, then the condition of part 2 holds, and each element with a pure tie whose vector is $p^hv_0$ with $v_0$ primitive lies in $\mathcal{S}(\mathbb{F})$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It has the status of Theorem 6.24.12, and it uses Lemmas 6.16.7 and 6.16.17 and Corollary 6.15.5, with their status.

This statement is not in Lean.

*Proof.* (1) Since $v \notin p\mathbb{Z}^J$, $p \nmid n$. As in the proof of Theorem 6.24.12, part 1, it is enough to show $s_* = y + qz^v \in \mathcal{S}$, and $s_* \notin \mathbb{F}^p$. Write $\nu(q) = n\varphi + j\nu(y')$ with $\varphi \in \Gamma_0$ and $j \in \mathbb{Z}$, and choose $f \in \mathbb{F}_0^\times$ with $\nu(f) = \varphi$. Then $q/(y'^jf^n)$ has the value $0$; let $\rho \in k^\times$ be its residue, so $q = \rho y'^jf^n(1 + u)$ with $\nu(u) > 0$. Take $\kappa$ with $v_0 \cdot \kappa = 1$, and put $Z_j = f^{\kappa_j}z_j$. By Proposition 6.16.19, part 3, $\mathbb{F} = \mathbb{F}_0\langle Z\rangle$ with independent weights $w'$, and the numbers $e_a$ do not change. Now $Z^v = f^nz^v$, so $s_* = s_0 + r_2$ with
$$s_0 = y + \rho y'^jZ^v, \qquad r_2 = \rho uy'^jZ^v.$$
In the coordinates $Z$ the element $r_2$ has one coefficient that is not $0$, at $v \notin p\mathbb{Z}^J$, and $e_v(r_2) = \nu(u) + e_v(s_*)$. By Lemma 6.16.7, part 3, $\operatorname{dist}(r_2, \mathbb{F}^p) = e_v(r_2) > e_v(s_*) \ge d(s_*)$. By (D2) and Corollary 6.15.5, $s_0 = s_* - r_2$ is not in $\mathbb{F}^p$, and $s_* \in \mathcal{S}$ if and only if $s_0 \in \mathcal{S}$. Since $\rho y'^jZ^v \in k(y', Z)$, we have $k(s_0, y', Z) = k(y, y', Z)$, and as in the proof of Theorem 6.24.12 the family $(s_0, y', Z)$ is a rational coordinate system of $\mathbb{F}$, so $s_0 \in \mathcal{S}$. The constant $\rho$ needs no normalization (compare Remark 6.21.18, part 2).

(2) First let $\nu(q) = n\varphi + j\nu(\xi_{i'})$, and write $q = \rho\xi_{i'}^jf^n(1 + u)$ as in part 1. Then $q^p = \rho^p\xi_{i'}^{pj}f^{pn}(1 + u^p)$. With $Z_j = f^{\kappa_j}z_j$ and $v_0 \cdot \kappa = 1$ we get $Z^{pv} = f^{pn}z^{pv}$, and $s_* = \xi_i + q^p\xi_{i'}z^{pv} = s_0 + r_2$ with
$$s_0 = \xi_i + \rho^p\xi_{i'}^{pj+1}Z^{pv}, \qquad r_2 = \rho^pu^p\xi_{i'}^{pj+1}Z^{pv}.$$
By Lemma 6.16.17, part 2, $e_{pv}(s_*) = pj\nu(\xi_{i'}) + d_0(\xi_{i'}) + pv \cdot w'$, because $\nu(1 + u) = 0$, and $e_{pv}(r_2) = p\nu(u) + e_{pv}(s_*)$. The element $r_2$ has no other coefficient that is not $0$. So $\operatorname{dist}(r_2, \mathbb{F}^p) > e_{pv}(s_*) \ge d(s_*)$ by Lemma 6.16.7, part 3, and Corollary 6.15.5 reduces the claim to $s_0$. Since $k(s_0, \xi_{i'}, Z) = k(\xi_i, \xi_{i'}, Z)$, the end of the proof of Theorem 6.24.12, part 2, gives $s_0 \in \mathcal{S}$. Now let $\nu(q) \in n\Gamma_0 + \mathbb{Z}\nu(\xi_i)$. The element of the proof of Theorem 6.24.12, part 2, is also $(ez^{b'})^p(\xi_{i'} + q^{-p}\xi_iz^{-pv})$. This is the first case with $b$ and $b'$ exchanged, $i$ and $i'$ exchanged, the vector $-v = n(-v_0)$ and $q^{-1}$ in place of $q$, and $\nu(q^{-1}) \in n\Gamma_0 + \mathbb{Z}\nu(\xi_i)$. The pair $(\xi_{i'}, \xi_i)$ is a rational coordinate system, because $(\xi_0, \xi_1)$ is one in either order. So the first case applies.

(3) By (B1), $p^h\Gamma_0 = \Gamma_0$, so $n\Gamma_0 = n'p^h\Gamma_0 = n'\Gamma_0$. If $n = p^h$, then $n\Gamma_0 = \Gamma_0$ contains $\nu(q)$, and part 2 applies. $\square$

**Proposition 6.24.14 (ties on one line through (UP) for $m = 2$).** Assume (U2). Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a tie, and put $A = A(s)$. Assume that there are $pb \in A \cap p\mathbb{Z}^J$ and a primitive vector $c_0 \in \mathbb{Z}^J$ with $a - pb \in \mathbb{Z}c_0$ for each $a \in A$. Then $s \in \mathcal{S}(\mathbb{F})$. This holds for each tie with two terms, for each tie with three terms whose vectors $v_1, v_2$ (as in Step 2 of the proof of Theorem 6.21.16) are linearly dependent over $\mathbb{Q}$, and for each tie if $|J| = 1$. It uses neither (G) nor (B1).

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Remark 6.21.21, parts 3 and 4, on Remark 6.11.14, part 2, on Proposition 6.16.18, part 2, and on Proposition 6.11.11, part 3, with their status. Part 4 of Remark 6.21.21 uses Proposition 6.16.6, part 1, and it had no check by a second person. So the proposition depends on Theorem 3.48.7 and on Proposition 3.50.7. Proposition 3.50.7 uses Theorem 3.47.2 in case (a) when the value group is not finitely generated, and this is so for the field $\mathbb{B}$ under (B1).

This statement is not in Lean.

*Proof.* By Proposition 6.16.18, part 2, it is enough to show $s_A \in \mathcal{S}(\mathbb{F})$, and $s_A \notin \mathbb{F}^p$. Since $c_0$ is primitive, it is part of a basis $c_0, c_1, \dots, c_{r-1}$ of $\mathbb{Z}^J$, with $r = |J|$. Put $Y_0 = z^{c_0}$, and let $\mathbb{B}$ be the closure of $\mathbb{F}_0(Y_0)$ in $\mathbb{F}$, as in Remark 6.21.21, part 3. Write $a - pb = k_ac_0$ with $k_a \in \mathbb{Z}$ for $a \in A$. Then
$$s_A = (z^b)^p\,h, \qquad h = \sum_{a \in A}g_aY_0^{k_a} \in \mathbb{F}_0(Y_0) \subseteq \mathbb{B}.$$
Since $s_A \notin \mathbb{F}^p$, also $h \notin \mathbb{F}^p$. Remark 6.21.21, part 4, says that (UP) for $\mathbb{B}$, which is (U2) for this field of rational rank $2$, gives $\mathbb{B} \setminus \mathbb{F}^p \subseteq \mathcal{S}(\mathbb{F})$, and that this part needs no hypothesis on $\mathbb{F}_0$ beyond the rational rank one and the analytic regime; its proof does not use (B1) to (B3). So $h \in \mathcal{S}(\mathbb{F})$, and $s_A \in \mathcal{S}(\mathbb{F})$ by Proposition 6.11.11, part 3. For a tie with two terms, $A = \{pb, a'\}$ with $pb \in p\mathbb{Z}^J$ (Proposition 6.16.18, part 1), and $a' - pb$ is an integer multiple of a primitive vector. For a tie with three terms, $A - pb = \{0, pv_1, v_2\}$, and if $v_1$ and $v_2$ are linearly dependent, they lie on one line through $0$ in $\mathbb{Q}^J$, and the integer points of this line are the group $\mathbb{Z}c_0$ for a primitive vector $c_0$. If $|J| = 1$, take $c_0 = 1$. $\square$

Proposition 6.24.14 decides each tie with two terms, by a change of the base and (U2). Theorem 6.24.12 and Proposition 6.24.13 decide a part of these ties by explicit coordinates, with (G) and (B1) and without (U2). So the method of explicit coordinates is a second proof for these ties, which does not use Theorem 3.48.7.

### Ties with three terms

In this subsection we assume (G) and (B1). Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a tie with three terms. By Proposition 6.24.1, part 3, $D_0$ meets two different cosets of $\Gamma_0$, and $A(s) = \{pb, pb', a_1\}$ with $b \ne b'$ and $a_1 \notin p\mathbb{Z}^J$. Fix a rational coordinate system $(\xi_0, \xi_1)$ of Theorem 6.24.5, with $\xi_0$ as the member $T$ and $\xi_1$ as the member $X_1$. Then (B1) and (B2) of Section 6.21 hold for it, so part 1 and Steps 1 and 2 of the proof of Theorem 6.21.16 apply: they use only (B1) and (B2), through Lemma 6.21.12, part 2. Step 1 gives $\lambda_a \in \mathbb{F}_0^\times$ for $a \in \{pb, pb'\}$, and Step 2, with the base index $pb$, gives the type $i$ of $g_{pb}$, the other type $i'$, and
$$v_1 = b' - b, \quad v_2 = a_1 - pb, \quad f_1 = \lambda_{pb'}/\lambda_{pb}, \quad f_2 = g_{a_1}/\lambda_{pb}^p.$$
The other base index $pb'$ exchanges the roles of $b$ and $b'$ and of $i$ and $i'$. We use this condition on the values, for the choices of Step 1. The values $\nu(f_1)$ and $\nu(f_2)$ do not depend on these choices, because $d_0(g_a) = p\nu(\lambda_a) + \delta_{i(a)}$ for $a \in \{pb, pb'\}$. So (B3') does not depend on them.

- (B3') There are $\varphi \in \Gamma_0^J$ and integers $j_1, j_2$ with $\nu(f_l) = j_l\nu(\xi_{i'}) + v_l \cdot \varphi$ for $l = 1, 2$.

When $v_1$ and $v_2$ are linearly independent and (B3) holds, Lemma 6.21.15 with $\xi = \xi_{i'}$ gives (B3'), with $\varphi = \nu(\psi)$.

**Proposition 6.24.15 (ties with three terms under (B3')).** Assume (G) and (B1). Let $s \in \mathbb{F} \setminus \mathbb{F}^p$ have a tie with three terms, with the notation above, and assume that (B3') holds for one of the two base indices. Then $s \in \mathcal{S}(\mathbb{F})$. The vectors $v_1$ and $v_2$ need not be linearly independent.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It has the status of Corollary 6.13.10, through Theorem 6.24.5, and it depends on Proposition 6.24.1, part 3, on Lemma 6.21.12 and on Theorem 6.21.16 and its proof, with their status. It does not use (U2).

This statement is not in Lean.

*Proof.* Choose the base index for which (B3') holds, and call it $pb$. We follow the proof of Theorem 6.21.16, parts 2 and 3, with the system $(\xi_0, \xi_1)$ of Theorem 6.24.5.

Steps 1 and 2 are unchanged. They use Lemma 6.21.12, part 2, which needs only (B1) and (B2), together with Proposition 6.16.18, Corollary 6.15.5, Lemma 6.16.7, Lemma 6.16.17, part 4, and Proposition 6.11.11, part 3. They give $s \in \mathcal{S}$ if and only if $s'' \in \mathcal{S}$, where $s'' = \xi_i + f_1^p\xi_{i'}z^{pv_1} + f_2z^{v_2}$, and the equations (2) of that proof. The remark in Step 2 that $v_1$ and $v_2$ are linearly independent is used only in Step 3, for Lemma 6.21.15.

Step 3 is the only step where (B3') replaces (B3). Choose $\psi_j \in \mathbb{F}_0^\times$ with $\nu(\psi_j) = \varphi_j$. By (B3'), $f_l/(\xi_{i'}^{j_l}\psi^{v_l})$ has the value $0$. Let $\rho_l \in k^\times$ be its residue. Then $f_l = \rho_l\xi_{i'}^{j_l}\psi^{v_l}(1 + \sigma_l)$ with $\nu(\sigma_l) > 0$, for $l = 1, 2$. This is the normal form that Lemma 6.21.15 gives under (B3), and the rest of Step 3 is unchanged: $Z_j = \psi_jz_j$, $w'_j = w_j + \nu(\psi_j)$, and $s'' = s_0 + r_2$ with the elements $s_0$ and $r_2$ of Step 3.

Step 4 is unchanged. It uses the normal form, the equations (2), Proposition 6.16.19, part 3, Lemma 6.16.7 and Lemma 6.16.17, part 2, and the fact that the indices $0$, $pv_1$ and $v_2$ are pairwise different, which holds because $v_1 \ne 0$ and $v_2 \notin p\mathbb{Z}^J$. It does not use the linear independence of $v_1$ and $v_2$. The residues $\rho_l$ stay in $s_0$ (Remark 6.21.18, part 2).

Step 5 uses (B3) only to know that $(\xi_i, \xi_{i'})$ is a rational coordinate system of $\mathbb{F}_0$ with $\xi_i$ as the first member, for $i = 0$ and for $i = 1$. Theorem 6.24.5 gives this, because $(\xi_0, \xi_1)$ is a system in either order. The rest of Step 5 is unchanged: Proposition 6.16.4, part 1, for $\mathbb{F}_0\langle Z\rangle$, Remark 6.12.5, part 2, and Proposition 6.11.11, part 4, give $s_0 \in \mathcal{S}$. Going back through Steps 4, 2 and 1 gives $s \in \mathcal{S}(\mathbb{F})$.

This agrees with the proof of Remark 6.21.19, part 2, which says that Steps 3 to 5 use only the normal form and not the linear independence of $v_1$ and $v_2$. $\square$

**Lemma 6.24.16 (two cases of (B3')).** In the setting of Proposition 6.24.15, let $v_1$ and $v_2$ be linearly independent over $\mathbb{Q}$, and put $L = \mathbb{Z}v_1 + \mathbb{Z}v_2$.

1. If $L$ is a direct summand of $\mathbb{Z}^J$, then (B3') holds for both base indices, with $j_1 = j_2 = 0$.
2. If $\Gamma_0$ is divisible, then (B3') holds for both base indices, with $j_1 = j_2 = 0$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It is elementary.

This statement is not in Lean.

*Proof.* For the base index $pb'$ the vectors are $-v_1$ and $v_2 - pv_1$ (proof of Remark 6.21.19, part 3). They are linearly independent and generate the same group $L$. So it is enough to treat one base index, with any $f_1, f_2 \in \mathbb{F}_0^\times$.

(1) Extend $v_1, v_2$ to a basis of $\mathbb{Z}^J$. The dual basis for the product $a \cdot a'$ gives $\kappa_1, \kappa_2 \in \mathbb{Z}^J$ with $v_l \cdot \kappa_{l'} = 1$ for $l = l'$ and $0$ otherwise. Put $\varphi = \nu(f_1)\kappa_1 + \nu(f_2)\kappa_2 \in \Gamma_0^J$. Then $v_l \cdot \varphi = \nu(f_l)$.

(2) The group $L$ is free on $v_1, v_2$, so there is a homomorphism $\theta \colon L \to \Gamma_0$ with $\theta(v_l) = \nu(f_l)$. A divisible abelian group is an injective $\mathbb{Z}$-module, so $\theta$ extends to a homomorphism $\Theta \colon \mathbb{Z}^J \to \Gamma_0$. Let $\varphi_j$ be the value of $\Theta$ at the $j$-th unit vector. Then $v \cdot \varphi = \Theta(v)$ for each $v \in \mathbb{Z}^J$, so $v_l \cdot \varphi = \nu(f_l)$. The proof uses no property of $f_1$ and $f_2$, and so no named hypothesis. $\square$

A divisible group $\Gamma_0$ satisfies (B1). We know no base field $\mathbb{F}_0$ with $\Gamma_0$ divisible for which $D_0$ meets two cosets of $\Gamma_0$.

**Corollary 6.24.17 (one coset).** If $D_0$ lies in one coset of $\Gamma_0$, then no element of $\mathbb{F} \setminus \mathbb{F}^p$ has a pure tie or a tie with three terms. If $D_0 \subseteq \Gamma_0 \otimes \mathbb{Q}$, then no element of $\mathbb{F} \setminus \mathbb{F}^p$ has a tie.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Proposition 6.24.1 and Remark 6.16.11, with their status.

This statement is not in Lean.

*Proof.* The first claim is Proposition 6.24.1, parts 2 and 3. The second claim is Remark 6.16.11, part 5. $\square$

**Corollary 6.24.18 (the final statement).** Assume (G), (B1) and (U2). Let $\mathbb{F}_0$ be a rational complete field of rational rank one of the analytic regime, and let $\mathbb{F} = \mathbb{F}_0\langle z\rangle$ be as in Definition 6.16.2, with $J$ finite and not empty. Then each $s \in \mathbb{F} \setminus \mathbb{F}^p$ lies in $\mathcal{S}(\mathbb{F})$, except possibly when $s$ has a tie with three terms whose vectors $v_1, v_2$ are linearly independent over $\mathbb{Q}$ and (B3') fails for both base indices. So $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$ in each of these cases: $\Gamma_0$ is divisible; $D_0$ lies in one coset of $\Gamma_0$; $|J| = 1$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Theorem 6.24.5, Propositions 6.24.1, 6.24.14 and 6.24.15, Lemma 6.24.16 and Corollary 6.24.17, and on Theorem 6.16.10 with Proposition 6.16.6 and Corollary 6.15.5. So it depends on Corollary 6.13.10, on Remark 6.11.14, part 2, on Remark 6.21.21, parts 3 and 4, and on Theorem 6.21.16 and its proof, with their status. So it depends on the readings (G1) to (G4), on the quoted Theorem 6.13.4 and Proposition 6.13.5, on Theorem 3.48.7, and on Proposition 3.50.7, which uses Theorem 3.47.2 in case (a) when the value group is not finitely generated. This is so for the field $\mathbb{B}$ of Proposition 6.24.14 under (B1).

This statement is not in Lean.

*Proof.* Let $s \in \mathbb{F} \setminus \mathbb{F}^p$. If $s$ has no tie, Theorem 6.16.10 gives $s \in \mathcal{S}(\mathbb{F})$, with (UP) for $\mathbb{F}_0$ from Corollary 6.13.10 under (G). By Proposition 6.24.1, part 1, a tie has two or three terms. A tie with two terms, and a tie with three terms whose vectors are linearly dependent, are decided by Proposition 6.24.14. A tie with three terms for which (B3') holds for one base index is decided by Proposition 6.24.15. This leaves only the exception of the statement. If $\Gamma_0$ is divisible, Lemma 6.24.16, part 2, gives (B3') for both base indices when $v_1, v_2$ are independent. If $D_0$ lies in one coset, there is no tie with three terms (Corollary 6.24.17). If $|J| = 1$, any two vectors of $\mathbb{Z}^J$ are linearly dependent. $\square$

For $|J| = 1$ the field $\mathbb{F}$ has the rational rank $2$, and the last case is (U2) itself. For $|J| \ge 2$ the fields $\mathbb{F}_0\langle z\rangle$ are special fields of rational rank at least $3$: their value group is $\Gamma_0 \oplus \bigoplus_j\mathbb{Z}w_j$, their valuation is the Gauss valuation on the spectator coordinates, and their base has rational rank one. Corollary 6.24.18 says nothing about general fields of rational rank at least $3$. The exception needs $|J| \ge 2$, so $m \ge 3$. It is the case in which the change of the base of Remark 6.21.21 would need (UP) for a base of rational rank $3$, because the indices of the tie span a group of rank $2$.

**Remark 6.24.19 (the form without (U2)).** Assume (G) and (B1), but do not assume (U2). Then $s \in \mathcal{S}(\mathbb{F})$ for each $s \in \mathbb{F} \setminus \mathbb{F}^p$ in these cases: $s$ has no tie; $s$ has a tie with two terms whose vector is primitive; $s$ has a tie with two terms that satisfies the value condition of Proposition 6.24.13; $s$ has a tie with three terms for which (B3') holds for one base index. The other ties with two terms, and the ties with three terms for which (B3') fails for both base indices, whether $v_1, v_2$ are independent or not, are not decided by these arguments.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It has the status of Corollary 6.13.10, and it does not use Theorem 3.48.7.

This statement is not in Lean.

*Proof.* No tie: Theorem 6.16.10 with (UP) for $\mathbb{F}_0$ from Corollary 6.13.10. Ties with two terms: Theorem 6.24.12 and Proposition 6.24.13. Ties with three terms: Proposition 6.24.15. None of these proofs uses (U2). $\square$

### The case $\Gamma_0 \ne p\Gamma_0$

**Lemma 6.24.20 (the index of $p\Gamma_0$).** Let $\Gamma_0 \subseteq \mathbb{R}$ be a group of rational rank one. Then $\dim_{\mathbb{F}_p}\Gamma_0/p\Gamma_0 \le 1$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It is elementary.

This statement is not in Lean.

*Proof.* Let $\gamma, \gamma' \in \Gamma_0$, with classes $\bar\gamma, \bar\gamma'$. Since the rational rank is one, there are coprime integers $a, b$, not both $0$, with $a\gamma = b\gamma'$. If $p \nmid a$, then $\bar\gamma = (b/a)\bar\gamma'$ in the $\mathbb{F}_p$-space $\Gamma_0/p\Gamma_0$. If $p \mid a$, then $p \nmid b$, and $b\gamma' = a\gamma \in p\Gamma_0$, so $\bar\gamma' = 0$. In both cases $\bar\gamma$ and $\bar\gamma'$ are linearly dependent. $\square$

**Corollary 6.24.21 (these fields are not in the open class).** Assume $\Gamma_0 \ne p\Gamma_0$. Then $\dim_{\mathbb{F}_p}\Gamma_0/p\Gamma_0 = 1$ and $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = 1 + |J| = m$. So neither $\mathbb{F}_0$ nor $\mathbb{F}$ is in the open class, and $\mathcal{S}(\mathbb{F}_0) = \mathbb{F}_0 \setminus \mathbb{F}_0^p$ and $\mathcal{S}(\mathbb{F}) = \mathbb{F} \setminus \mathbb{F}^p$ by Proposition 6.12.1, part 2.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Proposition 6.16.4, part 5, and on Proposition 6.12.1, part 2, with their status; part 2 of Proposition 6.12.1 depends on Theorem 5.1.1, which uses Theorem 3.47.2 in case (a) when the value group is not finitely generated.

This statement is not in Lean.

*Proof.* By Lemma 6.24.20, $\dim\Gamma_0/p\Gamma_0 \le 1$, and it is not $0$. By Proposition 6.16.4, part 5, $\dim\Gamma/p\Gamma = 1 + |J|$, and $\mathbb{F}$ has the rational rank $m = 1 + |J|$ (Proposition 6.16.4, part 1). The open class asks for $\dim\Gamma/p\Gamma < m$. Proposition 6.12.1, part 2, applies to both fields. $\square$

So for $\Gamma_0 \ne p\Gamma_0$ this section gives no new case of (UP). The next two statements describe the ties and the directions in this case.

**Proposition 6.24.22 (no ties with three terms).** Assume $\Gamma_0 \ne p\Gamma_0$. Then no element of $\mathbb{F} \setminus \mathbb{F}^p$ has a tie with three terms.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Propositions 6.19.14 and 6.24.1, with their status.

This statement is not in Lean.

*Proof.* Take $g \in \mathbb{F}_0$ with $\nu(g) \in \Gamma_0 \setminus p\Gamma_0$. Then $g \notin \mathbb{F}_0^p$, and by (E2) with $b = 0$, $d_0(g) = \nu(g) \in \Gamma_0$. So $D_0$ meets the coset $\Gamma_0$. By Proposition 6.19.14, part 4, with $m_0 = 1$, $D_0$ lies in at most two cosets of $\Gamma_0$. So the distances that are not in $\Gamma_0 \otimes \mathbb{Q}$ lie in one coset $\alpha + \Gamma_0$. Let $s$ have a tie with three terms. By Proposition 6.24.1, part 3, the two distances $d_0(g_{pa})$ and $d_0(g_{pb})$ are not in $\Gamma_0 \otimes \mathbb{Q}$, so they lie in $\alpha + \Gamma_0$, and so in one coset of $\Gamma_0 \otimes \mathbb{Q}$. This contradicts Proposition 6.19.14, part 1. $\square$

The paragraph on pure ties and mixed ties at the end of Section 6.16 shows that for $\Gamma_0 \ne p\Gamma_0$ each distance outside $\Gamma_0 \otimes \mathbb{Q}$ gives a pure tie for a suitable weight. So in this case a pure tie occurs for a suitable weight as soon as $D_0 \not\subseteq \Gamma_0 \otimes \mathbb{Q}$, and a tie with three terms never occurs.

**Proposition 6.24.23 (the form with a fixed pair fails).** Assume $\Gamma_0 \ne p\Gamma_0$.

1. If $s, y \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ and $s \parallel y$, then $d_0(s) - d_0(y) \in p\Gamma_0$.
2. Each of the $p - 1$ classes of $\Gamma_0/p\Gamma_0$ that are not $0$ contains $d_0(s)$ for some $s \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$.
3. Let $t, x \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$. If $p \ge 5$, some $s \in \mathbb{F}_0 \setminus \mathbb{F}_0^p$ has neither the direction of $t$ nor the direction of $x$. The same holds for $p = 3$, unless $d_0(t), d_0(x) \in \Gamma_0$ and their classes are the two classes of $\Gamma_0/3\Gamma_0$ that are not $0$. It holds for $p = 2$, unless $d_0(t)$ or $d_0(x)$ lies in $\Gamma_0 \setminus 2\Gamma_0$.

Status: it is new in this text. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. It depends on Lemma 6.22.2 and Lemma 6.24.20, with their status.

This statement is not in Lean.

*Proof.* (1) This is Lemma 6.22.2, part 1, for $\mathbb{F}_0$.

(2) By Lemma 6.24.20, $\Gamma_0/p\Gamma_0$ has $p$ elements. Let $\gamma \in \Gamma_0 \setminus p\Gamma_0$, and take $s \in \mathbb{F}_0$ with $\nu(s) = \gamma$. Then $s \notin \mathbb{F}_0^p$, and $d_0(s) = \gamma$ by (E2) with $b = 0$.

(3) By part 1, an element with the direction of $t$ has its distance in $d_0(t) + p\Gamma_0$. This set is disjoint from $\Gamma_0$ if $d_0(t) \notin \Gamma_0$, and it is one class of $\Gamma_0/p\Gamma_0$ otherwise. The same holds for $x$. So the distances in $\Gamma_0$ of the elements with the direction of $t$ or of $x$ meet at most two classes, and these are the classes of $d_0(t)$ and $d_0(x)$ when these numbers lie in $\Gamma_0$. By part 2 all the $p - 1$ classes that are not $0$ are met by distances. For $p \ge 5$, $p - 1 > 2$. For $p = 3$, both classes that are not $0$ must be the classes of $d_0(t)$ and $d_0(x)$. For $p = 2$, the class that is not $0$ must be the class of $d_0(t)$ or of $d_0(x)$. $\square$

Proposition 6.24.23 does not decide the property of pairs of directions when $\Gamma_0 \ne p\Gamma_0$, because that property lets the pair depend on $g$ and $h$. Proposition 6.24.8 uses Lemma 6.21.12, part 2, which needs $\Gamma_0 = p\Gamma_0$, and Theorem 6.22.5 assumes (A) (compare Problem 6.22.25). Lemmas 6.24.2 to 6.24.4 and Theorem 6.24.5 do not use $\Gamma_0 = p\Gamma_0$, and they hold in this case.

### What this section does not prove

- It does not prove (UP) for any general field of rational rank $m \ge 3$. Theorem 7.14.1 solves Problem 6.11.13 by another route. The fields $\mathbb{F}_0\langle z\rangle$ with $|J| \ge 2$ are special fields of rational rank at least $3$, and nothing in this section applies to general fields of rational rank at least $3$.
- It does not prove local uniformization or resolution of singularities in characteristic $p$ in any new case, and in particular not in dimension $4$ or more.
- It does not prove Theorem 6.24.5 without (G). Without (G) we do not know whether $D_0$ can meet two cosets of $\Gamma_0$ while each rational coordinate system has its two distances in one coset.
- It does not decide the property of pairs of directions when $\Gamma_0 \ne p\Gamma_0$. For $p = 2$ and $p = 3$ it does not decide the form with a fixed pair in the exceptional cases of Proposition 6.24.23, part 3.
- It does not decide, without (U2), the ties with two terms whose vector is not primitive and that fail the value conditions of Proposition 6.24.13. One idea is to replace $q$ by an element of $k(\xi_0, \xi_1)$ with the same value. This does not change the value conditions, and the new element $s_0$ is then not linear in $\xi_i$, so Step 5 of the proof of Theorem 6.21.16 does not apply to it directly. An iteration might repair this, but we did not prove the contraction that it needs.
- It does not decide the ties with three terms whose vectors $v_1, v_2$ are linearly independent and for which (B3') fails for both base indices, with or without (U2). These ties need $|J| \ge 2$, so $m \ge 3$.
- It does not decide, without (U2), the ties with three terms on one line for which (B3') fails for both base indices.
- It does not study how the cases 1 and 2 of Corollary 6.13.10 (the cases (R) and (N) of Lemma 6.13.2, part 6) for two elements of different types behave along one quadratic sequence, and it claims nothing about this. Theorem 6.24.5 uses Corollary 6.13.10 for one element only.
- It does not decide whether some base field has $D_0$ in one coset of $\Gamma_0$ outside $\Gamma_0 \otimes \mathbb{Q}$, or whether the norms of the forms can meet two cosets of $\Gamma_0$ while $D_0$ meets one.
- It does not decide whether a base field with $\Gamma_0$ divisible and with $D_0$ in two cosets of $\Gamma_0$ exists. We know no example.
- It does not remove Theorem 3.47.2 in case (a) from Proposition 6.24.14. Under (B1) the value group of the field $\mathbb{B}$ is not finitely generated, so Remark 6.11.14, part 2, uses this case for $\mathbb{B}$ through Proposition 3.50.7. We use Remark 6.11.14, part 2, with its status.

### Status

- Every statement of this section is new in this text. The numbered statements had one line by line check inside the project by a reader of the project who did not write them, and no false step was found. The repairs of that check are in the text: one step in the proof of Lemma 6.24.2, part 2, the dependences in the status lines, and four sentences of the text between the statements. The check took the cited statements of the other sections as given, with their status. No outside expert has read the section, and it is not in a journal.
- Proposition 6.24.1, Lemmas 6.24.2 to 6.24.4, Proposition 6.24.7, Lemma 6.24.16, Corollary 6.24.17, Lemma 6.24.20 and Propositions 6.24.22 and 6.24.23 use no named hypothesis. Proposition 6.24.8 and Remark 6.24.10 use (B1).
- Theorem 6.24.5 has the status of Corollary 6.13.10: it depends on the quoted Theorem 6.13.4 and Proposition 6.13.5 and on the readings (G1) to (G4), through Theorem 6.13.9. It does not use (B1). Corollary 6.24.9, Lemma 6.24.11, Theorem 6.24.12, Propositions 6.24.13 and 6.24.15 and Remark 6.24.19 use (G) and (B1), and they have the same status. They do not use (U2) or Theorem 3.48.7.
- Proposition 6.24.14 and Corollary 6.24.18 use (U2), so they depend on Remark 6.11.14, part 2, with its status: on Theorem 3.48.7 and the results of Cossart and Piltant and of Cossart, Jannsen and Saito that Section 3.48 quotes, and on Proposition 3.50.7, which uses Theorem 3.47.2 in case (a) when the value group is not finitely generated. This is so for the field $\mathbb{B}$ under (B1). Corollary 6.24.18 also uses (G) and (B1).
- Corollary 6.24.21 depends on Proposition 6.12.1, part 2, with its status.
- The proofs take these statements of other sections as given, with their status: Lemma 6.11.9, Proposition 6.11.11, Remark 6.11.14, Lemma 6.12.3, Remark 6.12.5, Proposition 6.12.1, Lemmas 6.13.1 and 6.13.2, Corollary 6.13.10, Corollary 6.15.5, Propositions 6.16.3, 6.16.4, 6.16.6, 6.16.18 and 6.16.19, Lemmas 6.16.7 and 6.16.17, Theorem 6.16.10, Remark 6.16.11, Propositions 6.19.3, 6.19.8 and 6.19.14, Lemma 6.19.4, Theorem 6.19.5, Lemma 6.21.12, Lemma 6.21.15, Theorem 6.21.16 and its proof, Remarks 6.21.18, 6.21.19 and 6.21.21, Definitions 6.22.1 and 6.22.4, Lemmas 6.22.2 and 6.22.3, Theorem 6.22.5 and Corollary 6.22.8. The text between the statements also cites Theorem 6.20.15 and Corollaries 6.20.16 and 6.21.20.
- No statement of this section is in Lean, and the map has no nodes for them.

### Notes and references

The types of Lemma 6.24.2 come from the norm of the differentials of Section 6.19: over a base of rational rank one whose distances meet two cosets, each form has the coset of its norm as a type, and the types behave like a grading of the two-dimensional space of the forms. Lemmas 6.24.3 and 6.24.4 are linear algebra for this grading. Theorem 6.24.5 combines this linear algebra with the normal form of Giraud on surfaces, through Corollary 6.13.10, and it runs that corollary on one element of the second type only. The directions are those of Section 6.22, and the treatment of the ties follows the method of Section 6.21, with Theorem 6.24.5 in place of the coordinate condition (B2) and the condition (B3') in place of the divisible groups of (B3). The second method for the ties on one line is the change of the base of Remark 6.21.21 with (UP) for $m = 2$. We do not claim that these statements are new in the literature.

- [Gir83] J. Giraud, Forme normale d'une fonction sur une surface de caractéristique positive, Bull. Soc. Math. France 111 (1983), 109 to 124. Used: the normal form on surfaces, through Corollary 6.13.10 and its quoted Theorem 6.13.4 and Proposition 6.13.5, in Theorem 6.24.5 and Lemma 6.24.11.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions and the fact that a dense subfield has the same value group and residue field, through (F4) and the results of Sections 6.11, 6.16 and 6.19.
