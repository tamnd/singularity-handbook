---
title: Hidden coordinates and a trinomial face
nodes: [SG000000BV, SG000000CC, SG000000CD, SG000000CE, SG0000001J]
sources: [CJS20, Ful93, Kol07, Mat, Har]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Hidden coordinates and a trinomial face

Section 12.27 treats the degenerate faces of $F$ that are powers of binomials. A binomial $\chi^{m_0} - \lambda$ becomes a coordinate after a change of the torus, and then the face is a power of a coordinate. Problem 12.27.31, part 1, asks what to do when a degenerate face is a power of a polynomial with three or more terms. Its smallest instance is
$$F = z^p + (w^2 - y^3 - x^6)^2 + w^5, \qquad x^\gamma = x^a y^b,$$
and Proposition 12.27.15, part 3, shows that (T1') and (T3) of Definition 12.27.2 fail for it. In this section we prove the strong form of K1 for this instance, for all $p \ge 7$ and all $a, b \ge 0$ that are not both 0 (Theorem 12.28.19).

The idea is the route that Problem 12.27.31 names: make $q = w^2 - y^3 - x^6$ a new coordinate $s$. We embed $\mathbb{A}^4$, after a first toric stage, as the graph of $q$ in a toric variety of dimension 5, and we do the second toric stage there. The face $(w^2 - y^3 - x^6)^2$ of $F$ becomes the face $s^2$ of $P = z^p + s^2 + w^5$, which has no zero on the torus. Section 12.27 cannot do this with characters only: Proposition 12.28.14 shows that the zeros of $q$ on the torus form an irreducible variety that is not rational, so no choice of torus coordinates turns this face into a power of a binomial.

We state the method as a general theorem (Theorem 12.28.10, Theorem H) for any $F = P(x, q)$ with one non-degenerate polynomial $q$. Its hypotheses (H0) to (H4) are finite checks on faces. The last one, (H4), is a condition on pairs of faces in the torus of dimension 5. It replaces (T1'), (T2) and (T3). For the instance, (H4) has one exception, the face $z^p + w^4 + w^5$ of Example 12.27.1. It leaves one bad point $R_2$, and a second procedure at $R_2$ removes it. Then we give new proofs of case (S) (Corollary 12.28.21) and case (R) (Corollary 12.28.22) that use no β-structure, and we show that (H4) fails for Example 12.27.28 (Proposition 12.28.23). We end with an open question (Question 12.28.24).

We say which parts are proved by hand and which parts use a computer. All the proofs in this section are by hand. We cite two results and do not prove them: [Kol07, Theorem 68], through Theorem 12.25.7, and [CJS20, Theorem 0.3], through Theorem 12.16.14 and Lemma 12.16.68, part 5. We also use standard facts from [Har] and [Mat]. No item depends on a computer. Remark 12.28.25 describes the computer checks of the author and of two referees.

### Conventions

We keep the conventions of Section 12.25 (Section 12.25, Conventions) and of Section 12.27: the toric notation, the charts of a regular fan with the coordinates $T_i$, "linear on a cone", singular zeros, faces, and the strong form $\mathrm{Princ}_4$ of K1 with the two-sided bookkeeping of Lemma 12.16.68. We use Lemma 12.25.3 for regular fans of any support and for Laurent polynomials, as it is stated. A Laurent polynomial is *non-degenerate* if none of its faces $\operatorname{in}_v$, for $v$ in the closed orthant, $v = 0$ included, has a singular zero on the torus.

The letter $q$ is a polynomial in this section. So we write $u$ for a closed point, $\tilde x_c$ for the torus points of the pointwise test (Lemma 12.27.6), and $\xi$ for a point that is not closed. We use $N = M = \mathbb{Z}^4$ with the coordinates $x_1, \dots, x_4$, and $\hat N = N \oplus \mathbb{Z}$, $\hat M = M \oplus \mathbb{Z}$, with the new character $s = \chi^{(0, 1)}$ and the new ray $e_s = (0, 1)$. A weight on $\hat N$ is a pair $(v, t)$, where $t$ is the weight of $s$. We write $T$ for the torus of $N$ and $\hat T$ for the torus of $\hat N$. For a polynomial $h$ in $x_1, \dots, x_4$ (and $s$), $\operatorname{val}_h$ is the minimum of the weights of its monomials, and $\operatorname{in}_v h$ (or $\operatorname{in}_{(v, t)} h$) is the sum of its terms of minimal weight. For a cone $\tau$, $\operatorname{in}_\tau h$ is $\operatorname{in}_v h$ for $v$ in the relative interior of $\tau$. If $\operatorname{val}_h$ is linear on $\tau$, this does not depend on $v$, by Lemma 12.25.3, part 6.

A function $\min_i l_i$ with linear $l_i$ is linear on a convex cone $\tau$ if and only if one $l_i$ attains the minimum at each ray of $\tau$. (If it is linear, take an $l_i$ that attains it at a point of the relative interior. Then $l_i - \min$ is linear, at least 0 on $\tau$ and 0 at an interior point, so it is 0 on $\tau$.) In particular $\operatorname{val}_h$ is linear on $\tau$ if and only if $M(\tau) \ne \emptyset$ in Lemma 12.25.3.

### The setting

**Definition 12.28.1 (the setting).** Let $k$ be algebraically closed of characteristic $p \ge 0$. Let $F$ and $x^\gamma$ satisfy (T0) of Definition 12.27.2, and let $D$, $G$, $Z$, $\operatorname{val} = \operatorname{val}_F$, $g$, $\varphi$, $\mu$ and $J$ be as there. Let $q \in k[x_1, \dots, x_4]$ and $P \in k[x_1, \dots, x_4, s]$, and put $L = s - q$.

1. (H0) $q$ is non-degenerate.
2. (H1) $F = P(x, q)$.
3. (H2) $\operatorname{val}_F(v) = \operatorname{val}_P(v, \operatorname{val}_q(v))$ for each $v \in \mathbb{R}^4_{\ge 0}$.
4. (H3) For each cone $\tau \subseteq \mathbb{R}^4_{\ge 0}$ on which $\operatorname{val}_F$ is linear and for which $\operatorname{in}_\tau F$ is not a monomial, $\operatorname{val}_q$ is linear on $\tau$.
5. (H4) Let $(v, t) \in \mathbb{R}^4_{\ge 0} \times \mathbb{R}$ with $t \ge \operatorname{val}_q(v)$, and let $\zeta \in \hat T(k)$ be a common zero of $\operatorname{in}_{(v, t)} P$ and $\operatorname{in}_{(v, t)} L$ at which their differentials are linearly dependent. Then $t = \operatorname{val}_q(v)$, and $v$ lies in the relative interior of a face $\omega$ of the orthant on which $\mu$ and $\operatorname{val}_q$ are linear.
6. A face $\omega$ of the orthant is *exceptional* if (H4) occurs for it, that is, if there are $(v, t)$ and $\zeta$ as in (H4) with $v$ in the relative interior of $\omega$. Put
$$S_{\rm exc} = \operatorname{Sing} V(F) \cap \bigcup_{\omega \text{ exceptional}} O_\omega,$$
and let $B_H$ be the closure of $S_{\rm exc}$ in $\mathbb{A}^4$.
7. Let $\hat\gamma = (\gamma, 0)$, $\hat g(v, t) = g(v)$, $\hat\varphi = \hat g - \operatorname{val}_P$ and $\hat\mu = \min(\hat g, \operatorname{val}_P)$. Let $\hat J$ be the ideal generated by $\chi^{\hat\gamma} = x^\gamma$ and the monomials $\chi^n$ with $n$ a vertex of $\Gamma(P) \subseteq \mathbb{R}^5_{\ge 0}$.

Lean: none.

Two sets of weights occur. On $\mathbb{R}^4_{\ge 0}$ we have the functions of Section 12.27 for $F$. On $\mathbb{R}^5_{\ge 0}$ we have the same functions for $P$, with $x^\gamma$ seen as the character $\chi^{\hat\gamma}$. The two meet on the graph $t = \operatorname{val}_q(v)$: there, by (H2), $\hat\varphi = \varphi$ and $\hat\mu = \mu$ (Lemma 12.28.6). The fans below lie in the region $t \ge \operatorname{val}_q(v)$. There $\operatorname{val}_L(v, t) = \min(t, \operatorname{val}_q(v)) = \operatorname{val}_q(v)$, and
$$\operatorname{in}_{(v, t)} L = -\operatorname{in}_v q \ \text{ if } t > \operatorname{val}_q(v), \qquad \operatorname{in}_{(v, t)} L = s - \operatorname{in}_v q \ \text{ if } t = \operatorname{val}_q(v). \tag{12.28.1}$$
The hypothesis (H4) speaks of the pair $(\operatorname{in} P, \operatorname{in} L)$ because the divisor that we must make regular is, after the embedding, the complete intersection $V(L, P)$ of codimension 2. Such a complete intersection is singular at a point exactly where the two differentials are dependent (Theorem 12.28.10, step 4).

### The toric lemmas in any dimension

We use the toric lemmas of Section 12.27 in dimension 5. Their proofs do not use the dimension.

**Lemma 12.28.2 (the toric lemmas in any dimension).** Let $n \ge 1$, let $\Sigma$ be a regular fan in $\mathbb{R}^n$ with $|\Sigma| \subseteq \mathbb{R}^n_{\ge 0}$, let $h \in k[x_1, \dots, x_n]$ be nonzero, and let $\gamma \in \mathbb{Z}^n_{\ge 0}$. Define $\operatorname{val} = \operatorname{val}_h$, $g$, $\varphi$, $\mu$, $J$, G-side and D-side rays as in Definition 12.27.2 for $h$ and $x^\gamma$, let $H_\Sigma$ be the closure in $X_\Sigma$ of $V(h) \cap T_N$, and put
$$G_\Sigma = \sum_{\varphi(\rho) > 0} \varphi(\rho) E_\rho, \qquad D_\Sigma = H_\Sigma + \sum_{\varphi(\rho) < 0} (-\varphi(\rho)) E_\rho.$$
Then $D_\Sigma$ and $G_\Sigma$ are effective with no common component, $G_\Sigma - D_\Sigma = \operatorname{div}(x^\gamma / h)$, and parts 1 to 4 of Lemma 12.27.4 and Lemma 12.27.5 hold for $\Sigma$, $h$, $D_\Sigma$ and $G_\Sigma$. If $n = 4$, $h = F$ satisfies (T0) and $\Sigma$ is reached, then $(D_\Sigma, G_\Sigma)$ is the pair of Lemma 12.16.68 (Lemma 12.27.3).

Lean: none.

Status: proved here.

*Proof.* $H_\Sigma$ has no toric component, and a ray is not both G-side and D-side, so the two divisors have no common component. By Lemma 12.25.3, part 1, $\operatorname{div} h = H_\Sigma + \sum_\rho \operatorname{val}(\rho) E_\rho$ and $\operatorname{div} x^\gamma = \sum_\rho g(\rho) E_\rho$, so $G_\Sigma - D_\Sigma = \sum_\rho \varphi(\rho) E_\rho - H_\Sigma = \operatorname{div}(x^\gamma / h)$. The proofs of Lemma 12.27.4 and Lemma 12.27.5 use only these facts: the fan is regular, its support lies in the orthant, $\Gamma(h)$ lies in the orthant and so contains no line, each generator of $J$ has a weight at least 0 on the orthant, Lemma 12.25.3 for any regular fan, and the formulas for $D_\Sigma$ and $G_\Sigma$. In Section 12.27 these formulas come from Lemma 12.27.3. Here they are the definitions. The proofs do not use $n = 4$, (T0) or the fact that $\Sigma$ is reached. The last claim is Lemma 12.27.3. $\square$

### Stage M and the q-cones

The first stage is Stage M of Section 12.27, on $\mathbb{A}^4$. It makes $\mu$ linear on each cone, and after it the bad points of $D$ lie on the orbits of cones where $\operatorname{in} F$ is degenerate.

**Lemma 12.28.3 (Stage M).** Assume (T0) and (H4).

1. There are reached fans $\Sigma_0, \dots, \Sigma_m = \Sigma_M$, where $\Sigma_0$ is the orthant and $\Sigma_{i+1}$ is the star subdivision of $\Sigma_i$ at a cone $\tau_i$ on which $\mu$ is not linear, such that $\mu$ is linear on each cone of $\Sigma_M$. Each exceptional face $\omega$ is a cone of $\Sigma_M$, and the chart $U_\omega$ of $X_M = X_{\Sigma_M}$ maps by the identity onto the open set $U_\omega$ of $\mathbb{A}^4$. The image in $\mathbb{A}^4$ of each center $V(\tau_i)$ lies in $Z \cap V(J)$.
2. Call a cone $\tau \in \Sigma_M$ a *q-cone* if $\operatorname{val}_q$ is linear on $\tau$. The faces of a q-cone are q-cones. Put $W = \bigcup U_\tau$ over the q-cones $\tau$. Then $W$ is open in $X_M$, and $X_M$ is projective over $\mathbb{A}^4$.
3. Put $Z_M = \operatorname{Supp} D_M \cap \operatorname{Supp} G_M$, where $(D_M, G_M)$ is the pair of Lemma 12.16.68 on $X_M$. Assume also (H3). Then $Z_M$ is closed in $X_M$, and $Z_M \subseteq W$.

Lean: none.

Status: proved here, given Theorem 12.25.7.

*Proof.* Part 1. The proof of Proposition 12.27.7, part 1, applies word for word. It uses (T1') only to know that $\mu$ is linear on each exceptional face, and here (H4) gives this. The image of $V(\tau_i)$ lies in $Z$ by Lemma 12.16.68, part 3. Let $x^m$ be a generator of $J$. By Lemma 12.27.5 some ray $\rho$ of $\tau_i$ has $\langle \rho, m \rangle > 0$. In a chart that contains $\tau_i$, the pullback of $x^m$ is a monomial in the $T_l$ with a positive exponent at the coordinate of $\rho$, so it vanishes on $E_\rho \supseteq V(\tau_i)$.

Part 2. A face of $\tau$ is a cone on which $\operatorname{val}_q$ is the restriction of a linear function. $W$ is a union of open sets. $X_M \to \mathbb{A}^4$ is a composite of blowups, and each blowup is projective.

Part 3. $Z_M$ is an intersection of two closed sets. Let $u \in Z_M$ be a closed point, and let $u \in O_\tau$ with $\tau \in \Sigma_M$. The function $\mu$ is linear on $\tau$. By Lemma 12.27.4, part 4, $\tau$ has a G-side ray and no D-side ray, $M(\tau) \ne \emptyset$, and $D_M = H_M$ near $u$. So $\operatorname{val}_F$ is linear on $\tau$, and $u \in H_M$. Suppose that $\operatorname{in}_\tau F$ is a monomial $c \chi^n$. Then $M(\tau) = \{\chi^n\}$, and in the proof of Lemma 12.27.6 the polynomial $g = h_\tau(0, \dots, 0, T_{r+1}, \dots)$ is $c$ times a monomial in the coordinates $T_j$ that are units on $O_\tau$. So $h_\tau$ does not vanish on $O_\tau$, and $H_M \cap O_\tau = \emptyset$. This is false. So $\operatorname{in}_\tau F$ is not a monomial, and by (H3) $\tau$ is a q-cone. So $u \in U_\tau \subseteq W$. A point of $Z_M$ that is not closed has a closed point of $Z_M$ in its closure, and the open set $U_\tau$ that contains this closed point contains the point. $\square$

### The lifted fan and the graph

Now we build the toric variety of dimension 5. Over a q-cone $\tau$ the function $\operatorname{val}_q$ is linear, so the region $t \ge \operatorname{val}_q(v)$ over $\tau$ is a cone, and its lower face is a copy of $\tau$.

For a q-cone $\tau$ fix an exponent $m_q = m_q(\tau)$ of $q$ that attains $\operatorname{val}_q$ at each ray of $\tau$, so that $\operatorname{val}_q = \langle \cdot, m_q \rangle$ on $\tau$. If $\tau$ has the rays $\rho_1, \dots, \rho_k$, put
$$\operatorname{lift}(\tau) = \operatorname{cone}\big( (\rho_i, \operatorname{val}_q(\rho_i)) : i \le k \big), \qquad \hat\tau = \operatorname{lift}(\tau) + \mathbb{R}_{\ge 0} e_s = \{ (v, t) : v \in \tau, \ t \ge \operatorname{val}_q(v) \}.$$
The last equality holds because $\operatorname{val}_q$ is linear on $\tau$. Let $\hat\Sigma$ be the set of the cones $\operatorname{lift}(\tau)$ and $\hat\tau$ for all q-cones $\tau$. Put $S_\tau = \chi^{(-m_q, 1)}$ and $\tilde q_\tau = q / \chi^{m_q}$.

**Lemma 12.28.4 (the lifted fan and the graph).** Assume (T0), (H3) and (H4).

1. $\hat\Sigma$ is a regular fan in $\hat N_{\mathbb{R}}$ with $|\hat\Sigma| \subseteq \mathbb{R}^5_{\ge 0}$. The faces of $\hat\tau$ are the cones $\operatorname{lift}(\sigma)$ and $\hat\sigma$ for the faces $\sigma$ of $\tau$, and for q-cones $\tau, \tau'$
$$\hat\tau \cap \hat\tau' = (\tau \cap \tau')^\wedge, \qquad \operatorname{lift}(\tau) \cap \hat\tau' = \operatorname{lift}(\tau \cap \tau'), \qquad \operatorname{lift}(\tau) \cap \operatorname{lift}(\tau') = \operatorname{lift}(\tau \cap \tau').$$
2. $(m, k) \in \hat\tau^\vee$ if and only if $k \ge 0$ and $m + k m_q \in \tau^\vee$. So $k[\hat\tau^\vee \cap \hat M] = k[\tau^\vee \cap M][S_\tau]$, $U_{\hat\tau} = U_\tau \times \mathbb{A}^1_{S_\tau}$, and $U_{\operatorname{lift}(\tau)} = U_\tau \times \mathbb{G}_m$, the open set $S_\tau \ne 0$.
3. The projection $\hat N \to N$ gives a toric morphism $\pi \colon X_{\hat\Sigma} \to W$ with $\pi^{-1}(U_\tau) = U_{\hat\tau}$. There is a closed embedding $\Psi \colon W \to X_{\hat\Sigma}$ with $\pi \circ \Psi = \mathrm{id}_W$ and $\Psi^* \chi^{(m, k)} = \chi^m q^k$. On $U_\tau$ it is the graph of the regular function $\tilde q_\tau$.
4. Put $\widehat W = \Psi(W)$. Then $\widehat W \cap U_{\hat\tau} = V(\tilde L_\tau)$ with $\tilde L_\tau = S_\tau - \tilde q_\tau = \chi^{-(m_q, 0)} L$, $\widehat W \cap \hat T = V(L) \cap \hat T$, and $\widehat W$ is the closure of $V(L) \cap \hat T$ in $X_{\hat\Sigma}$. Also $\Psi^* P = F$ and $\Psi^* \chi^{\hat\gamma} = x^\gamma$. For a ray $\rho$ of a q-cone, $\Psi^* T_{\operatorname{lift}(\rho)} = T_\rho$ in the charts, so $\widehat W \cap E_{\operatorname{lift}(\rho)} = \Psi(E_\rho \cap W)$. And $\widehat W \cap E_{e_s}$ is the image of the strict transform of $V(q)$ in $W$.
5. $X_{\hat\Sigma}$ is quasi-projective over $k$ and over $\bar{\mathbb{Q}}$, the generators of $\hat J$ are regular on $X_{\hat\Sigma}$, and Theorem 12.25.7 applies to $(\hat\Sigma, \hat J)$.

Lean: none.

Status: proved here, given Theorem 12.25.7.

*Proof.* Part 1. The map $(v, t') \mapsto (v, \langle v, m_q \rangle + t')$ is a linear automorphism of $\hat N$, and it maps $\tau \times \mathbb{R}_{\ge 0}$ onto $\hat\tau$ and $\tau \times 0$ onto $\operatorname{lift}(\tau)$. So the faces of $\hat\tau$ are the images of the faces $\sigma \times 0$ and $\sigma \times \mathbb{R}_{\ge 0}$ of $\tau \times \mathbb{R}_{\ge 0}$, that is, $\operatorname{lift}(\sigma)$ and $\hat\sigma$. The rays $\rho_1, \dots, \rho_k$ are part of a basis of $N$ because $\tau$ is regular, so the rays $(\rho_i, \operatorname{val}_q(\rho_i))$ and $e_s$ are part of a basis of $\hat N$, and $\hat\tau$ is regular. Since $\tau \cap \tau'$ is a common face, it is a q-cone, and $\operatorname{val}_q$ is one function on $N_{\mathbb{R}}$, so the three intersections follow from the description of $\hat\tau$ and $\operatorname{lift}(\tau)$ as sets. They are faces of both cones. On the orthant $t \ge \operatorname{val}_q(v) \ge 0$, because $q$ is a polynomial.

Part 2. The cone $\hat\tau$ is generated by the $(\rho_i, \langle \rho_i, m_q \rangle)$ and $e_s$. The pairing of $(m, k)$ with $e_s$ is $k$, and with $(\rho_i, \langle \rho_i, m_q \rangle)$ it is $\langle \rho_i, m + k m_q \rangle$. So $(m, k) = (m + k m_q, 0) + k (-m_q, 1)$ with $m + k m_q \in \tau^\vee$ and $k \ge 0$. For $\operatorname{lift}(\tau)$ the condition $k \ge 0$ disappears, so $S_\tau$ is inverted.

Part 3. The projection maps each cone of $\hat\Sigma$ into a q-cone, so it gives a toric morphism to $X_{\Sigma_q} = W$, where $\Sigma_q$ is the fan of the q-cones. The cones of $\hat\Sigma$ that map into $\tau$ are the $\operatorname{lift}(\sigma)$ and $\hat\sigma$ with $\sigma$ a face of $\tau$, and these are the faces of $\hat\tau$. So $\pi^{-1}(U_\tau) = U_{\hat\tau}$. Each monomial $\chi^m$ of $q$ has $m - m_q \in \tau^\vee$, so $\tilde q_\tau \in \mathcal{O}(U_\tau)$. Define $\Psi$ on $U_\tau$ by $S_\tau \mapsto \tilde q_\tau$. Then $\Psi^* \chi^{(m, k)} = \chi^{m + k m_q} \tilde q_\tau^k = \chi^m q^k$. This formula does not depend on $\tau$, so the maps glue. $\Psi(W) \cap U_{\hat\tau} = \Psi(W) \cap \pi^{-1}(U_\tau) = \Psi(U_\tau)$ is the graph of $\tilde q_\tau$ in $U_\tau \times \mathbb{A}^1$, which is closed. So $\Psi(W)$ is closed, and $\Psi$ is a closed embedding.

Part 4. $\chi^{-(m_q, 0)} (s - q) = \chi^{(-m_q, 1)} - q / \chi^{m_q} = S_\tau - \tilde q_\tau$. A point of $\hat T$ lies over $T$ and has $s \ne 0$, so $\widehat W \cap \hat T$ is the set of the $(x, s) \in \hat T$ with $s = q(x)$, that is $V(L) \cap \hat T$. The set $W$ is irreducible, because it is open in $X_M$, so $\widehat W$ is irreducible. It meets $\hat T$, so it is the closure of $\widehat W \cap \hat T$. By (H1), $\Psi^* P = P(x, q) = F$. For the charts, let $\tau$ be a q-cone with the rays $\rho_1, \dots, \rho_k$, complete them to a basis of $N$ by $\nu_{k+1}, \dots, \nu_4$, and let $m_1, \dots, m_4$ be the dual basis. Then $(\rho_i, \langle \rho_i, m_q \rangle)$, $(\nu_j, \langle \nu_j, m_q \rangle)$ and $e_s$ form a basis of $\hat N$, and its dual basis is $(m_1, 0), \dots, (m_4, 0)$ and $(-m_q, 1)$. So $T_{\operatorname{lift}(\rho_i)} = \chi^{(m_i, 0)}$, and $\Psi^*$ of it is $\chi^{m_i} = T_{\rho_i}$. The last claim follows from $\widehat W \cap E_{e_s} \cap U_{\hat\tau} = \Psi(V(\tilde q_\tau))$.

Part 5. $X_{\hat\Sigma}$ is the total space of a line bundle over $W$. Indeed $\pi^{-1}(U_\tau) = U_{\hat\tau} = U_\tau \times \mathbb{A}^1_{S_\tau}$ with $S_\tau = \chi^{(-m_q, 1)}$, and on $U_\tau \cap U_{\tau'} = U_{\tau \cap \tau'}$ we have $S_\tau = \chi^{(m_q' - m_q, 0)} S_{\tau'}$, where $m_q' = m_q(\tau')$ and $m_q' - m_q$ vanishes on $\tau \cap \tau'$ (both equal $\operatorname{val}_q$ there), so $\chi^{m_q' - m_q}$ is a unit on $U_{\tau \cap \tau'}$. The total space of a line bundle $\mathcal{L}$ on $W$ is open in the projective bundle $\mathbb{P}(\mathcal{O} \oplus \mathcal{L})$, which is projective over $W$ [Har, II, Section 7]. $W$ is open in $X_M$, and $X_M$ is projective over $\mathbb{A}^4$ (a composite of blowups). So $X_{\hat\Sigma}$ is quasi-projective, over $\bar{\mathbb{Q}}$ as over $k$, and Theorem 12.25.7 applies to $(\hat\Sigma, \hat J)$. The generators of $\hat J$ are characters with exponents in $\mathbb{Z}^5_{\ge 0}$, and $|\hat\Sigma|$ lies in the orthant, so they are regular on $X_{\hat\Sigma}$. $\square$

### Transversality

The embedded 4-fold $\widehat W$ is the hypersurface $V(L)$. Its faces are $-\operatorname{in}_v q$ and $s - \operatorname{in}_v q$, and neither has a singular zero on the torus. This makes $\widehat W$ and all its strict transforms transversal to the orbits, and the toric blowups of $X_{\hat\Sigma}$ restrict to blowups of the 4-fold along regular centers.

**Lemma 12.28.5 (transversality).** Assume (T0), (H0), (H3) and (H4). Let $\Sigma'$ be a fan obtained from $\hat\Sigma$ by finitely many star subdivisions, and let $\widehat W'$ be the closure of $V(L) \cap \hat T$ in $X_{\Sigma'}$.

1. $\widehat W'$ is the strict transform of $\widehat W$, and it is irreducible.
2. Let $\gamma' \in \Sigma'$ with the rays $\rho_1, \dots, \rho_r$, and use the coordinates $T_1, \dots, T_5$ of $U_{\gamma'}$. Then $\operatorname{val}_L$ is linear on $\gamma'$, $\widehat W' \cap U_{\gamma'} = V(\tilde L)$ with $\tilde L = L / \chi^{n_L}$ for a monomial $\chi^{n_L} \in M_L(\gamma')$, and at each closed point $u \in \widehat W' \cap O_{\gamma'}$ the differentials $d\tilde L(u), dT_1(u), \dots, dT_r(u)$ are linearly independent.
3. $\widehat W'$ is regular. For $\gamma \in \Sigma'$, the scheme $\widehat W' \cap V(\gamma)$ is empty or regular of pure codimension $\dim \gamma$ in $\widehat W'$. Its connected components are its irreducible components, and they are pairwise disjoint.
4. Let $\gamma \in \Sigma'$ with $\dim \gamma \ge 2$, and let $\Sigma''$ be the star subdivision at $\gamma$. Then the strict transform of $\widehat W'$ in $X_{\Sigma''}$ is the closure of $V(L) \cap \hat T$ there, and it is the blowup of $\widehat W'$ along $\widehat W' \cap V(\gamma)$, that is, the result of the blowups of $\widehat W'$ along the components of $\widehat W' \cap V(\gamma)$, one at a time, in any order.

Lean: none.

Status: proved here, given Theorem 12.25.7.

*Proof.* Part 1. The morphism $X_{\Sigma'} \to X_{\hat\Sigma}$ is a composite of blowups (Lemma 12.25.3, part 5), and it is an isomorphism over $\hat T$. By Lemma 12.28.4, part 4, $\widehat W$ is irreducible and meets $\hat T$, so its strict transform is the closure of the preimage of $\widehat W \cap \hat T = V(L) \cap \hat T$. The set $V(L) \cap \hat T$ is isomorphic to $T \setminus V(q)$ by $(x, s) \mapsto x$, so it is irreducible.

Part 2. On $|\hat\Sigma|$ we have $\operatorname{val}_L = \operatorname{val}_q(v)$, which is linear on each cone of $\hat\Sigma$, and each cone of $\Sigma'$ lies in a cone of $\hat\Sigma$. So $\operatorname{val}_L$ is linear on $\gamma'$, and $M_L(\gamma') \ne \emptyset$. By Lemma 12.25.3, part 1, $\tilde L$ is a unit times $L_{\gamma'}$, and $\widehat W' \cap U_{\gamma'} = V(\tilde L)$. Put $l_0 = \tilde L(0, \dots, 0, T_{r+1}, \dots, T_5)$. As in the proof of Lemma 12.27.6, $\operatorname{in}_{\gamma'} L$ is a monomial times $l_0$ on the torus. Suppose that the differentials are dependent at $u$. Since $T_i(u) = 0$ for $i \le r$, and setting $T_1, \dots, T_r$ to 0 commutes with $\partial / \partial T_j$ for $j > r$, we get $l_0(u) = 0$ and $\partial l_0 / \partial T_j (u) = 0$ for $j > r$. The polynomial $l_0$ does not depend on $T_1, \dots, T_r$. So the torus point $\tilde x_1$ with $T_i = 1$ for $i \le r$ and $T_j = T_j(u)$ for $j > r$ is a singular zero of $\operatorname{in}_{\gamma'} L$. Let $(v, t)$ be in the relative interior of $\gamma'$. Then $t \ge \operatorname{val}_q(v)$, and by Lemma 12.25.3, part 6, and (12.28.1), $\operatorname{in}_{\gamma'} L$ is $-\operatorname{in}_v q$ or $s - \operatorname{in}_v q$. A singular zero $(x, s)$ of $-\operatorname{in}_v q$ on $\hat T$ gives the singular zero $x$ of $\operatorname{in}_v q$ on $T$, which (H0) excludes. The derivative of $s - \operatorname{in}_v q$ in $s$ is 1. This is a contradiction.

Part 3. By part 2, $d\tilde L(u) \ne 0$ at each closed point $u$ of $\widehat W'$, so $\widehat W'$ is regular at its closed points, and so at all its points [Mat, Theorem 19.3]. Let $u$ be a closed point of $\widehat W' \cap V(\gamma)$, and let $u \in O_{\gamma'}$. Then $\gamma$ is a face of $\gamma'$, and near $u$ the scheme $\widehat W' \cap V(\gamma)$ is $V(\tilde L, T_i : \rho_i \in \gamma)$. By part 2 these $1 + \dim \gamma$ differentials are independent at $u$. So the scheme is regular at $u$, of codimension $\dim \gamma$ in $\widehat W'$. A regular noetherian scheme has local rings that are domains, so two of its irreducible components do not meet. So its connected components are its irreducible components.

Part 4. The first claim is part 1 for $\Sigma''$. By [Har, II, Corollary 7.15], the strict transform of the closed subscheme $\widehat W'$ under the blowup of $X_{\Sigma'}$ along $V(\gamma)$ (Lemma 12.25.3, part 5) is the blowup of $\widehat W'$ along the scheme $\widehat W' \cap V(\gamma)$. By part 3 this scheme is the disjoint union of its components. A blowup along a disjoint union is local, so it is the composite of the blowups along the components, in any order. The blowup along one component is an isomorphism near the others. $\square$

### Stage Q and the restriction of the pair

On the lifted cones the new functions agree with the old ones.

**Lemma 12.28.6 (lifts).** Assume (H2). Let $\tau$ be a q-cone and $v \in \tau$. Then $\operatorname{val}_P(v, \operatorname{val}_q(v)) = \operatorname{val}_F(v)$, so $\hat\varphi = \varphi$ and $\hat\mu = \mu$ on $\operatorname{lift}(\tau)$, through $v \mapsto (v, \operatorname{val}_q(v))$. In particular $\hat\mu$ is linear on each cone $\operatorname{lift}(\tau)$.

Lean: none.

Status: proved here.

*Proof.* The first claim is (H2), and $\hat g(v, t) = g(v)$. The map $v \mapsto (v, \operatorname{val}_q(v))$ is linear on $\tau$, and $\mu$ is linear on $\tau$ because $\tau \in \Sigma_M$. $\square$

*Stage Q.* By Lemma 12.28.4, part 5, Theorem 12.25.7 gives fans $\hat\Sigma = \hat\Sigma_0, \hat\Sigma_1, \dots, \hat\Sigma_r = \Sigma_Q$, where $\hat\Sigma_{i+1}$ is the star subdivision of $\hat\Sigma_i$ at a cone $\gamma_i$ with $\dim \gamma_i \ge 2$ on which $\hat\mu$ is not linear, and $\hat\mu$ is linear on each cone of $\Sigma_Q$. Let $\widehat W_i$ be the closure of $V(L) \cap \hat T$ in $X_{\hat\Sigma_i}$, and let $(\hat D_i, \hat G_i)$ be the pair of Lemma 12.28.2 on $X_{\hat\Sigma_i}$ for $h = P$ and $\chi^{\hat\gamma}$. Put $W_0 = W$, and let $W_{i+1}$ be the blowup of $W_i$ along the components of the image of $\widehat W_i \cap V(\gamma_i)$, one at a time. By Lemma 12.28.5, part 4, we identify $W_i$ with $\widehat W_i$, and $W_0$ with $\widehat W_0 = \widehat W$ by $\Psi$. Let $X_{M, i}$ be $W_i$ glued with $X_M \setminus Z_M$ along $W \setminus Z_M$. Theorem 12.28.10 shows that this is well defined, that the blowups are blowups of $X_{M, i}$, and that they continue the sequence of Lemma 12.16.68.

The lifted cones and the exceptional faces are not touched by Stage Q. The restriction lemma uses this, so we prove it first.

**Lemma 12.28.7 (lifts persist).** Assume (T0) and (H0) to (H4).

1. For each q-cone $\tau$ and each $i$, $\operatorname{lift}(\tau)$ is a cone of $\hat\Sigma_i$.
2. Let $\omega$ be exceptional. Then $\omega$ is a q-cone of $\Sigma_M$, and $\operatorname{lift}(\omega)$ is a cone of each $\hat\Sigma_i$. The chart $U_{\operatorname{lift}(\omega)}$ of $X_{\hat\Sigma_i}$ maps isomorphically onto the chart $U_{\operatorname{lift}(\omega)}$ of $X_{\hat\Sigma}$, and $U_{\operatorname{lift}(\omega)} \cap \widehat W_i = \Psi(U_\omega \cap \{\tilde q_\omega \ne 0\})$.
3. The composite $U_{\operatorname{lift}(\omega)} \cap \widehat W_i \to W \to X_M \to \mathbb{A}^4$ is an open embedding onto $U_\omega \cap \{\tilde q_\omega \ne 0\}$. It maps $E_{\operatorname{lift}(e_j)} \cap \widehat W_i$ into $\{x_j = 0\}$ for $e_j \in \omega$, and $O_{\operatorname{lift}(\omega)}$ onto an open part of $O_\omega$.

Lean: none.

Status: proved here, given Theorem 12.25.7.

*Proof.* Part 1. Suppose that $\operatorname{lift}(\tau) \in \hat\Sigma_i$. If $\gamma_i \subseteq \operatorname{lift}(\tau)$, then $\gamma_i = \gamma_i \cap \operatorname{lift}(\tau)$ is a face of $\operatorname{lift}(\tau)$, because both are cones of $\hat\Sigma_i$. By Lemma 12.28.6, $\hat\mu$ is linear on $\operatorname{lift}(\tau)$, so it is linear on each face, and it is not linear on $\gamma_i$. So $\operatorname{lift}(\tau)$ does not contain $\gamma_i$. A star subdivision at $\gamma_i$ changes only the cones that contain $\gamma_i$, so $\operatorname{lift}(\tau) \in \hat\Sigma_{i+1}$.

Part 2. By Lemma 12.28.3, part 1, $\omega \in \Sigma_M$, and by (H4), $\operatorname{val}_q$ is linear on $\omega$. Part 1 applies to $\omega$ and to its faces. The chart $U_{\operatorname{lift}(\omega)}$ is the union of the orbits of the faces of $\operatorname{lift}(\omega)$, which are the lifts of the faces of $\omega$. All of them are cones of $\hat\Sigma_i$ and of $\hat\Sigma$, so the toric morphism $X_{\hat\Sigma_i} \to X_{\hat\Sigma}$ is the identity on this chart. So $U_{\operatorname{lift}(\omega)} \cap \widehat W_i$ is the closure of $V(L) \cap \hat T$ in $U_{\operatorname{lift}(\omega)}$, that is, $U_{\operatorname{lift}(\omega)} \cap \widehat W$. By Lemma 12.28.4, parts 2 and 3, this is the graph of $\tilde q_\omega$ over the set where $S_\omega = \tilde q_\omega \ne 0$.

Part 3. The projection $\pi$ is an isomorphism from the graph onto $U_\omega \cap \{\tilde q_\omega \ne 0\}$, and $U_\omega \subseteq X_M$ maps by the identity onto $U_\omega \subseteq \mathbb{A}^4$ (Lemma 12.28.3, part 1). By Lemma 12.28.4, part 4, $T_{\operatorname{lift}(e_j)}$ restricts to $T_{e_j} = x_j$. The orbit $O_{\operatorname{lift}(\omega)} = O_\omega \times \mathbb{G}_m$ maps onto $O_\omega$. $\square$

**Lemma 12.28.8 (restriction of the pair).** Assume (T0) and (H0) to (H4). Let $0 \le i \le r$, and assume that the blowups of the steps before $i$ make $X_{M, i} \to X_M$ a sequence of Lemma 12.16.68 for $(X_M, D_M, G_M)$, with the pair $(D_i, G_i)$ on $X_{M, i}$. Then, on $W_i = \widehat W_i$,
$$D_i|_{W_i} = \hat D_i|_{\widehat W_i}, \qquad G_i|_{W_i} = \hat G_i|_{\widehat W_i}.$$

Lean: none.

Status: proved here, given Theorem 12.25.7.

*Proof.* Step 1 (Cartier divisors). The divisors $\hat D_i$ and $\hat G_i$ are Cartier on the regular $X_{\hat\Sigma_i}$. No component of their supports contains $\widehat W_i$: the toric divisors do not, because $\widehat W_i$ meets $\hat T$, and $\hat H_i$ does not, because $P$ restricts to $\Psi^* P = F \ne 0$ on $\widehat W_i \cap \hat T$. So the restrictions are effective Cartier divisors on $\widehat W_i$, which is regular by Lemma 12.28.5.

Step 2 (the difference). By Lemma 12.28.2, $\hat G_i - \hat D_i = \operatorname{div}(\chi^{\hat\gamma} / P)$. Its restriction to $\widehat W_i$ is the divisor of the restriction of $\chi^{\hat\gamma} / P$, which is the pullback of $x^\gamma / F$ under $\widehat W_i \to \widehat W \cong W \to \mathbb{A}^4$ (Lemma 12.28.4, part 4). So it is $\rho_i^*(G - D)$, where $\rho_i \colon X_{M, i} \to \mathbb{A}^4$ is the composite.

Step 3 (no toric component of $\hat H_i$ on the G-side). Let $\rho$ be a ray of $\hat\Sigma_i$ with $\hat\varphi(\rho) > 0$, and let $C$ be a component of $E_\rho \cap \widehat W_i$. We show that $C \not\subseteq \hat H_i$. Suppose that $C \subseteq \hat H_i$. By Lemma 12.28.5, part 3, $C$ has codimension 1 in $\widehat W_i$, and $\widehat W_i \cap V(\gamma')$ has codimension at least 2 for each cone $\gamma' \supsetneq \operatorname{cone}(\rho)$. So $C \cap O_\rho$ is dense in $C$. Use the chart $U_\rho$ with the coordinate $T_1$ for $\rho$, and write $\tilde L = L / \chi^{n_L}$ and $\tilde P = P / \chi^n$ with monomials in $M_L(\rho)$ and $M_P(\rho)$. Put $l_0 = \tilde L|_{T_1 = 0}$ and $p_0 = \tilde P|_{T_1 = 0}$, polynomials in $T_2, \dots, T_5$. Then $\operatorname{in}_\rho L$ and $\operatorname{in}_\rho P$ are monomials times $l_0$ and $p_0$ on the torus. The set $C \cap O_\rho$ is a component $C_0$ of the hypersurface $V(l_0)$ of $O_\rho \cong \mathbb{G}_m^4$, and $p_0$ vanishes on it. By Lemma 12.28.5, part 2, $V(l_0)$ is regular, so near a general point of $C_0$ the function $l_0$ generates the ideal of $C_0$, and $p_0 = h \, l_0$ there. So $dp_0 = h \, dl_0$ at the points of $C_0$ near it. For such a point and $c \in k^*$, let $\tilde x_c$ be the torus point with $T_1 = c$ and the other coordinates of the point. At $\tilde x_c$ both faces vanish, and their differentials are monomial multiples of $dp_0$ and $dl_0$, so they are dependent. The ray $\rho = (v, t)$ has $t \ge \operatorname{val}_q(v)$. So (H4) gives an exceptional face $\omega$ with $t = \operatorname{val}_q(v)$ and $v$ in the relative interior of $\omega$, that is, $\rho$ in the relative interior of $\operatorname{lift}(\omega)$. $\rho = \operatorname{lift}(\omega)$ because $\rho$ is a ray of $\hat\Sigma_i$ in the relative interior of the cone $\operatorname{lift}(\omega)$ of $\hat\Sigma_i$ (Lemma 12.28.7, part 2), and the relative interiors of two different cones of a fan are disjoint. So $\omega = \operatorname{cone}(e_j)$ for one $j$, and $\rho = \operatorname{lift}(e_j)$. By Lemma 12.28.6, $\hat\varphi(\rho) = \varphi(e_j) = \gamma_j - \operatorname{val}_F(e_j)$. $\operatorname{val}_F(e_j) = 0$ because $x_j \nmid F$ (T0). So $\gamma_j > 0$, and $\operatorname{val}_P(\rho) = 0$. On $U_{\operatorname{lift}(\omega)}$, $\hat H_i$ is $V(P)$ by Lemma 12.25.3, part 1, and by Lemma 12.28.7, part 3, the set $C \cap U_{\operatorname{lift}(\omega)}$, which is nonempty because it contains $C \cap O_\rho$, is an open part of $\{x_j = 0\} \cap V(F)$ in an open subset of $\mathbb{A}^4$. Then $V(F)$ contains a nonempty open subset of the irreducible hypersurface $\{x_j = 0\}$, so $x_j$ divides $F$. This contradicts (T0).

Step 4 (no common component). The components of $\hat G_i|_{\widehat W_i}$ are the components of the sets $E_\rho \cap \widehat W_i$ with $\hat\varphi(\rho) > 0$. The components of $\hat D_i|_{\widehat W_i}$ are the components of $\hat H_i \cap \widehat W_i$ and of the sets $E_\rho \cap \widehat W_i$ with $\hat\varphi(\rho) < 0$. A common component would be a component of $\hat H_i \cap \widehat W_i$ and of a G-side $E_\rho \cap \widehat W_i$, which step 3 excludes, or a component of $E_\rho \cap \widehat W_i$ and $E_{\rho'} \cap \widehat W_i$ with $\rho \ne \rho'$, which lies in $\widehat W_i \cap V(\operatorname{cone}(\rho, \rho'))$ and has codimension at least 2 by Lemma 12.28.5, part 3.

Step 5 (the pair). Two effective divisors with no common component are determined by their difference: they are its positive and its negative part. By Lemma 12.16.68, parts 1 and 4, the restrictions of $D_i$ and $G_i$ to the open set $W_i$ are effective with no common component, and their difference is $\rho_i^*(G - D)$. By steps 1, 2 and 4 the same holds for $\hat D_i|_{\widehat W_i}$ and $\hat G_i|_{\widehat W_i}$. So the pairs are equal. $\square$

**Lemma 12.28.9 (the centers of Stage Q).** Under the hypotheses of Lemma 12.28.8, let $C$ be a component of $\widehat W_i \cap V(\gamma_i)$. Then $C$ is regular, irreducible and closed in $\widehat W_i$, of codimension $\dim \gamma_i \ge 2$, and $C \subseteq \operatorname{Supp} D_i \cap \operatorname{Supp} G_i$. Its image in $\mathbb{A}^4$ lies in $Z \cap V(\Psi^* \hat J)$, where
$$\Psi^* \hat J = (x^\gamma) + (x^m q^k : (m, k) \text{ a vertex of } \Gamma(P)).$$
Also $\gamma_i$ has a ray $(v, t)$ with $t > \operatorname{val}_q(v)$.

Lean: none.

Status: proved here, given Theorem 12.25.7.

*Proof.* Regularity, irreducibility and the codimension: Lemma 12.28.5, part 3. Since $\hat\mu$ is not linear on $\gamma_i$, Lemma 12.28.2 with Lemma 12.27.4, part 3, gives $V(\gamma_i) \subseteq \operatorname{Supp} \hat D_i \cap \operatorname{Supp} \hat G_i$. More precisely, $V(\gamma_i)$ lies in $E_\rho$ for a G-side ray $\rho$, and in $E_{\rho'}$ for a D-side ray $\rho'$ or in $\hat H_i$. So $C$ lies in the supports of the restrictions, and by Lemma 12.28.8 in $\operatorname{Supp} D_i \cap \operatorname{Supp} G_i$. For the image, let $\chi^n$ be a generator of $\hat J$. By Lemma 12.28.2 with Lemma 12.27.5, some ray $\rho$ of $\gamma_i$ has $\langle \rho, n \rangle > 0$. So $\chi^n$ vanishes on $E_\rho \supseteq V(\gamma_i)$, and its restriction to $\widehat W_i$, the pullback of $\Psi^* \chi^n$, vanishes on $C$. The image lies in $Z$ by Lemma 12.16.68, part 3. For the last claim, suppose that each ray of $\gamma_i$ has $t = \operatorname{val}_q(v)$. The cone $\gamma_i$ lies in a cone $\hat\tau$ of $\hat\Sigma$, and the points of $\hat\tau$ with $t = \operatorname{val}_q(v)$ form its face $\operatorname{lift}(\tau)$. So $\gamma_i \subseteq \operatorname{lift}(\tau)$, and $\hat\mu$ is linear on $\gamma_i$ by Lemma 12.28.6. This is false. $\square$

### Theorem H

**Theorem 12.28.10 (Theorem H, re-embedding along a hidden coordinate).** Let $k$ be algebraically closed, and assume (T0) and (H0) to (H4) of Definition 12.28.1. Let $\Pi_H$ be Stage M (Lemma 12.28.3) followed by Stage Q, where each step of Stage Q is the blowup along the components of $\widehat W_i \cap V(\gamma_i)$, one at a time, on $W_i$ glued with $X_M \setminus Z_M$. Then $\Pi_H \colon X_N \to \mathbb{A}^4_k$ is a finite sequence of blowups of Lemma 12.16.68 for $D$ and $G$, with centers that are regular, irreducible and closed. The centers of Stage M map into $Z \cap V(J)$, and the centers of Stage Q map into $Z \cap V(\Psi^* \hat J)$. $D_N$ is regular at each point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ that does not lie over $B_H$. If $S_{\rm exc} = \emptyset$, then K1 holds for $(\mathbb{A}^4_k, (F, x^\gamma))$ in the strong form $\mathrm{Princ}_4$.

Lean: none.

Status: proved here, given Theorem 12.25.7 and Theorem 12.16.14.

*Proof.* Step 1 (Stage M). Lemma 12.28.3 gives $X_M \to \mathbb{A}^4$, a sequence of Lemma 12.16.68, with centers over $Z \cap V(J)$.

Step 2 (gluing and closedness). We show by induction on $i$ that $X_{M, i}$ is well defined and that $X_{M, i} \to X_M$ is a sequence of Lemma 12.16.68 for $(X_M, D_M, G_M)$. Let $C$ be a component of $\widehat W_i \cap V(\gamma_i)$. By Lemma 12.28.9 it is regular, irreducible, of codimension at least 2, closed in $W_i$, and it lies in $\operatorname{Supp} D_i \cap \operatorname{Supp} G_i$. By Lemma 12.16.68, part 3, with the start $(X_M, D_M, G_M)$, it lies in the preimage $T_i$ of $Z_M$ in $X_{M, i}$. The set $T_i$ is closed in $X_{M, i}$, and it lies in the open set $W_i$, because $Z_M \subseteq W$ (Lemma 12.28.3, part 3). By Lemma 12.27.10, part 2, $C$ is closed in $X_{M, i}$. So the blowup along $C$ is a blowup of $X_{M, i}$, equal to the blowup of $W_i$ along $C$ glued with the identity outside $C$. In particular the blowups are isomorphisms over $W \setminus Z_M$, and $X_{M, i+1}$ is $W_{i+1}$ glued with $X_M \setminus Z_M$. The conditions of Lemma 12.16.68 on a center are local, and they hold. The components of $\widehat W_i \cap V(\gamma_i)$ are disjoint (Lemma 12.28.5, part 3), so the blowup along one of them does not change the pair near the others, and each later component is still a center of Lemma 12.16.68. By Lemma 12.28.5, part 4, the result of step $i$ is $W_{i+1} = \widehat W_{i+1}$. The images of the centers are given by Lemma 12.28.9. Let $X_N = X_{M, r}$, with the pair $(D_N, G_N)$.

Step 3 (where the bad points can be). Let $u$ be a closed point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$. By Lemma 12.16.68, part 3, with the start $(X_M, D_M, G_M)$, $u$ lies over $Z_M \subseteq W$, so $u \in W_r = \widehat W_r$. By Lemma 12.28.8 the pair near $u$ is the restriction of $(\hat D_r, \hat G_r)$. Let $u \in O_\gamma$ with $\gamma \in \Sigma_Q$. The function $\hat\mu$ is linear on $\gamma$. By Lemma 12.28.2 with Lemma 12.27.4, part 4, $\gamma$ has a G-side ray and no D-side ray, $M_P(\gamma) \ne \emptyset$, and $\hat D_r = \hat H_r$ near $u$.

Step 4 (the criterion). Use the chart $U_\gamma$ with the coordinates $T_1, \dots, T_5$, where $\rho_1, \dots, \rho_d$ are the rays of $\gamma$. Let $\chi^n \in M_P(\gamma)$, and put $\tilde P = P / \chi^n$. Since $\operatorname{val}_P$ is linear on $\gamma$ and $\chi^n$ attains it at each ray, $\tilde P$ is regular on $U_\gamma$, and by Lemma 12.25.3, part 1, $\hat H_r \cap U_\gamma = V(\tilde P)$. By Lemma 12.28.5, $\widehat W_r \cap U_\gamma = V(\tilde L)$ with $d\tilde L(u) \ne 0$. So near $u$, $D_N$ is the subscheme $V(\tilde L, \tilde P)$ of the regular 5-fold $U_\gamma$, of codimension 2. By the Jacobian criterion, $D_N$ is not regular at $u$ if and only if $\tilde P(u) = 0$ and $d\tilde P(u) \in k \cdot d\tilde L(u)$.

Step 5 (passage to the torus). Suppose that $D_N$ is not regular at $u$, and let $d\tilde P(u) = \lambda \, d\tilde L(u)$. Put $p_0 = \tilde P(0, \dots, 0, T_{d+1}, \dots, T_5)$ and $l_0 = \tilde L(0, \dots, 0, T_{d+1}, \dots, T_5)$. As in the proof of Lemma 12.27.6, $\operatorname{in}_\gamma P$ and $\operatorname{in}_\gamma L$ are monomials times $p_0$ and $l_0$ on the torus. Restrict the relation to the directions $T_j$ with $j > d$: since $T_i(u) = 0$ for $i \le d$, we get $dp_0(u) = \lambda \, dl_0(u)$, and $p_0(u) = l_0(u) = 0$. (By Lemma 12.28.5, part 2, $dl_0(u) \ne 0$.) For $c \in (k^*)^d$ let $\tilde x_c$ be the torus point with $T_i = c_i$ for $i \le d$ and $T_j = T_j(u)$ for $j > d$. The polynomials $p_0$ and $l_0$ do not depend on $T_1, \dots, T_d$, so they vanish at $\tilde x_c$, and their differentials there are $dp_0(u)$ and $dl_0(u)$, which are dependent. So at $\tilde x_c$ the faces $\operatorname{in}_\gamma P$ and $\operatorname{in}_\gamma L$ vanish, and their differentials are monomial multiples of these, so they are dependent too. The $T_l$ are the characters of a basis of $\hat M$, so this holds in the coordinates $x_1, \dots, x_4, s$ too. Let $(v, t)$ be in the relative interior of $\gamma$. Then $t \ge \operatorname{val}_q(v)$, and by Lemma 12.25.3, part 6, the faces are $\operatorname{in}_{(v, t)} P$ and $\operatorname{in}_{(v, t)} L$. By (H4), $t = \operatorname{val}_q(v)$ and $v$ lies in the relative interior of an exceptional face $\omega$. Then $(v, t)$ lies in the relative interiors of $\gamma$ and of $\operatorname{lift}(\omega)$. Both are cones of $\Sigma_Q$ (Lemma 12.28.7, part 2), so $\gamma = \operatorname{lift}(\omega)$.

Step 6 (the bad points lie over $S_{\rm exc}$). By Lemma 12.28.7, part 3, the composite $X_N \to \mathbb{A}^4$ is an open embedding on $U_{\operatorname{lift}(\omega)} \cap \widehat W_r$, and it maps $u \in O_{\operatorname{lift}(\omega)}$ to a point $u_0 \in O_\omega$. The rays of $\operatorname{lift}(\omega)$ are the $\operatorname{lift}(e_j)$ with $e_j \in \omega$, with $\operatorname{val}_P(\operatorname{lift}(e_j)) = \operatorname{val}_F(e_j) = 0$ by (T0). So on this chart $\hat H_r = V(P)$, and $D_N$ near $u$ is $V(\Psi^* P) = V(F)$ near $u_0$. So $V(F)$ is singular at $u_0$, and $u_0 \in S_{\rm exc}$.

Step 7 (points that are not closed). Let $\xi$ be a point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ that does not lie over $B_H$. The points of the closure of $\xi$ that do not lie over the closed set $B_H$ form a nonempty open subset of the closure, and it contains a closed point $u$. Then $u \in \operatorname{Supp} D_N \cap \operatorname{Supp} G_N$, and $u$ does not lie over $S_{\rm exc}$, so $\mathcal{O}_{D_N, u}$ is regular by steps 3 to 6. Its localization $\mathcal{O}_{D_N, \xi}$ is regular [Mat, Theorem 19.3].

Step 8. If $S_{\rm exc} = \emptyset$, then $B_H = \emptyset$, and $D_N$ is regular at each point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$. Lemma 12.16.68, part 5, gives the conclusion of Theorem 12.16.14 for $(\mathbb{A}^4_k, (F, x^\gamma))$, that is, the strong form. $\square$

The proof never uses Lemma 12.16.68 on the 5-fold $X_{\hat\Sigma}$. The bookkeeping lives on the 4-folds $W_i$, and the 5-fold only gives the centers and the local equations. The hypothesis (H4) enters twice: in Lemma 12.28.8, step 3, where it keeps the pair of the toric formulas equal to the pair of Lemma 12.16.68, and in step 5 above, where it locates the bad points.

### The trinomial instance

In the rest of the section, $k$ is algebraically closed of characteristic $p \ge 7$, we use the coordinates $x, y, w, z$ on $\mathbb{A}^4$, and
$$F = z^p + q^2 + w^5, \qquad q = w^2 - y^3 - x^6, \qquad r = y^3 + x^6, \qquad x^\gamma = x^a y^b,$$
with $a, b \ge 0$ not both 0. So $q = w^2 - r$, $D = \operatorname{div} F$, $G = aX + bY$ with $X = \{x = 0\}$ and $Y = \{y = 0\}$, and $Z = V(F) \cap V(x^a y^b)$. Put $w_0 = -4/5$ and $z_1 = -256/3125$. Then $z_1 \in \mathbb{F}_p$, so $z_1^p = z_1$, and $z_1 = -(w_0^4 + w_0^5)$, because $w_0^4 (1 + w_0) = (256/625)(1/5)$. Put
$$C_1 = \{z = w = 0, \ y^3 + x^6 = 0\}, \qquad R_2 = (0, 0, w_0, z_1).$$
For Theorem H we take $P = z^p + s^2 + w^5$ and $L = s - q$.

**Lemma 12.28.11 (the Newton polyhedron of $F$).**

1. The monomials of $F$ are $z^p$, $w^5$ and the six monomials of $q^2 = w^4 - 2 w^2 y^3 - 2 w^2 x^6 + y^6 + 2 x^6 y^3 + x^{12}$, and for $v \in \mathbb{R}^4_{\ge 0}$
$$\operatorname{val}_F(v) = \min(p v_z, \ 2 \operatorname{val}_q(v), \ 5 v_w), \qquad \operatorname{val}_q(v) = \min(2 v_w, \ 3 v_y, \ 6 v_x). \tag{12.28.2}$$
2. The vertices of $\Gamma(F)$ are $z^p$, $w^4$, $y^6$ and $x^{12}$. So $J = (x^a y^b, z^p, w^4, y^6, x^{12})$, and $V(J) = \{0\}$.
3. For each $v \in \mathbb{R}^4_{\ge 0}$, some partial derivative of $\operatorname{in}_v q$ is a nonzero monomial. In particular $q$ is non-degenerate, and $d(\operatorname{in}_v q)$ does not vanish on the torus.

Lean: none.

Status: proved here.

*Proof.* Part 1. The eight monomials are pairwise different, so there is no cancellation. The weight of a monomial of $q^2$ is the sum of the weights of two terms of $q$, so the least weight of a monomial of $q^2$ is $2 \operatorname{val}_q(v)$.

Part 2. At the weights $(1, 1, 1, 0)$, $(1, 1, 1, 1)$, $(1, 1, 2, 1)$ and $(1, 3, 7, 2)$, the unique exponent of minimal weight is $z^p$, $w^4$, $y^6$ and $x^{12}$, in this order. (For example, at $(1, 3, 7, 2)$ the weights are $2p \ge 14$ for $z^p$, $28$ for $w^4$, $18$ for $y^6$ and $12$ for $x^{12}$, and the mixed monomials have the means of these.) So these four are vertices. The other exponents are not: $w^5 = w^4 + e_w$, and each mixed monomial of $q^2$ is the midpoint of two of $w^4$, $y^6$ and $x^{12}$. The ideal $J$ contains a power of each coordinate, so $V(J) = \{0\}$.

Part 3. A monomial face of $q$ is a constant times $w^2$, $y^3$ or $x^6$, and its derivative in that variable is a nonzero monomial. A face with two or more terms contains $w^2$, and then $\partial_w = 2 w$, or it is $-(y^3 + x^6)$, and then $\partial_y = -3 y^2$. Since $2$, $3$ and $6$ are units, these monomials do not vanish on the torus. $\square$

The next lemma lists the degenerate faces of $F$. It is the input for (H3) and (H4), and it shows the five faces of Problem 12.27.31.

**Lemma 12.28.12 (Lemma A, the faces of $F$).** Let $v \in \mathbb{R}^4_{\ge 0}$. Then $\operatorname{in}_v F$ has a singular zero on the torus if and only if one of these holds.

1. $v_w > 0$, $\operatorname{in}_v q$ is not a monomial, and $p v_z > 2 \operatorname{val}_q(v)$. Then $\operatorname{in}_v F = (\operatorname{in}_v q)^2$, and its singular zeros on the torus are the zeros of $\operatorname{in}_v q$ on the torus.
2. $v_w = v_z = 0 < v_x, v_y$. Then $\operatorname{in}_v F = z^p + w^4 + w^5$, and its singular zeros on the torus are the points with $w = w_0$ and $z = z_1$.

Case 1 has four families: $\operatorname{in}_v q = q$ ($2 v_w = 3 v_y = 6 v_x$), $w^2 - y^3$ ($2 v_w = 3 v_y < 6 v_x$), $w^2 - x^6$ ($2 v_w = 6 v_x < 3 v_y$) and $-(y^3 + x^6)$ ($3 v_y = 6 v_x < 2 v_w$). With case 2, these are the five faces of Problem 12.27.31.

Lean: none.

Status: proved here.

*Proof.* By (12.28.2), $\operatorname{in}_v F$ is the sum of those of $z^p$, $(\operatorname{in}_v q)^2$ and $w^5$ whose weights $p v_z$, $2 \operatorname{val}_q(v)$ and $5 v_w$ are minimal. Since $2 \operatorname{val}_q(v) \le 4 v_w \le 5 v_w$, the term $w^5$ is in the face only if $5 v_w = 4 v_w$, that is, $v_w = 0$.

Let $v_w > 0$. Then the face is $z^p$, $(\operatorname{in}_v q)^2$ or $z^p + (\operatorname{in}_v q)^2$. The monomial $z^p$ has no zero on the torus. The differential of $(\operatorname{in}_v q)^2$ is $2 (\operatorname{in}_v q) \, d(\operatorname{in}_v q)$, so its singular zeros are its zeros, and it has zeros on the torus if and only if $\operatorname{in}_v q$ is not a monomial. In characteristic $p$, $\partial_z z^p = 0$, so the differential of $z^p + (\operatorname{in}_v q)^2$ is again $2 (\operatorname{in}_v q) \, d(\operatorname{in}_v q)$. At a singular zero on the torus, $\operatorname{in}_v q = 0$ would give $z^p = 0$, and $\operatorname{in}_v q \ne 0$ would give $d(\operatorname{in}_v q) = 0$, which Lemma 12.28.11, part 3, excludes. So the face has a singular zero on the torus if and only if it is $(\operatorname{in}_v q)^2$ with $\operatorname{in}_v q$ not a monomial, that is, case 1.

Let $v_w = 0$. Then $\operatorname{val}_q(v) = 0$, $w^2$ is a term of $\operatorname{in}_v q$, and the face is $[z^p] + (\operatorname{in}_v q)^2 + w^5$, where the brackets mean that $z^p$ occurs if and only if $v_z = 0$. If $v_x, v_y > 0$, then $\operatorname{in}_v q = w^2$, and the face is $[z^p] + w^4 + w^5$. Its derivative in $w$ is $w^3 (4 + 5 w)$, which vanishes on the torus only at $w = w_0$. There $w^4 + w^5 = 256/3125 \ne 0$, so $w^4 + w^5$ has no singular zero on the torus, and the singular zeros of $z^p + w^4 + w^5$ are the points with $w = w_0$ and $z^p = z_1 = z_1^p$, that is, $z = z_1$, because the Frobenius map is injective. If $v_y = 0 < v_x$, then $\operatorname{in}_v q = w^2 - y^3$, and the derivative in $y$ of the face is $-6 y^2 \operatorname{in}_v q$. At a singular zero on the torus it gives $\operatorname{in}_v q = 0$, and then the derivative in $w$ is $4 w \operatorname{in}_v q + 5 w^4 = 5 w^4 \ne 0$. The cases $v_x = 0 < v_y$ (with $\partial_x = -12 x^5 \operatorname{in}_v q$) and $v_x = v_y = 0$ are the same. The coefficients $2, 3, 4, 5, 6$ and $12$ are units for $p \ge 7$. $\square$

**Lemma 12.28.13 (Lemma B, the singular locus).** $\operatorname{Sing} V(F) = C_1 \cup \{R_2\}$, and $Z \cap \operatorname{Sing} V(F) = \{0, R_2\}$. The point $R_2$ lies in the orbit $O_{\operatorname{cone}(e_x, e_y)} = \{x = y = 0, \ w z \ne 0\}$.

Lean: none.

Status: proved here.

*Proof.* The partial derivatives are $\partial_x F = -12 x^5 q$, $\partial_y F = -6 y^2 q$, $\partial_w F = 4 w q + 5 w^4$ and $\partial_z F = 0$. Let $u$ be a singular point of $V(F)$. If $q(u) = 0$, then $\partial_w F = 5 w^4$ gives $w = 0$, then $r = w^2 - q = 0$, and $F = z^p = 0$ gives $z = 0$. So $u \in C_1$. Conversely, on $C_1$ we have $q = 0$ and $w = 0$, so $F$ and all its partial derivatives vanish. If $q(u) \ne 0$, then $x = y = 0$, so $q = w^2 \ne 0$, and $\partial_w F = w^3 (4 + 5 w) = 0$ gives $w = w_0$. Then $F = 0$ gives $z^p = -(w_0^4 + w_0^5) = z_1^p$, so $z = z_1$. So $u = R_2$, and $R_2$ is singular. For $Z$: let $u \in C_1$ with $x^a y^b = 0$. If $x = 0$, then $y^3 = 0$, and if $y = 0$, then $x^6 = 0$. So $u = 0$. At $R_2$, $x = y = 0$, so $x^a y^b = 0$ because $a + b \ge 1$, and $R_2 \in Z$. Since $w_0 z_1 \ne 0$, $R_2$ lies in the orbit of $\operatorname{cone}(e_x, e_y)$. $\square$

### Why a binomial model does not exist

The degenerate face $q^2$ of case 1 of Lemma 12.28.12 is the obstacle for the method of Section 12.27. That method needs a change of torus coordinates in which each degenerate face is a monomial times a product of powers of binomials. The next proposition shows that no such change exists for $q^2$, because the zero set of $q$ on the torus is not rational.

**Proposition 12.28.14 (no binomial model).** Put $c = x^2 / y$ and $e = x w / y^2$.

1. $c \, q / y^3 = e^2 - c - c^4$.
2. The homomorphism $T \to \mathbb{G}_m^2$, $u \mapsto (c(u), e(u))$, is surjective with a connected kernel, and $V(q) \cap T \cong C^\circ \times \mathbb{G}_m^2$, where $C^\circ = \{(c, e) \in (k^*)^2 : e^2 = c + c^4\}$.
3. $C^\circ$ is an irreducible curve, and its smooth projective model has genus 1. So $C^\circ$ is not rational.
4. $V(q) \cap T$ is irreducible and not rational. It is not contained in a finite union of zero sets $V(\chi^m - \lambda) \cap T$ with $m \ne 0$. So no automorphism of $T$, that is, no element of $GL(4, \mathbb{Z})$ acting on $M$, makes the face $q^2$ a monomial times a product of powers of binomials.

Lean: none.

Status: proved here.

*Proof.* Part 1. $c \, q / y^3 = x^2 w^2 / y^4 - x^2 / y - x^8 / y^4$, and $e^2 = x^2 w^2 / y^4$, $c^4 = x^8 / y^4$.

Part 2. The exponent vectors of $c$ and $e$ are $(2, -1, 0, 0)$ and $(1, -2, 1, 0)$ in the order $x, y, w, z$. Their $2 \times 2$ minors in the entries of $(x, y)$, $(x, w)$ and $(y, w)$ are $-3$, $2$ and $-1$, with greatest common divisor 1. So the two vectors span a direct summand of $M$, and they extend to a basis of $M$. In the torus coordinates of this basis, $c$ and $e$ are two of the four coordinates. So the homomorphism is a projection $\mathbb{G}_m^4 \to \mathbb{G}_m^2$, and its kernel is $\mathbb{G}_m^2$. By part 1, on the torus $q = 0$ if and only if $e^2 = c + c^4$, because $c / y^3$ is a unit there.

Part 3. The polynomial $c^4 + c = c (c + 1)(c^2 - c + 1)$ has the discriminant $-27$, so for $p \ne 3$ its four roots, $0$ and the three cube roots of $-1$, are distinct. Then $e^2 - c - c^4$ is irreducible, because $c^4 + c$ is not a square, and for $p \ne 2$ the smooth projective model of $e^2 = c^4 + c$ has genus 1. A curve of genus 1 is not rational.

Part 4. $V(q) \cap T \cong C^\circ \times \mathbb{G}_m^2$ is irreducible. If it were rational, then $C^\circ$ would be unirational, and so rational by Lüroth's theorem, which holds in every characteristic. This contradicts part 3. The zero set in $T$ of $\chi^m - \lambda$ with $m \ne 0$ is a finite union of translates of a subtorus of codimension 1, and each translate is isomorphic to $\mathbb{G}_m^3$, so it is rational. Suppose that $V(q) \cap T$ lies in a finite union of such translates. Since it is irreducible, it lies in one of them. Both have dimension 3, and the translate is irreducible, so they are equal, and $V(q) \cap T$ is rational. This is false. An automorphism of $T$ maps translates of subtori to translates of subtori, and the zero set of a monomial times a product of powers of binomials is a finite union of such translates. So the last claim follows. $\square$

Theorem H does not change the torus of $\mathbb{A}^4$. It adds the coordinate $s$, so that $q$ becomes the character $s$ of a torus of dimension 5 on the graph.

Example 12.52.4 meets a face of the same kind at a node of the recursion of Theorem D. In $H = (a^2 - u m - m^3)^2 + u m^5$ the face at $w = (4, 3, 2)$ is $(a^2 - u m - m^3)^2$, and its singular zeros on the orbit of $w$ form a curve that is not a coset. Corollary 12.52.6 shows that Theorem H applies there, with $q = a^2 - u m - m^3$ and no exceptional face, and Question 12.28.24 is part of Problem 12.52.9, part 2.

### Theorem H for the instance

**Lemma 12.28.15 ((H0) to (H4) for the instance).** Let $P = z^p + s^2 + w^5$ and $L = s - q$.

1. (H0), (H1) and (H2) hold, with $\operatorname{val}_P(v, t) = \min(p v_z, 2 t, 5 v_w)$.
2. (H3) holds.
3. (H4) holds, and $\operatorname{cone}(e_x, e_y)$ is the only exceptional face. The pairs of (H4) are the weights $(v, 0)$ with $v$ in the relative interior of $\operatorname{cone}(e_x, e_y)$, the faces $\operatorname{in} P = z^p + s^2 + w^5$ and $\operatorname{in} L = s - w^2$, and the points $\zeta = (x, y, w_0, z_1, 16/25)$ with $x, y \in k^*$.

Lean: none.

Status: proved here.

*Proof.* Part 1. (H0) is Lemma 12.28.11, part 3. $P(x, q) = z^p + q^2 + w^5 = F$, which is (H1). (H2) follows from (12.28.2).

Part 2. Let $\operatorname{val}_F$ be linear on $\tau$, and let $\operatorname{in}_\tau F$ not be a monomial. Since $\operatorname{val}_F$ is linear on $\tau$, the exponents of $\operatorname{in}_\tau F$ are the exponents that attain $\operatorname{val}_F$ at every ray of $\tau$ (Conventions), so there are at least two of them, and one of them is not $z^p$. If $w^5$ attains $\operatorname{val}_F$ at each ray $\rho$, then $5 \rho_w \le 4 \rho_w$, so $\rho_w = 0$, and $w^4$ attains it too. If a mixed monomial of $q^2$ attains it, then the two of $w^4$, $y^6$ and $x^{12}$ of which it is the midpoint attain it too. So one of $w^4$, $y^6$ and $x^{12}$ attains $\operatorname{val}_F$ at each ray of $\tau$. If $w^4$ does, then at each ray $4 \rho_w = \operatorname{val}_F(\rho) \le 2 \operatorname{val}_q(\rho) \le 4 \rho_w$, so $w^2$ attains $\operatorname{val}_q$ at each ray, and $\operatorname{val}_q$ is linear on $\tau$ (Conventions). The same argument works with $y^6$ and $3 v_y$, and with $x^{12}$ and $6 v_x$.

Part 3. Let $(v, t)$ with $t \ge \operatorname{val}_q(v)$, and let $\zeta \in \hat T$ be a common zero of $\operatorname{in}_{(v, t)} P$ and $\operatorname{in}_{(v, t)} L$ with dependent differentials. In the order $x, y, w, z, s$, the differential of $\operatorname{in} P$ has the entries $0$, $0$, $5 w^4$ or $0$, $0$, and $2 s$ or $0$, according as $w^5$ and $s^2$ are terms of $\operatorname{in} P$. The $z$-entry is 0 because $\partial_z z^p = 0$. By (12.28.1) and Lemma 12.28.11, part 3, the differential of $\operatorname{in} L$ is not 0 at $\zeta$, so $d(\operatorname{in} P) = \lambda \, d(\operatorname{in} L)$ at $\zeta$ for some $\lambda \in k$.

Let $t > \operatorname{val}_q(v)$. Then $\operatorname{in} L = -\operatorname{in}_v q$. It vanishes at $\zeta$, so it is not a monomial, and it contains $y^3$ or $x^6$. So $d(\operatorname{in} L)$ has a nonzero $x$-entry or $y$-entry, and its $s$-entry is 0. If $s^2$ is a term of $\operatorname{in} P$, the $s$-entries give $2 s = 0$, which is false on the torus. Otherwise $\operatorname{in} P$ is $z^p$, $w^5$ or $z^p + w^5$. The first two have no zero on the torus. For $z^p + w^5$, the $x$-entry or the $y$-entry gives $\lambda = 0$, and then the $w$-entry gives $5 w^4 = 0$, which is false.

Let $t = \operatorname{val}_q(v)$. Then $\operatorname{in} L = s - \operatorname{in}_v q$, and $d(\operatorname{in} L)$ has the $s$-entry 1. The weights of $z^p$, $s^2$ and $w^5$ are $p v_z$, $2 \operatorname{val}_q(v)$ and $5 v_w \ge 2 \operatorname{val}_q(v)$. If $s^2$ is not a term of $\operatorname{in} P$, then $\operatorname{in} P = z^p$, which has no zero on the torus. So $s^2$ is a term, and the $s$-entries give $\lambda = 2 s \ne 0$. The $x$-entries and the $y$-entries give $\partial_x \operatorname{in}_v q = \partial_y \operatorname{in}_v q = 0$ at $\zeta$, so $\operatorname{in}_v q$ contains neither $x^6$ nor $y^3$, and $\operatorname{in}_v q = w^2$. Then $s = w^2$ at $\zeta$, and the $w$-entries give $[5 w^4] = \lambda \cdot (-2 w) = -4 w^3$, where $[5 w^4]$ is $5 w^4$ if $w^5$ is a term of $\operatorname{in} P$ and 0 otherwise. Since $-4 w^3 \ne 0$, $w^5$ is a term. So $5 v_w = 2 \operatorname{val}_q(v) = 4 v_w$, which gives $v_w = 0$ and $t = 0$, and $w = w_0$. Since $\operatorname{in}_v q = w^2$ and $v_w = 0$, we have $v_x, v_y > 0$. At $\zeta$, $s^2 + w^5 = w_0^4 + w_0^5 \ne 0$, so $z^p$ is a term of $\operatorname{in} P$ too, $v_z = 0$, and $z^p = z_1$, that is, $z = z_1$. So $v$ lies in the relative interior of $\operatorname{cone}(e_x, e_y)$, $t = 0$, and $\zeta$ is as stated.

Conversely, at such $(v, 0)$ the faces are $z^p + s^2 + w^5$ and $s - w^2$. At $\zeta$ both vanish, because $s^2 = 256/625 = w_0^4$ and $z_1 + w_0^4 + w_0^5 = 0$. The differentials are $(0, 0, 5 w_0^4, 0, 2 s)$ and $(0, 0, -2 w_0, 0, 1)$, and the first is $2 s = 32/25$ times the second, because $5 w_0^4 = -4 w_0^3 = (32/25)(-2 w_0)$. On $\operatorname{cone}(e_x, e_y)$, $\operatorname{val}_q = 2 v_w = 0$ is linear, and $\mu = 0$ is linear, because $z^p$ has the weight 0 at $e_x$ and at $e_y$, and each generator of $J$ has a weight at least 0. So (H4) holds, and $\operatorname{cone}(e_x, e_y)$ is the only exceptional face. $\square$

**Corollary 12.28.16 (Theorem H for the instance).** Theorem 12.28.10 applies to $F$ and $x^a y^b$. The centers of Stage M map into $Z \cap V(J) = \{0\}$, and the centers of Stage Q map into $Z \cap V(x^a y^b, z^p, q^2, w^5) = \{0\}$. Also $S_{\rm exc} = B_H = \{R_2\}$. So after $\Pi_H$, $D_N$ is regular at each point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ that does not lie over $R_2$.

Lean: none.

Status: proved here, given Theorem 12.25.7 and Theorem 12.16.14.

*Proof.* (T0) holds: $F$ contains the terms $z^p$ and $w^4$, so no coordinate divides $F$, and $\gamma = (a, b, 0, 0) \ne 0$. (H0) to (H4) hold by Lemma 12.28.15. The vertices of $\Gamma(P)$ are $z^p$, $s^2$ and $w^5$, so $\Psi^* \hat J = (x^a y^b, z^p, q^2, w^5)$. On $V(z^p, q^2, w^5)$ we have $z = w = 0$ and $r = w^2 - q = 0$, and $x^a y^b = 0$ gives $x = 0$ or $y = 0$, and then $x = y = 0$, as in the proof of Lemma 12.28.13. The set $V(J)$ is $\{0\}$ by Lemma 12.28.11, part 2. The only exceptional face is $\operatorname{cone}(e_x, e_y)$, so $S_{\rm exc} = \operatorname{Sing} V(F) \cap \{x = y = 0, \ w z \ne 0\} = \{R_2\}$, because $C_1 \subseteq \{w = 0\}$ (Lemma 12.28.13). $\square$

The next example shows Theorem H at work near $R_2$, in explicit charts.

**Example 12.28.17 (the chart at $R_2$).** Let $\omega = \operatorname{cone}(e_x, e_y)$.

1. On $\omega$, $\operatorname{val}_q = 2 v_w = 0$, and $w^2$ attains it at $e_x$ and at $e_y$. So $m_q = (0, 0, 2, 0)$, $S_\omega = s / w^2$ and $\tilde q_\omega = q / w^2 = 1 - (y^3 + x^6) / w^2$. The rays of $\operatorname{lift}(\omega)$ are $(e_x, 0)$ and $(e_y, 0)$. We complete them by $(e_w, 2)$, $(e_z, 0)$ and $e_s$, and the dual basis is $x, y, w, z$ and $S = s / w^2$. So $U_{\hat\omega} = \operatorname{Spec} k[x, y, w^{\pm 1}, z^{\pm 1}, S]$, $U_{\operatorname{lift}(\omega)}$ is its open set $S \ne 0$, and $\widehat W \cap U_{\hat\omega} = V(\tilde L)$ with $\tilde L = L / w^2 = S - 1 + (y^3 + x^6) / w^2$.
2. In these coordinates $P = z^p + w^4 S^2 + w^5$. The rays of $\operatorname{lift}(\omega)$ have $\operatorname{val}_P = 0$, so $\tilde P = P$, and on $\widehat W$ we have $S = \tilde q_\omega$ and $P = z^p + q^2 + w^5 = F$. The point $\Psi(R_2)$ is $(0, 0, w_0, z_1, 1)$. Since $\tilde q_\omega(R_2) = 1 \ne 0$, Lemma 12.28.7, parts 2 and 3, shows that Stage Q does not change the chart $U_{\operatorname{lift}(\omega)}$ near $\Psi(R_2)$. So near $\Psi(R_2)$ the divisor $D_N$ is $V(F)$ near $R_2$, and it is singular there (Lemma 12.28.13).
3. On the orbit of $\operatorname{lift}(\omega)$, where $x = y = 0$, we get $p_0 = z^p + w^4 S^2 + w^5$ and $l_0 = S - 1$. At $\Psi(R_2)$, $dl_0 = dS$ and $dp_0 = w_0^3 (4 + 5 w_0) \, dw + 2 w_0^4 \, dS = 2 w_0^4 \, dS$, so the two differentials are dependent. This is step 5 of the proof of Theorem 12.28.10: the torus points $\tilde x_c = (c_1, c_2, w_0, z_1, 1)$, that is, $(c_1, c_2, w_0, z_1, 16/25)$ in the coordinates $x, y, w, z, s$, are the dependent zeros of Lemma 12.28.15, part 3.
4. Compare the weight $v = (1, 2, 3, v_z)$ with $p v_z > 12$, where Lemma 12.28.12, case 1, gives the face $q^2$ with singular zeros on the hypersurface $V(q) \cap T$. At the lifted weight $(v, 6)$, the weights of $z^p$, $s^2$ and $w^5$ are $p v_z > 12$, $12$ and $15$, so $\operatorname{in} P = s^2$, which has no zero on $\hat T$. The degenerate face of $F$ becomes a face of $P$ without zeros, and only the face $z^p + w^4 + w^5$ of Example 12.27.1 survives the re-embedding.

### The second procedure and Theorem T

To remove $R_2$, we move it to the origin. Put $w' = w - w_0$ and $z' = z - z_1$. In characteristic $p$, $z^p = z_1 + z'^p$. Let $h(w) = w^4 + w^5$. Then $h'(w_0) = w_0^3 (4 + 5 w_0) = 0$, $c_2 := h''(w_0)/2 = 6 w_0^2 + 10 w_0^3 = -32/25$, $c_3 := h'''(w_0)/6 = 4 w_0 + 10 w_0^2 = 16/5$ and $c_4 := h''''(w_0)/24 = 1 + 5 w_0 = -3$. Also $-2 w^2 r = -2 w_0^2 r - 4 w_0 w' r - 2 w'^2 r$, with $-2 w_0^2 = c_2$ and $-4 w_0 = 16/5$, and the constant term is $z_1 + h(w_0) = 0$. Since $F = z^p + h(w) - 2 w^2 r + r^2$,
$$F_2 := F = z'^p + c_2 w'^2 + c_3 w'^3 + c_4 w'^4 + w'^5 + c_2 r + \tfrac{16}{5} w' r - 2 w'^2 r + r^2, \qquad r = y^3 + x^6.$$
All the coefficients are units for $p \ge 7$. In the coordinates $x, y, w', z'$ each monomial of $F_2$ is a multiple of $z'^p$, $w'^2$, $y^3$ or $x^6$, and these four occur, so they are the vertices of $\Gamma(F_2)$, and $J_2 = (x^a y^b, z'^p, w'^2, y^3, x^6)$. We write $\operatorname{val}_2$ and $\mu_2$ for the functions of Definition 12.27.2 for $F_2$. The automorphism $(x, y, w, z) \mapsto (x, y, w', z')$ fixes $x$ and $y$, so it does not change $x^a y^b$. It maps $R_2$ to the origin and the origin to $(0, 0, -w_0, -z_1)$.

**Lemma 12.28.18 (the faces of $F_2$).** Use the coordinates $x, y, w', z'$ and $v = (v_x, v_y, v_{w'}, v_{z'}) \in \mathbb{R}^4_{\ge 0}$.

1. If all four entries of $v$ are positive, then $\operatorname{in}_v F_2$ is the sum of some of $z'^p$, $c_2 w'^2$, $c_2 y^3$ and $c_2 x^6$, and it has no singular zero on the torus.
2. If some entry of $v$ is 0, then $v$ lies in the relative interior of a proper face $\omega$ of the orthant, the zero face included, and $\mu_2 = 0$ on $\omega$.
3. (T0) and (T1') hold for $F_2$ and $x^a y^b$ with $r = 0$, and $B_{\rm exc} = C_1$. Also $B_{\rm exc} \cap Z = \{0\}$. Each center of the sequence of Theorem 12.27.13 for $F_2$ maps to $R_2$.

Lean: none.

Status: proved here.

*Proof.* Part 1. Each other monomial of $F_2$ is divisible by $w'^3$, by $w' y^3$ or $w' x^6$, by $w'^2 y^3$ or $w'^2 x^6$, or by $y^6$, $x^6 y^3$ or $x^{12}$. Since all entries of $v$ are positive, its weight is larger than the weight of $w'^2$, of $y^3$ or of $x^6$. The exponents of the four terms are $(0, 0, 0, p)$, $(0, 0, 2, 0)$, $(0, 3, 0, 0)$ and $(6, 0, 0, 0)$. Their differences from the first are, modulo $p$, $(0, 0, 2, 0)$, $(0, 3, 0, 0)$ and $(6, 0, 0, 0)$, which are linearly independent over $\mathbb{F}_p$ because $2$, $3$ and $6$ are units. So Lemma 12.27.16 applies to each sum of two or more of the terms, and a single term has no zero on the torus.

Part 2. Let $\omega$ be the cone spanned by the $e_j$ with $v_j > 0$. Then $v$ lies in its relative interior, and $\omega$ is proper. Some coordinate has the weight 0 on all of $\omega$, and the vertex among $z'^p$, $w'^2$, $y^3$ and $x^6$ that is a power of this coordinate has the weight 0 on $\omega$. Since $\operatorname{val}_2 \ge 0$ and $g \ge 0$ on the orthant, $\mu_2 = \min(g, \operatorname{val}_2) = 0$ on $\omega$.

Part 3. No coordinate divides $F_2$, because $F_2$ contains $z'^p$ and $y^3$. By parts 1 and 2, each singular zero on the torus of a face $\operatorname{in}_v F_2$ has $v$ in the relative interior of a proper face on which $\mu_2$ is linear. So (T1') holds with $r = 0$, and (T2) and (T3) are empty. The orbits of the proper faces cover $\mathbb{A}^4$ except the orbit of the whole orthant, which is the new origin $R_2$. So $B_{\rm exc}$ lies in the closure of $\operatorname{Sing} V(F) \setminus \{R_2\} = C_1$ (Lemma 12.28.13). Conversely, the face at $v = 0$ is $F_2$ itself, the zero face is exceptional, and the singular zeros of $F_2$ on the torus of $x, y, w', z'$ are the points of $C_1 \setminus \{0\}$, where $x, y \ne 0$, $w' = -w_0$ and $z' = -z_1$. So $B_{\rm exc} = C_1$, and $C_1 \cap Z = \{0\}$ by Lemma 12.28.13. By Lemma 12.27.5 with the pure powers $z'^p$, $w'^2$, $y^3$ and $x^6$ in $J_2$, each center maps into $\{x = y = w' = z' = 0\} = \{R_2\}$. $\square$

The proof does not need the list of the degenerate faces of $F_2$ on the boundary of the orthant, because every proper face is exceptional. Referee B found five of them by computer; one is the face $F_2$ itself at $v = 0$ (Remark 12.28.25).

**Theorem 12.28.19 (Theorem T, K1 for the trinomial instance).** Let $k$ be algebraically closed of characteristic $p \ge 7$, let $a, b \ge 0$ with $a + b \ge 1$, let $F = z^p + (w^2 - y^3 - x^6)^2 + w^5$, and let $I = (F, x^a y^b)$ on $\mathbb{A}^4_k$. There is a finite sequence of blowups of $\mathbb{A}^4_k$ of Lemma 12.16.68 for $D := \operatorname{div} F$ and $G := aX + bY$, with centers that are regular, irreducible and closed, such that $D_N$ is regular at each point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$. So K1 holds for $(\mathbb{A}^4_k, I)$ in the strong form $\mathrm{Princ}_4$.

Lean: none.

Status: proved here, given Theorem 12.25.7 and Theorem 12.16.14.

*Proof.* Procedure 1 is the sequence $\Pi_H$ of Theorem 12.28.10 for $F$ and $x^a y^b$ (Corollary 12.28.16). Procedure 2 is the sequence of Theorem 12.27.13 for $F_2$ and $x^a y^b$ in the coordinates $x, y, w', z'$, with $r = 0$. Its hypotheses hold by Lemma 12.28.18. Nothing in Sections 12.27 and 12.28 that we use needs $a, b \ge 1$: the integers $a$ and $b$ enter only through $g$, and (T0) needs only $\gamma \ne 0$.

Put $K_1 = \{0\}$, $V_1 = \mathbb{A}^4 \setminus \{R_2\}$, $K_2 = \{R_2\}$ and $V_2 = \mathbb{A}^4 \setminus \{0\}$. Then $K_l$ is closed, $K_l \subseteq V_l$, $V_1 \cap K_2 = V_2 \cap K_1 = \emptyset$, and $V_1 \cup V_2 = \mathbb{A}^4$. By Corollary 12.28.16 the centers of procedure 1 lie over $K_1$, and by Lemma 12.28.18 the centers of procedure 2 lie over $K_2$. The restriction of procedure $l$ over $V_l$ is a sequence of Lemma 12.16.68 for $V_l$, because the conditions are local (we omit the centers that do not meet the preimage of $V_l$). Proposition 12.27.12 gives a sequence $X_N \to \mathbb{A}^4$.

Let $u$ be a point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$, and let $l$ be an index such that the image of $u$ lies in $V_l$. Over $V_l$, $X_N$ with its pair is the output of procedure $l$ over $V_l$. The image of $u$ lies in $Z$ (Lemma 12.16.68, part 3). For $l = 1$, by Corollary 12.28.16, $D_N$ is regular at $u$ unless $u$ lies over $R_2 \notin V_1$. For $l = 2$, by Theorem 12.27.13 and Lemma 12.28.18, $D_N$ is regular at $u$ unless $u$ lies over $B_{\rm exc} \cap Z = \{0\}$, and $0 \notin V_2$. So $D_N$ is regular at $u$. Lemma 12.16.68, part 5, gives the strong form. $\square$

**Remark 12.28.20 (several directions and the parameters).**

1. The four families of Lemma 12.28.12, case 1, have the three binomial directions $w^2 / y^3$, $w^2 / x^6$ and $x^6 / y^3$, and the trinomial. Their regions meet at the weights $(k, 2k, 3k, v_z)$ of $P_1 \cap P_2$. For the two binomial directions (T3) fails for all $a$ and $b$, and for $a + 2b > 12$ also $\varphi > 0$ at the weights of $P_1 \cap P_2$ where the face is $q^2$ (Proposition 12.27.15, part 3). Theorem H needs no hypothesis like (T3). There is no Stage β, $\operatorname{val}_q$ is one function, and (H4) is a condition at each pair of faces. At the weights of $P_1 \cap P_2$, $\operatorname{in}_v q$ is the trinomial, and Lemma 12.28.15, part 3, shows that no dependent pair occurs there. The integers $a$ and $b$ enter Theorem 12.28.19 only through $g$, that is, through $\mu$, $\hat\mu$, $\mu_2$, $J$, $\hat J$ and $J_2$. The only exceptional face, $\operatorname{cone}(e_x, e_y)$, has $\mu = 0$ for all $a$ and $b$. So Theorem 12.28.19 holds for $a + 2b > 12$ with the same proof.
2. Let $a + 2b \ge 12$. On the orthant
$$a v_x + b v_y = \tfrac{a}{12} (12 v_x) + \tfrac{b}{6} (6 v_y) \ge \tfrac{a + 2b}{12} \min(12 v_x, 6 v_y) \ge \min(12 v_x, 6 v_y) \ge \operatorname{val}_F(v).$$
So the generator $x^a y^b$ adds nothing to $J$ for the weights: $\mu = \operatorname{val}_F$, and $\mu$ does not depend on $(a, b)$. The centers of Stage M in Lemma 12.28.3, part 1, are described by $\mu$ alone, so Stage M can be the same for all such $(a, b)$. In the same way, for $a + 2b \ge 6$, $a v_x + b v_y \ge \min(6 v_x, 3 v_y) \ge \operatorname{val}_2(v)$, and procedure 2 does not depend on $(a, b)$. Only Stage Q can depend on $(a, b)$: $\hat J$ contains no power of $x$ or of $y$, so the generator $x^a y^b$ of $\hat J$ is never redundant.

### Cases (S) and (R) without a β-structure

Theorem H also covers the two binomial cases of Sections 12.25 and 12.27, with $q = w^2 - y^3$. It needs no flat form, no Stage β and no hypothesis like (T3).

**Corollary 12.28.21 (case (S) by Theorem H).** Let $k$ be algebraically closed of characteristic $p \ge 7$, let $a \ge 1$ and $b \ge 0$, and let $F_S = z^p + (w^2 - y^3)^2 + w^5$, $q = w^2 - y^3$ and $P = z^p + s^2 + w^5$. Let $L_1 = \{y = w = z = 0\}$ and $L_2 = \{y = 0, \ w = w_0, \ z = z_1\}$, so that $\operatorname{Sing} V(F_S) = L_1 \cup L_2$ (Lemma 12.27.18).

1. (T0) and (H0) to (H4) hold for $F_S$ and $x^a y^b$. The exceptional faces are $\operatorname{cone}(e_y)$ and $\operatorname{cone}(e_x, e_y)$, and $S_{\rm exc} = B_H = L_2$.
2. The centers of Theorem 12.28.10 map into $Z \cap L_1$.
3. With procedure 2 of Theorem 12.27.21, this gives a new proof of Theorem 12.27.21 that does not use Stage β.

Lean: none.

Status: proved here, given Theorem 12.25.7 and Theorem 12.16.14.

*Proof.* Part 1. (T0) holds as in Section 12.27. The polynomial $q$ is non-degenerate: its faces are $w^2$, $-y^3$ and $q$, and each has $\partial_w = 2 w$ or $\partial_y = -3 y^2$, which does not vanish on the torus. (H1) and (H2) hold as in Lemma 12.28.15, with $\operatorname{val}_q = \min(2 v_w, 3 v_y)$. The vertices of $\Gamma(F_S)$ are $z^p$, $w^4$ and $y^6$, and the proof of Lemma 12.28.15, part 2, gives (H3). For (H4) we repeat the proof of Lemma 12.28.15, part 3. If $t > \operatorname{val}_q(v)$, then $\operatorname{in} L = -\operatorname{in}_v q$ vanishes at $\zeta$, so it is $-q$, and its $y$-entry $3 y^2$ is not 0, while its $s$-entry is 0. As before this excludes $s^2$, $z^p + w^5$, $z^p$ and $w^5$. If $t = \operatorname{val}_q(v)$, then $\lambda = 2 s \ne 0$, the $y$-entries give $\operatorname{in}_v q = w^2$, and the $w$-entries give $[5 w^4] = -4 w^3$. So $v_w = v_z = 0 < v_y$, $t = 0$, $w = w_0$ and $z = z_1$, and $v_x \ge 0$ is free. So $v$ lies in the relative interior of $\operatorname{cone}(e_y)$ or of $\operatorname{cone}(e_x, e_y)$. On both cones $\operatorname{val}_q = 0$, and $\mu = 0$ because $z^p$ has the weight 0 at $e_x$ and at $e_y$. The converse is the computation at the end of the proof of Lemma 12.28.15. The orbits of the two cones form $\{y = 0, \ w z \ne 0\}$. This set contains $L_2$ and does not meet $L_1$, so $S_{\rm exc} = L_2$, and $L_2$ is closed.

Part 2. $J = (x^a y^b, z^p, w^4, y^6)$, so $V(J) = L_1$. On $V(x^a y^b, z^p, q^2, w^5)$ we have $z = w = 0$ and $q = -y^3 = 0$, so this set is $L_1$ too. Theorem 12.28.10 gives the claim.

Part 3. Procedure 1 is $\Pi_H$. Procedure 2 is the sequence of Theorem 12.27.13 for $F_2$ in the proof of Theorem 12.27.21, with its centers over $Z \cap L_2$ and $B_{\rm exc} = L_1$ (Lemma 12.27.20). Put $K_1 = Z \cap \{w z = 0\}$, $V_1 = \mathbb{A}^4 \setminus L_2$, $K_2 = Z \cap L_2$ and $V_2 = \{w z \ne 0\}$, as in the proof of Theorem 12.27.21. By part 2 the centers of procedure 1 lie over $Z \cap L_1 \subseteq K_1$. Proposition 12.27.12 gives a sequence $X_N \to \mathbb{A}^4$. Let $u$ be a point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ over $V_l$. For $l = 1$, $D_N$ is regular at $u$ unless $u$ lies over $B_H = L_2$, which does not meet $V_1$. For $l = 2$, $D_N$ is regular at $u$ unless $u$ lies over $L_1 \subseteq \{w z = 0\}$, which does not meet $V_2$. Lemma 12.16.68, part 5, gives the strong form. $\square$

**Corollary 12.28.22 (case (R) by Theorem H).** Let $k$ be algebraically closed of characteristic $p \ge 7$, let $a, b \ge 0$ with $a + b \ge 1$, and let $F_R = z^p + (w^2 - y^3)^2 + x w^5$, $q = w^2 - y^3$ and $P = z^p + s^2 + x w^5$. Then (T0) and (H0) to (H4) hold for $F_R$ and $x^a y^b$, and no face is exceptional. So $S_{\rm exc} = \emptyset$, and Theorem 12.28.10 alone gives K1 for $(\mathbb{A}^4_k, (F_R, x^a y^b))$ in the strong form $\mathrm{Princ}_4$. For $a, b \ge 1$ this is a third proof of Theorem 12.25.18, after Section 12.25 and Corollary 12.27.24.

Lean: none.

Status: proved here, given Theorem 12.25.7 and Theorem 12.16.14.

*Proof.* (T0), (H0) and (H1) hold as in Corollary 12.28.21. The five monomials of $F_R$ are pairwise different, so $\operatorname{val}_{F_R} = \min(p v_z, 2 \operatorname{val}_q, v_x + 5 v_w) = \operatorname{val}_P(v, \operatorname{val}_q(v))$, which is (H2). The vertices of $\Gamma(F_R)$ are $z^p$, $w^4$ and $y^6$: the monomial $x w^5$ is $w^4 + (1, 0, 1, 0)$, and $w^2 y^3$ is a midpoint. If $x w^5$ attains $\operatorname{val}_{F_R}$ at each ray of a cone, then so does $w^4$, so the proof of Lemma 12.28.15, part 2, gives (H3).

For (H4), let $(v, t)$ and $\zeta$ be as there, with $d(\operatorname{in} P) = \lambda \, d(\operatorname{in} L)$ at $\zeta$. If $x w^5$ is a term of $\operatorname{in} P$, then $d(\operatorname{in} P)$ has the $x$-entry $w^5 \ne 0$, while $d(\operatorname{in} L)$ has the $x$-entry 0 and is never 0: its $s$-entry is 1 when $t = \operatorname{val}_q(v)$, and $d(\operatorname{in}_v q) \ne 0$ on the torus when $t > \operatorname{val}_q(v)$. This is a contradiction. Otherwise $\operatorname{in} P$ is a sum of some of $z^p$ and $s^2$, and the computation of Corollary 12.28.21, part 1, ends at $-4 w^3 = 0$, which is false on the torus. So no pair as in (H4) exists, and no face is exceptional. $\square$

### The limits of Theorem H

The face hypothesis of Problem 12.27.31, part 1, speaks only of the faces of $F$. Hypothesis (H4) speaks of pairs of faces on the 5-dimensional torus. The next proposition shows that the first does not imply the second.

**Proposition 12.28.23 ((H4) fails for Example 12.27.28).** Let $p \ge 7$, let $F = (w^2 - y^3)^p + n + x y^{3p}$ with $n = y^{2p - 3} w^2 z^p$, as in Example 12.27.28, and let $q = w^2 - y^3$ and $P = s^p + n + x y^{3p}$.

1. $F = P(x, q)$. The exponent of $n$ is a vertex of $\Gamma(F)$. The only face of $F$ with a singular zero on the torus is $(w^2 - y^3)^p = (\operatorname{in}_v q)^p$, at the weights with $2 v_w = 3 v_y$ at which it is the face.
2. Let $v = (3 p, 2, 3, 3)$ and $t = 7$. Then $\operatorname{val}_q(v) = 6 < t$, $\operatorname{in}_{(v, t)} P = s^p + n$ and $\operatorname{in}_{(v, t)} L = -(w^2 - y^3)$. These two faces have common zeros on $\hat T$, and at each of them their differentials are linearly dependent. So (H4) fails.

Lean: none.

Status: proved here.

*Proof.* Part 1. In characteristic $p$, $q^p = w^{2p} - y^{3p}$, so $P(x, q) = F$. At the weight $(1, 1, 1, 0)$ the four terms $w^{2p}$, $y^{3p}$, $n$ and $x y^{3p}$ have the weights $2p$, $3p$, $2p - 1$ and $3p + 1$, so $n$ is the unique minimum, and its exponent is a vertex. The proof of Example 12.27.28 shows that the only face with a singular zero on the torus is $(w^2 - y^3)^p$, at weights with $2 v_w = 3 v_y$. At these weights $\operatorname{in}_v q = q$.

Part 2. At $v$ the weights of $w^2$ and $y^3$ are $6$ and $6$, so $\operatorname{val}_q(v) = 6$ and $\operatorname{in}_v q = q$. The weights of $s^p$, $n$ and $x y^{3p}$ at $(v, t)$ are $7p$, $2(2p - 3) + 6 + 3p = 7p$ and $3p + 6p = 9p$. This gives the faces, by (12.28.1). In the order $x, y, w, z, s$, and with $2p - 3 = -3$ in $k$,
$$d(s^p + n) = (0, \ -3 y^{2p - 4} w^2 z^p, \ 2 y^{2p - 3} w z^p, \ 0, \ 0), \qquad d(-(w^2 - y^3)) = (0, \ 3 y^2, \ -2 w, \ 0, \ 0).$$
On the torus the $y$-entries force $\lambda = -y^{2p - 6} w^2 z^p$, and then the $w$-entries agree if and only if $w^2 = y^3$. So the differentials are dependent exactly on $\{w^2 = y^3\}$. There $n = y^{2p} z^p = (y^2 z)^p$, and $s^p + n = (s + y^2 z)^p$. So the common zeros on $\hat T$ are the points with $w^2 = y^3$ and $s = -y^2 z$, and there are such points. At each of them the differentials are dependent, while $t > \operatorname{val}_q(v)$. This contradicts (H4). $\square$

In this example (H4) fails at a face pair whose restriction to $V(\operatorname{in}_v q)$ is a $p$-th power. A second re-embedding with the new coordinate $s' = s + y^2 z$ is the natural next step. Theorem 12.30.17 gives a version of Theorem 12.28.10 whose base is an embedded 4-fold such as $\widehat W$ instead of $\mathbb{A}^4$. For this example the global second re-embedding fails (H2) (Proposition 12.30.20), but a local form of it, a change of the coordinate $\beta$ in the chart of Lemma 12.27.8, works (Theorems 12.30.27 and 12.30.28). We also do not claim that (H4) fails only at $p$-th powers: a dependent pair can also come from a singular point of $V(F)$, as $R_2$ does in Lemma 12.28.15, on a face where $\mu$ or $\operatorname{val}_q$ is not linear.

**Question 12.28.24 (one hidden coordinate).** Let $k$ be algebraically closed of characteristic $p \ge 7$, and let $F$ and $x^\gamma$ satisfy (T0). Suppose that there is a non-degenerate polynomial $q$ such that each face $\operatorname{in}_v F$ with a singular zero on the torus is $c \chi^n (\operatorname{in}_v q)^e$ with $e \ge 2$ (where $\operatorname{in}_v q$ can be a binomial or have more terms), or has $v$ in the relative interior of a face of the orthant on which $\mu$ is linear. Does K1 hold in the strong form for $(\mathbb{A}^4_k, (F, x^\gamma))$?

Lean: none.

Status: open.

Example 12.27.28 satisfies this face hypothesis with $q = w^2 - y^3$ and $e = p$ (Proposition 12.28.23, part 1). Theorem 12.30.28 proves K1 in the strong form for it, so it is not a counterexample. A safer form of the question adds the condition $p \nmid e$. We do not claim that either form is true.

What we can prove is the conditional form that the proof of Theorem 12.28.19 uses. Assume (T0) and (H0) to (H4), and let $K_1$ be the union of the images in $\mathbb{A}^4$ of the centers of $\Pi_H$. It is closed, because $\Pi_H$ is proper. Let $K_2 \supseteq B_H \cap Z$ be closed, let $V_2 \supseteq K_2$ be open with $V_2 \cap K_1 = \emptyset$, and let there be a sequence of Lemma 12.16.68 for $V_2$, with its centers over $K_2$, after which $D$ is regular at each point of $\operatorname{Supp} D \cap \operatorname{Supp} G$. Put $V_1 = \mathbb{A}^4 \setminus K_2$. Then Proposition 12.27.12, applied as in the proof of Theorem 12.28.19, gives K1 for $(\mathbb{A}^4_k, (F, x^\gamma))$ in the strong form: over $V_1$ a bad point lies over $B_H \cap Z \subseteq K_2$, which does not meet $V_1$. The existence of the second sequence is a separate check in each case.

**Remark 12.28.25 (computer checks).** No item of this section depends on these runs. They test Theorem 12.28.19 and the face lemmas for some parameters. The counts of faces and of face pairs depend on the box of weights that is searched, so they agree only when the boxes agree.

1. The author. An engine in exact integer arithmetic for Stage M, the q-cones and $\hat\Sigma$, Stage Q and procedure 2, with the Newton rule for the choice of the center (a non-linear face of smallest dimension first, then the smallest entry sum of the new ray, then the lexicographic order), and Singular over $\mathbb{F}_p$ for the face checks and the chart tests. For $v$ in the box $[0, 7]^3 \times [0, 5]$: the faces of $F$ are 19 for $p = 7$ and 18 for $p = 11$, and 5 of them have a singular zero on the torus, as Lemma 12.28.12 predicts. The face pairs of (H4), for $\operatorname{val}_q(v) \le t \le \operatorname{val}_q(v) + 30$, are 67 and 60, and exactly one is dependent, as Lemma 12.28.15 predicts. The faces of $F_2$ are 22 and 21, and none in the open orthant has a singular zero on the torus. For $(p, a, b) = (7, 1, 1)$ the counts (centers / maximal cones) are 102/402 for Stage M, 344 maximal q-cones, 472/4050 for Stage Q and 31/118 for procedure 2. For $(11, 1, 1)$ they are 170/671, 522, 1261/10992 and 64/252. The chart tests pass on 2091 of 2091 and 5390 of 5390 charts of Stage Q, and on 60 of 60 and 114 of 114 charts of procedure 2. The negative controls fail as they must: the Stage Q test without the restriction to $\{w = 0\}$ fails on 27 of 2091 and 30 of 5390 charts, exactly the charts that contain $\operatorname{lift}(\operatorname{cone}(e_x, e_y))$; the same test on $X_M$ before Stage Q fails on 17 of 172 and 53 of 261 charts; and the procedure 2 test without its localization fails on 6 of 60 and 8 of 114 charts, exactly the charts that contain $\operatorname{cone}(e_x, e_y)$. The statements that all the maximal q-cones have dimension 4 and that no chart of Stage Q has a $\mathbb{G}_m$ factor were observed only for $(7, 1, 1)$ and $(11, 1, 1)$. The runs for $(7, 1, 6)$ and $(7, 2, 1)$ did not finish.
2. Referee A. Sympy 1.14 over $\mathbb{F}_p$. For $p = 7$ and $v$ in $[0, 7]^3 \times [0, 3]$: 19 faces of $F$, 5 of them with a singular zero on the torus, the five of Lemma 12.28.12. For $v \in [0, 3]^4$ and $\operatorname{val}_q(v) \le t \le \operatorname{val}_q(v) + 6$: 57 face pairs, exactly one dependent, the pair of Lemma 12.28.15, part 3. Also the formula for $F_2$, the identities of Proposition 12.28.14, and Proposition 12.28.23 for $p = 7, 11, 13$.
3. Referee B. An engine written independently, and Singular. It reproduces the author's counts and chart results exactly with the Newton rule. In the box $[0, 8]^3 \times [0, 5]$ it finds 20, 19 and 19 faces of $F$ for $p = 7, 11, 13$, with 5 degenerate, and 61, 61 and 64 face pairs, with 1 dependent. It confirms the radicals of Lemma 12.28.13. For $F_2$ in the box $[0, 12]^4$ it finds 5 degenerate faces on the boundary of the orthant; one of them is the face $F_2$ itself, whose singular zeros on the torus are the points of $C_1 \setminus \{0\}$. The runs that did not finish failed because of the order rule for the centers (smallest face first), not because of the parameters: with this rule the new rays approach the locus where the weights of the generators nearly tie, and the number of non-linear faces keeps growing. The rule "smallest new ray first" finished all 9 tested cases, among them $(7, 1, 6)$, $(7, 3, 5)$, $(11, 1, 7)$ and $(13, 7, 4)$ with $a + 2b > 12$, but there is no proof that it terminates. The cases $(7, 1, 6)$ and $(7, 3, 5)$ have the same Stage M (154/728, with 711 maximal q-cones), as Remark 12.28.20 predicts. In 12007 final charts the tests fail only over $R_2$ (Stage Q) or over the original origin (procedure 2). These chart checks are complete only for $(7, 1, 1)$ and for procedure 2; for the larger fans they are partial or sampled, because single charts were slow and the server ran short of disk.

The proof of Theorem 12.28.19 relies on the canonical order of Kollár, through Theorem 12.25.7, and not on these heuristics.

### Exercises

1. Verify $c \, q / y^3 = e^2 - c - c^4$ for $c = x^2 / y$ and $e = x w / y^2$, and compute the $2 \times 2$ minors of their exponent vectors. Hint: the vectors are $(2, -1, 0, 0)$ and $(1, -2, 1, 0)$.
2. Show that the discriminant of $c^4 + c$ is $-27$, and find its four roots. Hint: $c^4 + c = c (c + 1)(c^2 - c + 1)$.
3. Compute the coefficients $c_2$, $c_3$ and $c_4$ of $F_2$, and check that the coefficient of $w' r$ is $16/5$. Hint: Taylor expansion of $w^4 + w^5$ at $w_0 = -4/5$, and $-2 w^2 = -2 (w_0 + w')^2$.
4. At $v = (1, 2, 3, v_z)$ with $p v_z > 12$, show that $\operatorname{in}_v F = q^2$, and that $\operatorname{in}_{(v, 6)} P = s^2$. Hint: (12.28.2).
5. In Example 12.28.17, show that the dual basis of $(e_x, 0)$, $(e_y, 0)$, $(e_w, 2)$, $(e_z, 0)$ and $e_s$ is $x, y, w, z$ and $s / w^2$. Hint: Lemma 12.28.4, part 4.
6. Show that $a v_x + b v_y \ge \min(12 v_x, 6 v_y)$ on the orthant when $a + 2b \ge 12$, and find $(a, b)$ with $a + 2b = 11$ and a weight $v$ where it fails. Hint: Remark 12.28.20, part 2.
7. In case (S), show that the exceptional faces of Theorem 12.28.10 are $\operatorname{cone}(e_y)$ and $\operatorname{cone}(e_x, e_y)$. Hint: the $x$-entries of the differentials are 0.
8. In Proposition 12.28.23, show that the exponent of $n$ is a vertex of $\Gamma(F)$, and that $n = (y^2 z)^p$ on $\{w^2 = y^3\}$. Hint: the weight $(1, 1, 1, 0)$.
9. Compute $\lambda$ at the dependent zeros of Lemma 12.28.15, part 3, and check that $5 w_0^4 = \lambda \cdot (-2 w_0)$. Hint: $\lambda = 2 s = 2 w_0^2$.

### What this section does not prove

- It does not answer Question 12.28.24, and it does not prove K1 for Example 12.27.28 (Theorem 12.30.28 proves it).
- It does not treat several hidden coordinates $q_1, \dots, q_r$ whose regions meet. A version of Theorem 12.28.10 for them would need the functions $\operatorname{val}_{q_j}$ to be linear together on the cones of $W$, and a condition on the faces of $(P, s_1 - q_1, \dots, s_r - q_r)$.
- It does not treat polynomials for which (H0) fails, that is, a degenerate $q$.
- It does not give a general method for the points over $S_{\rm exc}$. In each application we give the second procedure by hand.
- It does not prove K1 in general, nor Conjecture 12.16.24 or Conjecture 12.16.25, nor part 2 of Problem 12.27.31.
- It works over an algebraically closed field. We do not do the descent to other fields here.
- For $a + 2b > 12$ the computer checks of Remark 12.28.25 test only the combinatorics and some charts. Theorem 12.28.19 for these $(a, b)$ rests on the proof.

### Status

- Lemmas 12.28.2, 12.28.6, 12.28.11 to 12.28.13, 12.28.15 and 12.28.18, Propositions 12.28.14 and 12.28.23, and Example 12.28.17 are proved here by hand.
- Lemmas 12.28.3 to 12.28.5 and 12.28.7 to 12.28.9 are proved here, given Theorem 12.25.7, that is, given [Kol07, Theorem 68].
- Theorem 12.28.10, Corollary 12.28.16, Theorem 12.28.19 and Corollaries 12.28.21 and 12.28.22 are proved here, given Theorem 12.25.7 and Theorem 12.16.14, that is, given [Kol07, Theorem 68] and [CJS20, Theorem 0.3] through Lemma 12.16.68, part 5. They do not depend on a computer.
- Question 12.28.24 is open. Remark 12.28.25 describes computer checks, and no item depends on them.
- The results come from a research note of this project and from two referee reports. Referee A read the hand proofs and checked the face lemmas by computer. Referee B replayed the whole procedure by computer, with its own engine. While we checked the note, we corrected these points. (1) Theorem 12.25.7 needs a quasi-projective toric variety, and Lemma 12.28.4, part 5, proves that $X_{\hat\Sigma}$ is quasi-projective. (2) Lemma 12.28.8 now says why the pair of the toric formulas is the pair of Lemma 12.16.68 on the G-side and on the D-side. (3) Lemma 12.28.7 (lifts persist) is proved before it is used. (4) Step 4 of the proof of Theorem 12.28.10 uses the chart $U_\gamma$. (5) A remark of the note said that a face pair with $t > \operatorname{val}_q(v)$ is never dependent when $\operatorname{in} P$ contains $s^e$ with $p \nmid e$. This is false when another monomial of $\operatorname{in} P$ contains $s$, for example for $\operatorname{in} P = (s - m)^2$ with a monomial $m$. We do not use it. (6) Proposition 12.28.14 now proves that $V(q) \cap T$ is irreducible, treats all of $GL(4, \mathbb{Z})$, and does not use a double cover. (7) In Lemma 12.28.13, $x = 0$ gives $y^3 = 0$. (8) $Z$ is $V(F) \cap V(x^a y^b)$, and Theorem 12.28.19 holds for all $a, b \ge 0$ that are not both 0. (9) $F_2$ has five degenerate faces on the boundary of the orthant, and one of them is $F_2$ itself. Lemma 12.28.18 does not need the list. (10) The note said that (H4) fails exactly where a hidden $p$-th power appears. This is not proved, and we do not claim it. (11) The general statement of the note is Question 12.28.24, not a theorem, and Example 12.27.28 satisfies its face hypothesis. (12) The patching of Corollary 12.28.21 is written out, and the proof of (H4) in Corollary 12.28.22 is shorter. (13) The computer remark says for which runs each observation holds, why some runs did not finish, and that the face counts depend on the box. (14) Step 2 of the proof of Theorem 12.28.10 proves the closedness of the centers with Lemma 12.27.10, part 2.

### Notes and references

Section 12.27 changes the torus coordinates so that a binomial face becomes a power of a coordinate. That method cannot reach the face $q^2$ of this section, because the zero set of $q$ on the torus is not rational (Proposition 12.28.14). Here we do not change the torus. We add the coordinate $s = q$ and embed the 4-fold as a graph in a toric variety of dimension 5. Re-embeddings of this kind are a standard idea in the study of singularities through toric geometry, for example in the work of Teissier on toric embedded resolution. The new parts are the conditions (H0) to (H4), the bookkeeping of Lemma 12.16.68 on the embedded 4-folds, and the application to the trinomial instance. The results are results of this project, not in a journal. Two referees of this project checked them.

- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Mathematics 2270, Springer (2020). Used: Theorem 0.3, through Theorem 12.16.14 and Lemma 12.16.68, part 5.
- [Ful93] W. Fulton, Introduction to toric varieties, Annals of Mathematics Studies 131, Princeton University Press (1993). Used: fans, star subdivisions, orbits and the charts of regular cones, as in Section 12.25.
- [Har] R. Hartshorne, Algebraic geometry, Graduate Texts in Mathematics 52, Springer (1977). Used: II, Corollary 7.15 (the strict transform of a closed subscheme is the blowup along the restricted center), in Lemma 12.28.5; II, Section 7 (projective bundles), in Lemma 12.28.4.
- [Kol07] J. Kollár, Lectures on Resolution of Singularities, Ann. of Math. Stud. 166 (2007), arXiv:math/0508332. Used: Theorem 68 (order reduction for ideals), through Theorem 12.25.7.
- [Mat] H. Matsumura, Commutative ring theory. Used: Theorem 19.3 (a localization of a regular local ring is regular), in Lemma 12.28.5 and Theorem 12.28.10.

### Appendix: reproducibility

All computations are exact: integer arithmetic for the fans, Gröbner bases over $\mathbb{F}_p$ in sympy for referee A, and Gröbner bases over $\mathbb{F}_p$ in Singular for the author and referee B. No floating point is used. No Lean was run. The programs and the logs belong to the research note and its referee reports, and they are not in the repository. The folders on the servers are deleted.

**Part 1: the author.** An engine for Stage M on the orthant of $x, y, w, z$, the q-cones and $\hat\Sigma$, Stage Q on $\hat\Sigma$, and procedure 2 on the orthant of $x, y, w', z'$, with the Newton rule and the combinatorial checks of Remark 12.28.25, item 1. The Singular face checks for $F$, for the face pairs of (H4) and for $F_2$. The Singular chart tests S (Stage Q, the strict transform of $\widehat W$ is regular), Q (Stage Q, restricted to $\{w = 0\}$) and P (procedure 2, localized at $w \ne 0$), and the negative controls N1, N2 and N3 of Remark 12.28.25, item 1.

**Part 2: referee A.** Scripts in sympy 1.14: Gröbner bases over $\mathbb{F}_p$ of each face, its partial derivatives and $1 - T x y w z$ (with $s$ for the face pairs, and the $2 \times 2$ minors of the Jacobian), with the faces found by a scan of integer weights; the formula for $F_2$; the identities of Proposition 12.28.14; and the weights and minors of Proposition 12.28.23, for $p = 7, 11, 13$.

**Part 3: referee B.** An engine written from the text, with the center rules Newton, maxord and minsum, and Singular scripts for the chart tests W (the strict transform of $\widehat W$ is regular and transversal to the orbits), D and R (the divisors at $\operatorname{Supp} G$), and NC (no common component), with tests over $R_2$ or over the original origin when a test fails.

**Summary.** The table lists each statement, its proof, and the independent check.

| statement | proof | independent check |
|---|---|---|
| Theorem 12.28.10 | by hand, given [Kol07, Theorem 68] and [CJS20, Theorem 0.3] | referee A read the proof; referee B (chart tests W on the final fans) |
| Lemma 12.28.12 | by hand | author and referees A and B (the five faces, $p = 7, 11, 13$) |
| Lemma 12.28.13 | by hand | referee B (radicals in Singular) |
| Proposition 12.28.14 | by hand | referee A (the identities and the minors) |
| Lemma 12.28.15 | by hand | author and referees A and B (one dependent face pair) |
| Lemma 12.28.18 | by hand | referee A (the formula for $F_2$); referee B (the faces of $F_2$) |
| Theorem 12.28.19 | by hand, given Theorem 12.28.10 | author ($(7, 1, 1)$ and $(11, 1, 1)$); referee B (9 cases with minsum, chart tests complete for $(7, 1, 1)$ and procedure 2) |
| Corollaries 12.28.21 and 12.28.22 | by hand, given Theorem 12.28.10 | none beyond the face lemmas of Sections 12.25 and 12.27 |
| Proposition 12.28.23 | by hand | referee A ($p = 7, 11, 13$) |
| Question 12.28.24 | open | none |
