---
title: "A third rise: the echo identity and the breaker squeeze"
nodes: [SG0000009T]
sources: [Hir67, CP19]
status: drafted
drafted_by: writer
reviewed_by: []
---
## A third rise: the echo identity and the breaker squeeze

This section reports the sixty-second research result. It continues Sections 3.44, 3.51 and 3.61 on the question of Remark 3.30.21: is the number of rises on a branch of Rule 61.9' bounded? A first step to a negative answer is a germ with three rises on one branch. Section 3.51 found the obstruction for $p = 3$ on the route of the germs $V$ and $U$: a third rise at a $\lambda$-point of $R$ needs $\gamma = 0$ in Proposition 3.51.14, and no such germ was known. Section 3.61 gave a germ $W_5$ with two rises for $p = 5$. Here we study the two constructions that could give a third rise, and we name the obstruction in each case. The section does not find a germ with three rises, and it does not answer the question of Remark 3.30.21.

The results are of two kinds. First, for $p = 3$ the coefficient $\gamma$ of Proposition 3.51.14 at the second rise is a sum of three terms in general (Theorem 3.62.4 (1)) [P]. Under a bound (A) on the exponents at the first start, which holds for $W$, $V$ and $U$, two of the terms are $0$, and $\gamma = s'\lambda'^3\pi$ (Theorem 3.62.4 (2)) [P]. Here $s'$ is the translation at the second $\lambda$-point and $\pi$ is the coefficient of the image of $P$ (Remark 3.62.5). We call this the *echo identity*. So, on this route and under its hypotheses, a third rise at the $\lambda$-point of $R$ needs $s' = 0$ or $\pi = 0$, over every perfect field (Corollary 3.62.7) [P]. In every computed case such a zero removes the second rise [C] (Proposition 3.62.8), and a term that cancels the echo breaks (A) and moves the rises without adding one [C] (Proposition 3.62.9). Second, for $p = 5$ a breaker at $N$, which the second rise of $W_5$ needs, gives a monomial of $a_{10}$ that drops the multiplicity at the first step of the next cycle (Lemma 3.62.10 and Proposition 3.62.11) [P], under a hypothesis (NC) of no cancellation. We call this the *breaker squeeze*. For $W_5$ and the $890$ germs of Proposition 3.61.7 the computer confirms it, and the four branches of $W_5$ end with two rises at $\mathbb F_5$-rational points [C] (Proposition 3.62.13).

The results come from research note 118, the task R1 of tamnd/singularity#362, and from its referee check, research note 118a, the task R4 of the same issue. The check read each proof line by line, and it repeated the computations with its own program, written from the definitions. It found the proofs correct and gave nine fixes. Most of them limit the scope of the computed claims. This section applies all nine fixes (see the Status).

### Motivation

Theorem 3.44.6 gives two rises for $p = 3$, and Proposition 3.61.1 gives two rises for $p = 5$. A germ with three rises is not known for any $p$. Remark 3.56.12 shows that a bound on the rises must use an invariant of the germ that is finer than its slope data. The echo of Proposition 3.51.14 is such a finer datum: one coefficient of $a_6$ at the next start. Section 3.51 left open whether other terms can cancel it. If they can, a third rise could follow on the same route, possibly at a point that is not rational, since Section 3.61 shows that branches with two rises pass through such points. So the first question of this section is the coefficient $\gamma$ as a polynomial in $\lambda$, $\lambda'$ and the coefficients of the germ, and its zeros over the fields $\mathbb F_{3^k}$. The second question is whether the design of $W_5$ can run a third stage. The answer to both is negative on the routes that we study, and the reason is different in the two cases.

### Setting

We keep the setting of Sections 3.44, 3.51 and 3.61. So $p$ is an odd prime, $k$ is a perfect field of characteristic $p$, $R = k[[x_0, x_1, x_2]]$, $f = z^{2p} + \sum_i a_i z^{2p-i}$, $E \subseteq \{0, 1, 2\}$, the slopes are $\delta$, $\mu_k$ and $\delta(\mathbb 1_S)$, and $\omega = \delta - \sum_{k \in E} \mu_k$. Rule 61.9' is Definition 4.4.5 of Volume 7, quoted in the Setting of Section 3.51. A triple $(e_0, e_1, e_2)$ is the monomial $y^e$ in the coordinates of the point in question, $|e| = e_0 + e_1 + e_2$, and $[g]_e$ is the coefficient of $y^e$ in $g$. We write $[g]_{274}$ for $[g]_{(2,7,4)}$ when each entry has one digit. For a translation $z \mapsto z + t$ we use the formula $a_i^{(t)} = \sum_r \binom{2p-i+r}{r} a_{i-r} t^r$ of the Setting of Section 3.44. For $p = 3$ the binomials give
$$a_3^{(t)} = a_3 + a_2 t + a_1 t^2 + 2t^3, \quad a_4^{(t)} = a_4 + a_1 t^3, \quad a_5^{(t)} = a_5 + 2a_4 t + a_2 t^3 + 2a_1 t^4, \quad a_6^{(t)} = \sum_{r=0}^{6} a_{6-r} t^r,$$
since $\binom31 \equiv \binom42 \equiv \binom64 \equiv 0$, $\binom53 \equiv 1$, and $\binom{1+r}{r} \equiv 1, 2, 0, 1, 2, 0 \pmod 3$ for $r = 0, \dots, 5$.

At a point after a blowup, $b_i$ is the coefficient of the strict transform in the chart coordinate $z'$, before the translation of the preparation, and $a_i$ is the coefficient after it. A *$\lambda$-point* is the point $y_1' = 0$, $y_2' = \lambda$, $z' = 0$ of the chart of $y_0$ over the blowup of a point. There a monomial $x^e$ of $a_i$ goes to $\sum_r \binom{e_2}{r} \lambda^{e_2 - r} (|e| - i, e_1, r)$ in $b_i$, and the term $r$ is the *piece* $r$ of $x^e$, as in Definition 3.51.1 (3).

The computations are exact. They use three programs. The two programs of note 118 are independent of each other: the first one uses the library of note 117, and the second one imports only the second program of note 117. The program of note 118a is a third method, written from the definitions with the library of note 117a. It imports no program of note 118. A tag [C, $n$ methods] means that $n$ of these programs give the same data. The random scans of Proposition 3.62.6 have one method each, and the two scans use different samples.

**Definition 3.62.1 (the route for $p = 3$, and its hypotheses).** Let $p = 3$. The *route* is the W cycle of Definition 3.51.1 (2) done twice, and then one more $\lambda$-point. It goes through these points:

- $\xi_0$, the first start;
- $N_1$, the $\lambda$-point of $\xi_0$ (step (a) of the first cycle);
- $\xi_1$, the end of the first cycle (steps (b), (c) and (d));
- $N_2$, the $\lambda'$-point of $\xi_1$;
- $\xi_2$, the end of the second cycle;
- $N_3$, the $\lambda''$-point of $\xi_2$.

Here $\lambda, \lambda', \lambda'' \in k^*$. The rises of $W$, $V$ and $U$ (Theorem 3.44.6 and Theorem 3.51.13) are $\xi_0 \to N_1$ and $\xi_1 \to N_2$, and a third rise on the route would be $\xi_2 \to N_3$. The hypotheses are the following.

