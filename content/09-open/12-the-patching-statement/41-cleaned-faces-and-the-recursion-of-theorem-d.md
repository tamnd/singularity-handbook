---
title: Cleaned faces of rank 1 and the recursion of Theorem D
nodes: [SG000000BV, SG000000CC, SG000000CD, SG000000CE, SG0000001J]
sources: [CJS20, Cut09, Kol07, KK05, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Cleaned faces of rank 1 and the recursion of Theorem D

Theorem 12.37.9 (Theorem D) proves the strong form of K1 on $\mathbb{A}^4$ when the faces of $h$ in a second toric structure have no singular zeros. When this condition fails at some face, the bad points lie over finitely many torus points. Near such a point the problem is again a hypersurface with a boundary and a divisor $G$, one level down. So one hopes to apply Theorem D again at that point, and then again, and to show that this descent stops. We call this descent the *recursion of Theorem D*. It is not a procedure of the handbook: Theorem D is proved only on $\mathbb{A}^4$ with the orthant, and already its first case inside a chart is open (Problem 12.37.17, part 1).

This section collects the facts about the recursion that we can prove, and it marks clearly what stays open. There are three groups of results.

1. Faces of rank 1 after cleaning. Lemma 12.41.1 shows that the order of a face $r^p + C^p G(X)$ of rank 1 at a singular zero is at most $p - 1$ when no exponent of $G$ is divisible by $p$. Lemma 12.41.2 shows that the cleaning of Theorem 12.30.33 gives exactly this property. So the order $p$ occurs only at faces that are not cleaned (Corollary 12.41.3), and item 6 of Problem 12.37.17 does not occur for a cleaned polynomial.
2. Theorem D for these faces. Proposition 12.41.4 extends Proposition 12.37.14 from two-term faces to every cleaned face of rank 1. Theorem 12.41.5 is a variant of Proposition 12.37.10. It asks for the face condition only at weights where both translated coordinates have positive weight, and it replaces the other weights by a condition at level 0.
3. The recursion. Lemma 12.41.7 bounds the coefficients of $G$ along a step whose new divisors meet the components of $G$ with total weight at most 1. Example 12.41.8 shows that a cleaned face of order 2 can sit in a germ with a degenerate compact face. So an invariant of the face alone cannot make the recursion terminate. Example 12.41.9 is a caution about computer runs.

Termination of the recursion is not proved, and neither is K1 at deeper levels. Problem 12.41.11 lists what is open, and the list before the Status says what this section does not prove.

All proofs are by hand. We cite [Kol07, Theorem 68] and [CJS20, Theorem 0.3] through Theorems 12.25.7 and 12.16.14, as in Section 12.37. No item depends on a computer. Remark 12.41.10 records the computer checks, and they are evidence only.

### Conventions

We keep the notation of Sections 12.30 and 12.37. The field $k$ is algebraically closed of characteristic $p \ge 3$, except in Lemma 12.41.7 and Theorem 12.41.5, where any characteristic is allowed. As in Section 12.37, the letter $G$ names the divisor of $x^\gamma$ and also a polynomial $G(X)$ in one variable, and the context says which is meant. We write $G^{[j]}$ for the $j$-th Hasse derivative, so that $G(x_0 + a) = \sum_j G^{[j]}(x_0) a^j$. For $G \in k[X]$ we write, as in Lemma 12.37.12,
$$G = \sum_{i = 0}^{p - 1} X^i G_i(X^p).$$
So $G_0 = 0$ means that no exponent of $G$ is divisible by $p$. In particular $G(0) = 0$. For $x_0 \in k$ we put $\operatorname{ord}_{x_0}(G - G(x_0))$ for the least $j \ge 1$ with $G^{[j]}(x_0) \ne 0$.

A polynomial $h = r^p + c_\alpha \chi^\alpha r + a_0$ as in Theorem 12.30.33, with $c_\alpha \ne 0$, is *cleaned* if $\operatorname{supp} a_0 \cap p M_P \subseteq \{m^*\}$. By Theorem 12.30.33, part 1, the substitution $r = \beta + c$ makes every such polynomial cleaned, and the result is the polynomial $h_N$ of that theorem.

### The order of a cleaned face of rank 1

**Lemma 12.41.1 (the order bound).** Let $G \in k[X]$ be a polynomial that is not constant, and let $x_0 \in k^*$ with $G'(x_0) = 0$ and $G(x_0) \ne 0$. Put $e = \operatorname{ord}_{x_0}(G - G(x_0))$.

1. $e \ge 2$, and $e \ge p$ if and only if $G_i(x_0^p) = 0$ for each $i$ with $1 \le i \le p - 1$.
2. If $G_0 = 0$, then $2 \le e \le p - 1$.

Lean: none.

Status: proved here.

*Proof.* Part 1. The first Hasse derivative is $G'$, and $G'(x_0) = 0$, so $e \ge 2$. Since $G$ is not constant, $G - G(x_0) \ne 0$, so $e$ is finite. In characteristic $p$, $X^p - x_0^p = (X - x_0)^p$. For each $i$, $G_i(X^p) - G_i(x_0^p)$ is divisible by $X^p - x_0^p$, so by $(X - x_0)^p$. Put
$$P(X) = \sum_{i = 0}^{p - 1} G_i(x_0^p) X^i.$$
Then $G \equiv P$ modulo $(X - x_0)^p$, and $P(x_0) = G(x_0)$. Now $e \ge p$ if and only if $G - G(x_0)$ is divisible by $(X - x_0)^p$, that is, if and only if $P - G(x_0)$ is divisible by $(X - x_0)^p$. The polynomial $P - G(x_0)$ has degree at most $p - 1$, so this holds if and only if $P - G(x_0) = 0$. This says that $G_i(x_0^p) = 0$ for $1 \le i \le p - 1$ and $G_0(x_0^p) = G(x_0)$. The second condition follows from the first, because $G(x_0) = \sum_i x_0^i G_i(x_0^p)$.

Part 2. Suppose that $e \ge p$. By part 1, $G_i(x_0^p) = 0$ for $i \ge 1$, so $G(x_0) = G_0(x_0^p) = 0$, because $G_0 = 0$. This contradicts $G(x_0) \ne 0$. So $e \le p - 1$. $\square$

Now we show that the cleaning of Section 12.30 gives $G_0 = 0$. Keep the notation of the part "Degenerate faces of rank 1" of Section 12.37: $h = r^p + c_\alpha \chi^\alpha r + a_0$ with $c_\alpha \ne 0$, $a_0 \in k[M_P]$, and $M_P$ of rank 3. Let $h_0 = r^p + B$ be a face of $h$ that contains no term of $c_\alpha \chi^\alpha r$, with $B \ne 0$ a face of $a_0$. By Lemma 12.30.31, parts 1 and 2, the faces that contain a term of $c_\alpha \chi^\alpha r$ have no singular zero on the torus, so only faces of this kind matter. Assume that $B$ is of rank 1 in the sense of Lemma 12.37.12, part 2: $B = C^p G(X)$ with $X = \chi^m$, $m$ primitive, $C$ a character and $G \in k[X]$. Put $A_i = C G_i^{(1/p)}(X)$ as there, so that $B = \sum_i X^i A_i^p$.

**Lemma 12.41.2 (cleaned faces have $G_0 = 0$).** In this setting, assume that $h$ is cleaned. Then $G_0 = 0$ and $A_0 = 0$.

Lean: none.

Status: proved here.

*Proof.* Write $C = \chi^{n_C}$. The term $b X^j$ of $G$ gives the term $b \chi^{p n_C + j m}$ of $B$. We claim that $p n_C + j m \in p M_P$ if and only if $p \mid j$. If $p \mid j$, this is clear. Let $p \nmid j$, and choose an integer $j'$ with $j j' \equiv 1$ modulo $p$. If $j m \in p M_P$, then $m \equiv j' j m \equiv 0$ modulo $p M_P$, so $m \in p M_P$. This is false, because $m$ is primitive. So the terms of $G_0(X^p)$ are exactly the terms of $G$ that give exponents of $B$ in $p M_P$.

Suppose that $G_0 \ne 0$. Then $B$ has an exponent $n \in p M_P$. The exponents of $B$ are exponents of $a_0$, and $h$ is cleaned, so $n = m^*$. Let $(v, w)$ be the weight of the face. The terms $r^p$ and $\chi^{m^*}$ both lie in the face, so they have the same weight, and $p w = \langle v, m^* \rangle$. By Lemma 12.30.32, parts 3 and 4, $d(m^*) = 0$, so $c_\alpha \chi^\alpha r$ has the same weight as $\chi^{m^*}$. This weight is the minimal weight, so $c_\alpha \chi^\alpha r$ lies in the face. This contradicts the choice of the face. So $G_0 = 0$, and $A_0 = C G_0^{(1/p)}(X) = 0$. $\square$

The proof uses Theorem 12.30.33, part 1, through the definition of a cleaned polynomial, and Lemma 12.30.32, part 4. It does not use Theorem 12.30.33, part 2. Part 2 says only that no face is a full hidden $p$-th power, that is, a face $r^p + B$ with all the exponents of $B$ in $p M_P$. A face with some exponents of $B$ in $p M_P$ and some not is allowed by part 2.

**Corollary 12.41.3 (cleaned faces of rank 1).** In the setting of Lemma 12.41.2, assume that $h$ is cleaned, and let $\zeta$ be a singular zero of $r^p + B$ on the torus with $X(\zeta) = x_0$.

1. The order of $r^p + B$ at $\zeta$ is $e = \operatorname{ord}_{x_0}(G - G(x_0))$, and $2 \le e \le p - 1$.
2. It is not true that $A_i(\zeta) = 0$ for each $i \ge 1$. So item 6 of Problem 12.37.17 does not occur for the faces of a cleaned polynomial with a monomial $a_1$.
3. Let $h' = r^p + c_\alpha \chi^\alpha r + a'_0$ be any polynomial of this form, cleaned or not, and let $r^p + B'$ be a face of $h'$ of rank 1, with no term of $c_\alpha \chi^\alpha r$, that has a singular zero at which its order is $p$. Then $B'$ has an exponent in $p M_P \setminus \{m^*\}$. So $h'$ is not cleaned.

Lean: none.

Status: proved here.

*Proof.* Part 1. By Lemma 12.37.12, part 2, $G'(x_0) = 0$ and $G(x_0) \ne 0$, and $x_0 \ne 0$ because $\zeta$ is a torus point. By Lemma 12.41.2, $G_0 = 0$, so Lemma 12.41.1, part 2, gives $2 \le e \le p - 1$. By Lemma 12.37.12, part 3, the order is $\min(p, e) = e$.

Part 2. Suppose that $A_i(\zeta) = 0$ for each $i \ge 1$. Then $B(\zeta) = \sum_i X(\zeta)^i A_i(\zeta)^p = A_0(\zeta)^p$, and $A_0 = 0$ by Lemma 12.41.2. So $B(\zeta) = 0$. But $B(\zeta) = C(\zeta)^p G(x_0) \ne 0$ at a singular zero, by Lemma 12.37.12, part 2. This is a contradiction.

Part 3. Write $B' = C'^p G'(X')$ as in Lemma 12.37.12, part 2. By Lemma 12.37.12, part 3, the order at the singular zero is $\min(p, e')$, so $e' \ge p$, and by Lemma 12.41.1, part 2, $G'_0 \ne 0$. By the first paragraph of the proof of Lemma 12.41.2, $B'$ has an exponent $n$ in $p M_P$. If $n = m^*$, the second paragraph of that proof shows that the face contains $c_\alpha \chi^\alpha r$, which is false. So $n \ne m^*$, and $n$ is an exponent of $a'_0$ in $p M_P \setminus \{m^*\}$. $\square$

So the case that the paragraph after Lemma 12.37.12 sets aside, a singular zero of a face of rank 1 at which all the $A_i$ with $i \ge 1$ vanish, does not occur after cleaning. The order $p$ at a face of rank 1 is a sign that the polynomial is not cleaned.

### Theorem D for cleaned faces of rank 1

Proposition 12.37.14 treats the face $A_2^p + G(A_1)$ on $\mathbb{A}^4$ when $G$ has two terms. The proof uses two facts about $G$: the order at each critical point is a unit in $k$, and two critical points with the same critical value give the same $A_2$-coordinate. By Lemma 12.41.1 the first fact holds for every $G$ with $G_0 = 0$, and the second fact holds for every $G$. So the proposition extends.

**Proposition 12.41.4 (cleaned faces of rank 1 in Setting D).** Let $h$, $\gamma$, $L$, $N_1$, $A_1$ and $A_2$ be as in Definition 12.37.4, parts 1 to 3, without the point $q$. Let $G \in k[X]$ be a polynomial that is not constant, with $G_0 = 0$, and put $f(A_1, A_2) = A_2^p + G(A_1)$. Assume (F) of Proposition 12.37.14: there is $e \in M$ with $\operatorname{in}_\omega h = \chi^e f(A_1, A_2)$ for each $\omega \in (L \cap \mathbb{R}^4_{\ge 0}) \setminus \{0\}$, and $\chi^{-e_L} h \in k[M_0][A_1, A_2]$. Let $x_1, \dots, x_s$ be the roots $x$ of $G'$ in $k^*$ with $G(x) \ne 0$, and assume that $s \ge 1$. Let $y_l \in k^*$ be the $p$-th root of $-G(x_l)$, put $q_l = (x_l, y_l)$, and put $e_l = \operatorname{ord}_{x_l}(G - G(x_l))$. Then:

1. $c = e_L$ and $h^\natural = \chi^{e_0} f + R$, where each term of $R$ has a part $n_0 \ne e_0$. The points $q_l$ are pairwise different, and they are the singular points of $f$ on $(k^*)^2$.
2. $2 \le e_l \le p - 1$ for each $l$.
3. (D1$_l$) holds for each $l$.
4. Let $\omega' = (\omega_0, w_1, w_2)$ be as in (D2), and assume that no monomial of $R$, written in $a_1^{(l)}, a_2^{(l)}$, has the minimal weight at $\omega'$. Then the condition of (D2$_l$) of Proposition 12.37.10 holds at $\omega'$. If $w_1, w_2 > 0$, the face at $\omega'$ is $\chi^{e_0}$ times $m^p$, $\kappa_l a^{e_l}$ or $m^p + \kappa_l a^{e_l}$, with $a = a_1^{(l)}$, $m = a_2^{(l)}$ and $\kappa_l = G^{[e_l]}(x_l) \ne 0$, and it has no singular zero on $T'$.

So if (D0) and (D3) hold, and if for each $l$ the condition of (D2$_l$) holds at the weights $\omega'$ at which a monomial of $R$ has the minimal weight, then Proposition 12.37.10 applies, and K1 holds for $(\mathbb{A}^4_k, (h, x^\gamma))$ in the strong form.

Lean: none.

Status: proved here, given Theorem 12.25.7 and Theorem 12.16.14 for the last sentence.

*Proof.* Part 1. The proof of Proposition 12.37.14, part 1, applies word for word. It uses only that $f$ has a term $A_2^p$, whose $A_1$-exponent is 0, and terms of $G(A_1)$, whose $A_2$-exponent is 0, and that the exponents of $G$ are at least 0. The partial derivatives of $f$ are $G'(A_1)$ and $p A_2^{p - 1} = 0$. So a singular point of $f$ on $(k^*)^2$ has $G'(A_1) = 0$ and $A_2^p = -G(A_1)$. Since $A_2 \ne 0$, $G(A_1) \ne 0$, so $A_1 = x_l$ for some $l$ and $A_2 = y_l$. Conversely each $q_l$ is a singular point. The $x_l$ are pairwise different, so the $q_l$ are.

Part 2. This is Lemma 12.41.1, part 2, because $x_l \in k^*$, $G'(x_l) = 0$ and $G(x_l) \ne 0$.

Part 3. As in Proposition 12.37.14, part 2: $f(x_l, A_2) = (A_2 - y_l)^p \ne 0$, and $f(A_1, y_l) = G(A_1) - G(x_l) \ne 0$, because $G$ is not constant.

Part 4. Fix $l$, and write $a = A_1 - x_l$ and $m = A_2 - y_l$. Since $G'(x_l) = 0$ and $y_l^p = -G(x_l)$,
$$f = m^p + \sum_{j \ge e_l} G^{[j]}(x_l) a^j.$$
As in the proof of Proposition 12.37.14, part 3, the assumption on $R$ shows that the face at $\omega'$ is $\chi^{e_0}$ times the face of $f$ at $(w_1, w_2)$, and a singular zero of $\chi^{e_0} F$ on $T'$ is a singular zero of $F$.

- $w_1 = w_2 = 0$. The face is $f$, and $I(\omega') = \{1, 2\}$. A singular zero $\zeta$ on $T'$ with $A_1(\zeta) A_2(\zeta) \ne 0$ is a singular point of $f$ on $(k^*)^2$ with $a(\zeta), m(\zeta) \ne 0$. By part 1, $A(\zeta) = q_{l'}$ with $l' \ne l$, so $\bar A^{(l)}(\zeta) = A(\zeta) = q_{l'}$, and $\zeta$ is excluded.
- $w_1 = 0 < w_2$. The face is $G(A_1) - G(x_l)$, and $I(\omega') = \{1\}$. At a singular zero $\zeta$ with $A_1(\zeta) \ne 0$, $G'(A_1(\zeta)) = 0$ and $G(A_1(\zeta)) = G(x_l) \ne 0$, with $a(\zeta) \ne 0$. So $A_1(\zeta) = x_{l'}$ with $l' \ne l$ and $G(x_{l'}) = G(x_l)$. Then $y_{l'} = y_l$, because a $p$-th root is unique in characteristic $p$. So $\bar A^{(l)}(\zeta) = (x_{l'}, y_l) = q_{l'}$, and $\zeta$ is excluded.
- $w_2 = 0 < w_1$. The face is $m^p$, which has no zero on $T'$.
- $w_1, w_2 > 0$. Among the terms $a^j$ with $j \ge e_l$, the term $\kappa_l a^{e_l}$ has the least weight $e_l w_1$. So the face of $f$ is $m^p$, $\kappa_l a^{e_l}$ or $m^p + \kappa_l a^{e_l}$. The derivative in $a$ of the last two is $e_l \kappa_l a^{e_l - 1}$. By part 2, $e_l$ is not divisible by $p$, so this derivative has no zero on $T'$. The face $m^p$ has no zero on $T'$.

The last sentence follows from parts 3 and 4 and Proposition 12.37.10. $\square$

Proposition 12.37.14 is the case $G = c_1 X^i + c_2 X^j$ of Proposition 12.37.13, part 4. There $p$ divides neither $i$ nor $j$, so $G_0 = 0$, and $G(x) \ne 0$ at every root $x$ of $G'$ in $k^*$. The bound of part 2 is sharp: Exercise 2 gives a $G$ with $e_1 = p - 1$.

The second structure of Theorem D has two translated coordinates. In the proof of Theorem 12.37.9 the weights with some $w_i = 0$ need the clause of (D2) with $A_i(\zeta) \ne 0$, and for several points they need the exclusion of Proposition 12.37.10 with the point $\bar A^{(l)}(\zeta)$. The next theorem shows that these weights can be replaced by a condition on the faces of $h$ itself.

**Theorem 12.41.5 (a variant of Proposition 12.37.10).** Let $k$ be algebraically closed of any characteristic, and assume Setting D without the point $q$, with (D0) and (D3). Let $q_1, \dots, q_s \in (k^*)^2$ be pairwise different, with $s \ge 1$, and use the notation of Proposition 12.37.10. Assume:

- (D1$_l$) for each $l$;
- (D2$'_l$) for each $l$: for each $\omega' = (\omega_0, w_1, w_2)$ with $\omega_0 \in (L \cap \mathbb{R}^4_{\ge 0}) \setminus \{0\}$ and $w_1, w_2 > 0$, the face $\operatorname{in}_{\omega'} h^\natural$, written in $a_1^{(l)}, a_2^{(l)}$, has no singular zero on $T'$;
- (D2$_0$): for each $\omega \in (L \cap \mathbb{R}^4_{\ge 0}) \setminus \{0\}$, each singular zero $\zeta$ of $\operatorname{in}_\omega h$ on $T_N$ has $A(\zeta) \in \{q_1, \dots, q_s\}$.

Then the conclusion of Theorem 12.37.9 holds. So K1 holds for $(\mathbb{A}^4_k, I)$ in the strong form $\mathrm{Princ}_4$, and the proof does not use [Cut09, Theorem 5.6].

Lean: none.

Status: proved here, given Theorem 12.25.7 and Theorem 12.16.14.

*Proof.* The first paragraph of the proof of Proposition 12.37.10 uses only Setting D, (D1$_l$) for each $l$ and (D3). It gives the closed sets $K_l \subseteq U_L \cap \{A = q_l\}$ of $X_M$, which are pairwise disjoint, the open sets $V_l = U_L \setminus \bigcup_{l' \ne l} K_{l'}$, and $X_N \to X_M$ by Proposition 12.27.12. Over $V_l$, $X_N$ is the preimage of $V_l$ in the fan $\Sigma'_l$ of run $l$, and $X_N \to X_M$ is an isomorphism over $X_M \setminus K$, where $K = K_1 \cup \dots \cup K_s$.

Let $z$ be a closed point of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$, and let $p$ be its image in $X_M$. If $p \notin U_L$, then $p \notin K$, and step 4 (ii) of the proof of Theorem 12.37.9 applies. It uses only (D0) and (D3). Let $p \in U_L$. Then $A_1(p)$ and $A_2(p)$ are defined and not 0, by Lemma 12.37.5, part 1. There are two cases.

Case 1: $A(p) = q_l$ for some $l$. This $l$ is unique. Since $K_{l'} \subseteq \{A = q_{l'}\}$, $p \notin K_{l'}$ for $l' \ne l$, so $p \in V_l$. Let $z \in O_\kappa$ with $\kappa \in \Sigma'_l$, and let $\omega' = (\omega_0, w_1, w_2)$ be a point of the relative interior of $\kappa$. As in step 4 (i) of the proof of Theorem 12.37.9, $\mu'$ is linear on $\kappa$, $D_N = H'$ near $z$, and $\omega_0 \ne 0$. Suppose that $H'$ is not regular at $z$. Then the point $z^\circ$ of Lemma 12.25.3, part 4, is a singular zero of $\operatorname{in}_{\omega'} h^\natural$ on $T'$. We claim that $w_1, w_2 > 0$. Suppose that $w_i = 0$. Then each ray of $\kappa$ has $w_i = 0$, so $a_i^{(l)} \in \kappa^\perp$, and in the coordinates of $U_\kappa$ the function $a_i^{(l)}$ is a monomial in the coordinates that are not set to 1 in $z^\circ$. So $a_i^{(l)}(z^\circ) = a_i^{(l)}(z)$. Here $a_i^{(l)}(z^\circ) \ne 0$, because $z^\circ \in T'$. But $a_i^{(l)}(z) = a_i^{(l)}(p) = A_i(p) - c_i^{(l)} = 0$. This is a contradiction. So $w_1, w_2 > 0$, and (D2$'_l$) says that $\operatorname{in}_{\omega'} h^\natural$ has no singular zero on $T'$. This contradicts the choice of $z^\circ$. So $D_N$ is regular at $z$.

Case 2: $A(p) \notin \{q_1, \dots, q_s\}$. Then $p \notin K$, so $X_N \to X_M$ is an isomorphism near $p$, and the pair at $z$ is the pair of $X_M$ at $p$. Let $p \in O_\tau$ with $\tau \in \Sigma_M$. Since $p \in U_L$, $\tau \in \Sigma^L$, so $\tau \subseteq L$. Since $\mu$ is linear on $\tau$, Lemma 12.27.4, part 4, shows that $\tau$ has a G-side ray, $M(\tau) \ne \emptyset$, and $D_M = H_M$ near $p$. So $\tau \ne \{0\}$, and a point $\omega$ of the relative interior of $\tau$ lies in $(L \cap \mathbb{R}^4_{\ge 0}) \setminus \{0\}$. By Lemma 12.25.3, part 6, $f_\tau = \operatorname{in}_\omega h$. Suppose that $H_M$ is not regular at $p$. By Lemma 12.25.3, part 4, the point $p^\circ$ of that part is a singular zero of $\operatorname{in}_\omega h$ on $T_N$. The characters $A_1, A_2$ lie in $M_L$, so they vanish on $L \supseteq \tau$, and $A_i \in \tau^\perp$. As in Case 1, $A_i(p^\circ) = A_i(p)$. By (D2$_0$), $A(p) = A(p^\circ) \in \{q_1, \dots, q_s\}$, which is false. So $H_M$ is regular at $p$, and $D_N$ is regular at $z$.

The non-closed points of $\operatorname{Supp} D_N \cap \operatorname{Supp} G_N$ are treated as at the end of the proof of Theorem 12.37.9. $\square$

**Remark 12.41.6 (comparison with Proposition 12.37.10).**

1. Proposition 12.37.10 asks (D2$_l$) at all the weights of $\Sigma'_0$ with $\omega_0 \ne 0$, with the exclusion of the points $\zeta$ for which $\bar A^{(l)}(\zeta)$ is another point $q_{l'}$. The proof of Theorem 12.41.5 shows what this exclusion does. At a point $z$ over $p$ with $A(p) = q_l$, Case 1 shows that $I(\omega') = \emptyset$, so $\bar A^{(l)}(z^\circ) = (c_1^{(l)}, c_2^{(l)}) = q_l$, and no exclusion is used. The weights with $I(\omega') \ne \emptyset$ matter only at points $p$ with $A(p)$ different from every $q_l$. There Stage D changes nothing, and (D2$_0$) settles the question at level 0. The exclusion must use the point $\bar A^{(l)}(\zeta)$ and not each coordinate separately, by the paragraph after Proposition 12.37.10. Theorem 12.41.5 needs no exclusion at all. We do not claim that (D2$_0$) implies the clauses of (D2$_l$) with $I(\omega') \ne \emptyset$, or the converse. Theorem 12.41.5 is a variant of Proposition 12.37.10, not a stronger statement.
2. Under (F), (D2$_0$) holds with the points $q_l$ of Proposition 12.41.4. Indeed, let $\omega \in (L \cap \mathbb{R}^4_{\ge 0}) \setminus \{0\}$. Then $\operatorname{in}_\omega h = \chi^e f(A_1, A_2)$. The characters of a basis of $M_0$ and $A_1, A_2$ are coordinates on $T_N$, because $M = M_0 \oplus M_L$. At a zero of $f$, $d(\chi^e f) = \chi^e \, df$, and $df$ involves only $dA_1$ and $dA_2$. So the singular zeros of $\chi^e f$ on $T_N$ are the points $\zeta$ for which $A(\zeta)$ is a singular point of $f$ on $(k^*)^2$, that is, by Proposition 12.41.4, part 1, one of the $q_l$. So in Proposition 12.41.4, Theorem 12.41.5 gives K1 in the strong form if (D0) and (D3) hold, and if for each $l$ (D2$'_l$) holds at the weights with $w_1, w_2 > 0$ at which a monomial of $R$ has the minimal weight. The faces with some $w_i = 0$ need not be examined.

### The recursion

When (D2$'_l$) fails at a weight, the descent of the recursion goes to the singular zeros of the face, and there the problem starts again with new coordinates. The divisor $G$ of the pair of Lemma 12.16.68 is the brake: a point that leaves $\operatorname{Supp} G$ needs no further work. So it is natural to follow the largest coefficient of $G$ at a point. The next lemma bounds it along one step. It holds in every characteristic and for any centers of Lemma 12.16.68.

Let $U$, $D$ and $G$ be as in Lemma 12.16.68, and let $U_0 = U, U_1, \dots$ be a sequence of that lemma. For a point $z$ of $U_i$ let $\varphi_{\max}(z)$ be the largest coefficient in $G_i$ of a prime divisor through $z$, and $\varphi_{\max}(z) = 0$ if $z \notin \operatorname{Supp} G_i$.

**Lemma 12.41.7 (the gap in a step with weight at most 1).** Let $z$ be a point of $U_i$, and let $x_1, \dots, x_n$ be a regular system of parameters of $\mathcal{O}_{U_i, z}$. Let $r \le n$, and assume that on an open neighbourhood $W$ of $z$ on which the $x_j$ are regular,
$$G_i - D_i = \sum_{j = 1}^{r} \varphi_j \operatorname{div}(x_j) - H,$$
with integers $\varphi_j$ and an effective divisor $H = \operatorname{div}(h)$, $h \in \mathcal{O}(W)$, that has no component $\operatorname{div}(x_j)$. Let $i' > i$, let $\pi \colon U_{i'} \to U_i$ be the composite, and let $E$ be a prime divisor of $U_{i'}$ that is exceptional for $\pi$ and whose image in $U_i$ contains $z$. Let $v_E$ be its valuation, and let $\varphi(E)$ be the coefficient of $E$ in $G_{i'} - D_{i'}$.

1. $\varphi(E) = \sum_{j = 1}^{r} \varphi_j v_E(x_j) - v_E(h)$.
2. If $\sum_{j : \varphi_j > 0} v_E(x_j) \le 1$, then $\varphi(E) \le \varphi_{\max}(z) - v_E(h)$.
3. Let $z'$ be a point of $U_{i'}$ over $z$. Assume that each prime divisor $E$ of $U_{i'}$ through $z'$ that is exceptional for $\pi$ satisfies the condition of part 2 and $v_E(h) \ge 1$. Then
$$\varphi_{\max}(z') \le \max\big(0, \ \varphi_{\max}(z) - 1, \ \max\{\varphi_j : \text{the strict transform of } \operatorname{div}(x_j) \text{ passes through } z'\}\big).$$

Lean: none.

Status: proved here, given Lemma 12.16.68.

*Proof.* On $W$ the divisors $\operatorname{div}(x_j)$ are distinct prime divisors, because the $x_j$ are part of a regular system of parameters. By Lemma 12.16.68, part 1, $G_i$ and $D_i$ are effective with no common component. So near $z$, $G_i = \sum_{\varphi_j > 0} \varphi_j \operatorname{div}(x_j)$, and $\varphi_{\max}(z) = \max(0, \varphi_1, \dots, \varphi_r)$.

Part 1. By Lemma 12.16.68, part 4, $G_{i'} - D_{i'} = \rho_{i'}^*(G - D) = \pi^*(G_i - D_i)$. The variety $U_i$ is regular, so $G_i - D_i$ is a Cartier divisor. Let $\xi$ be the center of $v_E$ on $U_i$, the generic point of the image of $E$. Its closure contains $z$, so $\xi \in W$. The coefficient of $E$ in $\pi^*(G_i - D_i)$ is the value of $v_E$ on a local equation of $G_i - D_i$ at $\xi$. On $W$ such an equation is $\prod_j x_j^{\varphi_j} / h$. So $\varphi(E) = \sum_j \varphi_j v_E(x_j) - v_E(h)$.

Part 2. The $x_j$ and $h$ are regular at $\xi$, so $v_E(x_j) \ge 0$ and $v_E(h) \ge 0$. The terms with $\varphi_j \le 0$ contribute at most 0. For the terms with $\varphi_j > 0$, $\varphi_j \le \varphi_{\max}(z)$, so their sum is at most $\varphi_{\max}(z) \sum_{\varphi_j > 0} v_E(x_j) \le \varphi_{\max}(z)$. Part 1 gives the claim.

Part 3. Let $\Delta$ be a prime divisor of $U_{i'}$ through $z'$. If $\Delta$ is exceptional for $\pi$, its image contains $\pi(z') = z$, so by part 2 and $v_\Delta(h) \ge 1$ its coefficient in $G_{i'}$ is $\max(0, \varphi(\Delta)) \le \max(0, \varphi_{\max}(z) - 1)$. Otherwise $\Delta$ is the strict transform of a prime divisor $\Delta_0$ of $U_i$, and $\Delta_0$ contains $z$. Both have the same valuation, so by Lemma 12.16.68, part 4, the coefficient of $\Delta$ in $G_{i'} - D_{i'}$ is the coefficient of $\Delta_0$ in $G_i - D_i$. Near $z$ this coefficient is $\varphi_j$ if $\Delta_0 = \operatorname{div}(x_j)$, and at most 0 otherwise. So the coefficient of $\Delta$ in $G_{i'}$ is at most the right side. $\square$

In the toric charts of Lemmas 12.27.3 and 12.37.6 the hypothesis holds with the coordinates $T_j$ of the rays of a cone, the numbers $\varphi(\rho_j)$ or $\varphi'(\rho_j)$, and $H = H_\Sigma$ or $H'$. For a ray $\rho = \sum_j c_j \rho_j$ of a subdivision, $v_{E_\rho}(T_j) = c_j$. So the condition of part 2 says that the new ray puts total weight at most 1 on the rays with $\varphi > 0$. For example, let $z$ lie on exactly one component of $\operatorname{Supp} G_i$, and let $h$ have the order $e \ge 1$ at $z$. For the blowup of the point $z$, $v_E(x_j) = 1$ for each $j$ and $v_E(h) = e$, so $\varphi(E) \le \varphi_{\max}(z) - e$.

The lemma says that $\varphi_{\max}$ does not increase in a step with weight at most 1, except through old divisors through the point. It gives no strict decrease in general, because the point can stay on an old divisor with the largest coefficient. It says nothing about steps in which a new divisor puts weight at least 2 on the components of $G$. So it does not give termination.

The next example shows that the faces controlled by Corollary 12.41.3 and Proposition 12.41.4 do not decide the next step of the recursion.

**Example 12.41.8 (a cleaned face in a degenerate germ).** Let $k$ be a field of characteristic $p \ge 3$, and on $\mathbb{A}^3$ with the coordinates $u, a, m$ put
$$H_0 = m^p + a^2 + u^p a + u^{2p} a.$$
Think of $u$ as a toric coordinate, with $G = b \operatorname{div}(u)$ for some $b \ge 1$, and of $a, m$ as translated coordinates, as at the point $q$ of Proposition 12.37.3, part 4. There the face is $a^2 / 4 + 4 m^p$ plus terms of higher weight. A fourth coordinate that does not occur can be added, and nothing below changes.

1. In characteristic $p$,
$$H_0 = \Big( m - \frac{u^2 (1 + u)^2}{4} \Big)^p + \Big( a + \frac{u^p (1 + u^p)}{2} \Big)^2.$$
Indeed, $4^p = 4$ and $(1 + u)^{2p} = (1 + u^p)^2$, so the first term is $m^p - u^{2p} (1 + u^p)^2 / 4$. The second term is $a^2 + u^p a + u^{2p} a + u^{2p} (1 + u^p)^2 / 4$. The sum is $H_0$.
2. Put $y = a + u^p (1 + u^p) / 2$ and $z = m - u^2 (1 + u)^2 / 4$. Then $(u, y, z)$ are coordinates on $\mathbb{A}^3$, and $H_0 = y^2 + z^p$. So $\operatorname{Sing} V(H_0) = \{y = z = 0\}$, because $\partial_y H_0 = 2 y$ and the other partial derivatives are 0. This is a regular curve $C$, the graph of a map from the $u$-line, and it meets $\{u = 0\}$ transversally at the origin. As in Proposition 12.37.2, $V(H_0)$ is the plane curve $y^2 + z^p$ times a line.
3. At a weight $(w_u, w_a, w_m)$ with $w_u \ge 0$, $w_a, w_m > 0$ and $p w_u + w_a > \min(2 w_a, p w_m)$, the face of $H_0$ is $m^p$, $a^2$ or $m^p + a^2$. This is the face $r^p + \kappa a^e$ of Proposition 12.41.4, part 4, with $e = 2$, and it is non-degenerate. Its polynomial $G = X^2$ has $G_0 = 0$.
4. At the weight $(1, p, 2)$ the terms $m^p$, $a^2$ and $u^p a$ have the weight $2 p$, and $u^{2p} a$ has the weight $3 p$. So the face is
$$m^p + a^2 + u^p a = \Big( m - \frac{u^2}{4} \Big)^p + \Big( a + \frac{u^p}{2} \Big)^2.$$
Its derivatives in $u$ and $m$ are 0, and its derivative in $a$ is $2 a + u^p$. So its singular zeros on the torus are the points with $a = -u^p / 2$ and $(m - u^2/4)^p = 0$, that is, $m = u^2 / 4$. They form the orbit of the point $(1, -1/2, 1/4)$ under the one-dimensional subtorus $\lambda \mapsto (\lambda, \lambda^p, \lambda^2)$. So this compact face is degenerate, and the recursion descends to it.

The germs $m^p + a^2$ and $H_0$ have the same face $m^p + a^2$ in part 3, with the same order $e = 2$. All the faces of $m^p + a^2$ are non-degenerate, but $H_0$ has the degenerate compact face of part 4. So an invariant that depends only on the face $r^p + \kappa a^e$ cannot tell whether the next step meets a degenerate face. The monomials of $h$ off this face, here $u^p a$, decide it. In this sense no invariant of the face alone can make the recursion terminate. Computer runs of the research note behind this section suggest more: with $G = b \operatorname{div}(u)$ the descent at $H_0$ seems to take about $b / p$ steps, so its length is not bounded in terms of the face. This is evidence only. The runs stopped at a size limit, at depth 14 for $p = 3$ and at depth 21 for $p = 5$, and not at the end of the chain, and we have no proof of the number of steps.

**Example 12.41.9 (a caution about computer runs).** Let $k$ have characteristic 7, and on $\mathbb{A}^3$ with the coordinates $u, a, m$ put
$$H = m^7 + a^7 + 5 a^8 + 5 u^7 a^2.$$
Here $5 = -2$ in $k$. A computer run of the recursion on $H$ in the research note did not end within its limits. This example shows why that run says nothing about the mathematics.

1. At the weight $(1, 1, 1)$ the face is $m^7 + a^7 = (m + a)^7$, a $p$-th power. So $H$ is not cleaned in any sense: its face is a $p$-th power of a linear form in the two free coordinates.
2. Put $m' = m + a$. Since $(m' - a)^7 = m'^7 - a^7$,
$$H = m'^7 - 2 a^8 - 2 u^7 a^2 = m'^7 - 2 a^2 (a^6 + u^7).$$
This is not a $p$-th power, and no face of it is the $p$-th power of a binomial. The substitution $m' = m + a$ is of the same kind as the cleaning steps of Theorem 12.30.33, but it is not toric, and a program that only makes toric blowups and translations does not make it.
3. $H$ lies in $k[u^7, a, m'^7]$, so $\partial_u H = \partial_{m'} H = 0$, and $\partial_a H = -2 (8 a^7 + 2 a u^7) = -2 a (a^6 + 2 u^7)$, because $8 = 1$ in $k$. If $a^7 = -2 a u^7$, then $a^8 = -2 a^2 u^7$ and $H = m'^7 + 2 a^2 u^7$. So
$$\operatorname{Sing} V(H) = V\big( m'^7 + 2 a^2 u^7, \ a (a^6 + 2 u^7) \big).$$
If $a = 0$, then $m' = 0$, so one component is the $u$-axis $\{a = m = 0\}$. The other component is the curve $\{a^6 = -2 u^7, \ m'^7 = -2 a^2 u^7\}$, with the parametrization $u = s^6$, $a = c s^7$, $m' = c' s^8$, where $c^6 = -2$ and $c'^7 = -2 c^2$. So the singular locus of $V(H)$ is one-dimensional, and both components meet $\{u = 0\}$ only at the origin. One can check directly that $H$ and all its partial derivatives vanish on the $u$-axis.
4. The polynomial of part 2 is its own face at the weight $(6, 7, 8)$, where $m'^7$, $a^8$ and $a^2 u^7$ all have the weight 56. Its singular zeros on the torus are the points of the second curve with $s \ne 0$. So it is degenerate, in the manner of Example 12.41.8.

So $H$ is an input that is not cleaned and whose singularity is not isolated. A toric program cannot remove the face $(m + a)^7$ by itself, and a capped run on $H$ is consistent with a program that follows a singular curve which leaves $\operatorname{Supp} G$. That such a run stops at a size limit tests the program, not the mathematics. It is not evidence of an infinite chain, of a hidden $p$-th power after cleaning, or of a defect.

**Remark 12.41.10 (computer checks).** No item of this section depends on these runs. They are evidence only.

1. The research note. Sympy 1.14.0 over $\mathbb{F}_p$. For 3000 random $G$ per prime the orders at the critical points were computed by Hasse derivatives. With $G_0 = 0$ the largest order was 2 for $p = 3$, 4 for $p = 5$ and 5 for $p = 7$. So for $p = 7$ the bound $p - 1 = 6$ of Lemma 12.41.1 was not reached in the sample, although Exercise 2 shows that it is sharp. Without the condition $G_0 = 0$, orders $e \ge p$ occurred. The runs of the recursion at $H_0$ stopped at a size limit at depth 14 for $p = 3$ and 21 for $p = 5$. A run at the germ of Example 12.41.9 stopped at its limits at depth 20 with 152 nodes.
2. The referee. Sympy 1.14.0 over $\mathbb{F}_p$, on a server, with scripts that do not depend on the note. The identity of Example 12.41.8, part 1, holds for $p = 3, 5, 7$. The singular zeros of the face of part 4 are $a = -u^p / 2$, $m^p = u^{2p} / 4$ for $p = 3, 5, 7$. For Example 12.41.9 the face at $(1, 1, 1)$ is $(m + a)^7$, the substitution gives $m'^7 - 2 a^2 (a^6 + u^7)$, and the lexicographic Gröbner basis of the singular locus is $\{m'^7 + 2 a^2 u^7, \ a^7 + 2 a u^7\}$.
3. This section. The identities of Example 12.41.8, parts 1 and 4, were checked again for $p = 3, 5, 7, 11$, and parts 2 and 3 of Example 12.41.9 for $p = 7$, with sympy 1.14.0 over $\mathbb{F}_p$.

### What remains

**Problem 12.41.11 (open items).**

1. Termination of the recursion of Theorem D, for any class of germs that contains the germs of Proposition 12.41.4. Example 12.41.8 shows that an invariant must see the monomials off the face.
2. A class of germs defined at level 0, from $h$ alone, that is closed under the recursion. The class of the germs no compact face of which becomes a $p$-th power after a translation at some level is not such a class. It is defined along the recursion, so its closure is a tautology, and membership cannot be checked from $h$.
3. K1 at deeper levels. This needs Theorem D at a level $k \ge 1$, of which Problem 12.37.17, part 1, is the first case, Stage M at each level with its hypotheses, the closedness of the centers (the analogue of Lemma 12.37.8), the preservation of (D0), (D1) and (D3) from level to level, the patching of the local runs through Proposition 12.27.12, and the projectivity of the composite with an isomorphism over the good locus.
4. Steps in which a new divisor puts weight at least 2 on the components of $G$. Lemma 12.41.7 does not cover them.
5. Valuations. Whether an infinite recursion can produce a valuation with defect. A chain of point blowups that follows a formal curve $C$ has as its natural limit the semivaluation $f \mapsto \operatorname{ord}_t f(C(t))$, whose kernel is the ideal of $C$. This kernel is not 0, so the limit is not a valuation of the function field. Abhyankar's inequality and the defect are not defined for it, and [KK05] does not apply to it. Even for an Abhyankar valuation of the function field, [KK05] gives local uniformization without the conditions on the centers that K1 needs.
6. Theorem 12.41.5 and Proposition 12.41.4 outside $\mathbb{A}^4$ with the orthant, for example in the β-chart of Theorem 12.30.27 (Problem 12.37.17, part 1).

Lean: none.

Status: open. Section 12.45 gives an invariant that drops in the steps of item 4 that follow one formal curve not in $\operatorname{Supp} G$, under a genericity condition (Theorem 12.45.5 and Corollary 12.45.6), and the items stay open.

### Exercises

1. Check the identity of Example 12.41.8, part 1, for $p = 3$ by expanding both sides. Hint: $4^3 = 64 = 1$ in $\mathbb{F}_3$, so $1/4 = 1$.
2. Let $p \ge 3$ and $G = X + X^2 + \dots + X^{p - 1}$. Show that $G_0 = 0$, $G(1) = -1$ and $G - G(1) = (X - 1)^{p - 1}$. Deduce that the bound of Lemma 12.41.1, part 2, is attained, and that $s = 1$ in Proposition 12.41.4. Hint: $(X - 1)(1 + X + \dots + X^{p - 1}) = X^p - 1 = (X - 1)^p$.
3. Let $G = X + X^{p + 1}$. Show that $G_0 = 0$, that the only root of $G'$ is $-1$, and that $G(-1) = 0$. So $s = 0$ in Proposition 12.41.4, and $f$ has no singular point on the torus. Hint: $G' = 1 + X^p = (1 + X)^p$.
4. In Example 12.41.9, check that the substitution $m = m' - a$ gives $m'^7 - 2 a^2 (a^6 + u^7)$, and that $H$ and its partial derivatives vanish on the $u$-axis. Hint: $8 = 1$ and $5 = -2$ in $\mathbb{F}_7$.
5. In Lemma 12.41.7, let $z$ lie on two components of $\operatorname{Supp} G_i$, and let $E$ be the exceptional divisor of the blowup of $z$. Show that part 2 does not apply to $E$, and write $\varphi(E)$ with part 1. Hint: $v_E(x_j) = 1$ for each $j$.

### What this section does not prove

This section proves facts about single faces and single steps. It does not prove that the recursion of Theorem D terminates, for any class of germs, the cleaned faces of rank 1 included. It does not prove that any class of germs is closed under the recursion. It does not prove K1 at a level $k \ge 1$ of the recursion, and it does not prove Theorem D outside $\mathbb{A}^4$ with the orthant. It makes no claim about steps in which a new divisor puts weight at least 2 on the components of $G$, and Lemma 12.41.7 gives no strict decrease. It makes no claim about Abhyankar limits or about defect: the natural limit of a chain that follows a formal curve is a semivaluation with a nonzero kernel, not a valuation of the function field. The length of the chain at $H_0$ in Example 12.41.8 is evidence only. It does not prove K1 in general, and it works over an algebraically closed field.

### Status

- Lemmas 12.41.1, 12.41.2 and 12.41.7, Corollary 12.41.3, parts 1 to 4 of Proposition 12.41.4, Remark 12.41.6 and Examples 12.41.8 and 12.41.9 are proved here by hand, except the length of the chain in Example 12.41.8, which is evidence only.
- Theorem 12.41.5 and the last sentence of Proposition 12.41.4 are proved here, given Theorem 12.25.7 and Theorem 12.16.14, that is, given [Kol07, Theorem 68] and [CJS20, Theorem 0.3] through Lemma 12.16.68, part 5. They do not use [Cut09, Theorem 5.6], and they do not depend on a computer.
- Problem 12.41.11 is open. Remark 12.41.10 describes computer checks, and no item depends on them.
- The results come from a research note of this project and from a referee report on it. The handbook contains only what the referee accepts as proved. While we wrote this section we made these corrections. (1) The note derived $G_0 = 0$ from Theorem 12.30.33, part 2. Part 2 does not give it, and Lemma 12.41.2 uses part 1 and Lemma 12.30.32, part 4. (2) The note said that a cleaned face of rank 1 is resolved in one step. This is false for the recursion, by Example 12.41.8. Proposition 12.41.4 states only that the face is non-degenerate. (3) The note excluded, at the weights with some $w_i = 0$, the singular zeros whose coordinate $A_i$ agrees with that of another point. This is the coordinatewise exclusion that the handbook rejects, and the proof did not treat the points $p$ with $A(p)$ different from every $q_l$. Theorem 12.41.5 replaces these weights by (D2$_0$) and treats that case. The claims that the condition is stable under descent and that a program selects exactly the right faces are dropped. (4) The note claimed a strict decrease of the gap. Lemma 12.41.7, part 3, states the correct bound, and the note's statement that all steps in its runs of one family were unramified is dropped, because its own tables show ramified steps there. (5) The note called the germ of Example 12.41.9 a hidden $p$-th power and a candidate for an infinite chain. It is not cleaned, a substitution removes its face, and its singularity is not isolated. (6) The note stated the length of the chain at $H_0$ as proved. It is evidence only. (7) The note said that the limit of a chain that follows a curve is an Abhyankar valuation without defect. The limit is a semivaluation with a nonzero kernel, and this claim is dropped. (8) The note claimed termination for the faces with $d_F = 2$ by a classical invariant of plane curves. The fact about plane curves is classical, but its application to the four-variable germs of the recursion is not proved, and Example 12.41.8 shows that an invariant of the face alone cannot work. This claim is dropped.

### Notes and references

Section 12.37 proves Theorem D on $\mathbb{A}^4$ and lists, in Problem 12.37.17, the faces that remain. This section closes item 6 of that problem for cleaned polynomials, extends Proposition 12.37.14, and studies the descent that would follow a failure of the face condition. The obstruction in Example 12.41.8, a non-degenerate face inside a germ with a degenerate compact face, is the reason why the recursion needs more than an invariant of the face. That naive coordinate changes need not terminate in characteristic $p$ goes back to the examples cited in Remarks 12.27.30 and 12.30.39. The results are results of this project, not in a journal. A referee of this project checked them.

- [CJS20] V. Cossart, U. Jannsen and S. Saito, Desingularization: invariants and strategy, Lecture Notes in Mathematics 2270, Springer (2020). Used: Theorem 0.3, through Theorem 12.16.14 and Lemma 12.16.68, part 5.
- [Cut09] S. D. Cutkosky, Resolution of singularities for 3-folds in positive characteristic, Amer. J. Math. 131 (2009), 59-127. Not used. Cited only to say that the proofs here avoid Theorem 5.6.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. 38 (2005), 833-846, arXiv:math/0304159. Not used in a proof. Cited in Problem 12.41.11, part 5, to say that it applies to valuations of the function field, and not to semivaluations with a nonzero kernel.
- [Kol07] J. Kollár, Lectures on Resolution of Singularities, Ann. of Math. Stud. 166 (2007), arXiv:math/0508332. Used: Theorem 68 (order reduction for ideals), through Theorem 12.25.7.
- [Mat] H. Matsumura, Commutative ring theory. Used: Theorem 19.3 (a localization of a regular local ring is regular), through the end of the proof of Theorem 12.37.9.
