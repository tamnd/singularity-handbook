---
title: "The reduction to closed first entries for the family"
nodes: []
sources: [Kuh-book, Liu]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The reduction to closed first entries for the family

Sections 9.108, 9.109 and 9.111 tested the members of the family of Section 9.106 one first entry at a time. A first entry $w$ fails when $t_1$ or $t_2$ has algebraic type over $K_0(w)$. Then $w$ is the first entry of no generating good pair and of no henselian good pair. The list of candidates is infinite, and the earlier sections did not say which candidates matter. This section reduces the list. It also adds new candidates that fail.

The reduction has three steps. First, the algebraic type passes down along algebraic extensions with no condition on distances (Lemma 9.115.1, which we call lemma M). Second, the first entry test of Proposition 9.108.2 works with any witness $y \in F^h$, not only with $t_1$ or $t_2$. We call an element *blocked* if some witness has algebraic type over it (Definition 9.115.2). Third, by the Lüroth theorem every first entry $u \in F$ lies in a field $K_0(g)$ that is relatively algebraically closed in $F$, and lemma M passes the property "not blocked" from $u$ up to $g$. So cell 3 and the statement (HGP) depend only on these closed entries $g$ (Theorem 9.115.5).

We prove these things.

- Lemma M (Lemma 9.115.1). If $L$ is algebraic over $L'$ and $t$ has algebraic type over $L$, then $t$ has algebraic type over $L'$.
- The first entry test with any witness (Lemma 9.115.3). A blocked element is the first entry of no henselian good pair.
- The reduction (Theorem 9.115.5). $F$ lies in cell 3 if and only if some closed entry $g$ of class I is not blocked. $F^h$ has a henselian good pair if and only if some closed entry $g$ is not blocked and has a partner $v \in F^h$ with $h(K_0(g, v)) = F^h$. If every closed entry is blocked, then $F$ lies in (O2) if and only if $F$ has no datum of Theorem 9.4.6. Corollary 9.115.6 draws three consequences.
- An entry that is not of class I (Proposition 9.115.7). The element $w_0 = t_1^2 + t_2^3$ is a closed entry, and $F$ is not a rational function field over $K_0(w_0)$.
- Frobenius polynomial entries (Theorem 9.115.8). A first entry $t_1^{2^s} + Q(t_2)$ fails under three conditions on values. For $s = 0$ the theorem contains Theorem 9.109.14 for these entries and drops its parity condition (Remark 9.115.9). In the sample member $w_0$ fails (Example 9.115.10, Corollary 9.115.11).
- Rational entries (Theorem 9.115.12). A first entry $t_1 + \varphi(t_2)$ with a rational function $\varphi$ fails under conditions on the poles of $\varphi$. Proposition 9.115.13 treats one pole term.
- The root $z_1$ (Proposition 9.115.14). When $\nu(\theta_2) \ge 0$, a strict inequality between two distances would make $z_1$ blocked.
- Condition (C4) at blocked entries (Proposition 9.115.15). At each blocked first entry the conclusion of (C4) of Proposition 9.111.29 holds. This does not prove (C4) in full (Remark 9.115.16).

We do not decide cell 3 against cell 4, and we give no member in (O2).

The section has seven parts. Part A proves lemma M and the first entry test with any witness. Part B proves the reduction to closed entries. Part C gives a closed entry that is not of class I. Part D treats the Frobenius polynomial entries and the sample member. Part E treats the rational entries. Part F treats the root $z_1$. Part G treats condition (C4).

### Setting

We keep the family of Definition 9.106.1 and the notation of Sections 9.108, 9.109 and 9.111. So $p = 2$, $K_0 = k(u_1, u_2)$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $H = k((u^{\Gamma_0}))$ and $\mathbb{M} = k((u^G))$ with $G = \mathbb{Q}\Gamma_0$. The field $H$ is henselian and complete, $\mathbb{M}$ is algebraically closed, and $F \subseteq F^h \subseteq \hat F \subseteq H$. Every field $L$ with $K_0 \subseteq L \subseteq H$ is immediate over $K_0$. We also keep $t_2 = \sum_ja_ju^{\gamma_j}$, $S_n$, $y_n$, $s_n$, $c_n = b_nu^{\mu_n}$, $t_1 = \sum_nc_ny_n$, $T_N$, $R_N$, $\nu_n = \nu(R_n)$, $\delta$, $e_n = \mu_n + \lambda/2^n$, $\ell_n(\gamma) = \mu_n + \gamma/2^n$, $E = K_0(t_1)$, $U = K_0(t_2)$, $F = K_0(t_1, t_2)$ and $\Sigma^* = \operatorname{dist}(t_2, E^{ac})$. In characteristic 2, $R_1 = t_1 + c_0t_2 = c_1y_1 + R_2$. We use the facts (F1) to (F6) of Section 9.108 and the inequalities (1) before Definition 9.108.10.

At a level $M \ge 1$ we use, as in Section 9.109, the Gauss valuations $v_J$ with the centre $\alpha_J \in K_0$, the element $\pi_J = u^{\gamma_J/2^M}$, $X_J = Z - \alpha_J$, the residue $\bar Z$ of $X_J/\pi_J$, the elements $\sigma_n \in K_0$ of (F6), and $Y(Z) = Z^{2^M} + \sigma_0$. Put $c = Y(\alpha_J) \in K_0$ and $\hat Y = Y(Z) - c = X_J^{2^M}$, so $v_J(\hat Y) = \gamma_J$. By the Setting of Section 9.109, for nonzero $Q \in K_0^{ac}[Z]$ and $J$ large, $\nu(Q(\alpha_J)) = \nu(Q(y_M))$. For a polynomial $Q$ over a field we write $Q^{[j]}$ for its Hasse derivatives: $Q(X + D) = \sum_{j \ge 0}Q^{[j]}(X)D^j$.

Let $L$ be a field with $K_0 \subseteq L \subseteq \hat F$, and let $y \in \hat F$ be transcendental over $L$. By the trichotomy of Section 9.4 (the text before Lemma 9.4.1), $y$ is exactly one of: dense over $L$; of transcendental type over $L$ and not dense; of algebraic type over $L$. As in Definition 9.108.1, $y$ is *good* over $L$ if it is dense or of transcendental type over $L$. By Lemma 9.24.15, goodness over $L$ is the same as goodness over $h(L)$. We use the test (T) of the proof of Proposition 9.108.5: if $K_0 \subseteq B \subseteq \hat F$, and $t \in \hat F$ is transcendental over $B$ with $\operatorname{dist}(t, B) < \operatorname{dist}(t, B^{ac})$, then $t$ has algebraic type over $B$. The proof given there holds for every such $t$. "Fails" is meant in the sense of Definition 9.109.1, and HGP means henselian good pair for $N_2 = F^h$ (Definition 9.108.1, part 2).

The field $F = K_0(t_1, t_2)$ is purely transcendental of degree 2 over $K_0$. So $K_0$ is relatively algebraically closed in $F$, and every element of $F \setminus K_0$ is transcendental over $K_0$.

### Part A. Lemma M and the first entry test with any witness

Lemma 9.109.2 passes failure from a field to a subfield only when the failure comes from the distance test. The next lemma removes this condition.

**Lemma 9.115.1 (lemma M).** Let $L'$ and $L$ be fields with $K_0 \subseteq L' \subseteq L \subseteq \hat F$ and $L$ algebraic over $L'$. Let $t \in \hat F$ be transcendental over $L$ and of algebraic type over $L$. Then $t$ is transcendental over $L'$ and of algebraic type over $L'$.

Status: a result of this project. The proof is complete here. It strengthens Lemma 9.109.2: no distance test is needed.

This statement is not in Lean.

*Proof.* Since $L$ is algebraic over $L'$, $t$ is transcendental over $L'$, and $L^{ac} = L'^{ac}$. An element of algebraic type is not dense, so $\operatorname{dist}(t, L) < \infty$. The approximation type of $t$ over $L$ is not transcendental. So Lemma 9.6.1, part 2, in the algebraically closed field $\mathbb{M}$, gives an element $a \in \mathbb{M}$, algebraic over $L$, with $\nu(t - a) \ge \operatorname{dist}(t, L)$. Then $a$ is algebraic over $L'$. Since $L' \subseteq L$, $\operatorname{dist}(t, L') \le \operatorname{dist}(t, L) < \infty$. So $\nu(t - a) \ge \operatorname{dist}(t, L')$. By Lemma 9.6.1, part 1, the approximation type of $t$ over $L'$ is not transcendental. The element $t$ is not dense over $L'$, because $\operatorname{dist}(t, L') < \infty$. By the trichotomy with $L'$ in place of $L$, $t$ has algebraic type over $L'$. $\square$

The first entry test of Proposition 9.108.2 asks that $t_1$ or $t_2$ has algebraic type over $K_0(w)$. Its proof uses only that this element lies in $F^h$ and is transcendental over $K_0(w)$. So we give the property a name.

**Definition 9.115.2 (closed entries, class I and blocked elements).**