1. *(H)* on a cycle is Definition 3.51.2 (1): the coordinate after the translation of (a) is simultaneously prepared at the $\lambda$-point, and its transforms are simultaneously prepared at the three next points. Then the map (3.51.1) of Lemma 3.51.3, $f \mapsto (|f| - 2i,\ f_1,\ |f| + f_1 + f_2 - 3i)$, takes the monomials of $a_i$ at the $\lambda$-point to the monomials of $a_i$ at the end of the cycle, with the same coefficients. Its inverse is $(A, B, C) \mapsto (2A - C + i,\ B,\ C - A - B + i)$, with $|f| = A + 2i$.
2. *(T)* The translation of the preparation at $N_1$ is $z' \mapsto z' + t_1$ with $t_1 = s\, y_0 y_1$, $s \in k$, and the one at $N_2$ is $z' \mapsto z' + t_2$ with $t_2 = s'\, y_0 y_1$, $s' \in k$. So $a_i = b_i^{(t_1)}$ at $N_1$ and $a_i = b_i^{(t_2)}$ at $N_2$. The case $s' = 0$ means that the preparation at $N_2$ is trivial.
3. *(A)* At $\xi_0$, $E = \{0, 2\}$, and every monomial $x^e$ of $a_i$ in the simultaneously prepared coordinate has $e_0 \ge \frac i5$ and $e_2 \ge \frac i2$. So $\mu_0(\xi_0) \ge \frac15$ and $\mu_2(\xi_0) \ge \frac12$.

The statements below list the value $\delta(N_1) = \frac73$ as a separate hypothesis. We put $\gamma_2 = [a_6]_{770}$ at $N_2$, the coefficient of $y_0^7 y_1^7$ after the translation, and $\pi = [a_5]_{660}$ at $N_1$, after the translation. [P]

The names of the points are those of note 118. The table gives the names of Section 3.51 and of note 114.

| this section | $\xi_0$ | $N_1$ | | | $\xi_1$ | $N_2$ | | | $\xi_2$ | $N_3$ |
|---|---|---|---|---|---|---|---|---|---|---|
| Section 3.51 and note 114 | $\xi_0$ | $N$ | $N_0$ | $N_1$ | $N_2$ | $N_3$ | $N_4$ | $N_5$ | $R$ | a $\lambda$-point of $R$ |

So $\gamma_2$ is the coefficient $\gamma$ of Proposition 3.51.14 (1), applied at the start $N_2$ of Section 3.51. Two remarks on the notation. First, the hypothesis (T) is not the formula (T) of the Setting of Sections 3.44 and 3.51, which is a translation formula. Second, the sign. Proposition 3.51.14 writes the translation at its $\lambda$-point as $z' \mapsto z' - \varphi$ with $\varphi = c\, y_0 y_1$, and it takes the coefficients of $f(z' - \varphi)$. Here we take the coefficients of $f(z' + t_2)$. So $\varphi = -t_2$, that is, $c = -s'$, and the term $-c\,[a_5]_{660}$ of Proposition 3.51.14 (1) is $s'[b_5]_{660}$ here.

In Proposition 3.51.14 (1) the start has $a_1 = a_4 = 0$, and $\gamma$ has four terms. Without this condition the same expansion of $a_6^{(t_2)}$ has six terms, one for each $b_j$ with $1 \le j \le 6$. Lemma 3.62.2 shows that three of them are always $0$ on the route, and Lemma 3.62.3 shows that (A) kills two more.

### The echo identity for p = 3

**Lemma 3.62.2 (the support lemma).** Let $p = 3$, assume (H) on the first cycle and $\delta(N_1) = \frac73$, and let $1 \le i \le 6$. Then
$$[b_i]_{(i+1,\, i+1,\, 0)}(N_2) = \sum_A \lambda'^{\,i - A}\, [a_i]_{(A,\, i+1,\, i - A)}(\xi_1),$$
and the monomial $(A, i + 1, i - A)$ can occur in $a_i$ at $\xi_1$ only if $\frac i3 \le A \le \frac{i - 1}2$. Then it is the image of the monomial $(3A, i + 1, i - 2A - 1)$ of $a_i$ at $N_1$, with the same coefficient. The only cases are $(i, A) = (3, 1)$, $(5, 2)$ and $(6, 2)$. So $[b_1]_{220} = [b_2]_{330} = [b_4]_{550} = 0$ at $N_2$, and
$$[b_3]_{440} = \lambda'^2 [a_3]_{142}(\xi_1), \quad [b_5]_{660} = \lambda'^3 [a_5]_{263}(\xi_1), \quad [b_6]_{770} = \lambda'^4 [a_6]_{274}(\xi_1),$$
$$[a_3]_{142}(\xi_1) = [a_3]_{340}(N_1), \quad [a_5]_{263}(\xi_1) = [a_5]_{660}(N_1), \quad [a_6]_{274}(\xi_1) = [a_6]_{671}(N_1).$$
[P]

*Proof.* The piece $r$ of $x^e$ is a multiple of $(|e| - i, e_1, r)$. It is $(i + 1, i + 1, 0)$ if and only if $r = 0$, $e_1 = i + 1$ and $|e| = 2i + 1$, that is, $e = (A, i + 1, i - A)$ for some $A$. The coefficient of the piece $0$ is $\lambda'^{e_2} = \lambda'^{i - A}$. This gives the sum. By (H) the monomials of $a_i$ at $\xi_1$ are the images of the monomials of $a_i$ at $N_1$ under the injective map (3.51.1), with the same coefficients. The inverse map sends $(A, i + 1, i - A)$ to $f = (3A,\ i + 1,\ i - 2A - 1)$, with $|f| = A + 2i$. Now $f_2 \ge 0$ gives $A \le \frac{i - 1}2$. The coordinate at $N_1$ is simultaneously prepared by (H), so every monomial of $a_i$ there has $|f| \ge \delta(N_1)\, i = \frac73 i$, and this gives $A \ge \frac i3$. For $i = 1, 2, 4$ the interval $[\frac i3, \frac{i - 1}2]$ contains no integer. For $i = 3$ it contains only $1$, for $i = 5$ only $2$, and for $i = 6$ only $2$. The preimages are $(3, 4, 0)$, $(6, 6, 0)$ and $(6, 7, 1)$. $\square$

**Lemma 3.62.3 (the first rise kills two terms).** Let $p = 3$ and $\lambda \ne 0$. Assume (A), assume (T) at $N_1$, assume that the coordinate after the translation $t_1$ is simultaneously prepared at $N_1$, and assume $\delta(N_1) = \frac73$. Then $[a_3]_{340}(N_1) = 0$ and $[a_6]_{671}(N_1) = 0$. So, if also (H) holds on the first cycle, $[a_3]_{142}(\xi_1) = [a_6]_{274}(\xi_1) = 0$. [P]

*Proof.* By (A) a monomial $x^e$ of $a_i$ at $\xi_0$ has $e_0 \ge \lceil \frac i5 \rceil$ and $e_2 \ge \lceil \frac i2 \rceil$. A monomial $(k, m, r)$ of $b_i$ at $N_1$ comes only from the piece $r$ of monomials $x^e$ with $|e| = k + i$ and $e_1 = m$, so with $e_0 + e_2 = k + i - m$.

(1) By the formula of the Setting, $a_3 = b_3 + b_2 t_1 + b_1 t_1^2 + 2t_1^3$ at $N_1$. Since $t_1^3 = s^3 (3, 3, 0)$, the monomial $(3, 4, 0)$ of $a_3$ needs $(3, 4, 0)$ in $b_3$, $(2, 3, 0)$ in $b_2$ or $(1, 2, 0)$ in $b_1$. These need $e_0 + e_2 = 2$ with $e_0 \ge 1$ and $e_2 \ge 2$, or $e_0 + e_2 = 1$ with $e_0, e_2 \ge 1$, or $e_0 + e_2 = 0$ with $e_0, e_2 \ge 1$. All three are impossible.

