---
title: "An elliptic degree-two step lies in cell three"
nodes: []
sources: [Kap42, Kuh-book, EP, Har, Sil09]
status: drafted
drafted_by: writer
reviewed_by: []
---
## An elliptic degree-two step lies in cell three

Question 9.8.26 asks whether some field with $\tau = 2$ lies in cell 4. The known fields with $\tau = 2$, such as $F_*$, lie in cell 3. So a candidate must look different from them. This section studies one natural candidate. We build it from $F_*$ by one Artin-Schreier step of degree two inside the henselization:
$$F_{ell} = K_0(X, Y), \qquad X = ct_1, \qquad g = \varepsilon t_2, \qquad Y^2 + Y = X^3 + g,$$
with $c, \varepsilon \in K_0^\times$ and $\nu(Y) > 0$. The field $F_{ell}$ has $\tau = 2$ and property M, and it lies outside (O). Its first entry $g$ of a henselian good pair has a striking property: $F_{ell}$ has genus one over $K_0(g)$, so no element that is algebraic over $K_0(g)$ is a coordinate of $F_{ell}$. The good elements of $F_*^h$ that we can see at once are therefore not coordinates. This makes $F_{ell}$ a serious test of Question 9.8.26.

The answer is negative for this candidate. $F_{ell}$ lies in cell 3 for every admissible choice of $c$ and $\varepsilon$. The good coordinate is not always $Y$. It is a Frobenius twist $u_m = Y + \sum_{i < m}X^{3 \cdot 2^i}$. Its Artin-Schreier image is $g + X^{3 \cdot 2^m}$, and the large power of $X$ is a small perturbation of $g$ that keeps a first entry good.

The same holds for every step of this kind. The main theorem of the section is Theorem 9.117.26. Let $(\vartheta^\circ, z)$ be a datum of Test 2 type in regime (b1), with the field $F' = K_0(t_1, t_2)$. Let $X = ct_1$ and $g = \varepsilon t_2$ with $c, \varepsilon \in K_0^\times$ and $\nu(g) > 0$, let $a \in K_0(X)$ be arbitrary, and let $Y \in F'^h$ satisfy $Y^2 + Y = a + g$. Then $F = K_0(X, Y)$ lies in cell 3, M($F$) holds, $F$ is not in (O), and $\tau(F) = \tau(F')$. So no degree-two step of this shape inside $F'^h$ gives a field of cell 4. The field $F_{ell}$ is the case $F' = F_*$ and $a = X^3$.

We prove these things.

- A first-entry form of cell 4 (Definition 9.117.1, Lemma 9.117.2, Proposition 9.117.3). A field of Setting S lies in cell 4 if and only if no coordinate of it is a good first entry. Goodness is a property of the henselization, and it passes up along algebraic extensions of a first entry (Lemma 9.117.4 and Corollary 9.117.5).
- The construction (Theorem 9.117.6 and Corollary 9.117.8). Over every datum $K'$ with $\tau = 2$ of the right shape, the step $Y^2 + Y = X^3 + g$ gives a field $F$ with $\tau(F) = 2$, M($F$), $F \notin$ (O), and genus one over $K_0(g)$. Each element of $K_0(X) \setminus K_0$ fails as a first entry. For $K' = F_*$ this is the field $F_{ell}$.
- Two tools for $F_*$. The root radius decides whether a first entry of the form $R(\vartheta') + \beta z$ can reach $\vartheta'$ in the henselization (Lemma 9.117.11). A perturbation with a fixed first entry shows that such an element is good when the radius is below $-1$ (Proposition 9.117.12). The second tool extends the case $F_*$ of Theorem 9.20.15.
- The exact threshold for $Y$ (Theorem 9.117.15). Put $\mu = c^3/\varepsilon$. Then $Y$ is a good first entry if $\nu(\mu) > 4\sqrt2 + 1$, and $Y$ fails if $\nu(\mu) \le 4\sqrt2 + 1$, apart from one edge case at $\nu(\mu) = 4\sqrt2$. The bound is sharp.
- The twist (Theorem 9.117.17, Example 9.117.18, Corollary 9.117.19). For $2^m$ large the twist $u_m$ is a good first entry, $(u_m, X)$ is a good pair that generates $F_{ell}$, and $F_{ell}$ lies in cell 3. The condition on $m$ is exact for the route through Proposition 9.117.12.
- Steps with a small defect term (Theorem 9.117.20). The same holds for $Y^2 + Y = f(X) + g$ when each monomial of $f(X)$ has a positive value.
- The classification of the steps (Lemma 9.117.21, Propositions 9.117.22 and 9.117.23). A step with $Y \in F'^h$ exists exactly when $a$ lies in $\varphi(h(E))$ (Case A) or in $t_1 + \varphi(h(E))$ (Case B). In Case B the field $F$ is again the field of a datum of Test 2 type in regime (b1).
- Twist stability (Theorem 9.117.24). For every datum in regime (b1), and every $b \in K_0(\vartheta^\circ)$ with $\nu(b) > 0$, the element $g + b^{2^m}$ is a good first entry for $m$ large. This holds also when the approximants of $z$ are not constant.
- Every step lies in cell 3 (Theorem 9.117.26 and Corollary 9.117.27), with an explicit good pair.
- Blocked twists (Proposition 9.117.28 and Example 9.117.29). There are steps over $F_*$ in which every naive twist is blocked, and most of them fail as first entries, but the field still lies in cell 3.
- Data of Hahn type (Theorem 9.117.30). The classification and Theorems 9.117.24 and 9.117.26 hold for the data of Hahn type of Section 9.33, Part G, for the cell and for M.

So neither $F_{ell}$ nor any other degree-two step of this shape answers Question 9.8.26. The question stays open.

No proof here uses (LOC), (LOC*), Proposition 9.55.7, part 2, the degree reduction of Remark 9.86.16, or any statement that Section 9.104 refutes. No proof uses property M as an input.

### Setting

We keep the setting of Section 9.20. So $p = 2$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $G = \mathbb{Q}\Gamma_0$, $H = k((u^{\Gamma_0}))$ and $\mathbb{M} = k((u^G))$. The field $H$ is henselian and maximally complete, and $\mathbb{M}$ is complete and algebraically closed [Kap42]. We put $u_1 = u$, $u_2 = u^{\sqrt2}$, $K_0 = k(u_1, u_2)$, $x = (u_1, u_2)$ and $m = 2$. For a subfield $L$ of $\mathbb{M}$, $L^{ac}$ is its algebraic closure in $\mathbb{M}$, and $h(L)$ is its henselization in $\mathbb{M}$. For $t \in \mathbb{M}$ we write $\operatorname{dist}(t, L) = \sup\nu(t - L)$. We write $\varphi(T) = T^2 + T$. This map is additive, and $\varphi'(T) = 1$.

We keep the numbers of Section 9.20: $\lambda = \sqrt2 - 1$, $s_n = 1 - \lambda^n$, $c'_N \in K_0$, $\gamma_N = s_{N+1} - 2 = -1 - \lambda^{N+1}$ and $d_N = \varphi(c'_N) \in K_0$. The numbers $\gamma_N$ increase to $-1$.

The field $F_*$. Let $k = k_*$, the algebraic closure of $\mathbb{F}_2(\sigma_n, r_n : n \ge 1)$. We keep the data of $F_*$ of Section 9.8: $\vartheta' \in H$, $z = \sum_nr_nu_1\tau_n \in H$, $z_N = \sum_{n \le N}r_nu_1\tau_n \in K_0$, $t_1 = \varphi(\vartheta')$, $t_2 = \vartheta' + z$, $E = K_0(t_1)$, $U = K_0(t_2)$ and $F_* = K_0(t_1, t_2)$. By Example 9.20.21, $(\vartheta', z)$ is a datum of Test 2 type. We use these facts.

- (S1) $\nu(\vartheta' - c'_N) = \gamma_N$ for each $N$, and $\nu(\vartheta') = -\sqrt2$ (Lemma 9.8.14, part 4, and Lemma 9.20.2, part 2).
- (S2) Let $k_+ \supseteq k$ be algebraically closed, $\mathbb{M}_+ = k_+((u^G))$ and $K_+ = k_+(u_1, u_2)$. Let $\vartheta_1 \in \mathbb{M}_+$ with $\nu(\vartheta_1 - c'_N) = \gamma_N$ for each $N$. Then there is a valued isomorphism $K_+(\vartheta') \to K_+(\vartheta_1)$ over $K_+$ that sends $\vartheta'$ to $\vartheta_1$. Indeed, $(c'_N)$ is a pCs in $K_+$ of transcendental type (Lemma 9.20.2, part 1), and by Lemma 3.58.3, part 3, $\nu(f(\vartheta'))$ and $\nu(f(\vartheta_1))$ are both the eventual value of $\nu(f(c'_N))$, for each nonzero $f \in K_+[T]$. This is Step 2 of the proof of Theorem 9.20.15.
- (S3) $\nu(t_1) = -2\sqrt2$, $\operatorname{dist}(t_1, K_0) = -2$, and $t_1$ has transcendental type over $K_0$ (Lemma 9.20.2, part 3, with Lemma 3.58.4, part 1). So $\nu(t_1 - a) < -2$ for each $a \in K_0^{ac}$ (Lemma 9.6.1, part 1). Also $\nu(z) = 3 - \sqrt2 > 0$, $\nu(t_2) = -\sqrt2$, and the coefficients of $\vartheta'$ and of $z$ lie in $k$.
- (S4) Put $e_N = 2 - \lambda^{N+1}$. Then $\nu(z - z_N) = e_N$, and the values $e_N$ increase to $2$. The first one is $e_1 = 2\sqrt2 - 1 \approx 1.83$ (Example 9.20.21).
- (S5) $(z_N)$ is a pCs in $B = K_0(\vartheta')$ of transcendental type with the limit $z$. The element $z$ has transcendental type over $B$, and $\operatorname{dist}(z, B) = \operatorname{dist}(z, B^{ac}) = 2$ (Lemma 9.8.14, parts 1 and 3, and Example 9.20.21).
- (S6) $\vartheta' \in F_*^h$ and $F_*^h = h(B(z))$ (Lemma 9.20.2, part 5). $F_*$ is a field of data of T5-R in Setting S in the main case, and $\tau(F_*) = 2$ (Theorem 9.8.15, parts 1 and 2).

Good pairs and cells. A pair $(u, v)$ of elements of $F$ is good if $v$ is transcendental over $K_0(u)$ and $v$ is dense or of transcendental type over $K_0(u)$ (Section 9.1). It generates $F$ if $F = K_0(u, v)$. Cell 4 means Setting S in the main case with no good pair that generates $F$. By the trichotomy of Section 9.4, for $K_0 \subseteq L \subseteq \hat F$ and $t \in \hat F$ transcendental over $L$, exactly one holds: $t$ is dense over $L$; $t$ has transcendental type over $L$ and is not dense; $t$ has algebraic type over $L$ and is not dense.

Henselizations. Two facts on henselizations recur, and we keep them apart. Krasner's lemma (Theorem 4.2.9) puts a separable element into a henselian field when an element of the field is closer to it than its conjugates. The universal property of the henselization (fact (a) of Section 3.45) says: for each henselian valued field extension $(\Omega', \nu)$ of a valued field $L$, there is exactly one embedding $h(L) \to \Omega'$ over $L$ that respects the valuations.

### Part A. Good first entries

**Definition 9.117.1 (good first entries and coordinates).** Let $F$ be a field of data of T5-R.

1. An element $w \in F^h$ that is transcendental over $K_0$ is a *good first entry* of $F$ if no element of $F^h$ that is transcendental over $K_0(w)$ has algebraic type over $K_0(w)$.
2. An element $u \in F$ is a *coordinate* of $F$ if $F = K_0(u, v)$ for some $v \in F$.

Status: a definition of this project.

This statement is not in Lean.

Goodness depends only on $F^h$. So two fields with the same henselization have the same good first entries. This applies to $F_*$ and to the fields $F_{ell}$ and $F_f$ below, which all have the henselization $F_*^h$.

**Lemma 9.117.2 (the first entry test).** Let $F$ be a field of data of T5-R, let $w \in F^h$ be transcendental over $K_0$, and put $B = K_0(w)$. Let $\eta \in F^h$ with $F \subseteq h(B(\eta))$, and let $\eta$ be dense or of transcendental type over $B$. Then $w$ is a good first entry of $F$.

Status: a result of this project. It is Proposition 9.108.2 with any element $t \in F^h$ in place of $t \in \{t_1, t_2\}$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Put $N = F^h$. This is a henselian field of rank one, and $N \subseteq \hat F$, because $\hat F$ is complete, so henselian. The field $h(B(\eta))$ is henselian and contains $F$, so it contains $N$, and $h(B(\eta)) = N$. The element $\eta$ is transcendental over $B$. Otherwise $h(B(\eta))$ is algebraic over $B$, so it has transcendence degree $1$ over $K_0$, and it cannot contain $F$, which has transcendence degree $2$ over $K_0$.

Let $t \in N$ be transcendental over $B$. We show that $t$ does not have algebraic type over $B$. Put $N_0 = h_N(B)$. It is algebraic over $B$, so $t \notin N_0$. Also $t \in N = h_N(B(\eta))$. If $\eta$ has transcendental type over $B$ and is not dense, then Theorem 9.4.10, part A3, gives that $t$ has transcendental type over $B$ and is not dense. If $\eta$ is dense over $B$, then Theorem 9.4.10, part B, gives that $t$ is dense over $B$. In both cases the trichotomy, which applies because $K_0 \subseteq B$ and $t \in \hat F$, shows that $t$ does not have algebraic type over $B$. $\square$

**Proposition 9.117.3 (cell 4 through the coordinates).** Let $F$ be a field of data of T5-R in Setting S in the main case.

1. Let $u$ be a coordinate of $F$, with $F = K_0(u, v)$. Then $u$ is a good first entry of $F$ if and only if $(u, v)$ is a good pair.
2. $F$ lies in cell 4 if and only if no coordinate of $F$ is a good first entry of $F$.

Status: a result of this project. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) $F$ has transcendence degree $2$ over $K_0$, so $u$ is transcendental over $K_0$, and $v$ is transcendental over $K_0(u)$. Let $u$ be a good first entry. Then $v \in F \subseteq F^h$ does not have algebraic type over $K_0(u)$. By the trichotomy, $v$ is dense or of transcendental type over $K_0(u)$. So $(u, v)$ is a good pair. Conversely, let $(u, v)$ be a good pair. Then $F = K_0(u)(v) \subseteq h(K_0(u)(v))$, and Lemma 9.117.2 with $\eta = v$ shows that $u$ is a good first entry.

(2) By Proposition 9.20.6, $F$ lies in cell 4 if and only if no good pair generates $F$. A good pair $(u, v)$ that generates $F$ has a coordinate $u$ as its first entry, and part 1 turns the two statements into each other. $\square$

So cell 4 asks that no coordinate of $F$, which is a property of $F$, be a good first entry, which is a property of $F^h$.

**Lemma 9.117.4 (the algebraic type passes down).** Let $F$ be a field of data of Target T5, and let $K_0 \subseteq L' \subseteq L \subseteq \hat F$ be fields.

1. (The strict test.) Let $t \in \hat F$ be transcendental over $L$, and let $a \in L^{ac}$ satisfy $\nu(t - a) > \operatorname{dist}(t, L)$. Then $t$ has algebraic type over $L$.
2. Let $L$ be algebraic over $L'$, and let $t \in \hat F$ be transcendental over $L$ and of algebraic type over $L$. Then $t$ has algebraic type over $L'$.

Status: a result of this project. Its proof uses only Lemma 9.6.1 and the trichotomy. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The distance $\operatorname{dist}(t, L)$ is less than $\nu(t - a)$, so it is finite, and $t$ is not dense over $L$. If $t$ had transcendental type over $L$, then Lemma 9.6.1, part 1, would give $\nu(t - a) < \operatorname{dist}(t, L)$ for the algebraic element $a$. This is false. By the trichotomy, $t$ has algebraic type over $L$.

