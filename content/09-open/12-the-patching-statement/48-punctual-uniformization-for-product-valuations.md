---
title: Punctual uniformization for product valuations
nodes: [SG000000BV, SG0000001J, SG0000001H]
sources: [Kuh00, KK05, KK09, Mat, Abh56, CLS, CP19]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Punctual uniformization for product valuations

Example 12.38.29 is the test case of Problem 12.38.30, part 2. It is a valuation $v$ of rank one and rational rank $3$ at the origin of $\mathbb{A}^4_k$, with residue field $k$, that is not an Abhyankar valuation and has a defect. Section 14.42 reduces the pointwise step for such a valuation to punctual local uniformization at the local ring $A$ of the origin (Theorem 14.42.4). Its list of open questions asks to decide $\mathrm{PLU}(A, v)$ first for this valuation. This section decides it: $\mathrm{PLU}(A, v)$ holds, over every field $k$ of characteristic $p$ (Corollary 12.48.7).

The proof rests on one observation. The valuation of Example 12.38.29 is a product. Its defect lives in the surface field $E = k(u_1, u_2)$, and the two other coordinates $u_3 = x_3$ and $u_4 = x_4$ are monomial variables whose values $\sqrt 2$ and $\sqrt 3$ have nothing in common with the values of $E$. In dimension $2$ everything is classical: by the theorem of Abhyankar (Volume 5, Theorem 1.2.6), the quadratic sequence of a regular local ring of dimension $2$ reaches the valuation ring, in every characteristic. So we can make each coefficient in $E$ a monomial in the parameters of a regular model of $E$. The two monomial directions then add a toric problem, and the punctual toric charts of Proposition 14.41.4 solve it. Theorem 14.39.6, part 1, makes the result punctual for the original model.

We first define product valuations (Definition 12.48.1) and show that the product coordinates control all values (Lemma 12.48.2). Then we follow the quadratic sequence of the factor $E$ with explicit parameters and explicit chart denominators (Lemma 12.48.3), and we show that a reaching sequence makes each element a monomial (Lemma 12.48.4). Example 12.48.5 computes the first steps of this sequence for the field $E$ of Example 12.38.29. Theorem 12.48.6 is the main result: punctual local uniformization and punctual monomialization hold at each product model whose factor has a reaching quadratic sequence. Corollary 12.48.7 applies it to Example 12.38.29.

The result does not close the problem for this valuation. The proof never uses the quadratic sequence of $A$ itself, so we still do not know whether Corollary 14.42.6 applies to $v$. We get punctual uniformization only at the models of product form, and we do not know here whether they are cofinal (Problem 12.48.11). Section 12.49 shows that they are not cofinal, and it proves punctual uniformization at every affine model by another route (Proposition 12.49.1 and Theorem 12.49.4). The valuations of rank one in dimension $4$ that are not products, in particular those of rational rank $1$, are untouched.

All proofs are by hand. The external inputs are the theorem of Abhyankar in dimension $2$ (Volume 5, Theorem 1.2.6, from [Abh56]), the transcendence of $z$ over $k(t)$ from [Kuh00, Example 27], and standard facts from [Mat]. Through Proposition 14.41.4 the proof also uses [CLS, Theorem 11.1.9]. The results come from a research note of this project and a referee report on it. No item depends on a computer.

### Conventions

We keep the setting of Sections 14.39 to 14.42. Let $k$ be a field. An *affine model* of a valuation $\mu$ of a function field $E/k$ is a finitely generated $k$-subalgebra $C \subseteq \mathcal{O}_\mu$ with fraction field $E$, and its *center* is $\mathfrak{m}_\mu \cap C$. Punctual ideals, punctual local rings, the rings $\mathcal{O}(C, J, \mu)$, $\mu$-minimal elements, fact (A) and the intermediate ring lemma are as in Section 14.39. $\mathrm{PLU}(C)$ is Definition 14.39.4, part 2, $\mathrm{PMon}(C)$ is Definition 14.41.5, and $\mathrm{PLU}(A, v)$ is Definition 14.42.2. The quadratic sequence of a local ring along a valuation, and the phrase "reaches $\mathcal{O}_\mu$", are as in the setting of Section 14.40. For $w, a \in \mathbb{R}^n$ we write $\langle a, w \rangle = \sum_i a_iw_i$, and for elements $X_1, \dots, X_n$ of a field and $a \in \mathbb{Z}^n$ we write $X^a = X_1^{a_1} \cdots X_n^{a_n}$. A valuation of rank one has its value group embedded in $(\mathbb{R}, +)$, and we fix this embedding. For a subgroup $G$ of $\mathbb{R}$ we write $\mathbb{Q}G$ for the $\mathbb{Q}$-vector space that it spans.

### Product valuations

**Definition 12.48.1 (product valuations).** Let $F/k$ be a function field of transcendence degree $n$, and let $v$ be a valuation of $F/k$ of rank one. Let $E$ be a subfield of $F$ that contains $k$, and put $v_E = v|_E$. Let $y_{m+1}, \dots, y_n \in F$, and put $\alpha_i = v(y_i)$. We say that $v$ is a *product valuation over $E$*, with *product coordinates* $y_{m+1}, \dots, y_n$, if these conditions hold.

1. $F = E(y_{m+1}, \dots, y_n)$.
2. $v_E$ is nontrivial and has residue field $k$.
3. Each $\alpha_i$ is positive, and $\alpha_{m+1}, \dots, \alpha_n$ are linearly independent over $\mathbb{Q}$ modulo $\mathbb{Q}vE$: if $q_{m+1}, \dots, q_n \in \mathbb{Q}$ and $\sum_i q_i\alpha_i \in \mathbb{Q}vE$, then each $q_i = 0$.

An affine model of $v$ of the form $D[y_{m+1}, \dots, y_n]$, with $D$ an affine model of $v_E$ and $y$ product coordinates, is a *product model*.

Status: definition.

Lean: none.

Lemma 12.48.2 shows that $y_{m+1}, \dots, y_n$ are algebraically independent over $E$, so $\operatorname{trdeg}_k E = m$. Since $v_E$ is nontrivial and trivial on $k$, the field $E$ is not algebraic over $k$, so $m \ge 1$. The product coordinates are not unique. Remark 12.48.10 gives an example.

**Lemma 12.48.2 (the monomial rule).** Let $v$ be a product valuation over $E$ with product coordinates $y = (y_{m+1}, \dots, y_n)$, and put $\alpha = (\alpha_{m+1}, \dots, \alpha_n)$.

1. Let $I \ne I'$ be in $\mathbb{N}^{n - m}$ and let $c, c' \in E^\times$. Then $v(c) + \langle I, \alpha \rangle \ne v(c') + \langle I', \alpha \rangle$.
2. The elements $y_{m+1}, \dots, y_n$ are algebraically independent over $E$. For $f = \sum_I c_Iy^I \in E[y] \setminus \{0\}$ we have $v(f) = \min_I (v(c_I) + \langle I, \alpha \rangle)$, and the minimum is attained at exactly one index, which we call $I_0(f)$.
3. $vF = vE + \sum_i \mathbb{Z}\alpha_i$, and the residue field of $v$ is $k$.
4. Conversely, let $E/k$ be a function field, let $v_E$ be a nontrivial valuation of $E/k$ of rank one with residue field $k$, let $\alpha_{m+1}, \dots, \alpha_n$ be positive real numbers that are linearly independent over $\mathbb{Q}$ modulo $\mathbb{Q}vE$, and let $x_{m+1}, \dots, x_n$ be indeterminates. Then the rule $v(\sum_I c_Ix^I) = \min_I (v_E(c_I) + \langle I, \alpha \rangle)$ on $E[x] \setminus \{0\}$ extends to a valuation $v$ of $E(x)/k$ of rank one, and $v$ is a product valuation over $E$ with product coordinates $x_{m+1}, \dots, x_n$.

Status: proved here.

Lean: none.

*Proof.* 1. If the two values are equal, then $\langle I - I', \alpha \rangle = v(c') - v(c) \in vE$. Condition 3 of Definition 12.48.1 gives $I = I'$.