(2) By the formula of the Setting, $a_6 = \sum_r b_{6-r} t_1^r$, so $[a_6]_{671} = \sum_r s^r [b_{6-r}]_{(6-r,\, 7-r,\, 1)}$. For $r = 0$, the monomial $(6, 7, 1)$ of $b_6$ needs $e_1 = 7$, $e_0 + e_2 = 5$, $e_0 \ge 2$ and $e_2 \ge 3$, so $e = (2, 7, 3)$, and its piece $1$ has the coefficient $\binom31 \lambda^2 = 0$. For $r = 1$, the monomial $(5, 6, 1)$ of $b_5$ needs $e_0 + e_2 = 4$, $e_0 \ge 1$ and $e_2 \ge 3$, so $e = (1, 6, 3)$, and again $\binom31 = 0$. For $r = 2$, the monomial $(4, 5, 1)$ of $b_4$ needs $e_0 + e_2 = 3$, $e_0 \ge 1$ and $e_2 \ge 2$, so $e = (1, 5, 2)$. Its piece $1$ has the coefficient $2\lambda \ne 0$, so we must show that $[a_4]_{152}(\xi_0) = 0$. The piece $0$ of $(1, 5, 2)$ is $\lambda^2 (4, 5, 0)$ in $b_4$, and $(1, 5, 2)$ is the only monomial of $a_4$ whose piece $0$ is $(4, 5, 0)$. By the Setting, $a_4 = b_4 + b_1 t_1^3$, and $(1, 2, 0)$ is not in $b_1$ by (1). So $[a_4]_{450}(N_1) = \lambda^2 [a_4]_{152}(\xi_0)$. But $|(4, 5, 0)| = 9 < \frac73 \cdot 4$, and the coordinate at $N_1$ is prepared with $\delta(N_1) = \frac73$, so this coefficient is $0$. So $[a_4]_{152}(\xi_0) = 0$. For $r = 3, 4, 5$, the monomials $(3, 4, 1)$ of $b_3$, $(2, 3, 1)$ of $b_2$ and $(1, 2, 1)$ of $b_1$ need $e_0 + e_2 = 2, 1, 0$, which is impossible as in (1). The term $r = 6$ is $s^6 (6, 6, 0)$. The last claim follows from Lemma 3.62.2. $\square$

**Theorem 3.62.4 (the echo identity).** Let $p = 3$, $\lambda, \lambda' \ne 0$, assume (H) on the first cycle, assume (T) at $N_2$, and assume $\delta(N_1) = \frac73$.

1. (The three-term formula.) With all coefficients at $\xi_1$,
$$\gamma_2 = \lambda'^4 [a_6]_{274} + s'\lambda'^3 [a_5]_{263} + s'^3 \lambda'^2 [a_3]_{142}.$$
2. (The identity.) If also (A) and (T) at $N_1$ hold, then
$$\gamma_2 = s'\lambda'^3\pi, \qquad \pi = [a_5]_{660}(N_1) = [a_5]_{263}(\xi_1).$$

[P]

*Proof.* (1) By the Setting, $a_6 = \sum_r b_{6-r} t_2^r$ at $N_2$, with $t_2 = s'(1, 1, 0)$. The term $r = 6$ is $s'^6 (6, 6, 0)$. So $\gamma_2 = \sum_{r=0}^{5} s'^r [b_{6-r}]_{(7-r,\, 7-r,\, 0)}$. By Lemma 3.62.2 the terms $r = 2, 4, 5$, with $b_4$, $b_2$ and $b_1$, are $0$, and the terms $r = 0, 1, 3$ are the three terms of the formula. (2) Lemma 3.62.3 gives $[a_6]_{274}(\xi_1) = [a_3]_{142}(\xi_1) = 0$, so the first and the last term of (1) are $0$. The equality $[a_5]_{263}(\xi_1) = [a_5]_{660}(N_1)$ is Lemma 3.62.2 with $i = 5$. $\square$

Part (1) does not use (A). It also covers $s' = 0$: then $\gamma_2 = [b_6]_{770} = \lambda'^4 [a_6]_{274}(\xi_1)$, and this is $0$ under (A) by Lemma 3.62.3. In the notation of Proposition 3.51.14 (1), where $c = -s'$, the identity says that the term $-c\,[a_5]_{660}$, the image of $P$, is the only term that is left. So under (H), (A), (T) and $\delta(N_1) = \frac73$ no other term can cancel it. This answers the question that Section 3.51 leaves open after Proposition 3.51.14 on this route: the cancellation that a third rise at a $\lambda$-point of $R$ needs is not possible under these hypotheses, unless $s'\pi = 0$.

**Remark 3.62.5 (the polynomial $\pi$).** Assume (A) and (T) at $N_1$, and $\lambda \ne 0$. With all coefficients at $\xi_0$,
$$\pi = \lambda^4 [a_5]_{164} + \lambda^3 [a_5]_{263} + 2s\lambda^2\big(\lambda [a_4]_{153} + [a_4]_{252}\big) + s^3 \lambda [a_2]_{131}.$$
For $W$, $V$ and $U$ only $P = x_0 x_1^6 x_2^4$ contributes, and $\pi = \lambda^4 \ne 0$. For $P' = x_0 x_1^6 x_2^3 (x_2 - x_0)$ in the place of $P$, $\pi = \lambda^4 - \lambda^3 = \lambda^3(\lambda - 1)$, which is $0$ at $\lambda = 1$. So $\pi$ can have zeros in $\lambda$, and over an extension field it can have zeros that are not rational. [P]

*Proof.* By the Setting, $a_5 = b_5 + 2b_4 t_1 + b_2 t_1^3 + 2b_1 t_1^4$ at $N_1$. So $\pi$ is the sum of $[b_5]_{660}$, $2s[b_4]_{550}$, $s^3[b_2]_{330}$ and $2s^4[b_1]_{220}$. Each of these monomials has the last entry $0$, so it comes from the pieces $0$ of monomials $x^e$ with $e_1 = 6, 5, 3, 2$ and $|e| = 11, 9, 5, 3$. Under (A) these are $(1, 6, 4)$ and $(2, 6, 3)$ in $a_5$, $(1, 5, 3)$ and $(2, 5, 2)$ in $a_4$, $(1, 3, 1)$ in $a_2$, and no monomial of $a_1$, since $e_0 + e_2 = 1$ is not possible with $e_0, e_2 \ge 1$. The piece $0$ of $x^e$ has the coefficient $\lambda^{e_2}$, and this gives the formula. For $W$, $V$ and $U$ the only one of these monomials is $P = (1, 6, 4)$, with the coefficient $1$. The polynomial $P'$ is $(1, 6, 4) - (2, 6, 3)$. $\square$

The coefficient $\pi$ is the coefficient of the piece $0$ of the image of $P$ at $N_1$, and $s'$ is the translation that removes the $F$-term at the second $\lambda$-point, after the $F$-return of Proposition 3.51.5.

**Proposition 3.62.6 (the identity on the computed branches).**

1. For $W$, $V$ and $U$ over $\mathbb F_q$, $q = 3, 9, 81$, every branch of the route that reaches $N_2$ satisfies (H) on the first cycle, (T), (A), $\delta(N_1) = \frac73$, $[b_1]_{220} = [b_2]_{330} = [b_4]_{550} = [b_3]_{440} = [b_6]_{770} = 0$ at $N_2$, $[b_5]_{660} = \lambda'^3\pi$, and $\gamma_2 = s'\lambda'^3\pi$. The value of $\pi$ is the same at $N_1$, at $\xi_1$ and in the formula of Remark 3.62.5. The table gives the branches with two rises. For $W$ all $(q - 1)^2$ branches reach $N_2$ and satisfy the identity ($4$, $64$ and $6400$), and the branches with two rises are those with $\lambda^5 = 1$. For $V$ and $U$ only $\lambda = 1$ reaches $N_2$.

