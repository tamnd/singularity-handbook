---
title: Worked examples
nodes: []
sources: [Kuh-book, Kap42, Har, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Worked examples

This section computes the notions of Sections 7.1 to 7.5 by hand on explicit fields. It is written for a reader who has read those sections and wants to see each definition at work.

### Conventions

Throughout, $k$ is an algebraically closed field of characteristic $p > 0$. For a subgroup $G \subseteq \mathbb{R}$, $H_G = k((y^G))$ is the Hahn field of Lemma 6.10.1. Its elements are the series $\sum_\gamma a_\gamma y^\gamma$ with $a_\gamma \in k$ and well ordered support in $G$, and $\nu$ is the least exponent. The field $H_G$ is complete, its residue field is $k$, and the Frobenius map acts termwise: $(\sum_\gamma a_\gamma y^\gamma)^p = \sum_\gamma a_\gamma^py^{p\gamma}$ (Lemma 6.10.1, parts 1 to 3). For $m = 1$ we write $x = y$ and $H = H_{\mathbb{Q}}$, as in Section 7.2.

We write $P$ for the closure in $H$ of the perfect closure $k(x^{1/p^n} : n \ge 0)$ of $k(x)$, as in Example 7.2.6. By Lemma 6.10.1, part 4, with $S = \{1\}$, the field $P$ is the set of the series with support in $\mathbb{Z}[1/p]$ and with finitely many support points below each real bound. The field $P$ is perfect (Section 7.2, after Theorem 7.2.9).

For a rational complete field $\mathbb{F}$ of the analytic regime, $\mathcal{G}(\mathbb{F})$ is the set of the good elements of Section 7.4. Section 6.11 writes $\mathcal{S}$ for this set. The element under test is always called $c$, and $\operatorname{dist}(c, \mathbb{F}^p) = \sup_{b \in \mathbb{F}}\nu(c - b^p)$.

Several examples add *spectators*. These are new variables $x_j = y^{\tau_j}$ whose values are linearly independent over $\mathbb{Q}$ of the old values. Lemma 7.8.3 computes their effect on $s$, on $d$ and on the completion.

Each example names the result that it illustrates. The table is a guide.

| Statement | What it computes | It illustrates |
| --- | --- | --- |
| 7.8.1, 7.8.2 | key polynomials and a first chart of a wild field | Lemmas 7.5.16 to 7.5.18, Propositions 7.5.19 and 7.5.22 |
| 7.8.3 to 7.8.7 | $s$, $d$ and a $p$-basis of $\hat F$ for $m = 1, 2, 3$ | Lemma 7.2.3, Proposition 7.3.7, Corollaries 7.2.18 and 7.3.15 |
| 7.8.8, 7.8.9 | a field that is not rational, with $d \le m$, and its HR coordinates | Theorem 7.3.12, Lemma 7.5.7 |
| 7.8.10 to 7.8.12 | a good ring, HR and M for that field | Lemma 7.5.33, Proposition 7.5.34, Theorem 7.5.36, Corollary 7.5.39 |
| 7.8.13 to 7.8.17 | steps by a $p$-th root | Lemma 7.4.29, Propositions 7.4.28 and 7.4.30, Sections 6.12, 6.15, 6.16 and 6.22 |
| 7.8.18 to 7.8.22 | fields where a hypothesis fails | Definition 7.1.1, Corollary 7.5.23, Lemma 7.5.7 |

### The key polynomials of a wild field

The first example runs the construction of Proposition 7.5.19 by hand on the wild field of Example 7.2.6. Example 7.5.31 does the same for a tame field. The difference is one correction term.

**Example 7.8.1 (the first key polynomials of a wild field).** Let $u = \sum_{i \ge 1}x^{i - p^{-i}} \in H$ and $E = k(x, u)$, the field of Example 7.2.6. So $m = 1$, $\Gamma_E = \mathbb{Z}[1/p]$ and $(s, d) = (0, 0)$. We use Setting RF (Definition 7.5.9) with $u_1 = x$ and with $u$ in the role of $y$. To avoid a clash with the variable of $H$, we write the polynomials in a variable $Y$, and for $g \in k(x)[Y]$ we write $\nu(g)$ for $\nu(g(u))$. Then $\Gamma_0 = \mathbb{Z}$, and:

1. $Q_1 = Y$ has $\gamma_1 = 1 - 1/p$, $e_1 = p$, $\Gamma_1 = p^{-1}\mathbb{Z}$, $M_1 = x^{p-1}$ and $c_1 = 1$.
2. $Q_2 = Y^p - x^{p-1} - x^{2p-1}Y$ has $\gamma_2 = 2p + 1 - 1/p^2$, $e_2 = p$, $\Gamma_2 = p^{-2}\mathbb{Z}$ and $d_3 = p^2$. The correction term of Lemma 7.5.18 is $H_1 = -x^{2p-1}Y$, with $\nu(H_1) = 2p - 1/p$.
3. $M_2 = x^{2p^2 + p - 1}Y$ and $c_2 = -1$.
4. The sequence goes on forever, and $E$ is in case (A) of Proposition 7.5.19.

Status: elementary, from Example 7.2.6 and Lemmas 7.5.16 to 7.5.18. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* By Example 7.2.6, $E$ is in the Setting, so $u$ is transcendental over $k(x)$, and $(E, \nu)$ is in Setting RF with $\Gamma_0 = \mathbb{Z}\nu(x) = \mathbb{Z}$.

(1) The value $\nu(Y) = \nu(u) = 1 - 1/p$ lies in $S(1)$ and not in $\Gamma_0 = \mathbb{Z}$. By Lemma 7.5.17, part 2, for the empty sequence, $\gamma_1 = \max S(1) = 1 - 1/p$. Its order modulo $\mathbb{Z}$ is $p$, so $e_1 = p$, $\Gamma_1 = \mathbb{Z} + \mathbb{Z}(1 - 1/p) = p^{-1}\mathbb{Z}$ and $d_2 = p$. By Lemma 7.5.18 the box monomial $M_1$ with the value $e_1\gamma_1 = p - 1$ has no factor $Q_1$, so $M_1 = x^{p-1}$. The Frobenius map acts termwise, so

$$u^p = \sum_{i \ge 1}x^{pi - p^{1-i}} = x^{p-1} + x^{2p - 1/p} + x^{3p - 1/p^2} + \cdots.$$

So $u^p/x^{p-1}$ has the residue $1$, and $c_1 = 1$.

(2) The display gives $\nu(u^p - x^{p-1}) = 2p - 1/p$. This value lies in $\Gamma_1$, so the monic polynomial $Y^p - x^{p-1}$ of degree $d_2$ does not have the largest value in $S(p)$ (Lemma 7.5.17, part 1). We find the box monomial of level 1 with the value $2p - 1/p$ (Lemma 7.5.16, part 2). It is $x^aY^\alpha$ with $0 \le \alpha \le p - 1$ and $a + \alpha(1 - 1/p) = 2p - 1/p$. Modulo $\mathbb{Z}$ this gives $\alpha/p \equiv 1/p$, so $\alpha = 1$ and $a = 2p - 1$. The leading coefficient of $u^p - x^{p-1}$ is $1$, and so is the leading coefficient of $x^{2p-1}u$. So we subtract $x^{2p-1}Y$, as in the proof of Lemma 7.5.17, part 1. Now

$$x^{2p-1}u = \sum_{i \ge 1}x^{2p - 1 + i - p^{-i}} = x^{2p - 1/p} + x^{2p + 1 - 1/p^2} + x^{2p + 2 - 1/p^3} + \cdots,$$

$$Q_2(u) = \sum_{i \ge 3}x^{pi - p^{1-i}} - \sum_{i \ge 2}x^{2p - 1 + i - p^{-i}} = -x^{2p + 1 - 1/p^2} + x^{3p - 1/p^2} - x^{2p + 2 - 1/p^3} + \cdots.$$

The exponents in the first sum are at least $3p - 1/p^2$. The exponents in the second sum with $i \ge 3$ are at least $2p + 2 - 1/p^3$. Both bounds exceed $2p + 1 - 1/p^2$, because $p \ge 2$. So the term $-x^{2p + 1 - 1/p^2}$ does not cancel, and $\gamma_2 = \nu(Q_2) = 2p + 1 - 1/p^2$. This value is not in $\Gamma_1 = p^{-1}\mathbb{Z}$. By Lemma 7.5.17, part 2, $\gamma_2 = \max S(p)$. The order of $\gamma_2$ modulo $\Gamma_1$ is $p$, so $e_2 = p$, $\Gamma_2 = p^{-2}\mathbb{Z}$ and $d_3 = e_2d_2 = p^2$. Finally $H_1 = Q_2 - Q_1^{e_1} + c_1M_1 = -x^{2p-1}Y$, and $\nu(H_1) = 2p - 1/p > p - 1 = e_1\gamma_1$, as Lemma 7.5.18 says.

(3) We have $e_2\gamma_2 = 2p^2 + p - 1/p \in \Gamma_1$. By Lemma 7.5.18 the box monomial $M_2$ with this value has no factor $Q_2$. So $M_2 = x^aY^\alpha$ with $0 \le \alpha \le p - 1$ and $a + \alpha(1 - 1/p) = 2p^2 + p - 1/p$. As in part 2, $\alpha = 1$ and $a = 2p^2 + p - 1$. The leading term of $Q_2(u)^p$ is $(-1)^px^{2p^2 + p - 1/p}$, and the leading term of $M_2(u) = x^{2p^2 + p - 1}u$ is $x^{2p^2 + p - 1/p}$. So $c_2 = (-1)^p$. This is $-1$ in $k$ for each $p$, also for $p = 2$.

(4) $\Gamma_E = \mathbb{Z}[1/p]$ is not finitely generated. Proposition 7.5.22 gives an infinite admissible sequence. Corollary 7.5.23, part 1, gives the same conclusion from $s = 0 < 1 = m$. $\square$

In Example 7.5.31 the exponent $\ell$ is prime to $p$, the power $y^\ell$ has cross terms, and $H_1 = 0$. Here the power $u^p$ has no cross terms. Its second term is a shift of the first term of $u$, and its value lies in $\Gamma_1$. This is why $Q_2$ needs the correction term $-x^{2p-1}Y$. At the next level the corrections are longer. Exercise 1 shows that $Q_2^p - c_2M_2 + x^{2p^2 - p}Q_2$ takes the value $\sum_{i \ge 3}x^{p^2i - p^{2-i}}$ at $u$. Its value $3p^2 - 1/p$ lies in $\Gamma_1$, so $H_2$ has more terms.

**Example 7.8.2 (the first chart of the wild field).** Let $E$, $u$, $Q_2$ and $M_1$ be as in Example 7.8.1. Put

$$\xi = \frac xu, \qquad z = \frac{u^p}{x^{p-1}}, \qquad t = \frac{Q_2(u)}{M_1} = \frac{Q_2(u)}{x^{p-1}}, \qquad R = k[\xi, z]_{(\xi, z - 1)}.$$

1. $x = \xi^pz$, $u = \xi^{p-1}z$, $E = k(\xi, z)$, $\nu(\xi) = 1/p$ and $\nu(z - 1) = p + 1 - 1/p$.
2. $t = z - 1 - \xi^{p^2 + p - 1}z^{p+1}$, and $\nu(t) = p + 2 - 1/p^2$.
3. $R$ is a good ring of $E$ (Definition 7.5.32) with the parameters $(\xi, t)$.
4. In $R$ the element $u - x = \xi^{p-1} \cdot z(1 - \xi)$ is $\xi^{p-1}$ times a unit. The element $Q_2(u) = \xi^{p(p-1)}z^{p-1}t$ is not of the form $\xi^b$ times a unit.

Status: elementary, from Example 7.8.1. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* (1) We have $\xi^pz = x^pu^{-p} \cdot u^px^{1-p} = x$ and $\xi^{p-1}z = x^{p-1}u^{1-p} \cdot u^px^{1-p} = u$. So $E = k(x, u) \subseteq k(\xi, z) \subseteq E$. Next, $\nu(\xi) = 1 - (1 - 1/p) = 1/p$. The display for $u^p$ in Example 7.8.1 gives $z = 1 + x^{p + 1 - 1/p} + x^{2p + 1 - 1/p^2} + \cdots$, so $\nu(z - 1) = p + 1 - 1/p$.

(2) We have $Q_2(u)/x^{p-1} = u^p/x^{p-1} - 1 - x^pu = z - 1 - x^pu$, and $x^pu = \xi^{p^2}z^p \cdot \xi^{p-1}z$. The value is $\nu(t) = \gamma_2 - (p - 1) = p + 2 - 1/p^2$.

(3) The field $E = k(\xi, z)$ has the transcendence degree 2, so $\xi$ and $z$ are algebraically independent over $k$, and $k[\xi, z]$ is a polynomial ring. So $R$ is a regular local ring of dimension 2, essentially of finite type over $k$, with the fraction field $E$. Let $f \in k[\xi, z]$. Then $f - f(0, 1)$ lies in the ideal $(\xi, z - 1)$, and $\xi$ and $z - 1$ have positive values. If $f(0, 1) \ne 0$, then $\nu(f) = 0$. If $f(0, 1) = 0$, then $\nu(f) > 0$. So $\nu \ge 0$ on $R$, and $\nu > 0$ exactly on the maximal ideal: $\nu$ dominates $R$. By part 2, $t \equiv z - 1$ modulo $\xi R$, so $(\xi, t) = (\xi, z - 1)$ is a regular system of parameters. Its first entry has the value $1/p \ne 0$, which is linearly independent over $\mathbb{Q}$ as a family of one number. So $R$ is a good ring with the parameters $(\xi, t)$.

(4) The first formula is $\xi^{p-1}z - \xi^pz$, and $z(1 - \xi)$ has the residue $1$, so it is a unit of $R$. For the second, $Q_2(u) = x^{p-1}t = \xi^{p(p-1)}z^{p-1}t$. If it were $\xi^b v$ with a unit $v$, then $t$ would be $\xi^{b - p(p-1)}$ times a unit. This is false, because $(\xi, t)$ is a regular system of parameters, so $t \notin \xi R$ and $t$ is not a unit. $\square$

Part 3 and Proposition 7.5.34 give HR($E$) with the coordinates $(\xi, t)$. This is no news, since $E$ is rational, but it shows the mechanism: $z$ is the simple root with residue $1$ of $Z - 1 - \xi^{p^2 + p - 1}Z^{p+1} - t$ over $k(\xi, t)$, so $z \in k(\xi, t)^h$ by Hensel's lemma. The shape of the chart is that of Example 7.5.31, with $x = u/y$ and $z = y^\ell/u^{\ell-1}$ there. There $H_1 = 0$ and $t = z - 1$. Here $t$ differs from $z - 1$ by the image of $H_1/M_1 = -x^pu$, which lies in $\xi^{p^2 + p - 1}R$. We do not claim that $R$ is the chart of Proposition 7.5.27 for some set $W$. We checked its properties directly. Part 4 is the wild form of the remark at the end of Example 7.5.31: the degree bound of Proposition 7.5.29 matters, and $Q_2$ needs a chart of the next level.

### Wild fields of rational rank one, two and three

(to be written)

### A field that is not rational, with d at most m

(to be written)

### M and local uniformization from end to end

(to be written)

### Steps by a p-th root

(to be written)

### Where the hypotheses fail

(to be written)

### Exercises

(to be written)

### What this section does not prove

(to be written)

### Status

(to be written)

### Notes and references

(to be written)
