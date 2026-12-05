---
title: Product centers for small b
nodes: [SG000000BV, SG000000CC, SG000000CD, SG000000CE, SG0000001J]
sources: [Ful93, Kol07, Mat, Stacks]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Product centers for small b

Section 12.22 proves K1 in the strong form for the test case (R), that is, for $(\mathbb{A}^4_k, (F, x^a y^b))$ with $F = z^p + (w^2 - y^3)^2 + x w^5$, for every prime $p \ge 7$, every $a \ge 1$ and every $b \ge 8$ (Theorem 12.22.36). The proof uses only product centers $\mathbb{A}^1_x \times C$. Its main input is the ratio bound: every center $c$ of the sequences there has $v_c(H) \le \tfrac{15}{2} v_c(y)$. For $b \ge 8$ this makes every exceptional divisor a component of $G = aX + bY$, so the bookkeeping of Proposition 12.16.15 works. For $b \le 7$ the bound is not enough. The curve $\ell_3$ of Lemma 12.22.6 has $v(H) = 14$ and $v(y) = 2$, and the curve after it has $v(H) = 15$ and $v(y) = 2$. So for $b = 7$ the first gets the coefficient 0 and the second gets the coefficient $-1$.

This section asks what happens for $b \le 7$ and $p \ge 11$. The answer has three parts. First, product centers cannot do it. For $p \ge 11$ and $b \le 7$ no sequence of product centers, not even in the two-sided class of Lemma 12.16.68, ends with a regular divisor (Theorem 12.24.3). The other orientation fails too (Lemma 12.24.4). So the bound $b \ge 8$ of Theorem 12.22.36 is sharp for product centers with one orientation (Corollary 12.24.5). Second, the impossibility lemmas of Section 12.16, which were proved for $p = 7$, hold for every $p \ge 7$ (Proposition 12.24.6). Third, for $b = 7$ and $p = 11, 13$ we leave the product class. After ten admissible product centers, the points where the divisor is not regular form three curves (Proposition 12.24.7). Near them the problem has three toric models (Lemma 12.24.8). One model is finished by one blowup for every $a \ge 2$ and every $p \ge 11$ (Proposition 12.24.9). For a list of pairs $(p, a)$ a computer finds local sequences for all three models, and two independent programs check them (Proposition 12.24.10). These local results do not yet give a global sequence. The gluing is open, and we list what it needs. We do not claim K1 for $b \le 7$ and $p \ge 11$.

We say which parts are proved by hand and which parts use a computer. Lemmas 12.24.1, 12.24.2, 12.24.4 and 12.24.8, parts 1 and 2, Theorem 12.24.3, Propositions 12.24.6, 12.24.9 and 12.24.11, and part 1 of Proposition 12.24.7 are proved by hand. Corollary 12.24.5 is proved by hand from Theorem 12.24.3 and Lemma 12.24.4 for $b \le 7$, and it uses the computer-assisted Theorem 12.22.36 for $b \ge 8$. Part 2 of Proposition 12.24.7, the chart forms in part 3 of Lemma 12.24.8, and Proposition 12.24.10 are computer-checked, each by two programs that share no code. The appendix at the end of the section lists the programs.

### Conventions

We keep the notation of Section 12.22. So $k$ is a field of characteristic $p$, $V = \mathbb{A}^3_k$ has the coordinates $y, w, z$, and $U = \mathbb{A}^1_x \times V$. We put $f_0 = z^p + (w^2 - y^3)^2$, so that $F = f_0 + x w^5$, and $H = V(F)$. The $x$-axis is $L = V(y, w, z)$, with the generic point $\eta_L$. We put $X = \operatorname{div}(x)$ and $Y = \operatorname{div}(y)$ on $U$, and we use $Y$ and $W$ also for $\operatorname{div}(y)$ and $\operatorname{div}(w)$ on $V$ and for their strict transforms. For a sequence of blowups of $V$ over the origin we use $A_i$, $B_i$, $m_c$ and $E_c$ as in Lemma 12.16.49. We use the same letter $E$ for a divisor of $V_i$ and for the divisor $\mathbb{A}^1 \times E$ of $U_i = \mathbb{A}^1 \times V_i$. For a subvariety $T$ we write $\xi(T)$ for its generic point.

Unless we say otherwise, the orientation is $D := H$ and $G := aX + bY$ with $a, b \ge 1$, as in Lemma 12.16.68. For a component $c$ of a center we put $\varphi(c) = v_c(G) - v_c(D) = a \, v_c(x) + b \, v_c(y) - v_c(H)$. By Lemma 12.16.68, part 4, the exceptional divisor of $c$ is a component of $G$ with the coefficient $\varphi(c)$ if $\varphi(c) > 0$, a component of $D$ with the coefficient $-\varphi(c)$ if $\varphi(c) < 0$, and a component of neither if $\varphi(c) = 0$. We say that a divisor is *on the side of* $G$ or of $D$.

A *product sequence* is a sequence of blowups as in Lemma 12.16.68 on $U$ whose centers are $C_i = \mathbb{A}^1 \times c_i$, where $c_i$ is an irreducible regular closed subscheme of dimension at most 1 of $V_i$, and $V_{i+1}$ is the blowup of $V_i$ along $c_i$. Blowups commute with flat base change [Stacks, Tag 0805], so $U_{i+1} = \mathbb{A}^1 \times V_{i+1}$. We say that a sequence as in Lemma 12.16.68 *has a regular end* if $D_N$ is regular at each point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$. This is the hypothesis of part 5 of that lemma. By Remark (2) after Lemma 12.16.68, it fails at a point $q$ of $\operatorname{Supp} G_N$ as soon as $H_N$ is not regular at $q$: then the local equation of $D_N$ at $q$ is the equation of $H_N$ times the equations of the other components, and it lies in $\mathfrak{m}_q^2$.

### Product centers and the forced chain

**Lemma 12.24.1 (product centers and generic points).** Let $k$ be algebraically closed of characteristic $p \ge 7$, let $a, b \ge 1$, and take a product sequence with $D := H$ and $G := aX + bY$.

1. Each $c_i$ lies over the origin of $V$. So Lemma 12.16.49 applies, and $H_i = V(A_i + x B_i)$. The strict transform of $X$ in $U_i$ is $\{0\} \times V_i$, with the coefficient $a$ in $G_i$, and $v_c(x) = 0$ for every center $c$.
2. Let $v$ be a point of $V_i$, and let $j \ge i$. Assume that none of $c_i, \dots, c_{j-1}$ contains the point over $v$. Then $V_j \to V_i$ is an isomorphism near the point $v_j$ over $v$. So for each point $u$ of $U_i$ over $v$, the map $U_j \to U_i$ is an isomorphism near the point over $u$, and the components of $D_j$ and $G_j$ through that point are the strict transforms of the components of $D_i$ and $G_i$ through $u$, with the same coefficients. If $v = \xi(c)$ for an irreducible curve $c$, then $c_j$ contains $v_j$ if and only if $c_j$ is the strict transform of $c$.
3. Let $c$ be an irreducible curve in $V_i$ such that $\mathbb{A}^1 \times c$ does not lie in $\operatorname{Supp} G_i$. Then no later center contains the point over $\xi(\{0\} \times c)$. If moreover $H_i$ is not regular at $\xi(\{0\} \times c)$, then the sequence does not have a regular end.
4. The first center is $C_0 = L$. It has $v(y) = 1$, $v(H) = 4$ and $\varphi = b - 4$.

Lean: none.

Status: proved here.

*Proof.* Part 1. We use induction on $i$. Assume that $c_0, \dots, c_{i-1}$ lie over the origin. Then the components of $G_i$ are $X$, $Y$ and some exceptional divisors, which lie over the origin. The center $C_i$ is irreducible and lies in $\operatorname{Supp} G_i$, so it lies in one component. It is not contained in $\{0\} \times V_i$, because it is a product. If it lies in an exceptional divisor, then $c_i$ lies over the origin. Otherwise $C_i$ lies in $Y$ and in a component of $D_i$. If that component is exceptional, we are done. If it is $H_i$, then $c_i \subseteq V(A_i, B_i) \cap Y$ by Lemma 12.16.49, part 3. Over $V \setminus \{0\}$ nothing has changed, and there $V(A_i, B_i) \cap Y = V(f_0, w^5, y) = V(y, w, z) = \{0\}$. So $c_i$ lies over the origin. For the strict transform of $X$: the preimage of $X = \{0\} \times V$ in $U_{i+1} = \mathbb{A}^1 \times V_{i+1}$ is $\operatorname{div}(x) = \{0\} \times V_{i+1}$, which is irreducible, reduced and not exceptional. So it is the strict transform, and its coefficient does not change. The function $x$ is a unit at the generic point of a product center, so $v_c(x) = 0$.

Part 2. The centers are closed. A blowup along a center that does not contain a point is an isomorphism near that point, and the new exceptional divisor does not pass through it. The product center $\mathbb{A}^1 \times c_l$ contains a point of $U_l$ if and only if $c_l$ contains its image in $V_l$. This gives the first claims, and Lemma 12.16.68, part 4, gives the coefficients. If $v = \xi(c)$, then $v_j$ is the generic point of the strict transform $c'$ of $c$. The center $c_j$ contains $v_j$ if and only if $c_j \supseteq c'$. Since $c_j$ is irreducible of dimension at most 1, this holds if and only if $c_j = c'$.