| field | $W$ | $V$ | $U$ | failures | methods |
|---|---|---|---|---|---|
| $\mathbb F_3$ | $2$ | $2$ | $2$ | $0$ | three |
| $\mathbb F_9$ | $8$ | $8$ | $8$ | $0$ | three |
| $\mathbb F_{81}$ | $400$ | $80$ | $80$ | $0$ | two |

2. On all the branches of the table, $s' \ne 0$ and $\pi = \lambda^4 \ne 0$, so $\gamma_2 \ne 0$. For example, for $U$ over $\mathbb F_9 = \mathbb F_3(\theta)$, $\theta^2 = 2$, and $\lambda' = 1 + 2\theta$: $s' = 2\theta$, $\pi = 1$ and $\gamma_2 = 1 + 2\theta$. Over $\mathbb F_{81}$, $79$ of the $80$ branches of $V$ with two rises stop at the third point after $N_2$, where $\omega = \frac23$ and the rule takes $V(z, y_0, y_1)$. The branch $\lambda' = 1$ reaches $\xi_2$ with $(\delta, \mu, \omega) = (2, (\frac13, \frac12, \frac12), \frac76)$ and the echo $(2, 7, 3)$ in $a_6$ with the coefficient $1$.
3. (The random scans.) Add one to three random terms $c\, x^e (x_2 - x_0)^R$ to $a_i$ of $V$ or $U$, with $2 \le i \le 6$, $R \le 3$, $e_0 \ge \frac i5$, $e_2 + R \ge \frac i2$ and $|e| + R \ge 2i$, and follow the route with a random $\lambda$ with $\lambda^5 = 1$ and a random $\lambda'$. The tested hypotheses are (H) on the first cycle, (T) and $\delta(N_1) = \frac73$. The terms with $R > 0$ can break (A). The scan of note 118a, with $3000$ trials over $\mathbb F_3$ and $1500$ over $\mathbb F_9$, gives these classes.

