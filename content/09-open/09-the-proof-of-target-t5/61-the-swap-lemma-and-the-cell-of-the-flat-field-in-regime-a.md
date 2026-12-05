---
title: "The swap lemma and the cell of the flat field in regime (A)"
nodes: []
sources: [Kap42, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The swap lemma and the cell of the flat field in regime (A)

A generalized Hahn datum $(Y, z)$ gives two fields: the sharp field $F^\sharp = K_0(Y, z)$ and the flat field $F^\flat = K_0(t_1, t_2)$, with $t_1 = \varphi(Y)$ and $t_2 = Y + z$ (Definition 9.37.1). In regime (A) both fields lie in cell 3 or in cell 4, and the earlier sections did not decide which. Section 9.37 put some sharp fields in cell 3 (Proposition 9.37.13). For the flat field the question stayed open in each case that the handbook treats: Remark 9.34.12, Proposition 9.37.13, Remark 9.39.10, Corollary 9.44.13, Example 9.46.8 and Theorem 9.51.9 all leave it open. Section 9.51 showed that for Example 9.34.7 neither of the two natural pairs $(t_2, t_1)$ and $(t_1, t_2)$ is good.

This section decides the cell for all these fields: they lie in cell 3. The tool is a third pair. Put $\zeta = \varphi(z)$. Since $\varphi$ is additive, $\varphi(t_2) = t_1 + \zeta$, so $F^\flat = K_0(\zeta, t_2)$. Krasner's lemma puts $z$ in the completion of $K_0(\zeta)$, and so the pair $(\zeta, t_2)$ of the flat field is good if and only if the swapped pair $(z, Y)$ of the sharp field is good (the swap lemma, Lemma 9.61.1). So one question decides the cell of both fields: does $Y$ have dense or transcendental type over $K_0(z)$? We answer it with yes in two ways. If $z = b + x'$ with $x' \in \hat K_0$ and $Y$ in the closure of $K_0(b)$, then $Y$ is dense over $K_0(z)$ (Theorem 9.61.3). This covers all the members with $\tau = 1$ that the handbook lists (Corollary 9.61.4). If $z = b + w$ where $w$ is far from the algebraic closure of $B = K_0(Y)$ and $b$ is far from the closure of $K_0(w)$, an isometric transport shows that $Y$ has transcendental type over $K_0(z)$ (Theorem 9.61.10). This covers the known members with $\tau = 2$ (Corollary 9.61.12).

The section has three more results. A separation lemma shows that $z$ has algebraic type over $U = K_0(t_2)$ for every member with a center $\mu Z$, $Z^p = a_0Y + a_1$ (Theorem 9.61.7 and Corollary 9.61.8). So the natural pair $(t_2, t_1)$ fails for all of them, and the converse of Remark 9.39.10 is false: an algebraic type over $U$ does not give cell 4. A new family of bases, with $Y = \varphi(A)$ for a series $A$ with exponents that increase to $0$, has members of regime (A) with $\tau = 2$ in cell 3 (Theorem 9.61.13). Last, an element of (O2) must have a datum with a strong shape: $Y$ has algebraic type over $K_0(z)$, and no decomposition of the two kinds above exists (Corollary 9.61.15).

The section does not find a field of cell 4, and it does not prove that (O2) is empty. All the fields that it puts in cell 3 already had property M. The cells are new, the property M is not.

### Setting

We use the Setting of Sections 9.37 and 9.39. So $p$ is a prime, $k$ is algebraically closed of characteristic $p$, $K_0 = k(x)$ with $x = (u^{g_1}, \dots, u^{g_r})$ and the value group $\Gamma$, $H = k((u^\Gamma))$, and all elements lie in $\mathbb{M}_\Gamma = k((u^{\mathbb{Q}\Gamma}))$. This field is complete, algebraically closed and of rank one, so it is a big field (Section 9.8). We take $\operatorname{cl}$, $L_u$ and $\tau$ in $\mathbb{M}_\Gamma$ (Definition 9.8.1): $\operatorname{cl}(S)$ is the closure of $K_0(S)^{ac}$, and $L_u$ is the closure of $K_0(u)$. We write $\hat K_0 = L_\emptyset$ for the closure of $K_0$, $\hat C$ for the closure of a subfield $C$, and $C^{ac}$ for the algebraic closure of $C$ in $\mathbb{M}_\Gamma$. For $y \in \mathbb{M}_\Gamma$ and a subfield $C$ we put $\operatorname{dist}(y, C) = \sup\nu(y - C)$. We say that $y$ is dense over $C$ if $\operatorname{dist}(y, C) = \infty$, that is, if $y \in \hat C$.

For a generalized Hahn datum $(Y, z)$ (Definition 9.37.1) we put
$$B = K_0(Y), \quad L = h(B), \quad F^\sharp = K_0(Y, z), \quad t_1 = \varphi(Y), \quad t_2 = Y + z, \quad F^\flat = K_0(t_1, t_2),$$
$$E = K_0(t_1), \qquad U = K_0(t_2), \qquad \zeta = \varphi(z), \qquad \varphi(X) = X^p - X.$$
Here $Y = \sum_nc_nu^{e_n}$ with exponents that increase strictly to $\lambda \le 0$, so $\operatorname{dist}(Y, K_0^{ac}) = \lambda$ (Lemma 9.39.1, part 2). The sharp field has the data $(x, Y, z)$ and the flat field has the data $(x, t_1, t_2)$.

A pair $(u, v)$ of elements is *good* if $v$ is transcendental over $k(x, u)$ and $v$ is dense or of transcendental type over $k(x, u)$ (Section 9.1). A field in cell 3 or in cell 4 lies in cell 3 if and only if a good pair generates it (Propositions 9.20.5, part 4, and 9.20.6). A field in cell 3 has M (Corollary 3.59.11 and Theorem 3.59.13). We use these facts about generalized Hahn data.

- $(x, t_1, t_2)$ are data of T5-R, $t_2$ has algebraic type over $E$, and $F^\flat$ lies in cell 3 or in cell 4. The field $F^\flat$ has transcendence degree $2$ over $K_0$, and $t_1$ is transcendental over $U$ (Lemma 9.39.1, part 3).
- $\tau(F^\flat) = \tau(F^\sharp)$, and M($F^\flat$) implies M($F^\sharp$) (Theorem 9.37.5, parts 2 to 4).
- In regime (A), $z$ has algebraic type over $B$ and $\operatorname{dist}(z, B) < \infty$ (Definition 9.37.1). Also $\operatorname{dist}(Y, K_0) = \lambda < \infty$. So $(x, Y, z)$ are data of T5-R with $z$ of algebraic type over $B$, and $F^\sharp$ lies in cell 3 or in cell 4 (Theorem 9.37.5, part 4, and Proposition 9.20.5, part 4, as in Example 9.46.8, part 5).
- (O2) is the class of the fields of cell 4 with $\tau = 2$ on which M fails (Remark 9.19.1).

### Part A. The swap lemma

The natural pair $(Y, z)$ of the sharp field is useless in regime (A): $z$ has algebraic type over $B$, and that is what regime (A) means. The swapped pair $(z, Y)$ asks for the type of $Y$ over $K_0(z)$. The next lemma shows that the same question decides a pair of the flat field.

**Lemma 9.61.1 (the swap lemma).** Let $(Y, z)$ be a generalized Hahn datum, and put $C = K_0(\zeta)$.

1. $\varphi(t_2) = t_1 + \zeta$, so $F^\flat = K_0(\zeta, t_2)$. The element $\zeta$ is transcendental over $K_0$, and $t_2$ is transcendental over $C$.
2. $z$ lies in $\hat C$, and $K_0(z)^{ac} = C^{ac}$.
3. The following are equivalent.
   - (i) $t_2$ is dense or of transcendental type over $C$.
   - (ii) $t_2$ is dense or of transcendental type over $K_0(z)$.
   - (iii) $Y$ is dense or of transcendental type over $K_0(z)$.
4. Let (iii) hold. Then $(\zeta, t_2)$ is a good pair that generates $F^\flat$, so $F^\flat$ lies in cell 3, and M($F^\flat$) and M($F^\sharp$) hold. Also $(z, Y)$ is a good pair that generates $F^\sharp$. If the datum is in regime (A), then $F^\sharp$ lies in cell 3.
5. If $\tau(F^\sharp) = 2$, then $Y$ is not dense over $K_0(z)$. So then (iii) says that $Y$ has transcendental type over $K_0(z)$.

Status: a result of this project from the research notes on the cell of the flat field, checked by the referee report on them, with its repair: "cell 3 or cell 4" is cited from Proposition 9.20.5, part 4, which we apply. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The map $\varphi$ is additive, so $\varphi(t_2) = \varphi(Y) + \varphi(z) = t_1 + \zeta$. Hence $\zeta = \varphi(t_2) - t_1$ lies in $F^\flat$, and $t_1 = \varphi(t_2) - \zeta$ lies in $K_0(\zeta, t_2)$. So $F^\flat = K_0(\zeta, t_2)$. The element $z$ is a root of $X^p - X - \zeta$, so $z$ is algebraic over $C$. Since $z$ is transcendental over $K_0$, so is $\zeta$. The field $F^\flat$ has transcendence degree $2$ over $K_0$ (Lemma 9.39.1, part 3), so $t_2$ is transcendental over $C$.

(2) The field $\hat C$ is complete of rank one, so it is henselian (Lemma 10.9.3). The polynomial $g = X^p - X - \zeta \in C[X]$ is separable, and its roots are $z + i$ with $i \in \mathbb{F}_p$. For $i \ne 0$ we have $\nu((z + i) - z) = 0$, and $\nu(0 - z) = \nu(z) > 0$. So Lemma 9.5.27, with $\Omega = \mathbb{M}_\Gamma$, the henselian field $\hat C$, the root $z$ and $y = 0$, gives $z \in \hat C$. Since $z$ is algebraic over $C$, the fields $C \subseteq K_0(z)$ have the same algebraic closure.

(3) First, (i) and (ii) are equivalent. The element $t_2$ is transcendental over $C$, and $K_0(z)$ is algebraic over $C$, so $t_2 \notin K_0(z)$. By part 2, $C \subseteq K_0(z) \subseteq \hat C$. Lemma 9.44.1 gives $\nu(t_2 - K_0(z)) = \nu(t_2 - C)$. So the two distances are equal, and one is infinite if and only if the other is. Let the common distance $\delta$ be finite. By Lemma 9.6.1, parts 1 and 2, in $\mathbb{M}_\Gamma$, the type of $t_2$ over $C$ is transcendental if and only if $\nu(t_2 - a) < \delta$ for each $a$ that is algebraic over $C$. The same criterion holds over $K_0(z)$, with the elements that are algebraic over $K_0(z)$. By part 2 these are the same elements.

Next, (ii) and (iii) are equivalent. The map $a \mapsto a - z$ is a bijection of $K_0(z)$ onto itself and of $K_0(z)^{ac}$ onto itself, and $\nu(t_2 - a) = \nu(Y - (a - z))$. So $\nu(t_2 - K_0(z)) = \nu(Y - K_0(z))$, and the criterion of Lemma 9.6.1 for $t_2$ is the criterion for $Y$.

(4) By part 1, $F^\flat = k(x, \zeta, t_2)$, and $t_2$ is transcendental over $k(x, \zeta)$. By (i), the pair $(\zeta, t_2)$ is good. The field $F^\flat$ lies in cell 3 or in cell 4 (Lemma 9.39.1, part 3), so it lies in cell 3. Corollary 3.59.11 gives M($F^\flat$), and Theorem 9.37.5, part 3, gives M($F^\sharp$). Next, $F^\sharp = k(x, z, Y)$, and $Y$ is transcendental over $K_0(z)$, because $Y$ and $z$ are algebraically independent over $K_0$. By (iii), the pair $(z, Y)$ is good. In regime (A) the field $F^\sharp$ lies in cell 3 or in cell 4 (the Setting), so it lies in cell 3.

(5) If $Y$ is dense over $K_0(z)$, then $Y \in L_z \subseteq \operatorname{cl}(z)$. Then $F^\sharp = K_0(Y, z) \subseteq \operatorname{cl}(z)$ (Lemma 9.8.2, part 1), and $\tau(F^\sharp) \le 1$. $\square$

**Remark 9.61.2 (the swap in earlier sections).** The swap lemma is not new in two special cases. Proposition 9.4.15 is the case $p = 2$ for the Test 2 data of Proposition 3.59.22, and Corollary 9.20.18, case (a), is the same argument for the data of Test 2 type. The pair $(\zeta, t_2)$ is one of the natural first tests in the paragraph after Remark 9.20.26 and in Remark 9.34.12. The swap lemma shows what this pair is: it is the swapped pair $(z, Y)$ of the sharp field, moved to the flat field. So the cell question for $F^\flat$ through $(\zeta, t_2)$ is the question whether $Y$ has transcendental type over $K_0(z)$. That is condition (P2) of Theorem 9.37.12, part 2.

Status: a remark of this project from the research notes on the cell of the flat field, checked by the referee report on them.

This statement is not in Lean.

### Part B. Hahn tails

Most members of regime (A) in the handbook have the form $z = b + x'$, where $b$ is algebraic over $B$ and the tail $x'$ is a Hahn series in $\hat K_0$. A tail in $\hat K_0$ is invisible to closures. So the closure of $K_0(z)$ is the closure of $K_0(b)$, and if $Y$ is close to $K_0(b)$, then $Y$ is dense over $K_0(z)$.

**Theorem 9.61.3 (data with a Hahn tail are in cell 3).** Let $(Y, z)$ be a generalized Hahn datum with $z = b + x'$, where $x' \in \hat K_0$ and $b \in \mathbb{M}_\Gamma$. Assume that $Y$ lies in the closure of $K_0(b)$. This holds for example if $Y \in K_0(b)$ or $Y \in h(K_0(b))$.

1. The closure of $K_0(z)$ is the closure of $K_0(b)$. So the hypothesis says exactly that $Y$ is dense over $K_0(z)$.
2. $\tau(F^\sharp) = \tau(F^\flat) = 1$.
3. $F^\flat$ lies in cell 3, with the good pair $(\zeta, t_2)$, and M($F^\flat$) and M($F^\sharp$) hold. If the datum is in regime (A), then $F^\sharp$ lies in cell 3, with the good pair $(z, Y)$.

Status: a result of this project from the research notes on the cell of the flat field, checked by the referee report on them, with its repair: the hypothesis $Y \in K_0(b)$ of the notes is weakened to "$Y$ lies in the closure of $K_0(b)$", and part 1 is added, which we apply. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The field $L_z$ is closed and contains $K_0$, so it contains $\hat K_0$ and $x'$. It also contains $z$, so it contains $b = z - x'$. Hence $K_0(b) \subseteq L_z$, and $L_b \subseteq L_z$. In the same way $L_b$ contains $x'$ and $b$, so it contains $z$, and $L_z \subseteq L_b$. So $L_z = L_b$. The element $Y$ is not in $K_0(z)$, since $Y$ and $z$ are algebraically independent over $K_0$. So $Y \in L_b$ if and only if $Y$ is dense over $K_0(z)$. For the examples: a closure is complete of rank one, so it is henselian, and $h(K_0(b)) \subseteq L_b$ (Lemma 3.57.1, part 1).

(2) By part 1, $Y \in L_z \subseteq \operatorname{cl}(z)$. So $F^\sharp \subseteq \operatorname{cl}(z)$ (Lemma 9.8.2, part 1), and $\tau(F^\sharp) \le 1$. By Lemma 9.39.1, part 2, $\operatorname{dist}(Y, K_0^{ac}) = \lambda < \infty$, so $Y \notin \operatorname{cl}(\emptyset)$ (Lemma 9.8.2, part 3), and $\tau(F^\sharp) \ge 1$. Theorem 9.37.5, part 2, gives $\tau(F^\flat) = \tau(F^\sharp)$.

(3) By part 1, condition (iii) of Lemma 9.61.1 holds. Lemma 9.61.1, part 4, gives the claims. $\square$

**Corollary 9.61.4 (the listed members are in cell 3).** Take the members of regime (A) of Corollary 9.33.41, Proposition 9.33.42, Proposition 9.34.6 (with Example 9.34.7), Theorem 9.39.21, part 4, Theorem 9.41.16 and Theorem 9.44.6. For each of them $F^\flat$ and $F^\sharp$ lie in cell 3, and $\tau(F^\flat) = \tau(F^\sharp) = 1$. In particular:

1. For Example 9.34.7 the pair $(\zeta, t_2)$ is good. This answers the question of Remark 9.51.10.
2. For the members of Theorem 9.44.6, the field $F^\sharp$ of Example 9.46.8, part 5, lies in cell 3.

Status: a result of this project from the research notes on the cell of the flat field, checked by the referee report on them. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* Proposition 9.44.12 lists these members, and its proof checks that each has the form $z = b + x'$ with $x' \in \hat K_0$, as Corollary 9.51.12 also says. There are two kinds of centers. For the centers $b = \mu Z$ we have $Z^p = a_0Y + a_1$ with $a_0 \in K_0^\times$ and $a_1 \in K_0$ by (44.1), so
$$Y = \frac{(b/\mu)^p - a_1}{a_0} \in K_0(b).$$
For the centers $b = \mu\theta$ of Theorem 9.44.6, Theorem 9.44.2, part 2, and (44.1) give $\theta^p - \theta = t^p(a_0Y + a_1)$, so
$$Y = \frac{\theta^p - \theta}{t^pa_0} - \frac{a_1}{a_0} \in K_0(\theta) = K_0(b).$$
Theorem 9.61.3 gives the claims. Part 1 is the pair $(\zeta, t_2)$ of Theorem 9.61.3, part 3. $\square$

An example shows the mechanism. In Example 9.34.7, $p = 2$, $Z^2 = u_1Y$ and $z = Z + x$ with $x \in u_1k[[u_1]]$. The closure $L_z$ contains $x$, so it contains $Z = z - x$ and $Y = Z^2/u_1$. Thus $Y$ is dense over $K_0(z)$, the pair $(z, Y)$ is good, and the swap lemma moves this to the pair $(\zeta, t_2) = (z^2 + z, Y + z)$ of the flat field. Theorem 9.51.9 shows that the natural pairs $(t_2, t_1)$ and $(t_1, t_2)$ are not good for this field. So the field shows that the choice of the pair matters.

**Remark 9.61.5 (M again, and what Part B leaves).** For the members of Corollary 9.61.4, M($F^\flat$) and M($F^\sharp$) were known from Proposition 9.51.11 and Corollary 9.51.12, which rest on Section 9.10. Corollary 9.61.4 gives a second proof through cell 3 and Corollary 3.59.11, without Section 9.10. Part B does not cover case 2 of Proposition 9.44.12 in general: a datum $z = b + x'$ with $b \in B^{ac}$, $x' \in \hat K_0$ and $Y$ not in the closure of $K_0(b)$. Its cell stays open.

Status: a remark of this project from the research notes on the cell of the flat field, checked by the referee report on them.

This statement is not in Lean.

### Part C. The separation lemma and the type over $U$

Remark 9.39.10 says that if $z$ is dense or of transcendental type over $U$, then $(t_2, t_1)$ is good. Section 9.51 found that for Example 9.34.7 the type is algebraic. This part shows that the same holds for every member with a center $\mu Z$, $Z^p = a_0Y + a_1$. The tool is a lemma that separates $y$ from the field generated by an additive polynomial in $y$.

**Lemma 9.61.6 (the separation lemma).** Let $y \in \mathbb{M}_\Gamma \setminus K_0^{ac}$ with $D = \operatorname{dist}(y, K_0^{ac}) < \infty$. Let $f_0(X) = X^p + cX$ with $c \in K_0^{ac}$, where $c = 0$ or $\nu(c) \ge (p - 1)D$. Then $\nu(y - e) < D$ for each $e \in K_0^{ac}(f_0(y))$. In particular $y$ is not in the closure of $K_0^{ac}(f_0(y))$.

Status: a result of this project from the research notes on the cell of the flat field, checked by the referee report on them, with its repair to the wording of Step 1, which we apply. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* The element $y$ is not in the algebraically closed field $K_0^{ac}$, so it is transcendental over $K_0^{ac}$. We use the Gauss valuations of Lemma 9.15.2 and their reductions. From the definition there, if $g, h \in \mathbb{M}_\Gamma[X]$ satisfy $\mu_{a,\varepsilon}(g - h) > \mu_{a,\varepsilon}(h)$, then $\mu_{a,\varepsilon}(g) = \mu_{a,\varepsilon}(h)$ and $\tilde g = \tilde h$ up to a factor in $k^\times$. We call this fact (F).

Step 0. The centers. By Lemma 9.39.1, part 4(b), with $L = K_0^{ac}$, the set $\nu(y - K_0^{ac})$ has no largest element. So $\nu(y - \rho) < D$ for each $\rho \in K_0^{ac}$. Choose $c_n \in K_0^{ac}$ such that $\delta_n = \nu(y - c_n)$ increases strictly to $D$. The values $\delta_n$ lie in $\mathbb{Q}\Gamma$, so we can choose $s_n \in K_0^{ac}$ with $\nu(s_n) = \delta_n$. Let $v_n = \mu_{c_n,\delta_n}$ be the Gauss valuation with center $c_n$ and radius $\delta_n$, computed with $\omega = s_n$, and write $X = c_n + s_nX_n$. The reduction of $X_n$ is the variable $\xi$ of Lemma 9.15.2, which is transcendental over $k$.

Step 1. For large $n$, $v_n$ computes $\nu$ at $y$. Let $g \in K_0^{ac}[X]$ be nonzero. Then $g(y) \ne 0$, because $y$ is transcendental over $K_0^{ac}$. Write $g = b_0\prod_j(X - \rho_j)$ with $\rho_j \in K_0^{ac}$. By Step 0, $\nu(y - \rho_j) < D$ for each $j$, so for all large $n$ we have $\delta_n > \nu(y - \rho_j)$ for each $j$. For such $n$, $\nu(c_n - \rho_j) = \nu(y - \rho_j)$, since $\nu(y - c_n) = \delta_n$ is larger. Lemma 9.15.2, part 2, gives
$$v_n(g) = \nu(b_0) + \sum_j\min(\delta_n, \nu(c_n - \rho_j)) = \nu(b_0) + \sum_j\nu(y - \rho_j) = \nu(g(y)).$$

Step 2. The reductions of polynomials in $f_0(X)$. Since $f_0$ is additive,
$$f_0(X) = f_0(c_n) + f_0(s_nX_n) = f_0(c_n) + s_n^pT_n, \qquad T_n = X_n^p + \kappa_nX_n, \qquad \kappa_n = \frac c{s_n^{p - 1}}.$$
If $c \ne 0$, then $\nu(\kappa_n) = \nu(c) - (p - 1)\delta_n > 0$, because $\delta_n < D \le \nu(c)/(p - 1)$. If $c = 0$, then $\kappa_n = 0$. Now let $R \in \mathbb{M}_\Gamma[X]$ be nonzero. Then $R(f_0(X)) = \sum_ir_iT_n^i$ with $\sum_ir_iX^i = R(f_0(c_n) + s_n^pX)$, a nonzero polynomial. Let $r_{i_0}$ be a coefficient of least value. As a polynomial in $X_n$, $R(f_0(X))/r_{i_0}$ has coefficients of value at least $0$, and its residue is $\sum_i\overline{(r_i/r_{i_0})}\xi^{pi}$, because the residue of $T_n$ is $\xi^p$. This residue is not $0$, since its coefficient at $\xi^{pi_0}$ is $1$. So $v_n(R(f_0)) = \nu(r_{i_0})$, and the reduction of $R(f_0)$ is a nonzero element of $k[\xi^p]$, up to a factor in $k^\times$.

Step 3. Suppose that some $e \in K_0^{ac}(f_0(y))$ has $\nu(y - e) \ge D$. Write $e = G(f_0(y))/H(f_0(y))$ with $G, H \in K_0^{ac}[X]$ and $H(f_0(y)) \ne 0$. Put
$$P_1 = H(f_0(X)), \qquad P_2 = X \cdot P_1 - G(f_0(X)).$$
Then $P_1 \ne 0$, since $P_1(y) \ne 0$. Also $P_2 \ne 0$: the degree of $X \cdot P_1$ is $1$ modulo $p$, and $G(f_0(X))$ is $0$ or has a degree divisible by $p$. We have $P_1(y) = H(f_0(y))$ and $P_2(y) = H(f_0(y))(y - e)$. Choose $n$ so large that Step 1 applies to $P_1$ and to $P_2$. Then
$$v_n(P_2) - v_n(P_1) = \nu(y - e) \ge D > \delta_n = v_n(X - c_n).$$
Put $h = G(f_0(X)) - c_nP_1 = (X - c_n)P_1 - P_2$. By Lemma 9.15.2, part 1, $v_n((X - c_n)P_1) = \delta_n + v_n(P_1) < v_n(P_2)$. So by (F), $h$ and $(X - c_n)P_1 = s_nX_nP_1$ have the same reduction, which is $\xi\tilde P_1$ up to a factor in $k^\times$. Now $h = (G - c_nH)(f_0(X))$ and $P_1 = H(f_0(X))$ are polynomials in $f_0(X)$, and $h \ne 0$. By Step 2, $\tilde h$ and $\tilde P_1$ are nonzero elements of $k[\xi^p]$. So $\xi = \kappa\tilde h/\tilde P_1$ for some $\kappa \in k^\times$, and $\xi \in k(\xi^p)$. This is false, because $\xi$ is transcendental over $k$ and $[k(\xi) : k(\xi^p)] = p$.

So $\nu(y - e) < D$ for each $e \in K_0^{ac}(f_0(y))$. An element of the closure would be a limit of elements $e$ with $\nu(y - e)$ tending to $\infty$. So $y$ is not in the closure. $\square$

**Theorem 9.61.7 (the type of $z$ over $U$).** Let $(Y, z)$ be a generalized Hahn datum with $z = \mu y + x'$, where $\mu \in K_0^\times$, $x' \in \hat K_0$, and $y \in \mathbb{M}_\Gamma \setminus K_0^{ac}$ with $D = \operatorname{dist}(y, K_0^{ac}) < \infty$. Assume that
$$Y + \mu y = a \cdot f_0(y) + a'$$
with $a \in K_0^\times$, $a' \in K_0$, and $f_0 = X^p + cX$ as in Lemma 9.61.6 with $c \in K_0$.

1. $z \notin \hat U$, and $\operatorname{dist}(z, U) \le \nu(\mu) + D$.
2. $z$ has algebraic type over $U$. So the datum is in case 2 of Proposition 9.44.12.
3. $\zeta \notin \hat U$ and $t_1 \notin \hat U$, and $t_1$ has algebraic type over $U$. So neither $(t_2, t_1)$ nor $(t_1, t_2)$ is a good pair.

Status: a result of this project from the research notes on the cell of the flat field, checked by the referee report on them. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Put $C' = K_0(f_0(y))$. We have $t_2 = Y + \mu y + x' = a f_0(y) + a' + x'$, and $x' \in \hat K_0 \subseteq \hat C'$. So $t_2 \in \hat C'$, and $U \subseteq \hat U \subseteq \hat C'$. If $z \in \hat U$, then $y = (z - x')/\mu \in \hat C'$. This is false by Lemma 9.61.6, since $C' \subseteq K_0^{ac}(f_0(y))$. So $z \notin \hat U$ and $y \notin \hat C'$. By Lemma 9.44.1 and Lemma 9.61.6, $\operatorname{dist}(y, \hat C') = \operatorname{dist}(y, C') \le D$. Translation by $x' \in \hat C'$ and multiplication by $\mu \in K_0^\times$ are bijections of $\hat C'$, so $\operatorname{dist}(z, \hat C') = \nu(\mu) + \operatorname{dist}(y, \hat C') \le \nu(\mu) + D$. Since $U \subseteq \hat C'$, $\operatorname{dist}(z, U) \le \nu(\mu) + D$.

(2) Put $b = \mu y$. Then $a f_0(b/\mu) + a' - b - Y = 0$, and the left side is a polynomial of degree $p$ in $b$ over $B$. So $b \in B^{ac}$. The element $Y + b = a f_0(y) + a'$ is transcendental over $K_0$, because $y$ is transcendental over $K_0$ and $f_0$ is not constant. So Proposition 9.44.12 applies to $z = b + x'$. By part 1, $z \notin \hat U$, so case 2 holds: $z$ has algebraic type over $U$.

(3) The field $\hat U$ is henselian (Lemma 10.9.3). If $\zeta \in \hat U$, then Lemma 9.5.27, applied as in the proof of Lemma 9.61.1, part 2, with $\hat U$ in place of $\hat C$, gives $z \in \hat U$, which is false. So $\zeta \notin \hat U$, and $t_1 = \varphi(t_2) - \zeta \notin \hat U$. Now the proof of case 2 of Proposition 9.44.12 uses only three facts about its element $z$: it is algebraic over $\hat U$, it is not in $\hat U$, and $\nu(z - U)$ has no largest element. (It also uses that the values of the approximations $c_n$ are bounded below, which holds for any pseudo Cauchy sequence.) The element $t_1$ has the same three properties. It is algebraic over $\hat U$, because $t_1 = \varphi(t_2) - \varphi(z)$ and $z$ is algebraic over $\hat U$ (Proposition 9.44.12). It is not in $\hat U$. And $U(t_1) \subseteq F^\sharp$ is immediate over $U$, because $F^\sharp$ is immediate over $K_0$, so $\nu(t_1 - U)$ has no largest element (Lemma 9.2.2, part 1). So $t_1$ has algebraic type over $U$. As $t_1 \notin \hat U$, it is not dense over $U$, and the pair $(t_2, t_1)$ is not good. The pair $(t_1, t_2)$ is not good, because $t_2$ has algebraic type over $E$ (Lemma 9.39.1, part 3). $\square$

**Corollary 9.61.8 (the centers $\mu Z$).** Let $(Y, z)$ be a generalized Hahn datum with $z = \mu Z + x'$, where $\mu, a_0 \in K_0^\times$, $a_1 \in K_0$, $x' \in \hat K_0$ and $Z \in \mathbb{M}_\Gamma$ with $Z^p = a_0Y + a_1$. Put
$$D_0 = \frac{\nu(a_0) + \lambda}p, \qquad r_0 = \frac{\nu(a_0\mu)}{p - 1}.$$

1. $\operatorname{dist}(Z, K_0^{ac}) = D_0$, and it is not attained. Also $\nu(\mu) > -D_0$ and $\nu(a_0\mu) > (p - 1)D_0$.
2. $z \notin \hat U$, and $\operatorname{dist}(Z, U) \le D_0 < r_0$. The elements $z$ and $t_1$ have algebraic type over $U$, and neither $(t_2, t_1)$ nor $(t_1, t_2)$ is a good pair.
3. For the members of Proposition 9.34.6, where $a_0 = u^g$ and $a_1 = 0$, the number $r_0$ is the threshold of Corollary 9.44.13. So for every such member the branch "otherwise" of Corollary 9.44.13 holds.
4. For Example 9.34.7, $\operatorname{dist}(Z, U) = \frac12$. For the members $\mu Z + x'$ of Theorem 9.39.21, part 4, and $\mu W + x'$ of Theorem 9.41.16, $\operatorname{dist}(Z, U) = \lambda'$ and $\operatorname{dist}(W, U) = \lambda'$.

Status: a result of this project from the research notes on the cell of the flat field, checked by the referee report on them, with its repair: the value $\frac12$ for Example 9.34.7 and the failure of both natural pairs there are Theorem 9.51.9, and this corollary generalizes them and gives a second proof of the value, which we apply. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Let $\rho \in K_0^{ac}$, and put $\sigma = (\rho^p - a_1)/a_0 \in K_0^{ac}$. Then $(Z - \rho)^p = a_0Y + a_1 - \rho^p = a_0(Y - \sigma)$, so
$$\nu(Z - \rho) = \frac{\nu(a_0) + \nu(Y - \sigma)}p.$$
The field $K_0^{ac}$ is perfect, so $\sigma$ runs through all of $K_0^{ac}$ when $\rho$ does. By Lemma 9.39.1, part 2, $\nu(Y - \sigma) < \lambda$ for each $\sigma$, with the supremum $\lambda$. So $\operatorname{dist}(Z, K_0^{ac}) = D_0$, not attained. In particular $Z \notin K_0^{ac}$, and $\mu Z \notin \operatorname{cl}(\emptyset)$ (Lemma 9.8.2, part 3). By Lemma 9.44.1 with $K_0^{ac} \subseteq \operatorname{cl}(\emptyset)$, the values $\nu(\mu Z - a)$ with $a \in \operatorname{cl}(\emptyset)$ are the values with $a \in K_0^{ac}$, so they are less than $\nu(\mu) + D_0$. Since $-x' \in \operatorname{cl}(\emptyset)$, we get $0 < \nu(z) = \nu(\mu Z - (-x')) < \nu(\mu) + D_0$, so $\nu(\mu) > -D_0$. Then
$$\nu(a_0\mu) > \nu(a_0) - D_0 = (p - 1)D_0 - \lambda \ge (p - 1)D_0,$$
because $\lambda \le 0$.