Part 3. Both $\xi(\mathbb{A}^1 \times c)$ and $\xi(\{0\} \times c)$ lie over $\xi(c)$. A product center contains one of them if and only if it contains $\xi(c)$ after projection, so by part 2 the first center that contains a point over either of them is $\mathbb{A}^1 \times c'$, where $c'$ is the strict transform of $c$. Assume that it is $C_j$. By part 2, the components of $G_j$ through $\xi(\mathbb{A}^1 \times c')$ are the strict transforms of those of $G_i$ through $\xi(\mathbb{A}^1 \times c)$, with the same coefficients. None of them contains $\mathbb{A}^1 \times c$. So $C_j$ does not lie in a component of $G_j$, and it is not admissible by Remark (3) after Lemma 12.16.68. This is a contradiction, so no such $j$ exists. Then $U_N \to U_i$ is an isomorphism near the point over $\xi(\{0\} \times c)$. This point lies on $X$, which has the coefficient $a \ge 1$ in $G_N$, and on $H_N$. If $H_i$ is not regular there, then $D_N$ is not regular there, as in the conventions.

Part 4. Before the first blowup of the origin, the fibre of $V_i \to V$ over the origin is one point. By part 1 every center lies over the origin, so the first center is the origin of $V$, and $C_0 = L$. Its valuation is the order function at $\eta_L$. By Lemma 12.22.6, part 1, $v(H) = 4$ and $v(y) = 1$, and $v(x) = 0$. $\square$

Part 3 is the whole mechanism of this section. A product center through the generic point of $\{0\} \times c$ is $\mathbb{A}^1 \times c$, and it must lie on a divisor on the side of $G$. If the only divisors through $\xi(c)$ are on the side of $D$ or have the coefficient 0, then the singular points of $H$ on $\{0\} \times c \subseteq X$ are never touched. The order of the centers does not matter, and other centers may be put in between.

We now follow the chain of curves of Section 12.22. Recall from Lemma 12.22.6 the curves $\ell_1 = E_1 \cap W$, $\ell_2 = E_1 \cap E_2$ and $\ell_3 \subseteq E_3$, and from Lemma 12.22.7 the divisor $E'$ of $\ell_3$. Lemma 12.22.7, part 3, calls the curve $V(e, S_1)$ on $E'$ the curve $D$. Here $D$ is a divisor, so we call this curve $\Delta$. In the table after Corollary 12.22.9, $E'$ is $E_{10}$ and the blowup of $\Delta$ is step 11.

**Lemma 12.24.2 (the forced chain).** Let $k$ be algebraically closed of characteristic $p \ge 11$. Blow up in $V$ the origin, $\ell_1$, $\ell_2$ and $\ell_3$, in this order.

1. The values and the coefficients are:

| center | $v(y)$ | $v(H)$ | $\varphi$ |
|---|---|---|---|
| the origin | 1 | 4 | $b - 4$ |
| $\ell_1$ | 1 | 6 | $b - 6$ |
| $\ell_2$ | 2 | 12 | $2b - 12$ |
| $\ell_3$ | 2 | 14 | $2b - 14$ |
| $\Delta$ | 2 | 15 | $2b - 15$ |

The last row is the value of the curve $\Delta$, if it is blown up after $\ell_3$.
2. The strict transform of $H$ contains $\mathbb{A}^1 \times \ell_1$, $\mathbb{A}^1 \times \ell_2$ and $\mathbb{A}^1 \times \ell_3$ with the order 2, after the blowup of the origin, of $\ell_1$ and of $\ell_2$, respectively. So it is not regular at any point of these surfaces. After the blowup of $\ell_3$ it contains $\mathbb{A}^1 \times \Delta$ with the order 1, and it is not regular at any point of the curve $\Sigma = \{0\} \times \Delta$.
3. Among $Y$ and the exceptional divisors, the point $\xi(\ell_1)$ lies on $E_1$ only, $\xi(\ell_2)$ lies on $E_1$ and $E_2$ only, $\xi(\ell_3)$ lies on $E_3$ only, and $\xi(\Delta)$ lies on $E'$ only.

Lean: none.

Status: proved here.

*Proof.* Part 1. The values of the origin, $\ell_1$ and $\ell_2$ are Lemma 12.22.6, parts 1, 2 and 4. The values of $\ell_3$ and $\Delta$ are Lemma 12.22.7, parts 2 and 3. By Lemma 12.24.1, part 1, $v(x) = 0$, so $\varphi = b \, v(y) - v(H)$.

Part 2. By Lemma 12.22.6, $(\operatorname{ord} A, \operatorname{ord} B)$ is $(2, 6)$ along $\ell_1$, $(2, 5)$ along $\ell_2$ and $(2, 3)$ along $\ell_3$. By Lemma 12.16.49, part 3, the strict transform of $H$ has the order $m_c = 2$ along $\mathbb{A}^1 \times c$ for these three curves. A hypersurface with order 2 at the generic point of a subvariety is not regular there, and the non-regular locus is closed, so it contains the whole surface. For $\Delta$ we use the chart $S = e S_1$ of Lemma 12.22.7, part 2. There $E' = \{e = 0\}$, $\Delta = V(e, S_1)$, and
$$A = t^{-6} \big(e^{2p-14} Z^p + S_1^2\big), \qquad B = t^4 e,$$
where $t$ is the unit near $t = 1$ with $(t - 1) t^3 = e S_1$. So $\operatorname{ord}_\Delta A = 2$ and $\operatorname{ord}_\Delta B = 1$, and $m_\Delta = 1$. The strict transform of $H$ is $V(t^{-6} h)$ with
$$h = S_1^2 + e^{k} Z^p + x \, t^{10} e, \qquad k = 2p - 14.$$
On $\Sigma = V(x, e, S_1)$ the function $h$ is 0, and
$$dh = 2 S_1 \, dS_1 + \big(k e^{k-1} Z^p + x \, \partial_e(t^{10} e)\big) \, de + x \, \partial_{S_1}(t^{10}) e \, dS_1 + t^{10} e \, dx,$$
because $d(Z^p) = p Z^{p-1} dZ = 0$. Each coefficient vanishes on $\Sigma$: the first because $S_1 = 0$, the second because $x = 0$ and $k - 1 = 2p - 15 \ge 1$, and the last two because $x = e = 0$. So $h \in \mathfrak{m}^2$ at each point of $\Sigma$, and the strict transform of $H$ is not regular there.

Part 3. In the chart $w = y w_1$, $z = y z_1$ of Lemma 12.22.6, part 1, the curve $\ell_1$ is $V(y, w_1)$, and $Y$ does not meet this chart. In the chart $y = z y_1$, $w = z w_1$ it is $V(z, w_1)$, and $Y = \{y_1 = 0\}$ does not contain it. The only exceptional divisor is $E_1$. In the chart $z = w_1 z'$ of Lemma 12.22.6, part 2, $\ell_2 = V(z', w_1)$, $E_1 = \{z' = 0\}$, $E_2 = \{w_1 = 0\}$ and $Y = \{y_1 = 0\}$, so $\xi(\ell_2)$ lies on $E_1$ and $E_2$ and not on $Y$. By Lemma 12.22.7, part 1, no divisor other than $E_3$ meets the chart of $\ell_3$ near $\ell_3$. In the chart $S = e S_1$ the exceptional divisor $E'$ is $\{e = 0\}$, the strict transform of $E_3$ lies in the other chart, and $E_2 = \{t = 0\}$ is far from $t = 1$. So $\xi(\Delta)$ lies on $E'$ only. $\square$

The inequality $2p - 15 \ge 1$ is the one the proof needs. It holds for $p \ge 8$, so for every prime $p \ge 11$. For $p = 7$ we have $2p - 14 = 0$, and the restriction of $A$ to $E'$ is $S_1^2 + Z^7$ (Lemma 12.22.7, part 4). Then there is no curve $\Delta$ of this form, and part 2 fails.

### No product sequence for $b \le 7$

**Theorem 12.24.3 (no product sequence for $b \le 7$).** Let $k$ be algebraically closed of characteristic $p \ge 11$, and let $a \ge 1$ and $1 \le b \le 7$. Then no product sequence as in Lemma 12.16.68, with $D := H$ and $G := aX + bY$, has a regular end. In particular no sequence of product centers as in Proposition 12.16.15 or Theorem 12.16.27 ends with a regular divisor.

Lean: none.

Status: proved here.

*Proof.* Assume that such a sequence exists. We use one argument many times.

(*) Let $c$ be one of the curves $\ell_1$, $\ell_2$, $\ell_3$ of Lemma 12.24.2, at a stage $i$ where the point over $\xi(c)$ exists and where, near this point, the blowups so far are those of the chain. Then the strict transform of $H$ is not regular along $\mathbb{A}^1 \times c$, by Lemma 12.24.2, part 2. If $\mathbb{A}^1 \times c$ does not lie in $\operatorname{Supp} G_i$, Lemma 12.24.1, part 3, gives a contradiction. If it lies in $\operatorname{Supp} G_i$, then $\xi(\mathbb{A}^1 \times c)$ is a point of $\operatorname{Supp} G_i$ at which $H_i$ is not regular. A sequence with a regular end must then blow up a center through the point over it, because otherwise $U_N \to U_i$ is an isomorphism near this point (Lemma 12.24.1, part 2). By Lemma 12.24.1, part 2, the first such center is $\mathbb{A}^1 \times c$. After it, near the points over $\xi(c)$, the blowups are again those of the chain.

By part 2 of Lemma 12.24.1, the local rings at the points over $\xi(\ell_1)$, $\xi(\ell_2)$, $\xi(\ell_3)$ and $\xi(\Delta)$, and the divisors through them with their coefficients, are the same as for the chain alone. So Lemma 12.24.2 applies at these points. By Lemma 12.24.1, part 4, the first center is $L$, and $E_1$ has $\varphi = b - 4$. By Lemma 12.24.2, part 3, the divisors through $\xi(\mathbb{A}^1 \times \ell_1)$ are $E_1$ only, through $\xi(\mathbb{A}^1 \times \ell_2)$ they are $E_1$ and $E_2$, through $\xi(\mathbb{A}^1 \times \ell_3)$ it is $E_3$ only, and through $\xi(\mathbb{A}^1 \times \Delta)$ it is $E'$ only. The surface $X$ contains none of these product surfaces.

Case $b \le 4$. $E_1$ has the coefficient $b - 4 \le 0$, so it is not on the side of $G$, and $\mathbb{A}^1 \times \ell_1$ does not lie in $\operatorname{Supp} G_1$. By (*) there is a contradiction at $\xi(\{0\} \times \ell_1)$.

Case $b = 5$. The coefficients are $1$, $-1$ and $-2$ for $E_1$, $E_2$ and $E_3$. The surface $\mathbb{A}^1 \times \ell_1$ lies on $E_1$, on the side of $G$, so by (*) it is blown up, and $E_2$ is on the side of $D$. The surface $\mathbb{A}^1 \times \ell_2$ lies on $E_1$, so it is blown up, and $E_3$ is on the side of $D$. The surface $\mathbb{A}^1 \times \ell_3$ lies on $E_3$ only, so it is not in $\operatorname{Supp} G$, and (*) gives a contradiction at $\xi(\{0\} \times \ell_3)$.

Case $b = 6$. The coefficients are $2$, $0$ and $0$. As before $\mathbb{A}^1 \times \ell_1$ and $\mathbb{A}^1 \times \ell_2$ are blown up, since they lie on $E_1$. The surface $\mathbb{A}^1 \times \ell_3$ lies on $E_3$ only, which has the coefficient 0. So (*) gives a contradiction at $\xi(\{0\} \times \ell_3)$.

Case $b = 7$. The coefficients are $3$, $1$ and $2$, all on the side of $G$. So $\mathbb{A}^1 \times \ell_1$, $\mathbb{A}^1 \times \ell_2$ and $\mathbb{A}^1 \times \ell_3$ are blown up, and $E'$ has the coefficient $2 \cdot 7 - 14 = 0$. By Lemma 12.24.2, part 2, the strict transform of $H$ is not regular along $\Sigma = \{0\} \times \Delta$. The surface $\mathbb{A}^1 \times \Delta$ lies on $E'$ only, so it does not lie in $\operatorname{Supp} G$. By Lemma 12.24.1, part 3, the sequence has no regular end.

In each case we reach a contradiction. For the last sentence, take a sequence as in Proposition 12.16.15 or Theorem 12.16.27 whose centers have product components, and blow up the components of each center one at a time. This changes nothing, because they are disjoint. Each center then lies in $\operatorname{Supp} D_i \cap \operatorname{Supp} G_i$, the condition $v_c(G) \ge v_c(D)$ puts every exceptional divisor on the side of $G$ or gives it the coefficient 0, and $D_i$ is the strict transform of $D$, as in Remark (1) after Lemma 12.16.68. The end condition of these results says that $D_N$ is regular near $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$. So we get a product sequence with a regular end, which we have excluded. $\square$

*Remarks.* (1) For $b = 7$ the center $\mathbb{A}^1 \times \Delta$ fails twice: it is not admissible, and if it were, it would have $\varphi = 2 \cdot 7 - 15 = -1$. The obstruction is the ratio $\tfrac{15}{2}$ of Theorem 12.22.4, which is attained here. (2) Remark (2) after Corollary 12.22.5 says that product centers cannot give $b \le 7$ in the order class of Theorem 12.16.27. Theorem 12.24.3 extends this to the two-sided class, where the coefficients of the exceptional divisors may be negative and the order condition is dropped. (3) The proof uses only the generic points of the chain. It does not depend on the order of the centers, and it allows any other product centers in between.

Now we turn to the other orientation. Lemma 12.16.60 excludes it in the order class when $a \ge 2$ or $b \ge 2$. For product sequences we can say more: the two-sided class is closed too, also for $a = b = 1$.

**Lemma 12.24.4 (the orientation $D := aX + bY$).** Let $k$ be algebraically closed of characteristic $p \ge 7$, and let $a, b \ge 1$. Then no product sequence as in Lemma 12.16.68, with $D := aX + bY$ and $G := H$, has a regular end.

Lean: none.

Status: proved here.

*Proof.* In each case we find a point $\eta$ of $\operatorname{Supp} D \cap \operatorname{Supp} G$ at which $D$ is not regular and that no product center can contain, or that only a non-admissible product center can contain. Then $U_N \to U$ is an isomorphism near the point over $\eta$, by Lemma 12.24.1, part 2, whose proof does not use the orientation. So $D_N$ is not regular at that point, which lies on $H_N \subseteq \operatorname{Supp} G_N$.

Case $b \ge 2$. Let $\eta$ be the generic point of a component of $S_Y = V(y, z^p + w^4 (1 + x w))$. This is a surface in $Y \cong \mathbb{A}^3$, so no component lies in the curve $V(x, y, z^p + w^4)$. Hence $x$ is a unit at $\eta$, and near $\eta$ the divisor $D$ is $bY$, which is not regular since $y^b \in \mathfrak{m}_\eta^2$. The image of $S_Y$ in $V$ is dense in the plane $\{y = 0\}$: for a point $(0, w, z)$ with $w \ne 0$, the value $x = -(z^p + w^4) / w^5$ gives a point of $S_Y$. So the image of $\eta$ in $V$ is the generic point of $\{y = 0\}$, and of its strict transforms. A product center $\mathbb{A}^1 \times c$ contains the point over $\eta$ only if $c$ contains the generic point of a surface, which is impossible since $\dim c \le 1$.

Case $a \ge 2$. Let $\eta$ be the generic point of a component of $X \cap H = \{0\} \times V(z^p + (w^2 - y^3)^2)$. The surface $V(z^p + (w^2 - y^3)^2)$ is not contained in $\{y = 0\}$, because $z^p + w^4$ is not 0. So $y$ is a unit at $\eta$, and near $\eta$ the divisor $D$ is $aX$, which is not regular. The image of $\eta$ in $V$ is the generic point of a surface, and no product center contains the point over $\eta$, as before.

Case $a = b = 1$. Let $\zeta$ be the generic point of $V(x, y, z^p + w^4)$, which is irreducible because $w^4$ is not a $p$-th power in $k(w)$. Here $D = X + Y$ has two components through $\zeta$, so it is not regular at $\zeta$, and $\zeta \in H$. Its image in $V$ is the generic point of the curve $c_0 = V(y, z^p + w^4)$. By Lemma 12.24.1, part 2, the only product center that can contain the point over $\zeta$ is $\mathbb{A}^1 \times c_0'$, with $c_0'$ the strict transform of $c_0$. Before such a center is blown up, the components of $G_i$ through $\xi(\mathbb{A}^1 \times c_0')$ are those of $G = H$ through $\xi(\mathbb{A}^1 \times c_0)$, again by part 2. But $\mathbb{A}^1 \times c_0$ does not lie in $H$: on it $F = x w^5$, and $w$ is not 0 on $c_0$. So $\mathbb{A}^1 \times c_0'$ never lies in $\operatorname{Supp} G_i$, and it is never admissible. $\square$

**Corollary 12.24.5 (the bound for product sequences).** Let $p \ge 11$ be prime, let $k$ be algebraically closed of characteristic $p$, and let $a \ge 1$. Then there is a product sequence as in Lemma 12.16.68 with a regular end, for $(D, G) = (H, aX + bY)$ or for $(D, G) = (aX + bY, H)$, if and only if $b \ge 8$. For $b \ge 8$ there is one with $D := H$, and it gives the strong form of K1 for $(\mathbb{A}^4_k, (F, x^a y^b))$.

Lean: none.

Status: proved here. The direction $b \ge 8$ uses the finishing sequences behind Theorem 12.22.36, so it is computer-assisted.

*Proof.* Let $b \le 7$. Theorem 12.24.3 excludes $D := H$, and Lemma 12.24.4 excludes $D := aX + bY$.

Let $b \ge 8$. For $p = 11$ the proof of Proposition 12.16.51 gives a finishing sequence in the sense of Definition 12.22.1 with all ratios at most $\tfrac{15}{2}$, and for $p \ge 13$ Theorem 12.22.35 gives one, defined over $\mathbb{F}_p$. Take its base change to $k$, and blow up the components of each center one at a time. This changes nothing, because the components of a regular center are disjoint. We get a product sequence with centers $\mathbb{A}^1 \times c$ over the origin, with $c \subseteq V(A_i, B_i)$. By Lemma 12.16.49, part 3, each center lies in $H_i$. Each center lies over the origin, so in a component of the preimage of $Y$, that is, in $Y$ or in an exceptional divisor. Each component $c$ has $v_c(H) \le \tfrac{15}{2} v_c(y) < 8 v_c(y)$ and $v_c(x) = 0$, so $\varphi(c) \ge 8 v_c(y) - v_c(H) > 0$. So every exceptional divisor is on the side of $G$, every center lies in $\operatorname{Supp} D_i \cap \operatorname{Supp} G_i$, and $D_i = H_i$. At the end, $H_N$ is regular at every point over the origin, by Lemma 12.16.49, part 4, since no point is bad. Off the preimage of $\mathbb{A}^1 \times \{0\}$ nothing has changed, and $H$ is regular there by Example 12.16.31, part 1, since $\operatorname{Sing} H = L$. So $D_N = H_N$ is regular, and Lemma 12.16.68, part 5, gives the conclusion of Theorem 12.16.14, the strong form of K1. $\square$

*Remarks.* (1) The word "single" matters. The corollary is about sequences that end with one orientation on the whole of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$. Lemma 12.16.69 allows a split end, with different orientations on disjoint closed pieces. Theorem 12.24.3 and Lemma 12.24.4 treat each orientation alone, so they do not exclude a product sequence with a split end. The bad points in the proof of Theorem 12.24.3 lie on $X$, but we have not written out an argument that rules out a split end near them. (2) The corollary says nothing about centers that are not products. The rest of the section uses such centers. (3) The bound does not move with $p$: Theorem 12.22.4 bounds the ratio by $\tfrac{15}{2}$ for every $p$, and Theorem 12.24.3 shows that this ratio is attained by a center that cannot be avoided at $b = 7$.

### The lemmas of Section 12.16 for every $p$

Lemmas 12.16.59 to 12.16.61 are stated for $p = 7$. They block the order class of Proposition 12.16.15 for some small $b$. Their proofs use $p = 7$ in three places only.

**Proposition 12.24.6 (Lemmas 12.16.59 to 12.16.61 for every $p \ge 7$).** Let $k$ be algebraically closed of characteristic $p \ge 7$, and replace $z^7$ by $z^p$ in $F$. Then Lemmas 12.16.59, 12.16.60 and 12.16.61, and parts 1 to 3 of Proposition 12.16.75, hold word for word. In particular:

1. for $b \le 3$ there is no sequence as in Proposition 12.16.15 with $D := H$;
2. if $a \ge 2$ or $b \ge 2$, there is no sequence as in Proposition 12.16.15 with $D := aX + bY$;
3. for $b = 5$ there is no sequence as in Proposition 12.16.15 in either orientation.

Lean: none.

Status: proved here.

*Proof.* We go through the proofs and list the places where $p = 7$ enters. All three are facts that hold for every $p \ge 7$.

(A) The surface $S_Y = V(y, z^p + w^4 (1 + x w))$ is irreducible. In characteristic $p$, the polynomial $z^p - g$ over a field $K$ is irreducible unless $g$ is a $p$-th power in $K$. Here $g = -w^4 (1 + x w)$ and $K = k(x, w)$. Its derivative in $w$ is $-w^3 (4 + 5 x w)$, which is not 0 because $p \nmid 4$. A $p$-th power has derivative 0, so $g$ is not a $p$-th power. Also $\operatorname{ord}_L F = \min(p, 4, 5) = 4$. This is all that Lemma 12.16.59 and the first case of Lemma 12.16.60 use. Example 12.16.31, part 1, which gives $\operatorname{Sing} H = L$, is stated for every $p \ge 7$.

(B) The surface $S_X = V(x, z^p + (w^2 - y^3)^2)$ is irreducible, because the derivative of $(w^2 - y^3)^2$ in $w$ is $4 w (w^2 - y^3) \ne 0$. This is the second case of Lemma 12.16.60.

(C) In the chart $w = y w_1$, $z = y z_1$ of the blowup of $L$,
$$F = y^4 f_1, \qquad f_1 = (w_1^2 - y)^2 + x y w_1^5 + y^{p-4} z_1^p.$$
Each term of $f_1$ lies in $(y, w_1)^2$, because $p - 4 \ge 2$. So the strict transform of $H$ has the order 2 at the generic point of $V(y, w_1)$, and the forced center there has $v(H) = 4 + 2 = 6$ and $v(y) = 1$. This is what Lemma 12.16.61 uses.

The rest of the proofs does not use $p$. Proposition 12.16.75, parts 1 to 3, repeats these proofs without the order condition, so it holds too. $\square$

So for every $p \ge 7$ the order route with $D := H$ is closed for $b \le 3$ and $b = 5$, and the order route with $D := aX + bY$ is closed unless $a = b = 1$. For $b = 4$ and $b = 6$ the lemmas do not close it.

### The case $b = 7$ at $p = 11$ and $13$: the prefix and the bad locus

By Theorem 12.24.3, every route for $b \le 7$ and $p \ge 11$ must use a center that is not a product. For $b = 7$ we start with the product centers of Section 12.22 that have ratio at most 7, and we look at what is left.

**Proposition 12.24.7 (the prefix and the bad locus).** Let $k$ be algebraically closed of characteristic $p \in \{11, 13\}$, let $b = 7$ and $a \ge 1$, and let $D := H$ and $G := aX + 7Y$. Blow up the following ten product centers $\mathbb{A}^1 \times c$, in this order. The steps are numbered as in the table after Corollary 12.22.9. Steps 1 to 10 are the centers of that table. Step 12 is the curve $V(Y, S_1)$ in the chart $S = e S_1$ of Lemma 12.22.8, part 2, and step 13 is the curve $V(Y, S_2)$ in the chart $S_1 = Y S_2$ after step 12. Steps 11 and 14 of the table, with $\varphi = 14 - 15 = -1$ and $\varphi = 28 - 30 = -2$, are left out.

| step | $c$ | $v(y)$ | $v(H)$ | $\varphi$ | $c$ lies on |
|---|---|---|---|---|---|
| 1 | the origin | 1 | 4 | 3 | $Y$ |
| 2 | $\ell_1 = E_1 \cap W$ | 1 | 6 | 1 | $E_1$ |
| 3a | $\ell_2 = E_1 \cap E_2$ | 2 | 12 | 2 | $E_1$ |
| 3b | $C' = E_2 \cap Y$ | 2 | 8 | 6 | $Y$ |
| 7 | $E_{3b} \cap W$ | 2 | 11 or 12 | 3 or 2 | $E_{3b}$ |
| 8 | $V(T_1, Y)$ | 3 | 16 | 5 | $E_{3b}$ |
| 9 | $V(T_2, Y)$ | 4 | 24 | 4 | $E_8$ |
| 10 | $\ell_3$ | 2 | 14 | 0 | $E_{3a}$ |
| 12 | $V(Y, S_1)$ | 4 | 26 | 2 | $E_9$ |
| 13 | $V(Y, S_2)$ | 4 | 28 | 0 | $E_{12}$ |

At step 7 the first value is for $p = 11$ and the second for $p = 13$. Here $E_{3a}$ is the divisor $E_3$ of Lemma 12.22.6, and $E_{10}$ is the divisor $E'$ of Lemma 12.22.7.

1. Every center lies in $H_i$ and in a divisor on the side of $G$, as the last column says, and has the values and the coefficient $\varphi$ of the table. All coefficients are at least 0, so there are no divisors on the side of $D$, and $D_i = H_i$. The divisors $E_{10}$ and $E_{13}$ have the coefficient 0.
2. Each center is regular. After the ten steps, the set of points of $\operatorname{Supp} G_N$ at which $D_N$ is not regular is
$$\Sigma \cup (\{0\} \times c_{14}) \cup (\mathbb{A}^1 \times P').$$
Here $\Sigma = \{0\} \times \bar\Delta$, with $\bar\Delta \subseteq E_{10}$ the closure of the curve $\Delta$ of Lemma 12.24.2; the curve $c_{14} \subseteq E_{13}$ is the closure of $V(Y, S_3)$ in the chart $S_2 = Y S_3$ after step 13; and $P'$ is the point where $c_{14}$ meets $E_7$, which lies over $P_W$. The curves $\bar\Delta$ and $c_{14}$ meet in one point $Q'$, which lies over the point $Q$ of Lemma 12.22.6. The first two pieces lie in $X$, and the third lies in $E_7$.

Lean: none.

Status: part 1 is proved here. Part 2 is computer-checked by two programs that share no code (see the appendix). The regularity of the centers of steps 12 and 13 at their points over $P_W$ is part of this check.

*Proof of part 1.* For steps 1 to 10, Corollary 12.22.9 and Lemma 12.22.11 show that the centers lie in $V(A_i, B_i)$, so the product centers lie in $H_i$ by Lemma 12.16.49, part 3, and they give the values in the table. Leaving out step 11 changes nothing near the centers of steps 1 to 10. For step 12 we use the chart of Lemma 12.22.8, part 2, after step 10. There, near $T_3 = 1$,
$$A = T_3^{p-7} \big(T_3 \, e^{\alpha - 2} Y^{\beta} + S_1^2\big), \qquad B = T_3^4 \, e \, Y^6,$$
with $\alpha = 2p - 12$, $\beta = 3p - 24$, $E_{10} = \{e = 0\}$ and $E_9 = \{Y = 0\}$. Along $V(Y, S_1)$ we have $\operatorname{ord} A = 2$ and $\operatorname{ord} B = 6$, so $m = 2$. The curve lies on $E_9$ and not on $E_{10}$, so $v(H) = 2 + 24 = 26$ by Lemma 12.22.3, part 3, and $v(y) = 4$, as in the proof of Lemma 12.22.8, part 4. In the chart $S_1 = Y S_2$ the pair is $(T_3^{p-7} (T_3 e^{\alpha - 2} Y^{\beta - 2} + S_2^2), \ T_3^4 e Y^4)$ with the new divisor $E_{12} = \{Y = 0\}$. Along $V(Y, S_2)$ the orders are 2 and 4, the curve lies on $E_{12}$ only, and $v(H) = 2 + 26 = 28$, $v(y) = 4$. Then $\varphi = 7 v(y) - v(H)$ gives the column $\varphi$. Each center lies on the divisor of the last column. That divisor has a positive coefficient: $Y$ has 7, and the exceptional divisors have the coefficients of the table. $\square$

The proof of part 2 is a computation of the singular locus in every chart of a cover of $U_N$ over the origin, with Gröbner bases over $\mathbb{F}_p$, followed by a list of the divisors that contain or meet each component. Off the preimage of the origin of $V$, $H$ is regular. The components of the singular locus of $H_N$ that meet $\operatorname{Supp} G_N$ are the curve $\Sigma$ and the surface $\mathbb{A}^1 \times c_{14}$. The surface meets $\operatorname{Supp} G_N$ along $\{0\} \times c_{14}$ and along $\mathbb{A}^1 \times P'$, since $E_{13}$ has the coefficient 0 and $E_7$ is on the side of $G$.

Near the bad locus the problem has three models. In each of them we use coordinates $(x, u_2, u_3, u_4)$ on $\mathbb{A}^4$, a polynomial $h$, and a coefficient for each coordinate hyperplane that is a divisor. We say that the model *describes* an open set $N \subseteq U_N$ if there is an étale morphism $\psi \colon N \to \mathbb{A}^4$ with $H_N \cap N = \psi^{-1}(V(h))$, such that each component of $D_N$ or $G_N$ that meets $N$ is the preimage of a coordinate hyperplane, with the given coefficient. The morphism $\psi$ is flat with regular fibres, so a local ring of $D_N$ is regular if and only if the corresponding local ring in the model is regular [Mat, Theorem 23.7].

**Lemma 12.24.8 (three local models).** In the setting of Proposition 12.24.7, put $k_0 = 2p - 14$ and $m = 3p - 28$, so $(k_0, m) = (8, 5)$ for $p = 11$ and $(12, 11)$ for $p = 13$.

1. (The model $L\Sigma$.) A neighbourhood of $\mathbb{A}^1 \times (\bar\Delta \setminus \{Q'\})$ is described by $h = S^2 + x e + e^{k_0} Z^p$ in the coordinates $(x, e, S, Z)$, with the divisors $X = \{x = 0\}$ with the coefficient $a$ and $E_{10} = \{e = 0\}$ with the coefficient 0. Here $\Sigma$ is $V(x, e, S)$.
2. (The model $LQ$.) A neighbourhood of $\mathbb{A}^1 \times (c_{14} \setminus \{P'\})$ is described by $h = S^2 + x e Y^2 + e^{k_0} Y^m$ in the coordinates $(x, e, Y, S)$, with the divisors $X$, $E_{10} = \{e = 0\}$ and $E_{13} = \{Y = 0\}$, with the coefficients $a$, 0 and 0. Here $Q'$ is the origin, $\Sigma$ is $V(x, e, S)$ and $\{0\} \times c_{14}$ is $V(x, Y, S)$.
3. (The model $PW$.) A neighbourhood of $\mathbb{A}^1 \times P'$ is described, in the coordinates $(x, e_7, Y, S)$ with the divisors $X$, $E_7 = \{e_7 = 0\}$ and $E_{13} = \{Y = 0\}$, by
$$h = e_7 S^2 + Y^5 + x e_7^4 Y^2 \quad (p = 11), \qquad h = S^2 + e_7 Y^{11} + x e_7^3 Y^2 \quad (p = 13),$$
with the coefficients $(a, 3, 0)$ for $p = 11$ and $(a, 2, 0)$ for $p = 13$. Here $P'$ is the origin, $\mathbb{A}^1 \times P'$ is $V(e_7, Y, S)$ and $\{0\} \times c_{14}$ is $V(x, Y, S)$.

Lean: none.

Status: parts 1 and 2 are proved here. In part 3 the chart forms of $A$ and $B$ are computer output, derived again by an independent program; the reduction from them to the model is proved here.

*Proof.* In each case we take a chart of $V_N$ and change the coordinates by units. The new coordinates differ from the old ones by units, so they cut out the same divisors.

Part 1. By Lemma 12.24.2, part 2, in the chart $S = e S_1$ the strict transform of $H$ is $V(t^{-6} h_1)$ with $h_1 = S_1^2 + e^{k_0} Z^p + x t^{10} e$, where $t$ is a unit that depends only on $e S_1$. Put $x' = x t^{10}$ and $S = S_1$. The Jacobian matrix of $(x, e, S_1, Z) \mapsto (x', e, S_1, Z)$ is triangular with the diagonal $(t^{10}, 1, 1, 1)$, so this is étale. The chart of Lemma 12.22.7 contains every point of $\ell_3$ except $Q$, so it contains $\bar\Delta \setminus \{Q'\}$. The centers of steps 3b, 7, 8, 9, 12 and 13 lie over $C'$, which meets $\ell_3$ only at $Q$, so they do not meet this neighbourhood. The only divisors there are $X$ and $E_{10}$.

Part 2. Start from the chart of Lemma 12.22.8, part 1, near $T_3 = 1$, with $S = (T_3 - 1) T_3^{-(p-7)/2}$, and follow steps 10, 12 and 13 as in the proof of Proposition 12.24.7, part 1. In the chart $S_2 = Y S_3$ after step 13 we get
$$A + x B = T_3^{p-7} \big(S_3^2 + T_3 \, e^{k_0} Y^m + x \, T_3^{11-p} e Y^2\big),$$
since $\alpha - 2 = k_0$ and $\beta - 4 = m$. Here $T_3$ is a unit near $c_{14}$, with $T_3 = 1$ on $c_{14}$, and it depends only on $e Y^2 S_3$. The integer $m = 3p - 28$ is prime to $p$, because $p \nmid 28$. So, étale locally, $T_3$ has an $m$-th root $\tau$ with $\tau = 1$ on $c_{14}$. Put $Y' = \tau Y$ and $x' = x \, T_3^{11-p} \tau^{-2}$. Then $T_3 e^{k_0} Y^m = e^{k_0} Y'^m$ and $x T_3^{11-p} e Y^2 = x' e Y'^2$. The Jacobian matrix of $(x, e, Y, S_3) \mapsto (x', e, Y', S_3)$ is triangular up to the order of the rows, with the units $T_3^{11-p} \tau^{-2}$ and $\partial Y' / \partial Y = \tau + Y \partial_Y \tau$ on the diagonal, and $Y = 0$ along $c_{14}$. So the map is étale near $\mathbb{A}^1 \times c_{14}$. The chart of Lemma 12.22.8 contains every point of $C'$ except the point over $P_W$, so the neighbourhood contains $\mathbb{A}^1 \times (c_{14} \setminus \{P'\})$. The divisors there are $X$, $E_{10}$ and $E_{13}$. The divisors $E_9$ and $E_{12}$ meet only the other charts of steps 12 and 13.

Part 3. The computer gives, in a chart of $V_N$ with the coordinates $(a', b', c')$ centered at $P'$, with $E_{13} = \{a' = 0\}$, $E_7 = \{b' = 0\}$ and $S = c'$:
$$p = 11: \ A = a'^5 u^5 + b' c'^2, \quad B = a'^2 b'^4 u^4, \quad u = 1 + a'^2 c'; \qquad p = 13: \ A = c'^2 + a'^{11} b' u_1, \quad B = a'^2 b'^3 u_2,$$
with units $u_1$ and $u_2$. For $p = 11$ put $Y = a' u$ and $x' = x u^2$. Then $a'^5 u^5 = Y^5$ and $x a'^2 b'^4 u^4 = x' b'^4 Y^2$, and $\partial Y / \partial a' = 1 + 3 a'^2 c'$ is a unit near $P'$. For $p = 13$ put $e_7 = b' u_1$ and $x' = x u_2 u_1^{-3}$. Then $a'^{11} b' u_1 = Y^{11} e_7$ with $Y = a'$, and $x a'^2 b'^3 u_2 = x' Y^2 e_7^3$. In both cases the Jacobian is triangular with units on the diagonal. The coefficients are those of Proposition 12.24.7: $E_7$ has 3 for $p = 11$ and 2 for $p = 13$, and $E_{13}$ has 0. $\square$

The models agree where they meet. In $LQ$, the part with $Y \ne 0$ is $L\Sigma$ at points with $Z \ne 0$, and the part with $e \ne 0$ is $S^2 + x Y^2 + Y^m$ up to units. In $PW$ the part with $e_7 \ne 0$ has the same form. Both models use the same function $S$ up to a unit.

In each model, $\operatorname{Supp} G$ is $X$, together with $E_7$ in $PW$. The model is a toric variety with an extra polynomial, and its blowups along orbit closures are star subdivisions of the positive orthant (Lemma 12.16.70, part 4). A new ray $n$ gets the coefficient $\varphi(n) = \langle \gamma, n \rangle - \operatorname{val}_h(n)$, where $\gamma$ is the vector of coefficients and $\operatorname{val}_h(n)$ is the least value of $n$ on the monomials of $h$ (Lemma 12.16.68, part 4, and Lemma 12.16.70, part 4).

### The local models

**Proposition 12.24.9 (the model $L\Sigma$ for $a \ge 2$).** Let $p \ge 11$, put $k_0 = 2p - 14$, and let $a \ge 2$. In the model $L\Sigma$ of Lemma 12.24.8, blow up $\Sigma = V(x, e, S)$. This center is admissible, its ray is $(1, 1, 1, 0)$, and its coefficient is $a - 2 \ge 0$. After it, $D$ is regular at each point of $\operatorname{Supp} G$.

Lean: none.

Status: proved here.

*Proof.* The center lies in $X$, which has the coefficient $a \ge 1$, and in $V(h)$, since every monomial of $h$ vanishes on it. On the ray $n = (1, 1, 1, 0)$ the monomials $S^2$, $x e$ and $e^{k_0} Z^p$ have the values 2, 2 and $k_0 \ge 8$. So $\operatorname{val}_h(n) = 2$ and $\varphi(n) = a - 2$. There is no divisor on the side of $D$ after the blowup, so $D$ is the strict transform of $V(h)$, and we must show that it is regular at each point of $\operatorname{Supp} G$. Away from $\Sigma$ nothing changes. There $H$ is regular along $X$: on $X$ a singular point has $\partial_x h = e = 0$, and then $h = S^2$ forces $S = 0$, so the point lies on $\Sigma$. We look at the three charts that cover the preimage of $\Sigma$. Let $N$ be the new divisor.

The $x$-chart: $x = N$, $e = N e_1$, $S = N S_1$. Then $h = N^2 h_1$ with $h_1 = S_1^2 + e_1 + N^{k_0 - 2} e_1^{k_0} Z^p$. The strict transform of $X$ does not meet this chart, and $E_{10}$ has the coefficient 0. So $\operatorname{Supp} G$ meets this chart in $\{N = 0\}$ at most. There $\partial h_1 / \partial e_1 = 1 + k_0 N^{k_0 - 2} e_1^{k_0 - 1} Z^p = 1$, so $V(h_1)$ is regular.

The $e$-chart: $e = N$, $x = N x_1$, $S = N S_1$. Then $h_1 = S_1^2 + x_1 + N^{k_0 - 2} Z^p$, and $\partial h_1 / \partial x_1 = 1$. So $V(h_1)$ is regular everywhere in this chart.

The $S$-chart: $S = N$, $x = N x_1$, $e = N e_1$. Then $h_1 = 1 + x_1 e_1 + N^{k_0 - 2} e_1^{k_0} Z^p$. Here $\operatorname{Supp} G$ is contained in $\{x_1 = 0\} \cup \{N = 0\}$. At a point of $V(h_1)$ with $x_1 = 0$ we have $1 + N^{k_0 - 2} e_1^{k_0} Z^p = 0$, so $e_1 \ne 0$. The strict transform meets $\{N = 0\}$ where $x_1 e_1 = -1$, so again $e_1 \ne 0$ there. At these points $\partial h_1 / \partial x_1 = e_1 \ne 0$, so $V(h_1)$ is regular. $\square$

For $a = 1$ the blowup of $\Sigma$ has the coefficient $-1$, so its divisor is on the side of $D$, with the coefficient 1. Then more blowups are needed. The next proposition records what a computer finds. We write a center as the list of the rays of its cone, with the coordinate names for the rays of the orthant and $N_j$ for the $j$-th new ray, and we write the new ray in the coordinate order of the model: $(x, e, S, Z)$ for $L\Sigma$, $(x, e, Y, S)$ for $LQ$, and $(x, e_7, Y, S)$ for $PW$.

**Proposition 12.24.10 (certified local sequences).** For $p \in \{11, 13\}$ and the following values of $a$, there is a sequence of blowups along orbit closures in the model, each admissible in the sense of Remark (3) after Lemma 12.16.68, after which $D$ is regular at each point of $\operatorname{Supp} G$ in the model.

1. $L\Sigma$: every $a \ge 2$ (Proposition 12.24.9), and $a = 1$.
2. $LQ$: $1 \le a \le 10$ for $p = 11$, and $1 \le a \le 6$ for $p = 13$.
3. $PW$: $a \in \{1, 2, 3, 6\}$ for $p = 11$, and $a \in \{1, 2\}$ for $p = 13$.

The sequences are as follows.

For $LQ$ and $2 \le a \le 6$ the same sequences work for $p = 11$ and $p = 13$:

| $a$ | centers, with new ray and coefficient |
|---|---|
| 2 | $(S, e, x)$, $(1, 1, 0, 1)$, 0; $(S, Y, x)$, $(1, 0, 1, 1)$, 0; $(S, x, N_2)$, $(2, 0, 1, 2)$, 0 |
| 3 | $(S, Y, x)$, $(1, 0, 1, 1)$, 1; $(S, N_1)$, $(1, 0, 1, 2)$, 0; $(S, e, x)$, $(1, 1, 0, 1)$, 1 |
| 4 | $(S, Y, x)$, 2; $(S, N_1)$, 1; $(S, e, x)$, 2; $(Y, N_2)$, $(1, 0, 2, 2)$, 0; $(N_2, N_4)$, $(2, 0, 3, 4)$, 0 |
| 5 | $(S, Y, x)$, 3; $(S, N_1)$, 2; $(S, e, x)$, 3; $(S, Y, N_2)$, $(1, 0, 2, 3)$, 0; $(Y, N_2, N_4)$, $(2, 0, 4, 5)$, 0 |
| 6 | $(S, Y, x)$, 4; $(S, N_1)$, 3; $(S, e, x)$, 4; $(S, Y, N_2)$, $(1, 0, 2, 3)$, 1; $(Y, N_4)$, $(1, 0, 3, 3)$, 0; $(N_4, N_5)$, $(2, 0, 5, 6)$, 0 |

For $p = 11$ and $a = 7, 8, 9, 10$ the sequences have 7, 8, 10 and 12 centers, all with coefficients at least 0. So for $a \ge 2$ all these sequences satisfy the order condition.

For $a = 1$ the sequences are ladders. In $L\Sigma$ for $p = 11$ (18 centers): $(S, e, x)$ with the ray $(1, 1, 1, 0)$ and the coefficient $-1$; $(x, N_1)$, $(2, 1, 1, 0)$, 0; $(S, x, N_2)$, $(3, 1, 2, 0)$, $-1$; $(x, N_3)$, $(4, 1, 2, 0)$, 0; and so on up to $(x, N_7)$, $(8, 1, 4, 0)$, 0. Then 10 centers over the point $Z = 0$ of $\Sigma$: $(Z, S, x)$, $(1, 0, 1, 1)$, 0; $(x, N_9)$, $(2, 0, 1, 1)$, 0; $(S, x, N_{10})$, $(3, 0, 2, 1)$, 0; and so on up to $(x, N_{17})$, $(10, 0, 5, 1)$, 0. For $p = 13$ (24 centers) the first ladder goes up to $(12, 1, 6, 0)$ and the second up to $(12, 0, 6, 1)$. In $LQ$ for $p = 11$ (12 centers): $(S, Y, x)$, $(1, 0, 1, 1)$, $-1$; $(x, N_1)$, $(2, 0, 1, 1)$, 0; $(S, x, N_2)$, $(3, 0, 1, 2)$, $-1$; $(x, N_3)$, $(4, 0, 1, 2)$, 0; then $(S, e, x)$, $(1, 1, 0, 1)$, $-1$; $(x, N_5)$, $(2, 1, 0, 1)$, 0; and so on up to $(x, N_{11})$, $(8, 1, 0, 4)$, 0. For $p = 13$ (22 centers) the $Y$ ladder goes up to $(10, 0, 1, 5)$ and the $e$ ladder up to $(12, 1, 0, 6)$.

For $PW$ every sequence starts with product centers $\mathbb{A}^1 \times (\text{point})$, since $\mathbb{A}^1 \times P'$ lies in $E_7$. For $p = 11$ they are $(e_7, Y, S)$, $(0, 1, 1, 1)$, 0; $(e_7, N_1, S)$, $(0, 2, 1, 2)$, 1; $(N_1, N_2)$, $(0, 3, 2, 3)$, 0. For $p = 13$ they are $(e_7, Y, S)$, $(e_7, N_1, S)$, ..., $(e_7, N_{10}, S)$, with the rays $(0, j, 1, j)$ for $1 \le j \le 11$, all with the coefficient 0. Then:

| $p$ | $a$ | centers in all | the centers after the product centers |
|---|---|---|---|
| 11 | 1 | 9 | $(S, N_1, x)$, $(1, 1, 1, 2)$, $-1$; $(x, N_4)$, $(2, 1, 1, 2)$, 0; $(S, Y, x)$, $(1, 0, 1, 1)$, $-1$; $(x, N_6)$, $(2, 0, 1, 1)$, 0; $(S, x, N_7)$, $(3, 0, 1, 2)$, $-1$; $(x, N_8)$, $(4, 0, 1, 2)$, 0 |
| 11 | 2 | 6 | $(S, N_1, x)$, $(1, 1, 1, 2)$, 0; $(S, Y, x)$, $(1, 0, 1, 1)$, 0; $(S, x, N_5)$, $(2, 0, 1, 2)$, 0 |
| 11 | 3 | 13 | $(S, Y, x)$, $(1, 0, 1, 1)$, 1; $(S, N_4)$, $(1, 0, 1, 2)$, 0; $(S, N_1, x, N_5)$, $(2, 1, 2, 4)$, 0; $(S, N_1, x)$, $(1, 1, 1, 2)$, 1; $(S, N_1, N_7)$, $(1, 2, 2, 4)$, $-1$; $(N_7, N_8)$, $(2, 3, 3, 6)$, 0; $(S, x, N_5, N_6)$, $(4, 1, 3, 7)$, 1; $(N_6, N_{10})$, $(6, 2, 5, 11)$, 0; $(S, x, N_6, N_{11})$, $(9, 3, 7, 16)$, 1; $(S, N_6, N_{12})$, $(11, 4, 9, 21)$, 0 |
| 11 | 6 | 12 | $(S, Y, x)$, 4; $(S, N_4)$, 3; $(S, N_1, N_5)$, $(1, 1, 2, 4)$, 0; $(S, Y, N_5)$, $(1, 0, 2, 3)$, 1; $(Y, N_7)$, $(1, 0, 3, 3)$, 0; $(S, N_1, x)$, $(1, 1, 1, 2)$, 4; $(S, N_1, N_9)$, $(1, 2, 2, 4)$, 2; $(S, N_1, N_{10})$, $(1, 3, 3, 6)$, 0; $(N_7, N_8)$, $(2, 0, 5, 6)$, 0 |
| 13 | 1 | 71 | 60 centers: 30 curves $(S, N_j, x)$ or $(S, x, N_j)$ with the coefficient $-1$ and 30 surfaces $(x, N_j)$ with the coefficient 0, whose rays have the forms $(2i - 1, j, 1, i + j)$ and $(2i, j, 1, i + j)$ with $0 \le j \le 9$ |
| 13 | 2 | 36 | 25 centers $(S, N_j, x)$ or $(S, x, N_j)$, all with the coefficient 0, whose rays have the form $(l, j, 1, j + l)$ with $1 \le l \le 4$ and $0 \le j \le 9$ |

Lean: none.

Status: computer-checked. The case $a \ge 2$ of part 1 is also proved by hand (Proposition 12.24.9). Two programs that share no code replay every sequence from the start, check before each blowup that the center is admissible, and then test every orbit of the final fan that lies in $\operatorname{Supp} G$. The runs are the 43 listed in the appendix, and all of them pass both programs.

*Proof.* For each model and each $(p, a)$, a program replays the sequence as a list of star subdivisions of the positive orthant. Before each subdivision it checks that the cone $\tau$ is a cone of the current fan with at least two rays, that one of its rays has a positive coefficient, so that $V(\tau)$ lies in $\operatorname{Supp} G$, and that one of its rays has a negative coefficient or $V(\tau) \subseteq V(h)$, so that $V(\tau)$ lies in $\operatorname{Supp} D$ (Lemma 12.16.70, parts 1 and 2). Each cone is regular, so each center is regular. At the end it tests every orbit $O_\tau$ for which $\tau$ has a ray with a positive coefficient. The orbit is *bad* if it lies on two rays with negative coefficients, or on a ray with the coefficient at most $-2$, or on a ray with the coefficient $-1$ while $V(h)$ meets the orbit, or on no ray with a negative coefficient while the strict transform of $V(h)$ may fail to be regular on the orbit. Regularity on the orbit is decided exactly: either the restriction of the chart polynomial to the orbit is a single monomial, so $V(h)$ misses the orbit; or the polynomial and its logarithmic derivatives have no common zero on the torus of the orbit, which is a finite Gröbner basis computation over $\mathbb{F}_p$ or an exact rank test (Lemma 12.16.70, part 3). No bad orbit means, by Remark (2) after Lemma 12.16.68, that $D$ is regular at each point of $\operatorname{Supp} G$ in the model. Both programs report no bad orbit for all listed runs. $\square$

*Remarks.* (1) The programs can fail. In each model the initial fan has bad orbits: two for $L\Sigma$, three for $LQ$ and three for $PW$. If the last center is dropped, the test fails: $LQ$ for $(p, a) = (11, 1)$ gives two bad orbits, $L\Sigma$ for $(11, 1)$ gives one, and $PW$ for $(13, 2)$ gives three. (2) The ladders for $a = 1$ use the alternating method of Proposition 12.16.80. A curve center gets the coefficient $-1$, so its divisor is on the side of $D$ with the coefficient 1. A surface center with the coefficient 0 then separates this divisor from $X$ before the next curve is blown up. (3) For $PW$ at $p = 11$ and $a = 6$, the last center $(N_7, N_8)$ is not needed for the local test. It is added so that the sequence agrees with $LQ$ on the overlap; the sequence without it passes too.

*Remark (the lengths of the ladders).* In $L\Sigma$ with $a = 1$ the coefficient of a ray $n = (x_n, e_n, s, z_n)$ is $x_n - \min(2s, x_n + e_n, k_0 e_n + p z_n)$. On the ray $(2i - 1, 1, i, 0)$ the minimum is $2i$ while $2i \le k_0$, so the coefficient is $-1$. On $(2i, 1, i, 0)$ it is $2i$, so the coefficient is 0. At $2i = k_0$ the monomials $S^2$ and $e^{k_0} Z^p$ have the same value, and the last orbit carries $S^2 + Z^p$ up to units, which is singular along $Z = 0$. This is where the second chain starts. On its rays $(2i - 1, 0, i, 1)$ and $(2i, 0, i, 1)$ the coefficient is 0, and it stops when $2i$ reaches $p - 1$. So the first ladder has $k_0 = 2p - 14$ centers and the second has $p - 1$. In $LQ$ the $e$ ladder is the same computation with $Y^m$ in place of $Z^p$, so it has $k_0$ centers, and the $Y$ ladder on the rays $(j, 0, 1, \lceil j/2 \rceil)$ stops when the value of $S^2$ reaches $m$, after $m - 1 = 3p - 29$ centers. The runs at $p = 11$ and $13$ have exactly these lengths. That the same ladders pass the final test for every $p \ge 11$ is a conjecture: we have checked it only for $p = 11$ and $13$.

*Remark (overlaps).* The local sequences request the same centers where the models meet, in the same order. The centers of $LQ$ whose rays have the $e$-entry 0 live over the open part of $\{0\} \times c_{14}$, and so do the centers of $PW$ whose rays have the $e_7$-entry 0. For $(p, a) = (11, 1)$, $(11, 2)$, $(11, 3)$, $(11, 6)$, $(13, 1)$ and $(13, 2)$ the two ordered lists of these rays, in the coordinates $(x, Y, S)$, are equal. For example they are $(1, 1, 1)$, $(2, 1, 2)$ for $a = 2$, and $(j, 1, \lceil j/2 \rceil)$ for $1 \le j \le 10$ for $(13, 1)$. Likewise the centers of $LQ$ with the $Y$-entry 0 are those of $L\Sigma$ with the $Z$-entry 0, in the same order. Two programs check this as ordered lists, not only as sets. This is evidence that the local sequences fit together. It is not a proof that they glue.

*Remark (the curve $\tilde\Gamma$).* For $a = 1$ the second chain of $L\Sigma$ starts with the center $V(x, S, Z)$. In the chart of Lemma 12.22.7, $S = 0$ and $Z = 0$ mean $t = 1$ and $z_1 = 0$, so $y = e^2$, $w = e^3$ and $z = 0$. So $V(x, S, Z)$ is the strict transform $\tilde\Gamma$ of the cusp $\Gamma = V(x, z, w^2 - y^3) \subseteq X \cap H$, which meets the fibre over the origin in one point, the point $Z = 0$ of $\Sigma$. Along $\Gamma$ away from the origin, $w$ is a unit and $F = z^p + u^2 + x w^5$ with $u = w^2 - y^3$, which is the part $e \ne 0$ of $L\Sigma$. So the chain at $Z = 0$ should be a chain of global centers along $\tilde\Gamma$. We have not proved that these centers are regular and closed, or that nothing else happens along $\tilde\Gamma$ far from the origin. A search restricted to centers over $\Sigma$ found no sequence for $L\Sigma$ with $(p, a) = (11, 1)$, which suggests that the chain along $\tilde\Gamma$ is needed.

*Remark (the gluing is open).* The local sequences of Propositions 12.24.9 and 12.24.10 do not yet give a global sequence for $b = 7$. Each local center is one of three kinds: a product center $\mathbb{A}^1 \times (\text{point})$ at $P'$; a center over a single point ($Q'$, $P'$ or the point $Z = 0$ of $\Sigma$); or the closure of an orbit over the open part of $\Sigma$, of $\{0\} \times c_{14}$ or of $\tilde\Gamma$. For a proof one needs:

1. a global definition of each center as a regular closed subscheme of the current $U_i$, for example each ladder curve as a connected component of $X \cap E_j \cap H_i$, with a proof that it is regular and closed after each step;
2. the centers along all of $\tilde\Gamma$, with a proof that $\tilde\Gamma$ stays regular and that nothing else is singular along it far from the fibre over the origin;
3. the order of the point centers at $Q'$, at $P'$ and at the point $Z = 0$ of $\Sigma$ inside the shared global sequence, with a proof that centers at different points are disjoint when they are blown up;
4. a check, of the kind in Lemma 12.16.72, that no global center meets strata outside the neighbourhoods of the models;
5. the remark that the divisors on the side of $D$ at the end are regular, because in a model they are orbit closures in a regular fan, so that only the condition on their supports must be checked globally.

Even with the gluing, $PW$ has gaps (see below). So we do not claim K1 for $b = 7$ at $p = 11$ or $13$, for any $a$.

### The cases $b \le 6$

For $b \le 6$ the chain of Theorem 12.24.3 also gives the first forced data. We record them for later use.

**Proposition 12.24.11 (the forced data for $b \le 6$).** Let $k$ be algebraically closed of characteristic $p \ge 11$, let $a \ge 1$, and consider sequences as in Lemma 12.16.68 with $D := H$ and $G := aX + bY$ and with a regular end. Their centers need not be products.

1. Let $b = 6$. The centers $L$, $\mathbb{A}^1 \times \ell_1$ and $\mathbb{A}^1 \times \ell_2$ are forced, with the coefficients 2, 0 and 0. Near $\ell_3 \setminus \{Q\}$, after them, the problem is described by $h = S^2 + x e^3 + e^{2p-12} Z^p$ in the coordinates $(x, e, S, Z)$, with $X$ of the coefficient $a$ and $E_3 = \{e = 0\}$ of the coefficient 0, and the points of $\operatorname{Supp} G$ at which $D$ is not regular form the curve $\{0\} \times \ell_3$.
2. Let $b = 5$. The centers $L$, $\mathbb{A}^1 \times \ell_1$ and $\mathbb{A}^1 \times \ell_2$ are forced, with the coefficients $1$, $-1$ and $-2$. So $E_3$ is on the side of $D$ with the coefficient 2, and it meets $X$ and $E_1$, which lie in $\operatorname{Supp} G$.
3. Let $b = 4$. The center $L$ is forced, with the coefficient 0. The surface $\mathbb{A}^1 \times \ell_1$ is never admissible. The curve $\{0\} \times \ell_1$ is admissible for every $a$, and its coefficient is $a - 2$.
4. Let $b \le 3$. The center $L$ is forced, and $E_1$ is on the side of $D$ with the coefficient $4 - b$.

Lean: none.

Status: proved here.

*Proof.* A center that contains the generic point of a surface is that surface, because centers have codimension at least 2 and are irreducible and closed. So the forcing argument (*) of the proof of Theorem 12.24.3 works for $L$ and for the surfaces $\mathbb{A}^1 \times \ell_i$ without the product assumption, and Proposition 12.24.6 with Lemma 12.24.2 gives the coefficients. For $L$ we use Proposition 12.16.75, part 1, with Proposition 12.24.6.

Part 1. By Lemma 12.22.7, part 1, $A_3 + x B_3 = t^{-6} (e^{2p-12} Z^p + S^2 + x t^{10} e^3)$. Put $x' = x t^{10}$, as in the proof of Lemma 12.24.8. On this chart $E_3$ is the only exceptional divisor, with the coefficient $2 \cdot 6 - 12 = 0$, so $\operatorname{Supp} G$ is $X$. The partial derivatives of $h$ are $e^3$ in $x$, $2S$ in $S$, $3 x e^2 + (2p - 12) e^{2p-13} Z^p$ in $e$, and 0 in $Z$. They all vanish on $V(e, S) = \mathbb{A}^1 \times \ell_3$, and $h$ does too, so $H$ is not regular along it, and the part in $X$ is $\{0\} \times \ell_3$. Off $V(e, S)$ a point of $X \cap V(h)$ has $e \ne 0$, since $e = 0$ and $h = 0$ give $S = 0$, and then $\partial_x h = e^3 \ne 0$.

Part 2. The surface $\mathbb{A}^1 \times \ell_1$ lies on $E_1$, which has the coefficient 1, and $H_1$ is not regular there, so it is forced. Its divisor $E_2$ gets $5 - 6 = -1$. The surface $\mathbb{A}^1 \times \ell_2$ lies on $E_1$, so it is forced too, and $E_3$ gets $10 - 12 = -2$. The divisor $E_3$ contains $\ell_3$ and meets $E_1$, and $\mathbb{A}^1 \times E_3$ meets $X = \{0\} \times V_3$.

Part 3. The surface $\mathbb{A}^1 \times \ell_1$ lies on $E_1$ only, which has the coefficient 0, so by Lemma 12.24.1, part 3, and the remark at the start of this proof, it is never admissible. In the chart $w = y w_1$, $z = y z_1$, the curve $\{0\} \times \ell_1$ is $V(x, y, w_1)$. It lies in $X$, on the side of $G$, and in $H_1 = V(f_1)$ with $f_1$ as in Proposition 12.24.6, (C). Each term of $f_1$ lies in $(y, w_1)^2$, so $f_1$ has the order 2 along this curve. So $v(x) = 1$, $v(y) = 1$ and $v(H) = 4 + 2 = 6$, and the coefficient is $a + 4 - 6 = a - 2$.

Part 4 is Lemma 12.24.1, part 4, with $\varphi = b - 4 < 0$. $\square$

For $b = 5$ and $p = 7$, Proposition 12.16.80 and Lemma 12.16.81 continue from this point. For $p \ge 11$ we do not continue here.

### What remains open

We list exactly what this section leaves open in case (R) for $b \le 7$ and $p \ge 11$.

- The gluing for $b = 7$ at $p = 11$ and $13$: the five items of the remark on the gluing, including the centers along $\tilde\Gamma$.
- $PW$ at $(p, a) = (11, 4)$, $(11, 5)$, $(13, 3)$, $(13, 4)$, $(13, 5)$ and $(13, 6)$. A beam search found no sequence. For $(11, 4)$ it ended with no solution, and for the others it stopped at its time limit. This says nothing about whether a sequence exists.
- $PW$ for every $a \ge 7$, which was not computed. $LQ$ was computed only for $a \le 10$ at $p = 11$ and $a \le 6$ at $p = 13$. The model $L\Sigma$ is done for every $a \ge 2$ by Proposition 12.24.9.
- Every $p \ge 17$. At $p = 17$ the singular locus after the same prefix has further surfaces inside $E_7$ that meet $X$, which the three models do not cover. The full product runs of Section 12.22 treat them with further steps, and some of those may have ratio larger than 7.
- The lengths of the ladders for general $p$ (the remark on the lengths of the ladders).
- For $b \le 6$ and $p \ge 11$: everything after the forced data of Proposition 12.24.11.
- Product sequences with a split end as in Lemma 12.16.69 (Remark (1) after Corollary 12.24.5).

*Remark (a route for $p = 7$ that is not by product centers).* For $p = 7$ a research note of this project proposes a different route. It applies Kollár's principalization of monomial ideals, in the form of star subdivisions of fans, twice. The first stage principalizes the monomial ideal $(x^a y^b, z^7, w^4, y^6, x w^5)$ on $\mathbb{A}^4$. The second stage works on the open set where $w^2 / y^3$ is a unit, in a second toric structure with coordinates $u$, $\beta$ and $t$, and principalizes $(x^a u^{2b}, u^{12} \beta^2, u^{14} t^7, x u^{15})$ there. The note claims that this gives the strong form of K1 for all $a, b \ge 1$ at $p = 7$. Section 12.25 proves this, for every prime $p \ge 7$ (Theorem 12.25.18 and Corollary 12.25.19), after two referees checked it. Its centers are orbit closures in the coordinates $(x, y, w, z)$ and involve $x$, so they are not products. This is consistent with Theorem 12.24.3, whose proof for $b \le 6$ does not use $\Delta$. The same route works for $p \ge 11$, so K1 holds in the strong form for $b \le 7$ and every $p \ge 7$, by centers that are not products (Corollary 12.25.20).

### Exercises

1. In the chart $w = y w_1$, $z = y z_1$, show that $F = y^4 f_1$ with $f_1 = (w_1^2 - y)^2 + x y w_1^5 + y^{p-4} z_1^p$, and deduce that $v(H) = 6$ and $v(y) = 1$ along $\mathbb{A}^1 \times \ell_1$. Hint: the order of $f_1$ along $V(y, w_1)$ is 2, from $y^2$, and $v(H) = 4 \, v(y) + \operatorname{ord} f_1$.
2. Show that a product center $\mathbb{A}^1 \times C$ in $H \cap Y$ has $C = \{0\}$. Hint: on $Y$, $F = z^p + w^4 + x w^5$, and this vanishes for all $x$ only if $w^5 = 0$ and $z^p + w^4 = 0$.
3. Let $h = S_1^2 + e^{k} Z^p + x e$ with $k \ge 1$. Show that $V(h)$ is singular along $V(x, e, S_1)$ if and only if $k \ge 2$, and explain what this means for $p = 7$. Hint: $\partial_e h = k e^{k-1} Z^p + x$; for $p = 7$, $k = 2p - 14 = 0$.
4. Check the column $\varphi$ of the table in Proposition 12.24.7 from the values $v(y)$ and $v(H)$, and show that step 11 would get $-1$ and step 14 would get $-2$. Hint: $\varphi = 7 v(y) - v(H)$; step 11 has $(2, 15)$ and step 14 has $(4, 30)$.
5. In the proof of Lemma 12.24.4 for $a = b = 1$, show that $V(x, y, z^p + w^4)$ is irreducible and that $\mathbb{A}^1 \times V(y, z^p + w^4)$ is not contained in $H$. Hint: $w^4$ is not a $p$-th power in $k(w)$ because its derivative is $4 w^3 \ne 0$; on the surface, $F = x w^5$.
6. In the $S$-chart of Proposition 12.24.9, show that $V(h_1)$ meets the new divisor $\{N = 0\}$, and that it is regular there. Hint: on $N = 0$, $h_1 = 1 + x_1 e_1$, which vanishes on a curve where $e_1 \ne 0$; use $\partial h_1 / \partial x_1 = e_1$.
7. In $L\Sigma$ with $a = 1$, compute the coefficients of the rays $(1, 1, 1, 0)$, $(2, 1, 1, 0)$ and $(3, 1, 2, 0)$, and check that each new ray is the sum of the rays of its center. Hint: the coefficient is $x_n - \min(2s, x_n + e_n, k_0 e_n + p z_n)$; the center $(S, x, N_2)$ gives $(0, 0, 1, 0) + (1, 0, 0, 0) + (2, 1, 1, 0)$.
8. Derive the model $PW$ for $p = 11$ from $A = a'^5 u^5 + b' c'^2$, $B = a'^2 b'^4 u^4$ and $u = 1 + a'^2 c'$, and show that $\mathbb{A}^1 \times P'$ and $\{0\} \times c_{14}$ lie in the singular locus of $V(h)$. Hint: put $Y = a' u$ and $x' = x u^2$; then compute the four partial derivatives of $e_7 S^2 + Y^5 + x e_7^4 Y^2$.
9. Show that $m = 3p - 28$ is odd and prime to $p$ for every prime $p \ge 11$, so that the root in the proof of Lemma 12.24.8, part 2, exists étale locally. Hint: $3p$ is odd, and $m \equiv -28 \pmod p$ with $28 = 2^2 \cdot 7$.
10. For $b = 4$, show that the curve $\{0\} \times \ell_1$ lies in $\operatorname{Supp} D_1 \cap \operatorname{Supp} G_1$, and compute its coefficient. Hint: it lies in $X$ and in $H_1$; use $v(x) = v(y) = 1$ and $v(H) = 6$.

### What this section does not prove

- It does not prove K1 for any $b \le 7$ at any $p \ge 11$. For $b = 7$ at $p = 11$ and $13$ it gives only local results near the bad locus, and the gluing is open.
- It does not exclude product sequences with a split end (Lemma 12.16.69), or sequences in which some center is not a product.
- The statements of Proposition 12.24.10 are about the models. Their transfer to $U_N$ is part of the gluing.
- It gives no result for $p \ge 17$ beyond Theorem 12.24.3, Corollary 12.24.5, Proposition 12.24.6, Proposition 12.24.9 and Proposition 12.24.11.
- It does not prove the route of the remark on $p = 7$. Section 12.25 proves it, for every $p \ge 7$.
- Nothing in this section is in Lean.

### Status

- Lemmas 12.24.1, 12.24.2 and 12.24.4, Theorem 12.24.3, Propositions 12.24.6, 12.24.9 and 12.24.11, part 1 of Proposition 12.24.7, and parts 1 and 2 of Lemma 12.24.8 are proved here by hand.
- Corollary 12.24.5 is proved here. Its direction $b \ge 8$ uses the finishing sequences of Proposition 12.16.51 and Theorem 12.22.35, so it is computer-assisted.
- Part 2 of Proposition 12.24.7, the chart forms in part 3 of Lemma 12.24.8, and Proposition 12.24.10 are computer-checked, each by two programs that share no code.
- The results come from a research note of this project on case (R) with small $b$ and $p \ge 11$, and from its referee report. While we checked it, we corrected these points. (1) The note said that $H$ is singular along $\Sigma$ because $2p - 15 \ge 7$. The inequality that the proof needs is $2p - 15 \ge 1$ (Lemma 12.24.2, part 2). (2) The note said that in the $S$-chart of the blowup of $\Sigma$ the strict transform misses $\{S = 0\}$. It meets $\{S = 0\}$ where $x_1 e_1 = -1$, and it is regular there because its derivative in $x_1$ is $e_1 \ne 0$ (Proposition 12.24.9). (3) For the orientation $D := aX + bY$ the note cited an order-class lemma, which also leaves out $a = b = 1$. Lemma 12.24.4 gives the argument in the two-sided class for product sequences, including $a = b = 1$. (4) The note said that the bound 8 is exact for product sequences. We say this only for sequences that end with one orientation; split ends are not excluded (Remark (1) after Corollary 12.24.5). (5) The note compared the rays on the overlaps as sets. The referee compared them as ordered lists, which is what the gluing needs, and the check passes. (6) The note reduced the model $L\Sigma$ with a root of a unit. With the coordinates of Lemma 12.22.7 no root is needed (Lemma 12.24.8, part 1), and the same holds for the model of Proposition 12.24.11, part 1.

### Notes and references

The hand parts of this section use only the charts of blowups, the graph lemma 12.16.49 and the bookkeeping of Lemma 12.16.68. The toric language follows [Ful93]. The impossibility results for product centers, the local models and the local sequences are results of this project, not in a journal, and they were checked by the referee of the research note.

- [Ful93] W. Fulton, Introduction to toric varieties, Annals of Mathematics Studies 131, Princeton University Press (1993). Used: fans, star subdivisions, orbits and the charts of regular cones, in Lemma 12.24.8 and Propositions 12.24.9 and 12.24.10.
- [Kol07] J. Kollár, Lectures on Resolution of Singularities, Ann. of Math. Stud. 166 (2007), arXiv:math/0508332. Used: the principalization of ideals, in the remark on $p = 7$ only. Section 12.25 uses it in the proofs.
- [Mat] H. Matsumura, Commutative ring theory. Used: Theorem 23.7 (regularity under flat local homomorphisms), for the étale models of Lemma 12.24.8.
- [Stacks] The Stacks project. Used: Tag 0805 (blowups commute with flat base change), in the conventions.

### Appendix: reproducibility

All computations are exact: integer arithmetic, computations over $\mathbb{F}_p$, and Gröbner bases, with no floating point. The Singular runs were on a server, one process at a time. No Lean was run. The programs and logs belong to the research note and its referee report, and they are not in the repository.

**Part 1: the prefix and the bad locus (Proposition 12.24.7, part 2).**

- The author: `c18b.py` replays the ten centers (the rule list `pre7`) with the full-cover engine `ref2_engine.py` of Section 12.22, and then computes in every chart over the origin the minimal primes of the singular locus of $H_N$ with Singular (`minAssGTZ` over $\mathbb{F}_p$), and the divisors that contain or meet each one. Logs `pre7_p11.out`, `pre7_p13.out` and `pre7_p17.out`.
- The referee: `prefix.py` builds the fan of the prefix and the charts of the curve blowups of steps 10, 12 and 13 by hand, and `mksing.py` writes the Singular scripts for every chart. The two computations agree. In the blown-up charts the polynomial still carries a unit factor $u_{E_2}^k$, which gives extra components on $u_{E_2} = 0$ in the Singular output; they lie in charts that are covered elsewhere and can be ignored.

**Part 2: the local sequences (Proposition 12.24.10).**

- The author: `tor2s.py`, an exact 4-dimensional toric engine with the two-sided test, `runL.py` (the three models), `beam.py` (the search), and `verify.py` (an independent replay with admissibility checks; log `verify1.log`). The sequences are in the files `b_<model>_<p>_<a>.out`.
- The referee: `tor.py`, a separate toric engine with admissibility checks, an exact orbit test, and a Singular test on the torus (`std`, saturated by $1 - t \prod T_j$).
- The 43 runs: $LQ$ for $p = 11$, $1 \le a \le 10$, and $p = 13$, $1 \le a \le 6$; $L\Sigma$ for $p = 11$, $a \in \{1, 2, 3, 5, 8\}$, for $p = 13$, $1 \le a \le 6$ and $a = 8$, and for $p = 17$ and $19$, $a \in \{2, 3, 5, 8\}$; $PW$ for $p = 11$, $a \in \{1, 2, 3, 6\}$ and the version of $a = 6$ with the last center, and for $p = 13$, $a \in \{1, 2\}$. The run $PW$ at $(13, 1)$ has 71 centers and 243 final cones, and the run at $(13, 2)$ has 36 centers and 119 final cones. The controls of Remark (1) after Proposition 12.24.10 were run with `tor.py`.
- The overlaps: `compat.py` of the author compares sets of rays, and `compat2.py` of the referee compares ordered lists.