(2) The algebraic type is not dense, so $\operatorname{dist}(t, L) < \infty$. Since $t$ does not have transcendental type over $L$, Lemma 9.6.1, part 2, gives $a \in L^{ac}$ with $\nu(t - a) \ge \operatorname{dist}(t, L)$. Since $L$ is algebraic over $L'$, $L^{ac} = L'^{ac}$, so $a \in L'^{ac}$, and $t$ is transcendental over $L'$. Also $\operatorname{dist}(t, L') \le \operatorname{dist}(t, L)$, because $L' \subseteq L$. So $\operatorname{dist}(t, L') < \infty$, and $t$ is not dense over $L'$. Also $\nu(t - a) \ge \operatorname{dist}(t, L')$, so Lemma 9.6.1, part 1, shows that $t$ does not have transcendental type over $L'$. By the trichotomy, $t$ has algebraic type over $L'$. $\square$

Part 1 needs a strict inequality. The algebraic type alone gives only $\nu(t - a) \ge \operatorname{dist}(t, L)$ for some $a \in L^{ac}$, and equality can occur. Part 2 needs only this weak form.

**Corollary 9.117.5 (goodness moves up and depends on the henselization).** Let $F$ be a field of data of T5-R, and let $w, w' \in F^h$ be transcendental over $K_0$.

1. Let $w' \in K_0(w)$, and let $w'$ be a good first entry. Then $w$ is a good first entry.
2. Let $h(K_0(w)) = h(K_0(w'))$. Then $w$ is a good first entry if and only if $w'$ is one.

Status: a result of this project. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The field $K_0(w)$ has transcendence degree $1$ over $K_0$, and $w'$ is transcendental over $K_0$, so $K_0(w)$ is algebraic over $K_0(w')$. Let $t \in F^h$ be transcendental over $K_0(w)$. It is transcendental over $K_0(w')$, because the two fields have the same algebraic closure. If $t$ had algebraic type over $K_0(w)$, Lemma 9.117.4, part 2, with $L' = K_0(w')$ and $L = K_0(w)$ would give the algebraic type over $K_0(w')$. This is false, because $w'$ is good.

(2) Put $B = K_0(w)$ and $B' = K_0(w')$. Then $B^{ac} = h(B)^{ac} = h(B')^{ac} = B'^{ac}$. Let $t \in F^h$ be transcendental over $B$, so over $B'$. By Lemma 9.24.15, $t$ is dense or of transcendental type over $B$ if and only if it is so over $h(B)$. The same holds for $B'$. Since $h(B) = h(B')$, $t$ is dense or of transcendental type over $B$ if and only if it is so over $B'$. By the trichotomy, $t$ has algebraic type over $B$ if and only if it has algebraic type over $B'$. $\square$

### Part B. The construction

**Theorem 9.117.6 (an elliptic degree-two step).** Keep the setting of Section 9.8 with a big field $\mathbb{M}$, and let $p \ne 3$. Let $a, b \in \mathbb{M}$ be such that $(x, b, a)$ are data of T5-R for the field $K' = K_0(a, b)$, with $\tau(K') = 2$. Assume:

- $b$ has transcendental type over $K_0(a)$ and is not dense over $K_0(a)$;
- $a$ has algebraic type over $K_0(b)$;
- $\nu(a) > 0$ and $\nu(b) > 0$.

Put $X = b$ and $g = a$. Let $Y$ be the root with $\nu(Y) > 0$ of $Y^2 + Y = X^3 + g$, and put $F = K_0(X, Y)$ and $E' = K_0(X)$. Then:

1. The root $Y$ exists in $K'^h$ and is unique. $K' \subseteq F \subseteq K'^h$, so $F^h = K'^h$ and $\hat F = \hat K'$. Also $[F : K'] = 2$, and $F$ is immediate over $K_0$.
2. $\tau(F) = 2$.
3. The field $K_0(g)$ is relatively algebraically closed in $F$, and $F$ has genus one over $K_0(g)$: it is the function field over $K_0(g)$ of the smooth plane cubic $Y^2 + Y = X^3 + g$. So no element of $F \setminus K_0$ that is algebraic over $K_0(g)$ is a coordinate of $F$. At $p = 2$ the cubic has the discriminant $1$ and the $j$-invariant $0$.
4. $Y$ is transcendental over $E'$ and has algebraic type over $E'$. So $(x, X, Y)$ are data of T5-R in Setting S in the main case, and $F$ lies in exactly one of the cells 3 and 4.
5. $(g, X)$ is a henselian good pair for $F^h$ (Definition 9.24.17, part 1). So M($F$) holds, and $F$ does not lie in (O).
6. No element of $E' \setminus K_0$ is a good first entry of $F$.

Status: a result of this project. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Put $\omega = X^3 + g$. Then $\nu(\omega) > 0$. The residue polynomial of $T^2 + T - \omega$ is $T(T + 1)$, and its roots $0$ and $-1$ are simple. Hensel's lemma [EP] in the henselian field $h(K_0(X, g)) = K'^h$ gives exactly one root $Y$ with $\nu(Y) > 0$, and $Y \in K'^h$. Since $g = Y^2 + Y - X^3 \in F$, $K' = K_0(X, g) \subseteq F \subseteq K'^h$. So $F^h = K'^h$. In rank one the henselization lies in the completion, so $\hat F = \hat K'$. The field $K'$ is immediate over $K_0(b)$, and $K_0(b)$ is immediate over $K_0$, because $(x, b, a)$ are data of Target T5. The henselization is immediate (fact (a) of Section 3.45). So $K'^h$ and $F$ are immediate over $K_0$. The degree $[F : K']$ is $2$ by the irreducibility in part 3.

(3) Put $K = K_0(g)^{ac}$. The element $X$ is transcendental over $K_0(g)$, because $K' = K_0(g, X)$ has transcendence degree $2$ over $K_0$. Let $v_\infty$ be the valuation of $K(X)$ at $X = \infty$. Then $v_\infty(X^3 + g) = -3$. Suppose that $r \in K(X)$ satisfies $r^2 + r = X^3 + g$. If $v_\infty(r) \ge 0$, then $v_\infty(r^2 + r) \ge 0$. If $v_\infty(r) < 0$, then $v_\infty(r^2 + r) = 2v_\infty(r)$ is even. Both contradict $v_\infty(X^3 + g) = -3$. So $T^2 + T - X^3 - g$ is irreducible over $K(X)$, and $FK = K(X, Y)$ is the function field over $K$ of the affine curve $C : Y^2 + Y = X^3 + g$.

Let $K_1$ be the algebraic closure of $K_0(g)$ in $F$. Then $[F : K_1(X)] \cdot [K_1(X) : K_0(g, X)] = [F : K_0(g, X)] \le 2$, and $[K_1(X) : K_0(g, X)] = [K_1 : K_0(g)]$, because $X$ is transcendental over $K_1$. If $K_1 \ne K_0(g)$, then $F = K_1(X)$, so $Y \in K(X)$. This contradicts the irreducibility. So $K_0(g)$ is relatively algebraically closed in $F$, and $[F : K'] = 2$.

The curve $C$ is smooth. Its projective closure is $\Phi = Y^2Z + YZ^2 - X^3 - gZ^3 = 0$. At $p = 2$ the partial derivatives are $\partial\Phi/\partial X = X^2$, $\partial\Phi/\partial Y = Z^2$ and $\partial\Phi/\partial Z = Y^2 + gZ^2$. They vanish together only at $X = Y = Z = 0$. At $p \ge 5$ the derivatives in $X$ and $Y$ vanish only for $X = 0$ and $Z(2Y + Z) = 0$. For $Z = 0$ the point $(0 : 1 : 0)$ has $\partial\Phi/\partial Z = Y^2 = 1 \ne 0$. For $Z = 1$ and $Y = -1/2$ the point lies on $C$ only if $g = -1/4 \in k$, and $g$ is transcendental over $k$. So $C$ is a smooth plane cubic over $K$, and it has genus $(3 - 1)(3 - 2)/2 = 1$ [Har, Chapter I, Exercise 7.2]. At $p = 2$ the cubic is in Weierstrass form with $a_1 = a_2 = a_4 = 0$, $a_3 = 1$ and $a_6 = g$. Then $b_2 = b_4 = b_8 = 0$ and $b_6 = 1$, so the discriminant is $a_3^4 = 1$, and $c_4 = 0$ gives $j = 0$ [Sil09, Section III.1].

Let $u \in F \setminus K_0$ be algebraic over $K_0(g)$. Then $u \in K_0(g)$, because $K_0(g)$ is relatively algebraically closed in $F$. Suppose that $F = K_0(u, v)$. Then $v$ is transcendental over $K_0(u)$, and $K_0(u)$ is relatively algebraically closed in the rational function field $K_0(u)(v)$. The field $K_0(g)$ lies in $F$ and is algebraic over $K_0(u)$, so $K_0(g) = K_0(u)$, and $F = K_0(g)(v)$. Then $FK = K(v)$ is a rational function field over $K$, of genus $0$. This contradicts the genus of $C$. So $u$ is not a coordinate.

(2) By Lemma 9.8.2, part 1, $\operatorname{cl}(S)$ is closed in $\mathbb{M}$ for each $S \subseteq \mathbb{M}$. So $F \subseteq \operatorname{cl}(S)$ if and only if $\hat F \subseteq \operatorname{cl}(S)$, and the same holds for $K'$. Since $\hat F = \hat K'$, Definition 9.8.1 gives $\tau(F) = \tau(K') = 2$.

(4) $F$ has transcendence degree $2$ over $K_0$, so $Y$ is transcendental over $E'$. By part 1, $Y \in h(E'(g))$, and $g = Y^2 + Y - X^3 \in E'(Y)$. Suppose that $Y$ is dense or of transcendental type over $E'$. Apply Theorem 9.4.10 with $H = F^h$, $B = E'$ and $\eta = Y$, and put $H_0 = h_H(E')$. The element $g$ lies in $h_H(E'(Y))$, and it is transcendental over $E'$, so $g \notin H_0$. By parts A3 and B, $g$ is dense or of transcendental type over $E'$. But $g = a$ has algebraic type over $K_0(b) = E'$. This contradicts the trichotomy. So $Y$ has algebraic type over $E'$.

Now $(x, X, Y)$ are data of Target T5: $X$ is transcendental over $K_0$, and $F$ is immediate over $K_0$ by part 1, so $E'$ is immediate over $K_0$ and $F$ is immediate over $E'$. The algebraic type is not dense, so $\lambda_2(F) = \operatorname{dist}(Y, E') < \infty$, and the data are data of T5-R. Also $\lambda_1(F) = \operatorname{dist}(X, K_0) \le \operatorname{dist}(X, K_0(g)) < \infty$, because $X$ is not dense over $K_0(g)$. So the data are in Setting S in the main case (the text of Section 9.1 after the table of cells), and Proposition 9.20.5, part 4, gives exactly one of the cells 3 and 4.

(5) $X$ is transcendental over $K_0(g)$, $F^h = K'^h = h(K_0(g, X))$, and $X$ has transcendental type over $K_0(g)$. So $(g, X)$ is a henselian good pair for $F^h$ (Definition 9.24.17, part 1). The data of $F$ are data of T5-R with $\tau(F) = 2$, by parts 2 and 4. Corollary 9.60.7, part 1, gives M($F$) and $F \notin$ (O).

(6) Let $u \in E' \setminus K_0$. Then $E'$ is algebraic over $K_0(u)$. By part 4, $Y \in F \subseteq F^h$ is transcendental over $E'$ and has algebraic type over $E'$. Lemma 9.117.4, part 2, with $L' = K_0(u)$ and $L = E'$ shows that $Y$ has algebraic type over $K_0(u)$. So $u$ is not a good first entry. $\square$

**Remark 9.117.7 (two comments on Theorem 9.117.6).**

1. The hypothesis $p \ne 3$ is needed for part 3. At $p = 3$ the derivative in $X$ is $0$, and the point with $Z = 1$, $Y = 1$ and $X^3 = 2 - g$ is a singular point of $C$ over $K$. Parts 1, 2, 4, 5 and 6 hold for every $p$, with the same proofs.
2. The field $F$ is rational over $K_0$, since $F = K_0(X, Y)$. So $g = Y^2 + Y - X^3$ is a pencil of curves of genus one on the plane with the coordinates $X$ and $Y$. This is not a contradiction: only $F$ over $K_0(g)$ has genus one.

**Corollary 9.117.8 (the field $F_{ell}$).** Let $c, \varepsilon \in K_0^\times$ with $\nu(c) > 2\sqrt2$ and $\nu(\varepsilon) > \sqrt2$. We call such a pair *admissible*. Put
$$X = ct_1, \qquad g = \varepsilon t_2, \qquad \omega = X^3 + g,$$
let $Y$ be the root with $\nu(Y) > 0$ of $Y^2 + Y = \omega$, and put $F_{ell} = K_0(X, Y)$. Then:

1. The hypotheses of Theorem 9.117.6 hold for $K' = F_*$, $b = X$ and $a = g$. So $F_{ell}^h = F_*^h$, $\tau(F_{ell}) = 2$, M($F_{ell}$) holds, $F_{ell} \notin$ (O), $F_{ell}$ has genus one over $K_0(g)$, and $F_{ell}$ lies in exactly one of the cells 3 and 4.
2. The element $g$ is a good first entry of $F_{ell}$, and so is each $u \in F_*^h$ that is transcendental over $K_0$ with $g \in K_0(u)$. No such $u$ in $F_{ell}$ is a coordinate of $F_{ell}$.
3. The value $\nu(\mu)$ of $\mu = c^3/\varepsilon$ takes every value in $\Gamma_0$ as $(c, \varepsilon)$ runs through the admissible pairs.

Status: a result of this project. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) First, scaling keeps the types. Let $L \supseteq K_0$, $y$ transcendental over $L$, and $\kappa \in K_0^\times$. Then $\nu(\kappa y - a) = \nu(\kappa) + \nu(y - a/\kappa)$ for each $a \in L^{ac}$, and $a \mapsto a/\kappa$ maps $L$ onto $L$ and $L^{ac}$ onto $L^{ac}$. So $\operatorname{dist}(\kappa y, L) = \nu(\kappa) + \operatorname{dist}(y, L)$, the same holds for $L^{ac}$, and the supremum over $L^{ac}$ is attained for $\kappa y$ if and only if it is attained for $y$. By Lemma 9.6.1, parts 1 and 2, $\kappa y$ has the same type over $L$ as $y$.

By Corollary 9.18.2, $t_1$ has transcendental type over $U = K_0(t_2)$ with $\operatorname{dist}(t_1, U) = 2$, so it is not dense. By Lemma 9.20.3, part 2, $t_2$ has algebraic type over $E = K_0(t_1)$. Since $K_0(g) = U$ and $K_0(X) = E$, the scaling shows that $X$ has transcendental type over $K_0(g)$ and is not dense, and that $g$ has algebraic type over $K_0(X)$. The data $(x, X, g)$ are data of T5-R for $F_* = K_0(X, g)$, by (S6) and the scaling. $\tau(F_*) = 2$ by (S6). Finally $\nu(X) = \nu(c) - 2\sqrt2 > 0$ and $\nu(g) = \nu(\varepsilon) - \sqrt2 > 0$ by (S3). Theorem 9.117.6 applies.

(2) $(t_2, t_1)$ is a good pair that generates $F_*$ (Corollary 9.18.2). Lemma 9.117.2, with the field $F_*$, $w = t_2$ and $\eta = t_1$, shows that $t_2$ is a good first entry of $F_*$. Since $F_{ell}^h = F_*^h$, it is a good first entry of $F_{ell}$. Corollary 9.117.5, part 2, with $K_0(g) = K_0(t_2)$, gives the same for $g$, and Corollary 9.117.5, part 1, gives it for each $u$ with $g \in K_0(u)$. Let such a $u$ lie in $F_{ell}$. Then $g \in K_0(u) \setminus K_0$, so $u$ is algebraic over $K_0(g)$, and Theorem 9.117.6, part 3, shows that $u$ is not a coordinate.

(3) $\nu(\mu) = 3\nu(c) - \nu(\varepsilon)$. Let $\gamma \in \Gamma_0$. Choose a monomial $c = u_1^iu_2^j$ with $\nu(c) > 2\sqrt2$ and $3\nu(c) - \gamma > \sqrt2$, and a monomial $\varepsilon$ with $\nu(\varepsilon) = 3\nu(c) - \gamma$. The monomials of $K_0$ take every value in $\Gamma_0$. $\square$

So the good first entries that we can see at once in $F_*^h$, the element $g$ and the elements above it, are not coordinates of $F_{ell}$. This is why $F_{ell}$ is a candidate for cell 4. The rest of the section shows that other good first entries are coordinates.

### Part C. The reduction to one element of $F_*^h$

From now on $(c, \varepsilon)$ is admissible, and $F_{ell}$, $X$, $Y$, $g$ and $\omega$ are as in Corollary 9.117.8. In this section $g$ always denotes $\varepsilon t_2$, and not the polynomial $g$ of Theorem 9.8.15. Put
$$\mu = \frac{c^3}{\varepsilon}, \qquad W = \frac{\omega}{\varepsilon}, \qquad Q(T) = T + \mu\varphi(T)^3 \in K_0[T].$$
Then $W = \mu t_1^3 + \vartheta' + z = Q(\vartheta') + z$, and $K_0(W) = K_0(\omega)$.

**Proposition 9.117.9 (the reduction for $Y$).**

1. $Y \in h(K_0(\omega))$, $h(K_0(Y)) = h(K_0(\omega))$, and $Y$ is a good first entry of $F_{ell}$ if and only if $\omega$ is one.
2. $\vartheta'$ is transcendental over $K_0(\omega)$. The element $\omega$ is a good first entry if and only if $\vartheta'$ does not have algebraic type over $K_0(\omega)$.

Status: a result of this project. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) $\nu(\omega) > 0$, and the residue polynomial of $T^2 + T - \omega$ is $T(T + 1)$, with simple roots. Hensel's lemma gives a root of positive value in $h(K_0(\omega))$, and this root is $Y$. Also $\omega = Y^2 + Y \in K_0(Y)$. So $h(K_0(Y)) = h(K_0(\omega))$, and Corollary 9.117.5, part 2, applies.

(2) The field $K_0(\omega, \vartheta')$ contains $t_1 = \varphi(\vartheta')$ and $\varepsilon t_2 = \omega - c^3t_1^3$. So it contains $F_*$, and it has transcendence degree $2$ over $K_0$. So $\vartheta'$ is transcendental over $K_0(\omega)$. By (S6), $\vartheta' \in F_*^h = F_{ell}^h$. So if $\omega$ is good, $\vartheta'$ does not have algebraic type over $K_0(\omega)$. Conversely, let $\vartheta'$ not have algebraic type over $K_0(\omega)$. By the trichotomy it is dense or of transcendental type over $K_0(\omega)$. Also $F_{ell} \subseteq F_*^h = h(F_*) \subseteq h(K_0(\omega)(\vartheta'))$. Lemma 9.117.2 with $\eta = \vartheta'$ shows that $\omega$ is good. $\square$

### Part D. Two tools over $F_*$

**Lemma 9.117.10 (two Newton bounds).** Let $\Omega'$ be an algebraically closed field with a valuation $\nu$ of rank one, and let $P(Z) = \sum_{i=0}^db_iZ^i \in \Omega'[Z]$ with $d \ge 1$, $b_0 \ne 0$ and $b_d \ne 0$. Put
$$M_P = \max\Big\{\frac{\nu(b_0) - \nu(b_i)}{i} : 1 \le i \le d, \ b_i \ne 0\Big\}.$$

1. Each root $y$ of $P$ has $\nu(y) \le M_P$, and the largest value of a root of $P$ is $M_P$.
2. If $b_1 \ne 0$, then some root $y$ of $P$ has $\nu(y) \ge \nu(b_0) - \nu(b_1)$.

Status: a standard fact on Newton polygons, with a complete proof here. $M_P$ is the slope of the first edge of the Newton polygon of $P$.

This statement is not in Lean.

*Proof.* (1) Let $y$ be a root, and put $\rho = \nu(y)$. Then $b_0 = -\sum_{i \ge 1}b_iy^i$, so $\nu(b_0) \ge \min_{i \ge 1, b_i \ne 0}(\nu(b_i) + i\rho)$. So $\nu(b_0) \ge \nu(b_i) + i\rho$ for some $i$, and $\rho \le M_P$.

For the second claim, let $y_1, \dots, y_d$ be the roots of $P$ in $\Omega'$, with multiplicity, and let $\rho_{max}$ be their largest value. They are nonzero, since $b_0 \ne 0$. So $P(Z) = b_0\prod_j(1 - Z/y_j)$, and $b_i = (-1)^ib_0e_i$, where $e_i$ is the $i$-th elementary symmetric function of the $1/y_j$. Each product of $i$ of the $1/y_j$ has a value at least $-i\rho_{max}$, so $\nu(e_i) \ge -i\rho_{max}$, and $\nu(b_i) \ge \nu(b_0) - i\rho_{max}$. So $M_P \le \rho_{max}$. With the first claim, $\rho_{max} = M_P$.

(2) The term $i = 1$ gives $M_P \ge \nu(b_0) - \nu(b_1)$. By part 1 some root has the value $M_P$. $\square$

The root radius. Let $R \in K_0[T]$ with $R'(\vartheta') \ne 0$. Then $\vartheta'$ is a simple root of $R(T) - R(\vartheta')$. Put
$$\varrho(R) = \max\{\nu(\vartheta' - \vartheta'') : \vartheta'' \in \mathbb{M}, \ \vartheta'' \ne \vartheta', \ R(\vartheta'') = R(\vartheta')\},$$
with $\varrho(R) = -\infty$ if there is no such $\vartheta''$. The numbers $\vartheta'' - \vartheta'$ are the roots of $P_R(Z) = (R(\vartheta' + Z) - R(\vartheta'))/Z$, whose constant term is $R'(\vartheta')$. Let $b_i$ be the coefficient of $Z^{i+1}$ in $R(\vartheta' + Z) - R(\vartheta')$. By Lemma 9.117.10, part 1,
$$\varrho(R) = \max\Big\{\frac{\nu(R'(\vartheta')) - \nu(b_i)}{i} : i \ge 1, \ b_i \ne 0\Big\}. \tag{9.117.1}$$

**Lemma 9.117.11 (the root radius).** Let $R \in K_0[T]$ with $R'(\vartheta') \ne 0$, let $\beta \in K_0^\times$, and put $V = R(\vartheta') + \beta z$.

1. If $\varrho(R) < -1$, then $\vartheta' \in h(K_0(R(\vartheta')))$, and $h(K_0(R(\vartheta'))) = h(K_0(\vartheta'))$.
2. If $\varrho(R) \ge -1$, then $\nu(\vartheta' - a) \le \varrho(R)$ for each $a \in K_0(V, z)$. In particular $\operatorname{dist}(\vartheta', K_0(V)) \le \varrho(R)$.
3. If $\varrho(R) \ge -1$, then $\vartheta' \notin h(K_0(V, z))$.

Status: a result of this project. Part 1 uses Krasner's lemma. Part 3 uses the universal property of the henselization, not Krasner's lemma. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Put $L = h(K_0(R(\vartheta')))$. The minimal polynomial of $\vartheta'$ over $L$ divides $R(T) - R(\vartheta') \in L[T]$, in which $\vartheta'$ is a simple root. So $\vartheta'$ is separable over $L$, and its conjugates over $L$ other than $\vartheta'$ are roots $\vartheta'' \ne \vartheta'$ of $R(T) - R(\vartheta')$ in $L^{ac} \subseteq \mathbb{M}$. Choose $N$ with $\gamma_N > \varrho(R)$. This is possible, because $\gamma_N$ increases to $-1$. Then $c'_N \in K_0 \subseteq L$, and by (S1), $\nu(\vartheta' - c'_N) = \gamma_N > \nu(\vartheta' - \vartheta'')$ for each such conjugate. Krasner's lemma (Theorem 4.2.9) gives $\vartheta' \in L$. Conversely $K_0(R(\vartheta')) \subseteq K_0(\vartheta')$. So the two henselizations are equal.

(2) Choose a root $\vartheta'' \ne \vartheta'$ with $\nu(\vartheta' - \vartheta'') = \varrho = \varrho(R) \ge -1$. For each $N$, $\gamma_N < -1 \le \varrho$, so $\nu(\vartheta'' - c'_N) = \gamma_N$. By (S2) with $k_+ = k$, there is a valued isomorphism $\sigma_0 : K_0(\vartheta') \to K_0(\vartheta'')$ over $K_0$ with $\sigma_0(\vartheta') = \vartheta''$. Then $\sigma_0(R(\vartheta')) = R(\vartheta'') = R(\vartheta')$.

We extend $\sigma_0$ by $z \mapsto z$. By (S5), $(z_N)$ is a pCs in $B = K_0(\vartheta')$ of transcendental type with the limit $z$. Its terms lie in $K_0$, so $\sigma_0(z_N) = z_N$. Since $\sigma_0$ is a valued isomorphism, $(z_N)$ is also a pCs of transcendental type in $B'' = K_0(\vartheta'')$, and $z$ is a limit of it. Let $f \in B[T]$ be nonzero, and let $f^{\sigma_0} \in B''[T]$ be $f$ with $\sigma_0$ applied to the coefficients. Then $\sigma_0(f(z_N)) = f^{\sigma_0}(z_N)$. Lemma 3.58.3, part 3, over $B$ and over $B''$, gives that $z$ is transcendental over both fields, and that $\nu(f(z))$ and $\nu(f^{\sigma_0}(z))$ are both the eventual value of $\nu(f(z_N)) = \nu(f^{\sigma_0}(z_N))$. So $\sigma_0$ extends to a valued isomorphism $\sigma : K_0(\vartheta', z) \to K_0(\vartheta'', z)$ with $\sigma(z) = z$. This is Step 3 of the proof of Theorem 9.20.15 with constant approximants, as in Example 9.20.21.

Now $\sigma(V) = R(\vartheta'') + \beta z = V$. So $\sigma$ fixes $K_0(V, z)$ pointwise. Let $a \in K_0(V, z)$. Then $\nu(\vartheta'' - a) = \nu(\sigma(\vartheta' - a)) = \nu(\vartheta' - a)$, and
$$\varrho = \nu(\vartheta' - \vartheta'') \ge \min(\nu(\vartheta' - a), \nu(\vartheta'' - a)) = \nu(\vartheta' - a).$$

(3) Keep $\sigma$ from part 2, and put $K_1 = K_0(\vartheta', z)$ and $L = K_0(V, z) \subseteq K_1$. The field $\mathbb{M}$ is complete of rank one, so henselian, and through $\sigma$ it is a valued field extension of $K_1$. By the universal property of the henselization (fact (a) of Section 3.45), $\sigma$ extends to an embedding $\tilde\sigma : h(K_1) \to \mathbb{M}$ that respects the valuations. The field $h(L)$ lies in the henselian field $h(K_1)$ (Lemma 3.52.1). The restriction of $\tilde\sigma$ to $h(L)$ is an embedding over $L$ that respects the valuations, because $\sigma$ fixes $L$. The inclusion $h(L) \subseteq \mathbb{M}$ is another one. By the uniqueness in fact (a), the two agree. If $\vartheta' \in h(L)$, then $\vartheta' = \tilde\sigma(\vartheta') = \sigma(\vartheta') = \vartheta''$. This is false. $\square$

Part 3 shows that, for $\varrho(R) \ge -1$, the pair $(V, z)$ does not satisfy $F_* \subseteq h(K_0(V, z))$. So the route of the next proposition closes exactly when $\varrho(R) \ge -1$. Part 3 does not show that $V$ fails as a first entry.

**Proposition 9.117.12 (a perturbation with a fixed first entry).** Let $R \in K_0[T]$ and $\beta \in K_0^\times$, put $V = R(\vartheta') + \beta z$, and assume

(H) $R'(\vartheta') \ne 0$ and $\nu(R'(\vartheta')) \le \nu(\beta) + 3$.

Then:

1. $\nu(z - a) < 2$ for each $a \in K_0(V)^{ac}$. So $z$ is transcendental over $K_0(V)$, $\operatorname{dist}(z, K_0(V)) = \operatorname{dist}(z, K_0(V)^{ac}) = 2$, and $z$ has transcendental type over $K_0(V)$ and is not dense over it.
2. If also $\varrho(R) < -1$, then $V$ is transcendental over $K_0$, $F_*^h = h(K_0(V, z))$, and $V$ is a good first entry of $F_*$.

Status: a result of this project. It extends the case $F_*$ of Theorem 9.20.15, where the approximants of $z$ over $B$ are constant. It does not extend Theorem 9.20.15 for other data of Test 2 type. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) We follow Steps 0 to 6 of the proof of Theorem 9.20.15. The one change is that the perturbation fixes $V$ in place of $t_2$.

Step 0. Let $k_+$ be the algebraic closure of $k(\alpha_n : n \ge 1)$, with $\alpha_n$ algebraically independent over $k$. Put $\mathbb{M}_+ = k_+((u^G))$, $K_+ = k_+(u_1, u_2)$, $B_+ = K_+(\vartheta')$ and $V_+ = K_+(V)$. The field $\mathbb{M}_+$ is algebraically closed, by Lemma 9.9.1, part 1, with $k_+$ in place of $k$. By (S4), (S5) and Lemma 9.20.14 with $L = B$, $y = z$ and the pCs $(z_N)$, whose values $e_N$ are cofinal in $\nu(z - B)$, the sequence $(z_N)$ is a pCs of transcendental type over $B_+$ with the limit $z$.

Step 1 (the perturbation). Fix $J \ge 1$. Choose $\ell_1 < \ell_2 < \cdots$ in $\Gamma_0$ with $2 < \ell_n < 2 + 1/J$, and put $D = \sum_n\alpha_nu^{\ell_n} \in \mathbb{M}_+$. Then $\nu(D) = \ell_1 > 2$. Put
$$P(Z) = R(\vartheta' + Z) - R(\vartheta') - \beta D \in \mathbb{M}_+[Z].$$
Its constant term is $-\beta D$, with the value $\nu(\beta) + \ell_1$, and its coefficient of $Z$ is $R'(\vartheta') \ne 0$. By Lemma 9.117.10, part 2, $P$ has a root $y_1 \in \mathbb{M}_+$ with
$$\nu(y_1) \ge \nu(\beta) + \ell_1 - \nu(R'(\vartheta')) > \nu(\beta) + 2 - \nu(R'(\vartheta')) \ge -1,$$
where the last step is (H). Put $\vartheta_1 = \vartheta' + y_1$ and $z_1 = z + D$. Then $R(\vartheta_1) = R(\vartheta') + \beta D$, and since $p = 2$,
$$R(\vartheta_1) + \beta z_1 = R(\vartheta') + \beta z + 2\beta D = V.$$

Step 2. Since $\nu(\vartheta_1 - \vartheta') > -1 > \gamma_N$, $\nu(\vartheta_1 - c'_N) = \gamma_N$ for each $N$. By (S2) there is a valued isomorphism $\sigma_0 : B_+ \to K_+(\vartheta_1)$ over $K_+$ with $\sigma_0(\vartheta') = \vartheta_1$. Then $\sigma_0(R(\vartheta')) = R(\vartheta_1)$, because $R$ has coefficients in $K_0 \subseteq K_+$.

Step 3. $\nu(z_1 - z_N) = \nu((z - z_N) + D) = e_N$, because $\nu(D) > 2 > e_N$. The terms $z_N$ lie in $K_0$, so $\sigma_0(z_N) = z_N$, and $(z_N)$ is a pCs of transcendental type over $K_+(\vartheta_1)$, because $\sigma_0$ is a valued isomorphism. The element $z_1$ is a limit of it. As in the proof of Lemma 9.117.11, part 2, Lemma 3.58.3, part 3, over $B_+$ and over $K_+(\vartheta_1)$ extends $\sigma_0$ to a valued isomorphism $\sigma : B_+(z) \to K_+(\vartheta_1, z_1)$ with $\sigma(z) = z_1$. By Step 1, $\sigma(V) = R(\vartheta_1) + \beta z_1 = V$. So $\sigma$ is the identity on $V_+$.

Step 4. Extend $\sigma$ to a valued isomorphism $\tilde\sigma$ of the algebraic closures in $\mathbb{M}_+$, as in Step 4 of the proof of Theorem 9.20.15. It fixes $V_+$, so it maps $V_+^{ac}$ onto $V_+^{ac}$.

Step 5 (the coefficient lemma). The coefficients of $V$ lie in $k$, because $\vartheta', z \in H$ have coefficients in $k$ (S3) and $R$ and $\beta$ have coefficients in $K_0$. So the field $k_S$ of Section 9.9 for $S = \{V\}$, computed in $k_+$, lies in $k$. The coefficients of $z$ lie in $k$, so the coefficient of $z_1$ at $\ell_n$ is $z_{\ell_n} + \alpha_n$, where $z_{\ell_n} \in k$ is the coefficient of $z$ at $\ell_n$. These elements are algebraically independent over $k$. Lemma 9.9.1, part 3, with the field of constants $k_+$, gives $\nu(z_1 - a') < \lim_n\ell_n \le 2 + 1/J$ for each $a' \in V_+^{ac}$.

Step 6. Let $a \in V_+^{ac}$. Then $\tilde\sigma(a) \in V_+^{ac}$, and
$$\nu(z - a) = \nu(\tilde\sigma(z) - \tilde\sigma(a)) = \nu(z_1 - \tilde\sigma(a)) < 2 + 1/J.$$
Since $J$ is arbitrary, $\nu(z - a) \le 2$. In particular $z \notin V_+^{ac}$. If $\nu(z - a) = 2$ for some $a \in V_+^{ac}$, then Lemma 9.20.2, part 6, for the algebraically closed field $V_+^{ac} \supseteq K_+$, gives $a' \in V_+^{ac}$ with $\nu(z - a') > 2$. This is a contradiction. So $\nu(z - a) < 2$ for each $a \in V_+^{ac}$, and so for each $a \in K_0(V)^{ac} \subseteq V_+^{ac}$.