(2) We have $Y + \mu Z = (Z^p + a_0\mu Z - a_1)/a_0$. So Theorem 9.61.7 applies with $y = Z$, $D = D_0$, $c = a_0\mu$, $a = 1/a_0$ and $a' = -a_1/a_0$. Its hypothesis $\nu(c) \ge (p - 1)D$ holds by part 1. Theorem 9.61.7 gives $z \notin \hat U$, the algebraic types, the failure of both pairs, and $\operatorname{dist}(z, U) \le \nu(\mu) + D_0$. Since $x' \in \hat U$, also $Z \notin \hat U$, and $\operatorname{dist}(z, U) = \operatorname{dist}(z, \hat U) = \nu(\mu) + \operatorname{dist}(Z, \hat U) = \nu(\mu) + \operatorname{dist}(Z, U)$ (Lemma 9.44.1). So $\operatorname{dist}(Z, U) \le D_0$, and $D_0 < r_0$ by part 1.

(3) Corollary 9.44.13 has $Z^p = u^gY$ and the threshold $(\nu(\mu) + g)/(p - 1) = \nu(a_0\mu)/(p - 1) = r_0$. Part 2 gives $\operatorname{dist}(Z, U) < r_0$.

(4) The partial sums of a Hahn series lie in $K_0 \subseteq U$, so they give lower bounds. For Example 9.34.7, $a_0 = u_1$, $a_1 = 0$ and $\lambda = 0$, so $D_0 = \frac12$, and the exponents of $Z$ increase to $\frac12$. So $\operatorname{dist}(Z, U) = \frac12$. For Theorem 9.39.21, part 4, and Theorem 9.41.16, the series is $Z = W = \sum_{n > n_0}c_n^{1/p}u^{f_n}$ of the one-class setting of Section 9.39, with $Z^p = u^{-g}(Y - Y_{\le n_0})$ and the exponents $f_n$ increasing to $\lambda' = (\lambda - g)/p$. So $a_0 = u^{-g}$, $a_1 = -u^{-g}Y_{\le n_0}$, $D_0 = \lambda'$, and the partial sums give $\operatorname{dist}(Z, U) \ge \lambda'$. $\square$