1. A *closed entry* is an element $g \in F \setminus K_0$ such that $K_0(g)$ is relatively algebraically closed in $F$. We write $\mathcal{G}$ for the set of closed entries.
2. A closed entry $g$ is *of class I* if $F = K_0(g, v')$ for some $v' \in F$.
3. Let $u \in F^h$ be transcendental over $K_0$. We say that $u$ is *blocked* if some $y \in F^h$, transcendental over $K_0(u)$, has algebraic type over $K_0(u)$. Such a $y$ is a *witness* for $u$.

Status: a definition of this project.

This statement is not in Lean.

A first entry $w$ that fails (Definition 9.109.1) is blocked, with the witness $t_1$ or $t_2$. The word "blocked" here has no relation to the blocked monomial towers of Section 9.19.

**Lemma 9.115.3 (the first entry test with any witness).** Let $u \in F^h$ be transcendental over $K_0$, and put $B = K_0(u)$.

1. Let $u$ be blocked. Then no $\eta \in F^h$ with $F \subseteq h(B(\eta))$ is good over $B$, and each such $\eta$ has algebraic type over $B$. So $u$ is the first entry of no HGP, and of no generating good pair.
2. If some $\eta \in F^h$ with $F \subseteq h(B(\eta))$ is good over $B$, then $u$ is not blocked, and every $y \in F^h$ transcendental over $B$ is good over $B$.
3. Let $v \in F^h$ with $F^h = h(K_0(u, v))$. Then $(u, v)$ is an HGP if and only if $u$ is not blocked.

Status: a result of this project. The proof is complete here. It is Proposition 9.108.2 and Corollary 9.108.3 with any witness in place of $t_1$ or $t_2$.

This statement is not in Lean.

*Proof.* (1) Let $y$ be a witness for $u$, and let $\eta \in F^h$ with $F \subseteq h(B(\eta))$. As in the proof of Proposition 9.108.2, $\eta$ is transcendental over $B$, since $h(B(\eta))$ contains $F$, which has transcendence degree 2 over $K_0$. Put $H_0 = h_{F^h}(B)$ and $L = h_{F^h}(B(\eta))$. Then $L$ is henselian and contains $F$, so $L = F^h$, and $y \in L$. Since $y$ is transcendental over $B$ and $H_0$ is algebraic over $B$, $y \notin H_0$. Suppose that $\eta$ is of transcendental type over $B$ and not dense. Then Theorem 9.4.10, part A3, with the henselian field $F^h$ of rank one, says that $y$ is of transcendental type over $B$ and not dense. Suppose that $\eta$ is dense over $B$. Then Theorem 9.4.10, part B, says that $y$ is dense over $B$. The three cases of the trichotomy are exclusive, because $K_0 \subseteq B \subseteq \hat F$ and $y \in \hat F$. So in both cases $y$ is not of algebraic type over $B$, a contradiction. So $\eta$ is not good over $B$, and by the trichotomy it has algebraic type over $B$. An HGP $(u, \eta)$ has $F \subseteq F^h = h(B(\eta))$ and $\eta$ good over $B$, so there is none. A generating good pair is an HGP (the remark after Definition 9.108.1), so there is none either.

(2) The first claim is the contrapositive of part 1. Let $y \in F^h$ be transcendental over $B$. Since $u$ is not blocked, $y$ is not of algebraic type over $B$. By the trichotomy, $y$ is good over $B$.

(3) Since $F^h = h(K_0(u, v))$ has transcendence degree 2 over $K_0$, $v$ is transcendental over $B$. By Definition 9.108.1, part 2, which is Definition 9.24.17, part 1, for the data of T5-R of Corollary 9.106.13, part 1, $(u, v)$ is an HGP if and only if $v$ is good over $B$. If $(u, v)$ is an HGP, then part 2 with $\eta = v$ shows that $u$ is not blocked. If $u$ is not blocked, then part 2 shows that $v$ is good over $B$. $\square$

### Part B. The reduction to closed entries

For $u \in F \setminus K_0$ put $C_u = F \cap K_0(u)^{ac}$. This is the relative algebraic closure of $K_0(u)$ in $F$.

**Lemma 9.115.4 (the closed entry of an element).** Let $u \in F \setminus K_0$. Then $C_u = K_0(g)$ for some $g \in \mathcal{G}$. Also $u \in K_0(g)$, $K_0(g)$ is algebraic over $K_0(u)$, and $C_g = K_0(g)$.

Status: a result of this project. The proof is complete here. It uses Theorem 9.74.2.

This statement is not in Lean.

*Proof.* By the Setting, $u$ is transcendental over $K_0$. The field $C_u$ lies between $K_0(u)$ and $F$, and it is algebraic over $K_0(u)$. So $\operatorname{trdeg}_{K_0}C_u = 1$. The elements $t_1, t_2$ are algebraically independent over $K_0$. By Theorem 9.74.2 with $K = K_0$, $y_1 = t_1$ and $y_2 = t_2$, $C_u = K_0(g)$ for some $g \in C_u$. Since $C_u$ has transcendence degree 1, $g \notin K_0$. Let $z \in F$ be algebraic over $C_u$. Then $z$ is algebraic over $K_0(u)$, so $z \in C_u$. So $K_0(g) = C_u$ is relatively algebraically closed in $F$, and $g \in \mathcal{G}$. Clearly $u \in C_u = K_0(g)$, and $K_0(g)$ is algebraic over $K_0(u)$. Then $K_0(g)^{ac} = K_0(u)^{ac}$, so $C_g = C_u = K_0(g)$. $\square$

**Theorem 9.115.5 (the reduction to closed entries).** For every member $F$ of the family:

- (a) $F$ lies in cell 3 if and only if some $g \in \mathcal{G}$ of class I is not blocked.
- (b) $F^h$ has an HGP if and only if there are $g \in \mathcal{G}$ and $v \in F^h$ such that $g$ is not blocked and $h(K_0(g, v)) = F^h$. Then $(g, v)$ is an HGP.
- (c) If every $g \in \mathcal{G}$ is blocked, then $F^h$ has no HGP, no good pair generates $F$, and (C1) of Proposition 9.111.29 holds. Then $F \in$ (O2) if and only if (C5) holds, if and only if M($F$) fails.
- (d) Let $w \in F^h$ be blocked, with a witness $y$. Then every $w' \in K_0(w) \setminus K_0$ is blocked, with the same witness $y$.
- (e) If $F$ lies in cell 4, then every $g \in \mathcal{G}$ of class I is blocked, and so is every $u \in F \setminus K_0$ such that $F = C_u(v')$ for some $v' \in F$.

Status: a result of this project. The proof is complete here.

This statement is not in Lean.

*Proof.* (d) Write $w' = f(w)$ with $f \in K_0(X) \setminus K_0$. The element $w$ is transcendental over $K_0$, and $w$ is a root of the nonzero polynomial $f_1(X) - w'f_2(X)$ over $K_0(w')$, where $f = f_1/f_2$ with $f_1, f_2$ coprime. If $w'$ were algebraic over $K_0$, then $w$ would be algebraic over $K_0$, which is false. So $w'$ is transcendental over $K_0$, and $K_0(w)$ is algebraic over $K_0(w')$. The witness $y$ is transcendental over $K_0(w)$, so also over $K_0(w')$. By lemma M with $L' = K_0(w')$ and $L = K_0(w)$, $y$ has algebraic type over $K_0(w')$.

(a) Since $t_2$ has algebraic type over $E$ (Corollary 9.106.19, part 2), $F$ lies in cell 3 if and only if a good pair $(w, s)$ of elements of $F$ generates $F$, that is $F = k(x, w, s) = K_0(w, s)$ (Section 9.1 and Proposition 9.20.6). Let $(w, s)$ be such a pair. Then $w \notin K_0$, since $K_0(w, s)$ has transcendence degree 2. The element $s$ lies in $F \subseteq F^h$, $F \subseteq h(K_0(w)(s))$, and $s$ is good over $K_0(w)$. By Lemma 9.115.3, part 2, $w$ is not blocked. Take $g$ with $C_w = K_0(g)$ (Lemma 9.115.4). If $g$ were blocked, then part (d), with $w \in K_0(g) \setminus K_0$, would make $w$ blocked. So $g$ is not blocked. Also $F = K_0(w, s) \subseteq K_0(g, s) \subseteq F$, since $w \in K_0(g)$. So $F = K_0(g, s)$, and $g$ is of class I. Conversely, let $g \in \mathcal{G}$ be of class I and not blocked, with $F = K_0(g, v')$. Then $v'$ is transcendental over $K_0(g)$, since $F$ has transcendence degree 2. Since $g$ is not blocked, $v' \in F \subseteq F^h$ is not of algebraic type over $K_0(g)$. By the trichotomy, $v'$ is dense or of transcendental type over $K_0(g)$. So $(g, v')$ is a good pair in the sense of Section 9.1 that generates $F$, and $F$ lies in cell 3.

(b) Let $g \in \mathcal{G}$ and $v \in F^h$ with $g$ not blocked and $h(K_0(g, v)) = F^h$. Since $g \in F \subseteq F^h$ is transcendental over $K_0$, Lemma 9.115.3, part 3, shows that $(g, v)$ is an HGP. Conversely, let $F^h$ have an HGP. The data are data of T5-R with $\tau(F) = 2$ (F3). By Corollary 9.60.7, part 1, $F^h$ has an HGP $(s_1, t'_2)$ with $s_1 \in F$. Then $s_1 \notin K_0$, since $h(K_0(s_1, t'_2)) = F^h$ has transcendence degree 2. By Lemma 9.115.3, part 2, with $u = s_1$ and $\eta = t'_2$, $s_1$ is not blocked. Take $g$ with $C_{s_1} = K_0(g)$. As in part (a), part (d) shows that $g$ is not blocked. Also $F^h = h(K_0(s_1, t'_2)) \subseteq h(K_0(g, t'_2)) \subseteq F^h$, since $s_1 \in K_0(g)$ and $g, t'_2 \in F^h$. So $v = t'_2$ works.

(c) By part (a), $F$ is not in cell 3. By Corollary 9.106.19, part 3, $F$ lies in cell 4. This is (C1), and by Proposition 9.20.6 no good pair generates $F$. By part (b), $F^h$ has no HGP. By Definition 9.10.15, $F$ lies in (O) if and only if $F$ lies in cell 4, (C) fails and $F$ has no datum of Theorem 9.4.6. Condition (C) fails at every member (Corollary 9.106.13, part 3), and $F$ lies in cell 4. Since $\tau(F) = 2$, (O) and (O2) are the same for $F$ (Theorem 9.106.22). So $F \in$ (O2) if and only if $F$ has no datum of Theorem 9.4.6, which is (C5). By Theorem 9.106.22, M($F$) fails if and only if $F \in$ (O2).

(e) If $F$ lies in cell 4, then it does not lie in cell 3, and part (a) shows that every $g \in \mathcal{G}$ of class I is blocked. Let $u \in F \setminus K_0$ with $F = C_u(v')$, and take $g$ with $C_u = K_0(g)$. Then $F = K_0(g, v')$, so $g$ is of class I and blocked. Since $u \in K_0(g) \setminus K_0$, part (d) shows that $u$ is blocked. $\square$

Part (d) is the form of lemma M that we use most. It replaces Lemma 9.109.2 and Corollary 9.108.3, part 5.

**Corollary 9.115.6 (three consequences).**

1. If $F \in$ (O2), then every $g \in \mathcal{G}$ that has some $v \in F^h$ with $h(K_0(g, v)) = F^h$ is blocked, and every $g \in \mathcal{G}$ of class I is blocked.
2. Let $w \in F^h$ be transcendental over $K_0$, with $h(K_0(w))$ algebraically maximal. Then $w$ is not blocked. So the route of Theorem 9.111.7 through an algebraically maximal base is the special case of Theorem 9.115.5 where $h(K_0(g))$ is algebraically maximal.
3. Let $F$ lie in cell 4, and let $F^h$ have an HGP. Then every pair $(g, v)$ of Theorem 9.115.5, part (b), has $g$ not of class I.

Status: a result of this project. The proof is complete here.

This statement is not in Lean.

*Proof.* (1) By Corollary 9.60.7, part 3, $F^h$ has no HGP. So Theorem 9.115.5, part (b), shows that each such $g$ is blocked. By (C1) of Proposition 9.111.29, $F$ lies in cell 4. Then Theorem 9.115.5, part (e), shows that each $g$ of class I is blocked.

(2) Let $y \in F^h$ be transcendental over $K_0(w)$. Since $F^h \subseteq H$, Lemma 9.111.4 shows that $y$ is good over $K_0(w)$. By the trichotomy, $y$ is not of algebraic type over $K_0(w)$. So $w$ is not blocked.

(3) In cell 4, Theorem 9.115.5, part (e), makes every $g$ of class I blocked. In a pair $(g, v)$ of part (b), $g$ is not blocked. $\square$

So the class I entries test cell 3 only. The entries $t_1$, $t_2$, $R_1$, and every entry $t_1 + \varphi(t_2)$ of Part E have $F = K_0(w, t_2)$, so they are closed entries of class I. In cell 4 they are all blocked. A henselian good pair in cell 4 needs a closed entry that is not of class I. Part C shows that such entries exist.

### Part C. A closed entry that is not of class I

**Proposition 9.115.7 (the entry $w_0 = t_1^2 + t_2^3$).** Put $w_0 = t_1^2 + t_2^3$ and $L = K_0(w_0)$.

1. $t_1$ is transcendental over $L$. The polynomial $P = X^2 + Y^3 + w_0$ is irreducible over $L^{ac}$. The kernel of the map $L[X, Y] \to F$ with $X \mapsto t_1$ and $Y \mapsto t_2$ is $(P)$, and $[F : L(t_1)] = 3$.
2. $L$ is relatively algebraically closed in $F$. So $w_0 \in \mathcal{G}$.
3. $F/L$ is separable.
4. The projective plane curve $C$ over $L$ with the equation $X^2Z + Y^3 + w_0Z^3 = 0$ is regular, its function field is $F$, and its arithmetic genus $p_a(C) = h^1(C, \mathcal{O}_C)$ is $1$.
5. $F$ is not $L(v')$ for any $v' \in F$. So $w_0$ is not of class I.

Status: a result of this project. The proof is complete here. Part 4 uses [Liu], Section 7.3, for the arithmetic genus of a plane curve and for the uniqueness of the normal projective model of a function field of one variable.

This statement is not in Lean.

*Proof.* (1) In characteristic 2, $t_1^2 + t_2^3 + w_0 = 2w_0 = 0$, so $P$ lies in the kernel. If $t_1$ were algebraic over $L$, then $t_2$, a root of $Y^3 + t_1^2 + w_0$, would be algebraic over $L(t_1)$, and $F$ would be algebraic over $L$. This is false, since $\operatorname{trdeg}_{K_0}F = 2$ and $\operatorname{trdeg}_{K_0}L \le 1$. So $t_1$ is transcendental over $L$, and $w_0 \notin K_0$. Now view $P$ as a monic polynomial of degree 2 in $X$ over $L^{ac}[Y]$. A factorization in $L^{ac}[X, Y]$ into two factors that are not units has the form $(X + a)(X + b)$ with $a, b \in L^{ac}[Y]$. Then $a + b = 0$, so $b = a$, and $a^2 = Y^3 + w_0$. This is impossible, because $Y^3 + w_0$ has odd degree. So $P$ is irreducible over $L^{ac}$, and so over $L$. The kernel is a prime ideal of $L[X, Y]$, and the image $L[t_1, t_2]$ has transcendence degree 1 over $L$. So the kernel is a prime of height 1 in the factorial ring $L[X, Y]$. It contains the prime $(P)$ of height 1, so it is $(P)$. Next, $L(t_1) = K_0(t_1, t_2^3)$, and $t_1, t_2^3$ are algebraically independent over $K_0$. The polynomial $Y^3 - t_2^3$ is irreducible over $K_0(t_1, t_2^3)$ by the Eisenstein criterion at the prime $t_2^3$ of $K_0(t_1)[t_2^3]$. So $[F : L(t_1)] = 3$.

(2) Put $A = L[X, Y]/(P)$, a domain with the fraction field $F$, by part 1. Since $L^{ac}$ is flat over $L$, $A \to A \otimes_LL^{ac} = L^{ac}[X, Y]/(P)$ is injective, and the target is a domain, by part 1. So $F \otimes_LL^{ac}$ is the localization of this domain at the nonzero elements of $A$, and it is a domain. Let $\alpha \in F$ be algebraic over $L$, and put $d = [L(\alpha) : L]$. Then $L(\alpha) \otimes_LL^{ac}$ embeds in $F \otimes_LL^{ac}$, so it is a domain. It has dimension $d$ over $L^{ac}$, so it is a finite field extension of the algebraically closed field $L^{ac}$. So $d = 1$, and $\alpha \in L$.

(3) $F = L(t_1, t_2)$ with $t_1$ transcendental over $L$, and $t_2$ is a root of $Y^3 + (t_1^2 + w_0)$ over $L(t_1)$. Its derivative is $3Y^2 = Y^2$. It is not $0$ at the roots, since $t_1^2 + w_0 = t_2^3 \ne 0$. So $t_2$ is separable over $L(t_1)$, and $F/L$ is separably generated.

(4) The homogeneous polynomial $X^2Z + Y^3 + w_0Z^3$ is irreducible, since its dehomogenization $P$ is irreducible and $Z$ does not divide it. So $C$ is integral, and its function field is the fraction field of $A$, which is $F$. The affine part $Z \ne 0$ is $\operatorname{Spec}A$. There $\partial P/\partial X = 2X = 0$ and $\partial P/\partial Y = 3Y^2 = Y^2$. By the Jacobian criterion, every point with $Y \ne 0$ is smooth, so regular. The points with $Y = 0$ satisfy $X^2 + w_0 = 0$. The element $w_0$ is transcendental over $K_0$, so it is not a square in $L = K_0(w_0)$, and $X^2 + w_0$ is irreducible over $L$. So the only such point is the maximal ideal $\mathfrak{m} = (Y, X^2 + w_0)$ of $A$. In the local ring $A_{\mathfrak{m}}$, $X^2 + w_0 = Y^3$. So $\mathfrak{m}A_{\mathfrak{m}} = (Y, Y^3) = (Y)$. A local domain of dimension 1 with a principal maximal ideal is a discrete valuation ring, so $A_{\mathfrak{m}}$ is regular. At infinity, $Z = 0$ gives $Y^3 = 0$, so the only point is $(1 : 0 : 0)$. In the chart $X = 1$ the equation is $Z + Y^3 + w_0Z^3 = 0$, and its derivative in $Z$ is $1 + 3w_0Z^2 = 1 + w_0Z^2$, which is $1$ at $Y = Z = 0$. So this point is smooth. Thus $C$ is regular. It is a plane curve of degree 3, so $p_a(C) = (3 - 1)(3 - 2)/2 = 1$ [Liu, Section 7.3].

(5) Suppose that $F = L(v')$. Then $v'$ is transcendental over $L$, and $F$ is the function field of $\mathbb{P}^1_L$. The curves $C$ and $\mathbb{P}^1_L$ are regular, so normal, projective curves over $L$ with the same function field $F$. By the uniqueness of the normal projective model [Liu, Section 7.3], $C \cong \mathbb{P}^1_L$ over $L$. But $h^1(\mathbb{P}^1_L, \mathcal{O}) = 0$ and $h^1(C, \mathcal{O}_C) = 1$. This is a contradiction. $\square$

Over $L^{ac}$ the curve becomes the cusp $X'^2 + Y^3 = 0$ with $X' = X + w_0^{1/2}$. So $C$ is regular but not smooth over $L$, and the genus drops from $1$ to $0$ over $L^{ac}$. The extension $F/L(t_2)$ is purely inseparable of degree 2, since $t_1^2 = w_0 + t_2^3$, and $F/L(t_1)$ is separable of degree 3.

### Part D. Frobenius polynomial entries

Let $s \ge 0$ and $Q \in K_0[X]$, and put $w = t_1^{2^s} + Q(t_2)$. For $j \ge 1$ define $q_j \in K_0[X]$ by
$$q_j = Q^{[j]} + c_{s-m}^{2^s} \ \text{ if } j = 2^m \text{ with } 0 \le m \le s, \qquad q_j = Q^{[j]} \ \text{ otherwise},$$
and for $q_j \ne 0$ put $V_j = \nu(q_j(t_2)) + j\lambda$. Since $t_2$ is transcendental over $K_0$, $q_j(t_2) \ne 0$ when $q_j \ne 0$.

**Theorem 9.115.8 (Frobenius polynomial entries).** Let $w = t_1^{2^s} + Q(t_2)$ as above, and assume:

- (H1) $q_1 \ne 0$;
- (H2) $V_1 < V_j$ for every $j \ge 2$ with $q_j \ne 0$;
- (H3) $V_1 \le 2^se_{s+1}$.

Then $\nu(t_2 - a) < \lambda + 2^se_{s+1} - V_1$ for every $a \in K_0^{ac}(w)$, and
$$\operatorname{dist}(t_2, K_0(w)) \le \lambda + 2^se_{s+1} - V_1 < \lambda + 2^s\delta - V_1 \le \operatorname{dist}(t_2, K_0(w)^{ac}).$$
So $t_2$ has algebraic type over $K_0(w)$. The entry $w$ fails, it is blocked, and it is the first entry of no HGP.

Status: a result of this project. The proof is complete here. It follows the proofs of Theorem 9.109.14 and Lemma 9.109.12, with the Newton polygon over $\mathbb{M}$ [Kuh-book].

This statement is not in Lean.

*Proof.* Step 0 (the presentation). Since $t_1 = c_0t_2 + R_1$, $w = H(R_1, t_2)$ with $H = (X_1 + c_0X_2)^{2^s} + Q(X_2) \in K_0[X_1, X_2]$. If $w \in U$, then $t_1^{2^s} \in U$, and $t_1$ is algebraic over $U$, which is false. So $w \in K_0[t_1, t_2] \setminus U$, and by Lemma 9.109.4, part 2, $t_2$ is transcendental over $K_0(w)$. At a level $M$, put $T_M(Z) = \sum_{n=0}^Mc_n(Z^{2^{M-n}} + \sigma_n)$, so that $T_M(Z) = c_0Y(Z) + R_{1,M}(Z)$ in the notation of Section 9.109. Then the polynomial $w_M = H(R_{1,M}(Z), Y(Z))$ of Section 9.109 is $w_M = T_M(Z)^{2^s} + Q(Y(Z))$.

Step 1 (the expansion). Let $M \ge s + 1$ and $J > M$. Since $Z \mapsto Z^{2^i}$ is additive, $T_M(Z) - T_M(\alpha_J) = \sum_{n=0}^Mc_nX_J^{2^{M-n}}$, and $T_M(Z)^{2^s} - T_M(\alpha_J)^{2^s} = \sum_{n=0}^Mc_n^{2^s}X_J^{2^{M-n+s}}$. For $n = s - m$ with $0 \le m \le s$ the term is $c_{s-m}^{2^s}\hat Y^{2^m}$. Also $Q(c + \hat Y) - Q(c) = \sum_{j \ge 1}Q^{[j]}(c)\hat Y^j$. So
$$\hat w_M := w_M - w_M(\alpha_J) = T + G(\hat Y), \qquad T = \sum_{n=s+1}^Mc_n^{2^s}X_J^{2^{M-n+s}}, \qquad G(D) = \sum_{j \ge 1}q_j(c)D^j.$$

Step 2 (the values). The term $n$ of $T$ has the value $2^s\mu_n + 2^{M-n+s}\gamma_J/2^M = 2^s\ell_n(\gamma_J)$. By the inequalities (1) before Definition 9.108.10, with $\gamma = \gamma_J < \lambda$, the least value is at $n = s + 1$, and only there. So $v_J(T) = 2^s\ell_{s+1}(\gamma_J)$, and the residue of $T/(c_{s+1}^{2^s}\pi_J^{2^{M-1}})$ is $\bar Z^{2^{M-1}}$. By the Setting, applied to $q_j(Y(Z))$, $\nu(q_j(c)) = \nu(q_j(t_2))$ for each of the finitely many $j$ with $q_j \ne 0$ and all large $J$. So the term $j$ of $G(\hat Y)$ has the value $V_j - j(\lambda - \gamma_J)$. For $j \ge 2$, $V_j - j(\lambda - \gamma_J) - (V_1 - (\lambda - \gamma_J)) = V_j - V_1 - (j - 1)(\lambda - \gamma_J)$, which is positive for large $J$ by (H2), since $\gamma_J \to \lambda$. Also
$$v_J(T) - \big(V_1 - (\lambda - \gamma_J)\big) = 2^s\mu_{s+1} + \frac{\gamma_J}2 - V_1 + \lambda - \gamma_J = 2^se_{s+1} - V_1 + \frac{\lambda - \gamma_J}2 > 0$$
by (H3). So $v_J(\hat w_M) = V_1 - \lambda + \gamma_J = \nu(q_1(t_2)) + \gamma_J$, and the residue of $\hat w_M/(q_1(c)\pi_J^{2^M})$ is $\bar Z^{2^M}$. By Lemma 9.109.8, the residue field of $K_0^{ac}(w_M)$ is $k(\bar Z^{2^M})$.

Step 3 (the upper bound). Let $a \in K_0^{ac}(w)$. Take $M \ge s + 1$ as in Lemma 9.109.6, and then $J$ large for Lemma 9.109.6 and for Step 2. Lemma 9.109.6 gives $a_M \in K_0^{ac}(w_M)$ with $\nu(t_2 - a) = v_J(Y - a_M)$. Put $b = a_M - c \in K_0^{ac}(w_M)$, so $Y - a_M = \hat Y - b$. Put $\beta_J = v_J(T) - \nu(q_1(t_2))$. By Step 2, $\beta_J > \gamma_J$. Suppose that $v_J(\hat Y - b) > \beta_J$. Then $v_J(b) = v_J(\hat Y) = \gamma_J$. Now $G(\hat Y) - G(b) = \sum_jq_j(c)(\hat Y^j - b^j)$. The term $j = 1$ has the value $\nu(q_1(t_2)) + v_J(\hat Y - b)$. For $j \ge 2$, $\hat Y^j - b^j = (\hat Y - b)\sum_{i=0}^{j-1}\hat Y^ib^{j-1-i}$, so the term $j$ has a value at least $\nu(q_j(t_2)) + (j - 1)\gamma_J + v_J(\hat Y - b)$. This is larger than the value of the term $j = 1$, by the computation of Step 2. So
$$v_J\big(G(\hat Y) - G(b)\big) = \nu(q_1(t_2)) + v_J(\hat Y - b) > \nu(q_1(t_2)) + \beta_J = v_J(T).$$
The coefficients $q_j(c)$ lie in $K_0$, so $\psi = \hat w_M + G(b)$ lies in $K_0^{ac}(w_M)$. In characteristic 2, $T + \psi = G(\hat Y) + G(b) = G(\hat Y) - G(b)$. So $v_J(T + \psi) > v_J(T)$. But the residue $\bar Z^{2^{M-1}}$ of $T/(c_{s+1}^{2^s}\pi_J^{2^{M-1}})$ is not in $k(\bar Z^{2^M})$, by Lemma 9.109.9, part 1. So Lemma 9.109.9, part 2, gives $v_J(T + \psi) \le v_J(T)$, a contradiction. Hence
$$\nu(t_2 - a) = v_J(\hat Y - b) \le \beta_J = 2^s\ell_{s+1}(\gamma_J) - V_1 + \lambda < 2^s\ell_{s+1}(\lambda) - V_1 + \lambda = \lambda + 2^se_{s+1} - V_1 .$$
This holds for every $a \in K_0^{ac}(w)$, so $\operatorname{dist}(t_2, K_0(w)) \le \lambda + 2^se_{s+1} - V_1$.

Step 4 (the lower bound). Fix $N \ge s$, and take the elements $\sigma_n$ of (F6) for $M = N$. For $\omega \in \mathbb{M}$ put
$$f_N(\omega) = \Big(T_N + \sum_{n=0}^Nc_n\omega^{2^{N-n}}\Big)^{2^s} + Q\big(t_2 + \omega^{2^N}\big) - w.$$
Since $y_n + \omega^{2^{N-n}} = (y_N + \omega)^{2^{N-n}} + \sigma_n$ and $t_2 + \omega^{2^N} = Y(y_N + \omega)$, $f_N(\omega) = g(y_N + \omega)$ with $g(\Omega) = w_N(\Omega) - w \in K_0(w)[\Omega]$. Since $w = (T_N + R_{N+1})^{2^s} + Q(t_2)$,
$$f_N(\omega) = R_{N+1}^{2^s} + \sum_{n=0}^Nc_n^{2^s}\omega^{2^{N-n+s}} + \sum_{j \ge 1}Q^{[j]}(t_2)\,\omega^{2^Nj}.$$
The constant term is $R_{N+1}^{2^s}$, with the value $2^s\nu_{N+1}$ (Lemma 9.106.2, part 1). The coefficient of $\omega^{2^N}$ comes from $n = s$ and $j = 1$, so it is $c_s^{2^s} + Q^{[1]}(t_2) = q_1(t_2)$, with the value $V_1 - \lambda$. By the Newton polygon over $\mathbb{M}$, as in the proof of Lemma 9.109.12, $f_N$ has a root $\omega_0$ with
$$2^N\nu(\omega_0) \ge 2^s\nu_{N+1} - (V_1 - \lambda) = \lambda + 2^s\nu_{N+1} - V_1 .$$
Since $f_N(0) \ne 0$, $g \ne 0$. So $y_N + \omega_0$ is algebraic over $K_0(w)$, and so is $t_2 + \omega_0^{2^N} = Y(y_N + \omega_0)$. Its distance to $t_2$ is $2^N\nu(\omega_0)$. Let $N \to \infty$. Then $\nu_{N+1} \to \delta$, and $\operatorname{dist}(t_2, K_0(w)^{ac}) \ge \lambda + 2^s\delta - V_1$.

Step 5. By (F1), $e_{s+1} < \delta$. This gives the middle inequality. The test (T) with $B = K_0(w)$ shows that $t_2$ has algebraic type over $K_0(w)$. So $w$ fails through $t_2$, it is blocked, and Lemma 9.115.3, part 1, gives the last claim. $\square$

**Remark 9.115.9 (relation to Section 9.109).** Write $w = H(R_1, t_2)$ as in Step 0, with the pairs, weights and values of Definition 9.109.5.

- Let $s = 0$. Then $H = X_1 + c_0X_2 + Q(X_2)$, so $H_{(1,0)} = 1$, $H_{(0,j)} = q_j$, and no other pair occurs. So $V_{10} = e_1$ and $V_{0j} = V_j$. The pair $(0, 1)$ has weight 2, the pair $(1, 0)$ has weight 1, and $(0, j)$ has weight $2j$. So $(0, 1)$ is the leading pair of $w$ (Definition 9.109.10) if and only if $q_1 \ne 0$, $V_1 < V_j$ for $j \ge 2$, and $V_1 \le e_1$. These are (H1), (H2) and (H3). So every entry $t_1 + Q(t_2)$ to which Theorem 9.109.14 applies satisfies the hypotheses of Theorem 9.115.8, and the parity condition on $S'$ in Theorem 9.109.14 is not needed for its failure. The bound of Theorem 9.109.14 is at least as good, because $V_b \le V_{10} = e_1$.
- Let $s \ge 1$. Then $H(X_1 + Y_1, X_2 + Y_2) = H(X_1, X_2) + Y_1^{2^s} + c_0^{2^s}Y_2^{2^s} + Q(X_2 + Y_2) - Q(X_2)$. So the pairs are $(2^s, 0)$ and some pairs $(0, j)$, and all weights are even. Theorem 9.109.14 needs a pair of odd weight, and Theorem 9.109.15 needs the pair $(1, 0)$, so neither applies. Theorem 9.109.13 applies only when the leading pair has weight at least 3. For $w_0$ in the sample member the leading pair is $(0, 1)$, of weight 2 (Example 9.115.10, part 3), so none of the three theorems applies.
- In the sample member the tie $V_1 = e_1$ for $s = 0$ does not occur. Indeed $U$ is immediate over $K_0$, so $\nu(q_1(t_2)) \in \Gamma_0$ and $V_1 \in \Gamma_0$, while $e_1 = 5\sqrt2 - 11/2 \notin \Gamma_0$.

Status: a remark of this project. Each claim is checked in it.

This statement is not in Lean.

**Example 9.115.10 (the sample member).** Take the sample member of Example 9.109.16: $\lambda = 1$, $\gamma_0 = \mu_0 = \nu_0 = 0$, $\nu(t_2) = 0$, $\mu_1 = 5\sqrt2 - 6$, $\mu_2 = 14\sqrt2 - 18$ and $\mu_3 = 32 - 21\sqrt2$. So $e_1 = 5\sqrt2 - 11/2 = 1.571068$, $e_2 = 14\sqrt2 - 71/4 = 2.048990$, $e_3 = 257/8 - 21\sqrt2 = 2.426515$, and $\delta \in [2.74998, 2.75010]$. The leading coefficient of $t_2$ is $a_0$, and the $a_j$ and $b_n$ are algebraically independent over $\mathbb{F}_2$. So a sum of two terms with the same value has no cancellation in the cases below.

1. $w = t_1$, with $s = 0$ and $Q = 0$. Then $q_1 = c_0$ and $V_1 = \mu_0 + \lambda = 1$. The bound $\lambda + e_1 - V_1 = e_1 - \mu_0$ is $\lambda_2$ of (F4), and the lower bound is $\delta - \mu_0$. The upper bound agrees with Theorem 9.106.17.
2. $w = R_1$, with $s = 0$ and $Q = c_0X$. Then $q_1 = c_0 + c_0 = 0$, so (H1) fails. Theorem 9.108.13 treats this entry.
3. $w = w_0 = t_1^2 + t_2^3$, with $s = 1$ and $Q = X^3$. Then $q_1 = X^2 + c_1^2$, $q_2 = X + c_0^2$ and $q_3 = 1$. So $V_1 = 1$, $V_2 = 2$ and $V_3 = 3$. (H3) reads $1 \le 2e_2$. The bounds are $2e_2 = 28\sqrt2 - 71/2 = 4.097980$ against $2\delta \ge 5.49996$. In the terms of Section 9.109, $H = X_1^2 + c_0^2X_2^2 + X_2^3$, the leading pair is $(0, 1)$ with $V_{01} = 1$, and $S' = \{(2, 0), (0, 3)\}$. Since $V_{03} = 3 < V_{20} = 2e_1 = 3.142136$, the leading pair of $S'$ is $(0, 3)$, of the even weight 6.
4. $w = t_1 + \kappa't_2 + \kappa t_2^3$ with $\kappa, \kappa' \in K_0$, $\nu(\kappa') = -2$ and $\nu(\kappa) = \sqrt2 - 3$. Here $s = 0$, $q_1 = c_0 + \kappa' + \kappa X^2$, $q_2 = \kappa X$ and $q_3 = \kappa$. So $V_1 = -1$, $V_2 = \sqrt2 - 1$ and $V_3 = \sqrt2$. The bounds are $5\sqrt2 - 7/2 = 3.571068$ against $\delta + 2 \ge 4.74998$. In the terms of Section 9.109, $S' = \{(1, 0), (0, 3)\}$, and its leading pair is $(0, 3)$, of weight 6, since $V_{03} = \sqrt2 < e_1 = V_{10}$. So Theorem 9.109.14 does not apply.
5. $w = R_1^2 + \kappa t_2^3 = t_1^2 + c_0^2t_2^2 + \kappa t_2^3$ with $\kappa \in K_0$ and $\nu(\kappa) = 3$. Here $s = 1$, $Q = c_0^2X^2 + \kappa X^3$, $q_1 = \kappa X^2 + c_1^2$, $q_2 = c_0^2 + \kappa X + c_0^2 = \kappa X$ and $q_3 = \kappa$. So $V_1 = 2\mu_1 + 1 = 10\sqrt2 - 11 = 2e_1$, $V_2 = 5$ and $V_3 = 6$. The bounds are $18\sqrt2 - 47/2 = 1.955844$ against $12 + 2\delta - 10\sqrt2 \ge 3.357824$. In the terms of Section 9.109 the leading pair is $(2, 0)$, of weight 2.
6. $w = t_1^2 + u^{-1}t_2^3$. Here $s = 1$, $q_1 = u^{-1}X^2 + c_1^2$, $q_2 = u^{-1}X + c_0^2$ and $q_3 = u^{-1}$. So $V_1 = 0$, $V_2 = 1$ and $V_3 = 2$. The bounds are $28\sqrt2 - 69/2 = 5.097980$ against $1 + 2\delta \ge 6.49996$.
7. $w = t_1^2 + t_2^5$. Here $s = 1$, and the Hasse derivatives of $X^5$ in characteristic 2 are $X^4$, $0$, $0$, $X$ and $1$. So $q_1 = X^4 + c_1^2$, $q_2 = c_0^2$, $q_3 = 0$, $q_4 = X$ and $q_5 = 1$, and $V_1 = 1$, $V_2 = 2$, $V_4 = 4$ and $V_5 = 5$. The bounds are $2e_2 = 4.097980$ against $2\delta \ge 5.49996$.
8. $w = t_1^4 + t_2^3$. Here $s = 2$, $q_1 = X^2 + c_2^4$, $q_2 = X + c_1^4$, $q_3 = 1$ and $q_4 = c_0^4$. So $V_1 = 1$, $V_2 = 2$, $V_3 = 3$ and $V_4 = 4$. The bounds are $4e_3 = 257/2 - 84\sqrt2 = 9.706061$ against $4\delta \ge 10.99992$.
9. $w = t_1^2$, with $s = 1$ and $Q = 0$. Then $q_1 = c_1^2$ and $q_2 = c_0^2$, so $V_1 = 2e_1 = 3.142136 > V_2 = 2$, and (H2) fails. This entry lies in $E$, and Proposition 9.108.5 treats it.

In parts 3 to 8, (H1), (H2) and (H3) hold, so each entry fails by Theorem 9.115.8, with the bounds shown.

Status: a computation of this project. Each value is checked in it.

This statement is not in Lean.

*Proof.* We check part 3. The others are the same computation. The Hasse derivatives of $X^3$ in characteristic 2 are $X^2$, $X$ and $1$. With $s = 1$, $q_1 = Q^{[1]} + c_1^2$ and $q_2 = Q^{[2]} + c_0^2$. The leading terms of $t_2^2$ and $c_1^2$ have the values $0$ and $2\mu_1 = 2.142136$, so $\nu(q_1(t_2)) = 0$. The leading terms of $t_2$ and $c_0^2$ are $a_0$ and $b_0^2$, both of value $0$, and $a_0 + b_0^2 \ne 0$. So $\nu(q_2(t_2)) = 0$. This gives $V_1 = 1$, $V_2 = 2$ and $V_3 = 3$. Then $\lambda + 2e_2 - V_1 = 2e_2 = 28\sqrt2 - 71/2$, and $\lambda + 2\delta - V_1 = 2\delta \ge 5.49996$. In the terms of Section 9.109, $H_{(0,1)} = X_2^2$, $H_{(0,2)} = X_2 + c_0^2$, $H_{(0,3)} = 1$ and $H_{(2,0)} = 1$, which gives the values $1$, $2$, $3$ and $2e_1$. $\square$

**Corollary 9.115.11 (the entry $w_0$).** In the sample member, $t_2$ has algebraic type over $K_0(w_0)$, with $w_0 = t_1^2 + t_2^3$. The same holds in every member with
$$\lambda + 2\min(\gamma_0, \mu_1) < \min\big(2\lambda + \min(\gamma_0, 2\mu_0),\ 3\lambda\big) \quad \text{and} \quad \lambda + 2\min(\gamma_0, \mu_1) \le 2e_2 .$$
In each such member:

1. $w_0$ is a closed entry that is not of class I, and it is blocked. So it is the first entry of no HGP.
2. Every $u \in K_0(w_0) \setminus K_0$ is blocked.
3. $h(K_0(w_0))$ is not algebraically maximal.
4. The blocking of $w_0$ does not follow from a proof of cell 4: Theorem 9.115.5, part (e), does not apply to $w_0$.

Status: a result of this project. The proof is complete here.

This statement is not in Lean.

*Proof.* In a general member, $q_1 = X^2 + c_1^2$, $q_2 = X + c_0^2$ and $q_3 = 1$. The value of $t_2$ is $\gamma_0$, with the leading coefficient $a_0$. When two leading terms have the same value, their sum is not $0$, since the $a_j$ and the $b_n$ are algebraically independent. So $V_1 = \lambda + 2\min(\gamma_0, \mu_1)$, $V_2 = 2\lambda + \min(\gamma_0, 2\mu_0)$ and $V_3 = 3\lambda$. The displayed conditions are (H2) and (H3), and (H1) holds. Theorem 9.115.8 gives the first claim. In the sample member the conditions read $1 < 2$ and $1 \le 2e_2$ (Example 9.115.10, part 3).

(1) By Proposition 9.115.7, $w_0 \in \mathcal{G}$ and $w_0$ is not of class I. It fails through $t_2$, so it is blocked, and Lemma 9.115.3, part 1, applies. (2) This is Theorem 9.115.5, part (d). (3) If $h(K_0(w_0))$ were algebraically maximal, Corollary 9.115.6, part 2, would show that $w_0$ is not blocked. (4) By Lemma 9.115.4, $C_{w_0} = K_0(w_0)$, and by Proposition 9.115.7, part 5, $F \ne C_{w_0}(v')$ for every $v' \in F$. So part (e) says nothing about $w_0$. $\square$

### Part E. Rational entries

Let $\varphi = A/B \in K_0(X)$ with $A, B \in K_0[X]$ coprime and $B \ne 0$, and put $w = t_1 + \varphi(t_2)$. Write the partial fractions over $K_0^{ac}$:
$$\varphi = P_0 + \sum_\theta\sum_{m \ge 1}\beta_{\theta,m}(X - \theta)^{-m},$$
with $P_0 \in K_0[X]$, $\theta$ running over the roots of $B$ in $K_0^{ac}$, and $\beta_{\theta,m} \in K_0^{ac}$. Put $\rho_\theta = \nu(t_2 - \theta)$. By Lemma 9.106.2, part 4, $\rho_\theta < \lambda$. Put $q_1 = c_0 + \varphi' \in K_0(X)$, and, if $q_1 \ne 0$, $V_1 = \nu(q_1(t_2)) + \lambda$. For $j \ge 2$ with $P_0^{[j]} \ne 0$ put $V_j(P_0) = \nu(P_0^{[j]}(t_2)) + j\lambda$.

**Theorem 9.115.12 (rational entries).** Let $w = t_1 + \varphi(t_2)$ as above, and assume:

- (H1') $q_1 \ne 0$ and $V_1 < e_1$;
- (H2') $V_j(P_0) > V_1$ for every $j \ge 2$ with $P_0^{[j]} \ne 0$;
- (P) $\nu(\beta_{\theta,m}) - m\rho_\theta + 2(\lambda - \rho_\theta) > V_1$ for every pole term with $\beta_{\theta,m} \ne 0$.

Then $\nu(t_2 - a) < \lambda + e_1 - V_1$ for every $a \in K_0^{ac}(w)$, and
$$\operatorname{dist}(t_2, K_0(w)) \le \lambda + e_1 - V_1 < \lambda + \delta - V_1 \le \operatorname{dist}(t_2, K_0(w)^{ac}).$$
So $t_2$ has algebraic type over $K_0(w)$, and $w$ fails and is blocked. Also $F = U(w)$, so $w$ is a closed entry of class I.

Status: a result of this project. The proof is complete here. It extends Lemma 9.109.6 and the proof of Theorem 9.115.8 to rational functions.

This statement is not in Lean.

*Proof.* Step 0. Since $t_1 = w + \varphi(t_2)$, $F = K_0(w, t_2) = U(w)$. If $t_2$ were algebraic over $K_0(w)$, then $w$ would be algebraic over $U$, so $w \in U^{ac} \cap F = U$ (Proposition 9.108.6, part 1), and $t_1 \in U$, which is false. So $t_2$ is transcendental over $K_0(w)$, $F$ is purely transcendental over $K_0(w)$, and $w$ is a closed entry of class I. At a level $M$ put $w_M = T_M(Z) + \varphi(Y(Z)) \in K_0(Z)$, with $T_M(Z)$ as in Step 0 of the proof of Theorem 9.115.8. By (F6), $w_M(y_M) = T_M + \varphi(t_2)$.

The extension of Lemma 9.109.6. Let $a = f_1(w)/f_2(w) \in K_0^{ac}(w)$ with $f_1, f_2 \in K_0^{ac}[X]$ and $f_2(w) \ne 0$. Put $P_1(X) = f_2(X + \varphi(t_2))$ and $P_2(X) = t_2P_1(X) - f_1(X + \varphi(t_2))$ in $U^{ac}[X]$. Then $P_1(t_1) = f_2(w) \ne 0$ and $P_2(t_1) = f_2(w)(t_2 - a) \ne 0$. By (F2), $\nu(P_i(t_1)) = \nu(P_i(T_M))$ for all large $M$. Then $P_1(T_M) = f_2(w_M)(y_M) \ne 0$ and $P_2(T_M)/P_1(T_M) = (Y - a_M)(y_M)$ with $a_M = f_1(w_M)/f_2(w_M)$. By (F5), $\nu(t_2 - a) = v_J(Y - a_M)$ for all large $J$. This is the proof of Lemma 9.108.9. Lemmas 9.109.8 and 9.109.9 hold for $f \in K_0^{ac}(Z)$ with $f(\alpha_J)$ defined, with the same proofs.

Step 1. Let $J > M \ge 1$. By the Setting applied to $Y(Z) - \theta$, $\nu(c - \theta) = \rho_\theta$ for each $\theta$ and all large $J$. So $\varphi(c)$ is defined. As in Step 1 of the proof of Theorem 9.115.8, with $s = 0$,
$$\hat w_M = T + G(\hat Y), \qquad T = \sum_{n=1}^Mc_nX_J^{2^{M-n}}, \qquad G(D) = c_0D + \varphi(c + D) - \varphi(c).$$

Step 2 (the divided difference). For $D_1 \ne D_2$ in $K_0^{ac}(Z)$ with $v_J(D_i) \ge \gamma_J$ put $\Delta(D_1, D_2) = (\varphi(c + D_2) - \varphi(c + D_1))/(D_2 - D_1)$. We claim that
$$v_J\big(c_0 + \Delta(D_1, D_2)\big) = \nu(q_1(t_2)) \quad \text{and} \quad v_J\big(c_0 + \Delta(D_1, D_2) - q_1(c)\big) > \nu(q_1(t_2))$$
for all large $J$. By the Setting, applied to the numerator and the denominator of $q_1(Y(Z))$, $\nu(q_1(c)) = \nu(q_1(t_2))$. So it is enough to bound $\Delta - \varphi'(c)$ term by term. For the polynomial part, $(P_0(c + D_2) - P_0(c + D_1))/(D_2 - D_1) - P_0'(c) = \sum_{j \ge 2}P_0^{[j]}(c)\sum_{i=0}^{j-1}D_2^iD_1^{j-1-i}$. The term $j$ has a value at least $\nu(P_0^{[j]}(t_2)) + (j - 1)\gamma_J = V_j(P_0) - j\lambda + (j - 1)\gamma_J$. This exceeds $V_1 - \lambda$ for large $J$, by (H2'). For a pole term $\beta(X - \theta)^{-m}$ put $a_\theta = c - \theta$ and $x_i = D_i/a_\theta$, so $v_J(x_i) \ge \gamma_J - \rho_\theta > 0$ for large $J$. Then
$$\frac{(a_\theta + D_2)^{-m} - (a_\theta + D_1)^{-m}}{D_2 - D_1} = -a_\theta^{-m-1}\frac{\sum_{i=0}^{m-1}(1 + x_1)^i(1 + x_2)^{m-1-i}}{(1 + x_1)^m(1 + x_2)^m}.$$
The fraction on the right is $m$ plus an element of value at least $\gamma_J - \rho_\theta$. The derivative of the term at $c$ is $-m\beta a_\theta^{-m-1}$. So the difference has a value at least $\nu(\beta) - (m + 1)\rho_\theta + \gamma_J - \rho_\theta = \nu(\beta) - (m + 2)\rho_\theta + \gamma_J$. As $J \to \infty$ this tends to $\nu(\beta) - m\rho_\theta + 2(\lambda - \rho_\theta) - \lambda$, which exceeds $V_1 - \lambda$ by (P). There are finitely many terms. This proves the claim.

Step 3 (the values). With $D_1 = 0$ and $D_2 = \hat Y$, $G(\hat Y) = \hat Y(c_0 + \Delta(0, \hat Y))$. By Step 2, $v_J(G(\hat Y)) = V_1 - \lambda + \gamma_J$, and the residue of $G(\hat Y)/(q_1(c)\pi_J^{2^M})$ is $\bar Z^{2^M}$. As in Step 2 of the proof of Theorem 9.115.8, $v_J(T) = \ell_1(\gamma_J)$, the residue of $T/(c_1\pi_J^{2^{M-1}})$ is $\bar Z^{2^{M-1}}$, and $v_J(T) - (V_1 - \lambda + \gamma_J) = e_1 - V_1 + (\lambda - \gamma_J)/2 > 0$. So $v_J(\hat w_M) = V_1 - \lambda + \gamma_J$, and the residue field of $K_0^{ac}(w_M)$ is $k(\bar Z^{2^M})$.

Step 4 (the upper bound). This is Step 3 of the proof of Theorem 9.115.8, with $s = 0$. Let $b = a_M - c$, and suppose that $v_J(\hat Y - b) > \beta_J = v_J(T) - \nu(q_1(t_2))$. Then $v_J(b) = \gamma_J > \rho_\theta$, so $v_J(c + b - \theta) = \rho_\theta$ for each $\theta$, and $G(b)$ is defined and lies in $K_0^{ac}(w_M)$. By Step 2 with $D_1 = b$ and $D_2 = \hat Y$, $G(\hat Y) - G(b) = (\hat Y - b)(c_0 + \Delta(b, \hat Y))$ has the value $\nu(q_1(t_2)) + v_J(\hat Y - b) > v_J(T)$. With $\psi = \hat w_M + G(b)$, Lemma 9.109.9 gives a contradiction as before. So $\nu(t_2 - a) \le \ell_1(\gamma_J) - V_1 + \lambda < \lambda + e_1 - V_1$.

Step 5 (the lower bound). Fix $N \ge 1$ and put $\Omega = \omega^{2^N}$ for $\omega \in \mathbb{M}$. Put
$$f_N(\omega) = R_{N+1} + \sum_{n=0}^Nc_n\omega^{2^{N-n}} + \varphi(t_2 + \Omega) - \varphi(t_2), \qquad F_N(\omega) = B(t_2 + \Omega)f_N(\omega).$$
As in Step 4 of the proof of Theorem 9.115.8, $f_N(\omega) = w_N(y_N + \omega) - w$ wherever it is defined. Also $F_N(\omega) = B(t_2 + \Omega)\big(R_{N+1} + \sum_nc_n\omega^{2^{N-n}} + \varphi(t_2)\big) + A(t_2 + \Omega)$ is a polynomial in $\omega$ over $\mathbb{M}$. Its constant term is $B(t_2)R_{N+1}$, of the value $\nu(B(t_2)) + \nu_{N+1}$. Its coefficient of $\omega^{2^N}$ is
$$B(t_2)c_0 + B'(t_2)\big(R_{N+1} + \varphi(t_2)\big) + A'(t_2) = B(t_2)\Big(q_1(t_2) + \frac{B'}B(t_2)R_{N+1}\Big),$$
since $A' + \varphi B' = A' - \varphi B' = B\varphi'$ in characteristic 2. Now $B'/B$ is a sum of terms $1/(X - \theta)$, so $\nu((B'/B)(t_2)) \ge -\max_\theta\rho_\theta > -\lambda$. Since $\nu_{N+1} > e_1 > V_1$ (F1), the second summand has a value greater than $\nu_{N+1} - \lambda > V_1 - \lambda$. So the coefficient has the value $\nu(B(t_2)) + V_1 - \lambda$. The Newton polygon gives a root $\omega_0$ of $F_N$ with $2^N\nu(\omega_0) \ge \lambda + \nu_{N+1} - V_1 > \lambda$. Then $\nu(t_2 + \omega_0^{2^N} - \theta) = \rho_\theta$ for each $\theta$, so $B(t_2 + \omega_0^{2^N}) \ne 0$, and $\omega_0$ is a root of $f_N$. The rational function $w_N(\Omega') - w$ over $K_0(w)$ is not $0$, since $f_N(0) = R_{N+1} \ne 0$. It vanishes at $y_N + \omega_0$, so $y_N + \omega_0$ is algebraic over $K_0(w)$, and so is $t_2 + \omega_0^{2^N}$. Let $N \to \infty$. Then $\operatorname{dist}(t_2, K_0(w)^{ac}) \ge \lambda + \delta - V_1$.

Step 6. By (F1), $e_1 < \delta$. The test (T) and Lemma 9.115.3, part 1, give the rest. $\square$

Since $F = U(w)$, these entries are of class I. So Theorem 9.115.12 is a test of cell 3, not of (HGP) in cell 4 (Corollary 9.115.6, part 3).

**Proposition 9.115.13 (one pole term).** Let $\theta, \beta \in K_0$ with $\beta \ne 0$, let $m \ge 1$, and put $\varphi = \beta(X - \theta)^{-m}$, $\rho = \rho_\theta$ and $x = \nu(\beta) - m\rho$.

1. Let $m$ be odd. Then $w = t_1 + \varphi(t_2)$ satisfies the hypotheses of Theorem 9.115.12, unless $x - \rho = \mu_0$ and $\nu(q_1(t_2)) > \mu_0$.
2. Let $m$ be even. Then $w$ satisfies the hypotheses of Theorem 9.115.12 if and only if $x > \mu_0 - \lambda + 2\rho$.
3. In the sample member take $\theta = S_J$, so $\rho = \gamma_J$. The condition of part 2 reads $x > -1$ for $J = 0$, $x > 23 - 16\sqrt2 = 0.372583$ for $J = 1$, and $x > 159 - 112\sqrt2 = 0.608081$ for $J = 2$.

Status: a result of this project. The proof is complete here.

This statement is not in Lean.

*Proof.* Here $P_0 = 0$, so (H2') is empty, and there is one pole term. Recall $e_0 = \mu_0 + \lambda < e_1$ (F1).

(1) In characteristic 2, $\varphi' = -m\beta(X - \theta)^{-m-1} = \beta(X - \theta)^{-m-1}$, which has the value $x - \rho$ at $t_2$. So $q_1 = c_0 + \varphi' \ne 0$. If $x - \rho < \mu_0$, then $V_1 = x - \rho + \lambda < e_0 < e_1$, and (P) reads $x + 2(\lambda - \rho) > x - \rho + \lambda$, that is $\lambda > \rho$. If $x - \rho > \mu_0$, then $V_1 = e_0 < e_1$, and (P) holds since $x + 2(\lambda - \rho) = (x - \rho) + (\lambda - \rho) + \lambda > \mu_0 + \lambda$. If $x - \rho = \mu_0$ and $\nu(q_1(t_2)) = \mu_0$, then $V_1 = e_0$, and (P) holds since $x + 2(\lambda - \rho) = e_0 + (\lambda - \rho)$.

(2) Since $m$ is even, $\varphi' = 0$, $q_1 = c_0$ and $V_1 = e_0 < e_1$. (P) reads $x + 2(\lambda - \rho) > \mu_0 + \lambda$, that is $x > \mu_0 - \lambda + 2\rho$.

(3) In the sample member $\mu_0 = 0$ and $\lambda = 1$, so the condition is $x > 2\gamma_J - 1$. Also $\nu(t_2 - S_J) = \gamma_J$, $\gamma_0 = 0$, $\gamma_1 = 12 - 8\sqrt2$ and $\gamma_2 = 80 - 56\sqrt2$ (Example 9.111.28). $\square$

### Part F. The root $z_1$

Recall the root $z_1$ of $G_1$ (Proposition 9.108.6) and $\theta_2 = (c_0/c_1^2)R_2$ (Theorem 9.111.25).

**Proposition 9.115.14 (the root $z_1$).** Assume $\nu(\theta_2) \ge 0$. Then $z_1 \in F^h$ (Proposition 9.111.26), and:

1. $t_1^2 = c_0^2z_1^2 + c_1^2z_1 + c_1^2s_0$. So $z_1$ is transcendental over $K_0$, and $K_0(t_1, z_1)$ has degree at most 2 over $K_0(z_1)$.
2. The element $\zeta = t_2 - z_1$ satisfies $c_0^2\zeta^2 + c_1^2\zeta = R_2^2$.
3. If $\operatorname{dist}(t_2, K_0(t_1, z_1)) < \Sigma^*$, then $t_2$ and $\zeta$ are transcendental over $K_0(z_1)$ and of algebraic type over $K_0(z_1)$. So $z_1$ is blocked, and it is the first entry of no HGP.

Status: a result of this project. The proof is complete here. Whether the inequality of part 3 holds is open. The section claims nothing on case 8 of Theorem 9.7.2.

This statement is not in Lean.

*Proof.* (1) By the proof of Proposition 9.108.6, part 2, $G_1(z_1) = 0$ gives $c_0^2z_1^2 = c_1^2z_1 + t_1^2 + c_1^2s_0$. In characteristic 2 this is the identity. So $t_1$ is a root of $X^2 - (c_0^2z_1^2 + c_1^2z_1 + c_1^2s_0)$ over $K_0(z_1)$. If $z_1$ were algebraic over $K_0$, then $t_1$ would be algebraic over $K_0$, which is false.

(2) In characteristic 2, $c_0^2\zeta^2 + c_1^2\zeta = c_0^2t_2^2 + c_1^2t_2 + c_0^2z_1^2 + c_1^2z_1$. By part 1 this is $c_0^2t_2^2 + c_1^2t_2 + t_1^2 + c_1^2s_0$. Since $t_1 = c_0t_2 + R_1$, $t_1^2 = c_0^2t_2^2 + R_1^2$. So the sum is $R_1^2 + c_1^2(t_2 + s_0) = R_1^2 + c_1^2y_1^2 = (R_1 + c_1y_1)^2 = R_2^2$.

(3) Put $L = K_0(t_1, z_1) = E(z_1)$ and $L' = K_0(z_1)$. Then $K_0 \subseteq L' \subseteq L \subseteq F^h \subseteq \hat F$, and $L$ is algebraic over $L'$ by part 1 and over $E$ by Proposition 9.108.6, part 2. So $L^{ac} = E^{ac}$, and $\operatorname{dist}(t_2, L^{ac}) = \Sigma^* < \infty$ (F3). The field $L$ has transcendence degree 1 over $K_0$, so $t_2$ is transcendental over $L$. The hypothesis is $\operatorname{dist}(t_2, L) < \operatorname{dist}(t_2, L^{ac})$, so the test (T) shows that $t_2$ has algebraic type over $L$. By lemma M, $t_2$ has algebraic type over $L'$. Since $z_1 \in L'$, the map $b \mapsto b + z_1$ is a bijection of $L'$ and of $L'^{ac}$, and $\nu(\zeta - b) = \nu(t_2 - (b + z_1))$. So $\zeta$ has the same approximation type over $L'$ as $t_2$, and it has algebraic type over $L'$. The element $t_2 \in F^h$ is a witness, so $z_1$ is blocked. Lemma 9.115.3, part 1, gives the last claim. $\square$

The hypothesis $\nu(\theta_2) \ge 0$ cannot be dropped by lemma M. When $\nu(\theta_2) < 0$, $z_1 \notin \hat F$ (Theorem 9.111.25, part 3), so neither the trichotomy nor lemma M applies to fields that contain $z_1$.

### Part G. Condition (C4) at blocked entries

**Proposition 9.115.15 ((C4) at a blocked entry).** Let $w \in F \setminus K_0$ be blocked. Then:

1. $h(K_0(w))$ is not algebraically maximal.
2. Every $s \in F$ with $F = K_0(w, s)$ has algebraic type over $K_0(w)$.

So the conclusion of (C4) of Proposition 9.111.29 holds at $w$. No hypothesis of class I is needed.

Status: a result of this project. The proof is complete here.

This statement is not in Lean.

*Proof.* By the Setting, $w$ is transcendental over $K_0$. (1) This is Corollary 9.115.6, part 2. (2) Let $s \in F$ with $F = K_0(w, s)$. Then $s \in F^h$ and $F \subseteq h(K_0(w)(s))$. By Lemma 9.115.3, part 1, $s$ has algebraic type over $K_0(w)$. $\square$

For example, (C4) holds at every entry of $F$ that fails by Theorem 9.115.8 or Theorem 9.115.12, and at $w_0 = t_1^2 + t_2^3$ in the sample member (Corollary 9.115.11).

**Remark 9.115.16 ((C4) in full stays open).** Proposition 9.115.15 does not prove (C4) of Proposition 9.111.29. Condition (C4) is a statement about every $w \in F \setminus K_0$ and every $s \in F$ with $F = K_0(w, s)$. Proposition 9.115.15 proves it only at the entries $w$ that are known to be blocked. Condition (C4) in full needs every $w \in F \setminus K_0$ that generates $F$ with one more element of $F$ to be blocked: if (C4) holds at $w$ with some $s$, then $s$ is a witness for $w$. So Remark 9.111.30 does not change: (C4) stays open.

Status: a remark of this project.

This statement is not in Lean.

### Notes and references

Lemma M is the step that makes the reduction work. Lemma 9.109.2 passed failure down only through the distance test. Lemma 9.6.1 shows that the algebraic type itself passes down along algebraic extensions, because an algebraic approximation over $L$ is also algebraic over $L'$. With the generalized Lüroth theorem this reduces each question on first entries in $F$ to the closed entries. The class I entries decide the cell, and the closed entries that are not of class I are the only new candidates for (HGP) in cell 4. The entry $w_0 = t_1^2 + t_2^3$ is the first such entry, and its curve shows a drop of genus that is typical of characteristic 2.

- [Liu] Q. Liu, Algebraic Geometry and Arithmetic Curves (2002). Used: Section 7.3, the arithmetic genus of a plane curve and the uniqueness of the normal projective model of a function field of one variable, in Proposition 9.115.7.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the Newton polygon over an algebraically closed valued field, in Theorems 9.115.8 and 9.115.12.

Cross-references: Section 9.1 (good pairs, cells 3 and 4), Section 9.4 (the trichotomy, Theorem 9.4.10), Section 9.6 (Lemma 9.6.1), Section 9.10 (Definition 9.10.15), Section 9.20 (Proposition 9.20.6), Section 9.24 (Lemma 9.24.15, Definition 9.24.17), Section 9.60 (Corollary 9.60.7), Section 9.74 (Theorem 9.74.2), Section 9.106 (Lemma 9.106.2, Corollaries 9.106.13 and 9.106.19, Theorem 9.106.22), Section 9.108 (Definition 9.108.1, Propositions 9.108.2, 9.108.5 and 9.108.6, Corollary 9.108.3, Lemma 9.108.9, Theorem 9.108.13), Section 9.109 (Definitions 9.109.1, 9.109.5 and 9.109.10, Lemmas 9.109.2, 9.109.4, 9.109.6, 9.109.8, 9.109.9 and 9.109.12, Theorems 9.109.13, 9.109.14 and 9.109.15, Example 9.109.16), Section 9.111 (Lemma 9.111.4, Theorems 9.111.7 and 9.111.25, Proposition 9.111.26, Example 9.111.28, Proposition 9.111.29, Remark 9.111.30).

### What stays open

1. Whether any member of the family lies in (O2), and M($F$) for any member.
2. Whether every closed entry $g \in \mathcal{G}$ is blocked.
3. Whether every closed entry $g$ has a partner $v \in F^h$ with $h(K_0(g, v)) = F^h$.
4. Rational entries with deep even poles, and odd poles with a tie $x - \rho = \mu_0$ and cancellation in $q_1(t_2)$ (Proposition 9.115.13).
5. The inequality $\operatorname{dist}(t_2, K_0(t_1, z_1)) < \Sigma^*$ when $\nu(\theta_2) \ge 0$, and case 8 of Theorem 9.7.2 with $z_1$.
6. The genus of $F$ over $K_0(w)$, and whether $F$ is rational over $K_0(w)$, for $w = t_1^2 + t_2^5$ and $w = t_1^4 + t_2^3$. Section 9.122 settles this (Propositions 9.122.14 and 9.122.15).
7. Mixed entries whose rest $S'$ has a leading pair of even weight, and entries with ties between values. Section 9.122 treats the polynomial entries of this kind, except the open cases listed there.
8. Conditions (C1), (C2), (C3) and (C5) of Proposition 9.111.29 in general, and (C4) in full.
9. No statement of this section is in Lean.