| class | $\mathbb F_3$ | $\mathbb F_9$ |
|---|---|---|
| two rises, tested hypotheses, (A), $\pi \ne 0$, identity holds | $1532$ | $726$ |
| one rise, tested hypotheses, (A), identity holds | $102$ | $45$ |
| one rise, tested hypotheses, not (A), identity holds | $305$ | $153$ |
| one rise, tested hypotheses, not (A), identity fails | $3$ | $2$ |
| no rise, tested hypotheses, not (A), identity holds | $24$ | $13$ |
| no translation at $N_2$ ($s' = 0$), one or no rise | $83$ | $47$ |
| the branch stops before $N_2$ | $951$ | $514$ |

The three-term formula of Theorem 3.62.4 (1) holds on all $1966$ and $939$ branches with the tested hypotheses, the five failures of the identity included. Every branch with two rises satisfies (A), (T) with $s' \ne 0$, and $\pi \ne 0$. The scan of note 118, with $4000$ trials over $\mathbb F_3$ and $2000$ over $\mathbb F_9$, finds $1336$ and $656$ branches with two rises, all with the identity and $\pi \ne 0$, and $3$ and $1$ branches with $\pi = 0$, all with one rise. It meets no failure of the identity.
4. (The failures.) In each of the five failures (A) fails and $\omega(\xi_0) > \frac43$, so the first step is not a rise, and the branch has one rise. The smallest one is $V + x_0^2 x_1^7 x_2^2 (x_2 - x_0)$, with the new term in $a_6$, at $\lambda = 1$ and $\lambda' = 2$. Here (H) on the first cycle, (T) and $\delta(N_1) = \frac73$ hold, but $\mu_2(\xi_0) = \frac13$, so (A) fails. Then $[a_6]_{274}(\xi_1) = 1$, $\gamma_2 = 0$ and $s'\lambda'^3\pi = 2$. The same happens for $U$, and for the term $x_0 x_1^5 x_2 (x_2 - x_0)$ in $a_4$.

Items (1) and (2) are [C, three methods] over $\mathbb F_3$ and $\mathbb F_9$ and [C, two methods] over $\mathbb F_{81}$. Items (3) and (4) are [C, one method] for each scan.

So (A) is what makes the first term of the three-term formula $0$ (Lemma 3.62.3). The scan of note 118 did not meet a branch where this term is not $0$. Item (4) shows that a term that breaks (A) can cancel the echo, but then the first rise is lost. This is the shift of Proposition 3.62.9 on a single added term.

**Corollary 3.62.7 (the echo blocks the $\lambda''$-point).** Let $p = 3$ and $\lambda, \lambda' \ne 0$. Assume (H) on both cycles, (A), (T) and $\delta(N_1) = \frac73$. Assume the conditions of Proposition 3.51.14 (2) at $\xi_2$: $\delta(\xi_2) = 2$, $\mu_0(\xi_2) = \frac13$, and the coefficient of $y_0^6 y_1^7$ in the simultaneously prepared $a_6$ at the $\lambda''$-point $N_3$ is not $0$. If $s'\pi \ne 0$, then $a_6$ at $\xi_2$ contains $s'\lambda'^3\pi\, x_0^2 x_1^7 x_2^3$, $\mu_2(\xi_2) \le \frac12$, and the step $\xi_2 \to N_3$ is not a rise. [P]

*Proof.* By Theorem 3.62.4 (2), $\gamma_2 = s'\lambda'^3\pi \ne 0$. The proof of Proposition 3.51.14 (2) uses only two facts: that $\gamma$ is the coefficient of $y_0^7 y_1^7$ in $a_6$ at the $\lambda$-point after the translation, and (H) on the cycle from this $\lambda$-point. It does not use $a_1 = a_4 = 0$. So it applies with the start $\xi_1$, the $\lambda$-point $N_2$, the next start $\xi_2$ and $\gamma = \gamma_2$. $\square$

So, under the hypotheses of the corollary, a rise at $N_3$ needs $s' = 0$ or $\pi = 0$, since $\lambda' \ne 0$. The corollary excludes only a rise at $N_3$. It does not exclude a rise later on the branch, after $\xi_2$.

**Proposition 3.62.8 (zeros of the factors).** Over $\mathbb F_3$:

1. For $W$, $V$ and $U$, remove the monomial $(2, 6, 3)$ from $a_5$ at $\xi_1$, so that $\pi = 0$. Then $\mu_2(\xi_1) = \frac23$ instead of $\frac35$, $\omega(\xi_1) = 1$, and the rule takes the curve $V(z, y_0, y_1)$ at $\xi_1$. So the route stops at $\xi_1$, and there is no second rise.
2. Replace $P$ in $W$, $V$ and $U$ by $P' = x_0 x_1^6 x_2^3 (x_2 - x_0)$, with or without $G_1$. For $\lambda = 1$, $\pi = 0$ and every branch has one rise. For $\lambda = 2$, $\pi = 2$, and only $W$ with $G_1$ has two rises.

[C, three methods]

3. In the random scan of note 118 the $3 + 1$ branches with $\pi = 0$ that satisfy the tested hypotheses have one rise. In the random scan of note 118a the $83 + 47 = 130$ branches with $s' = 0$ have at most one rise. [C, one method each]

The reason in the examples: the image $(2, 6, 3)$ of $P$ at $\xi_1$ is the monomial that gives $\mu_2(\xi_1) = \frac35 < \frac23$, and without it the curve $V(z, y_0, y_1)$ is the center at $\xi_1$. The only computed zero of $\pi$ is $\lambda = 1$ for $P'$, which is a rational point. No zero of $\pi$ or of $s'$ at a point that is not rational was computed, and over $\mathbb F_{81}$ none occurs on the $560$ branches with two rises of Proposition 3.62.6.

*The question of the extension fields.* We can now say what is proved about the zeros of $\gamma_2$ over $\mathbb F_{3^k}$, which was the first lead of note 118. The tags are as follows.

- Corollary 3.62.7 is proved [P].
- Under (H), (A), (T) and $\delta(N_1) = \frac73$, the identity holds over every perfect field of characteristic $3$, and the factor $\lambda'^3$ has no zero. So an extension field can help only through a zero of $s'$ or of $\pi$ [P].
- In the computed cases such a zero removes the second rise (Proposition 3.62.8) [C].
- In general it is open whether a branch with two rises can have $s'\pi = 0$ [O].

We do not claim that this lead is closed. The computed cases are over $\mathbb F_3$ for $\pi = 0$, in one family and in four branches of a random scan, and in one random scan per field for $s' = 0$.

**Proposition 3.62.9 (sharpness, and the shift).** Over $\mathbb F_3$ and $\mathbb F_9$:

1. Let $U_1$ be the germ $U$ at $\xi_1$, after the first cycle with $\lambda = 1$, plus $2 y_0^2 y_1^7 y_2^4$ in $a_6$. With $\lambda' = 1$, $\gamma_2 = 0$. The branch from $\xi_1$ has $\omega = \frac{16}{15}, \frac43, \frac43, \frac{19}{15}, \frac{16}{15}$ at $\xi_1, N_2, \dots, \xi_2$, so $\xi_1 \to N_2$ is a rise. At $\xi_2$, $\delta = 2$, $\mu = (\frac13, \frac16, \frac35)$, $\omega = \frac{16}{15}$, and the center is the point. The point $\xi_2$ has $13$ children of multiplicity $6$ over $\mathbb F_3$ and $91$ over $\mathbb F_9$. Over $\mathbb F_3$ two of them rise, the $\lambda''$-points with $\lambda'' = 1$ and $\lambda'' = 2$. Over $\mathbb F_9$ all eight $\lambda''$-points rise. Each rising child has $\delta = \frac{13}6$, $\mu = (1, \frac16, 0)$ and $\omega = \frac76 > \frac{16}{15}$. So $U_1$ has two rises on one branch, the second and the third step of the route that rise. With the coefficient $1$ in the place of $2$, or with the other $\lambda'$, $\gamma_2 \ne 0$ or the branch ends. The same change in $V$ gives $\gamma_2 = 0$ but no rise at $\xi_2$: the largest $\omega$ of the children is $1$, since the breaker of $U$ at $\xi_2$ is missing. In $W$ the branch ends.
2. (The pull-back.) Under the first cycle with $\lambda = 1$, the term $x_0^4 x_1^7 (x_2 - x_0)$ of $a_6$ at $\xi_0$ goes to $(6, 7, 1)$ at $N_1$ and to $(2, 7, 4)$ at $\xi_1$. Let $U^* = U + 2 x_0^4 x_1^7 (x_2 - x_0)$, with the new term in $a_6$. Its monomial $x_0^5 x_1^7$ has $e_2 = 0$, so (A) fails: $\mu_2(\xi_0) = 0$ and $\omega(\xi_0) = \frac95$. The branch $\lambda = \lambda' = 1$ has $\omega = \frac95, \frac43, \frac43, \frac{19}{15}, \frac{16}{15}, \frac43, \frac43, \frac{19}{15}, \frac{16}{15}$ at $\xi_0, \dots, \xi_2$, and then $\frac76$ at the rising children of $\xi_2$, which are the same as in (1). The first step is not a rise. So $U^*$ has two rises, at $\xi_1 \to N_2$ and at $\xi_2 \to N_3$, and not three. With the coefficient $1$ in the place of $2$, $\omega(\xi_2) = \frac76$, the largest $\omega$ of the $13$ children of $\xi_2$ is $\frac76$, and there is no rise at $\xi_2$.

[C, three methods]

3. (The preparation.) At the nine points of the branch of $U^*$ in (2) and at its rising children, no translation raises one of the seven values. The second program of note 118 tries $438$ random translations at each of ten points. The program of note 118a tries $1666$ translations at each of eleven points: the $83$ monomials of degree $1$ to $6$ with each nonzero coefficient, and $1500$ random sums of $2$ or $3$ such terms. As a control, at $N_1$ before the preparation one single monomial raises $\delta$. [C, two methods]

So the identity is sharp: a term $(2, 7, 4)$ at $\xi_1$ cancels the echo. But Lemma 3.62.3 says that (A) forbids this term at $\xi_1$, and its pull-back to $\xi_0$ breaks (A) and loses the first rise. The cancellation moves the rises, and it does not add one. So for $p = 3$ the route gives at most two rises in every computed case.

### The breaker squeeze for p = 5

Now $p = 5$, and we use the names of Section 3.61. Note that the names $N_1$, $N_2$ and $N_3$ there do not mean the points of Definition 3.62.1. The branch of Proposition 3.61.1 is $\xi_0 \to N \to N_0 \to N_1 \to N_2 \to N_3$, by the steps (a) to (e), then the $\lambda'$-point $N_4$ of $N_3$, and the divisorial step $V(z, y_0)$ to $N_5$. The translation at $N$ is $z' \mapsto z' + s\, y_0 y_1$ with $s^5 = -\lambda^4$ (Proposition 3.61.4), so $s \ne 0$. The design of a third stage repeats the cycle of Section 3.61 from $N_5$: (c') the origin of the chart of $y_0$ over the blowup of $N_5$, (d') the origin of the chart of $y_2$, (e') the origin of the chart of $y_0$, and then a third $\lambda$-point. This is the *design route*. The mechanism of Section 3.61 needs the multiplicity $10$ at each point of it.

A *breaker* is a monomial $y^f$ of $a_i$ at $N$, in the coordinate after the translation (the coefficient $b_i^{(c)}$ of Section 3.61), with
$$S := |f| + 2f_1 + f_2 < \tfrac{22}5\, i.$$
This is the inequality of Lemma 3.61.5, so a breaker breaks the curve $V(z, y_1, y_2)$ at $N_2$ and at $N_3$ under the hypotheses of that lemma.