**Remark 9.61.9 (the converse of Remark 9.39.10 fails).** Remark 9.39.10 says: if $F^\flat$ lies in cell 4, then $z$ has algebraic type over $U$. The converse is false. For Example 9.34.7 and for every member of Theorem 9.39.21, part 4, the type of $z$ over $U$ is algebraic (Corollary 9.61.8), and $F^\flat$ lies in cell 3 (Corollary 9.61.4). This agrees with Remark 9.51.6, which already says that an algebraic type of $z$ over $U$ gives neither cell 4 nor (O2). These members have $\tau = 1$, so they say nothing about Question 9.8.26.

Status: a remark of this project from the research notes on the cell of the flat field, checked by the referee report on them.

This statement is not in Lean.

### Part D. The symmetric exchange

For members with $\tau = 2$ the tail cannot lie in $\hat K_0$ (Theorem 9.61.3), and $Y$ is never dense over $K_0(z)$ (Lemma 9.61.1, part 5). We need a transcendental type. The idea is symmetric. Write $z = b + w$, with $b$ algebraic over $B$. If no element algebraic over $B$ approximates $w$ better than $K_0$ does, and if $b$ is farther from $\operatorname{cl}(w)$ than $w$ is from $K_0$, then an isometric transport over $\operatorname{cl}(w)$ moves $K_0(z)$ into $B^{ac}$ and keeps $w$ fixed. So $K_0(z)^{ac}$ approximates $w$ no better than $K_0$ does.