2. Let $f = \sum_I c_Iy^I$ with some $c_I \ne 0$. The terms $c_Iy^I$ with $c_I \ne 0$ have the values $v(c_I) + \langle I, \alpha \rangle$, and by part 1 these values are pairwise distinct. By the strict triangle inequality, the value of the sum is the least of them, and it is finite. So $f \ne 0$ in $F$, and the $y_i$ are algebraically independent over $E$.

3. Each element of $F$ is a quotient $f/g$ with $f, g \in E[y]$, so part 2 gives $vF \subseteq vE + \sum_i\mathbb{Z}\alpha_i$, and the other inclusion is clear. Let $v(f/g) = 0$. Put $I_0 = I_0(f)$ and $I_0' = I_0(g)$, and let $c$ and $d$ be the coefficients of $f$ at $I_0$ and of $g$ at $I_0'$. Then $v(c) + \langle I_0, \alpha \rangle = v(d) + \langle I_0', \alpha \rangle$, so $I_0 = I_0'$ by part 1, and $v(c) = v(d)$. Write $f = cy^{I_0}(1 + r)$ and $g = dy^{I_0}(1 + r')$. Each term of $r$ and of $r'$ has positive value, so $v(r) > 0$ and $v(r') > 0$. So $f/g = (c/d)(1 + r)/(1 + r')$ has the residue of $c/d$. Since $c/d \in E$ has value $0$, its residue lies in the residue field $k$ of $v_E$.

4. For $f, g \in E[x] \setminus \{0\}$ the inequality $v(f + g) \ge \min(v(f), v(g))$ holds term by term. Part 1 holds here with the same proof, so the minimum in the rule is attained at exactly one index $I_0(f)$. Let $f = \sum_I c_Ix^I$ and $g = \sum_J d_Jx^J$, with $I_0 = I_0(f)$ and $J_0 = I_0(g)$. The coefficient of $x^K$ in $fg$ is $\sum_{I + J = K}c_Id_J$, and each of its terms has $v_E(c_Id_J) + \langle K, \alpha \rangle \ge v(f) + v(g)$. For $K = I_0 + J_0$, equality holds only for $(I, J) = (I_0, J_0)$, because otherwise $v_E(c_I) + \langle I, \alpha \rangle > v(f)$ or $v_E(d_J) + \langle J, \alpha \rangle > v(g)$. So the coefficient of $x^{I_0 + J_0}$ has value $v_E(c_{I_0}d_{J_0})$, and $v(fg) = v(f) + v(g)$. So $v$ extends to a valuation of $E(x)$ by $v(f/g) = v(f) - v(g)$. It extends $v_E$ and is trivial on $k$. Its values lie in $\mathbb{R}$, so it has rank one. The conditions of Definition 12.48.1 hold. $\square$

This is the extension lemma inside the proof of Example 12.38.29, in several variables and without the immediate extension. Part 4 shows that product valuations exist for every $v_E$ as in Definition 12.48.1 and every choice of the values $\alpha_i$.

### The quadratic sequence of the factor

Let $E/k$ be a function field of transcendence degree $m \ge 1$, let $v_E$ be a nontrivial valuation of $E/k$ of rank one with residue field $k$, and let $D_0$ be an affine model of $v_E$ whose local ring $R_0$ at the center is regular. The residue field of $R_0$ lies between $k$ and the residue field $k$ of $v_E$, so it is $k$. By Lemma 3.43.2 (D1), whose proof works over each field, $\dim R_0 = m$.

Choose a regular system of parameters $x_{0,1}, \dots, x_{0,m}$ of $R_0$ inside $D_0$. This is possible, because we can multiply each generator of the maximal ideal by a unit of $R_0$. Order it so that $x_{0,1}$ has the least value. We define affine models $D_j$, their local rings $R_j$ at the center, and *natural parameters* $x_{j,1}, \dots, x_{j,m} \in D_j$ by induction. Given level $j$, put
$$e_{j,i} = x_{j,i}/x_{j,1}\quad (2 \le i \le m),\qquad D_{j+1} = D_j[e_{j,2}, \dots, e_{j,m}].$$
Each $e_{j,i}$ has value at least $0$, and we let $c_{j,i} \in k$ be its residue. The natural parameters of level $j + 1$ are $x_{j,1}$ and the $e_{j,i} - c_{j,i}$, ordered so that the first one has the least value. When two of them have the least value, we keep $x_{j,1}$ first.

**Lemma 12.48.3 (natural parameters and chart denominators).** In this setting, for each $j \ge 0$:

1. $R_j$ is regular of dimension $m$ with residue field $k$, and $x_{j,1}, \dots, x_{j,m}$ is a regular system of parameters of $R_j$. The ring $R_{j+1}$ is $\mathcal{O}(R_j, \mathfrak{m}_j, v_E)$, where $\mathfrak{m}_j$ is the maximal ideal of $R_j$, and $x_{j,1}$ is $v_E$-minimal in $\mathfrak{m}_j$. So $(R_j)$ is the quadratic sequence of $R_0$ along $v_E$ of Section 14.40.
2. Let $g$ be a unit of $R_j$ times a monomial, with exponents in $\mathbb{N}$, in $x_{j,1}, \dots, x_{j,m}$. Then $g$ is a unit of $R_{j+1}$ times a monomial, with exponents in $\mathbb{N}$, in the natural parameters of level $j + 1$.
3. Put $H_0 = 1$ and $H_{j+1} = H_j \cdot (H_jx_{j,1})$. Then $H_j \in D_0 \setminus \{0\}$, $H_jx_{j,i} \in D_0$ for each $i$, and $H_je_{l,i} \in D_0$ for each $l < j$ and each $i$. The element $H_j$ is a unit of $R_j$ times a monomial in $x_{j,1}, \dots, x_{j,m}$. So $D_j = D_0[I_j/H_j]$ with $I_j = (H_j) + (H_je_{l,i} : l < j,\ 2 \le i \le m)$, in the form of Lemma 14.13.5, part 5.

Status: proved here, given Lemma 14.13.5 and Lemma 3.43.2 (D1).

Lean: none.

*Proof.* 1. We use induction on $j$. The case $j = 0$ is the choice of $x_{0,*}$. Assume part 1 for $j$, and write $e_i = e_{j,i}$ and $c_i = c_{j,i}$. Each element of $\mathfrak{m}_j$ is $\sum_i a_ix_{j,i}$ with $a_i \in R_j \subseteq \mathcal{O}_{v_E}$, so its value is at least $v(x_{j,1})$, and $x_{j,1}$ is $v_E$-minimal in $\mathfrak{m}_j$. So $R_j[\mathfrak{m}_j/x_{j,1}] = R_j[e_2, \dots, e_m]$, and $R_{j+1}' = \mathcal{O}(R_j, \mathfrak{m}_j, v_E)$ is its local ring at the center of $v_E$. Let $Q$ be the ideal of $R_j[e]$ generated by $x_{j,1}$ and the $e_i - c_i$. Each generator has positive value, so $Q$ lies in the center. Since $x_{j,i} = x_{j,1}e_i \in Q$, we have $\mathfrak{m}_j \subseteq Q$, and $R_j[e]/Q$ is a quotient of $k[E_2, \dots, E_m]/(E_i - c_i) = k$. The center is a proper ideal that contains $Q$, so $Q$ is the center and $R_j[e]/Q = k$. Now $D_j \subseteq D_{j+1}$, and the center of $D_{j+1}$ contracts to the center of $D_j$, so $R_j \subseteq (D_{j+1})_{\mathfrak{d}_{j+1}}$, where $\mathfrak{d}_{j+1}$ is the center of $D_{j+1}$. Hence $D_{j+1} \subseteq R_j[e] \subseteq (D_{j+1})_{\mathfrak{d}_{j+1}}$, and Lemma 14.13.5, part 2, gives $R_{j+1} = R_{j+1}'$. This ring is a local domain essentially of finite type over $k$, with fraction field $E$ and residue field $k$. By Lemma 3.43.2 (D1), $\dim R_{j+1} = m$. Its maximal ideal is generated by the $m$ elements $x_{j,1}$ and $e_i - c_i$. So $R_{j+1}$ is regular, and these elements form a regular system of parameters. They lie in $D_{j+1}$.

2. Units of $R_j$ are units of $R_{j+1}$, because $R_j \subseteq R_{j+1}$ and $\mathfrak{m}_{j+1} \cap R_j = \mathfrak{m}_j$. The parameter $x_{j,1}$ is a natural parameter of level $j + 1$. For $i \ge 2$ we have $x_{j,i} = x_{j,1}e_i$. If $c_i = 0$, this is a product of two natural parameters of level $j + 1$. If $c_i \ne 0$, then $x_{j,i} = x_{j,1}(c_i + (e_i - c_i))$, and the second factor is a unit of $R_{j+1}$, because its residue is $c_i \ne 0$. So each $x_{j,i}$, and with it $g$, has the claimed form.

3. We use induction on $j$. For $j = 0$ the claims hold, because $x_{0,i} \in D_0$ and there is no $l < 0$. Assume them for $j$. Then $H_jx_{j,1} \in D_0$, so $H_{j+1} \in D_0$, and $H_{j+1} \ne 0$. We check the three identities
$$H_{j+1}x_{j,1} = (H_jx_{j,1})^2,\qquad H_{j+1}e_{j,i} = H_j \cdot (H_jx_{j,i}),\qquad H_{j+1}e_{l,i} = (H_je_{l,i}) \cdot (H_jx_{j,1})\ \ (l < j).$$
The right sides lie in $D_0$. So $H_{j+1}e_{l,i} \in D_0$ for each $l \le j$, and $H_{j+1}(e_{j,i} - c_{j,i}) = H_{j+1}e_{j,i} - c_{j,i}H_{j+1} \in D_0$. These are the claims for the natural parameters of level $j + 1$. By induction $H_j$ is a unit of $R_j$ times a monomial in $x_{j,*}$. By part 2, $H_j$ and $x_{j,1}$ are units of $R_{j+1}$ times monomials in the natural parameters of level $j + 1$, and so is $H_{j+1} = H_j^2x_{j,1}$. Finally $D_j = D_0[e_{l,i} : l < j]$ by construction, and $H_je_{l,i} \in D_0$. Lemma 14.13.5, part 5, with $R = D_0$, $h = H_j$ and the $b$'s the $e_{l,i}$, gives $D_j = D_0[I_j/H_j]$. $\square$

For $m = 2$ the step from $R_j$ to $R_{j+1}$ is the quadratic transform of Volume 5, Definition 1.1.2, and we are in case 2 of Volume 5, Proposition 1.1.3. Case 1 of that proposition, where $R_{j+1}$ is a discrete valuation ring, does not occur, because $R_{j+1}$ has dimension $m = 2$ by part 1.

**Lemma 12.48.4 (a reaching sequence monomializes).** In the setting of Lemma 12.48.3, assume that the quadratic sequence of $R_0$ along $v_E$ reaches $\mathcal{O}_{v_E}$. Then for each finite set $\mathcal{C} \subseteq D_0 \setminus \{0\}$ there is a level $\ell$ such that, for each $\ell' \ge \ell$, each element of $\mathcal{C}$ and the element $H_{\ell'}$ are units of $R_{\ell'}$ times monomials, with exponents in $\mathbb{N}$, in $x_{\ell',1}, \dots, x_{\ell',m}$. If $m = 2$, the quadratic sequence always reaches $\mathcal{O}_{v_E}$ (Volume 5, Theorem 1.2.6). If $v_E$ is discrete, it reaches $\mathcal{O}_{v_E}$ for each $m$ (Lemma 14.40.1, part 3).

Status: proved here, given Lemma 12.48.3, Volume 5, Theorem 1.2.6, Lemma 14.40.1 and [Mat, Theorems 14.2, 14.3 and 20.3].

Lean: none.

*Proof.* By Lemma 12.48.3, part 2, it is enough to find one level for each $g \in \mathcal{C}$, and to take the largest of them. The claim for $H_{\ell'}$ is Lemma 12.48.3, part 3. Let $g \in \mathcal{C}$, and put $a = x_{0,1}$. Since $v_E$ has rank one and $v(a) > 0$, there is an $M \ge 1$ with $Mv(a) \ge v(g)$. So $y = a^M/g \in \mathcal{O}_{v_E}$, and since the sequence reaches $\mathcal{O}_{v_E}$, we have $y \in R_\ell$ for some $\ell$. By Lemma 12.48.3, part 2, $a^M = \epsilon x^\beta$ in $R_\ell$, with $\epsilon$ a unit of $R_\ell$, $x = (x_{\ell,1}, \dots, x_{\ell,m})$ and $\beta \in \mathbb{N}^m$. Then $gy = \epsilon x^\beta$, so $g$ divides $x^\beta$ in $R_\ell$. A regular local ring is a unique factorization domain [Mat, Theorem 20.3]. Each $x_{\ell,i}$ is a prime element: $R_\ell/(x_{\ell,i})$ has dimension $m - 1$ [Mat, Theorem 14.2] and a maximal ideal generated by $m - 1$ elements, so it is regular, and so it is a domain [Mat, Theorem 14.3]. So each prime factor of $g$ is associate to some $x_{\ell,i}$, and $g$ is a unit of $R_\ell$ times a monomial in $x$.

The theorem of Abhyankar (Volume 5, Theorem 1.2.6) applies to $R_0$ when $m = 2$: $R_0$ is a regular local ring of dimension $2$, essentially of finite type over $k$, and $v_E$ dominates it. Its quadratic sequence is the sequence $(R_j)$ by Lemma 12.48.3, part 1. It has no hypothesis on $k$ or on the characteristic. For discrete $v_E$ use Lemma 14.40.1, part 3. $\square$

The proof does not use a bound on the order of a strict transform. Such a bound would need $\sum_i \delta_i = \infty$, as in Lemma 14.40.1, part 2. For the field $E$ of Example 12.38.29 the sum $\sum_i\delta_i$ may converge. We did not check this, and the proof does not depend on it.

**Example 12.48.5 (the first steps for Example 12.38.29).** Let $k$ have characteristic $p$, and let $E = k(u_1, u_2)$, $v_E$, $t$, $z$ and $\theta$ be as in Example 12.38.29, with $u_1 = 1/\theta$ and $u_2 = z$. Take $D_0 = k[u_1, u_2]$ and $x_{0,1} = u_1$, $x_{0,2} = u_2$, with $v(u_1) = 1/p$ and $v(u_2) = p - 1/p$.

1. For $0 \le j \le p^2 - 2$ the natural parameters of level $j$ are $u_1$ and $u_2/u_1^j$, with the values $1/p$ and $p - (j + 1)/p$, and $c_{j,2} = 0$ for $j \le p^2 - 3$. At level $p^2 - 2$ the two values are equal, and we keep $u_1$ first.
2. The element $e = u_2/u_1^{p^2 - 1}$ has value $0$ and residue $c_{p^2 - 2, 2} = 1$, and $e - 1$ has value $(p - 1)/p^2$, which is less than $1/p$. So the natural parameters of level $p^2 - 1$ are $e - 1$ and $u_1$, in this order.
3. $H_j = u_1^{2^j - 1}$ for $0 \le j \le p^2 - 1$.
4. The element $g = u_2 - u_1^{p^2 - 1}$ is a unit times a monomial at level $p^2 - 1$, but not at level $p^2 - 2$.

Status: computed here. The expansions in part 2 were also checked by machine by the referee, for $p = 2$ and $p = 3$. No result depends on this example.

Lean: none.

*Proof.* 1. At level $j$, the second parameter $u_2/u_1^j$ has value $p - 1/p - j/p = p - (j + 1)/p$. It is larger than $1/p$ if and only if $j + 2 < p^2$. So for $j \le p^2 - 3$ the parameter $u_1$ comes first, $e_{j,2} = u_2/u_1^{j + 1}$ has positive value, and $c_{j,2} = 0$. The next level then has the parameters $u_1$ and $u_2/u_1^{j + 1}$. At $j = p^2 - 2$ both values are $1/p$.

2. Put $s = t^{(p - 1)/p^2}$. We have $\theta = \sum_{i \ge 1} t^{-1/p^i}$, so $\theta t^{1/p} = 1 + s + w$, where $w$ has value $1/p - 1/p^3 > v(s)$. Hence $u_1t^{-1/p} = 1 - s + w'$ with $v(w') > v(s)$. In characteristic $p$,
$$(1 - s + w')^{p^2 - 1} = \frac{(1 - s + w')^{p^2}}{1 - s + w'} = \frac{1 - s^{p^2} + w'^{p^2}}{1 - s + w'}.$$
The numerator is $1$ plus terms of value at least $p - 1 > v(s)$, and $1/(1 - s + w') = 1 + s + (\text{terms of value} > v(s))$. So $u_1^{p^2 - 1} = t^{p - 1/p}(1 + s + w'')$ with $v(w'') > v(s)$. The two first exponents of $z$ are $p - 1/p$ and $p^3 - 1/p^3$, so $z = t^{p - 1/p}(1 + z')$ with $v(z') = p^3 - 1/p^3 - p + 1/p > v(s)$. So $e = (1 + z')/(1 + s + w'') = 1 - s + (\text{terms of value} > v(s))$. Its residue is $1$, and $v(e - 1) = v(s) = (p - 1)/p^2 < 1/p$.

3. For $j \le p^2 - 2$ we have $x_{j,1} = u_1$, so $H_{j+1} = H_j^2u_1$, and $H_j = u_1^{2^j - 1}$ follows by induction. The claim $H_je_{l,2} \in D_0$ of Lemma 12.48.3, part 3, reads $u_2u_1^{2^j - l - 2} \in D_0$ for $l < j$, which holds because $2^j \ge j + 1$.

4. At level $p^2 - 1$ we have $g = u_1^{p^2 - 1}(e - 1)$, a monomial in the natural parameters. At level $p^2 - 2$, with the parameters $u_1$ and $y = u_2/u_1^{p^2 - 2}$, we have $g = u_1^{p^2 - 2}(y - u_1)$. The factor $y - u_1 = u_1(e - 1)$ has value $1/p + (p - 1)/p^2 = (2p - 1)/p^2$. A unit times $u_1^ay^b$ has value $(a + b)/p$, and $(2p - 1)/p^2 = (a + b)/p$ has no solution in integers. So $y - u_1$, and with it $g$, is not a unit times a monomial at level $p^2 - 2$. $\square$

So the steps with residue $0$ only move the second parameter, and the first step with a residue different from $0$ comes at level $p^2 - 2$. Part 4 shows Lemma 12.48.4 at work for one element. The denominators $H_j$ grow fast, but only their form matters.

### The product theorem

**Theorem 12.48.6 (punctual uniformization for product valuations).** Let $k$ be a field, let $v$ be a product valuation of $F/k$ over $E$ with product coordinates $y_{m+1}, \dots, y_n$, and let $D_0$ be an affine model of $v_E$ whose local ring $R_0$ at its center $\mathfrak{d}_0$ is regular. Assume that the quadratic sequence of $R_0$ along $v_E$ reaches $\mathcal{O}_{v_E}$. Put $C = D_0[y_{m+1}, \dots, y_n]$.

1. $C$ is an affine model of $v$ over $k$. Its center is $\mathfrak{c} = \mathfrak{d}_0C + (y_{m+1}, \dots, y_n)$, and $C/\mathfrak{c} = k$.
2. $\mathrm{PLU}(C)$ holds.
3. $\mathrm{PMon}(C)$ holds.

Status: proved here, given Lemmas 12.48.2, 12.48.3 and 12.48.4, Proposition 14.41.4, Theorem 14.39.6, part 1, fact (A), Lemma 14.13.5 and Lemma 3.43.2 (D1).

Lean: none.

*Proof.* We write $y = (y_{m+1}, \dots, y_n)$ and $\alpha_i = v(y_i)$, and we use Lemma 12.48.2 without comment.

1. $C$ is a finitely generated $k$-algebra with fraction field $E(y) = F$. It lies in $\mathcal{O}_v$, because $D_0 \subseteq \mathcal{O}_{v_E}$ and $\alpha_i > 0$. Let $f = \sum_I c_Iy^I \in C$ with $c_I \in D_0$. The terms with $I \ne 0$ have positive value. If $c_0 \ne 0$ and $v(c_0) = 0$, then $v(f) = 0$ by the unique minimum. Otherwise $v(f) > 0$. So $f \in \mathfrak{c}$ if and only if $c_0 \in \mathfrak{d}_0$, that is, $\mathfrak{c} = \mathfrak{d}_0C + (y)$. Then $C/\mathfrak{c} = D_0/\mathfrak{d}_0$, which lies between $k$ and the residue field $k$ of $v_E$.

2. Let $Z \subseteq \mathcal{O}_v$ be finite. Write each $z \in Z$ as $z = f_z/g_z$ with $f_z, g_z \in C \setminus \{0\}$.

*Step 1 (the coefficients).* Let $\mathcal{C} \subseteq D_0 \setminus \{0\}$ be the finite set of the nonzero coefficients $c_I$ of all $f_z$ and $g_z$, viewed as polynomials in $y$ over $D_0$, together with a finite set of nonzero generators of $\mathfrak{d}_0$. Use the notation of Lemma 12.48.3. By Lemma 12.48.4 there is a level $\ell$ at which each element of $\mathcal{C}$, and the element $H = H_\ell$, is a unit of $R_\ell$ times a monomial in the natural parameters $t_1, \dots, t_m$ of level $\ell$.

*Step 2 (the model $B$).* Put $B = D_\ell[y] = C[e_{l,i} : l < \ell]$. By Lemma 12.48.3, part 3, $H \in D_0 \subseteq C$ and $He_{l,i} \in D_0 \subseteq C$. So $B = C[I/H]$ with $I = (H) + (He_{l,i} : l < \ell)C$, in the form of Lemma 14.13.5, part 5, and $B$ is an affine model of $v$. The argument of part 1, with $D_\ell$ in place of $D_0$, shows that the center of $B$ is $\mathfrak{b} = \mathfrak{d}_\ell B + (y)$. We have $B \subseteq R_\ell[y] \subseteq B_{\mathfrak{b}}$, because the elements of $D_\ell \setminus \mathfrak{d}_\ell$ lie outside $\mathfrak{b}$. By the intermediate ring lemma, $B_{\mathfrak{b}}$ is the localization of the polynomial ring $R_\ell[y]$ at the maximal ideal generated by $t_1, \dots, t_m, y_{m+1}, \dots, y_n$. This local ring is essentially of finite type over $k$, with fraction field $F$ and residue field $k$, so it has dimension $n$ by Lemma 3.43.2 (D1). Its maximal ideal has $n$ generators. So $B_{\mathfrak{b}}$ is regular, and
$$X = (X_1, \dots, X_n) = (t_1, \dots, t_m, y_{m+1}, \dots, y_n)$$
is a regular system of parameters of $B_{\mathfrak{b}}$ that lies in $B$. Put $w = (v(X_1), \dots, v(X_n))$.

*Step 3 (one dominant term).* Let $f \in \{f_z, g_z : z \in Z\}$, and write $f = \sum_I c_Iy^I$. By Step 1, $c_I = \epsilon_It^{\gamma_I}$ with $\epsilon_I$ a unit of $R_\ell$, hence of $B_{\mathfrak{b}}$, and $\gamma_I \in \mathbb{N}^m$. So $f = \sum_I \epsilon_IX^{A_I}$ with $A_I = (\gamma_I, I) \in \mathbb{N}^n$ and $\langle A_I, w \rangle = v(c_I) + \langle I, \alpha \rangle$. By Lemma 12.48.2, part 1, these values are pairwise distinct. Let $I_0 = I_0(f)$, and put $A_0(f) = A_{I_0}$. Then
$$f = \epsilon_{I_0}X^{A_0(f)}(1 + r_f),\qquad r_f = \sum_{I \ne I_0} (\epsilon_I/\epsilon_{I_0})X^{d_I},\qquad d_I = A_I - A_0(f) \in \mathbb{Z}^n,$$
and $\langle d_I, w \rangle > 0$ for each $I \ne I_0$. So $X^{d_I} \in \mathcal{O}_v$. For $z \in Z$ put $a_z = A_0(f_z) - A_0(g_z)$. Then $v(1 + r_f) = 0$, so $\langle a_z, w \rangle = v(z) \ge 0$, and $X^{a_z} \in \mathcal{O}_v$.

*Step 4 (fact (A)).* The center $\mathfrak{c}$ of $C$ is not $0$, because $v$ is nontrivial. By fact (A) there is an $N \ge 1$ with $v(g) \ge v(H)$ for each $g \in \mathfrak{c}^N$. By part 1, $\mathfrak{c}$ is generated by the generators of $\mathfrak{d}_0$ chosen in Step 1 and by $y_{m+1}, \dots, y_n$. Each of them is a unit of $B_{\mathfrak{b}}$ times a monomial in $X$ with exponents in $\mathbb{N}$, and $H$ is a unit of $B_{\mathfrak{b}}$ times a monomial in $t$. So $\mathfrak{c}^N$ has a finite set $G_N$ of generators such that each $g/H$ with $g \in G_N$ is a unit of $B_{\mathfrak{b}}$ times $X^b$ for some $b \in \mathbb{Z}^n$, and $g/H \in \mathcal{O}_v$.

*Step 5 (the toric chart).* Let $Z''$ be the finite set of the elements $X^{d_I}$ of Step 3, for all $f \in \{f_z, g_z\}$ and all $I \ne I_0(f)$, the elements $X^{a_z}$ with $z \in Z$, and the elements $g/H$ with $g \in G_N$. Each element of $Z''$ lies in $\mathcal{O}_v$ and is a unit of $B_{\mathfrak{b}}$ times $X^a$ with $a \in \mathbb{Z}^n$. The valuation $v$ is nontrivial of rank one, and its residue field $k$ is algebraic over $k$. So Proposition 14.41.4 applies to $B$, $X$ and $Z''$. Let $L$ be the punctual ideal of $B$ that it gives (it is called $I$ there), and put $R' = \mathcal{O}(B, L, v)$. Then $R'$ is regular of dimension $n$, $Z'' \subseteq R'$, and by its part 3 each element of $Z''$ with positive value lies in the maximal ideal of $R'$. The ring $R'$ is local, contains $B$ and is dominated by $v$, so $B_{\mathfrak{b}} \subseteq R'$. So each $\epsilon_I$ is a unit of $R'$, each $X^{d_I}$ lies in the maximal ideal of $R'$, and $1 + r_f$ is a unit of $R'$. Hence
$$z = \frac{\epsilon_{I_0(f_z)}}{\epsilon_{I_0(g_z)}}X^{a_z}\frac{1 + r_{f_z}}{1 + r_{g_z}} \in R'.$$

*Step 6 (punctual for $C$).* Put $P = I + \mathfrak{c}^N$, $C_P = C[P/H]$ and $S_P = \mathcal{O}(C, P, v)$ as in Theorem 14.39.6. Then $C_P = B[g/H : g \in G_N]$, and $R'$ contains it. The ring $R'$ is local and dominated by $v$, so it contains the local ring of $C_P$ at the center of $v$, which is $S_P$. By Theorem 14.39.6, part 1, applied to $C \subseteq B$ and $L$, the ring $R'$ is a punctual local ring of $C$. It is regular and contains $Z$. So $\mathrm{PLU}(C)$ holds.

3. Let $\mathcal{F} \subseteq C \setminus \{0\}$ be finite. Run Steps 1 to 6 with the elements of $\mathcal{F}$ in place of the $f_z$ and $g_z$, without the $X^{a_z}$, and add to $Z''$ the elements $X^{A_0(f)}$ with $f \in \mathcal{F}$. They lie in $\mathcal{O}_v$, because $A_0(f) \in \mathbb{N}^n$. Proposition 14.41.4, part 2, gives elements $y'_1, \dots, y'_s$ of $R'$ that are part of a regular system of parameters $y'_1, \dots, y'_s, t'_{s+1}, \dots, t'_n$ of $R'$. By its part 3, each $X^{A_0(f)}$ is a unit of $R'$ times $y_1'^{c_1} \cdots y_s'^{c_s}$ with $c_j \in \mathbb{N}$. So $f = \epsilon_{I_0}X^{A_0(f)}(1 + r_f)$ is a unit of $R'$ times a monomial, with exponents in $\mathbb{N}$, in this regular system of parameters. Since $R'$ is a punctual local ring of $C$, $\mathrm{PMon}(C)$ holds. $\square$

The proof uses Lemmas 12.48.3 and 12.48.4 only in Step 1. So the conclusion holds whenever the factor has this property:

(★) For each finite set $\mathcal{C} \subseteq D_0 \setminus \{0\}$ there is an affine model $D = D_0[J/H]$ of $v_E$, in the form of Lemma 14.13.5, part 5, whose local ring at the center is regular, such that $H$ and the elements of $\mathcal{C}$ are units times monomials in one regular system of parameters of that local ring, lying in $D$.

The model $D$ need not be punctual over $D_0$. A reaching quadratic sequence gives (★) by Lemma 12.48.4. The proof is the same with $D$ in place of $D_\ell$.

### The valuation of Example 12.38.29

**Corollary 12.48.7 (the test case of Problem 12.38.30).** Let $k$ be a field of characteristic $p > 0$. Let $F$, $v$, $u_1, \dots, u_4$ and $x_3 = u_3$, $x_4 = u_4$ be as in Example 12.38.29, put $E = k(u_1, u_2)$, $A_0 = k[u_1, \dots, u_4]$ and $A = (A_0)_{(u_1, \dots, u_4)}$, the local ring of $\mathbb{A}^4_k$ at the origin.

1. $v$ is a product valuation over $E$ with product coordinates $x_3, x_4$, and $D_0 = k[u_1, u_2]$ is an affine model of $v_E$ whose local ring at the center $(u_1, u_2)$ is regular of dimension $2$.
2. $\mathrm{PLU}(A_0)$ and $\mathrm{PMon}(A_0)$ hold for $v$.
3. $\mathrm{PLU}(A, v)$ holds. For each input $(X, I, s, f \colon Y \to X_s)$ over $k$ with $X = \mathbb{A}^4_k$ and $s$ the origin, $\mathrm{LU}^{\rm rel}(v, Y)$ holds in blowup form, and one $\mathfrak{m}$-primary ideal $J$ of $A$ works for finitely many inputs at the same time. The five statements of Theorem 14.42.4, part 3, hold.
4. $v$ has local uniformization over $k$: each finite subset of $\mathcal{O}_v$ lies in a regular local ring of an affine model of $v$ at its center.

From [Kuh00, Example 27] the proof uses only that $z$ is transcendental over $k(t)$. It uses neither the value group of $v_E$ nor the defect.

Status: proved here, given Theorem 12.48.6, Volume 5, Theorem 1.2.6, Lemma 14.42.3, Theorem 14.42.4, Lemma 12.38.15, and the transcendence of $z$ over $k(t)$ [Kuh00, Example 27].

Lean: none.

*Proof.* 1. From $\theta^p - \theta = 1/t$ we get $t \in k(\theta)$, so $E = k(t, z, \theta) = k(\theta, z)$. Since $z$ is transcendental over $k(t)$ and $\theta$ is algebraic over $k(t)$, $\operatorname{trdeg}_kE = 2$. So $u_1 = 1/\theta$ and $u_2 = z$ are algebraically independent, and $D_0$ is a polynomial ring with fraction field $E$. The valuation $v_E$ is the restriction of the canonical valuation of $k((\Gamma_p))$. Its values lie in $\Gamma_p \subseteq \mathbb{Q}$, so it has rank one, and it is nontrivial, because $v(t) = 1$. The residue field of $k((\Gamma_p))$ is $k$, so the residue field of $v_E$ is $k$. By Claim 2 of Example 12.38.29, which reads the values off the series, $v(u_1) = 1/p > 0$ and $v(u_2) = p - 1/p > 0$. So $D_0 \subseteq \mathcal{O}_{v_E}$, and its center contains $(u_1, u_2)$. This ideal is maximal and the center is proper, so the center is $(u_1, u_2)$, and the local ring $k[u_1, u_2]_{(u_1, u_2)}$ is regular of dimension $2$. The valuation $v$ of $F$ restricts to $v_E$ by construction, $F = E(x_3, x_4)$, and by the two monomial rules of the example its values lie in $\mathbb{R}$. So $v$ has rank one. The values $\sqrt 2$ and $\sqrt 3$ are positive. Since $vE \subseteq \mathbb{Q}$ and $vE \ne 0$, we have $\mathbb{Q}vE = \mathbb{Q}$, and $\sqrt 2, \sqrt 3$ are linearly independent over $\mathbb{Q}$ modulo $\mathbb{Q}$, because $1, \sqrt 2, \sqrt 3$ are linearly independent over $\mathbb{Q}$.

2. The ring $R_0 = k[u_1, u_2]_{(u_1, u_2)}$ is a regular local ring of dimension $2$, essentially of finite type over $k$, and $v_E$ dominates it. By Volume 5, Theorem 1.2.6, its quadratic sequence along $v_E$ reaches $\mathcal{O}_{v_E}$. Theorem 12.48.6 with $m = 2$, $n = 4$ and $C = D_0[x_3, x_4] = A_0$ gives $\mathrm{PLU}(A_0)$ and $\mathrm{PMon}(A_0)$.

3. $\operatorname{Spec} A_0 = \mathbb{A}^4_k$ is an affine open neighbourhood of the origin in $X = \mathbb{A}^4_k$, which is integral, regular and quasi-projective. By Lemma 14.42.3, $\mathrm{PLU}(A_0)$ gives $\mathrm{PLU}(A, v)$. Theorem 14.42.4, part 1, gives $\mathrm{LU}^{\rm rel}(v, Y)$ in blowup form for each input with this $X$ and this $s$, with one ideal $J$ for finitely many inputs. That part needs no condition on the rank and no (C). Since $v$ has rank one, it satisfies (C) by Lemma 12.38.15, and Theorem 14.42.4, part 3, gives the five statements.

4. Let $Z \subseteq \mathcal{O}_v$ be finite. By part 2 there is a punctual ideal $L$ of $A_0$ with $\mathcal{O}(A_0, L, v)$ regular and containing $Z$. If $l \in L$ is $v$-minimal, this ring is the local ring of the affine model $A_0[L/l]$ at its center. $\square$

In Step 5 of the proof of Theorem 12.48.6 we have $n = 4$ and $s = 3$. The values of the natural parameters $t_1, t_2$ are rational, so they span one dimension over $\mathbb{Q}$, and $\sqrt 2$ and $\sqrt 3$ add two more.

The corollary decides Problem 12.38.30, part 2, for its named test case, the valuation of Example 12.38.29 with the inputs over $\mathbb{A}^4_k$, and it does so over every field of characteristic $p$, not only over an algebraically closed one.

**Remark 12.48.8 (where the example sits).**

1. *Reduced type.* By Claim 3 of Example 12.38.29, $v$ has rank one, residue field $k$, so $d = 0$, rational rank $r = 3$, and the value group $vF = \Gamma_p + \mathbb{Z}\sqrt 2 + \mathbb{Z}\sqrt 3$, which is not finitely generated. If $(F, v)$ were in the complete case of Definition 13.8.1, then $vF \cong \mathbb{Z}^3$ by Proposition 13.8.3, part 1 (Proposition 2.7.9, part 1). So $v$ is not in the complete case, and it is of reduced type in the sense of Corollary 14.10.20. So Corollary 12.48.7, part 2, gives $\mathrm{PMon}(k[u_1, \dots, u_4])$ for a valuation of reduced type with $n = 4$. The remark after Proposition 14.41.6 said that no such case was known.
2. *The quadratic sequence of $A$.* The proof uses the quadratic sequence of the surface ring $k[u_1, u_2]_{(u_1, u_2)}$ and one toric chart. It never uses the quadratic sequence of $A$ along $v$. That sequence has a convergent sum $\sum_i\delta_i$, because $v$ has rational rank $3$ (Proposition 14.41.3, part 4), so Lemma 14.40.1, part 2, does not apply to it. We still do not know whether it reaches $\mathcal{O}_v$, so we do not know whether Corollary 14.42.6 applies to $v$.
3. *The mechanism of [KK05].* Remark 12.38.28, item (M1), explains why the mechanism of Knaf and Kuhlmann fails here for the transcendence basis $(t, z, x_3, x_4)$. The proof above does not use [KK05]. Its part over $E$ is local uniformization in dimension $2$, which holds in every characteristic.

Status: item 1 is proved here, given Claim 3 of Example 12.38.29, Proposition 13.8.3 and Corollary 14.10.20. Items 2 and 3 are comparisons.

Lean: none.

**Remark 12.48.9 (other product valuations).** Theorem 12.48.6 needs an affine model $D_0$ of $v_E$ with a regular local ring at the center, and a reaching quadratic sequence, or (★).

1. *Factors of transcendence degree $2$.* Let $m = 2$, and let $v_E$ be any nontrivial valuation of rank one with residue field $k$. A model $D_0$ exists by local uniformization in transcendence degree $2$ over each field (Volume 5, Proposition 3.1.2), and the quadratic sequence reaches $\mathcal{O}_{v_E}$ by Volume 5, Theorem 1.2.6. So, for $n = 4$ and any two product coordinates, $\mathrm{PLU}$ and $\mathrm{PMon}$ hold at each product model $D_0[y_3, y_4]$ with $D_0$ regular at the center. This covers every valuation built as in Example 12.38.29 from a valuation of rank one of a surface, with two monomial directions. When the value group of $v_E$ is not finitely generated, as in Example 12.38.29, these valuations are not in the complete case, by the argument of Remark 12.48.8, item 1.
2. *Discrete factors of transcendence degree $3$.* Let $k$ have characteristic $p$, let $m = 3$, let $v_E$ be discrete with residue field $k$, and let $y_4$ be one product coordinate with an irrational value $\alpha$. A model $D_0$ exists by Theorem 13.6.6, and the quadratic sequence reaches $\mathcal{O}_{v_E}$ by Lemma 14.40.1, part 3. So $\mathrm{PLU}(D_0[y_4])$ and $\mathrm{PMon}(D_0[y_4])$ hold. The valuation $v$ has rank one, rational rank $2$, $d = 0$ and $vF = \mathbb{Z} + \mathbb{Z}\alpha$, so it is not an Abhyankar valuation and it is not discrete. But it is in the complete case. Let $t \in E$ have value $1$. By Proposition 13.8.3, part 3, $k(t)$ is dense in $E$. Then $k(t, y_4)$ is dense in $F = E(y_4)$: approximate the coefficients of $f, g \in E[y_4]$ by elements of $k(t)$ to get $f', g' \in k(t)[y_4]$ with $v(f - f')$ and $v(g - g')$ large; then $v(g') = v(g)$, and $f/g - f'/g' = (f(g' - g) + g(f - f'))/(gg')$ has large value. On $k(t, y_4)$ the valuation has rational rank $2$, so it is an Abhyankar valuation with value group $\mathbb{Z} + \mathbb{Z}\alpha$ and residue field $k$. So local uniformization for these valuations is already known from [KK09, Theorem 1.5] (Theorem 13.8.2), and they are not of reduced type. What is new for them is the punctual statement.
3. *Factors of transcendence degree $3$ with a value group that is not discrete.* Then $\sum_i\delta_i$ may converge, and we do not know whether the quadratic sequence reaches $\mathcal{O}_{v_E}$. Property M in transcendence degree $3$ (Theorem 3.48.7) makes a finite subset of $D_0$ monomial in some later regular local ring, but it gives no control of the chart denominator $H$. If we monomialize $H$, the model changes, and with it the denominator. So (★) is open here. By Theorem 12.48.6, (★) for such a factor would give $\mathrm{PLU}$ at the product models with one monomial direction in dimension $4$.

Status: items 1 and 2 are proved here, given Theorem 12.48.6, the cited results, and for item 2 Proposition 13.8.3 and Theorem 13.8.2. Item 3 is a comparison.

Lean: none.

**Remark 12.48.10 (product coordinates are not unique).** In Corollary 12.48.7 put $y_3 = \theta x_3 = x_3/u_1$ and $y_4 = x_4$. Then $F = E(y_3, y_4)$, $v(y_3) = \sqrt 2 - 1/p > 0$ and $v(y_4) = \sqrt 3$, and these values are linearly independent over $\mathbb{Q}$ modulo $\mathbb{Q}$. So $y_3, y_4$ are product coordinates too, and Theorem 12.48.6 gives $\mathrm{PLU}$ at the product model
$$k[u_1, u_2, \theta x_3, x_4] = A_0[x_3/u_1],$$
where the equality holds because $x_3 = u_1 \cdot (\theta x_3)$. So Theorem 12.48.6 gives $\mathrm{PLU}$ at each model $D[y']$ with $D$ an affine model of $v_E$ that is regular at its center and $y'$ any pair of product coordinates. We do not know whether the local rings of these models are cofinal among the local rings of the affine models that contain $A_0$.

Status: proved here, given Theorem 12.48.6.

Lean: none.

### What stays open

**Problem 12.48.11 (beyond the product models).** Let $k$ be a field of characteristic $p$.

1. *Cofinality.* Let $v$ and $A_0$ be as in Corollary 12.48.7. Does each affine model $C \supseteq A_0$ of $v$ lie in an affine model $B$ whose local ring at the center is the local ring of a product model at its center? The property $\mathrm{PLU}(B)$ depends only on $B_{\mathfrak{b}}$, by the argument of Lemma 14.42.3 with Lemma 14.21.4, and $v$ has local uniformization (Corollary 12.48.7, part 4). So a positive answer would give, by Theorem 14.39.6, parts 3 and 4, $(\mathrm{Pt})(C)$ for each affine model $C \supseteq A_0$, which is the statement that kernel G needs for this $v$ (Remark 14.42.7). Section 12.49 answers this item. The answer is no: the affine model $A_0[u_1^{2p}/x_3, u_1^{2p}/x_4]$ lies in no product local ring (Proposition 12.49.1). But $\mathrm{PLU}(C)$, and so $(\mathrm{Pt})(C)$, holds at every affine model $C$ of $v$ (Theorem 12.49.4 and Corollary 12.49.7).
2. *The quadratic sequence of $A$.* Does the quadratic sequence of $A$ along the valuation of Example 12.38.29 reach $\mathcal{O}_v$?
3. *Iteration.* The ring $R'$ of Theorem 12.48.6 has a regular system of parameters that mixes the parameters of $E$ with the product coordinates. Is $R'$ the local ring of a product model $D[y']$ at its center, for some affine model $D$ of $v_E$ and some product coordinates $y'$? A positive answer would let us apply Theorem 12.48.6 again above $R'$.
4. *Factors of transcendence degree $3$.* Prove (★) for a valuation of rank one of a function field of transcendence degree $3$ with value group $\Gamma_p$ and residue field $k$, or find one for which it fails.
5. *Rational rank $1$.* Decide $\mathrm{PLU}(A, v)$ for one valuation $v$ of rank one and rational rank $1$ at a closed point of $\mathbb{A}^4_k$, with residue field $k$ and a value group that is not finitely generated. Such a valuation has no product coordinates, because each product coordinate adds $1$ to the rational rank. One candidate embeds $k(u_1, \dots, u_4)$ in $k((\Gamma_p))$, with $u_1 = 1/\theta$, $u_2 = z$, and two further series $u_3, u_4$ of positive value such that $u_1, \dots, u_4$ are algebraically independent. Section 12.51 answers this item for a large class. If $F$ is generated over a subfield $E$ of transcendence degree $2$ by two elements that are dense over $E$, with the coordinates polynomial in them over a finitely generated subring of $\mathcal{O}_{v_E}$, then $\mathrm{PLU}(A, v)$, $\mathrm{PMon}$ and the pointwise step hold (Theorem 12.51.3 and Corollary 12.51.5). This covers every valuation with a dense coordinate plane (Corollary 12.51.6) and every valuation whose restriction to a coordinate $3$-space is discrete (Corollary 12.51.8). For the valuation of Corollary 12.51.12, with value group $\mathbb{Z}[1/p]$, the quadratic sequence of $A$ does not reach $\mathcal{O}_v$, yet $\mathrm{PLU}(A, v)$ holds. The rest of item 5 is Problem 12.51.15.
6. *Rational rank $2$ or $3$ without a product structure.* Decide $\mathrm{PLU}(A, v)$ for a valuation of rank one, rational rank $2$ or $3$ and residue field $k$ at a closed point of $\mathbb{A}^4_k$ that is not a product valuation over any subfield.

Status: item 1 is answered in Section 12.49 (Proposition 12.49.1 and Theorem 12.49.4). Item 5 is answered in Section 12.51 for the valuations of Corollary 12.51.5, and the rest of it is Problem 12.51.15. Items 2, 3, 4 and 6 are open.

Lean: none.

Item 5 is the real test for kernel P and kernel G in dimension $4$. Dimension $2$ is no test, since there $\mathrm{PLU}$ always holds (Corollary 14.39.7, part 3). By Theorem 12.48.6, item 4 would settle every product valuation in dimension $4$ with one monomial direction, but not the valuations of item 5.

### Exercises

1. In Example 12.48.5 with $p = 2$, list the natural parameters of the levels $0$, $1$, $2$ and $3$, and compute $H_1$, $H_2$ and $H_3$. Check by hand that $H_3e_{l,2} \in k[u_1, u_2]$ for $l = 0, 1, 2$. Hint: $H_j = u_1^{2^j - 1}$ and $e_{l,2} = u_2/u_1^{l + 1}$ for $l \le 2$.
2. Let $E = k(u)$ with the $u$-adic valuation, and let $v$ be the monomial valuation of $E(x)$ with $v(x) = 1$, which is not a product valuation over $E$. Show that the residue field of $v$ is $k(x/u)$, and that the element $x - u$ has no dominant term in the sense of Step 3 of the proof of Theorem 12.48.6. Hint: $v(x) = v(u)$.
3. Show that $k[u_1, u_2, \theta x_3, x_4] = A_0[x_3/u_1]$ in Remark 12.48.10, and that $\theta x_3 \notin D[x_3, x_4]$ for every affine model $D$ of $v_E$. Hint: $v(\theta) < 0$, and use Lemma 12.48.2, part 2, to read off the coefficient of $x_3$.
4. In Corollary 12.48.7, show that the number $s$ of Proposition 14.41.4, for the parameters $X = (t_1, t_2, x_3, x_4)$ of Step 2, is $3$. Show that for every product valuation of a function field of transcendence degree $n$ with $m \ge 2$ and $\operatorname{rr}(v_E) = 1$ we get $s < n$. Hint: the values of $t_1, \dots, t_m$ lie in $\mathbb{Q}vE$, and the values of the product coordinates are linearly independent modulo $\mathbb{Q}vE$.

### What this section does not prove

- It does not prove $\mathrm{PLU}$ at the affine models of the valuation of Example 12.38.29 that are not product models, so it does not prove $(\mathrm{Pt})$ for this valuation at each model above $A_0$ (Problem 12.48.11, item 1). Section 12.49 proves both (Theorem 12.49.4 and Corollary 12.49.7).
- It does not decide whether the quadratic sequence of $A$ reaches $\mathcal{O}_v$, and it does not use Corollary 14.42.6.
- It does not prove the pointwise step at other regular points, for example at the center of $v$ on the model $\operatorname{Spec} R'$ of a toric chart.
- It does not touch the patching step (Problem 12.38.30, part 3, and Remark 14.42.8), $\mathrm{RelPrinc}_{4, \rm closed}(k)$, kernel P or T8 beyond the pointwise statement of Corollary 12.48.7.
- It proves nothing for valuations of rank one in dimension $4$ that are not product valuations, in particular those of rational rank $1$. Section 12.51 treats a class of the latter (Corollary 12.51.5).

### Status

- Definition 12.48.1: definition.
- Lemma 12.48.2: proved here.
- Lemma 12.48.3: proved here, given Lemma 14.13.5 and Lemma 3.43.2 (D1).
- Lemma 12.48.4: proved here, given Lemma 12.48.3, Volume 5, Theorem 1.2.6, Lemma 14.40.1 and [Mat, Theorems 14.2, 14.3 and 20.3].
- Example 12.48.5: computed here by hand. The referee checked the expansions of part 2 by machine for $p = 2$ and $p = 3$. No result depends on it.
- Theorem 12.48.6: proved here, given Lemmas 12.48.2 to 12.48.4, Proposition 14.41.4, Theorem 14.39.6, part 1, fact (A), Lemma 14.13.5 and Lemma 3.43.2 (D1).
- Corollary 12.48.7: proved here, given Theorem 12.48.6, Volume 5, Theorem 1.2.6, Lemmas 12.38.15 and 14.42.3, Theorem 14.42.4, and the transcendence of $z$ over $k(t)$ from [Kuh00, Example 27].
- Remarks 12.48.8 to 12.48.10: as stated after each of them.
- Problem 12.48.11: item 1 is answered in Section 12.49. Items 2 to 6 are open. Problem 12.38.30 stays open, but its part 2 is decided for the valuation of Example 12.38.29 and the inputs over $\mathbb{A}^4_k$.
- The results come from a research note of this project and a referee report on it. The handbook contains only what the referee accepts. While we wrote this section we made these corrections. (1) The note cited [Mat, Theorem 15.6] for $\dim R_{j+1} = m$. That theorem is the dimension inequality, and equality needs more. We cite Lemma 3.43.2 (D1) instead. (2) The note said that the sum $\sum_i\delta_i$ for the field $E$ of Example 12.38.29 can converge. This is not proved, and we say only that it may converge. (3) The note gave $x_3/u_1$ as an element that lies in no product model. It lies in the product model $A_0[x_3/u_1]$ of Remark 12.48.10, so we dropped the claim and state cofinality as an open question (Problem 12.48.11, item 1). We also replaced "$D$ inside $E$" by "$D$ an affine model of $v_E$". (4) The note listed the products of a discrete factor of transcendence degree $3$ with one monomial direction as a new case. They are in the complete case, so local uniformization for them is known [KK09, Theorem 1.5], and they are not of reduced type (Remark 12.48.9, item 2). We also cite the existence of a regular model of the factor. (5) The note did not check that the valuation of Example 12.38.29 is of reduced type. Remark 12.48.8, item 1, checks it. (6) The note used several facts from [Kuh00, Example 27]. Only the transcendence of $z$ over $k(t)$ is needed for Corollary 12.48.7.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The section answers the first question of the list "What stays open" of Section 14.42 for its named test case. The key point is that the defect valuation of Kuhlmann, extended by monomial variables as in Example 12.38.29, is a product: its defect lives in a field of transcendence degree $2$, where the theorem of Abhyankar gives a reaching quadratic sequence in every characteristic. The monomial extension of a valuation to a rational function field is classical, and Lemma 12.48.2 proves the form that we need. The punctual toric charts of Proposition 14.41.4 and the reduction to good models of Theorem 14.39.6 are results of this project. The results of this section are results of this project, not in a journal. A referee of this project checked them.

- [Abh56] S. S. Abhyankar, On the valuations centered in a local domain, Amer. J. Math. 78 (1956), 321-348. Used: the theorem on quadratic sequences in dimension $2$, through Volume 5, Theorem 1.2.6, in Lemma 12.48.4 and Corollary 12.48.7.
- [CLS] D. A. Cox, J. B. Little and H. K. Schenck, Toric Varieties, Graduate Studies in Mathematics 124, American Mathematical Society (2011). Used: Theorem 11.1.9, through Proposition 14.41.4, in Theorem 12.48.6.
- [CP19] V. Cossart and O. Piltant, Resolution of singularities of arithmetical threefolds, J. Algebra 529 (2019), 268-535. Not used in a proof of a main result. Cited through Theorem 13.6.6 for the existence of a regular model in Remark 12.48.9, item 2, and through Theorem 3.48.7 in item 3.
- [KK05] H. Knaf and F.-V. Kuhlmann, Abhyankar places admit local uniformization in any characteristic, Ann. Sci. ENS 38 (2005), arXiv math/0304159. Not used in a proof. Mentioned in Remark 12.48.8, item 3, through Remark 12.38.28.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), 428-453. Not used in a proof of a main result. Cited through Theorem 13.8.2 in Remark 12.48.9, item 2.
- [Kuh00] F.-V. Kuhlmann, Valuation theoretic and model theoretic aspects of local uniformization, in: Resolution of Singularities (Obergurgl 1997), Progress in Mathematics 181, Birkhäuser (2000), 381-456, arXiv:1003.5689. Used: Example 27, only for the transcendence of $z$ over $k(t)$, in Corollary 12.48.7, and through Claim 3 of Example 12.38.29 in Remark 12.48.8.
- [Mat] H. Matsumura, Commutative Ring Theory, Cambridge Studies in Advanced Mathematics 8, Cambridge University Press (1986). Used: Theorem 14.2 (dimension modulo part of a system of parameters), Theorem 14.3 (a regular local ring is a domain) and Theorem 20.3 (a regular local ring is a unique factorization domain), in Lemma 12.48.4.
