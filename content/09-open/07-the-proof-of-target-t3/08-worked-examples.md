---
title: Worked examples
nodes: []
sources: [Kuh-book, Kap42, Har, Mat, KK05]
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
| 7.8.18 to 7.8.21 | fields where a hypothesis fails | Definitions 7.1.1 and 7.1.2, Lemma 7.5.7, Corollary 7.5.23 |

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

Section 6.10 gives fields with $m = 1$ for all five possible pairs $(s, d)$, and Corollary 6.10.17 gives fields with $(s, d) = (m - 1, m + 1)$ for each $m$. Section 7.2 gives no field with $m \ge 2$ and $s < d \le m$. We now make wild fields with $m = 2$ and $m = 3$ from fields with $m = 1$, by adding spectators. The only tool is a computation of values in a Hahn field.

**Lemma 7.8.3 (spectators in a Hahn field).** Let $m \ge 2$, and let $1, \tau_2, \dots, \tau_m$ be real numbers that are linearly independent over $\mathbb{Q}$. Let $G = \mathbb{Q} + \mathbb{Q}\tau_2 + \dots + \mathbb{Q}\tau_m$, put $x_1 = y$ and $x_j = y^{\tau_j}$ in $H_G$ for $j \ge 2$, and write $x' = (x_2, \dots, x_m)$ and $x'^a = x_2^{a_2} \cdots x_m^{a_m}$ for $a \in \mathbb{Z}^{m-1}$. Let $F_0 \subseteq H_{\mathbb{Q}}$ be a field in the Setting with $m = 1$ and $x_1 \in F_0$, let $\hat F_0$ be its closure in $H_{\mathbb{Q}}$, and let $F = F_0(x')$, with the closure $\hat F$ in $H_G$.

1. For $f_a \in H_{\mathbb{Q}}$, with only finitely many $f_a \ne 0$, we have $\nu(\sum_af_ax'^a) = \min_a(\nu(f_a) + a \cdot \tau)$, where $a \cdot \tau = \sum_ja_j\tau_j$. So $x_2, \dots, x_m$ are algebraically independent over $H_{\mathbb{Q}}$.
2. $F$ is in the Setting with this $m$, $\Gamma_F = \Gamma_{F_0} \oplus \bigoplus_{j \ge 2}\mathbb{Z}\tau_j$, and $s(F) = s(F_0) + m - 1$.
3. $\hat F_0 \subseteq \hat F$, and the field $\hat F_0(x')$ is dense in $\hat F$.
4. $d(F) \le d(F_0) + m - 1$. For each $j \ge 2$ we have $x_j \notin \hat F^p(\hat F_0, x_i : i \ne j)$.
5. If $\hat F_0$ is perfect, then $x'$ is a $p$-basis of $\hat F$, and $(s(F), d(F)) = (m - 1, m - 1)$.
6. Assume that $\{b\}$ is a $p$-basis of $\hat F_0$, and that there are a dense subfield $E_0 \subseteq \hat F_0$ with $b \in E_0$, a real number $C_0$ and a derivation $\delta_0 \colon E_0 \to \hat F_0$ with $\delta_0b = 1$ and $\nu(\delta_0h) \ge \nu(h) - C_0$ for each $h \in E_0^\times$. Then $(b, x_2, \dots, x_m)$ is a $p$-basis of $\hat F$, and $d(F) = m$.

Status: a claim with a written proof, no check by a second person. New in this text.

This statement is not in Lean.

The idea. The supports of $f_ax'^a$ lie in the cosets $\mathbb{Q} + a \cdot \tau$ of $\mathbb{Q}$ in $G$, and these cosets are pairwise disjoint. So the spectators do not interact with $F_0$. The partial derivatives in the spectators, and the derivation of $F_0$ extended by $0$ on them, have bounded loss of value, and Lemma 6.10.6 turns them into the $p$-independence that we need.

*Proof.* (1) The support of $f_ax'^a$ lies in $\mathbb{Q} + a \cdot \tau$. Two such cosets for $a \ne a'$ are disjoint, because $1, \tau_2, \dots, \tau_m$ are linearly independent over $\mathbb{Q}$. So the supports of the nonzero terms are pairwise disjoint, and the least exponent of the sum is the least of the least exponents of the terms. If the sum is $0$, each $f_a$ is $0$. This holds for Laurent polynomials in $x'$, so in particular for polynomials.

(2) The valuation of $F$ is the restriction of the valuation of $H_G$. So it is trivial on $k$, of rank one, and its residue field lies between $k$ and the residue field $k$ of $H_G$. By part 1, $x'$ is algebraically independent over $F_0 \subseteq H_{\mathbb{Q}}$, so $\operatorname{trdeg}_kF = 2 + (m - 1) = m + 1$. Each element of $F$ is a quotient of two elements $\sum_af_ax'^a$ with $f_a \in F_0$. By part 1 their values lie in $\Gamma_{F_0} + \sum_j\mathbb{Z}\tau_j$, and the values $\tau_j = \nu(x_j)$ occur. The sum is direct, because $\Gamma_{F_0} \subseteq \mathbb{Q}$. So $\Gamma_F$ has the rational rank $1 + (m - 1) = m$, and $\Gamma_F/p\Gamma_F \cong \Gamma_{F_0}/p\Gamma_{F_0} \oplus \mathbb{F}_p^{m-1}$.

(3) The field $H_{\mathbb{Q}}$ is the subfield of $H_G$ of the series with support in $\mathbb{Q}$. A limit of such series has its support in $\mathbb{Q}$, so $H_{\mathbb{Q}}$ is closed in $H_G$, and $\hat F_0$ is also the closure of $F_0$ in $H_G$. So $\hat F_0 \subseteq \hat F$, and $F \subseteq \hat F_0(x') \subseteq \hat F$. So $\hat F_0(x')$ is dense in $\hat F$.

(4) Let $B_0$ be a $p$-basis of $\hat F_0$, with $d(F_0)$ elements. Put $E = \hat F_0(x')$. Then $\hat F_0 = \hat F_0^p(B_0) \subseteq E^p(B_0)$, so $E = E^p(B_0, x')$. By part 3 and Lemma 7.2.2, part 2, $\hat F = \hat F^p(B_0, x')$, and $d(F) \le d(F_0) + m - 1$.

For the second claim, fix $j \ge 2$. By part 1, $E$ is a rational function field over $\hat F_0$ in $x'$. Let $D_j = \partial/\partial x_j$ be the $\hat F_0$-linear derivation of $E$ with $D_jx_i = 1$ for $i = j$ and $0$ otherwise. For a Laurent polynomial $g = \sum_af_ax'^a$ with $f_a \in \hat F_0$, part 1 gives

$$\nu(D_jg) = \nu\Bigl(\sum_aa_jf_ax'^{a - \varepsilon_j}\Bigr) = \min_{a_j \ne 0 \text{ in } k}(\nu(f_a) + a \cdot \tau) - \tau_j \ge \nu(g) - \tau_j,$$

where $\varepsilon_j$ is the unit vector. For $h = g_1/g_2$ the quotient rule gives $\nu(D_jh) \ge \nu(g_1) + \nu(g_2) - \tau_j - 2\nu(g_2) = \nu(h) - \tau_j$. So Lemma 6.10.6 applies with $N = \hat F$, the dense subfield $E$ and $C = \tau_j$. The extension $\bar D_j$ is $0$ on $\hat F^p$, on $\hat F_0$ and on $x_i$ for $i \ne j$, and $\bar D_jx_j = 1$. By Lemma 6.10.6, part 3, $x_j \notin \hat F^p(\hat F_0, x_i : i \ne j)$.

(5) Here $B_0 = \emptyset$, so $\hat F = \hat F^p(x')$ by part 4. By the second claim of part 4, each step of the tower $\hat F^p \subseteq \hat F^p(x_2) \subseteq \dots \subseteq \hat F^p(x')$ has the degree $p$. So $x'$ is $p$-independent, it is a $p$-basis, and $d(F) = m - 1$. Lemma 7.2.3 gives $s(F_0) \le d(F_0) = 0$, so $s(F) = m - 1$ by part 2.

(6) Let $E' = E_0(x')$. Extend $\delta_0$ to a derivation $\delta \colon E' \to \hat F$ by $\delta(\sum_af_ax'^a) = \sum_a\delta_0(f_a)x'^a$ for $f_a \in E_0$ and by the quotient rule. This is well defined, because $x'$ is algebraically independent over $E_0$ (part 1), and $\delta x_j = 0$. Since $\delta_0(f_a) \in \hat F_0 \subseteq H_{\mathbb{Q}}$, part 1 gives

$$\nu(\delta g) = \min_a(\nu(\delta_0f_a) + a \cdot \tau) \ge \min_a(\nu(f_a) + a \cdot \tau) - C_0 = \nu(g) - C_0$$

for a Laurent polynomial $g$, and the quotient rule gives the same bound for each $h \in E'^\times$. The field $E'$ is dense in $\hat F$. Indeed, approximate the coefficients $f_a \in \hat F_0$ of an element of $\hat F_0[x'^{\pm 1}]$ by elements of $E_0$. Part 1 shows that the error tends to $0$. Quotients follow by the continuity of division, and part 3 does the rest. By Lemma 6.10.6 with $N = \hat F$, the derivation $\delta$ extends to $\bar\delta$, which is $0$ on $\hat F^p$ and on $x'$, with $\bar\delta b = 1$. So $b \notin \hat F^p(x')$. With part 4, each step of the tower $\hat F^p \subseteq \hat F^p(x_2) \subseteq \dots \subseteq \hat F^p(x') \subseteq \hat F^p(x', b)$ has the degree $p$. Part 4 with $B_0 = \{b\}$ gives $\hat F = \hat F^p(b, x')$. So $(b, x')$ is a $p$-basis, and $d(F) = m$. $\square$

**Example 7.8.4 (the pairs (0, 0), (1, 1) and (2, 2)).** Let $F_0 = k(x_1, u)$ with $u = \sum_{i \ge 1}x_1^{i - p^{-i}}$, the field of Example 7.2.6, and let $F = F_0(x_2, \dots, x_m)$ as in Lemma 7.8.3. For $m = 1$ put $F = F_0$.

1. $F = k(x_1, \dots, x_m, u)$ is a rational function field over $k$, in the Setting, with $\Gamma_F = \mathbb{Z}[1/p] \oplus \bigoplus_{j \ge 2}\mathbb{Z}\tau_j$.
2. $(s, d) = (m - 1, m - 1)$. This is $(0, 0)$, $(1, 1)$ and $(2, 2)$ for $m = 1, 2, 3$. So $F$ is wild.
3. $\{x_2, \dots, x_m\}$ is a $p$-basis of $\hat F$, and $\hat F \subseteq C_x$ for $x = (x_1, \dots, x_m)$.
4. $\hat F | F$ is not separable: $x_1^{1/p} \in \hat F$.

This illustrates Proposition 7.3.7 with $B = \{x_2, \dots, x_m\}$, Corollary 7.3.13 ($d = s$ gives HR) and Corollary 7.2.18, item 5.

Status: elementary, from Example 7.2.6 and Lemma 7.8.3. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* By Example 7.2.6, $F_0$ is in the Setting, $\Gamma_{F_0} = \mathbb{Z}[1/p]$ and $\hat F_0 = P$ is perfect. Lemma 7.8.3, parts 1, 2 and 5, gives parts 1 and 2 and the $p$-basis. The values $1, \tau_2, \dots, \tau_m$ of $x$ are linearly independent over $\mathbb{Q}$, and the subset $\{x_2, \dots, x_m\}$ of $x$ is a $p$-basis of $\hat F$. So Proposition 7.3.7 gives $\hat F \subseteq C_x$. For part 4, $x_1^{1/p} \in P \subseteq \hat F$, and $x_1^{1/p} \notin F$, because $x_1 \notin F^p$ in the rational function field $F$. An extension that contains a $p$-th root of an element outside $F^p$ is not separable. $\square$

HR($F$) is trivial here, because $F$ is rational. Corollary 7.3.13 still gives a nontrivial family: $x$ with the classes of $\nu(x_2), \dots, \nu(x_m)$ a basis of $\Gamma_F/p\Gamma_F$. Section 7.3 then moves $u$ to a new $t'$. Example 7.8.9 shows this step on a field that is not rational.

**Example 7.8.5 (the pairs (1, 2) and (2, 3): a field with s < d ≤ m for each m ≥ 2).** Let $F_0 = k(x_1, t)$ with $t = \sum_{i \ge 1}x_1^i\theta_i$, the field of Theorem 6.10.20, where $\theta_i$ are the elements of Lemma 6.10.18 with $x_1$ in place of $x$. Let $F = F_0(x_2, \dots, x_m)$ as in Lemma 7.8.3.

1. $F = k(x_1, \dots, x_m, t)$ is a rational function field, in the Setting, with $\Gamma_F = \mathbb{Z}[1/p] \oplus \bigoplus_{j \ge 2}\mathbb{Z}\tau_j$ and $s = m - 1$.
2. $x = (x_1, \dots, x_m)$ is a $p$-basis of $\hat F$, so $d = m$. For $m = 2$ the pair is $(1, 2)$, and for $m = 3$ it is $(2, 3)$.
3. $\hat F \subseteq C_x$, and $\hat F | F$ is not separable.
4. $x_1^{1/p} \notin \hat F$.

So for each $m \ge 2$ there is a field in the Setting with $s < d \le m$, and for $m \ge 3$ it is wild. This answers Question 6.10.28 with yes. By part 3 it also answers the first part of Question 6.6.13 with no for each $m \ge 2$: the family $x$ has values that are linearly independent over $\mathbb{Q}$, $F \subseteq C_x$, and $d = m \ne m - 1 = s$.

Status: a claim with a written proof, no check by a second person. New in this text. It rests on Theorem 6.10.20 and Lemma 6.10.19, with their status, and on Lemma 7.8.3.

This statement is not in Lean.

*Proof.* By Theorem 6.10.20, $F_0 \subseteq H$ is in the Setting with $m = 1$, $\Gamma_{F_0} = \mathbb{Z}[1/p]$, $s(F_0) = 0$, $\hat F_0 = \hat L$, and $\{x_1\}$ is a $p$-basis of $\hat F_0$. Lemma 7.8.3, parts 1 and 2, gives part 1. For part 2 we apply Lemma 7.8.3, part 6, with $b = x_1$, $E_0 = L$, $C_0 = 2$ and $\delta_0 = D$, the derivation of Lemma 6.10.19, part 3. It extends $d/dx_1$, so $Dx_1 = 1$, and $\nu(Dw) > \nu(w) - 2$ for $w \in L^\times$. The field $L$ is dense in $\hat L = \hat F_0$ by definition. So $(x_1, x_2, \dots, x_m)$ is a $p$-basis of $\hat F$, and $d = m$.

(3) The whole family $x$ is a $p$-basis of $\hat F$, and its values are linearly independent over $\mathbb{Q}$. Proposition 7.3.7 with $B = x$ gives $\hat F \subseteq C_x$. Corollary 7.2.18, item 5, gives that $\hat F | F$ is not separable, since $d \le m$.

(4) If $x_1^{1/p} \in \hat F$, then $x_1 \in \hat F^p$, which contradicts part 2. $\square$

Compare Examples 7.8.4 and 7.8.5. Both fields are rational, both have $s = m - 1$, and both have $\hat F \subseteq C_x$. In the first, $\hat F$ contains all $p$-power roots of $x_1$, and $x_1$ drops out of the $p$-basis. In the second, the derivation $D$ survives in the completion and keeps $x_1$ in the $p$-basis. So the value group and the inclusion $\hat F \subseteq C_x$ do not decide $d$. Already for $m = 1$ the extension $\hat F_0 | F_0$ is not separable (Theorem 6.10.20, part 3). We do not compute an explicit element of $\hat F$ that shows it.

**Example 7.8.6 (the pairs (1, 3) and (2, 4)).** Let $F = k(x_1, \dots, x_m, t)$ be the field of Corollary 6.10.17 with $m = 2$ or $m = 3$, with $\gamma_j = \tau_j$ for $j \ge 2$.

1. $\Gamma_F = \mathbb{Z}[1/p] \oplus \bigoplus_{j \ge 2}\mathbb{Z}\tau_j$, so $s = m - 1$, and $d = m + 1$. The pairs are $(1, 3)$ for $m = 2$ and $(2, 4)$ for $m = 3$.
2. $\hat F$ is a rational complete field of rational rank $m$ of the analytic regime, with the rational coordinate system $(t, x_1, \dots, x_m)$.
3. No $z \in F^m$ has $F \subseteq C_z$, and $\hat F | F$ is separable.
4. HR($F$) holds, and it is trivial.

This illustrates Corollary 7.3.15, Corollary 7.2.18 and Theorem 7.4.9, part 1. It shows that $d = m + 1$ does not prevent HR. It only takes away the method of Section 7.3.

Status: elementary, from Corollary 6.10.17, with its status. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* Part 1 is Corollary 6.10.17. The field $F$ is a rational function field in $t, x_1, \dots, x_m$, and it is dense in $\hat F$. The values $\nu(x_j)$ are linearly independent over $\mathbb{Q}$. So $(t, x)$ is a rational coordinate system (Definition 7.4.8), and the regime is analytic because $d = m + 1$. This is part 2. Part 3 is Corollary 7.3.15 and Corollary 7.2.18, items 1, 3 and 5. HR($F$) holds with $(x, t)$ itself. $\square$

**Remark 7.8.7 (the wild pairs that we know for m = 2 and m = 3).** For $m = 1$ all five pairs $(s, d)$ allowed by Lemma 7.2.3 occur (Section 6.10). For $m = 2$ the wild pairs allowed by Lemma 7.2.3 have $s \in \{0, 1\}$ and $s \le d \le 3$. For $m = 3$ they have $s \in \{0, 1, 2\}$ and $s \le d \le 4$. This table lists what we know.

| $m$ | pair $(s, d)$ | field | source |
| --- | --- | --- | --- |
| 2 | $(1, 1)$ | $k(x_1, x_2, u)$, $u$ of Example 7.2.6 | Example 7.8.4 |
| 2 | $(1, 2)$ | $k(x_1, x_2, t)$, $t$ of Theorem 6.10.20 | Example 7.8.5 |
| 2 | $(1, 3)$ | $k(x_1, x_2, t)$, $t$ of Corollary 6.10.17 | Example 7.8.6 |
| 2 | $(0, 3)$ | $k(x_1, x_2, T)$ of Section 6.22 | Proposition 6.22.16 |
| 3 | $(2, 2)$ | $k(x_1, x_2, x_3, u)$ | Example 7.8.4 |
| 3 | $(2, 3)$ | $k(x_1, x_2, x_3, t)$ | Example 7.8.5 |
| 3 | $(2, 4)$ | $k(x_1, x_2, x_3, t)$ | Example 7.8.6 |
| 3 | $(0, 4)$ | $k(x_1, x_2, x_3, T)$ of Section 6.22 | Proposition 6.22.16 |

For the field of Section 6.22, Proposition 6.22.16, parts 2, 4 and 5, gives $\Gamma_F = p\Gamma_F$ and $d = m + 1$ for the closure, and the rational field $k(x, T)$ is dense in it. So the rational field has $(s, d) = (0, m + 1)$. All fields in the table are rational, so HR holds for each of them. For $m = 2$ we give no field with the pairs $(0, 0)$, $(0, 1)$ or $(0, 2)$. For $m = 3$ we give none with $(0, d)$ for $d \le 3$ or with $(1, d)$ for any $d$. Exercise 2 gives the tame pair $(m, m)$.

Status: a summary of Examples 7.8.4 to 7.8.6 and of Proposition 6.22.16, with their status.

This statement is not in Lean.

### A field that is not rational, with d at most m

For a rational function field $k(x, t)$ in the Setting, HR holds with $(x, t)$ itself. So HR is a statement about fields that are not rational. We now build such a field with $m = 1$ and $d = 0$, and we compute the coordinates that Theorem 7.3.12 gives. The field is an Artin-Schreier extension of the field $E$ of Example 7.2.6.

**Example 7.8.8 (an Artin-Schreier extension that is not rational).** Let $q \ge 2$ be an integer prime to $p$, and put

$$w = \sum_{n \ge 1}x^{-q/p^n} \in H, \qquad F = E(w) = k(x, u, w),$$

where $E = k(x, u)$ is the field of Example 7.2.6. Give $F$ the valuation of $H$.

1. $w^p - w = x^{-q}$, and $w \notin P$. So $w \notin E$, and $[F : E] = p$.
2. $F$ is in the Setting with $m = 1$, and $\Gamma_F = \mathbb{Z}[1/p]$. So $F | E$ is immediate.
3. $\hat F = P(w)$. It is perfect, so $(s, d) = (0, 0)$.
4. $F$ does not embed in $E^h$ over $E$, respecting the valuations.
5. $F$ is not a rational function field over $k$.

Part 5 is not used in any proof below. It only shows that HR($F$) is not trivial.

Status: elementary, from Example 7.2.6 and Lemma 6.10.1. New in this text, with no check by a second person. Part 5 uses the theorem of Riemann and Roch [Har, Chapter IV, Section 1] and Lüroth's theorem [Har, Chapter IV, Section 2].

This statement is not in Lean.

*Proof.* (1) The support $\{-q/p^n : n \ge 1\}$ is an increasing sequence, so it is well ordered, and $w \in H$. The Frobenius map acts termwise, so $w^p = \sum_{n \ge 1}x^{-q/p^{n-1}} = x^{-q} + w$. The support of $w$ has infinitely many points below $0$. By the description of $P$ in the conventions, $w \notin P$. Since $E \subseteq P$, we get $w \notin E$. The roots of $X^p - X - x^{-q}$ are $w + i$ with $i \in \mathbb{F}_p$. If the polynomial had a monic factor of degree $r$ over $E$ with $0 < r < p$, the sum of its roots $rw + i'$ would lie in $E$, and $w \in E$. So the polynomial is irreducible over $E$, and $[F : E] = p$.

(2) The element $w$ is algebraic over $k(x)$, so $\operatorname{trdeg}_kF = 2$. The valuation is real, trivial on $k$, and the residue field is $k$, because $k \subseteq F \subseteq H$. The value group satisfies $\mathbb{Z}[1/p] = \Gamma_E \subseteq \Gamma_F$, with $e = [\Gamma_F : \Gamma_E] \le [F : E] = p$ by the fundamental inequality. If $e = p$, then $p\Gamma_F \subseteq \Gamma_E$, so $\Gamma_F \subseteq p^{-1}\mathbb{Z}[1/p] = \mathbb{Z}[1/p]$, and $e = 1$. So $e = 1$ in each case, and $\Gamma_F = \mathbb{Z}[1/p]$ has the rational rank $1$.

(3) The field $P(w)$ is finite over the complete field $P$, so it is complete (F1), and it contains $F$. So $\hat F \subseteq P(w)$. Conversely $\hat F \supseteq \hat E = P$ and $w \in \hat F$. So $\hat F = P(w)$. The extension $P(w) | P$ is separable, because $X^p - X - x^{-q}$ has the derivative $-1$. A finite separable extension of a perfect field is perfect. So $d = 0$, and $s \le d$ by Lemma 7.2.3, so $s = 0$.

(4) The field $P$ is complete, so it is henselian (F2), and $E^h$ embeds in $P$ over $E$ by (Hen1). An embedding of $F$ in $E^h$ over $E$ would send $w$ to a root of $X^p - X - x^{-q}$ in $P$. The roots in an algebraic closure of $H$ are the elements $w + i$ of $H$, and none of them lies in $P$, by part 1. So there is no such embedding.

(5) Put $z = x^{-1}$ and $K_1 = k(x, w) = k(z, w)$. Then $w^p - w = z^q$, and $u$ is transcendental over $K_1$, so $F = K_1(u)$. First, $K_1$ is not rational. The ring $k[z, W]/(W^p - W - z^q)$ is regular by the Jacobian criterion, since the partial derivative in $W$ is $-1$. So it is the integral closure of $k[z]$ in $K_1$. Over the place $z = \infty$ of $k(z)$, a place of $K_1$ with $v(z) < 0$ has $pv(w) = qv(z)$, and $p \nmid q$, so $p \mid v(z)$. So there is exactly one such place $P_\infty$, with $v_\infty(z) = -p$ and $v_\infty(w) = -q$. The elements $z^aw^b$ with $a \ge 0$ and $0 \le b \le p - 1$ are a basis of $k[z, w]$ over $k$, and they have the pole orders $pa + qb$ at $P_\infty$. These numbers are pairwise different, because $p \nmid q$. So each nonconstant function with poles only at $P_\infty$ has a pole order in $\{pa + qb\} \setminus \{0\}$, whose least element is $\min(p, q) \ge 2$. If $K_1$ had the genus $0$, the theorem of Riemann and Roch would give a function with a simple pole at $P_\infty$ and no other pole. So the genus is positive, and $K_1$ is not rational. Second, assume $F = k(s_1, s_2)$. Then $z$ and $w$ are rational functions of $s_1, s_2$, and $z$ is not constant. For a general line $s_1 = \alpha + \beta s$, $s_2 = \gamma + \delta s$ with $\alpha, \beta, \gamma, \delta \in k$, the restrictions $z(s)$ and $w(s)$ are defined, $z(s)$ is not constant, and $w(s)^p - w(s) = z(s)^q$. The map $k[z, w] \to k(s)$ is then injective, because its kernel is a prime ideal of a ring of dimension $1$, and a nonzero kernel would make $z(s)$ constant. So $K_1$ embeds in $k(s)$, and Lüroth's theorem gives that $K_1$ is rational. This contradicts the first step. $\square$

The value $q = 1$ is excluded for a reason. For $q = 1$ the curve $w^p - w = z$ is rational, with $K_1 = k(w)$, and then $F = k(w, u)$ is rational.

**Example 7.8.9 (the coordinates of Theorem 7.3.12).** Let $F = k(x, u, w)$ be as in Example 7.8.8, and let $\lambda \in k$. Put $t' = w + \lambda u$ and $E' = k(x, t')$.

1. $(x, u)$ is a $p$-basis of $F$, and $\hat F \subseteq C_x$. So Theorem 7.3.12 applies with $x$, $t = u$ and $a = w$.
2. Let $\lambda \ne 0$. Then $t'$ is transcendental over $k(x)$, $E'$ is dense in $F$, and $F = E'(v)$ with $v = \lambda u$ and
$$v^p - v = t'^p - t' - x^{-q}.$$
So $F | E'$ is an Artin-Schreier extension of degree $p$, and $F \subseteq E'^h$. HR($F$) holds with the coordinates $(x, t')$.
3. For $\lambda = 0$ the element $t' = w$ is algebraic over $k(x)$, and the conclusion fails. So the finite set of exceptions in Theorem 7.3.12 is $\{0\}$ here.

This illustrates Theorem 7.3.12, Proposition 7.3.7 with $B = \emptyset$, and Lemma 7.5.7.

Status: elementary, from Example 7.8.8. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* (1) The family $(x, u)$ is a $p$-basis of $E$ by (F3), so $E \subseteq E^p(x, u) \subseteq F^p(x, u)$. Also $w = w^p - x^{-q} \in F^p(x)$. So $F = F^p(x, u)$. Since $[F : F^p] = p^2$ for a function field of transcendence degree $2$ over the perfect field $k$, the pair $(x, u)$ is a $p$-basis, and $x$ is $p$-independent in $F$. The field $\hat F$ is perfect by Example 7.8.8, part 3, so Proposition 7.3.7 with $B = \emptyset$ gives $\hat F \subseteq C_x$. And $F = k(x, u, w)$.

(2) Density. From $w^p = w + x^{-q}$ we get, by induction on $N$,

$$w^{p^N} = w + \sum_{j=0}^{N-1}x^{-qp^j}, \qquad t' - t'^{p^N} + \sum_{j=0}^{N-1}x^{-qp^j} = \lambda u - \lambda^{p^N}u^{p^N}.$$

The left side lies in $E'$, and $\nu(u^{p^N}) = p^N(1 - 1/p) \to \infty$. So $\lambda u$ is a limit of elements of $E'$. Since $\lambda \ne 0$, $u$ lies in the closure of $E'$, and so does $w = t' - \lambda u$. The closure of $E'$ in $\hat F$ is a field that contains $x$, $u$ and $w$. So $E'$ is dense in $F$.

Transcendence. If $t'$ were algebraic over $k(x)$, then $k((x))(t')$ would be finite over the complete field $k((x))$, so complete by (F1), and it would contain the closure of $E'$, which contains $F$. Then $\Gamma_F = \mathbb{Z}[1/p]$ would contain $\mathbb{Z}$ with a finite index, by (F4). This is false. So $E'$ is a rational function field in $x$ and $t'$.

The equation. We have $t'^p - t' = (w^p - w) + \lambda^pu^p - \lambda u = x^{-q} + v^p - v$. So $v$ is a root of the separable polynomial $V^p - V - (t'^p - t' - x^{-q})$ over $E'$, and $w = t' - v$. So $F = E'(v)$. An Artin-Schreier polynomial is irreducible or splits into linear factors over $E'$. It does not split, because $F$ is not rational (Example 7.8.8, part 5) and $E'$ is. So $[F : E'] = p$. Lemma 7.5.7 gives $F \subseteq E'^h$, since $F | E'$ is separable and $E'$ is dense in $F$. The value $\nu(x) = 1$ is linearly independent over $\mathbb{Q}$, so HR($F$) holds with $(x, t')$.

(3) $w$ is a root of $X^p - X - x^{-q}$. $\square$

The same field is an Artin-Schreier extension of two rational subfields, $E = k(x, u)$ and $E' = k(x, w + \lambda u)$. Over $E$ the generator $w$ stays at a positive distance from $E$, because $w \notin P = \hat E$, and $F \not\subseteq E^h$. Over $E'$ the extension is immediate, $E'$ is dense, and $F \subseteq E'^h$. The step from $t = u$ to $t' = w + \lambda u$ is the step of Theorem 7.3.12 that adds the missing element $a = w$ to the coordinate. Exercise 10 asks to check that the proof of part 2 does not need part 5 of Example 7.8.8 if one only wants $F \subseteq E'^h$.

### M and local uniformization from end to end

We go on with the field $F = k(x, u, w)$ of Example 7.8.8. Theorem 7.5.36 says that M($F$), a good ring and HR($F$) are equivalent. We now go around this circle by hand. We start from the good ring $R$ of $E$ (Example 7.8.2), we lift it to a good ring of $F$ by the chart lemma, we read off HR($F$) from it, and we use it as a state for M.

**Example 7.8.10 (a good ring of F by the chart lemma).** Let $F$ be as in Example 7.8.8, and let $\xi$, $z$ and $R = k[\xi, z]_{(\xi, z - 1)}$ be as in Example 7.8.2. Put

$$v = \xi^qw, \qquad h(V) = V^p - \xi^{(p-1)q}V - z^{-q} \in R[V].$$

1. $\nu(v) = 0$, the residue of $v$ is $1$, and $h(v) = 0$.
2. Let $T = R[v]_{\mathfrak{p}}$ with $\mathfrak{p} = \mathfrak{m}_F \cap R[v]$. Then $T$ is a regular local ring of dimension $2$ with the regular system of parameters $(\xi, v - 1)$. It is essentially of finite type over $k$, dominated by $\nu$, with the fraction field $F$, and $R \subseteq T$.
3. $T$ is a good ring of $F$ with the parameters $(\xi, v - 1)$.
4. In $T$ we have $z^{-q} - 1 = (v - 1)^p - \xi^{(p-1)q}v$. So $z - 1 \in \mathfrak{m}_T^2$, and $(\xi, z - 1)$ is not a regular system of parameters of $T$.

This illustrates Lemma 7.5.33 with $d = 2$, $e = 1$, $c = 1$ and $n = 2$.

Status: elementary, from Examples 7.8.2 and 7.8.8 and Lemma 7.5.33. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* (1) We have $\nu(\xi) = 1/p$ and $\nu(w) = -q/p$, so $\nu(v) = 0$. Write $u = x^{1 - 1/p}(1 + \varepsilon)$ and $w = x^{-q/p}(1 + \varepsilon')$ with $\nu(\varepsilon), \nu(\varepsilon') > 0$. Then $\xi = x^{1/p}(1 + \varepsilon)^{-1}$, and $v = (1 + \varepsilon)^{-q}(1 + \varepsilon')$ has the residue $1$. Next, $x = \xi^pz$ gives $x^{-q} = \xi^{-pq}z^{-q}$, so

$$h(v) = \xi^{pq}w^p - \xi^{pq}w - z^{-q} = \xi^{pq}(w^p - w) - z^{-q} = \xi^{pq}x^{-q} - z^{-q} = 0.$$

(2) We check the data of Lemma 7.5.33 with $L = F$, $n = \operatorname{trdeg}_kF = 2$, the ring $R$ of dimension $d = 2$, and $e = 1$ element $v$ in the role of $\xi_1$, with the residue $\lambda_1 = 1$. The element $z$ has the residue $1$, so it is a unit of $R$, and $h \in R[V]$. We have $F = E(w) = E(v)$, so $T$ has the fraction field $F$. Let $\mathfrak{n} = (\xi, z - 1, V - 1) \subseteq R[V]$ and $P = R[V]_{\mathfrak{n}}$. Take $c = 1$, $h_1 = h$, and $g = (\xi, V - 1)$ in $\mathfrak{n}P$. Then $c + n = 3 = d + e$, and $h_1$ maps to $h(v) = 0$. It remains to show that $(h, \xi, V - 1)$ generates $\mathfrak{n}P$. Modulo $(\xi, V - 1)$ we have

$$h \equiv 1 - z^{-q} = z^{-q}(z - 1)(1 + z + \dots + z^{q-1}).$$

The factor $z^{-q}$ is a unit, and $1 + z + \dots + z^{q-1}$ has the residue $q$, which is not $0$ in $k$ because $p \nmid q$. So it is a unit of $P$, and $z - 1 \in (h, \xi, V - 1)$. So $(h, \xi, V - 1) = \mathfrak{n}P$. Lemma 7.5.33 gives part 2.

(3) The first parameter $\xi$ has the value $1/p \ne 0$. So $T$ is a good ring (Definition 7.5.32).

(4) The relation $h(v) = 0$ gives $z^{-q} = v^p - \xi^{(p-1)q}v$, and $v^p - 1 = (v - 1)^p$. Both $(v - 1)^p$ and $\xi^{(p-1)q}v$ lie in $\mathfrak{m}_T^2$, since $p \ge 2$ and $(p - 1)q \ge 2$. Also $z^{-q} - 1 = -z^{-q}(z - 1)(1 + z + \dots + z^{q-1})$ is $z - 1$ times a unit. So $z - 1 \in \mathfrak{m}_T^2$. $\square$

The choice of $g$ matters. With $g = (\xi, z - 1)$ the hypothesis of Lemma 7.5.33 fails: modulo $(\xi, z - 1)$ we get $h \equiv V^p - 1 = (V - 1)^p$, and the ideal $(\xi, z - 1, (V - 1)^p)$ does not contain $V - 1$. Part 4 says the same thing inside $T$. The old parameter $z - 1$ of $R$ is not a parameter of $T$. It is replaced by $v - 1$, whose $p$-th power is $z - 1$ up to a unit and a term in $\xi$.

**Example 7.8.11 (HR from the good ring).** Let $T$ be the good ring of Example 7.8.10, and let $E'' = k(\xi, v)$.

1. $\xi$ and $v$ are algebraically independent over $k$, and $F = E''(z)$ with
$$z^q = \rho, \qquad \rho = \frac{1}{v^p - \xi^{(p-1)q}v} \in E''.$$
2. $F \subseteq E''^h$. So HR($F$) holds with the coordinates $(\xi, v - 1)$.

This illustrates Proposition 7.5.34. It gives a second pair of HR coordinates of $F$, next to the pair $(x, w + \lambda u)$ of Example 7.8.9.

Status: elementary, from Example 7.8.10. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* (1) We have $x = \xi^pz$, $u = \xi^{p-1}z$ and $w = \xi^{-q}v$, so $F = k(\xi, z, v)$. The relation $h(v) = 0$ gives $z^{-q} = v^p - \xi^{(p-1)q}v$. So $z$ is algebraic over $k(\xi, v)$, and $\operatorname{trdeg}_kk(\xi, v) = 2$.

(2) The element $\rho$ has the value $0$ and the residue $1$, because $v$ has the residue $1$ and $\nu(\xi) > 0$. The polynomial $Z^q - \rho$ has coefficients in the valuation ring of $E''$, and its reduction $Z^q - 1$ has the simple root $1$, since $p \nmid q$. Take $E''^h$ inside $F^h$ (H1). Both valuation rings are henselian (H5). So $Z^q - \rho$ has exactly one root with the residue $1$ in $F^h$, and it lies in $E''^h$. The element $z \in F$ is such a root. So $z \in E''^h$, and $F = E''(z) \subseteq E''^h$. Since $\nu(\xi) = 1/p \ne 0$, HR($F$) holds with $(\xi, v - 1)$, and also with $(\xi, v)$. $\square$

The proof of Proposition 7.5.34 goes through étale algebras and the completion of $T$. Here the étale map is visible. The ring $B' = k[\xi, z, z^{-1}, v]$ of Example 7.8.12 contains $\rho = z^q$ and $\rho^{-1}$, it is generated over $k[\xi, v, \rho]$ by $z$, a root of $Z^q - \rho$, and the derivative $qz^{q-1}$ is a unit of $B'$.

**Example 7.8.12 (M and local uniformization for F).** Let $T$ be the good ring of Example 7.8.10, and let $D = \{\xi\}$.

1. $(T, D)$ is a state of $F$ (Definition 7.5.1).
2. The elements of $\Sigma = \{x, u, w, u - x\}$ are monomials of $(T, D)$:
$$x = \xi^p \cdot z, \qquad u = \xi^{p-1} \cdot z, \qquad w = \xi^{-q} \cdot v, \qquad u - x = \xi^{p-1} \cdot z(1 - \xi),$$
with the units $z$, $v$ and $z(1 - \xi)$ of $T$. The set $\Sigma$ is totally ordered by divisibility in $T$, in the order $w \mid u$, $u \mid u - x$, $u - x \mid u$, $u \mid x$.
3. Let $B' = k[\xi, z, z^{-1}, v]$. Then $B'$ is an affine model of $F/k$ with $x, u, u - x, v \in B' \subseteq \mathcal{O}_F$, and $B'_{\mathfrak{m}_F \cap B'} = T$ is regular.
4. M($F$) holds, and $\nu$ has local uniformization on $F$.
5. The element $z - 1$ is not a monomial of $(T, D)$.

This illustrates Theorem 7.5.36, Lemma 7.5.3 and Corollary 7.5.39.

Status: parts 1 to 3 and 5 are elementary, from Example 7.8.10. Part 4 is Theorem 7.5.36 and Corollary 7.5.39 applied to Example 7.8.9 or 7.8.11, and it has their status: it rests on Theorem 7.5.30 in case (a), with the inputs listed in Remark 7.5.40. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* (1) $T$ is a regular local ring, essentially of finite type over $k$, with the fraction field $F$ and dominated by $\nu$, and $\xi$ is a part of the regular system of parameters $(\xi, v - 1)$ (Example 7.8.10).

(2) The four formulas come from Examples 7.8.2 and 7.8.10. The elements $z$, $v$ and $z(1 - \xi)$ lie in $T$ and have the value $0$, so they are units by rule (U). Two monomials $\xi^a\cdot(\text{unit})$ and $\xi^b\cdot(\text{unit})$ satisfy: the first divides the second if and only if $a \le b$. The exponents are $p$, $p - 1$, $-q$ and $p - 1$. So $\Sigma$ is totally ordered by divisibility, and the order is the order of the values $1$, $1 - 1/p$, $-q/p$, $1 - 1/p$.

(3) The ring $B'$ is a finitely generated $k$-algebra with the fraction field $F$. Its generators have the values $1/p$, $0$, $0$ and $0$, so $B' \subseteq \mathcal{O}_F$. The ring $R[v]$ is a localization of $B'$, because $R = k[\xi, z]_{(\xi, z - 1)}$ and $z^{-1} \in R$. So $B'_{\mathfrak{m}_F \cap B'} = R[v]_{\mathfrak{p}} = T$, which is regular by Example 7.8.10.

(4) Example 7.8.9 or Example 7.8.11 gives HR($F$). Theorem 7.5.36 gives M($F$) and local uniformization. Corollary 7.5.39 gives local uniformization by the direct route, because $\Gamma_F = \mathbb{Z}[1/p]$ is not finitely generated.

(5) By Example 7.8.10, part 4, $z - 1$ is a unit times $(v - 1)^p - \xi^{(p-1)q}v$. If $z - 1 = \xi^a\varepsilon$ with a unit $\varepsilon$, then $a \ge 1$, because $\nu(z - 1) > 0$. Then $(v - 1)^p \in \xi T$. But $T/\xi T$ is a regular local ring of dimension $1$ with the parameter the class of $v - 1$, so $(v - 1)^p \notin \xi T$. $\square$

Part 3 is local uniformization for the finite set $\{x, u, u - x, v\}$, by hand: the center of $\nu$ on $\operatorname{Spec}B'$ is the point $\xi = 0$, $z = 1$, $v = 1$, and $B'$ is regular there. M($F$) asks for more. For each finite $\Sigma$ it asks for a later state in which $\Sigma$ becomes a set of monomials, totally ordered by divisibility. For $\Sigma = \{z - 1\}$ part 5 shows that the state $(T, D)$ is not enough. A later state exists by Theorem 7.5.36. Its construction goes through the key polynomials of $E'' = k(\xi, v)$ in case (A) and the toric charts of Proposition 7.5.29, and then up to $F$ by Lemma 7.5.5.

### Steps by a p-th root

Proposition 7.4.30 reduces each step by a $p$-th root to one question: is the element $c$ good? This subsection answers the question for explicit elements. The tools are Proposition 7.4.28, Lemma 7.4.29 and results of Sections 6.12, 6.15, 6.16 and 6.22. Each example decides single elements of a field. None of them decides (UP$_m$) for a field with $m \ge 3$.

**Example 7.8.13 (three steps over one field).** Let $m \ge 2$, and let $L = k(x_1, \dots, x_m, t)$ be the field of Corollary 6.10.17, with $\gamma_2 = \tau$ and $0 < \tau < 1/p$. So $t = \sum_{i \ge 1}c_ix_1^{-1/p^i}$ with a sequence $c$ that satisfies (G), and $c_1 \ne 0$ (Lemma 6.10.10, part 4). Let $\Gamma = \Gamma_L = \mathbb{Z}[1/p] \oplus \bigoplus_{j \ge 2}\mathbb{Z}\gamma_j$, and let $\mathbb{F} = \hat L$ be the closure of $L$ in $H_G$. Consider the three elements
$$g_1 = x_2(1 + x_1), \qquad g_2 = t, \qquad g_3 = x_1 + x_2^p.$$
1. $\nu(g_1 - b^p) \le \tau = \nu(g_1)$ for each $b \in \mathbb{F}$, so $\operatorname{dist}(g_1, \mathbb{F}^p) = \tau$ is attained at $b = 0$. The link $L \subseteq L(g_1^{1/p})$ is ramified, $g_1$ is good, and $L(g_1^{1/p})$ is a rational function field.
2. $g_2$ is good, and the link $L \subseteq L(g_2^{1/p})$ is immediate. Each value $\nu(g_2 - b^p)$ lies in $p\Gamma$, and $d(g_2) = 0$ is not attained.
3. $g_3$ is good, and the link $L \subseteq L(g_3^{1/p})$ is immediate. Each value $\nu(g_3 - b^p)$ lies in $p\Gamma$, and $d(g_3) = 2$ is not attained. The approximations $b = 0$, $b = x_2$ and $b = x_2 + c_1t^{-1}$ give the values $p\tau$, $1$, and at least $2 - 1/p$, with equality if $c_2 \ne 0$.
4. The family $(t^{-1}, x_1, \dots, x_m)$ is a positive rational coordinate system, so $x_1$ has the form of Proposition 6.12.7, and $\nu(x_1 - b^p) \in p\Gamma$ for each $b \in \mathbb{F}$.

This illustrates Lemma 7.4.29, parts 2 and 3, Proposition 7.4.30, parts 1 and 4, and Proposition 7.4.28, parts 3 and 4. For $m = 3$, part 4 answers the question at the end of Remark 6.12.8 with yes: the element $x_1$ comes from Proposition 6.12.7, and its distance to $\mathbb{F}^p$ is not attained.

Status: elementary, from Corollary 6.10.17, Theorem 6.10.15, Remark 6.16.5, Lemma 6.16.7, Proposition 7.4.28, parts 3 and 4, and Lemma 7.4.29, part 3, with their status. Part 1 does not use Proposition 7.4.28, part 5. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* By Corollary 6.10.17 and Example 7.8.6, $(t, x)$ is a rational coordinate system of $\mathbb{F}$, $d(L) = m + 1$, and HR($L$) holds. We have $p\Gamma = \mathbb{Z}[1/p] \oplus \bigoplus_{j \ge 2}p\mathbb{Z}\gamma_j$. So $\tau \notin p\Gamma$, and $p\tau$, $1$, $2 - 1/p$ and $-1/p$ lie in $p\Gamma$. By Remark 6.16.5, $\mathbb{F} = \mathbb{F}_1\langle x_2, \dots, x_m\rangle$, where $\mathbb{F}_1$ is the closure of $k(x_1, t)$. By Theorem 6.10.15, part 4, and the density of $k(x_1, t)$ in $\mathbb{F}_1$, we have $d_{\mathbb{F}_1}(x_1) = p \cdot 2/p = 2$ and $d_{\mathbb{F}_1}(t) = 0$. Lemma 6.16.7, part 3, with the index $a = 0$ gives $d(x_1) = 2$ and $d(t) = 0$ in $\mathbb{F}$.

(1) We have $\nu(1 + x_1) = 0$, so $\nu(g_1) = \tau$. For $b \in \mathbb{F}$ the value $\nu(b^p) = p\nu(b)$ lies in $p\Gamma$, so it is not $\tau$, and $\nu(g_1 - b^p) = \min(\tau, p\nu(b)) \le \tau$. This is the computation in the proof of Lemma 7.4.29, part 2. Let $\theta^p = g_1$. Then $\nu(\theta) = \tau/p \notin \Gamma$, so the link is ramified. Now $x_2 = \theta^p/(1 + x_1)$, so $L(\theta) = k(x_1, \theta, x_3, \dots, x_m, t)$. This field has the transcendence degree $m + 1$ and $m + 1$ generators, so the generators are algebraically independent. The values $1, \tau/p, \gamma_3, \dots, \gamma_m$ are linearly independent over $\mathbb{Q}$. By Proposition 7.4.30, part 1, $L(\theta)$ is in the Setting and its completion is $\mathbb{F}(\theta)$, in which $L(\theta)$ is dense. So $(t, x_1, \theta, x_3, \dots, x_m)$ is a rational coordinate system of $\mathbb{F}(\theta)$, and $g_1$ is good. This proof of goodness does not use Section 3.50, while the ramified case of Proposition 7.4.30, part 4, uses it in general.

(2) The coordinate $t$ is good by Proposition 7.4.28, part 4. The Frobenius map acts termwise and $k$ is perfect, so $\theta = t^{1/p} = \sum_ic_i^{1/p}x_1^{-1/p^{i+1}}$ is a series in $H_G$ with support in $\mathbb{Z}[1/p]$. The proof of Corollary 6.10.17 shows $\Gamma = \Delta$ for the group $\Delta$ of the subfield $H_\Delta$, and $\theta \in H_\Delta$. So the closure $\mathbb{F}(\theta)$ of $L(\theta)$ lies in $H_\Delta$, and its value group is $\Gamma$. The link is immediate. If $\nu(t - b^p) \notin p\Gamma$ for some $b \in \mathbb{F}$, then $\nu(\theta - b) = \nu(t - b^p)/p \notin \Gamma$, which is false. So each value lies in $p\Gamma$, and by Lemma 7.4.29, part 3, no $b$ attains the supremum $d(t) = 0$. For $b = 0$ the value is $\nu(t) = -1/p$. This is the immediate case of Proposition 7.4.30, part 4.

(3) We have $g_3 - x_1 = x_2^p$, so $\mathbb{F}^p(g_3) = \mathbb{F}^p(x_1)$, and $g_3$ is good by Proposition 7.4.28, parts 3 and 4. Also $d(g_3) = d(x_1) = 2$. The root is $g_3^{1/p} = y^{1/p} + x_2 \in H_\Delta$, so the argument of part 2 applies: the link is immediate, each value $\nu(g_3 - b^p)$ lies in $p\Gamma$, and the supremum is not attained. Now the three approximations. For $b = 0$ the two terms of $g_3$ have the values $1$ and $p\tau < 1$, so $\nu(g_3) = p\tau$. For $b = x_2$ we get $g_3 - b^p = x_1$, of value $1$. The leading term of $x_1$ is $y = (y^{1/p})^p$, but $y^{1/p} \notin \mathbb{F}$, because $x_1 \notin \mathbb{F}^p$. The element $c_1t^{-1}$ of $\mathbb{F}$ has the leading term $y^{1/p}$. For $b = x_2 + c_1t^{-1}$ we get
$$g_3 - b^p = x_1 - c_1^pt^{-p} = t^{-p}(x_1t^p - c_1^p), \qquad x_1t^p - c_1^p = \sum_{i \ge 2}c_i^px_1^{1 - 1/p^{i-1}},$$
because $t^p = \sum_{i \ge 1}c_i^px_1^{-1/p^{i-1}}$. The sum has a value at least $1 - 1/p$, with equality if $c_2 \ne 0$, and $\nu(t^{-p}) = 1$. So $\nu(g_3 - b^p) \ge 2 - 1/p$. All three values lie in $p\Gamma$ and below $d(g_3) = 2$.

(4) We have $k(t^{-1}, x) = k(t, x)$ and $\nu(t^{-1}) = 1/p > 0$, so the family is a positive rational coordinate system by Remark 6.12.5, part 2. The element $x_1$ is $\zeta^v$ with $v = (0, 1, 0, \dots, 0) \notin p\mathbb{Z}^{m+1}$ and $u = 1$. The root $x_1^{1/p} = y^{1/p}$ lies in $H_\Delta$, and the argument of part 2 gives $\nu(x_1 - b^p) \in p\Gamma$ for each $b$. For $m = 3$ the field $\mathbb{F}$ is the field of the example after Corollary 6.12.2. $\square$

The steps in part 3 follow the proof of Lemma 7.4.29, part 3: an element of $\mathbb{F}$ with the right leading term improves $b$. Exercise 5 gives the next step. No step reaches the distance $2$.

**Theorem 7.8.14 (the element X_1 + T^2 is good).** Let $m \ge 1$, let $\mathbb{F}$ be a rational complete field of rational rank $m$ of the analytic regime, and let $(T, X_1, \dots, X_m)$ be a rational coordinate system of $\mathbb{F}$. Then $c = X_1 + T^2$ is not in $\mathbb{F}^p$, and $c \in \mathcal{G}(\mathbb{F})$. The same holds for $X_1 + \lambda T^2$ with $\lambda \in k^\times$.

This illustrates Proposition 7.4.28, parts 3 and 4, and Proposition 6.12.7 after a change of coordinates by Remark 6.12.5, part 2. It decides the element that Remark 6.14.7, part 5, leaves open in the given coordinates when $q_1 = 0$.

Status: a claim with a written proof, no check by a second person. New in this text. It uses Lemma 6.11.9, part 1, Remark 6.12.5, part 2, Proposition 6.12.7 and Proposition 7.4.28, parts 3 and 4, with their status. It does not use Section 3.50 or Theorem 3.47.2. No outside expert has read it.

This statement is not in Lean.

*Proof.* The field $k$ is algebraically closed, so $\lambda = \mu^2$ with $\mu \in k^\times$, and $(\mu T, X)$ is again a rational coordinate system. So it is enough to treat $\lambda = 1$. By Lemma 6.11.9, part 1, the family $\zeta = (T, X)$ is a $p$-basis of $\mathbb{F}$.

The case $p = 2$. Here $c = X_1 + T^2$ and $\mathbb{F}^p(c) = \mathbb{F}^p(X_1)$. So $c \notin \mathbb{F}^p$, and $c$ is good by Proposition 7.4.28, parts 3 and 4.

From now on $p$ is odd. The monomials $\zeta^a$ with $0 \le a_i < p$ form a basis of $\mathbb{F}$ over $\mathbb{F}^p$. Since $p \ge 3$, the elements $X_1$ and $T^2$ are two different basis monomials, so $c \notin \mathbb{F}^p$.

Case 1: $\nu(X_1) = 2\nu(T)$. Then $\nu(T) = \nu(X_1)/2$, so $\nu(T), \nu(X_2), \dots, \nu(X_m)$ are linearly independent over $\mathbb{Q}$. Let $\theta^p = c$ and $\mathbb{F}' = \mathbb{F}(\theta)$. The field $\mathbb{F}'$ is complete, its valuation is the unique extension of $\nu$, its residue field is $k$, because $k$ is algebraically closed, and its value group has the rational rank $m$. The field $k(\theta, T, X_2, \dots, X_m)$ contains $X_1 = \theta^p - T^2$, so it is $k(T, X)(\theta)$. It has the transcendence degree $m + 1$, so its $m + 1$ generators are algebraically independent. It is dense in $\mathbb{F}'$: each $z \in \mathbb{F}'$ is $\sum_{i < p}a_i\theta^i$ with $a_i \in \mathbb{F}$, and for $r_i \in k(T, X)$ we have $\nu(z - \sum_ir_i\theta^i) \ge \min_i(\nu(a_i - r_i) + i\nu(\theta))$, which is as large as we like. So $(\theta, T, X_2, \dots, X_m)$ is a rational coordinate system of $\mathbb{F}'$, with $\theta$ in the place of $T$ and $T$ in the place of $X_1$. So $c$ is good.

Case 2: $\nu(X_1) \ne 2\nu(T)$. We index the exponents by $\{0, 1, \dots, m\}$, with the index $0$ for $T$, and we write $e_0, \dots, e_m$ for the standard basis of $\mathbb{Z}^{m+1}$. If $\nu(X_1) < 2\nu(T)$, put $\alpha = e_1$ and $\delta = 2e_0 - e_1$. If $\nu(X_1) > 2\nu(T)$, put $\alpha = 2e_0$ and $\delta = e_1 - 2e_0$. In both cases
$$c = \zeta^\alpha(1 + \zeta^\delta), \qquad \nu(\zeta^\delta) > 0.$$
Choose an integer $N$ with $\nu(T) + N\nu(\zeta^\delta) > 0$, and signs $\epsilon_i \in \{1, -1\}$ with $\epsilon_i\nu(X_i) > 0$ for $2 \le i \le m$. The values $\nu(X_i)$ are not $0$, because they are linearly independent over $\mathbb{Q}$. Put
$$B_0 = \delta, \qquad B_1 = e_0 + N\delta, \qquad B_i = \epsilon_ie_i \quad (2 \le i \le m).$$
The span of these vectors contains $\delta$ and $e_0$, so it contains $e_1 = \pm(2e_0 - \delta)$, and it contains each $e_i$ with $i \ge 2$. So $B$ is a basis of $\mathbb{Z}^{m+1}$. Put $\zeta'_j = \zeta^{B_j}$. By Remark 6.12.5, part 2, after the choice of the index of $T'$, the family $\zeta'$ is a rational coordinate system. Each $\zeta'_j$ has a positive value by the choice of $N$ and $\epsilon_i$, so $\zeta'$ is positive. The element $u = 1 + \zeta'_0$ is a unit of $k[[\zeta']]$. Write $\alpha = \sum_jv_jB_j$ with $v \in \mathbb{Z}^{m+1}$. If $v \in p\mathbb{Z}^{m+1}$, then $\alpha \in p\mathbb{Z}^{m+1}$, which is false, because $p$ is odd. So $c = \zeta'^vu$ with $v \notin p\mathbb{Z}^{m+1}$, and Proposition 6.12.7 with $b = 0$ and the factor $1$ gives $c \in \mathcal{G}(\mathbb{F})$. $\square$

**Remark 7.8.15 (where Theorem 7.8.14 stands).**
1. Remark 6.14.7, part 5, shows that neither the test of Theorem 6.14.6 nor Proposition 6.12.9 decides $c = X_1 + T^2$ in the coordinates $(T, X)$ when $p$ is odd and $q_1 = 0$. The proof of Theorem 7.8.14 changes the coordinates. In Case 2 the element is a monomial times a unit in monomial coordinates. In Case 1 the root $\theta$ replaces $T$.
2. For $p$ odd, Theorem 6.17.9 with $A = Z^2 + X_1$, $B = 1$ and $n = 2 < p$ also gives $c \in \mathcal{G}(\mathbb{F})$. Its part 4 depends on Theorem 3.47.2 unless $e = 1$. Theorem 7.8.14 is a second proof that uses neither Section 3.50 nor Theorem 3.47.2.
3. Case 2 works for each binomial with two different values (Exercise 4). When the values are equal, the leading terms can cancel, and Case 1 handles this for $X_1 + T^2$ by an explicit coordinate system.

Status: a remark. Part 2 restates Theorem 6.17.9 with its status. Part 3 is Exercise 4.

This statement is not in Lean.

**Example 7.8.16 (distances and directions in the field of Section 6.22).** Let $k$, $m \ge 2$, $1 = w_1 < \dots < w_m < p$, $T$ and $F$ be as in Section 6.22, with $(\mathrm{G}_T)$. So $F$ is complete, $\Gamma_F = p\Gamma_F$, and $\nu(T) = -w_m/p$, because $a_1 = \det B_1 \ne 0$.
1. Let $c = T^2 + x_1^{-1}$. If $p$ is odd, then $d(c) = -w_m/p$ and $c \parallel T$. If $p = 2$, then $d(c) = 0$ and $c \parallel x_1^{-1}$.
2. Let $g = x_1^{-1}x_2^{-1}$. Then $d(g) = -w_2$ and $g \parallel x_1^{-1}$.
3. The elements $c$ and $g$ are good, and their distances to $F^p$ are not attained.

This illustrates the formula of Theorem 6.22.18, part 2, and the directions of part 3. Part 3 shows that the converse of Lemma 7.4.29, part 4, fails: a good element can have a distance that is not attained.

Status: elementary, from Proposition 6.22.17 and Theorem 6.22.18, with their status. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* (1) We have $\partial_Tc = 2T$, $\partial_1c = -x_1^{-2}$ and $\partial_ic = 0$ for $i \ge 2$. Theorem 6.22.18, part 2, gives
$$d(c) = \min(\nu(2T), \nu(x_1^{-2}) + 2w_1) = \min(\nu(2T), 0).$$
Let $p$ be odd. Then $\nu(2T) = -w_m/p < 0$, so $d(c) = -w_m/p$. Take $a \in F$ with $p\nu(a) = d(c)$, which exists because $\Gamma_F = p\Gamma_F$. The element $\partial_Tc = 2T$ has the value $d(c)$, so $\lambda_0$ is the residue of $2T/a^p$, and $\lambda_0 \ne 0$. The element $-x_1^2\partial_1c = 1$ has the value $0 > d(c)$, so $\lambda_1 = 0$, and $\lambda_i = 0$ for $i \ge 2$. By Theorem 6.22.18, part 3, $c \parallel \lambda_0T$. Write $\lambda_0 = \mu^p$ with $\mu \in k$. Then $\lambda_0T = \mu^pT$, so $c \parallel T$. Let $p = 2$. Then $\partial_Tc = 0$, so $d(c) = 0$, $a = 1$, $\lambda_0 = 0$ and $\lambda_1 = 1$. So $c \parallel x_1^{-1}$. Here we can see it directly: $c - x_1^{-1} = T^2 \in F^2$.

(2) We have $\partial_Tg = 0$, $\partial_1g = -x_1^{-2}x_2^{-1}$ and $\partial_2g = -x_1^{-1}x_2^{-2}$. So $\nu(\partial_1g) + 2w_1 = -w_2$ and $\nu(\partial_2g) + 2w_2 = -1$. Since $w_2 > 1$, $d(g) = -w_2$. The element $-x_1^2\partial_1g = x_2^{-1}$ has the value $d(g)$, so $\lambda_1 \ne 0$. The element $-x_2^2\partial_2g = x_1^{-1}$ has the value $-1 > d(g)$, so $\lambda_2 = 0$. So $g \parallel x_1^{-1}$.

(3) Theorem 6.22.18, part 3, gives $\mathcal{G}(F) = F \setminus F^p$, and Proposition 6.22.17, part 4, says that no distance is attained. $\square$

Part 2 has a direct reading. By Proposition 6.22.17, part 2, $d(x_2^{-1}) = 0$, so $x_2^{-1} = b^p + r$ with $b \in F$ and $\nu(r) > 1 - w_2$. Then $b \ne 0$, $g - b^px_1^{-1} = rx_1^{-1}$, and $d(g - b^px_1^{-1}) \ge \nu(rx_1^{-1}) > -w_2 = d(g)$. This is $g \parallel x_1^{-1}$ by Definition 6.22.1, with no use of Theorem 6.22.18, part 3. At the level $d(g)$ the factor $x_2^{-1}$ acts as a $p$-th power. The monomial $g$ is also good by Lemma 6.12.6, but that lemma gives no direction.

**Example 7.8.17 (a binomial over a field with a spectator coordinate).** Let $\mathbb{F}_0$ be the closure of the field $k(x, t)$ of Theorem 6.10.15, so $m_0 = 1$, $\Gamma_0 = \mathbb{Z}[1/p]$, $\nu(t) = -1/p$, $d_0(x) = 2$ and $d_0(t) = 0$. Let $w$ be an irrational real number, of either sign, and let $\mathbb{F} = \mathbb{F}_0\langle y\rangle$ with the weight $w$ (Definition 6.16.2). Put
$$c = ty + xy^p.$$
1. $e_1(c) = w - 1/p$ and $e_p(c) = 2 + pw$, and $c$ has no tie.
2. If $w > -(2p+1)/(p(p-1))$, then $d(c) = w - 1/p$. If $w < -(2p+1)/(p(p-1))$, then $d(c) = 2 + pw$.
3. In both cases $c$ is good. The proof uses no hypothesis on $\mathcal{G}(\mathbb{F}_0)$.

For $w = \tau$ with $0 < \tau < 1/p$ the field $\mathbb{F}$ is the field $\hat L$ of Example 7.8.13 with $m = 2$ and $y = x_2$, by Remark 6.16.5. This illustrates Proposition 6.16.6, part 2, Lemma 6.16.7, Corollary 6.15.5 and Proposition 7.4.28, parts 3 and 4.

Status: elementary, from Theorem 6.10.15, Proposition 6.16.6, part 2, Lemma 6.16.7 and Corollary 6.15.5, with their status. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* (1) The coefficients of $c$ are $g_1 = t$ and $g_p = x$. The index $1$ is not in $p\mathbb{Z}$, so $e_1(c) = \nu(t) + w = w - 1/p$. The index $p$ is in $p\mathbb{Z}$, so $e_p(c) = d_0(x) + pw = 2 + pw$. They are equal only for $w = -(2p+1)/(p(p-1))$, which is rational. So there is no tie.

(2) By Lemma 6.16.7, part 3, $d(c) = \min(e_1(c), e_p(c))$. We have $w - 1/p < 2 + pw$ if and only if $w > -(2p+1)/(p(p-1))$.

(3) First let $w > -(2p+1)/(p(p-1))$. Then $2 + pw > w - 1/p$, and since $d_0(x) = 2$ there is $b_1 \in \mathbb{F}_0$ with $\nu(x - b_1^p) + pw > w - 1/p$. Put $r = (x - b_1^p)y^p$. Then $c - (b_1y)^p = ty + r$ and $\nu(r) > w - 1/p$. By Proposition 6.16.6, part 2, with $g = t$ and $a = 1$, the element $ty$ is good. By Lemma 6.16.7, $d(ty) = e_1(ty) = w - 1/p < \nu(r)$. By Corollary 6.15.5, $ty + r$ is good, and by Proposition 7.4.28, part 3, $c$ is good.

Now let $w < -(2p+1)/(p(p-1))$. The element $x$ is a coordinate of $\mathbb{F}$ by Proposition 6.16.4, part 1, so it is good by Proposition 7.4.28, part 4, and $d(x) = e_0(x) = d_0(x) = 2$. Put $r = ty^{1-p}$. Then $\nu(r) = -1/p + (1 - p)w$, and $\nu(r) > 2$ if and only if $(p - 1)w < -(2 + 1/p)$, which is our case. By Corollary 6.15.5, $x + r$ is good. Now $c = y^p(x + r)$, so $c$ is good by Proposition 7.4.28, part 3. $\square$

Theorem 6.16.10 gives the same result at once, because $c$ has no tie and (UP) holds for $\mathbb{F}_0$ by Corollary 6.22.21. The proof above opens that theorem: it splits $c$ into a good leading part and a remainder beyond its distance.

### Where the hypotheses fail

The examples below show what goes wrong when one hypothesis is dropped. Each one marks the boundary of a definition or of a lemma of Sections 7.1 to 7.5.

**Example 7.8.18 (three valued function fields outside the Setting).** Let $m = 1$, and let $F = k(x, t)$ with $x, t$ algebraically independent over $k$.
1. Let $\nu(\sum a_{ij}x^it^j)$ be the least pair $(i, j)$ with $a_{ij} \ne 0$ in the lexicographic order of $\mathbb{Z}^2$, extended to $F$. The value group is $\mathbb{Z}^2$ with this order. It has the rank two, so $\nu$ has no real values.
2. Let $\nu$ be the Gauss valuation over the $x$-adic valuation of $k(x)$: $\nu(\sum_ja_j(x)t^j) = \min_j\operatorname{ord}_x(a_j)$. It has the rank one and the value group $\mathbb{Z}$, but its residue field is $k(\bar t)$, not $k$.
3. Let $\nu$ be the monomial valuation with $\nu(x) = 1$ and $\nu(t) = \sqrt 2$ of Example 7.5.2. It has the rank one and the residue field $k$, but the rational rank $2 = \operatorname{trdeg}_kF$.

None of the three fields is in the Setting for any $m$. In each case $\operatorname{rr}\Gamma + \operatorname{trdeg}_k(\text{residue field}) = 2 = \operatorname{trdeg}_kF$, so the valuation is an Abhyankar valuation (Volume 3, Definition 2.2.3), and it has local uniformization by [KK05]. A field in the Setting has $\operatorname{rr}\Gamma = m$ and the residue field $k$, so the left side is $m$, one less than $\operatorname{trdeg}_kF = m + 1$. This illustrates Definition 7.1.1: Target T3 is about the valuations one step below the Abhyankar bound.

Status: elementary, from Example 7.5.2, Volume 3, Definition 2.2.3, and [KK05]. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* (1) The least exponent of a product is the sum of the least exponents, so $\nu$ is a valuation. The convex subgroup $0 \times \mathbb{Z}$ is proper and not $0$, so the rank is two. (2) The Gauss valuation is a valuation with value group $\mathbb{Z}$, and the residues of $1, t, t^2, \dots$ are linearly independent over $k$, so the residue field contains $k(\bar t)$. Its valuation ring is $k[x, t]_{(x)}$, a regular local ring, so local uniformization holds here directly. (3) This is Example 7.5.2: the values $1$ and $\sqrt 2$ are linearly independent over $\mathbb{Q}$. $\square$

**Example 7.8.19 (a rational complete field outside the analytic regime).** Let $E = k(x, u)$ be the field of Example 7.2.6, with $\hat E = P$. Then $P$ is a rational complete field of rational rank $1$ with the rational coordinate system $(u, x)$, and $[P : P^p] = 1$. So $P$ is not of the analytic regime, and (UP$_1$) says nothing about $P$, because $P = P^p$. The field $P(w)$ of Example 7.8.8 is a second such field. It is the completion of a field that is not rational.

This illustrates Definition 7.1.2, part 2, and the hypothesis $d = m + 1$ of Theorem 7.4.9. For fields with $d \le m$ the completion is not where HR is decided. Section 7.3 decides HR for them by the coordinates of Theorem 7.3.12.

Status: elementary, from Examples 7.2.6, 7.8.8 and 7.8.9. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* The field $P$ is complete, its residue field is $k$, and $\Gamma_P = \mathbb{Z}[1/p]$ has the rational rank $1$ (Example 7.2.6 and (F4)). The elements $u$ and $x$ are algebraically independent over $k$, $\nu(x) = 1 \ne 0$, and $k(u, x) = E$ is dense in $\hat E = P$. So $P$ is a rational complete field of rational rank $1$. It is perfect, so $[P : P^p] = 1 < p^2$. For $P(w)$, Example 7.8.8, part 3, gives that $P(w) = \hat F$ is perfect. By Example 7.8.9, part 2, with $\lambda \ne 0$, the rational field $E' = k(x, t')$ is dense in $F$, so it is dense in $\hat F$, and $(t', x)$ is a rational coordinate system of $P(w)$. $\square$

**Example 7.8.20 (two extensions that do not lie in the henselization).** Let $E = k(x, u)$ be the field of Example 7.2.6.
1. The field $F = E(w)$ of Example 7.8.8 is separable over $E$, and $E$ is not dense in $F$.
2. The field $F' = E(x^{1/p}) = k(x^{1/p}, u)$ is in the Setting, $E$ is dense in $F'$, and $F' | E$ is purely inseparable of degree $p$.
3. Neither $F$ nor $F'$ embeds in $E^h$ over $E$, respecting the valuations.

This illustrates the two conditions of Lemma 7.5.7. Each example keeps one condition and loses the other.

Status: elementary, from Example 7.2.6, Example 7.8.8 and Lemma 7.5.7. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* (1) The polynomial $X^p - X - x^{-q}$ has the derivative $-1$, so $F | E$ is separable. By Example 7.8.8, part 3, $\hat F = P(w) \ne P = \hat E$, so $E$ is not dense in $F$. (2) The pair $(x, u)$ is a $p$-basis of $E$, so $x \notin E^p$ and $x^{1/p} \notin E$. So $[F' : E] = p$, and $F' | E$ is purely inseparable. The element $x^{1/p} = y^{1/p}$ lies in $P$, so $E \subseteq F' \subseteq P = \hat E$, and $E$ is dense in $F'$. The field $F'$ has the transcendence degree $2$, values in $\mathbb{Z}[1/p]$ and the residue field $k$, so it is in the Setting. (3) Lemma 7.5.7. $\square$

Both $F$ and $F'$ still satisfy HR. For $F$ this is Example 7.8.9. For $F'$ it is trivial, because $F' = k(x^{1/p}, u)$ is rational.

**Example 7.8.21 (a tame field whose value group is not finitely generated).** Let $F = k(x, u)$ be the field of Example 7.2.22, with $u = \sum_{i \ge 1}x^{1 - \ell^{-i}}$ for a prime $\ell \ne p$. Then $F$ is tame, and $\Gamma_F$ is not finitely generated. So the converse of Corollary 7.5.23, part 1, fails. HR($F$) holds with $x_1 = x$ and $t = u$, and Corollary 7.5.23, part 2, puts $E' = F$ in case (A).

Status: elementary, from Theorem 6.10.25, with its status. New in this text, with no check by a second person.

This statement is not in Lean.

*Proof.* By Theorem 6.10.25, $s = 1 = m$, so $F$ is tame. The group $\Gamma_F$ lies in $\mathbb{Z}[1/\ell]$, which has the rank one, and it is not cyclic by that theorem. A finitely generated subgroup of $\mathbb{Q}$ is cyclic, so $\Gamma_F$ is not finitely generated. The field $F$ is the rational function field $k(x, u)$, so HR($F$) holds with $(x, u)$. The last claim is Corollary 7.5.23, part 2. $\square$

So case (A) is not a sign of a wild field. Wildness is measured by $s$, not by the size of the value group.

### Exercises

1. In Example 7.8.1, show that $Q_2(u)^p + M_2(u) + x^{2p^2 - p}Q_2(u) = \sum_{i \ge 3}x^{p^2i - p^{2-i}}$, and that its value $3p^2 - 1/p$ lies in $\Gamma_1$. Hint: write $Q_2(u) = \sum_{i \ge 3}x^{pi - p^{1-i}} - \sum_{i \ge 2}x^{2p - 1 + i - p^{-i}}$. In the sum of the three series, the term of $Q_2(u)^p$ for $i = 2$ in the second sum cancels the first term of $M_2(u) = x^{2p^2 + p - 1}u$, and the other terms cancel in pairs.
2. Let $F_0 = k(x_1, u)$ with $u = \sum_{n \ge 1}x_1^{n!}$, the field of Example 7.2.5, and let $F = F_0(x_2, \dots, x_m)$ with spectators as in Lemma 7.8.3. Show that $(s, d) = (m, m)$, so $F$ is tame. Hint: $\hat F_0 = k((x_1))$ has the $p$-basis $\{x_1\}$. Use Lemma 7.8.3, parts 2 and 6, with $E_0 = F_0$, $b = x_1$, the termwise derivative $\delta_0 = d/dx_1$ and $C_0 = 1$.
3. Let $E = k(x, u)$ be the field of Example 7.2.6, and let $w_0 = -\sum_{n \ge 0}(xu)^{p^n}$. Show that $w_0 \in P$, $w_0^p - w_0 = xu$, $F_0 = E(w_0) = k(x, w_0)$ is rational, $F_0 \subseteq E^h$ and $\hat F_0 = P$. Compare with Example 7.8.8. Hint: $\nu(xu) = 2 - 1/p > 0$, and $P$ is complete and perfect. Then $u = (w_0^p - w_0)/x$, and Lemma 7.5.7 applies.
4. Let $\mathbb{F}$ and $\zeta$ be as in Theorem 7.8.14, let $\lambda \in k^\times$, and let $\alpha \ne \beta$ in $\mathbb{Z}^{m+1}$ with $\nu(\zeta^\alpha) < \nu(\zeta^\beta)$, and with $\alpha \notin p\mathbb{Z}^{m+1}$ or $\beta \notin p\mathbb{Z}^{m+1}$. Show that $\zeta^\alpha + \lambda\zeta^\beta$ is good. Hint: if $\alpha \notin p\mathbb{Z}^{m+1}$, write $\beta - \alpha = n\delta_0$ with $n \ge 1$ and $\delta_0$ primitive, and follow Case 2 of the proof with $\delta_0$ and the unit $1 + \lambda\zeta'^n_0$. If $\alpha \in p\mathbb{Z}^{m+1}$, divide by $\zeta^\alpha$, subtract $1$, and use Lemma 6.12.6 and Proposition 7.4.28, part 3.
5. In Example 7.8.13, part 3, assume $c_2 \ne 0$, and let $b = x_2 + c_1t^{-1}$. Put $\psi = t^p - (c_2^p/c_1)t - c_1^px_1^{-1}$. Show that $\nu(\psi) = -1/p^2$, and find $\lambda \in k$ with $\nu(g_3 - (b + \lambda t^{-2}\psi)^p) > 2 - 1/p$. Hint: the coefficient of $x_1^{-1/p^2}$ in $\psi$ is $D_2(c)/c_1$, with $D_2(c) = c_1c_3^p - c_2^{p+1} \ne 0$ by (G). The leading term of $g_3 - b^p$ is $(c_2/c_1)^px_1^{2 - 1/p}$, and $\lambda = c_1^2c_2/D_2(c)$.
6. In the field of Example 7.8.16, let $c = T^2 + x_1^{-1} + x_2^{-1}$. Compute $d(c)$ and the direction of $c$ for $p = 2$ and for $p$ odd. Hint: for $p = 2$ the formula gives $d(c) = 0$ and $\lambda = (0, 1, 1, 0, \dots, 0)$. For $p$ odd, $\nu(2T) < 0$ decides.
7. In Example 7.8.13, show that $t + x_2$ is good, that $d(t + x_2) = 0$, and that the link $L \subseteq L((t + x_2)^{1/p})$ is immediate. Hint: Corollary 6.15.5 with $r = x_2$, since $\nu(x_2) = \tau > 0 = d(t)$. For the link, Theorem 6.15.3 gives an isomorphism of valued fields between $\mathbb{F}((t + x_2)^{1/p})$ and $\mathbb{F}(t^{1/p})$.
8. Let $n \ge 1$, $\lambda \in k^\times$, and let $\mathbb{F}$ and $(T, X)$ be as in Theorem 7.8.14. Show that $X_1 + \lambda T^n$ is good. Hint: if $p \mid n$, use Proposition 7.4.28, parts 3 and 4. If $\nu(X_1) = n\nu(T)$, the family $(\theta, T, X_2, \dots, X_m)$ is a rational coordinate system of $\mathbb{F}(\theta)$, as in Case 1. Otherwise use Exercise 4.
9. In the setting of Example 7.8.17, let $c' = ty^p + xy$. Compute $e_1(c')$ and $e_p(c')$, show that $c'$ has no tie, and show by hand that $c'$ is good for each irrational $w$. Hint: $e_1(c') = 1 + w$ and $e_p(c') = pw$. If $w > 1/(p - 1)$, approximate $t$ by a $p$-th power and use Proposition 6.16.6, part 2, for $xy$. If $w < 1/(p - 1)$, write $c' = y^p(t + xy^{1 - p})$ and use $d(t) = 0$.
10. In Example 7.8.9, part 2, show that $F \subseteq E'^h$ follows from the separability of $F | E'$ and the density of $E'$ in $F$ alone, by Lemma 7.5.7. Check that this part of the proof does not use Example 7.8.8, part 5. Hint: part 5 is only used to show that HR($F$) is not trivial.

### What this section does not prove

- It does not prove (UP$_m$) or Target T3 for any $m \ge 3$. Each example decides single fields or single elements. For $m \ge 3$, Theorem 7.14.1 gives both statements a written proof, a claim of this project that no outside expert has read.
- It does not give a field in the Setting where HR fails, and it does not give an element $c$ of a rational complete field of the analytic regime that is not good. No such field and no such element is known.
- It does not decide the pairs $(s, d)$ that Remark 7.8.7 leaves open, for example $(0, 0)$, $(0, 1)$ and $(0, 2)$ for $m = 2$.
- It does not prove the results of Chapter 6 that it uses. They keep their status, and some of them depend on Theorem 3.47.2.
- It does not repeat Section 7.6 or Section 7.7.

### Status

- Lemma 7.8.3 and Theorem 7.8.14 are new. They are claims with a written proof, with no check by a second person. Theorem 7.8.14 does not use Section 3.50 or Theorem 3.47.2.
- Example 7.8.5 is new. It answers Question 6.10.28 with yes, and the first part of Question 6.6.13 with no, for each $m \ge 2$. It rests on Lemma 7.8.3 and Theorem 6.10.20.
- Example 7.8.13, part 4, answers the question at the end of Remark 6.12.8 with yes. It is elementary.
- The other examples are elementary computations from the results that they name, with the status of those results. They are new in this text, and no second person has checked them.
- Remarks 7.8.7 and 7.8.15 are summaries.
- No outside expert has read this section. No statement of this section is in Lean.

### Notes and references

The Hahn fields $k((y^G))$ go back to Hahn, and their use for maximal valued fields to Kaplansky [Kap42]. The field of Example 7.2.6 and the fields of Section 6.10 come from Chapter 6 of this book. The proof that the curve of Example 7.8.8 is not rational is the classical computation of a Weierstrass semigroup.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the background of the Hahn fields of the conventions.
- [Har] R. Hartshorne, Algebraic Geometry, Springer, 1977. Used: Chapter IV, Sections 1 and 2, the theorem of Riemann and Roch and Lüroth's theorem, in Example 7.8.8, part 5.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: the Jacobian criterion and the facts on regular local rings, in Examples 7.8.8, 7.8.10 and 7.8.12.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions and henselizations, through the facts (F1) to (F6) and (Hen1) to (Hen6).
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. École Norm. Sup. (4) 38 (2005), 833-846. Used: local uniformization of Abhyankar valuations, in Example 7.8.18.