**Theorem 9.61.10 (the symmetric exchange).** Let $(Y, z)$ be a generalized Hahn datum, and let $z = b + w$ with $b \in \mathbb{M}_\Gamma$. Assume:

- $Y = \beta(Q(b))$, where $Q = \sum_{i=0}^sq_iX^{p^i}$ is a nonzero additive polynomial over $K_0$ with $q_s \ne 0$, and $\beta(X) = (\alpha X + \alpha')/(\gamma X + \gamma')$ is a Moebius transformation with $\alpha, \alpha', \gamma, \gamma' \in K_0$ and $\alpha\gamma' - \alpha'\gamma \ne 0$;
- $d = \operatorname{dist}(w, K_0) < \infty$;
- (W): $\nu(w - a) < d$ for each $a \in B^{ac}$;
- (E): $\rho = \operatorname{dist}(b, \operatorname{cl}(w)) < d$.

Let $\kappa_1, \dots, \kappa_{p^s}$ be the roots of $Q$ in $K_0^{ac}$, with multiplicity, and put
$$\phi_Q(m) = \nu(q_s) + \sum_j\min(m, \nu(\kappa_j)).$$

1. $b \in B^{ac}$, and $K_0(b)^{ac} = B^{ac}$.
2. $\nu(w - e) < d$ for each $e \in K_0(z)^{ac}$. So $\operatorname{dist}(w, K_0(z)) = d$, and $w$ has transcendental type over $K_0(z)$.
3. $\operatorname{dist}(Q(w), K_0(z)) = \phi_Q(d)$, and $Q(w)$ has transcendental type over $K_0(z)$.
4. $Y$ has transcendental type over $K_0(z)$.
5. $(z, Y)$ and $(\zeta, t_2)$ are good pairs that generate $F^\sharp$ and $F^\flat$. So $F^\flat$ lies in cell 3, and M($F^\flat$) and M($F^\sharp$) hold. If the datum is in regime (A), then $F^\sharp$ lies in cell 3.

Status: a result of this project from the research notes on the cell of the flat field, checked by the referee report on them, with its repair: "cell 3 or cell 4" is cited from Proposition 9.20.5, part 4, which we apply. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) We have $Q(b) = \beta^{-1}(Y) \in B$, and $Q$ is not constant, so $b \in B^{ac}$. Also $Y = \beta(Q(b)) \in K_0(b)$. Hence $K_0(b)^{ac} = B^{ac}$.

(2) Put $M = \operatorname{cl}(w)$. It is complete and algebraically closed, and it contains $K_0$ and $w$ (Lemma 9.8.2, part 1). Translation by $w$ is an isometric bijection of $M$, so $\operatorname{dist}(z, M) = \operatorname{dist}(b, M) = \rho < d < \infty$, and $z \notin M$. Since $\operatorname{dist}(w, K_0) = d > \rho$, there is $c \in K_0$ with $\nu(w - c) > \rho$. Put $a = b + c$. Then $\nu(z - a) = \nu(w - c) > \rho$. Lemma 9.8.3, part 2, with $s = z$, gives an isometric isomorphism $\hat\psi$ from the closure of $M(z)^{ac}$ onto the closure of $M(a)^{ac}$, with $\hat\psi = \mathrm{id}$ on $M$ and $\hat\psi(z) = a$. It maps $K_0(z)$ onto $K_0(a) = K_0(b)$, because $c \in K_0$. So it maps each element of $K_0(z)^{ac}$ to an element algebraic over $K_0(b)$, that is, into $B^{ac}$ by part 1. Let $e \in K_0(z)^{ac}$. Since $\hat\psi(w) = w$ and $\hat\psi$ is isometric,
$$\nu(w - e) = \nu(\hat\psi(w) - \hat\psi(e)) = \nu(w - \hat\psi(e)) < d$$
by (W). Since $K_0 \subseteq K_0(z)$, $\operatorname{dist}(w, K_0(z)) \ge d$. So $\operatorname{dist}(w, K_0(z)) = d$, and Lemma 9.6.1, part 2, gives the transcendental type. In particular $w \notin K_0(z)^{ac}$.