**Lemma 3.62.10 (the step (c')).**

1. Let $f = z^{10} + \sum_i a_i z^{10-i}$ at a point with coordinates $y_0, y_1, y_2$. The strict transform at the origin of the chart of $y_0$ over the blowup of the point, with $z' = 0$, has the multiplicity $10$ if and only if $v_{(1,2,2)}(a_i) \ge 2i$ for $1 \le i \le 10$, where $v_{(1,2,2)}(y^e) = e_0 + 2e_1 + 2e_2$.
2. Let $p = 5$. Assume that the steps (b), (c), (d) and (e) and the divisorial step from $N_4$ to $N_5$ need no translation, and let the translation at $N_4$ be any $c'$. A monomial $y^f$ of $a_i$ at $N$ goes to $(2|f| + 2f_1 + f_2 - 6i,\ f_1,\ |f| + f_1 + f_2 - 3i)$ at $N_3$. Its piece $0$ at $N_4$, before the translation, is a nonzero multiple of $(3|f| + 4f_1 + 2f_2 - 10i,\ f_1,\ 0)$, and after the divisorial step it is $(3|f| + 4f_1 + 2f_2 - 11i,\ f_1,\ 0)$ at $N_5$. Its $(1,2,2)$-value is $3S - f_2 - 11i$, so it satisfies the condition of (1) if and only if $3S - f_2 \ge 13i$.

[P]

*Proof.* (1) The blowup is $y_1 = y_0 y_1'$, $y_2 = y_0 y_2'$ and $z = y_0 z'$. So $a_i$ becomes $a_i(y_0, y_0 y_1', y_0 y_2') / y_0^i$, and $y^e$ goes to $y_0^{|e| - i} y_1'^{e_1} y_2'^{e_2}$, of order $e_0 + 2e_1 + 2e_2 - i$. The map on monomials is injective, so there is no cancellation. The multiplicity is $10$ if and only if each new $a_i$ has an order of at least $i$.

(2) Lemma 3.61.2 gives the image at $N_3$. Its degree is $3|f| + 4f_1 + 2f_2 - 9i$. The piece $0$ at the $\lambda'$-point subtracts $i$ from the degree, puts it into the first entry, and sets the last entry to $0$. Its coefficient is a power of $\lambda'$ times the coefficient at $N_3$. The divisorial step subtracts $i$ from the first entry. Then the $(1,2,2)$-value is $(3|f| + 4f_1 + 2f_2 - 11i) + 2f_1 = 3S - f_2 - 11i$. $\square$

In the coordinates of $N_3$ the condition of (1) at $N_5$ is $v_{(1,3,3)}(a_i) \ge 4i$ in the coordinates $(x_0, x_1, x_2 - \lambda' x_0)$. In the coordinates $(x_0, x_1, x_2)$ this is the $(1,3,1)$-value, unless the $(1,3,1)$-initial form of $a_i$ vanishes on $x_2 = \lambda' x_0$. A translation $c'$ at $N_4$ with $v_{(1,2,2)}(c') \ge 3$, such as $s' y_0 y_1$, does not change the condition. Indeed, the condition at $N_4$ is $v_{(1,2,2)}(a_j) \ge 3j$ for all $j$, and if it holds, every term $a_{i-r} c'^r$ has a value of at least $3(i - r) + 3r = 3i$. The converse also holds, since the translation is invertible.

We use one more hypothesis. Let $y^f$ be a breaker of $a_i$ at $N$, and let $y^{f'}$ with $f' = f + (10 - i)(1, 1, 0)$ be its cross term in $a_{10}$ (Proposition 3.62.11 (2)). The hypothesis *(NC)* of no cancellation says: the monomial $y^{f'}$ has a nonzero coefficient in $a_{10}$ at $N$, and its piece $0$ has a nonzero coefficient in $a_{10}$ at $N_5$. That is, no other monomial of $a_{10}$ at $N$, and no term of the translation at $N_4$, goes to the same monomial with the opposite coefficient.

**Proposition 3.62.11 (the breaker squeeze).** Let $p = 5$, and assume the hypotheses of Lemma 3.62.10 (2).

1. If $y^f$ is a breaker of $a_{10}$ at $N$, its piece $0$ at $N_5$ has $v_{(1,2,2)} \le 19$.
2. If $y^f$ is a breaker of $a_i$ at $N$, $1 \le i \le 10$, then for some $j \le i$ the term $b_j c^{10-j}$ of $a_{10}$ has the binomial coefficient $1$ and contains $s^{10-j}\, y^{f'}$ times the coefficient of a monomial of $b_j$, with $f' = f + (10 - i)(1, 1, 0)$. The monomial $y^{f'}$ is a breaker of $a_{10}$.
3. So, under (NC), every breaker at $N$ makes the step (c') of the design route drop the multiplicity. For $i < 10$ the breaker $y^f$ of $a_i$ itself passes the test of Lemma 3.62.10 (2) only if $(i, S, f_2)$ is one of $(3, 13, 0)$, $(6, 26, 0)$, $(8, 35, 0)$, $(8, 35, 1)$ and $(9, 39, 0)$, but its cross term in $a_{10}$ does not pass it.

[P]

*Proof.* (1) Since $S < 44$ and $S$ is an integer, $S \le 43$ and $3S - f_2 \le 129 < 130$. By Lemma 3.62.10 (2) the value is $3S - f_2 - 110 \le 19$.

(2) The monomial $y^f$ has a nonzero coefficient in $a_i = \sum_r \binom{10-i+r}{r} b_{i-r} c^r$, with $c = s\, y_0 y_1$. So some $b_j$, with $j = i - r$, has a monomial $y^g$ with $g + r(1, 1, 0) = f$. By the formula of the Setting, $a_{10} = \sum_r \binom rr b_{10-r} c^r$, so $b_j c^{10-j}$ occurs with the coefficient $1$, and it contains $s^{10-j} y^{g + (10-j)(1,1,0)} = s^{10-j} y^{f'}$. The new monomial has $S' = S + 4(10 - i) < \frac{22}5 i + 40 - 4i = 40 + \frac25 i \le 44$.

(3) By (1), (2), (NC) and Lemma 3.62.10 (1), $a_{10}$ at $N_5$ has a monomial with the $(1,2,2)$-value at most $19 < 20$. For $i < 10$, by Lemma 3.62.10 (2) the breaker passes the test if and only if $3S - f_2 \ge 13i$, and $S \le \lceil \frac{22}5 i \rceil - 1$. Then $3S \ge 13i$ holds only for $i = 3$ with $S = 13$, $i = 6$ with $S = 26$, $i = 8$ with $S = 35$, and $i = 9$ with $S = 39$, and $f_2 \le 3S - 13i$ gives the list. $\square$

The proposition is about the design route only. Other routes from $N_5$ are studied only by computation, for the $\mathbb F_5$-rational children and to depth $2$ (Proposition 3.62.13 (1)) [C].

(NC) is a real hypothesis, and it does not follow from the others. On the branch of $W_5$ the monomial $(10, 10, 0)$ of $a_{10}$ at $N$ gets the terms of $b_{10}$, $b_5 c^5$ and $c^{10}$. The last one is the case $j = 0$ of the proof of (2), with $S = 40 < 44$. These terms cancel, since otherwise $\delta(N) \le 2$, and $\delta(N) = \frac{11}5$ (Proposition 3.61.1). So cancellations among the terms $b_j c^{10-j}$ do happen on this branch. The case $j = 0$ gives only $f = (i, i, 0)$ with $\binom{10}{i} \not\equiv 0 \pmod 5$, that is, $i \in \{5, 10\}$, and the preparation removes these monomials, so they are not breakers. For $W_5$ and the germs of Proposition 3.61.7, (NC) and the hypotheses of Lemma 3.62.10 (2) are [C] (Proposition 3.62.13).

*The family $B = x_0^\beta x_2^5$.* Replace the breaker term $B = x_0^{27} x_2^5$ of $W_5$ by $x_0^\beta x_2^5$, in $a_6$. Its pieces at $N$ are $(\beta - 1, 0, r)$ with $r \in \{0, 5\}$, and its cross terms are $(\beta - 1 + k, k, 0)$ in $a_{6+k}$, $0 \le k \le 4$, with the coefficients $\binom4k s^k \lambda^5$, which are not $0$. The cross term in $a_{6+k}$ has $S = \beta - 1 + 4k$, so it is a breaker if and only if $\beta - 1 + 4k < \frac{22}5(6 + k)$. So the piece $(\beta - 1, 0, 0)$ of $a_6$ is a breaker only for $\beta \le 27$. For $\beta = 28$ the breakers are the cross terms $(\beta + 1, 2, 0)$ in $a_8$, $(\beta + 2, 3, 0)$ in $a_9$ and $(\beta + 3, 4, 0)$ in $a_{10}$. The tests $3S - f_2 - 13i$ of Lemma 3.62.10 (2) for the cross terms in $a_6, \dots, a_{10}$ are $3\beta - 81$, $3\beta - 82$, $3\beta - 83$, $3\beta - 84$ and $3\beta - 85$. So the term in $a_{10}$ is the binding one. A breaker needs $\beta \le 28$, and the step (c') needs $3\beta \ge 85$, that is, $\beta \ge 29$. The squeeze is exact. For $\beta = 27$ the cross term $Bc^4$ is $(30, 4, 0)$ in $a_{10}$, with $S = 42$, and its image at $N_5$ is $y_0^8 y_1^4$, of the value $16$. So the test is $16 - 20 = -4$.

**Remark 3.62.12 (without a breaker).** Proposition 3.61.6 (5) shows by computation that without a breaker the rule takes the curve $V(z, y_1, y_2)$ at $N_2$. A part of this has a proof. At every point with a simultaneously prepared coordinate, $\delta(\mathbb 1_{12}) \le \delta - \mu_0$. Indeed, let $y^e$ be a monomial of $a_i$ with $|e| = \delta i$. Then $e_0 \ge \mu_0 i$, so $\delta(\mathbb 1_{12}) \le \frac{e_1 + e_2}i = \delta - \frac{e_0}i \le \delta - \mu_0$. Now assume the hypotheses of Lemma 3.61.5, and assume that no monomial of any $a_i$ at $N$ is a breaker. By Lemma 3.61.2 and its injectivity, every monomial of $a_i$ at $N_2$ is the image of a monomial at $N$, and the proof of Lemma 3.61.5 shows that its value for $\mathbb 1_{12}$, divided by $i$, is $\frac{S - 3i}{i} \ge \frac75$. So $\delta(\mathbb 1_{12}) \ge \frac75$ at $N_2$. The hypotheses of Lemma 3.61.5 include $\delta - \mu_0 = \frac75$ at $N_2$, so $\delta(\mathbb 1_{12}) = \frac75 = \delta - \mu_0$. As in the proof of Lemma 3.61.5, the curve $V(z, y_1, y_2)$ is then $\omega$-constant, and it is permissible, since $\frac75 \ge 1$. In the cases of Rule 61.9' quoted in the Setting of Section 3.51, the divisorial step takes a surface, and and, if $\omega > 0$ as on the branches of Proposition 3.61.1, the main step takes a center of the largest dimension. So the rule does not blow up the closed point at $N_2$, and the branch leaves the route of Proposition 3.61.1. [P] On the branches of Proposition 3.61.1 the value $\delta - \mu_0 = \frac75$ is computed [C]. That the rule takes this curve, and not another curve, is [C] (Proposition 3.61.6 (5)).

So the breaker is needed for the second rise, and by Proposition 3.62.11 it is also what stops the third stage on the design route. This is the breaker squeeze.

**Proposition 3.62.13 (the computations for $p = 5$).**

1. For $W_5$ with $\lambda = 1$ and each $\lambda' \in \mathbb F_5^*$, the point $N_5$ has $\delta = \frac65$, $\mu = (0, 0, 0)$ and $\omega = \frac65$, and the center is the point. The least value of $v_{(1,2,2)}(a_i) - 2i$ is $-4$, at $i = 10$, from the monomial $y_0^8 y_1^4$ with the coefficient $1$. The multiplicity at the origin of the chart of $y_0$ over $N_5$ is $6$. At $N_3$ the $(1,3,1)$-test $\min_i v_{(1,3,1)}(a_i) - 4i$ is $-4$, from $(16, 4, 8)$, and the $(1,3,3)$-test in $(x_0, x_1, x_2 - \lambda' x_0)$ is $-4$, from $(24, 4, 0)$. The only child of $N_5$ of multiplicity $10$ over $\mathbb F_5$, at all points of the exceptional plane and all $\nu$, is the origin of the chart of $y_2$. It has $\delta = \frac65$, $\mu = (0, 0, \frac15)$ and $\omega = 1$, and the rule takes the curve $V(z, y_0, y_1)$ there. Over this origin the blowup of the curve has no $\mathbb F_5$-rational point of multiplicity $10$. So each of the four branches of Proposition 3.61.1 ends there, with exactly two rises, in $\mathbb F_5$-rational points. For $\lambda = 2, 3, 4$ the branch has one rise, and the test at $N_5$ is still $-4$. [C, three methods]
2. Take the $890$ germs of Proposition 3.61.7, one of which is $W_5$, with $\lambda = 1$ and $\lambda' = 1, \dots, 4$. All $3560$ branches have two rises up to $N_5$, and the rule takes the point at $N_5$. The test of Lemma 3.62.10 (1) fails at $i = 10$ on every branch, with the value $-1$ on $1772$ branches, $-4$ on $1352$ and $-7$ on $436$. The tests at $N_3$ give the same values. So no branch reaches the point after (c') with the multiplicity $10$. The multiplicity there is $9$, $6$ and $3$ for the values $-1$, $-4$ and $-7$. The value $\omega(N_5)$ is $\frac65$ on $3000$ branches and $\frac{11}{10}$ on $560$. For a sample of the germs and all four $\lambda'$, all children of $N_5$ of multiplicity $10$ over $\mathbb F_5$ were computed, and none rises. Note 118 took $46$ germs (every twentieth, and $W_5$): the largest $\omega$ of the children is $1$ in $160$ cases and $\frac{11}{10}$ in $24$. Note 118a took $45$ germs: each $N_5$ has exactly one such child, and the largest $\omega$ is $1$ in $152$ cases and $\frac{11}{10}$ in $28$. These values are against $\omega(N_5) \in \{\frac65, \frac{11}{10}\}$, and each case with $\frac{11}{10}$ is a child of a point with $\omega(N_5) = \frac{11}{10}$. [C, two methods]
3. In the family $B = x_0^\beta x_2^5$ with $20 \le \beta \le 40$ and all $16$ pairs $(\lambda, \lambda')$, only $\beta = 27$ and $\beta = 28$, with $\lambda = 1$, give two rises, with the tests $-4$ and $-1$ at $N_5$ for every $\lambda'$. Every other case has one rise. For $\beta = 27, 28$ the failing $(1,3,1)$-initial forms at $N_3$ are the single monomials $(16, 4, 8)$ and $(18, 4, 9)$, and so are the $(1,3,3)$-forms, so they do not vanish on $x_2 = \lambda' x_0$. For $\beta = 25, 26$ the branch does not reach $N_5$, since the multiplicity drops after the divisorial step from $N_4$. At $N_3$ their forms are again single monomials, with the values $-10$ and $-7$. [C, two methods]

In (1) the first method follows the branch and computes the tree of Rule 61.9' below $N_5$, which is complete with $2$ nodes and has no rise. The second method of note 118 and the program of note 118a do their own blowup of the curve. Note 118a did not check the tree. The values of (3) are those of the squeeze: $3\beta - 85$ is $-4$ for $\beta = 27$ and $-1$ for $\beta = 28$.

So the shadow mechanism of $W_5$ cannot run a third stage on the design route, because the step (c') of the second stage fails. For $p = 3$ the obstruction is a missing cancellation at a $\lambda$-point. For $p = 5$ it is the breaker itself. We did not compute the analogue of $\gamma_2$ at a third $\lambda$-point for $p = 5$, since the branch does not reach one.

### The place on the map

The section belongs to the track M2 of Section 2.5, as Sections 3.44, 3.51, 3.56 and 3.61 do. The main statement of the track is Conjecture 4.4.6 of Volume 7 (node SG0000009T), which is open. The open entry of the track is the bound on the rises of Remark 3.30.21. The section adds two named obstructions to a third rise, the echo identity for $p = 3$ [P] and the breaker squeeze for $p = 5$ [P], each under hypotheses that are computed on the known germs [C]. It does not add a germ, and it does not change the status of Remark 3.30.21 or of Conjecture 4.4.6 of Volume 7. The new statements of this section have no nodes yet.

### What is open

1. The question of Remark 3.30.21: a bound on the number of rises on a branch [O]. A germ with three rises is not known, for any $p$.
2. A second rise with $s'\pi = 0$ [O]. We have no proof that the second rise needs $s' \ne 0$ and $\pi \ne 0$. In all computed cases it does (Proposition 3.62.8). Such a germ would avoid the echo of Corollary 3.62.7. No zero of $s'$ or $\pi$ at a point that is not rational was computed.
3. Branches where (H), (A) or (T) fails [O]. These hypotheses are computed on all branches with two rises that we found, but they are not proved to follow from two rises. A branch where one of them fails is not covered by Theorem 3.62.4 (2). If (A) fails, the three-term formula of Theorem 3.62.4 (1) still holds, and in the computed cases the first rise is lost (Propositions 3.62.6 (4) and 3.62.9). A first rise with $\delta(N_1) = \frac{13}6$, the other value of Section 3.51, changes the bounds of Lemma 3.62.2.
4. A rise after $\xi_2$ that is not at $N_3$, or a rise at $N_3$ when the conditions of Proposition 3.51.14 (2) at $\xi_2$ fail [O]. Corollary 3.62.7 does not exclude them.
5. For $p = 5$: a germ where (NC) fails for the breakers, for example over an extension field, so that the image of $b_j c^{10-j}$ at $N_5$ cancels [O]. A breaker that is not a monomial of the form of Lemma 3.61.5, or another way to avoid the curve $V(z, y_1, y_2)$ at $N_2$ and $N_3$ [O]. Routes other than the design route, beyond the $\mathbb F_5$-rational children of $N_5$ to depth $2$ [O].
6. Points that are not rational below $N_5$ of $W_5$, and the children of $\xi_2$ over $\mathbb F_{81}$ [O]. Neither note examined them.
7. The primes $p \ge 7$, other routes, and other choices of the free coordinates [O].
8. The computations have limits. The random scans of Proposition 3.62.6 (3) and (4) and Proposition 3.62.8 (3) have one method each, on different samples. It is not known why the scan of note 118 met no failure of the identity: its class sizes differ from those of note 118a, so its sampling is probably not the one that it describes. Note 118a did not check the tree below $N_5$ of Proposition 3.62.13 (1), the second program of note 118, or the proof of Proposition 3.51.14 (2), which Corollary 3.62.7 uses.

### Status

The results are new in research note 118, the task R1 of tamnd/singularity#362. Before this section was written, research note 118a, the task R4 of tamnd/singularity#362, checked note 118 line by line. It wrote its own program from the definitions, with the library of note 117a. It did not import or run the programs of note 118. It found every proof correct under its hypotheses, and it reproduced every computed number that it checked, with the differences of Fixes 1, 5 and 6. The results of note 118 are here as follows: 118.1 is Definition 3.62.1, Lemmas 118.2 and 118.3 are Lemmas 3.62.2 and 3.62.3, Theorem 118.4 is Theorem 3.62.4, Remark 118.4 is Remark 3.62.5, the checks of 118.4 are Proposition 3.62.6, Corollary 118.5 is Corollary 3.62.7, 118.6 is Proposition 3.62.8, 118.7 is Proposition 3.62.9, Lemma 118.8 is Lemma 3.62.10, Proposition 118.9 is Proposition 3.62.11, and 118.10 is Proposition 3.62.13. Proposition 114.10 of note 114 is Proposition 3.51.14. The proved statements are Lemmas 3.62.2, 3.62.3 and 3.62.10, Theorem 3.62.4, Remark 3.62.5, Corollary 3.62.7, Proposition 3.62.11 (under (NC)) and Remark 3.62.12 (under a computed value). The computed statements are Propositions 3.62.6, 3.62.8, 3.62.9 and 3.62.13, with the numbers of methods given there. The open items are in the list above. The check gave nine fixes, which this section applies. (1) Theorem 3.62.4 (1) states the three-term formula, which needs no (A), and part (2) gives the identity under (A). Proposition 3.62.6 (3) and (4) report the five failures of the identity when (A) fails, with the simplest example, and the text after it says that (A) is what makes the first term $0$. (2) Definition 3.62.1 (2) allows $s' = 0$, the trivial preparation at $N_2$, and the text after Theorem 3.62.4 treats it. Proposition 3.62.8 (3) gives the $130$ branches with $s' = 0$ of note 118a, all with at most one rise, and the text after it says that the only computed zero of $\pi$ is rational. (3) The section does not state that the first lead is closed. The tags are split after Proposition 3.62.8: Corollary 3.62.7 is [P], "only through a zero of $s'$ or $\pi$" is [P] under (H), (A), (T) and $\delta(N_1) = \frac73$, "such a zero removes the second rise" is [C], and the general case is [O]. The text after Corollary 3.62.7 says that it excludes only a rise at $N_3$. (4) Proposition 3.62.11 is stated for the design route, under (NC) and the hypotheses of Lemma 3.62.10 (2). The text after it shows that (NC) is a real hypothesis, by the cancellation at $(10, 10, 0)$, and says that other routes are [C] only for the $\mathbb F_5$-rational children, to depth $2$. Item 5 of the open list gives the rest. (5) The caption of the table of Proposition 3.62.6 (1) counts the branches with two rises, and says that for $W$ all $(q - 1)^2$ branches reach $N_2$ and satisfy the identity. (6) Proposition 3.62.13 (2) counts $890$ germs and $3560$ branches, with the value $-4$ on $1352$ branches, gives $\omega(N_5) = \frac{11}{10}$ on $560$ branches, and compares the children with $\omega(N_5) \in \{\frac65, \frac{11}{10}\}$. (7) Proposition 3.62.9 (1) names both rising children of $\xi_2$ over $\mathbb F_3$ and all eight over $\mathbb F_9$, and (2) says that the same holds for $U^*$. (8) The text on the family $B = x_0^\beta x_2^5$ after Proposition 3.62.11 names the breakers for $\beta = 28$, the cross terms in $a_8$, $a_9$ and $a_{10}$, and Remark 3.62.12 proves the part of "without a breaker" that follows from $\delta(\mathbb 1_{12}) \le \delta - \mu_0$. (9) Definition 3.62.1 keeps $\delta(N_1) = \frac73$ out of (A), and each statement lists it. The breaker is defined with $a_i$, after the translation. Proposition 3.62.11 assumes the hypotheses of Lemma 3.62.10 (2). The sign $c = -s'$ of Proposition 3.51.14 is stated once, after Definition 3.62.1. One more correction: note 118a says that $\pi = 1$ on all branches with two rises over $\mathbb F_{81}$, but its output gives $\pi = \lambda^4$, which is not $1$ for $W$ at a primitive fifth root of unity. Proposition 3.62.6 (2) writes $\pi = \lambda^4 \ne 0$. Following the list of what the handbook needs in note 118a, item 1 of the open list of Section 3.51 and item 5 of the open list of Section 3.61 point to this section. An outside expert has not yet read the result. Remark 3.30.21 stays open.

### Notes and references

The results are in research notes 118 and 118a, which continue Sections 3.44, 3.51, 3.56 and 3.61, Volume 7, Section 4.4, and research notes 114, 114a, 117 and 117a. The slopes $\delta$ and $\mu_k$ are slopes of the characteristic polyhedron of Hironaka, computed for monomial weights, and the solvable vertices are those that the preparation removes.

- [Hir67] H. Hironaka, Characteristic polyhedra of singularities, J. Math. Kyoto Univ. 7 (1967), 251-293. The polyhedron and its vertices, and the solvable vertices that the preparation removes.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. The use of the characteristic polyhedron for the invariants in dimension 3.

We do not know a published source for the echo identity or the breaker squeeze.