Conclusion. $z \notin K_0(V)^{ac}$, so $z$ is transcendental over $K_0(V)$. The elements $z_N$ lie in $K_0 \subseteq K_0(V)$, and $e_N \to 2$, so $\operatorname{dist}(z, K_0(V)) \ge 2$. With Step 6, $\operatorname{dist}(z, K_0(V)) = \operatorname{dist}(z, K_0(V)^{ac}) = 2$, and no $a \in K_0(V)^{ac}$ has $\nu(z - a) \ge 2$. Lemma 9.6.1, part 2, gives the transcendental type. The distance is finite, so $z$ is not dense.

(2) By Lemma 9.117.11, part 1, $\vartheta' \in h(K_0(R(\vartheta')))$. Since $R(\vartheta') = V - \beta z \in K_0(V, z)$, the field $h(K_0(V, z))$ contains $\vartheta'$ and $z$, so it contains $t_1 = \varphi(\vartheta')$ and $t_2 = \vartheta' + z$, and so $F_*$. It is henselian, so it contains $F_*^h$. Also $V, z \in K_0(\vartheta', z) \subseteq F_*^h$ by (S6). So $h(K_0(V, z)) = F_*^h$. This field has transcendence degree $2$ over $K_0$, and $z$ is transcendental over $K_0(V)$ by part 1, so $V$ is transcendental over $K_0$. Lemma 9.117.2, with the field $F_*$, $w = V$ and $\eta = z$, and part 1 for the type of $z$, shows that $V$ is a good first entry. $\square$

**Remark 9.117.13 (Theorem 9.20.15 for $F_*$).** Take $R(T) = T$ and $\beta = 1$. Then $V = t_2$, $R' = 1$, and $\varrho(R) = -\infty$. Proposition 9.117.12 gives back Theorem 9.20.15 and Theorem 9.20.17 for $F_*$: $z$ has transcendental type over $U$ with distance $2$, and $t_2$ is a good first entry. For other data of Test 2 type, such as Example 9.20.22, the approximants of $z$ over $B$ are not constant, and Step 3 would need the contraction Lemma 9.20.4 together with a root $\vartheta_1$ that keeps the pCs of $z$. We do not treat that case.

### Part E. The threshold for $Y$

In characteristic $2$ we have the identity
$$Q(\vartheta' + Z) - Q(\vartheta') = (1 + \mu t_1^2)Z + \mu(t_1^2 + t_1)Z^2 + \mu Z^3 + \mu(t_1 + 1)Z^4 + \mu Z^5 + \mu Z^6. \tag{9.117.2}$$
Indeed, $\varphi(\vartheta' + Z) = t_1 + s$ with $s = Z^2 + Z$, and $(t_1 + s)^3 - t_1^3 = t_1^2s + t_1s^2 + s^3$, with $s^2 = Z^4 + Z^2$ and $s^3 = Z^6 + Z^5 + Z^4 + Z^3$. Collect the terms, and add $Z$ from the linear term of $Q$. So $Q'(\vartheta') = 1 + \mu t_1^2$. It is nonzero, because $t_1$ is transcendental over $K_0$. Put $a_1 = \nu(1 + \mu t_1^2)$. By (S3), if $\nu(\mu) \ne 4\sqrt2$, then $a_1 = \min(0, \nu(\mu) - 4\sqrt2)$. The coefficients of $Z^2, \dots, Z^6$ have the values $\nu(\mu) - 4\sqrt2$, $\nu(\mu)$, $\nu(\mu) - 2\sqrt2$, $\nu(\mu)$ and $\nu(\mu)$, because $\nu(t_1^2) < \nu(t_1) < 0$.

**Lemma 9.117.14 (the radius of $Q$).** Write $v = \nu(\mu)$.

1. If $v < 4\sqrt2$, then $\varrho(Q) = 0$.
2. If $4\sqrt2 < v \le 5\sqrt2$, then $\varrho(Q) = 4\sqrt2 - v$.
3. If $v \ge 5\sqrt2$, then $\varrho(Q) = -v/5$.
4. If $v = 4\sqrt2$, then $a_1 \ge 0$ and $\varrho(Q) = a_1$. Also $a_1 < 4\sqrt2 - 4$.

So $\varrho(Q) \ge -1$ if and only if $v \le 4\sqrt2 + 1$.

Status: a result of this project. The proof is a direct computation.

This statement is not in Lean.

*Proof.* By (9.117.1) and (9.117.2), $\varrho(Q)$ is the largest of the five numbers
$$a_1 - v + 4\sqrt2, \qquad \frac{a_1 - v}{2}, \qquad \frac{a_1 - v + 2\sqrt2}{3}, \qquad \frac{a_1 - v}{4}, \qquad \frac{a_1 - v}{5}.$$

(1) Here $a_1 = v - 4\sqrt2$, and the five numbers are $0$, $-2\sqrt2$, $-2\sqrt2/3$, $-\sqrt2$ and $-4\sqrt2/5$. The largest is $0$.

(2) and (3). Here $a_1 = 0$, and the five numbers are $4\sqrt2 - v$, $-v/2$, $(2\sqrt2 - v)/3$, $-v/4$ and $-v/5$. Since $v > 0$, $-v/5 > -v/4 > -v/2$. Next, $4\sqrt2 - v \ge -v/5$ if and only if $v \le 5\sqrt2$, and $4\sqrt2 - v \ge (2\sqrt2 - v)/3$ if and only if $v \le 5\sqrt2$. Also $-v/5 \ge (2\sqrt2 - v)/3$ if and only if $v \ge 5\sqrt2$. This gives (2) and (3).

(4) Here $\nu(\mu t_1^2) = 0$, so $a_1 \ge 0$. The five numbers are $a_1$ and four numbers of the form $(a_1 - e)/i$ with $e > 0$ and $i \ge 2$, which are less than $a_1$. So $\varrho(Q) = a_1$. For the bound, $1 + \mu t_1^2 = \mu(t_1 + \mu^{-1/2})^2$ in characteristic $2$, with $\mu^{-1/2} \in K_0^{ac}$. By (S3), $\nu(t_1 - \mu^{-1/2}) < -2$. So $a_1 = v + 2\nu(t_1 - \mu^{-1/2}) < 4\sqrt2 - 4$.

For the last claim: in cases 1 and 4, $\varrho(Q) \ge 0$. In case 2, $4\sqrt2 - v \ge -1$ if and only if $v \le 4\sqrt2 + 1$, and $4\sqrt2 + 1 < 5\sqrt2$. In case 3, $-v/5 \le -\sqrt2 < -1$. $\square$

**Theorem 9.117.15 (the threshold for $Y$).** Let $(c, \varepsilon)$ be admissible.

1. If $\nu(\mu) > 4\sqrt2 + 1$, then $Y$ is a good first entry of $F_{ell}$, $(Y, X)$ is a good pair that generates $F_{ell}$, and $F_{ell}$ lies in cell 3.
2. If $\nu(\mu) \le 4\sqrt2 + 1$ and $\nu(\mu) \ne 4\sqrt2$, or if $\nu(\mu) = 4\sqrt2$ and $a_1 < 1$, then $\vartheta' \in F_*^h$ has algebraic type over $K_0(\omega)$, and
$$\operatorname{dist}(\vartheta', K_0(\omega)) \le \varrho(Q) < \operatorname{dist}(\vartheta', K_0(\omega)^{ac}).$$
So $Y$ is not a good first entry of $F_{ell}$.
3. The case $\nu(\mu) = 4\sqrt2$ with $a_1 \ge 1$ is open for $Y$.

So, apart from the case of part 3, $Y$ is a good first entry exactly when $\nu(\mu) > 4\sqrt2 + 1$. The bound $4\sqrt2 + 1$ is sharp: every value of $\nu(\mu)$ in the interval $(4\sqrt2, 4\sqrt2 + 1]$ makes $Y$ fail.

Status: a result of this project, except part 3, which is open. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Since $\varepsilon \in K_0^\times$, $K_0(W) = K_0(\omega)$. The element $W = Q(\vartheta') + z$ is the element $V$ of Lemma 9.117.11 and Proposition 9.117.12 with $R = Q$ and $\beta = 1$.

(1) Since $\nu(\mu) > 4\sqrt2$, $\nu(Q'(\vartheta')) = a_1 = 0 \le \nu(\beta) + 3$, so (H) holds. Lemma 9.117.14 gives $\varrho(Q) < -1$. Proposition 9.117.12, part 2, shows that $W$ is a good first entry, and Corollary 9.117.5, part 2, gives the same for $\omega$, since $K_0(W) = K_0(\omega)$. By Proposition 9.117.9, part 1, $Y$ is a good first entry. Since $K_0(Y, X) = F_{ell}$, $Y$ is a coordinate, and Proposition 9.117.3, part 1, shows that $(Y, X)$ is a good pair. It generates $F_{ell}$. By Proposition 9.117.3, part 2, $F_{ell}$ does not lie in cell 4, and by Corollary 9.117.8, part 1, it lies in cell 3.

(2) By Proposition 9.117.9, part 2, $\vartheta'$ is transcendental over $K_0(W)$.

The upper bound. Lemma 9.117.14 gives $\varrho(Q) \ge -1$. Lemma 9.117.11, part 2, gives $\nu(\vartheta' - a) \le \varrho(Q)$ for each $a \in K_0(W)$. So $\operatorname{dist}(\vartheta', K_0(W)) \le \varrho(Q)$.

The lower bound. Fix $N$. The polynomial
$$P_N(Z) = Q(\vartheta' + Z) - Q(\vartheta') - (z - z_N)$$
has the constant term $-(z - z_N)$, with the value $e_N$, and the coefficient $1 + \mu t_1^2 \ne 0$ of $Z$. By Lemma 9.117.10, part 2, it has a root $y$ with $\nu(y) \ge e_N - a_1$. Put $\theta_N = \vartheta' + y$. Then $Q(\theta_N) = Q(\vartheta') + z - z_N = W - z_N \in K_0(W)$, so $\theta_N \in K_0(W)^{ac}$. We compare $e_N - a_1$ with $\varrho(Q)$.

- If $\nu(\mu) < 4\sqrt2$, then $e_N - a_1 = e_N + 4\sqrt2 - \nu(\mu) > e_N > 0 = \varrho(Q)$.
- If $4\sqrt2 < \nu(\mu) \le 4\sqrt2 + 1$, then $e_N - a_1 = e_N > 0 > 4\sqrt2 - \nu(\mu) = \varrho(Q)$.
- If $\nu(\mu) = 4\sqrt2$ and $a_1 < 1$, then $e_N - a_1 > a_1 = \varrho(Q)$ for $N$ large, because $e_N \to 2 > 2a_1$.

So $\nu(\vartheta' - \theta_N) > \varrho(Q) \ge \operatorname{dist}(\vartheta', K_0(W))$, and this also gives $\operatorname{dist}(\vartheta', K_0(W)^{ac}) > \varrho(Q)$. Lemma 9.117.4, part 1, shows that $\vartheta'$ has algebraic type over $K_0(W) = K_0(\omega)$. By (S6), $\vartheta' \in F_*^h$. So $\omega$ is not a good first entry, and neither is $Y$, by Proposition 9.117.9, part 1.

The sharpness follows from part 2 for $\nu(\mu) \in (4\sqrt2, 4\sqrt2 + 1]$ and from part 1 for $\nu(\mu) > 4\sqrt2 + 1$. $\square$

**Remark 9.117.16 (the open case of Theorem 9.117.15 occurs).** Take $\mu = d_2^{-2}$. By (S1), $\nu(c'_N) = -\sqrt2$, so $\nu(d_N) = -2\sqrt2$ and $\nu(\mu) = 4\sqrt2$. Then $1 + \mu t_1^2 = d_2^{-2}(t_1 + d_2)^2$, and by Lemma 9.20.2, part 3, $\nu(t_1 - d_2) = 2\gamma_2$. So
$$a_1 = 4\sqrt2 + 4\gamma_2 = 4\sqrt2 + 24 - 20\sqrt2 = 24 - 16\sqrt2 \approx 1.373 \ge 1.$$
Every $c$ with $\nu(c) > 2\sqrt2$ and $\varepsilon = c^3d_2^2$ gives such a $\mu$, and $(c, \varepsilon)$ is admissible, since $\nu(\varepsilon) = 3\nu(c) - 4\sqrt2 > 2\sqrt2$. In this case the approximants $z_N$ cannot give the lower bound. The coefficients of $P_N$ at $Z^0$, $Z^1$ and $Z^2$ have the values $e_N$, $a_1$ and $0$, and the others have positive values. By Lemma 9.117.10, part 1, each root of $P_N$ has a value at most $\max(e_N - a_1, e_N/2, \dots) = e_N/2 < 1 \le a_1 = \varrho(Q)$. Theorem 9.117.17 below covers these parameters, so the cell of $F_{ell}$ is known for them.

### Part F. The Frobenius twist

For $m \ge 1$ put $q = 2^m$ and
$$u_m = Y + \sum_{i=0}^{m-1}X^{3 \cdot 2^i} \in F_{ell}.$$

**Theorem 9.117.17 (the twisted coordinate).** Let $(c, \varepsilon)$ be admissible, and put $A = 3\nu(c) - 4\sqrt2 - 2$. Then $A > 2\sqrt2 - 2 > 0$. Put $V = \varphi(u_m)$ and $R(T) = \varepsilon T + c^{3q}\varphi(T)^{3q}$.

1. $V = g + X^{3q} = R(\vartheta') + \varepsilon z$, and $R'(T) = \varepsilon$.
2. $\varrho(R) < -1$ if and only if $qA > \nu(\varepsilon) - 1$.
3. If $qA > \nu(\varepsilon) - 1$, then $u_m$ is a good first entry of $F_{ell}$, $(u_m, X)$ is a good pair that generates $F_{ell}$, and $F_{ell}$ lies in cell 3.
4. If $qA \le \nu(\varepsilon) - 1$, then $\vartheta' \notin h(K_0(V, z))$, so the route of Proposition 9.117.12 does not apply to $V$.

Status: a result of this project. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) $\varphi$ is additive, and $\varphi(X^{3 \cdot 2^i}) = X^{3 \cdot 2^{i+1}} + X^{3 \cdot 2^i}$. The sum telescopes:
$$\varphi(u_m) = X^3 + g + \sum_{i=0}^{m-1}\big(X^{3 \cdot 2^{i+1}} + X^{3 \cdot 2^i}\big) = X^3 + g + X^{3q} + X^3 = g + X^{3q}.$$
With $X = c\varphi(\vartheta')$ and $g = \varepsilon\vartheta' + \varepsilon z$ this is $R(\vartheta') + \varepsilon z$. The term $c^{3q}\varphi(T)^{3q}$ is the square of $c^{3q/2}\varphi(T)^{3q/2}$, since $q$ is even, so its derivative is $0$, and $R' = \varepsilon$.

(2) With $s = Z^2 + Z$, $\varphi(\vartheta' + Z) = t_1 + s$, and by the Frobenius map
$$(t_1 + s)^{3q} - t_1^{3q} = \big(t_1^2s + t_1s^2 + s^3\big)^q = t_1^{2q}s^q + t_1^qs^{2q} + s^{3q}.$$
So
$$R(\vartheta' + Z) - R(\vartheta') = \varepsilon Z + c^{3q}\Big[t_1^{2q}(Z^{2q} + Z^q) + t_1^q(Z^{4q} + Z^{2q}) + Z^{6q} + Z^{5q} + Z^{4q} + Z^{3q}\Big].$$
The exponents $1, q, 2q, \dots, 6q$ are distinct. Put $C = 3\nu(c)$. By (S3) the coefficients of $Z^{jq}$ for $j = 1, \dots, 6$ have the values $qw_j$ with
$$(w_1, \dots, w_6) = (C - 4\sqrt2, \ C - 4\sqrt2, \ C, \ C - 2\sqrt2, \ C, \ C).$$
At $Z^{2q}$ the term $t_1^{2q}$ has the smaller value, and at $Z^{4q}$ the term $t_1^q$ has the smaller value. By (9.117.1),
$$\varrho(R) = \max_{1 \le j \le 6}\frac{\nu(\varepsilon) - qw_j}{jq - 1}.$$
The $j$-th quotient is less than $-1$ if and only if $\nu(\varepsilon) - 1 < q(w_j - j) = q\kappa_j$, with
$$(\kappa_1, \dots, \kappa_6) = (C - 4\sqrt2 - 1, \ C - 4\sqrt2 - 2, \ C - 3, \ C - 2\sqrt2 - 4, \ C - 5, \ C - 6).$$
The number $4\sqrt2 + 2 \approx 7.66$ is larger than $4\sqrt2 + 1$, $3$, $2\sqrt2 + 4 \approx 6.83$, $5$ and $6$. So the least $\kappa_j$ is $\kappa_2 = A$, and $\varrho(R) < -1$ if and only if $qA > \nu(\varepsilon) - 1$. Since $\nu(c) > 2\sqrt2$, $A > 6\sqrt2 - 4\sqrt2 - 2 = 2\sqrt2 - 2 > 0$.

(3) By part 1, (H) of Proposition 9.117.12 holds with $\beta = \varepsilon$: $\nu(R'(\vartheta')) = \nu(\beta) \le \nu(\beta) + 3$. By part 2, $\varrho(R) < -1$. Proposition 9.117.12, part 2, shows that $V$ is a good first entry. Next, $\nu(X) > 0$ and $\nu(Y) > 0$, so $\nu(u_m) > 0$ and $\nu(V) > 0$. The residue polynomial of $T^2 + T - V$ is $T(T + 1)$, with simple roots. Hensel's lemma gives a root of positive value in $h(K_0(V))$, and this root is $u_m$. Since $V \in K_0(u_m)$, $h(K_0(u_m)) = h(K_0(V))$, and Corollary 9.117.5, part 2, shows that $u_m$ is a good first entry. Since $Y = u_m + \sum_{i < m}X^{3 \cdot 2^i}$, $K_0(u_m, X) = F_{ell}$. So $u_m$ is a coordinate, and Proposition 9.117.3 gives the good pair $(u_m, X)$ that generates $F_{ell}$, and cell 3, as in the proof of Theorem 9.117.15, part 1.

(4) By part 2, $\varrho(R) \ge -1$. Lemma 9.117.11, part 3, with $\beta = \varepsilon$ applies. $\square$

**Example 9.117.18 (a case where $Y$ fails and $u_3$ is good).** Take $c = u_1^3$ and $\varepsilon = u_1^{10}$. Then $\nu(c) = 3 > 2\sqrt2$ and $\nu(\varepsilon) = 10 > \sqrt2$, so $(c, \varepsilon)$ is admissible. Also $\mu = u_1^{-1}$ and $\nu(\mu) = -1 < 4\sqrt2$. By Lemma 9.117.14, part 1, $\varrho(Q) = 0$, and by Theorem 9.117.15, part 2, $Y$ is not a good first entry.

Now $A = 9 - 4\sqrt2 - 2 = 7 - 4\sqrt2 \approx 1.343$ and $(\nu(\varepsilon) - 1)/A \approx 6.70$. So $q = 8$ is the least power of $2$ with $qA > \nu(\varepsilon) - 1$, and
$$u_3 = Y + X^3 + X^6 + X^{12}$$
is a good first entry by Theorem 9.117.17, part 3. The pair $(u_3, X)$ is a good pair that generates $F_{ell}$, and $F_{ell}$ lies in cell 3.

The exact values of $\varrho(R)$ by (9.117.1) are these. For $q = 2$ the largest quotient is the one with $j = 1$, and $\varrho(R) = 10 - 2(9 - 4\sqrt2) = 8\sqrt2 - 8 \approx 3.314$. For $q = 4$ it is the one with $j = 2$, and $\varrho(R) = (16\sqrt2 - 26)/7 \approx -0.482$. For $q = 8$ it is the one with $j = 2$:
$$\varrho(R) = \frac{10 - 8(9 - 4\sqrt2)}{15} = \frac{32\sqrt2 - 62}{15} \approx -1.116.$$
This is less than $-1$ if and only if $32\sqrt2 < 47$, that is, $2048 < 2209$. For $q = 16$, $\varrho(R) \approx -1.403$. For $q = 2$ and $q = 4$, $\varrho(R) \ge -1$, so Theorem 9.117.17, part 4, blocks the route of Proposition 9.117.12 for $u_1$ and $u_2$. This does not show that $u_1$ or $u_2$ fails as a first entry.

**Corollary 9.117.19 ($F_{ell}$ lies in cell 3).** For every admissible pair $(c, \varepsilon)$, the field $F_{ell}$ lies in cell 3. So $F_{ell}$ is a field with $\tau = 2$, M and a henselian good pair whose first entry has genus one, but it does not answer Question 9.8.26.

Status: a result of this project. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By Theorem 9.117.17, $A > 0$. Choose $m$ with $2^mA > \nu(\varepsilon) - 1$. Theorem 9.117.17, part 3, gives cell 3. Corollary 9.117.8, part 1, gives the other properties. $\square$

### Part G. Steps with a small defect term

Let $f(T) = \sum_{j=0}^da_jT^j \in K_0[T]$, and keep $X = ct_1$ and $g = \varepsilon t_2$ with $(c, \varepsilon)$ admissible. Assume

(P) $\nu(a_jX^j) > 0$ for each $j$ with $a_j \ne 0$.

Then $\nu(f(X) + g) > 0$, and Hensel's lemma, with the residue polynomial $T(T + 1)$, gives exactly one root $Y \in F_*^h$ with $\nu(Y) > 0$ of $Y^2 + Y = f(X) + g$. Put $F_f = K_0(X, Y)$. For $f = T^3$ this is $F_{ell}$. Let $f^{[i]}$ be the Hasse derivatives of $f$, so that $f(T + S) = \sum_if^{[i]}(T)S^i$.

**Theorem 9.117.20 (steps with a small defect term).** Assume (P).

1. $F_* \subseteq F_f \subseteq F_*^h$. So $F_f^h = F_*^h$, $\hat F_f = \hat F_*$, and $\tau(F_f) = 2$.
2. $Y$ is transcendental over $K_0(X)$ and has algebraic type over $K_0(X)$. So $(x, X, Y)$ are data of T5-R in Setting S in the main case, and $F_f$ lies in exactly one of the cells 3 and 4.
3. For $q = 2^m$ large, $u_m = Y + \sum_{i < m}f(X)^{2^i}$ is a good first entry of $F_f$, $(u_m, X)$ is a good pair that generates $F_f$, and $F_f$ lies in cell 3. More exactly, put $\kappa_i = \nu(f^{[i]}(X)) + i(\nu(c) - 2)$ for each $i \ge 1$ with $f^{[i]} \ne 0$, and let $\kappa$ be their least value. Then $\kappa > 0$, and the conclusion holds for each $q$ with $q\kappa > \nu(\varepsilon) - 1$. If $f$ is constant, it holds for each $q$.

Status: a result of this project. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) $g = Y^2 + Y - f(X) \in F_f$, so $F_* = K_0(X, g) \subseteq F_f$. Also $Y \in F_*^h$. So $F_f^h = F_*^h$ and $\hat F_f = \hat F_*$, and $\tau(F_f) = \tau(F_*) = 2$ as in the proof of Theorem 9.117.6, part 2.

(2) This is the proof of Theorem 9.117.6, part 4, with $X^3$ replaced by $f(X)$. $F_f \supseteq K_0(X, g)$ has transcendence degree $2$, so $Y$ is transcendental over $E' = K_0(X)$. $Y \in h(E'(g))$ and $g \in E'(Y)$, and $g$ has algebraic type over $K_0(t_1) = E'$ (Corollary 9.117.8, part 1). If $Y$ were dense or of transcendental type over $E'$, Theorem 9.4.10, parts A3 and B, would give the same for $g$. By the trichotomy, $Y$ has algebraic type over $E'$. The rest is as in Theorem 9.117.6, part 4: the data are data of Target T5, $\lambda_2(F_f) < \infty$, $\lambda_1(F_f) \le \operatorname{dist}(X, K_0(g)) < \infty$, and Proposition 9.20.5, part 4, applies.

(3) Step 1. As in Theorem 9.117.17, $\varphi(u_m) = f(X) + g + \sum_{i < m}(f(X)^{2^{i+1}} + f(X)^{2^i}) = g + f(X)^q$. So $V = \varphi(u_m) = R(\vartheta') + \varepsilon z$ with $R(T) = \varepsilon T + f(c\varphi(T))^q$, and $R' = \varepsilon$, because $q$ is even.

Step 2 (the radius). With $s = Z^2 + Z$,
$$f(ct_1 + cs) - f(ct_1) = \sum_{i \ge 1}f^{[i]}(X)c^is^i,$$
and the $q$-th power of this is $\sum_{i \ge 1}(f^{[i]}(X)c^i)^q(Z^{2q} + Z^q)^i$. The polynomial $(Z^{2q} + Z^q)^i$ is a sum of monomials $Z^{qn}$ with $i \le n \le 2i$. So $R(\vartheta' + Z) - R(\vartheta') = \varepsilon Z + \sum_{n \ge 1}b_{qn}Z^{qn}$, with
$$\nu(b_{qn}) \ge \min\{q(\nu(f^{[i]}(X)) + i\nu(c)) : n/2 \le i \le n, \ f^{[i]} \ne 0\}.$$
If $f$ is constant, $R$ is linear and $\varrho(R) = -\infty$. Otherwise let $y$ be a root of $P_R$ with $\rho = \nu(y) \ge -1$. Then $\varepsilon = -\sum_nb_{qn}y^{qn - 1}$, so $\nu(\varepsilon) \ge \nu(b_{qn}) + (qn - 1)\rho$ for some $n$ with $b_{qn} \ne 0$. Take $i$ with $n/2 \le i \le n$ that gives the minimum for this $n$. Since $\rho \ge -1$ and $n \le 2i$, $(qn - 1)\rho \ge -(qn - 1) \ge -(2qi - 1)$. So
$$\nu(\varepsilon) \ge q(\nu(f^{[i]}(X)) + i\nu(c)) - 2qi + 1 = q\kappa_i + 1 \ge q\kappa + 1.$$
If $q\kappa > \nu(\varepsilon) - 1$, this is false. So $\varrho(R) < -1$.

Step 3 ($\kappa > 0$). $f^{[i]}(T) = \sum_{j \ge i}\binom{j}{i}a_jT^{j-i}$, so $\nu(f^{[i]}(X)) \ge \min_{j \ge i, a_j \ne 0}\nu(a_jX^j) - i\nu(X)$. With $\nu(X) = \nu(c) - 2\sqrt2$,
$$\kappa_i \ge \min_{j \ge i, a_j \ne 0}\nu(a_jX^j) + i(2\sqrt2 - 2) > 0.$$
There are finitely many $i$, so $\kappa > 0$, and some $q$ has $q\kappa > \nu(\varepsilon) - 1$. Also $f^{[i]}(X) \ne 0$ when $f^{[i]} \ne 0$, because $X$ is transcendental over $K_0$.

Step 4. Proposition 9.117.12, part 2, shows that $V$ is a good first entry. Then $u_m$ is a good first entry, by Hensel's lemma and Corollary 9.117.5, part 2, as in the proof of Theorem 9.117.17, part 3. $K_0(u_m, X) = F_f$, so Proposition 9.117.3 gives the good pair $(u_m, X)$ that generates $F_f$, and cell 3 by part 2. $\square$

For $f = T^3$, in characteristic $2$, $f^{[1]} = T^2$, $f^{[2]} = T$ and $f^{[3]} = 1$. Then $\kappa_1 = 3\nu(c) - 4\sqrt2 - 2 = A$, $\kappa_2 = 3\nu(c) - 2\sqrt2 - 4$ and $\kappa_3 = 3\nu(c) - 6$. So $\kappa = A$, and Theorem 9.117.20 gives the criterion of Theorem 9.117.17 again. In general Theorem 9.117.20 gives only a sufficient condition, while Theorem 9.117.17, part 2, is exact.

### Part H. The classification of the steps

In Parts H to K, $k$ is any algebraically closed field of characteristic $2$, and $(\vartheta^\circ, z)$ is a datum of Test 2 type (Definition 9.20.1) in regime (b1). So $z$ has transcendental type over $B = K_0(\vartheta^\circ)$ and is not dense over it. We put $t_1 = \varphi(\vartheta^\circ)$, $t_2 = \vartheta^\circ + z$, $E = K_0(t_1)$, $U = K_0(t_2)$, $F' = K_0(t_1, t_2)$ and $\Lambda_0 = \operatorname{dist}(z, B)$. For $F_*$ this is the case $\vartheta^\circ = \vartheta'$ and $k = k_*$, with $\Lambda_0 = 2$ (Example 9.20.21). Example 9.20.22 is a datum in regime (b1) whose approximants are not constant. We use these facts.

- (D1) $\nu(\vartheta^\circ) = -\sqrt2$, and $\nu(\vartheta^\circ - a) < -1$ for each $a \in K_+^{ac}$, for every algebraically closed field $k_+ \supseteq k$ and $K_+ = k_+(u_1, u_2)$ (Lemma 9.20.2, part 2). Also $\nu(\vartheta^\circ - c) < -1$ for each $c \in E$, $t_2$ has algebraic type over $E$, and $(x, t_1, t_2)$ are data of T5-R (Lemma 9.20.3, part 2).
- (D2) $\vartheta^\circ \in F'^h$ and $F'^h = h(B(z))$ (Lemma 9.20.2, part 5). Every field $L$ with $K_0 \subseteq L \subseteq H$ is immediate over $K_0$ (Lemma 9.20.2, part 4). The field $H$ is henselian, so $F'^h \subseteq H$ (Theorem 4.2.11, part 1).
- (D3) $\nu(z) < \Lambda_0 < \infty$, and $\Lambda_0$ is not attained in $B$. There is a pCs $(w_\rho)$ in $B$ with the limit $z$ whose values $\gamma'_\rho = \nu(z - w_\rho)$ are larger than $\nu(z)$ and cofinal in $\nu(z - B)$. We write $w_\rho = R_\rho(\vartheta^\circ)$ with $R_\rho \in K_0(T)$. Then $\nu(w_\rho) = \nu(z)$ (Step 0 of the proof of Theorem 9.20.15).
- (D4) $\operatorname{dist}(z, U) = \operatorname{dist}(z, U^{ac}) = \Lambda_0$, $z$ has transcendental type over $U$ and is not dense over $U$, and $(t_2, t_1)$ is a good pair that generates $F'$ (Theorem 9.20.17, parts 1 and 3).
- (D5) Theorem 9.4.10, part A, applies to the henselian field $F'^h$ of rank one, the subfield $B$ and $\eta = z$. Here $h_{F'^h}(B(z)) = F'^h$ and $H_0 = h(B)$. So each $w \in F'^h \setminus h(B)$ is transcendental over $B$, of transcendental type over $B$ and not dense over $B$ (part A3), and $h(B)$ is relatively algebraically closed in $F'^h$ (part A4).
- (D6) A valued field of rank one is dense in its henselization (Theorem 4.2.11, part 3).

The steps. Fix $c, \varepsilon \in K_0^\times$ with $\nu(\varepsilon) > \sqrt2$, and put $X = ct_1$ and $g = \varepsilon t_2$. Then $\nu(t_2) = \nu(\vartheta^\circ) = -\sqrt2$, because $\nu(z) > 0$. So $\nu(g) = \nu(\varepsilon) - \sqrt2 > 0$. Also $K_0(X) = E$, so each $a \in E$ has the form $f(X)$ with a rational function $f \in K_0(T)$. A *degree-two step* over the datum is a field $F = K_0(X, Y)$, where $Y \in F'^h$ satisfies
$$Y^2 + Y = a + g \qquad \text{for some } a \in E.$$
Let $Y_g$ be the root of $\varphi(T) = g$ with $\nu(Y_g) > 0$. The residue polynomial of $T^2 + T - g$ is $T(T + 1)$, with simple roots. So Hensel's lemma [EP] gives exactly one such root, and $Y_g \in h(K_0(g)) \subseteq F'^h$. Since $\nu(Y_g^2) > \nu(Y_g)$, $\nu(Y_g) = \nu(g)$. For a step, $g = \varphi(Y) - a \in F$. So $F' = K_0(X, g) \subseteq F \subseteq F'^h$, and $F^h = F'^h$.

**Lemma 9.117.21 (the contraction lemma at a moved point).**

1. Let $K$ be a field with $K_0 \subseteq K \subseteq \mathbb{M}_+$, where $\mathbb{M}_+$ is as in Lemma 9.20.2, and let $\nu(\vartheta^\circ - a) < -1$ for each $a \in K^{ac}$. Let $R \in K(T)$ be nonzero, let $\vartheta^* \in \mathbb{M}_+$ with $\nu(\vartheta^* - \vartheta^\circ) \ge -1$, and let $\Delta \in \mathbb{M}_+$ be nonzero with $\nu(\Delta) \ge -1$. Then $R(\vartheta^*)$ and $R(\vartheta^* + \Delta)$ are defined and nonzero, $\nu(R(\vartheta^*)) = \nu(R(\vartheta^\circ))$, and
$$\nu(R(\vartheta^* + \Delta) - R(\vartheta^*)) > \nu(R(\vartheta^*)) + \nu(\Delta) + 1.$$
2. Let $(Y_H, z)$ be a datum of Hahn type (Definition 9.33.45), let $K_0 \subseteq K \subseteq \mathbb{M}_+$ with $\nu(Y_H - a) < 0$ for each $a \in K^{ac}$, let $R \in K(T)$ be nonzero, let $\nu(\vartheta^* - Y_H) \ge 0$, and let $\Delta \ne 0$ with $\nu(\Delta) \ge 0$. Then $R(\vartheta^*)$ and $R(\vartheta^* + \Delta)$ are defined and nonzero, $\nu(R(\vartheta^*)) = \nu(R(Y_H))$, and $\nu(R(\vartheta^* + \Delta) - R(\vartheta^*)) > \nu(R(\vartheta^*)) + \nu(\Delta)$.

Status: a result of this project. It is Lemma 9.20.4 and Lemma 9.33.48 at a point near the base element. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Let $a \in K^{ac}$. Then $\nu(\vartheta^\circ - a) < -1 \le \nu(\vartheta^* - \vartheta^\circ)$, so $\nu(\vartheta^* - a) = \nu(\vartheta^\circ - a) < -1$. In particular $\vartheta^* \notin K^{ac}$. Write $R = c_R\prod_j(T - a_j)^{m_j}$ with $c_R \in K^\times$, distinct $a_j \in K^{ac}$ and $m_j \in \mathbb{Z}$. Then $R(\vartheta^*)$ is defined and nonzero. Put $\varepsilon_j = \Delta/(\vartheta^* - a_j)$. Then $\nu(\varepsilon_j) > \nu(\Delta) + 1 \ge 0$, so $\vartheta^* + \Delta - a_j = (\vartheta^* - a_j)(1 + \varepsilon_j) \ne 0$, and
$$\frac{R(\vartheta^* + \Delta)}{R(\vartheta^*)} = \prod_j(1 + \varepsilon_j)^{m_j} = 1 + \varepsilon'$$
with $\nu(\varepsilon') \ge \min_j\nu(\varepsilon_j) > \nu(\Delta) + 1$, as in the proof of Lemma 9.20.4. This gives the inequality. For the equality of values we may assume $\vartheta^* \ne \vartheta^\circ$. Lemma 9.20.4 with $\Delta = \vartheta^* - \vartheta^\circ$ gives $\nu(R(\vartheta^*) - R(\vartheta^\circ)) > \nu(R(\vartheta^\circ)) + \nu(\vartheta^* - \vartheta^\circ) + 1 \ge \nu(R(\vartheta^\circ))$. So $\nu(R(\vartheta^*)) = \nu(R(\vartheta^\circ))$.

(2) This is the same proof, with $-1$ replaced by $0$ and Lemma 9.33.48 in place of Lemma 9.20.4. $\square$

**Proposition 9.117.22 (the classification of the steps).**

1. $\vartheta^\circ \notin h(E)$, and $h(B) = h(E)(\vartheta^\circ) = h(E) \oplus h(E)\vartheta^\circ$ has degree $2$ over $h(E)$.
2. $F'^h \cap E^{ac} = h(B)$.
3. Let $a \in E$, and let $Y \in F'^h$ satisfy $\varphi(Y) = a + g$. Then $Y = Y_g + e_0 + f\vartheta^\circ$ with $e_0 \in h(E)$ and $f \in \{0, 1\}$, and $a = \varphi(e_0) + ft_1$. Conversely, for each $e_0 \in h(E)$ and $f \in \{0, 1\}$, the element $Y_g + e_0 + f\vartheta^\circ$ lies in $F'^h$ and solves $\varphi(Y) = \varphi(e_0) + ft_1 + g$.
4. No $a \in E$ lies both in $\varphi(h(E))$ and in $t_1 + \varphi(h(E))$.

So a step with $Y \in F'^h$ exists exactly when $a \in \varphi(h(E))$ or $a \in t_1 + \varphi(h(E))$. We say that the step is in *Case A* if $f = 0$ and in *Case B* if $f = 1$. By part 4 the case depends only on $a$.

Status: a result of this project. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The field $E$ has rank one, so it is dense in $h(E)$ (D6). If $\vartheta^\circ \in h(E)$, some $c \in E$ has $\nu(\vartheta^\circ - c) > 0$. This contradicts (D1). The field $h(E)(\vartheta^\circ)$ is algebraic over the henselian field $h(E)$, so it is henselian (Theorem 4.2.11, part 4). It contains $B = E(\vartheta^\circ)$, so it contains $h(B)$ (Theorem 4.2.11, part 1). Conversely $E \subseteq B$ gives $h(E) \subseteq h(B)$, and $\vartheta^\circ \in h(B)$. So $h(B) = h(E)(\vartheta^\circ)$. The element $\vartheta^\circ$ is a root of $T^2 + T + t_1 \in h(E)[T]$ and does not lie in $h(E)$. So the degree is $2$, with the basis $1, \vartheta^\circ$.

(2) Let $w \in F'^h$ be algebraic over $E$. Then $w$ is algebraic over $h(B)$, so $w \in h(B)$ by (D5), part A4. Conversely $h(B) \subseteq F'^h$ by (D2), and $h(B)$ is algebraic over $E$, because $B$ is.

(3) Put $Y_a = Y - Y_g \in F'^h$. Then $\varphi(Y_a) = a \in E$, so $Y_a$ is algebraic over $E$, and $Y_a \in h(B)$ by part 2. By part 1, $Y_a = e_0 + f\vartheta^\circ$ with $e_0, f \in h(E)$. Since $\varphi$ is additive and $(\vartheta^\circ)^2 = \vartheta^\circ + t_1$,
$$\varphi(Y_a) = \varphi(e_0) + f^2(\vartheta^\circ)^2 + f\vartheta^\circ = \varphi(e_0) + f^2t_1 + (f^2 + f)\vartheta^\circ.$$
This equals $a \in h(E)$. By part 1 the coefficient of $\vartheta^\circ$ vanishes, so $f^2 + f = 0$ and $f \in \{0, 1\}$. Then $a = \varphi(e_0) + ft_1$. The converse is the same computation, and $Y_g$, $e_0$ and $\vartheta^\circ$ lie in $F'^h$.

(4) Let $\varphi(e_0) = t_1 + \varphi(e_1)$ with $e_0, e_1 \in h(E)$. Then $\varphi(\vartheta^\circ + e_0 + e_1) = t_1 + \varphi(e_0) + \varphi(e_1) = 0$. So $\vartheta^\circ + e_0 + e_1 \in \{0, 1\}$, and $\vartheta^\circ \in h(E)$. This contradicts part 1. $\square$

Examples. If $\nu(a) > 0$, Hensel's lemma in $h(E)$ gives $e_0 \in h(E)$ with $\varphi(e_0) = a$ and $\nu(e_0) > 0$. So the step is in Case A. This covers $F_{ell}$, where $a = X^3$ and $\nu(X) > 0$, and the fields $F_f$ of Theorem 9.117.20. The element $a = t_1 = X/c$, of value $-2\sqrt2$, is in Case B with $e_0 = 0$. The element $a = \varphi(t_1)$, whose two monomials have negative values, is in Case A with $e_0 = t_1$.

**Proposition 9.117.23 (Case B is again a datum of Test 2 type).** Let $F = K_0(X, Y)$ be a step in Case B, with $Y = Y_g + e_0 + \vartheta^\circ$ and $e_0 \in h(E)$. Choose $s \in E$ with $\nu(e_0 + s) > 0$. This is possible by (D6), and $s = e_0$ is allowed if $e_0 \in E$. Put $z' = Y_g + e_0 + s$.

1. $(\vartheta^\circ, z')$ is a datum of Test 2 type in regime (b1). Its first element is $t_1$, its second element is $\vartheta^\circ + z' = Y + s$, and its field is $K_0(t_1, Y + s) = F$.
2. $(Y + s, t_1)$ and $(Y + s, X)$ are good pairs that generate $F$. So $F$ lies in cell 3, M($F$) holds, and $F$ is not in (O).

Status: a result of this project. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) We have $z' \in F'^h \subseteq H$ by (D2), $\vartheta^\circ \in H$, and $\nu(z') \ge \min(\nu(Y_g), \nu(e_0 + s)) > 0$. Suppose that $z' \in h(B)$. Then $Y_g \in h(B)$, because $e_0 + s \in h(E) \subseteq h(B)$. So $g = \varphi(Y_g) \in h(B)$, and $z = g/\varepsilon + \vartheta^\circ \in h(B)$ is algebraic over $B$. This contradicts Definition 9.20.1. So $z' \in F'^h \setminus h(B)$. By (D5), part A3, $z'$ is transcendental over $B$, of transcendental type over $B$ and not dense over $B$. Condition 1 of Definition 9.20.1 concerns $\vartheta^\circ$ only. So $(\vartheta^\circ, z')$ is a datum of Test 2 type in regime (b1). In characteristic $2$, $\vartheta^\circ + z' = Y_g + e_0 + \vartheta^\circ + s = Y + s$. Since $s \in E = K_0(X)$, $K_0(t_1, Y + s) = K_0(X, Y) = F$.

(2) Theorem 9.20.17, part 3, for the datum $(\vartheta^\circ, z')$ gives the good pair $(Y + s, t_1)$ that generates $F$, cell 3 and M($F$). Since $X = ct_1$ with $c \in K_0^\times$, $K_0(Y + s, X) = F$, and $X$ has the same type over $K_0(Y + s)$ as $t_1$ (the scaling argument of the proof of Corollary 9.117.8, part 1). So $(Y + s, X)$ is a good pair. A field of (O) lies in cell 4 (Definition 9.10.15), so $F$ is not in (O). $\square$

### Part I. Twist stability

Let $\Theta \in K_0(T)$ be a rational function, and put $b = \Theta(\vartheta^\circ) \in B$. Assume that $b \ne 0$ and $\eta_0 = \nu(b) > 0$. Let $q = 2^m \ge 2$, and put
$$V = g + b^q = R(\vartheta^\circ) + \varepsilon z, \qquad R(T) = \varepsilon T + \Theta(T)^q \in K_0(T).$$

**Theorem 9.117.24 (twist stability).** Assume
$$q\eta_0 \ge \nu(\varepsilon) + \Lambda_0. \tag{G}$$
Then:

1. $\nu(z - a) < \Lambda_0$ for each $a \in K_0(V)^{ac}$, and $\operatorname{dist}(z, K_0(V)) = \Lambda_0$. So $z$ is transcendental over $K_0(V)$, has transcendental type over $K_0(V)$, and is not dense over $K_0(V)$.
2. $\vartheta^\circ \in h(K_0(R(\vartheta^\circ)))$, $F'^h = h(K_0(V, z))$, $V$ is transcendental over $K_0$, and $V$ is a good first entry of $F'$.
3. Let $v \in \mathbb{M}$ satisfy $\nu(v) > 0$ and $\varphi(v) = V$. Then $v \in h(K_0(V))$, and $v$ is a good first entry of $F'$.

Status: a result of this project. It extends Proposition 9.117.12 to rational functions and to every datum in regime (b1), including the data with approximants that are not constant. The threshold (G) is sufficient. We do not claim that it is sharp. The proof in this section has not had an outside reading.

This statement is not in Lean.

The proof has five steps. Steps 1 and 2 replace Lemma 9.117.11, part 1. Steps 3 and 4 replace the proof of Proposition 9.117.12, part 1: the perturbation now moves $z$ off approximants that need not be constant, and Lemma 9.20.4 controls the move. Step 5 gives the lower bound, which Proposition 9.117.12 took from the constant approximants $z_N$.

*Proof.* Step 1 (the radius). Let $y \in \mathbb{M}$ be nonzero with $\nu(y) \ge -1$. Then $R(\vartheta^\circ + y)$ is defined, and $R(\vartheta^\circ + y) \ne R(\vartheta^\circ)$. Indeed, Lemma 9.20.4 with $K = K_0$ and the nonzero function $\Theta$ shows that $\Theta(\vartheta^\circ + y)$ is defined and that
$$\nu(D) > \eta_0 + \nu(y) + 1, \qquad D = \Theta(\vartheta^\circ + y) - \Theta(\vartheta^\circ).$$
Suppose that $R(\vartheta^\circ + y) = R(\vartheta^\circ)$. In characteristic $2$ this says $\varepsilon y = \Theta(\vartheta^\circ + y)^q + \Theta(\vartheta^\circ)^q = D^q$. Since $y \ne 0$, $D \ne 0$, and $\nu(\varepsilon) + \nu(y) = q\nu(D) > q\eta_0 + q\nu(y) + q$. So
$$\nu(\varepsilon) > q\eta_0 + (q - 1)(\nu(y) + 1) + 1 \ge q\eta_0 + 1.$$
But (G) gives $q\eta_0 \ge \nu(\varepsilon) + \Lambda_0 > \nu(\varepsilon)$, since $\Lambda_0 > \nu(z) > 0$. This is a contradiction.

Step 2 (Krasner's lemma for the rational function $R$). Put $V_0 = R(\vartheta^\circ)$. We show $\vartheta^\circ \in h(K_0(V_0))$. Write $\Theta = \Theta_1/\Theta_2$ with coprime $\Theta_1, \Theta_2 \in K_0[T]$ and $\Theta_2 \ne 0$, and put
$$\hat P(T) = (\varepsilon T + V_0)\Theta_2(T)^q + \Theta_1(T)^q \in K_0(V_0)[T].$$
The two summands have the degrees $1 + q\deg\Theta_2$, which is odd, and $q\deg\Theta_1$, which is even. So $\hat P \ne 0$. Since $q$ is even, the derivatives of $\Theta_1^q$ and $\Theta_2^q$ vanish, and $\hat P' = \varepsilon\Theta_2^q$. The element $\vartheta^\circ$ is transcendental over $K_0$ (D1), so $\Theta_2(\vartheta^\circ) \ne 0$. Then $\hat P(\vartheta^\circ) = \Theta_2(\vartheta^\circ)^q(R(\vartheta^\circ) + V_0) = 0$ and $\hat P'(\vartheta^\circ) \ne 0$. So $\vartheta^\circ$ is a simple root of $\hat P$. Let $\vartheta'' \ne \vartheta^\circ$ be another root of $\hat P$ in $\mathbb{M}$. If $\Theta_2(\vartheta'') = 0$, then $\Theta_1(\vartheta'') = 0$, which contradicts the coprimality. So $\Theta(\vartheta'')$ is defined, and $R(\vartheta'') = V_0$. By Step 1, $\nu(\vartheta'' - \vartheta^\circ) < -1$. There are finitely many roots, and $\gamma_N$ increases to $-1$. So we can choose $N_0$ with $\gamma_{N_0} > \nu(\vartheta'' - \vartheta^\circ)$ for each root $\vartheta'' \ne \vartheta^\circ$. Put $L = h(K_0(V_0))$. The element $\vartheta^\circ$ is separable over $L$, its conjugates over $L$ are roots of $\hat P$, and $c'_{N_0} \in K_0 \subseteq L$ has $\nu(\vartheta^\circ - c'_{N_0}) = \gamma_{N_0}$ by Definition 9.20.1. Krasner's lemma (Theorem 4.2.9) gives $\vartheta^\circ \in L$.

Step 3 (the root that carries the perturbation). Let $k_+$ be the algebraic closure of $k(\alpha_n : n \ge 1)$, with $\alpha_n$ algebraically independent over $k$. Put $\mathbb{M}_+ = k_+((u^G))$, $K_+ = k_+(u_1, u_2)$, $B_+ = K_+(\vartheta^\circ)$ and $V_+ = K_+(V)$. The field $\mathbb{M}_+$ is algebraically closed (Lemma 9.9.1, part 1, with $k_+$ in place of $k$) and complete. Fix $J \ge 1$. Choose $\ell_1 < \ell_2 < \cdots$ in $\Gamma_0$ with $\Lambda_0 < \ell_n < \Lambda_0 + 1/J$, and put $\Delta = \sum_n\alpha_nu^{\ell_n} \in \mathbb{M}_+$. Then $\nu(\Delta) = \ell_1$. We show that there is $y_1 \in \mathbb{M}_+$ with $\nu(y_1 - \Delta) > \ell_1$, so that $\nu(y_1) = \ell_1$, and
$$R(\vartheta^\circ + y_1) = R(\vartheta^\circ) + \varepsilon\Delta.$$
On the closed ball $\mathbb{B} = \{y \in \mathbb{M}_+ : \nu(y) \ge \ell_1\}$ put
$$\Phi(y) = \Delta + \varepsilon^{-1}\big(\Theta(\vartheta^\circ + y) - \Theta(\vartheta^\circ)\big)^q.$$
It is defined by Lemma 9.20.4 with $K = K_0$, since $\nu(y) > 0$. Let $y, y' \in \mathbb{B}$ with $y \ne y'$. Lemma 9.117.21, part 1, with $K = K_0$, $\vartheta^* = \vartheta^\circ + y'$ and the increment $y - y'$, gives $\nu(\Theta(\vartheta^\circ + y) - \Theta(\vartheta^\circ + y')) > \eta_0 + \nu(y - y') + 1$. The $q$-th power is additive, so (G) gives
$$\nu(\Phi(y) - \Phi(y')) > q\eta_0 - \nu(\varepsilon) + q + q\nu(y - y') \ge \Lambda_0 + q + q\nu(y - y').$$
Since $\nu(y - y') \ge \ell_1 > 0$, $(q - 1)\nu(y - y') \ge 0$, so the bound is at least $\nu(y - y') + \Lambda_0 + q$. With $y' = 0$ the same estimate gives $\nu(\Phi(y) - \Delta) > \Lambda_0 + q + q\nu(y) > \ell_1$ for $y \ne 0$, and $\Phi(0) = \Delta$. So $\Phi(\mathbb{B}) \subseteq \mathbb{B}$, and $\Phi$ moves any two points closer by more than the fixed amount $\Lambda_0 + q > 0$. The sequence $y^{(0)} = \Delta$, $y^{(n+1)} = \Phi(y^{(n)})$ is therefore a Cauchy sequence in $\mathbb{B}$. It converges in the complete field $\mathbb{M}_+$ to some $y_1 \in \mathbb{B}$, and $\Phi(y_1) = y_1$, because $\Phi$ is continuous on $\mathbb{B}$. Then $\nu(y_1 - \Delta) = \nu(\Phi(y_1) - \Phi(0)) > \ell_1$. The fixed point equation says $\varepsilon y_1 = \varepsilon\Delta + \Theta(\vartheta^\circ + y_1)^q + \Theta(\vartheta^\circ)^q$. So, in characteristic $2$,
$$R(\vartheta^\circ + y_1) = \varepsilon\vartheta^\circ + \varepsilon y_1 + \Theta(\vartheta^\circ + y_1)^q = R(\vartheta^\circ) + \varepsilon\Delta.$$

Step 4 (the upper bound). We show $\nu(z - a) < \Lambda_0$ for each $a \in V_+^{ac}$. This follows Steps 0 to 6 of the proof of Theorem 9.20.15, with $V_+$ in place of $U_+$ and the root of Step 3.

4.0. By Lemma 9.20.14 with $L = B$, the pCs $(w_\rho)$ of (D3) is of transcendental type over $B_+$, with values cofinal in $\nu(z - B_+)$.

4.1. Put $\vartheta_1 = \vartheta^\circ + y_1$ and $z_1 = z + \Delta$. Then $R(\vartheta_1) + \varepsilon z_1 = R(\vartheta^\circ) + \varepsilon\Delta + \varepsilon z + \varepsilon\Delta = V$.

4.2. Since $\nu(y_1) = \ell_1 > 0 > \gamma_N$, $\nu(\vartheta_1 - c'_N) = \gamma_N$ for each $N$. As in Step 2 of the proof of Theorem 9.20.15, Lemma 9.20.2, part 1, and Lemma 3.58.3, part 3, give a valued isomorphism $\sigma_0 : B_+ \to K_+(\vartheta_1)$ over $K_+$ with $\sigma_0(\vartheta^\circ) = \vartheta_1$. Then $\sigma_0(R(\vartheta^\circ)) = R(\vartheta_1)$ and $\sigma_0(w_\rho) = R_\rho(\vartheta_1)$.

4.3. Lemma 9.20.4 with $K = K_+$ and the increment $y_1$ gives $\nu(R_\rho(\vartheta_1) - R_\rho(\vartheta^\circ)) > \nu(w_\rho) + \ell_1 + 1 = \nu(z) + \ell_1 + 1 > \Lambda_0$. In
$$z_1 - \sigma_0(w_\rho) = (z - w_\rho) + \Delta - \big(R_\rho(\vartheta_1) - R_\rho(\vartheta^\circ)\big)$$
the first term has the value $\gamma'_\rho < \Lambda_0$, and the other two have values larger than $\Lambda_0$. So $\nu(z_1 - \sigma_0(w_\rho)) = \gamma'_\rho$, and $z_1$ is a limit of the pCs $(\sigma_0(w_\rho))$, which is of transcendental type over $K_+(\vartheta_1)$. Lemma 3.58.3, part 3, over $B_+$ and over $K_+(\vartheta_1)$, extends $\sigma_0$ to a valued isomorphism $\sigma : B_+(z) \to K_+(\vartheta_1, z_1)$ with $\sigma(z) = z_1$. By 4.1, $\sigma(V) = R(\vartheta_1) + \varepsilon z_1 = V$. So $\sigma$ is the identity on $V_+$.

4.4. As in Step 4 of the proof of Theorem 9.20.15, $\sigma$ extends to a valued isomorphism $\tilde\sigma$ of the algebraic closures in $\mathbb{M}_+$, and $\tilde\sigma$ maps $V_+^{ac}$ onto $V_+^{ac}$.

4.5. We have $V = g + b^q \in F'^h \subseteq H$, so the coefficients of $V$ lie in $k$, and the field $k_S$ of Section 9.9 for $S = \{V\}$, computed with the constants $k_+$, lies in $k$. The coefficients of $z \in H$ lie in $k$, so the coefficient of $z_1$ at $\ell_n$ is $z_{\ell_n} + \alpha_n$ with $z_{\ell_n} \in k$, and these elements are algebraically independent over $k$. Lemma 9.9.1, part 3, with the constants $k_+$, gives $\nu(z_1 - a') < \Lambda_0 + 1/J$ for each $a' \in V_+^{ac}$.

4.6. Let $a \in V_+^{ac}$. Then $\nu(z - a) = \nu(z_1 - \tilde\sigma(a)) < \Lambda_0 + 1/J$. Each $J$ gives its own $y_1$ and its own $\sigma$, and $J$ is arbitrary. So $\nu(z - a) \le \Lambda_0$. Equality is excluded by Lemma 9.20.2, part 6, for the algebraically closed field $V_+^{ac} \supseteq K_+$, as in Step 6 of the proof of Theorem 9.20.15. Finally $K_0(V)^{ac} \subseteq V_+^{ac}$.

Step 5 (the lower bound). We show $\operatorname{dist}(z, K_0(V)) \ge \Lambda_0$. Fix $\rho$. In characteristic $2$, $V/\varepsilon = \vartheta^\circ + z + \Theta(\vartheta^\circ)^q/\varepsilon$, so $\vartheta^\circ = V/\varepsilon + z + \Theta(\vartheta^\circ)^q/\varepsilon$. Define elements of $K_0(V)$ by
$$T_0 = V/\varepsilon, \qquad T_{j+1} = V/\varepsilon + R_\rho(T_j) + \Theta(T_j)^q/\varepsilon, \qquad Z_j = R_\rho(T_j),$$
and put $x_j = \nu(T_j - \vartheta^\circ)$ and $y_j = \nu(z - Z_j)$. We show by induction on $j$ that $T_j$ and $Z_j$ are defined and that $x_j \ge \min(\gamma'_\rho, (j + 1)\nu(z))$. For $j = 0$, $T_0 - \vartheta^\circ = z + \Theta(\vartheta^\circ)^q/\varepsilon$, and $\nu(\Theta(\vartheta^\circ)^q/\varepsilon) = q\eta_0 - \nu(\varepsilon) \ge \Lambda_0 > \nu(z)$ by (G). So $x_0 = \nu(z)$. Now let $x_j > 0$. Lemma 9.20.4 with $K = K_0$ and the increment $T_j - \vartheta^\circ$ (the estimates are trivial if $T_j = \vartheta^\circ$) shows that $Z_j$ and $\Theta(T_j)$ are defined, that $\nu(R_\rho(T_j) - R_\rho(\vartheta^\circ)) > \nu(z) + x_j + 1$, and that $\nu(\Theta(T_j) - \Theta(\vartheta^\circ)) > \eta_0 + x_j + 1$. Then
$$z - Z_j = (z - w_\rho) + \big(R_\rho(\vartheta^\circ) - R_\rho(T_j)\big), \qquad T_{j+1} - \vartheta^\circ = (z - Z_j) + \big(\Theta(T_j) - \Theta(\vartheta^\circ)\big)^q/\varepsilon.$$
So $y_j \ge \min(\gamma'_\rho, \nu(z) + x_j)$. The last term has a value larger than $q(\eta_0 + x_j + 1) - \nu(\varepsilon) \ge \Lambda_0 > \gamma'_\rho$ by (G). So $x_{j+1} \ge \min(\gamma'_\rho, \nu(z) + x_j) \ge \min(\gamma'_\rho, (j + 2)\nu(z))$. Since $\nu(z) > 0$, $x_j \ge \gamma'_\rho$ for $j$ large, and then $y_j \ge \gamma'_\rho$. So $Z_j \in K_0(V)$ has $\nu(z - Z_j) \ge \gamma'_\rho$. The values $\gamma'_\rho$ have the supremum $\Lambda_0$.

Conclusion. (1) By Step 4, $z \notin K_0(V)^{ac}$, so $z$ is transcendental over $K_0(V)$. Steps 4 and 5 give $\operatorname{dist}(z, K_0(V)) = \operatorname{dist}(z, K_0(V)^{ac}) = \Lambda_0$, and the supremum is not attained in $K_0(V)^{ac}$. Lemma 9.6.1, part 2, gives the transcendental type. Since $\Lambda_0 < \infty$, $z$ is not dense.

(2) The first claim is Step 2. Since $R(\vartheta^\circ) = V - \varepsilon z \in K_0(V, z)$, $\vartheta^\circ \in h(K_0(V, z))$. So $t_1 = \varphi(\vartheta^\circ)$ and $t_2 = \vartheta^\circ + z$ lie in $h(K_0(V, z))$, and $F' \subseteq h(K_0(V, z))$. Also $V = g + b^q \in F'^h$ and $z \in F'^h$ by (D2). So $h(K_0(V, z)) = F'^h$. This field has transcendence degree $2$ over $K_0$, and $z$ is transcendental over $K_0(V)$, so $V$ is transcendental over $K_0$. The field $F'$ is a field of data of T5-R (D1). Lemma 9.117.2, with $w = V$ and $\eta = z$, and part 1 for the type of $z$, shows that $V$ is a good first entry.

(3) We have $\nu(V) > 0$, and the residue polynomial of $T^2 + T - V$ is $T(T + 1)$. Hensel's lemma gives a root of positive value in $h(K_0(V))$, and it is the only root of positive value in $\mathbb{M}$. So it is $v$. Since $V = \varphi(v) \in K_0(v)$, $h(K_0(v)) = h(K_0(V))$, and Corollary 9.117.5, part 2, shows that $v$ is a good first entry. $\square$

**Remark 9.117.25 (on Theorem 9.117.24).**

1. For $F_*$ and a polynomial $\Theta$, Theorem 9.117.24 and Proposition 9.117.12 meet. Step 1 replaces the Newton bound (9.117.1) by the contraction lemma, and Steps 3 to 5 reduce to the proof of Proposition 9.117.12. For $\Theta = f(c\varphi(T))$ with $f$ as in Theorem 9.117.20, Theorem 9.117.24 gives the conclusion of Theorem 9.117.20, part 3, under (G) in place of $q\kappa > \nu(\varepsilon) - 1$. Neither threshold is claimed to be sharp. Theorem 9.117.17, part 2, is exact only for the route through Proposition 9.117.12.
2. The only input on $b$ is that $b \in B$ and $\nu(b) > 0$. The function $\Theta$ need not factor through $\varphi$.
3. So the good first entry $g$ stays good under every perturbation $b^{2^m}$ with $b \in B$ of positive value, for $m$ large. That $g$ itself is good follows from Lemma 9.117.2 with $w = g$ and $\eta = z$, by (D4), since $F' \subseteq h(U(z))$.

### Part J. Every step lies in cell 3

**Theorem 9.117.26 (every degree-two step lies in cell 3).** Let $(\vartheta^\circ, z)$ be a datum of Test 2 type in regime (b1), for example the datum of $F_*$ or Example 9.20.22. Let $c, \varepsilon \in K_0^\times$ with $\nu(\varepsilon) > \sqrt2$, put $X = ct_1$ and $g = \varepsilon t_2$, let $a \in E$ be arbitrary, and let $Y \in F'^h$ satisfy $Y^2 + Y = a + g$. Put $F = K_0(X, Y)$. Then:

1. $F' \subseteq F \subseteq F'^h$, $F^h = F'^h$, $\hat F = \hat F'$, and $\tau(F) = \tau(F')$. For $F' = F_*$, $\tau(F) = 2$.
2. $Y$ is transcendental over $E$ and has algebraic type over $E$. So $(x, X, Y)$ are data of T5-R in Setting S in the main case.
3. $F$ lies in cell 3, M($F$) holds, and $F$ is not in (O).
4. An explicit good pair generates $F$. In Case B it is $(Y + s, X)$ with $s$ as in Proposition 9.117.23. In Case A write $Y = Y_g + e_0$ with $e_0 \in h(E)$, choose $s \in E$ with $\nu(e_0 + s) > 0$, and put $u = Y + s$ and $\delta = e_0 + s$. If $\delta = 0$, the pair is $(u, X)$. If $\delta \ne 0$, put $a_1 = \varphi(\delta) \in E$ and $\eta_0 = \nu(a_1)$, choose $q = 2^m$ with $q\eta_0 \ge \nu(\varepsilon) + \Lambda_0$, and put
$$u_m = u + \sum_{i = 0}^{m - 1}a_1^{2^i}.$$
Then $(u_m, X)$ is a good pair that generates $F$.

There is no condition on the values of $a$, and $a$ may be any rational function of $X$.

Status: a result of this project. It is the main theorem of this section. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) We saw $F' \subseteq F \subseteq F'^h$ after the definition of the steps. So $F^h = F'^h$, and $\hat F = \hat F'$, because the henselization of a field of rank one lies in its completion (Theorem 4.2.11, part 3). By Lemma 9.8.2, part 1, $\operatorname{cl}(S)$ is closed and algebraically closed for each $S \subseteq \mathbb{M}$. So $F' \subseteq \operatorname{cl}(S)$ if and only if $F'^h \subseteq \operatorname{cl}(S)$, if and only if $F \subseteq \operatorname{cl}(S)$. Definition 9.8.1 gives $\tau(F) = \tau(F')$. For $F' = F_*$, Theorem 9.8.15, part 2, gives $\tau = 2$.

(2) This is the proof of Theorem 9.117.6, part 4. $F \supseteq F'$ has transcendence degree $2$ over $K_0$, so $Y$ is transcendental over $E$. Also $Y \in F'^h = h(E(g))$, and $g = \varphi(Y) - a \in E(Y)$. The element $g = \varepsilon t_2$ has algebraic type over $E$, by (D1) and the scaling argument of the proof of Corollary 9.117.8, part 1. If $Y$ were dense or of transcendental type over $E$, Theorem 9.4.10, parts A3 and B, with $H = F'^h$, the base $E$ and $\eta = Y$, would give the same for $g$, which is transcendental over $E$ and so does not lie in $h(E)$. This contradicts the trichotomy. So $Y$ has algebraic type over $E$. The field $F$ lies in $H$, so it is immediate over $K_0$ (D2). The element $X$ is transcendental over $K_0$, $\lambda_1 = \operatorname{dist}(X, K_0) = \nu(c) - 2 < \infty$ by Lemma 9.20.2, part 3, and $\lambda_2 = \operatorname{dist}(Y, E) < \infty$, because the algebraic type is not dense. So $(x, X, Y)$ are data of T5-R in Setting S in the main case (the text of Section 9.1 after the table of cells), and $F$ lies in cell 3 or in cell 4 (Proposition 9.20.5, part 4).

(3) and (4). By Proposition 9.117.22, part 3, the step is in Case A or in Case B. Case B is Proposition 9.117.23. Let the step be in Case A, with $Y = Y_g + e_0$. The element $s$ exists by (D6). Then $u = Y_g + e_0 + s = Y_g + \delta$, $\nu(\delta) > 0$ or $\delta = 0$, and
$$\varphi(u) = g + \varphi(\delta), \qquad \varphi(\delta) = \varphi(Y) + g + \varphi(s) = a + \varphi(s) \in E.$$

Let $\delta = 0$. Then $u = Y_g$. By (D4), $z$ has transcendental type over $U = K_0(g)$ and is not dense, and $F' \subseteq h(U(z))$, because $\vartheta^\circ = g/\varepsilon + z$ and $t_1 = \varphi(\vartheta^\circ)$. Lemma 9.117.2 with $w = g$ and $\eta = z$ shows that $g$ is a good first entry. Since $Y_g \in h(K_0(g))$ and $g = \varphi(Y_g) \in K_0(Y_g)$, Corollary 9.117.5, part 2, shows that $u = Y_g$ is a good first entry.

Let $\delta \ne 0$. Then $\eta_0 = \nu(\varphi(\delta)) = \nu(\delta) > 0$, because $\varphi(\delta) = \delta(\delta + 1)$. The map $\varphi$ is additive, and the sum telescopes:
$$\varphi(u_m) = g + a_1 + \sum_{i = 0}^{m - 1}\big(a_1^{2^{i+1}} + a_1^{2^i}\big) = g + a_1^q.$$
Since $a_1 \in E = K_0(t_1)$, $a_1 = H_1(t_1)$ for a rational function $H_1 \in K_0(T)$. Put $\Theta = H_1 \circ \varphi \in K_0(T)$. Then $b = \Theta(\vartheta^\circ) = a_1 \ne 0$, and $\nu(b) = \eta_0 > 0$. Also $\nu(u_m) \ge \min(\nu(Y_g), \nu(\delta), \eta_0) > 0$. Theorem 9.117.24, part 3, with $v = u_m$ shows that $u_m$ is a good first entry.

In both subcases the element $u_m$, or $u$, differs from $Y$ by an element of $E = K_0(X)$. So $K_0(u_m, X) = K_0(X, Y) = F$, and $u_m$ is a coordinate of $F$. Since $F^h = F'^h$, a good first entry of $F'$ is a good first entry of $F$. Proposition 9.117.3, part 1, shows that $(u_m, X)$ is a good pair, and it generates $F$. By Proposition 9.117.3, part 2, $F$ does not lie in cell 4, so it lies in cell 3 by part 2. The good pair $(u_m, X)$ with $x = (u_1, u_2)$ satisfies the hypothesis of Corollary 3.59.11: $X$ lies in the closure of $k(x, u_m)$ or is a limit of a pCs in $k(x, u_m)$ of transcendental type (Lemma 3.58.4). So M($F$) holds, as in the proof of Theorem 9.20.17, part 3. A field of (O) lies in cell 4 (Definition 9.10.15), so $F$ is not in (O). $\square$

**Corollary 9.117.27 (consequences).**

1. For $F' = F_*$, every degree-two step $F = K_0(X, Y)$ with $Y \in F_*^h$ and $\varphi(Y) - g \in E$ lies in cell 3, has $\tau(F) = 2$ and M, and is not in (O). This holds for every rational $a = \varphi(Y) - g$, including those with monomials of value at most $0$.
2. Let $(\vartheta^\circ, z)$ be in regime (b1), and let $\nu(X) > 0$. Then the step $Y^2 + Y = X^3 + g$ with $\nu(Y) > 0$ is in Case A, and $K_0(X, Y)$ lies in cell 3. For $F_*$ this gives Corollary 9.117.19 again. It also holds over Example 9.20.22.
3. Replacing $g$ by $g + e$ with $e \in E$ changes nothing: put $e$ into $a$. So Theorem 9.117.26 covers the first entries $\varepsilon t_2 + e$ with $\varepsilon \in K_0^\times$ and $e \in E$.

Status: a result of this project. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) This is Theorem 9.117.26 for the datum of $F_*$ (Example 9.20.21). (2) Since $\nu(X^3) > 0$, Hensel's lemma in $h(E)$ gives $e_0 \in h(E)$ with $\varphi(e_0) = X^3$ and $\nu(e_0) > 0$. Then $Y = Y_g + e_0$ is the root of positive value, $Y \in F'^h$, and the step is in Case A. Theorem 9.117.26 applies. (3) $\varphi(Y) = a + g + e = (a + e) + g$ with $a + e \in E$. $\square$

So Corollary 9.117.19 has two proofs. The proof through Theorem 9.117.17 gives the exact range of $m$ for the route of Proposition 9.117.12, and the proof through Theorem 9.117.26 works for every datum in regime (b1).

### Part K. Blocked twists in cell 3

In this part $F' = F_*$, $\vartheta^\circ = \vartheta'$, and $\nu(z) = 3 - \sqrt2$. Let $\Psi(T) = T + \sum_{j = 1}^d\psi_jT^{2^j}$ with $\psi_j \in \mathbb{F}_2$. Then $\Psi$ is additive, and $\Psi(T)^2 = \Psi(T^2)$, since the coefficients lie in $\mathbb{F}_2$. So $\Psi \circ \varphi = \varphi \circ \Psi$. Put $a = \Psi(X/c) = \Psi(t_1)$, and let $q = 2^m \ge 2$.

**Proposition 9.117.28 (naive twists can be blocked and can fail in cell 3).**

1. $Y = Y_g + \Psi(\vartheta') \in F_*^h$ solves $Y^2 + Y = a + g$. Also $\Psi(\vartheta') = \Psi(1)\vartheta' + e_0$ with $e_0 = \sum_j\psi_j\sum_{i < j}t_1^{2^i} \in E$. The step is in Case B if $\Psi(1) = 1$ and in Case A if $\Psi(1) = 0$.
2. The naive twist $u_m = Y + \sum_{i < m}a^{2^i}$ has $\varphi(u_m) = R(\vartheta') + \varepsilon z$ with $R(T) = \varepsilon T + \Psi(\varphi(T))^q \in K_0[T]$. Here $R' = \varepsilon$ and $\varrho(R) = r_1 = \nu(\varepsilon)/(q - 1) > 0$. So Lemma 9.117.11, part 3, with $\beta = \varepsilon$, blocks the route of Proposition 9.117.12 for every $m$.
3. If $(q - 1)\nu(z) > \nu(\varepsilon)$, then $t_2$ has algebraic type over $K_0(u_m)$, so $u_m$ is not a good first entry.
4. $Y + e_0$ is a good first entry. So $(Y + e_0, X)$ is a good pair that generates $F$, and $F$ lies in cell 3.

The simplest cases are $\Psi = T$, with $a = X/c$ of value $-2\sqrt2$ in Case B, and $\Psi = T^2 + T$, with $a = X^2/c^2 + X/c$ in Case A and $e_0 = t_1$.

Status: a result of this project. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) $\varphi(\Psi(\vartheta')) = \Psi(\varphi(\vartheta')) = \Psi(t_1) = a$, so $\varphi(Y) = g + a$. By induction on $j$, $(\vartheta')^{2^j} = \vartheta' + \sum_{i < j}t_1^{2^i}$: the case $j = 1$ is $(\vartheta')^2 = \vartheta' + t_1$, and squaring the identity for $j$ and using $(\vartheta')^2 = \vartheta' + t_1$ gives the identity for $j + 1$. Summing with the coefficients $\psi_j$ gives $\Psi(\vartheta') = \Psi(1)\vartheta' + e_0$. Proposition 9.117.22, part 3, gives the case.

(2) The sum telescopes as in the proof of Theorem 9.117.26: $\varphi(u_m) = g + a^q = \varepsilon\vartheta' + \varepsilon z + \Psi(\varphi(\vartheta'))^q$. The derivative of $\Psi(\varphi(T))^q$ vanishes, so $R' = \varepsilon$. By additivity, $R(\vartheta' + Z) - R(\vartheta') = \varepsilon Z + \Psi(\varphi(Z))^q$. Here $\Psi(\varphi(Z)) = Z + Z^2 + \sum_j\psi_j(Z^{2^{j+1}} + Z^{2^j})$ has its coefficients in $\mathbb{F}_2$ and the coefficient $1$ at $Z$. So $\Psi(\varphi(Z))^q$ has the coefficient $1$ at $Z^q$, no term of lower degree, and coefficients of value $0$ or $\infty$ at the higher powers. By (9.117.1), $\varrho(R) = \nu(\varepsilon)/(q - 1) = r_1 > 0 > -1$. Lemma 9.117.11, part 3, applies.

(3) The upper bound. By Lemma 9.117.10, part 1, the polynomial $P_R$ has a root $y_1$ with $\nu(y_1) = r_1$. Put $\vartheta'' = \vartheta' + y_1$. Then $R(\vartheta'') = R(\vartheta')$, and $\nu(\vartheta'' - \vartheta') = r_1 \ge -1$. The proof of Lemma 9.117.11, part 2, uses only these two facts about $\vartheta''$. It gives a valued isomorphism $\sigma : K_0(\vartheta', z) \to K_0(\vartheta'', z)$ with $\sigma(\vartheta') = \vartheta''$, $\sigma(z) = z$ and $\sigma(V) = V$ for $V = \varphi(u_m)$. Since $F_*^h = h(K_0(\vartheta', z))$ (S6), the universal property of the henselization (fact (a) of Section 3.45) extends $\sigma$ to an embedding $\tilde\sigma : F_*^h \to \mathbb{M}$ that respects the valuations. We show $\tilde\sigma(u_m) = u_m$.

- $\tilde\sigma(t_1) = \varphi(\vartheta'') = t_1 + \varphi(y_1)$. So $\tilde\sigma(a) = a + \Psi(\varphi(y_1))$ and $\tilde\sigma(\Psi(\vartheta')) = \Psi(\vartheta') + \Psi(y_1)$.
- $\tilde\sigma(Y_g)$ is the root of positive value of $\varphi(T) = \tilde\sigma(g) = g + \varepsilon y_1$. Since $\nu(\varepsilon y_1) > 0$, this root is $Y_g + Y_1$, where $Y_1$ is the root of positive value of $\varphi(T) = \varepsilon y_1$.
- So $d = \tilde\sigma(u_m) - u_m = Y_1 + \Psi(y_1) + \sum_{i < m}\Psi(\varphi(y_1))^{2^i}$. Each term has a positive value, so $\nu(d) > 0$. By additivity and $\varphi \circ \Psi = \Psi \circ \varphi$,
$$\varphi(d) = \varepsilon y_1 + \Psi(\varphi(y_1)) + \big(\Psi(\varphi(y_1))^q + \Psi(\varphi(y_1))\big) = \varepsilon y_1 + \Psi(\varphi(y_1))^q = 0,$$
because $y_1$ is a root of $\varepsilon Z + \Psi(\varphi(Z))^q$. So $d \in \{0, 1\}$, and $\nu(d) > 0$ gives $d = 0$.

So $\tilde\sigma$ fixes $K_0(u_m, z)$ pointwise. For $a' \in K_0(u_m, z)$, $\nu(\vartheta' - a') = \nu(\tilde\sigma(\vartheta' - a')) = \nu(\vartheta'' - a')$, so $\nu(\vartheta' - a') \le \nu(\vartheta' - \vartheta'') = r_1$. For $a' \in K_0(u_m)$, $t_2 - a' = \vartheta' - (a' - z)$ with $a' - z \in K_0(u_m, z)$. So $\operatorname{dist}(t_2, K_0(u_m)) \le r_1$.

The lower bound. The polynomial $\varepsilon z + \varepsilon Z + \Psi(\varphi(Z))^q$ has the constant term $\varepsilon z$ and the coefficient $\varepsilon$ at $Z$. By Lemma 9.117.10, part 2, it has a root $y^*$ with $\nu(y^*) \ge \nu(z) > 0$. Put $T^* = \vartheta' + y^*$. Then $R(T^*) = R(\vartheta') + \varepsilon y^* + \Psi(\varphi(y^*))^q = R(\vartheta') + \varepsilon z = V$. So $T^*$ is algebraic over $K_0(V) \subseteq K_0(u_m)$. Also $T^* - t_2 = y^* + z = \Psi(\varphi(y^*))^q/\varepsilon$, and $\nu(\Psi(\varphi(y^*))) = \nu(y^*)$, so $\nu(T^* - t_2) \ge q\nu(z) - \nu(\varepsilon)$.

Transcendence. If $t_2$ were algebraic over $K_0(u_m)$, then so would be $\Psi(t_1)^q = \varphi(u_m) + \varepsilon t_2$, and so $t_1$ and $F_*$. This contradicts the transcendence degree $2$ of $F_*$.

Conclusion. The hypothesis $(q - 1)\nu(z) > \nu(\varepsilon)$ gives $r_1 < \nu(z) < q\nu(z) - \nu(\varepsilon)$. So $\nu(t_2 - T^*) > \operatorname{dist}(t_2, K_0(u_m))$ with $T^* \in K_0(u_m)^{ac}$, and Lemma 9.117.4, part 1, gives the algebraic type. Since $t_2 \in F_*^h$, $u_m$ is not a good first entry.

(4) In Case B, $Y + e_0 = Y_g + \vartheta'$. This is the element $Y + s$ of Proposition 9.117.23 with $s = e_0 \in E$, so it is a good first entry, and $(Y + e_0, X)$ is a good pair. In Case A, $Y + e_0 = Y_g$, which is a good first entry by the proof of Theorem 9.117.26. In both cases $K_0(Y + e_0, X) = F$, and Proposition 9.117.3 gives the good pair and cell 3. $\square$

**Example 9.117.29 (bad twists, cell 3).** Take $\varepsilon = u_1^2$, so $\nu(\varepsilon) = 2 > \sqrt2$, and $\Psi = T$. For $q \ge 4$, $(q - 1)(3 - \sqrt2) \ge 3(3 - \sqrt2) \approx 4.76 > 2$, so the naive twist $u_m$ is not a good first entry for each $m \ge 2$. For $q = 2$ the route is blocked, since $\varrho(R) = 2$, but Proposition 9.117.28 does not decide whether $u_1$ is good, because $3 - \sqrt2 < 2$. Blocking alone does not show that an element fails. The field $F$ lies in cell 3 by Proposition 9.117.28, part 4.

So "every twist is blocked" does not imply cell 4. The naive twists depend on the choice of $Y$ among its translates by $E$. When $a$ has a part $\varphi(e_0)$ or $t_1$ of negative value, the right coordinate first removes this part with an element of $E$, and only then twists. Where a naive twist fails, the added term $\Psi(t_1)^q$ has the value $-2\sqrt2 \cdot 2^dq$, where $d$ is the largest $j$ with $\psi_j = 1$ ($d = 0$ for $\Psi = T$). This value is far below $\nu(g)$, so the added term is not a small perturbation of $g$.

Status: a result of this project. The numbers are direct computations.

This statement is not in Lean.

### Part L. Data of Hahn type

We now take the setting of Section 9.33, Part G, with $p = 2$: $\Gamma_0 \subseteq \mathbb{R}$ is free of rank $r \ge 2$, $K_0 = k(u^{g_1}, \dots, u^{g_r})$, $Y_H = \sum_nc_nu^{-\delta_n}$ with $\delta_n$ decreasing to $0$ and $c_n \in k^\times$, and $Y_{\le N} \in K_0$ are its partial sums, with $\nu(Y_H - Y_{\le N}) = -\delta_{N+1}$ increasing to $0$. Let $(Y_H, z)$ be a datum of Hahn type (Definition 9.33.45), with $B$, $t_1$, $t_2$, $E$, $U$ and $F'$ as there. Every field here has rank one, because $\Gamma_0 \subseteq \mathbb{R}$.

**Theorem 9.117.30 (data of Hahn type).** Let $(Y_H, z)$ be a datum of Hahn type in regime (b1), and put $\Lambda_0 = \operatorname{dist}(z, B)$. Let $c, \varepsilon \in K_0^\times$ with $\nu(\varepsilon t_2) > 0$, put $X = ct_1$ and $g = \varepsilon t_2$, let $a \in E$, and let $Y \in F'^h$ satisfy $Y^2 + Y = a + g$. Then Propositions 9.117.22 and 9.117.23 and Theorem 9.117.24 hold word for word, with $Y_H$ in place of $\vartheta^\circ$ and these replacements:

- (D1) by Lemma 9.33.46, part 2, and Lemma 9.33.47, parts 2 and 3: $\nu(Y_H - a') < 0$ for $a' \in K_+^{ac}$ and for $a' \in E$, and $t_2$ has algebraic type over $E$;
- (D2) by Lemma 9.33.46, parts 4 and 5, and (D4) by Theorem 9.33.52;
- Lemma 9.20.2, parts 1 and 6, by Lemma 9.33.46, parts 1 and 6;
- Lemma 9.20.4 by Lemma 9.33.48, and Lemma 9.117.21, part 1, by Lemma 9.117.21, part 2. So every bound $-1$ becomes $0$, and every term $+1$ in the estimates disappears;
- $c'_N$ by $Y_{\le N}$, and $\gamma_N$ by $-\delta_{N+1}$;
- Theorem 9.20.15 by Theorem 9.33.51, and Theorem 9.20.17 by Theorem 9.33.52.

The hypothesis (G) stays $q\eta_0 \ge \nu(\varepsilon) + \Lambda_0$. Theorem 9.117.26, parts 2, 3 and 4, also holds: $F = K_0(X, Y)$ lies in cell 3, M($F$) holds, and $F$ is not in (O). We make no claim on $\tau(F)$.

Status: a result of this project. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* We go through the places where a number or a citation changes.

- Proposition 9.117.22, part 1: if $Y_H \in h(E)$, density (D6) gives $c'' \in E$ with $\nu(Y_H - c'') > 0$, against Lemma 9.33.47, part 2. The rest of Proposition 9.117.22 uses only Theorem 9.4.10, part A, and (D6), and these hold for every field of rank one.
- Proposition 9.117.23: $z' \in F'^h \subseteq H$, $\nu(z') > 0$, and $z' \notin h(B)$, as before. So $(Y_H, z')$ is a datum of Hahn type in regime (b1) with the field $F$, by Theorem 9.4.10, part A3, and Theorem 9.33.52, part 3, gives the good pair.
- Lemma 9.117.21, part 2, is the contraction at a moved point with the threshold $0$.
- Step 1: for $y \ne 0$ with $\nu(y) \ge 0$, $\nu(D) > \eta_0 + \nu(y)$. So $R(Y_H + y) = R(Y_H)$ would give $\nu(\varepsilon) > q\eta_0 + (q - 1)\nu(y) \ge q\eta_0$, against (G). So every other root $\vartheta''$ of $R(T) = R(Y_H)$ has $\nu(\vartheta'' - Y_H) < 0$.
- Step 2: choose $N_0$ with $-\delta_{N_0+1}$ larger than the finitely many values $\nu(\vartheta'' - Y_H) < 0$, and use $Y_{\le N_0} \in K_0$ in Krasner's lemma.
- Step 3: $\nu(\Phi(y) - \Phi(y')) > q\eta_0 - \nu(\varepsilon) + q\nu(y - y') \ge \Lambda_0 + q\nu(y - y') \ge \nu(y - y') + \Lambda_0$, and $\nu(\Phi(y) - \Delta) > \Lambda_0 + q\nu(y) > \ell_1$. The gain $\Lambda_0 > 0$ is uniform.
- Step 4: in 4.2, $\sigma_0$ comes from Lemma 9.33.46, part 1, and Lemma 3.58.3, part 3, since $\nu(y_1) > 0 > -\delta_{N+1}$. In 4.3, Lemma 9.33.48 gives $\nu(R_\rho(Y_H + y_1) - R_\rho(Y_H)) > \nu(z) + \ell_1 > \Lambda_0$, as in Step 3 of the proof of Theorem 9.33.51. In 4.5, $V \in H$, so its coefficients lie in $k$. Lemma 9.20.14 and Lemma 9.9.1 do not use the rank (Steps 0 and 5 of the proof of Theorem 9.33.51). In 4.6, Lemma 9.33.46, part 6, replaces Lemma 9.20.2, part 6.
- Step 5: $x_0 = \nu(z)$, since $q\eta_0 - \nu(\varepsilon) \ge \Lambda_0 > \nu(z)$. The recursion gives $y_j \ge \min(\gamma'_\rho, \nu(z) + x_j)$, and the twist term has a value larger than $q(\eta_0 + x_j) - \nu(\varepsilon) \ge \Lambda_0$. So $x_{j+1} \ge \min(\gamma'_\rho, \nu(z) + x_j)$, and $x_j$ reaches $\gamma'_\rho$, since $\nu(z) > 0$.
- Lemma 9.117.2, Proposition 9.117.3, Lemma 9.117.4 and Corollary 9.117.5 use only the trichotomy, Theorem 9.4.10 and Proposition 9.20.6. These hold for every field of data of T5-R of rank one. Corollary 3.59.11 is used with $m = r$, as in the proof of Theorem 9.33.52, part 3. A field of (O) lies in cell 4 (Definition 9.10.15).
- Theorem 9.117.26, part 2: $t_2$ has algebraic type over $E$ by Lemma 9.33.47, part 3, and $\lambda_1 = \operatorname{dist}(X, K_0) < \infty$ by Lemma 9.33.46, part 3. The rest of the proof is unchanged. $\square$

So every degree-two step of this shape over a datum of Hahn type in regime (b1) lies in cell 3 and has M. This covers, for example, every datum of Hahn type over the bases of Corollary 9.33.54.

**Question 9.117.31 (perturbations that involve $z$).** Let $(\vartheta^\circ, z)$ be a datum of Test 2 type in regime (b1), let $g = \varepsilon t_2$ with $\nu(g) > 0$, and let $b \in F'^h \setminus B$ with $\nu(b) > 0$. Is $g + b^{2^m}$ a good first entry of $F'$ for all large $m$? The case of interest is $b \notin h(B)$, so that $b$ involves $z$.

Status: open.

This statement is not in Lean.

Theorem 9.117.24 answers the question for $b \in B$. For the steps of Theorem 9.117.26 the general form is not needed: by Proposition 9.117.22 the perturbation is always $a_1 = \varphi(\delta) \in E \subseteq B$. For $b \notin h(B)$, the fixed point of Step 3 of the proof of Theorem 9.117.24 would need a contraction lemma in the variable $z$ at the point $z$ over $B$, and Steps 4.3 and 5 would change. A perturbation $g + b$ with $\nu(b)$ close to $\nu(g)$ or below it can fail: in the range of Theorem 9.117.15, part 2, $\omega = g + X^3$ fails, and there $\nu(X^3) - \nu(g) = \nu(\mu) - 5\sqrt2 \le 1 - \sqrt2 < 0$.

### What stays open

1. Question 9.8.26 itself: does some field with $\tau = 2$ lie in cell 4? No degree-two step of Theorem 9.117.26 or Theorem 9.117.30 is an example.
2. Steps with $Y \notin K'^h$. Then $[F^h : K'^h] = 2$, and Proposition 9.117.22 does not apply. Theorem 9.117.6 assumes $Y \in K'^h$, so these steps lie outside it.
3. Other generator pairs. Theorem 9.117.6 allows any generators $(a, b)$ of $K'$ with the stated types. Theorem 9.117.26 covers $a \in K_0^\times t_2 + E$ and $b \in K_0^\times t_1$. Other pairs, for example $a = t_2 + e$ with $e \in F' \setminus E$, or $b \notin K_0(t_1)$, need a form of Theorem 9.117.24 for an element $V$ that is not of the form $R(\vartheta^\circ) + \varepsilon z$.
4. Other fields $K'$. Data of Theorem 9.117.6 that are neither of Test 2 type nor of Hahn type. The proof needs three inputs for the base element: a pCs of transcendental type over $K_+$ with terms in $K_0$, a contraction lemma with a threshold below which the base element is far from $K_+^{ac}$, and coefficients in $k$. Remark 9.20.16 names the same three.
5. Regime (A): data with $z$ of algebraic type over $B$, and steps over them. These are the remaining candidates of Section 9.20 for cell 4.
6. Question 9.117.31, for perturbations $b$ that involve $z$.
7. The case $\nu(\mu) = 4\sqrt2$ with $a_1 \ge 1$ of Theorem 9.117.15, part 3, for the coordinate $Y$. It does not affect the cell of $F_{ell}$.
8. An outside reading of Lemma 9.117.11, Proposition 9.117.12 and Theorem 9.117.24, and the Lean form of this section.

### Exercises

1. Check the identity (9.117.2). *Hint:* in characteristic $2$, $(t_1 + s)^3 = t_1^3 + t_1^2s + t_1s^2 + s^3$, since the binomial coefficients $1, 3, 3, 1$ are odd.
2. Check that $\varphi\big(\sum_{i < m}b^{2^i}\big) = b^{2^m} + b$ for each $b$ in a field of characteristic $2$. *Hint:* $\varphi$ is additive, and the sum telescopes.
3. Let $L \supseteq K_0$, let $y$ be transcendental over $L$, and let $\kappa \in K_0^\times$. Show that $\kappa y$ has the same type over $L$ as $y$. *Hint:* the proof of Corollary 9.117.8, part 1.
4. Let $p = 3$ and $g \notin k$. Find a singular point of $Y^2 + Y = X^3 + g$ over $K_0(g)^{ac}$. *Hint:* $Y = 1$ and $X^3 = 2 - g$.
5. In Example 9.117.18, show that $\varrho(R) = (16\sqrt2 - 26)/7$ for $q = 4$, and that it is larger than $-1$. *Hint:* compare the six quotients of the proof of Theorem 9.117.17, part 2. The inequality is $16\sqrt2 > 19$, that is, $512 > 361$.
6. Show that $\Psi(T)^2 = \Psi(T^2)$ for $\Psi \in \mathbb{F}_2[T]$, and deduce $\Psi \circ \varphi = \varphi \circ \Psi$ for an additive $\Psi$ with coefficients in $\mathbb{F}_2$.
7. In Proposition 9.117.22, let $a = \varphi(t_1) + t_1$. Decide the case of the step, and find $e_0$. *Hint:* $\varphi(t_1) + t_1 = t_1^2$, and $e_0 = t_1$ with $f = 1$.
8. Show that Lemma 9.117.10, part 1, fails without $b_0 \ne 0$, and explain why the root radius uses $P_R$ in place of $R(\vartheta' + Z) - R(\vartheta')$.

### What this section does not prove

1. It does not answer Question 9.8.26.
2. It does not treat steps with $Y \notin K'^h$, other generator pairs, fields $K'$ that are neither of Test 2 type nor of Hahn type, or data in regime (A).
3. It does not show that $Y$ fails or is good in the case $\nu(\mu) = 4\sqrt2$ with $a_1 \ge 1$.
4. It does not show that $u_1$ fails in Example 9.117.29, or that $u_m$ fails for small $m$ in Example 9.117.18. Blocking closes one route only.
5. It does not prove Question 9.117.31.
6. It does not compute $\tau$ for the steps over data of Hahn type.
7. It does not formalize any statement in Lean.

### The next step

The degree-two Artin-Schreier steps inside $F'^h$ over the known data in regime (b1) are now closed: none gives cell 4. The remaining candidates for Question 9.8.26 of this kind are steps over data in regime (A), steps over a field $K'$ with a different generator pair, and steps with $Y \notin K'^h$. For a different generator pair, the first test is $a = t_2 + e$ with $e \in U \setminus K_0$, for example $e = \kappa t_2^2$ with $\kappa \in K_0$. Then $V = \varepsilon t_2 + \varepsilon e + b^q$, and Step 1 of the proof of Theorem 9.117.24 needs a contraction lemma in the variable $t_2$. Theorem 9.20.17, part 1, may supply it through the distance of $z$ to $U$.

### Status

- Definition 9.117.1, Lemma 9.117.2, Proposition 9.117.3, Lemma 9.117.4, Corollary 9.117.5, Theorem 9.117.6, Corollary 9.117.8, Proposition 9.117.9, Lemma 9.117.11, Proposition 9.117.12, Lemma 9.117.14, Theorem 9.117.15, parts 1 and 2, Theorem 9.117.17, Example 9.117.18, Corollary 9.117.19, Theorem 9.117.20, Lemma 9.117.21, Propositions 9.117.22 and 9.117.23, Theorem 9.117.24, Theorem 9.117.26, Corollary 9.117.27, Proposition 9.117.28, Example 9.117.29 and Theorem 9.117.30 are results of this project. Lemma 9.117.10 is a standard fact with a complete proof here.
- Theorem 9.117.26 is the main theorem. Theorem 9.117.30 transfers it to data of Hahn type for the cell and for M, with no claim on $\tau$.
- Lemma 9.117.2 is Proposition 9.108.2 with any element of $F^h$ in place of $t_1$ or $t_2$. Proposition 9.117.3 is Proposition 9.20.6 in terms of coordinates.
- Proposition 9.117.12 extends only the case $F_*$ of Theorem 9.20.15. Theorem 9.117.24 extends it to every datum in regime (b1). Its threshold (G) is not claimed to be sharp.
- Krasner's lemma (Theorem 4.2.9) is used in Lemma 9.117.11, part 1, and in Step 2 of the proof of Theorem 9.117.24. The universal property of the henselization (fact (a) of Section 3.45) is used in Lemma 9.117.11, part 3, and in Proposition 9.117.28, part 3.
- Theorem 9.117.15, part 3, and Question 9.117.31 are open. Question 9.8.26 stays open.
- Relativity: the results of Parts C to L are relative to Sections 9.8, 9.9, 9.18, 9.20 and 9.33, in particular to Lemma 9.8.14, Corollary 9.18.2, Lemmas 9.20.2, 9.20.3, 9.20.4 and 9.20.14, Theorems 9.20.15 and 9.20.17 (through their method), Lemma 9.9.1, and Lemmas 9.33.46 to 9.33.48 and Theorems 9.33.51 and 9.33.52. Theorem 9.117.6, part 5, is relative to Corollary 9.60.7, part 1.
- No proof uses (LOC), (LOC*), Proposition 9.55.7, part 2, Remark 9.86.16, or any statement that Section 9.104 refutes.
- Lean: not formalized. No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The candidate $F_{ell}$ hides the good first entry $g$ of $F_*$: by Theorem 9.117.6, part 3, no element that is algebraic over $K_0(g)$ is a coordinate. The twist of Theorem 9.117.17 brings a good first entry back among the coordinates. It replaces the defect term $X^3$ by $X^{3 \cdot 2^m}$, which is small. In $F_*$ the twist also kills the derivative of the defect term, since $R' = \varepsilon$, and the Newton polygon then pushes every other root of $R(T) - R(\vartheta')$ below the breadth $-1$ of $\vartheta'$ over $K_0$. Krasner's lemma then puts $\vartheta'$ into the henselization, and the perturbation of Theorem 9.20.15 does the rest. For a general datum in regime (b1), the classification of Proposition 9.117.22 reduces every step inside $F'^h$ to a twist by an element of $E$, and Theorem 9.117.24 replaces the Newton polygon by the contraction lemma (Lemma 9.20.4). A naive twist can still fail, as Proposition 9.117.28 shows, but the right coordinate first removes the part of negative value with an element of $E$.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the Hahn fields $\mathbb{M}$ and $\mathbb{M}_+$ are algebraically closed, and $H$ is maximally complete, through the Setting of Section 9.20 and Lemma 9.9.1, part 1.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: the universal property of the henselization, through fact (a) of Section 3.45, in Lemma 9.117.11, part 3, Theorem 9.117.6, part 1, and Proposition 9.117.28, part 3; Krasner's lemma, through Theorem 4.2.9, in Lemma 9.117.11, part 1, and Step 2 of the proof of Theorem 9.117.24.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Hensel's lemma for a simple root of the residue polynomial, in Theorem 9.117.6, Proposition 9.117.9, Theorems 9.117.17, 9.117.20, 9.117.24 and 9.117.26, and Corollary 9.117.27.
- [Har] R. Hartshorne, Algebraic Geometry, Graduate Texts in Mathematics 52, Springer, 1977. Used: Chapter I, Exercise 7.2, the genus of a smooth plane curve of degree $d$ is $(d - 1)(d - 2)/2$, and the projective line has genus $0$, in Theorem 9.117.6, part 3.
- [Sil09] J. H. Silverman, The Arithmetic of Elliptic Curves, second edition, Graduate Texts in Mathematics 106, Springer, 2009. Used: Section III.1, the discriminant and the $j$-invariant of a Weierstrass cubic, in Theorem 9.117.6, part 3.

Cross-references: Section 3.45 (fact (a)), Section 3.52 (Lemma 3.52.1), Section 3.58 (Lemmas 3.58.3 and 3.58.4), Section 3.59 (Corollary 3.59.11), Section 4.2 (Theorems 4.2.9 and 4.2.11), Section 9.1 (Definition 9.1.1, the four cells), Section 9.4 (the trichotomy, Theorem 9.4.10), Section 9.6 (Lemma 9.6.1), Section 9.8 (Definition 9.8.1, Lemma 9.8.2, Lemma 9.8.14, Theorem 9.8.15, Question 9.8.26), Section 9.9 (Lemma 9.9.1), Section 9.10 (Definition 9.10.15), Section 9.18 (Corollary 9.18.2), Section 9.20 (Definition 9.20.1, Lemmas 9.20.2, 9.20.3, 9.20.4 and 9.20.14, Propositions 9.20.5 and 9.20.6, Theorems 9.20.15 and 9.20.17, Remark 9.20.16, Examples 9.20.21 and 9.20.22), Section 9.24 (Lemma 9.24.15, Definition 9.24.17), Section 9.33 (Definition 9.33.45, Lemmas 9.33.46 to 9.33.48, Theorems 9.33.51 and 9.33.52, Corollary 9.33.54), Section 9.60 (Corollary 9.60.7), Section 9.108 (Proposition 9.108.2).