(3) Upper bound. Let $f \in K_0(z)^{ac}$, and let $\rho_0$ be a root of $Q(X) - f$. Then $\rho_0 \in K_0(z)^{ac}$. Since $Q$ is additive, $Q(X) - f = Q(X) - Q(\rho_0) = Q(X - \rho_0)$, so the roots of $Q(X) - f$ are the elements $\rho_0 + \kappa_j$. Choose $\rho_0$ among them with $m = \nu(w - \rho_0)$ as large as possible. By part 2, $m < d$. For each $j$, $\nu(w - \rho_0 - \kappa_j) \ge \min(m, \nu(\kappa_j))$, and $\nu(w - \rho_0 - \kappa_j) \le m$ by the choice of $\rho_0$. If $\nu(\kappa_j) < m$, the first inequality is an equality. If $\nu(\kappa_j) \ge m$, both bounds are $m$. So $\nu(w - \rho_0 - \kappa_j) = \min(m, \nu(\kappa_j))$, and
$$\nu(Q(w) - f) = \nu(q_s) + \sum_j\nu(w - \rho_0 - \kappa_j) = \phi_Q(m).$$
The root $0$ of $Q$ contributes the term $m$, so $\phi_Q$ is strictly increasing and continuous. Hence $\nu(Q(w) - f) < \phi_Q(d)$.

Lower bound. For $c \in K_0$ we have $Q(c) \in K_0$ and $Q(w) - Q(c) = Q(w - c)$. The computation above, with $f = Q(c)$, gives $\nu(Q(w) - Q(c)) = \phi_Q(m_c)$ with $m_c \ge \nu(w - c)$. Since $\phi_Q$ is increasing and continuous, the supremum over $c \in K_0$ is at least $\phi_Q(d)$. So $\operatorname{dist}(Q(w), K_0(z)) = \phi_Q(d)$, each element algebraic over $K_0(z)$ stays below it, and Lemma 9.6.1, part 2, gives the transcendental type.

(4) We have $Y = \beta(Q(z - w)) = \beta(Q(z) - Q(w)) = R(Q(w))$, where $R(X) = \beta(Q(z) - X)$ lies in $K_0(z)(X)$ and is not constant. Lemma 9.4.7 over $K_0(z)$ gives the transcendental type of $Y$.

(5) By part 4, condition (iii) of Lemma 9.61.1 holds. Lemma 9.61.1, part 4, gives the claims. $\square$

**Remark 9.61.11 (on the hypotheses of the exchange).**

1. If $\tau(F^\sharp) = 2$, then $b \notin \operatorname{cl}(w)$. Otherwise $z = b + w$ and $Y = \beta(Q(b))$ lie in $\operatorname{cl}(w)$, and $F^\sharp \subseteq \operatorname{cl}(w)$. So for $\tau = 2$ the number $\rho$ is finite, and (E) is the inequality $\rho < d$.
2. (W) gives $w \notin \operatorname{cl}(Y)$, since it gives $\operatorname{dist}(w, B^{ac}) \le d < \infty$ (Lemma 9.8.2, part 3). (W) is the quantitative form of this: no element algebraic over $B$ approximates $w$ better than $K_0$ does.
3. The relation to Theorem 9.37.12. There $b^q = \beta_0(Y)$ for a Moebius transformation $\beta_0$ over $K_0$. So $Y = \beta(Q(b))$ with $\beta = \beta_0^{-1}$, which is again a Moebius transformation, and $Q = X^q$. Condition (b) of Theorem 9.37.12, part 3, says that $\nu(b - a) < \Lambda^*$ for each $a \in K_0(w)^{ac}$, with $\Lambda^* = \operatorname{dist}(b, K_0)$. It gives $b \notin \operatorname{cl}(w)$, and Lemma 9.44.1 gives $\rho \le \Lambda^*$. Since $K_0 \subseteq \operatorname{cl}(w)$, also $\rho \ge \Lambda^*$. So under (b), $\rho = \Lambda^*$. Hence (b), (W) and $\Lambda^* < d < \infty$ give the hypotheses of Theorem 9.61.10. If $d = \infty$, then $w \in \hat K_0$ and $Y \in K_0(b)$, and Theorem 9.61.3 applies instead. Theorem 9.37.12, part 2, says that (P2) holds if and only if $w^q$ has transcendental type over $K_0(z)$. Part 3 of Theorem 9.61.10 computes this type, with $\phi_Q(m) = qm$.
4. The hypotheses (W) and (E) depend on the decomposition $z = b + w$, as condition (b) of Theorem 9.37.12 does (Example 9.37.15). Corollary 9.61.12, part 2, gives an instance.

Status: a remark of this project from the research notes on the cell of the flat field, checked by the referee report on them, with its repair to item 3: the transformation of Theorem 9.37.12 is a Moebius transformation, not only an affine one, the hypothesis $d < \infty$ is added, and $\rho = \Lambda^*$ under (b) is recorded, which we apply.

This statement is not in Lean.

**Corollary 9.61.12 (cell 3 for the known data with $\tau = 2$).**

1. The fields of Theorem 9.34.8 ($p = 2$), and of its variant for $p = 3$ with $Z^3 = u_1Y$: $F^\flat$ and $F^\sharp$ lie in cell 3, and $\operatorname{dist}(Y, K_0(z)) = p - 1$.
2. Example 9.37.15: $F^\flat$ and $F^\sharp$ lie in cell 3. Theorem 9.61.10 applies to the decomposition $z = Z' + v$, with $Z' = (1 + u_1)Z$. For the decomposition $z = Z + w$ with $w = u_1Z + v$, condition (W) fails.
3. The data of Theorem 9.53.18: $F^\flat$ and $F^\sharp$ lie in cell 3.
4. Proposition 9.37.13: let $w$ satisfy (W), with $d = \operatorname{dist}(w, K_0)$ and $\Lambda^* < d < \infty$, and let condition (b) of Theorem 9.37.12 hold. Then $F^\flat$ lies in cell 3. Without (W), the cell of $F^\flat$ is open.

All data in parts 1 to 3 are in regime (A) and have $\tau(F^\sharp) = 2$. Property M was known for them (Corollary 9.34.11, Example 9.37.15 and Theorem 9.53.19). The cells are new. Over $\overline{\mathbb{F}}_p$, Theorem 9.67.10 gives data of the kind of part 3 with M when $\tau = 2$, without (Gen). Their cell needs (E), which is not known there.

Status: a result of this project from the research notes on the cell of the flat field, checked by the referee report on them, with its repairs: part 3 cites Theorem 9.53.18 and step (i) of its proof for (W), and the proof of Theorem 9.53.19, part 3, for (E), and part 4 has the form of Remark 9.61.11, item 3, which we apply. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* In each part we check the hypotheses of Theorem 9.61.10. We use one remark several times. If $\nu(b - a) < r$ for each $a \in K_0(w)^{ac}$, then $b \notin \operatorname{cl}(w)$, and $\rho = \operatorname{dist}(b, K_0(w)^{ac}) \le r$ by Lemma 9.44.1, because $\operatorname{cl}(w)$ is the closure of $K_0(w)^{ac}$.

(1) Theorem 9.34.8 gives a generalized Hahn datum (Section 9.37) in regime (A) with $\tau = 2$, and $Z^p = u_1Y$ with $\nu(u_1) = 1$. Take $b = Z$, $Q = X^p$ and $\beta(X) = X/u_1$. (W): step (i) of the proof of Theorem 9.34.8 gives $\nu(w - a) < 1$ for each $a \in B^{ac}$, and the partial sums of $w$, whose exponents increase to $1$, give $d = 1$. (E): Lemma 9.8.13 with $S = \{w\}$ and $\theta = Y$, as in step (ii) of that proof, gives $\nu(Y - a) < 0$ for each $a \in K_0(w)^{ac}$. For such $a$, also $a^p/u_1 \in K_0(w)^{ac}$, and
$$p\,\nu(Z - a) = \nu(Z^p - a^p) = \nu(u_1Y - a^p) = 1 + \nu(Y - a^p/u_1) < 1.$$
So $\rho \le 1/p < 1 = d$. Theorem 9.61.10 gives the cells. For $Q = X^p$ all roots are $0$, so $\phi_Q(m) = pm$, and $\operatorname{dist}(w^p, K_0(z)) = p$. Since $Y = (z - w)^p/u_1 = (z^p - w^p)/u_1$, $\operatorname{dist}(Y, K_0(z)) = p - 1$. The variant for $p = 3$ is the same, with the same $w$: Section 9.34 says that Lemma 9.8.13 holds for $p = 3$.

(2) Example 9.37.15, part 1, gives regime (A) and $\tau = 2$. Take $b = Z'$, $w = v$, $Q = X^2$ and $\beta(X) = X/((1 + u_1)^2u_1)$, so that $\beta(Z'^2) = Z^2/u_1 = Y$. (W): Lemma 9.8.13 with $S = \{Y\}$ and $\theta = v$ gives $\nu(v - a) < 2$ for each $a \in B^{ac}$, because the coefficients $r_n$ of $v$ at the exponents $2 - \lambda^n$, which increase to $2$, are algebraically independent over $k_Y$. The partial sums give $d = 2$. (E): Lemma 9.8.13 with $S = \{v\}$ and $\theta = Y$ gives $\nu(Y - a) < 0$ for each $a \in K_0(v)^{ac}$. As in part 1, $2\nu(Z' - a) = 1 + \nu(Y - a^2/((1 + u_1)^2u_1)) < 1$, because $\nu(1 + u_1) = 0$. So $\rho \le \frac12 < 2$. For the other decomposition, $d = \operatorname{dist}(u_1Z + v, K_0) = \frac32$, and $a = u_1Z \in B^{ac}$ has $\nu(w - a) = \nu(v) = 3 - \sqrt2 > \frac32$ (Exercise 7). So (W) fails.

(3) Theorem 9.53.18 gives a generalized Hahn datum in regime (A) with $\tau = 2$ (its parts 1, 2 and 4). Take $b = \mu\theta$, $w = w'$, $Q(X) = \mu^{-p}X^p - \mu^{-1}X$ and $\beta(X) = X/(t^pa_0) - a_1/a_0$. Then $Q(\mu\theta) = \theta^p - \theta = t^p(a_0Y + a_1)$ by Theorem 9.44.2, part 2, and (44.1), so $\beta(Q(b)) = Y$. (W) and $d = \Lambda_w$: step (i) of the proof of Theorem 9.53.18. (E): the proof of Theorem 9.53.19, part 3, condition (b), gives $\nu(\mu\theta - a) < \Lambda_\theta$ for each $a \in K_0(w')^{ac}$, so $\rho \le \Lambda_\theta$. The proof of condition (a) there gives $\Lambda_\theta < \nu(\mu) < l_1$, and $l_1 < \Lambda_w$ since the $l_n$ increase strictly. So $\rho < d$.

(4) This is Remark 9.61.11, item 3, with Theorem 9.61.10. $\square$

### Part E. Bases with an Artin-Schreier root

The bases of Sections 9.33 to 9.53 have a purely inseparable root $Z$ of $Y$. Here is a different kind of base. Take a series $A$ with exponents that increase to $0$ and put $Y = \varphi(A)$. Then the Artin-Schreier root $A$ of $Y$ is a second limit of the same pseudo Cauchy sequence as $A + 1$, and this makes $h(B)$ not algebraically maximal. These bases carry members of regime (A) with $\tau = 1$ and with $\tau = 2$, and Parts B to D place them in cell 3. The theorem below is self-contained: it uses only Kaplansky's lemma, Theorem 9.37.2 and the results of this section.

**Theorem 9.61.13 (bases with an Artin-Schreier root).** Let $e_1 > e_2 > \cdots$ be positive elements of $\Gamma$ with $e_k > pe_{k+1}$ for each $k$, let $c_k \in k^\times$, and put
$$A = \sum_{k \ge 1}c_ku^{-e_k}, \qquad Y = \varphi(A) = \sum_{k \ge 1}c_k^pu^{-pe_k} - \sum_{k \ge 1}c_ku^{-e_k}.$$

1. $Y$ satisfies Definition 9.37.1, part 1, with $\lambda = 0$. Also $\nu(A - c) < 0$ for each $c \in B$, the distance $\operatorname{dist}(A, B) = 0$ is not attained, and $L(A)/L$ is an immediate extension of degree $p$. So $L = h(B)$ is not algebraically maximal.
2. ($\tau = 1$.) Let $\mu$ be a monomial of $K_0$ with $\nu(\mu) > e_1$. Let $x'' \in H$ be transcendental over $K_0(A)$ with $\nu(x'') > \nu(\mu)$. Then $(Y, \mu A + x'')$ is a generalized Hahn datum in regime (A), with $\operatorname{dist}(z, B) = \nu(\mu)$, not attained. Such elements exist in $\hat K_0$. For $z = \mu A + x'$ with $x' \in \hat K_0$: $\tau(F^\sharp) = 1$, $F^\flat$ and $F^\sharp$ lie in cell 3, $\operatorname{dist}(A, K_0^{ac}) = 0$, and $z$ has algebraic type over $U$.
3. ($\tau = 2$.) Let $w = \sum_nr_nu^{l_n}$ with $r_n \in k^\times$ and $l_n \in \Gamma$ increasing strictly to $L_w < \infty$, with $l_1 > \nu(\mu)$. Assume (W): $\nu(w - a) < L_w$ for each $a \in B^{ac}$. For a monomial $m$ of $K_0$ with $\nu(m) \ge 0$ put $z_m = \mu A + mw$. Then $(Y, z_m)$ is a generalized Hahn datum in regime (A), with $\operatorname{dist}(z_m, B) = \nu(\mu)$.
   - (i) If $A \in \operatorname{cl}(w)$, then $\tau(F^\sharp) \le 1$ for every $m$.
   - (ii) If $A \notin \operatorname{cl}(w)$, then $\tau(F^\sharp) = 2$ for every $m$. Put $\rho_A = \operatorname{dist}(A, \operatorname{cl}(w)) < \infty$. If $\nu(m) + L_w > \nu(\mu) + \rho_A$, then $F^\flat$ and $F^\sharp$ lie in cell 3, and M holds for both.
4. (Generic coefficients.) Let $k$ be algebraically closed and contain the $c_k$ and the $r_n$, and let all the $c_k$ and $r_n$ together be algebraically independent over $\mathbb{F}_p$. Then (W) holds, $A \notin \operatorname{cl}(w)$, and $\rho_A = 0$. So for every monomial $m$ with $\nu(m) \ge 0$, including $m = 1$, the datum $(Y, z_m)$ has $\tau = 2$, and $F^\flat$ and $F^\sharp$ lie in cell 3.

Status: a result of this project from the research notes on the cell of the flat field, checked by the referee report on them, with its repairs: the citation for $\operatorname{dist}(A, K_0^{ac}) = 0$, the existence of the tail in $\hat K_0$, and the sharper form of part 3(ii), with $\tau = 2$ for every $m$ and $\rho_A = 0$ in part 4, which we apply. Part 1 with $c_k = 1$ is also in Theorem 9.57.7, parts 2 and 3, which proves it by another route; the proof here does not use Section 9.57. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Since $e_k > pe_{k+1}$, the exponents interleave:
$$-pe_1 < -e_1 < -pe_2 < -e_2 < \cdots,$$
and they increase strictly to $0$, because $e_k < e_1/p^{k-1}$. The coefficients $c_k^p$ and $-c_k$ are not $0$. So $Y$ satisfies Definition 9.37.1, part 1, with $\lambda = 0$. The same holds for $A$. By Theorem 9.37.2, part 3, $A$ is transcendental over $K_0$, of transcendental type over $K_0$, and $\operatorname{dist}(A, K_0) = 0$ is not attained. The partial sums $A_M = \sum_{k \le M}c_ku^{-e_k}$ lie in $K_0$, and $\nu(A - A_M) = -e_{M+1}$ increases to $0$. So they form a pseudo Cauchy sequence with the limit $A$ whose values are cofinal in $\nu(A - K_0)$, and it is of transcendental type (Lemma 3.58.4, part 2).

The element $A + 1$ is a second limit: $\nu(A + 1 - A_M) = \nu(A - A_M)$, since $\nu(1) = 0 > -e_{M+1}$. By Lemma 3.58.3, part 3, $\nu(f(A)) = \nu(f(A + 1))$ for each nonzero $f \in K_0[X]$, since both are the eventual value of $\nu(f(A_M))$. So the automorphism $s$ of $K_0(A)$ over $K_0$ with $s(A) = A + 1$ preserves $\nu$. Since $\varphi(A + 1) = \varphi(A)$, $s$ fixes $Y$, and so it fixes $B$ pointwise.

Let $c \in B$. If $\nu(A - c) > 0$, then $\nu(A + 1 - c) = \nu(s(A - c)) > 0$, and $\nu(1) \ge \min(\nu(A + 1 - c), \nu(A - c)) > 0$, which is false. If $\nu(A - c) = 0$, let $r \in k^\times$ be the residue of $A - c$. Then $c + r \in B$ and $\nu(A - (c + r)) > 0$, which is false as before. So $\nu(A - c) < 0$. The partial sums $A_M \in B$ give $\operatorname{dist}(A, B) = 0$, not attained.

The field $L = h(B)$ lies in $\hat B$ (Lemma 3.57.1, part 1), and $\hat B \subseteq H$, because $H$ is complete. If $A \in L$, then $\operatorname{dist}(A, B) = \infty$, which is false. So $A \notin L$, and the polynomial $X^p - X - Y$, whose roots are $A + i$ with $i \in \mathbb{F}_p$, has no root in $L$. An Artin-Schreier polynomial without a root is irreducible, so $[L(A) : L] = p$. The field $L(A)$ lies in $H$, and every field between $K_0$ and $H$ has the value group $\Gamma$ and the residue field $k$. So $L(A)/L$ is immediate, and $L$ is not algebraically maximal.

(2) First the general claim, for any $x''$ as stated. Put $z = \mu A + x''$. Then $\nu(\mu A) = \nu(\mu) - e_1 > 0$ and $\nu(x'') > \nu(\mu) > \nu(\mu A)$, so $\nu(z) = \nu(\mu) - e_1 > 0$. Since $Y = \varphi(A)$, the element $A$ is algebraic over $B$, and $B(A) = K_0(A)$. If $z$ were algebraic over $B$, then $x'' = z - \mu A$ would be algebraic over $K_0(A)$, which is false. So $z$ is transcendental over $B$, and $Y$ and $z$ are algebraically independent over $K_0$. The field $K_0(Y, z)$ lies in $H$, so it is immediate over $K_0$. So $(Y, z)$ is a generalized Hahn datum. For $c \in B$, part 1 gives
$$\nu(\mu A - c) = \nu(\mu) + \nu(A - c/\mu) < \nu(\mu) < \nu(x''),$$
so $\nu(z - c) = \nu(\mu A - c)$. With the elements $\mu A_M \in K_0$ this gives $\operatorname{dist}(z, B) = \nu(\mu)$, not attained. The type of $z$ over $B$ is not transcendental: $\mu A \in B^{ac}$ and $\nu(z - \mu A) = \nu(x'') > \nu(\mu)$, against Lemma 9.6.1, part 1. It is not dense, since the distance is finite. Since $B(z)$ is immediate over $B$, the type is algebraic (as in step (v) of the proof of Theorem 9.34.8). So the datum is in regime (A).

Existence. The field $K_0(A)$ has finite transcendence degree over $k$. The argument of the paragraph after the proof of Proposition 9.33.40, with $K_0(A)$ in place of $B_\eta(z')$, gives $x' \in u^{Ng_1}k[[u^{g_1}]]$ transcendental over $K_0(A)$, for any integer $N$ with $Ng_1 > \nu(\mu)$. Then $\nu(x') > \nu(\mu)$, and $x' \in \hat K_0$ by step (a) of the proof of Theorem 9.44.6.

Now let $x' \in \hat K_0$. Since $Y = \varphi(\mu A/\mu) \in K_0(\mu A)$, Theorem 9.61.3 with $b = \mu A$ gives $\tau(F^\sharp) = 1$ and the cells. The distance $\operatorname{dist}(A, K_0^{ac})$: by part 1, $A$ has transcendental type over $K_0$ with the finite distance $0$, so Lemma 9.6.1, parts 1 and 3, give $\nu(A - c) < 0$ for each $c \in K_0^{ac}$ and $\operatorname{dist}(A, K_0^{ac}) = 0$. This is the argument of the proof of Lemma 9.39.1, part 2, which uses only that $A$ has the form of Definition 9.37.1, part 1. Last, $Y + \mu A = A^p + (\mu - 1)A$. So Theorem 9.61.7 applies with $y = A$, $D = 0$, $f_0 = X^p + (\mu - 1)X$, $a = 1$ and $a' = 0$. Its hypothesis holds: $\nu(\mu - 1) = 0 \ge (p - 1) \cdot 0$, since $\nu(\mu) > 0$. So $z$ has algebraic type over $U$.

(3) The partial sums of $w$ lie in $K_0$, so $\operatorname{dist}(w, K_0) = L_w$ by (W). By (W), $w \notin B^{ac}$, since $a = w$ would give $\nu(w - a) = \infty$. So $mw$ is transcendental over $K_0(A)$, whose algebraic closure is $B^{ac}$. Also $\nu(mw) = \nu(m) + l_1 > \nu(\mu)$ and $mw \in H$. So the general claim of part 2, with $x'' = mw$, gives the datum, regime (A) and the distance.

(i) If $A \in \operatorname{cl}(w)$, then $Y = \varphi(A) \in \operatorname{cl}(w)$ and $z_m \in \operatorname{cl}(w)$, so $F^\sharp \subseteq \operatorname{cl}(w)$.

(ii) Let $A \notin \operatorname{cl}(w)$. Then $\rho_A < \infty$, since $\operatorname{cl}(w)$ is complete. First, $w \notin \operatorname{cl}(Y)$ (Remark 9.61.11, item 2). Next, $Y \notin \operatorname{cl}(w)$: otherwise the algebraically closed field $\operatorname{cl}(w)$ contains $K_0(Y)$ and so the root $A$ of $X^p - X - Y$. If $z_m \in \operatorname{cl}(Y)$, then $mw = z_m - \mu A \in \operatorname{cl}(Y)$, since $A \in B^{ac}$, and $w \in \operatorname{cl}(Y)$, which is false. If $Y \in \operatorname{cl}(z_m)$, then $A$, $mw = z_m - \mu A$ and $w$ lie in $\operatorname{cl}(z_m)$. So $Y$ and $w$ lie in $\operatorname{cl}(z_m)$ while neither lies in the closure of the other, against Theorem 9.8.4. By Lemma 9.8.5 with $(s_1, s_2) = (Y, z_m)$, $\tau(F^\sharp) = 2$.

For the cells we apply Theorem 9.61.10 with $b = \mu A$, $mw$ in place of $w$, $Q(X) = \mu^{-p}X^p - \mu^{-1}X$ and $\beta = \mathrm{id}$. Then $Q(\mu A) = A^p - A = Y$. The distance is $d = \operatorname{dist}(mw, K_0) = \nu(m) + L_w < \infty$. (W) for $mw$: for $a \in B^{ac}$, $\nu(mw - a) = \nu(m) + \nu(w - a/m) < \nu(m) + L_w$. (E): $\operatorname{cl}(mw) = \operatorname{cl}(w)$, since $m \in K_0^\times$, and $\operatorname{dist}(\mu A, \operatorname{cl}(w)) = \nu(\mu) + \rho_A$, since multiplication by $\mu$ is a bijection of $\operatorname{cl}(w)$. So (E) is the inequality $\nu(\mu) + \rho_A < \nu(m) + L_w$. Theorem 9.61.10, part 5, gives the cells and M.

(4) We use Lemma 9.9.1, part 3, which holds for every $p$ and $\Gamma$ (Remark 9.53.17). The field $k_Y$ is the algebraic closure in $k$ of $\mathbb{F}_p(c_k : k \ge 1)$, and the coefficients $r_n$ of $w$ at the exponents $l_n$ are algebraically independent over it. With $S = \{Y\}$ and $\theta = w$, the lemma gives $\nu(w - a) < L_w$ for each $a \in B^{ac}$, which is (W). The field $k_w$ is the algebraic closure of $\mathbb{F}_p(r_n : n \ge 1)$, and the coefficients $c_k$ of $A$ at the exponents $-e_k$, which increase to $0$, are algebraically independent over it. With $S = \{w\}$ and $\theta = A$, the lemma gives $\nu(A - a) < 0$ for each $a \in K_0(w)^{ac}$, and $A \notin \operatorname{cl}(w)$. By Lemma 9.44.1, $\rho_A \le 0$. Since $K_0 \subseteq \operatorname{cl}(w)$, $\rho_A \ge \operatorname{dist}(A, K_0) = 0$. So $\rho_A = 0$, and the condition of part 3(ii) is $\nu(m) + L_w > \nu(\mu)$. It holds for $\nu(m) \ge 0$, because $L_w > l_1 > \nu(\mu)$. $\square$

An example. Let $p = 3$ and $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, with $g_1 = 1$ and $g_2 = \sqrt2$. Take the quadratic unit $\beta = 3 - 2\sqrt2$, which is the unit of E7 in Example 9.33.38. Then $\beta^2 = 17 - 12\sqrt2$, $\beta^4 = 577 - 408\sqrt2$ and $\beta^{-4} = 577 + 408\sqrt2$, because $577^2 - 2 \cdot 408^2 = 1$. Put $e_k = \beta^{4k}$, $\mu = u$ and $l_n = 2 - \beta^n$. Then:

- $e_k/e_{k+1} = \beta^{-4} > 3$, so $e_k > 3e_{k+1}$;
- $e_1 = \beta^4 < 1 = \nu(\mu)$;
- the $l_n$ lie in $\Gamma$ and increase strictly to $L_w = 2$, and $l_1 = 2 - \beta = 2\sqrt2 - 1 > 1 = \nu(\mu)$.

Let $k$ be the algebraic closure of $\mathbb{F}_3(c_k, r_n : k, n \ge 1)$ with independent elements $c_k$ and $r_n$. Then $z = uA + w$ gives a datum in regime (A) with $\tau = 2$ whose flat and sharp fields lie in cell 3.

**Remark 9.61.14 (what these bases show).** The coefficients of $Y = \varphi(A)$ are the elements $c_k^p$ and $-c_k$, so they are algebraically dependent over $\mathbb{F}_p$, also when the $c_k$ are independent. So Lemma 9.9.1 does not apply to $Y$ itself, and the proofs above work with $A$. For these bases $L = h(B)$ is not algebraically maximal (part 1), as it must be, since regime (A) is not empty (Propositions 9.33.40 and 9.39.7). With generic coefficients the bases carry members of regime (A) with $\tau = 2$, and all of them lie in cell 3. Section 9.57 studies the same bases with $c_k = 1$ (Theorem 9.57.7 and Example 9.57.8): it shows that the removal lemma fails there, and it leaves the cell of their members open. For these coefficients Theorem 9.61.13, part 2, puts the members $\mu A + x'$ with $x' \in \hat K_0$ in cell 3, and What stays open, item 2, below describes the members with $\tau = 2$.

Status: a remark of this project from the research notes on the cell of the flat field, checked by the referee report on them.

This statement is not in Lean.

### Part F. The consequence for (O2)

By Theorem 9.37.7, every field of (O2) comes from a generalized Hahn datum in regime (A) with $\tau = 2$. The results above restrict the shape of such a datum.

**Corollary 9.61.15 (the shape of an (O2) datum).** Let $F$ lie in (O2), and let $(Y, z)$ be the generalized Hahn datum of Theorem 9.37.7, part 1, so that $F^\sharp \cong F$, and $F^\sharp$ and $F^\flat$ lie in (O2). Then:

1. $\tau(F^\sharp) = \tau(F^\flat) = 2$, the datum is in regime (A), and $F^\sharp$ and $F^\flat$ lie in cell 4.
2. $Y$ has algebraic type over $K_0(z)$. So neither $(z, Y)$ nor $(\zeta, t_2)$ is a good pair.
3. $z$ has algebraic type over $U$, and $(t_2, t_1)$ is not a good pair.
4. There is no decomposition $z = b + x'$ with $x' \in \hat K_0$ and $Y$ in the closure of $K_0(b)$.
5. For every decomposition $z = b + w$ with $Y = \beta(Q(b))$, with $\beta$ and $Q$ as in Theorem 9.61.10, and with $d = \operatorname{dist}(w, K_0) < \infty$: (W) fails, or $\rho = \operatorname{dist}(b, \operatorname{cl}(w))$ is finite and $\rho \ge d$.

Status: a result of this project from the research notes on the cell of the flat field, checked by the referee report on them, with its repair: part 4 has the form of Theorem 9.61.3, which we apply. The proof has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The fields of (O2) lie in cell 4 and have $\tau = 2$ (Remark 9.19.1). Theorem 9.37.7, part 3, gives regime (A).

(2) By Lemma 9.61.1, part 5, $Y$ is not dense over $K_0(z)$. If $Y$ had transcendental type over $K_0(z)$, then Lemma 9.61.1, part 4, would put $F^\flat$ in cell 3. The field $K_0(z, Y) = F^\sharp$ is immediate over $K_0(z)$, so $\nu(Y - K_0(z))$ has no largest element (Lemma 9.2.2, part 1), and the type is algebraic. The pair $(z, Y)$ is good if and only if (iii) of Lemma 9.61.1 holds, and so is $(\zeta, t_2)$, by (i) of that lemma.

(3) The field $F^\flat = U(t_1)$ lies in cell 4, so no good pair generates it (Proposition 9.20.6). In particular $(t_2, t_1)$ is not good. By Remark 9.39.10, $z$ has algebraic type over $U$.

(4) Theorem 9.61.3 would give $\tau = 1$.

(5) By Remark 9.61.11, item 1, $\rho$ is finite. If (W) held and $\rho < d$, then Theorem 9.61.10 would put $F^\flat$ in cell 3. $\square$

When the center $b$ lies in $F^h$, Section 9.67 says more. Then (W) for $w$ alone excludes (O2), with no condition on $\rho$ (Corollary 9.67.5, part 1), each of $b$ and $w$ has the algebraic type over the field generated by the other (Proposition 9.67.4, part 5), and the first levels $h(K_0(b))$ and $h(K_0(w))$ are not algebraically maximal (Corollary 9.67.6).

**Remark 9.61.16 (a sufficient condition, and the new cells).** By Theorem 9.37.7, (O2) is empty if and only if M($F^\flat$) holds for every generalized Hahn datum in regime (A) with $\tau(F^\sharp) = 2$. By the swap lemma, a sufficient condition is that $Y$ has transcendental type over $K_0(z)$ for every such datum, since then $F^\flat$ lies in cell 3. The condition is not necessary: a field of cell 4 can have M, and Question 9.8.26 asks whether this happens with $\tau = 2$. So the cell question for the flat field in regime (A) becomes one question about the sharp field, the type of $Y$ over $K_0(z)$. This is (P2) of Theorem 9.37.12.

The cells found in this section are new for these families: the members of Corollary 9.61.4 (with $\tau = 1$), Theorem 9.34.8 and its variant for $p = 3$, Example 9.37.15, the data of Theorem 9.53.18, and the members of Theorem 9.61.13, parts 2, 3(ii) and 4. Property M was known for all of them except the members of Theorem 9.61.13. The section does not cover the members of regime (A) that Propositions 9.20.24 and 9.33.40 give without an explicit form, or case 2 of Proposition 9.44.12 with $Y$ not in the closure of $K_0(b)$.

Status: a remark of this project from the research notes on the cell of the flat field, checked by the referee report on them, with its repair: the list of families replaces a claim about all known members, which we apply.

This statement is not in Lean.

### What stays open

1. The cell of $F^\flat$ for data in regime (A) with $\tau(F^\sharp) = 2$ and $Y$ of algebraic type over $K_0(z)$. By Corollary 9.61.15 such data have no decomposition with (W) and (E). Natural test cases are: (α) data whose center $b$ is not of the Moebius-additive shape, for example $b$ separable of degree larger than $p$ over $B$; (β) data with additive centers where (W) fails for every choice of $b$, which needs relations between the coefficients of $Y$ and $w$; (γ) the members of Theorem 9.61.13, part 3(ii), with $\tau = 2$ and $\nu(m) + L_w \le \nu(\mu) + \rho_A$. These members have M (Corollary 9.67.5, part 3); only the cell is open.
2. Theorem 9.61.13 with $c_k \in \overline{\mathbb{F}}_p$, for example $c_k = 1$ as in Theorem 9.57.7, and $w = \sum_nr_nu^{l_n}$ with $r_n$ algebraically independent over $\mathbb{F}_p$. Then (W) holds, by the proof of part 4. Is $A \notin \operatorname{cl}(w)$? This is a question of exchange for the closure operator $\operatorname{cl}$. Question 9.8.24 concerns the different relation "algebraic over $L_u$", and a positive answer to it does not decide this. Over $\overline{\mathbb{F}}_p$ itself, Theorem 9.67.10, part 5, gives (W) for uncountably many $w$ with $r_n$ in a two-element set, with no generic $r_n$, and these members have M when $\tau = 2$. The automorphism argument of Remark 9.53.21 applies to it: if $A \in \operatorname{cl}(w)$, then $A \in \operatorname{cl}(\sigma w)$ for each automorphism $\sigma$ of $k$ over $\overline{\mathbb{F}}_p$. It is the analogue for these bases of What stays open, item 3, of Section 9.53, which asks the same kind of question for the centers $\mu\theta$.
3. For the centers $\mu\theta$ of Theorem 9.44.6: does $\nu(t^pa_0\mu - 1) \ge (p - 1)\operatorname{dist}(\theta, K_0^{ac})$ hold? Then Theorem 9.61.7 would give the algebraic type of $z$ over $U$. The cell does not depend on it: it is cell 3 by Corollary 9.61.4.
4. Case 2 of Proposition 9.44.12 with $b \in B^{ac}$ and $Y$ not in the closure of $K_0(b)$ (Remark 9.61.5).
5. The members of regime (A) that Propositions 9.20.24 and 9.33.40 give without an explicit form.
6. Question 9.8.26: is there a field of cell 4 with $\tau = 2$? Any candidate in regime (A) must satisfy Corollary 9.61.15, parts 2 and 5.

### Exercises

1. Let $(Y, z)$ be a generalized Hahn datum. Show that $\varphi(t_2) = t_1 + \zeta$, and that $F^\flat = K_0(\zeta, t_2)$. *Hint:* $\varphi$ is additive in characteristic $p$.
2. In Theorem 9.61.3, let $Y \in h(K_0(b))$. Show directly that $Y \in L_z$. *Hint:* $L_z$ contains $\hat K_0$, so it contains $b$; a closure is complete of rank one, hence henselian.
3. Show that $\phi_Q$ of Theorem 9.61.10 is strictly increasing and continuous. Compute it for $Q = X^q$ and for $Q = \mu^{-p}X^p - \mu^{-1}X$. *Hint:* the roots of the second polynomial are $\mu i$ with $i \in \mathbb{F}_p$; you get $qm$ and $-p\nu(\mu) + m + (p - 1)\min(m, \nu(\mu))$.
4. In the proof of Corollary 9.61.8, show that $\sigma = (\rho^p - a_1)/a_0$ runs through all of $K_0^{ac}$ when $\rho$ runs through $K_0^{ac}$. *Hint:* $K_0^{ac}$ is perfect; given $\sigma$, take $\rho = (a_0\sigma + a_1)^{1/p}$.
5. In Theorem 9.61.13, part 1, check that $s(A) = A + 1$ defines a valued automorphism of $K_0(A)$ that fixes $B$. Why is it not a contradiction that $A$ and $A + 1$ have the same distance to $B$? *Hint:* Lemma 3.58.3, part 3, for both limits, and $\varphi(A + 1) = \varphi(A)$; the two limits differ by $1$, which has value $0 = \operatorname{dist}(A, B)$.
6. Check the numbers of the example after Theorem 9.61.13: $\beta^4 = 577 - 408\sqrt2$, $\beta^{-4} = 577 + 408\sqrt2 > 3$, $0 < e_1 < 1$, and $l_1 = 2\sqrt2 - 1 > 1$. *Hint:* $\beta$ has norm $1$, so $\beta^{-1} = 3 + 2\sqrt2$; and $408\sqrt2 \approx 576.9991$.
7. In Example 9.37.15 let $w = u_1Z + v$. Show that $\operatorname{dist}(w, K_0) = \frac32$ and that $\nu(w - u_1Z) > \frac32$, so (W) fails. *Hint:* $\operatorname{dist}(Z, K_0) = \frac12$ is not attained (Corollary 9.61.8, part 1, with $a_0 = u_1$ and $\lambda = 0$), and $\nu(v) = 3 - \sqrt2$.
8. In Theorem 9.61.10 let $d = \infty$, and let $Y \in K_0(b)$. Show that Theorem 9.61.3 applies to $z = b + w$. *Hint:* $\operatorname{dist}(w, K_0) = \infty$ means $w \in \hat K_0$.

### What this section does not prove

1. It does not find a field of cell 4, and it does not answer Question 9.8.26.
2. It does not decide the cell of $F^\flat$ for data in regime (A) with $\tau = 2$ and $Y$ of algebraic type over $K_0(z)$, and it says nothing on (O2) beyond the constraints of Corollary 9.61.15. It does not prove that (O2) is empty.
3. It does not decide whether $A \notin \operatorname{cl}(w)$ for the bases of Theorem 9.61.13 with coefficients in $\overline{\mathbb{F}}_p$.
4. It gives no Lean proof.

### The next step

The cell of the flat field in regime (A) is now one question about the sharp field: does $Y$ have transcendental type over $K_0(z)$ for every datum in regime (A) with $\tau = 2$? A yes empties (O2). A test case that fails (W) and (E) for every decomposition would be the first candidate for cell 4 with $\tau = 2$. The most concrete test is the base of Theorem 9.61.13 with $c_k = 1$: there a question of exchange for the closure operator $\operatorname{cl}$, which Question 9.8.24 does not decide, settles whether its members have $\tau = 2$ (Theorem 9.67.10, part 5, gives (W) for them over $\overline{\mathbb{F}}_p$), and then Theorem 9.61.10 decides most of their cells.

### Status

- Lemmas 9.61.1 and 9.61.6, Theorems 9.61.3, 9.61.7, 9.61.10 and 9.61.13, Corollaries 9.61.4, 9.61.8, 9.61.12 and 9.61.15 and Remarks 9.61.2, 9.61.5, 9.61.9, 9.61.11, 9.61.14 and 9.61.16 are results of this project from the research notes on the cell of the flat field. The referee report on those notes checked them and found no wrong result.
- The section applies every repair of the report: the citation for $\operatorname{dist}(A, K_0^{ac}) = 0$ in Theorem 9.61.13; the remark on Theorem 9.37.12, where the transformation is a Moebius transformation, $d < \infty$ is needed and $\rho = \Lambda^*$ (Remark 9.61.11, item 3, and Corollary 9.61.12, part 4); the hypothesis "$Y$ in the closure of $K_0(b)$" in Theorem 9.61.3; the credit to Theorem 9.51.9 in Corollary 9.61.8; the sharper form of Theorem 9.61.13, part 3(ii), with $\rho_A = 0$ in part 4; the existence of the tail in Theorem 9.61.13, part 2; the explicit list of families in Remark 9.61.16 in place of a claim about all known members; the scope of the earlier open statements and the reading of Remark 9.37.14; the citations of Theorems 9.53.18 and 9.53.19 in Corollary 9.61.12, part 3; the citations of Question 9.8.24 and Remark 9.53.21 in What stays open, item 2; and the smaller citation repairs (Proposition 9.20.5, part 4, for "cell 3 or cell 4", and the wording of Step 1 of Lemma 9.61.6).
- The section updates the open statements that it settles: Section 9.33, What stays open, item 5; Section 9.34, What stays open, item 2, and The next step; the status line of Proposition 9.37.13, Remark 9.37.14 and Section 9.37, What stays open, item 5; Remark 9.39.10 and Section 9.39, What stays open, item 6; Section 9.41, What stays open, item 4; the paragraph after Corollary 9.44.13 and Section 9.44, What stays open, item 5; Example 9.46.8 and the paragraph after it; Theorem 9.51.9, Remark 9.51.10 and Section 9.51, What stays open, items 1 and 2, and The next step; and the paragraph after Theorem 9.53.19.
- Left out, as the report asks: a heuristic on the bases of Theorem 9.61.13 with coefficients in $\overline{\mathbb{F}}_p$; a reformulation of a planning statement; a discussion of a planning map; a comparison with results that are not in the handbook; and a remark on a script that recomputed the numbers of the example.
- None of the statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has two ideas. The first one is that a pair of the flat field can be read in the sharp field: since $\varphi$ is additive and $z$ is a Krasner limit of the roots of $X^p - X - \zeta$, the pair $(\zeta, t_2)$ of $F^\flat$ is good exactly when the swapped pair $(z, Y)$ of $F^\sharp$ is good. The second one is that the type of $Y$ over $K_0(z)$ can be computed in two regimes: a tail in $\hat K_0$ makes $Y$ dense over $K_0(z)$, and an isometric transport over $\operatorname{cl}(w)$ makes $Y$ of transcendental type. A Gauss valuation argument, a form of the reduction of a polynomial at a disc, separates an element from the field generated by an additive polynomial in it.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Kaplansky's lemma on the values of polynomials at limits of a pseudo Cauchy sequence of transcendental type, through Lemmas 3.58.3 and 3.58.4, in Theorem 9.61.13; and Theorem 2, through Lemma 3.58.4, part 3.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: a complete field of rank one is henselian, with Krasner's lemma, in Lemma 9.61.1 and Theorem 9.61.7; Gauss valuations and their reductions, in Lemma 9.61.6.
