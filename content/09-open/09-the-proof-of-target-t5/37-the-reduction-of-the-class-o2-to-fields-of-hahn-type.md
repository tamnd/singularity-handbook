---
title: "The reduction of the class (O2) to fields of Hahn type"
nodes: []
sources: [Ax70, EP, Kap42, Kuh10, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The reduction of the class (O2) to fields of Hahn type

Sections 9.20, 9.23 and 9.33 studied fields of a special shape. A series $Y = \sum_nc_nu^{-\delta_n}$ in a Hahn field, with exponents that decrease to $0$, gives a base $B = K_0(Y)$, and an element $z$ of positive value gives the field $F = K_0(\varphi(Y), Y + z)$ with $\varphi(X) = X^p - X$. Section 9.33 calls $(Y, z)$ a datum of Hahn type (Definition 9.33.45). Section 9.34 continues this study with the Frobenius exchange. A natural worry is that this is only a family of test cases, and that a field of (O2) could have a quite different shape. This section shows that the worry is unfounded. Up to two explicit differences, every field of (O2) is a field of Hahn type.

The main result is Theorem 9.37.7. Let $F$ lie in (O2). Then a valued isomorphism over $K_0$ carries $F$ onto a field $F^\sharp = K_0(Y, z)$ inside the divisible Hahn field $\mathbb{M}_\Gamma$, where $Y = \sum_nc_nu^{e_n}$ is the canonical series of a generator of $E$ (Theorem 9.37.2) and $z$ has positive value. The field $F^\flat = K_0(\varphi(Y), Y + z)$ lies in (O2) too. The proof has two steps. The first step is a common coordinate lemma: two fields with the same henselization and a common generator have M together (Lemma 9.37.4). The second step is an Artin-Schreier descent. It uses the valued automorphism $Y \mapsto Y + 1$ of $K_0(Y)$, and it shows that $F^\flat$ and $F^\sharp$ have the same henselization (Theorem 9.37.5). The two differences from Definition 9.33.45 are these. The exponents $e_n$ increase to a real number $\lambda \le 0$ whose class modulo $\Gamma$ is the class of $\lambda_1$ (Proposition 9.37.3), and $z$ lies in $\mathbb{M}_\Gamma$, not in $H$. So (O2) is empty if and only if M holds for the fields $F^\flat$ of all generalized Hahn data with $\tau = 2$ in regime (A).

The rest of the section uses this language. Every field $F^\flat$ has a gap on side 1, so statement (b) of Corollary 9.19.6 is a statement on the fields $F^\sharp$, and under FIN it reduces to one explicit property (G2) (Proposition 9.37.10). The Frobenius exchange of Section 9.34 extends to $p^e$-th roots, with an exact list of three good pairs (Theorem 9.37.12). The sharp fields of this exchange lie in cell 3 (Proposition 9.37.13). Example 9.37.15 shows that condition (b) of the exchange depends on the decomposition $z = b + w$ and not only on the field. Last, the condition (NR) of Section 9.34 holds for every base with one recurring class $0$ (Theorem 9.37.16). So regime (A) has members over every such base (Corollary 9.37.17).

The section does not prove that (O2) is empty, and it does not find a field of (O2). It does not prove FIN or statement (b) of Corollary 9.19.6.

### Setting

Let $p$ be a prime, and let $k$ be an algebraically closed field of characteristic $p$. Let $(F, \nu, x, t_1, t_2)$ be data of Target T5 (Definition 9.1.1), with $x = (x_1, \dots, x_m)$, $K_0 = k(x)$, $\gamma_i = \nu(x_i)$ and $\Gamma = \bigoplus_i\mathbb{Z}\gamma_i$. Put $E = K_0(t_1)$ and $U = K_0(t_2)$, $\lambda_1 = \sup\nu(t_1 - K_0)$ and $\lambda_2 = \sup\nu(t_2 - E)$. The data are data of T5-R if $\lambda_2 < \infty$ (Definition 9.1.4). By Lemma 9.1.2, every field between $K_0$ and $F^h$ is immediate over $K_0$, with value group $\Gamma$ and residue field $k$. The cells 1 to 4 and good pairs are as in Section 9.1. The class (O) is that of Definition 9.10.15, and (O2), (O1-K) and (O1-W) are the classes of Theorem 9.11.17. So (O2) is the class of the fields of (O) with $\tau(F) = 2$. Here $\tau$ is the topological transcendence degree of Definition 9.8.1, and $\operatorname{cl}(S)$ is the closure of $K_0(S)^{ac}$ in a big field (Lemma 9.8.2). For an element $y$ and a field $L$ in a valued field we write $\operatorname{dist}(y, L) = \sup\nu(y - L)$. We write $\varphi(X) = X^p - X$. In characteristic $p$ the map $\varphi$ is additive, and $\nu(\varphi(y)) = p\nu(y)$ whenever $\nu(y) < 0$.

Hahn fields. As in Section 9.23 we use Hahn fields, but we call the variable $u$, as in Section 9.33, since $t_1$ and $t_2$ are already in use. Put $H = k((u^\Gamma))$ and $\mathbb{M}_\Gamma = k((u^{\mathbb{Q}\Gamma}))$, with the valuation given by the least exponent. The field $\mathbb{M}_\Gamma$ is algebraically closed. The *monomial embedding* sends $x_i$ to $u^{\gamma_i}$, and it embeds $K_0$ into $H$ as a valued field. We identify $K_0$ with its image. By Theorem 9.23.1, $F^h$ and its completion have valued embeddings into $\mathbb{M}_\Gamma$ over $K_0$. By Lemma 9.8.2, part 2, closures and distances of elements of $\hat F$ do not depend on the big field, so we may compute them in $\mathbb{M}_\Gamma$. For a subfield $L$ of $\mathbb{M}_\Gamma$, $h(L)$ is its henselization in $\mathbb{M}_\Gamma$ and $L^{ac}$ is its algebraic closure in $\mathbb{M}_\Gamma$. An element of $K_0$ has only finitely many support points below each real bound. This is Lemma 9.21.18. That lemma is stated for $k(u_1, u_2)$, but its proof holds for every $m$, since a nonzero element of $K_0$ is a monomial times a quotient of two polynomials with nonzero constant term (compare Lemma 9.23.16, part 1).

Facts on pseudo Cauchy sequences. Pseudo Cauchy sequences (pCs), their limits, and the transcendental and algebraic approximation types are as in Definition 3.58.2 and Lemma 3.58.4. We use these facts of Kaplansky [Kap42], in the form of the Setting of Part A of Section 9.23.

- (K3) Let $(a_n)$ be a pCs in $K$ of transcendental type with no limit in $K$. Then each limit $s$ is transcendental over $K$, and for each limit $s'$ in a valued extension, $s \mapsto s'$ gives a valued isomorphism $K(s) \to K(s')$ over $K$.
- (K4) Let $(a_n)$ be a pCs in $K$ of algebraic type with no limit in $K$. Then $K$ has a proper immediate algebraic extension.
- (D) The henselization $K_0^h$ is algebraically maximal: it has no proper immediate algebraic extension. This is Kuhlmann's generalized stability theorem [Kuh10, Theorem 1.1], as explained in (D) of Section 9.23.
- (H) The henselization $h(B)$ embeds uniquely over $B$, as a valued field, into each henselian valued extension of $B$.

A henselization of rank one lies in the completion (Lemma 3.57.1, part 1).

The two sides. For a field $B$ with $K_0 \subseteq B \subseteq F^h$ we put $N(B) = h(B)$ and $A(B) = B^{ac} \cap F^h$, as in Section 9.19. FIN at $B$ means $[A(B) : N(B)] < \infty$. A gap on side 1 means $A(E) \ne N(E)$, and a gap on side 2 means $A(U) \ne N(U)$.

Material of Section 9.33. There $\Gamma_0$ is free of rank $r \ge 2$, $K_0 = k(u^{g_1}, \dots, u^{g_r})$, and $Y = \sum_nc_nu^{-\delta_n}$ with $c_n \in k^\times$ and $\delta_n \in \Gamma_0$ decreasing strictly to $0$. The base is $B = K_0(Y)$, and $L = h(B)$. A class of $\Gamma_0/p\Gamma_0$ is *recurring* if it contains $\delta_n$ for infinitely many $n$, and $R$ is the set of recurring classes. A *datum of Hahn type* is a pair $(Y, z)$ with $z \in H$, $\nu(z) > 0$ and $z$ transcendental over $B$, and its field is $F = K_0(\varphi(Y), Y + z)$ (Definition 9.33.45). An element $z$ is a *member of regime (A)* for $B$ if it is transcendental over $B$, of algebraic type over $B$, and not dense over $B$ (Definition 9.33.39, which is Definition 9.20.1 for $B$).

Material of Section 9.34. Section 9.34 proves the *Frobenius exchange*. Let $(Y, z)$ be a datum of Hahn type, and let $Z \in H$, $a_0, \mu \in K_0^\times$ and $a_1 \in K_0$ with $Z^p = a_0Y + a_1$. Put $w = z - \mu Z$ and $\Lambda^* = \operatorname{dist}(\mu Z, K_0)$. Consider the conditions

- (a) $\nu(w) \ge \Lambda^*$;
- (b) $\nu(\mu Z - a) < \Lambda^*$ for every $a \in K_0(w)^{ac}$.

Then $K_0(Y, z) = K_0(z, w^p)$, and under (a) and (b), $z$ has transcendental type over $K_0(w^p)$, so M holds. Theorem 9.37.12 below contains this statement and gives a complete proof of it. Section 9.34 also uses the condition

- (NR) for every $D \ge 1$ there are infinitely many $n$ such that $\delta_n/p$ is not a sum of between $1$ and $D$ terms of the sequence $(\delta_m)$, with repetition allowed,

and it asks the following question: over a base with one recurring class $\rho_0 \ne 0$ and $Z = W_{\rho_0}$, is every $b \in B^{ac}$ with $\operatorname{dist}(b, h(B))$ finite and not attained of the form $b = \beta(Z) + c$, with $\beta$ a Moebius transformation over $K_0$ and $c$ in the completion of $h(B)$? We call it *the question of Section 9.34*.

We use these results of other sections by number.

- Lemma 3.45.8, Definition 3.45.3, Lemma 3.57.1, Definition 3.58.2, Lemma 3.58.4 and Corollary 3.59.11.
- Theorem 4.2.9 (Krasner's lemma).
- Definitions 9.1.1 and 9.1.4, Lemma 9.1.2, Proposition 9.2.1, Lemma 9.2.2, Theorem 9.3.3, Lemmas 9.4.1 and 9.4.7, Theorem 9.4.6 and Lemma 9.6.1.
- Definition 9.8.1, Lemma 9.8.2, Theorem 9.8.4, Lemma 9.8.5, Lemma 9.8.13 and Question 9.8.26.
- Definition 9.10.15, Theorem 9.10.16, Lemma 9.11.8, Theorem 9.11.10 and Theorem 9.11.17.
- Remarks 9.19.1 and 9.19.2, Proposition 9.19.3 and Corollary 9.19.6.
- Propositions 9.20.5 and 9.20.6, and Lemma 9.21.18.
- Theorem 9.23.1, Propositions 9.23.10 and 9.23.12, and Question 9.23.11.
- Lemma 9.33.27, Proposition 9.33.30, Definition 9.33.39, Corollary 9.33.41, Proposition 9.33.42, Definition 9.33.45, Lemmas 9.33.46 and 9.33.47, Corollary 9.33.53 and Remark 9.33.55.

### Part A. Generalized Hahn data and the canonical series

A datum of Hahn type starts from a series $Y$ whose exponents increase to $0$. The first question is where such series come from. The answer is that every element of $F^h$ with finite distance to $K_0$ has one, and only one, canonical series of this kind, except that the limit of the exponents can be any real number. This leads to the following definition.

**Definition 9.37.1 (generalized Hahn datum).** A *generalized Hahn datum* is a pair $(Y, z)$ of elements of $\mathbb{M}_\Gamma$ with these properties.

1. $Y = \sum_{n \ge 1}c_nu^{e_n}$ with $c_n \in k^\times$ and $e_n \in \Gamma$, and the sequence $(e_n)$ increases strictly to a real number $\lambda \le 0$.
2. $\nu(z) > 0$.
3. $Y$ and $z$ are algebraically independent over $K_0$, and $K_0(Y, z)$ is immediate over $K_0$.

For a generalized Hahn datum we put $B = K_0(Y)$ and
$$F^\sharp = K_0(Y, z) \text{ with the data } (x, Y, z), \qquad F^\flat = K_0(\varphi(Y), Y + z) \text{ with the data } (x, \varphi(Y), Y + z).$$
We call $F^\sharp$ the *sharp field* and $F^\flat$ the *flat field* of the datum. We say that the datum is *in regime (A)* if $z$ is a member of regime (A) for $B$ in the sense of Definition 9.33.39, read in $\mathbb{M}_\Gamma$: $z$ is of algebraic type over $B$ and not dense over $B$.

Status: a definition of this project from the round 28 research notes, checked by the referee report on them.

This statement is not in Lean.

A datum of Hahn type (Definition 9.33.45) is a generalized Hahn datum with $\lambda = 0$ and $z \in H$, with $e_n = -\delta_n$, and its field $F$ is the flat field $F^\flat$. Condition 3 holds for it, because $Y$ is transcendental over $K_0$, since $t_1 = \varphi(Y)$ is (Lemma 9.33.46, part 3), $z$ is transcendental over $B$, and every subfield of $H$ that contains $K_0$ has value group $\Gamma$ and residue field $k$.

**Theorem 9.37.2 (the canonical Hahn limit).** Let $s \in F^h$ be transcendental over $K_0$, with $\lambda = \operatorname{dist}(s, K_0) < \infty$.

1. The supremum $\lambda$ is not attained, and $s$ has transcendental approximation type over $K_0$ and over $K_0^h$.
2. There is a unique series $y(s) = \sum_nc_nu^{e_n}$ with $c_n \in k^\times$ and $e_n \in \Gamma$ increasing strictly to $\lambda$ that is a limit of a pCs in $K_0$ with the limit $s$ and with values cofinal in $\nu(s - K_0)$. The map $s \mapsto y(s)$ extends to a valued isomorphism $K_0(s) \to K_0(y(s))$ over $K_0$. For every valued embedding $\iota$ of $F^h$ into $\mathbb{M}_\Gamma$ over $K_0$, $y(s)$ is the part of $\iota(s)$ below $\lambda$.
3. Conversely, let $y = \sum_nc_nu^{e_n}$ with $c_n \in k^\times$ and $e_n \in \Gamma$ increasing strictly to a real number $\lambda$. Then $y$ is transcendental over $K_0$, of transcendental type over $K_0$ and over $K_0^h$, and $\operatorname{dist}(y, K_0) = \lambda$ is not attained.
4. Every valued embedding of $E$ into $\mathbb{M}_\Gamma$ over $K_0$ extends to a valued embedding of $(F^h)^{ac}$ into $\mathbb{M}_\Gamma$. In particular this holds for the isomorphism $t_1 \mapsto y(t_1)$ of part 2 when $\lambda_1 < \infty$.

We call $y(s)$ the *canonical series* of $s$.

Status: a result of this project from the round 28 research notes, checked by the referee report on them, with the cited input of [Kuh10, Theorem 1.1] through (D) of Section 9.23. Part 1 overlaps with the proof of Proposition 9.23.10, part 1. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The field $K_0(s)$ lies in $F^h$, so it is immediate over $K_0$. By Lemma 9.2.2, part 1, the set $\nu(s - K_0)$ has no largest element. So $\lambda$ is not attained. Choose $a_n \in K_0$ such that $\gamma_n = \nu(s - a_n)$ increases strictly to $\lambda$. Then $\nu(a_{n+1} - a_n) = \gamma_n$, so $(a_n)$ is a pCs with the limit $s$. Suppose that $a \in K_0^h$ is a limit of $(a_n)$. Then $\nu(s - a) \ge \gamma_n$ for every $n$, so $\nu(s - a) \ge \lambda$. Since $K_0^h$ lies in the closure of $K_0$ (Lemma 3.57.1, part 1), there is $a' \in K_0$ with $\nu(a - a') > \lambda$. Then $\nu(s - a') \ge \lambda$, and this contradicts the fact that $\lambda$ is not attained. So $(a_n)$ has no limit in $K_0^h$. By (D), $K_0^h$ has no proper immediate algebraic extension, so by (K4) the pCs $(a_n)$ is of transcendental type over $K_0^h$. A polynomial over $K_0$ is a polynomial over $K_0^h$, so $(a_n)$ is also of transcendental type over $K_0$. Its values are cofinal in $\nu(s - K_0)$, so Lemma 3.58.4, part 1, gives the transcendental approximation type of $s$ over $K_0$. The same argument over $K_0^h$ gives the type over $K_0^h$, since $\operatorname{dist}(s, K_0^h) = \lambda$ by the density of $K_0$ in $K_0^h$.

(2) Let $\iota : (F^h)^{ac} \to \mathbb{M}_\Gamma$ be a valued embedding over $K_0$ (Theorem 9.23.1), and put $b = \iota(s)$. Then $\nu(b - a_n) = \gamma_n$, so $b$ and $a_n$ have the same coefficients below $\gamma_n$, and they differ at $\gamma_n$. For $n < n'$ the elements $a_n$ and $a_{n'}$ therefore agree below $\gamma_n$. Let $y$ be the series whose coefficient at $e < \lambda$ is the coefficient of $a_n$ at $e$ for any $n$ with $\gamma_n > e$, and whose coefficients at $e \ge \lambda$ are $0$. Below $\gamma_n$ the support of $y$ is the support of $a_n$ below $\gamma_n$. By Lemma 9.21.18 this set is finite. So the support of $y$ lies in $\Gamma$, and it has only finitely many points below each $\gamma_n$. In particular $y \in H$. The series $y$ agrees with $a_n$ below $\gamma_n$, and at $\gamma_n$ it has the coefficient of $b$, which differs from that of $a_n$. So $\nu(y - a_n) = \gamma_n$, and $y$ is a limit of $(a_n)$. If the support of $y$ were finite, then $y$ would be a finite sum of monomials of $K_0$, so a limit of $(a_n)$ in $K_0$. Part 1 excludes this. If the support of $y$ were bounded by some $\lambda' < \lambda$, it would be finite, since it has finitely many points below each $\gamma_n$. So the support of $y$ is a sequence $e_1 < e_2 < \cdots$ in $\Gamma$ with the limit $\lambda$.

Uniqueness. Let $y'$ be a series of the same form that is a limit of a pCs $(a'_n)$ in $K_0$ with the limit $s$ and with values $\gamma'_n = \nu(s - a'_n)$ cofinal in $\nu(s - K_0)$. Then $\nu(y' - a'_n) = \gamma'_n = \nu(b - a'_n)$. So $y'$ and $b$ agree below each $\gamma'_n$, that is, below $\lambda$. The same holds for $y$. Both $y$ and $y'$ have their support below $\lambda$, so $y = y'$. This also shows that $y$ is the part of $b = \iota(s)$ below $\lambda$, for every $\iota$. The pCs $(a_n)$ is of transcendental type and has no limit in $K_0$, so (K3) gives the valued isomorphism $K_0(s) \to K_0(y)$ over $K_0$ with $s \mapsto y$.

(3) The partial sums $y_N = \sum_{n \le N}c_nu^{e_n}$ lie in $K_0$, and $\nu(y - y_N) = e_{N+1}$ increases strictly to $\lambda$. So $(y_N)$ is a pCs with the limit $y$. Let $a \in K_0$ be a limit. Then $\nu(y - a) \ge e_{N+1}$ for every $N$, so $\nu(y - a) \ge \lambda$, and $a$ agrees with $y$ below $\lambda$. Then $a$ has infinitely many support points below $\lambda$, against Lemma 9.21.18. A limit $a \in h(K_0) \subseteq H$ would give, as in part 1, an element $a' \in K_0$ with $\nu(y - a') \ge \lambda$, which we just excluded. So $(y_N)$ has no limit in $K_0^h$. By (D) and (K4) it is of transcendental type over $K_0^h$, and so over $K_0$. By (K3), $y$ is transcendental over $K_0$. The partial sums show $\operatorname{dist}(y, K_0) \ge \lambda$. An element $a \in K_0$ with $\nu(y - a) \ge \lambda$ is excluded above. So $\operatorname{dist}(y, K_0) = \lambda$, and the supremum is not attained. Lemma 3.58.4, part 1, gives the transcendental approximation type over $K_0$ and over $K_0^h$.

(4) This is the proof of Theorem 9.23.1 with $E$ in place of $K_0$. Let $j : E \to \mathbb{M}_\Gamma$ be a valued embedding over $K_0$. Since $\mathbb{M}_\Gamma$ is henselian, $j$ extends uniquely to $h(E)$ by (H). It extends to a field embedding of $E^{ac}$ into the algebraically closed field $\mathbb{M}_\Gamma$. The valuation pulled back from $\mathbb{M}_\Gamma$ extends the valuation of the henselian field $h(E)$, so it is the restriction of $\nu$, and the embedding of $E^{ac}$ is valued. The field $(F^h)^{ac}$ has value group $\mathbb{Q}\Gamma$ and residue field $k$, and so has $E^{ac}$, since $E$ is immediate over $K_0$. So $(F^h)^{ac}$ is immediate over every field between $E^{ac}$ and itself. Step 4 of the proof of Theorem 9.23.1 (Zorn's lemma, the facts of Kaplansky over algebraically closed fields, and the conjugacy theorem) uses only this, and it extends the embedding to $(F^h)^{ac}$. $\square$

Normalization. Let $s$ be as in Theorem 9.37.2, let $c \in K_0^\times$ and $a \in K_0$. Then $\nu(cs + a - a') = \nu(c) + \nu(s - (a' - a)/c)$ for $a' \in K_0$, so
$$\operatorname{dist}(cs + a, K_0) = \nu(c) + \operatorname{dist}(s, K_0).$$
For $m \ge 2$ the group $\Gamma$ is dense in $\mathbb{R}$. So after we divide $s$ by a monomial of $K_0$, the distance lies in any given interval $(-\epsilon, 0]$, within its class modulo $\Gamma$. The next result shows that this class does not depend on the choice of the generator.

**Proposition 9.37.3 (the class of the distance modulo $\Gamma$).** Let $s \in F^h$ be transcendental over $K_0$, with $\operatorname{dist}(s, K_0) < \infty$. Then every generator $s'$ of $K_0(s)$ over $K_0$ has finite distance to $K_0$, and
$$\operatorname{dist}(s', K_0) - \operatorname{dist}(s, K_0) \in \Gamma.$$
In particular, if $\lambda_1 < \infty$, the class of $\lambda_1$ in $\mathbb{R}/\Gamma$ depends only on the field $E$ over $K_0$.

Status: a result of this project from the round 28 research notes, checked by the referee report on them, after a repair, which we apply: the proof of the inversion step uses that $\nu(s'') < \operatorname{dist}(s'', K_0)$ holds automatically, and it does not change the element that is inverted. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Let $s' = A(s)/C(s)$ with coprime $A, C \in K_0[X]$. Then $[K_0(s) : K_0(s')] = \max(\deg A, \deg C)$, so $s'$ is a generator exactly when $s' = (as + b)/(cs + d)$ with $a, b, c, d \in K_0$ and $ad - bc \ne 0$. If $c = 0$, then $s'$ is an affine function of $s$, and the normalization above gives the claim. If $c \ne 0$, then
$$s' = \frac ac + \frac{(bc - ad)/c}{cs + d}.$$
So $s'$ is obtained from $s'' = cs + d$ by an inversion and an affine map. By the normalization it suffices to treat the inversion $s'' \mapsto 1/s''$.

Put $\lambda'' = \operatorname{dist}(s'', K_0) = \nu(c) + \operatorname{dist}(s, K_0)$. The field $K_0(s'') = K_0(s)$ is immediate over $K_0$, so the supremum $\lambda''$ is not attained (Lemma 9.2.2, part 1). Since $0 \in K_0$, this gives $\nu(s'') < \lambda''$. Let $a \in K_0$ with $\nu(s'' - a) > \nu(s'')$. Then $\nu(a) = \nu(s'')$, and
$$\nu\Big(\frac1{s''} - \frac1a\Big) = \nu\Big(\frac{a - s''}{s''a}\Big) = \nu(s'' - a) - 2\nu(s'').$$
The values $\nu(s'' - a)$ of such $a$ are cofinal in $\nu(s'' - K_0)$, so $\operatorname{dist}(1/s'', K_0) \ge \lambda'' - 2\nu(s'')$. In particular $\nu(1/s'') = -\nu(s'') < \lambda'' - 2\nu(s'') \le \operatorname{dist}(1/s'', K_0)$. So the same computation applies to $1/s''$ in place of $s''$. It gives $\lambda'' \ge \operatorname{dist}(1/s'', K_0) - 2\nu(1/s'')$, that is, $\operatorname{dist}(1/s'', K_0) \le \lambda'' - 2\nu(s'')$. Hence
$$\operatorname{dist}(1/s'', K_0) = \lambda'' - 2\nu(s'').$$
This is finite. The value $\nu(s'')$ lies in $\Gamma$, because $K_0(s)$ is immediate over $K_0$. So $\operatorname{dist}(1/s'', K_0) \equiv \lambda''$ modulo $\Gamma$. $\square$

### Part B. Two changes of generators that keep the henselization

M is a property of a field, and by Remark 9.19.2 the invariant $\tau$ is a property of its henselization. Proposition 9.19.3 changes one generator inside the henselization and keeps M. The next lemma is the general form of this step. After it we use it for a change of both generators, by an Artin-Schreier equation.

**Lemma 9.37.4 (the common coordinate lemma).** Let $F$ and $F'$ be fields of data of T5-R with the same $x$, inside one henselization $F^h = F'^h$, and let $\tau(F) = 2$. Assume that there are $s \in F \cap F'$, transcendental over $K_0$, and $a \in F$, $a' \in F'$ with $F = K_0(s, a)$ and $F' = K_0(s, a')$. Then $\tau(F') = 2$, and M($F$) holds if and only if M($F'$) holds. Moreover, (O2) is the class of the fields of data of T5-R with $\tau = 2$ for which M fails. So $F$ lies in (O2) if and only if $F'$ lies in (O2).

Status: a result of this project from the round 28 research notes, checked by the referee report on them. Proposition 9.19.3, part 3, is the case $s = t_1$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By Remark 9.19.2, $\tau(F') = \tau(F) = 2$. Let M($F'$) hold. Apply Theorem 9.4.6 to the valued function field $F$, with $B = K_0(s)$, so that $k \subseteq B \subseteq F$, and with $\eta = a' \in F'^h = F^h$. Then $B(\eta) = F'$, so $F \subseteq F^h = h(B(\eta))$, and M($B(\eta)$) is M($F'$). Since $\tau(F) = 2$, the field $F$ is not contained in $\operatorname{cl}(s) = \operatorname{cl}(B)$. So Lemma 9.11.8 gives $\operatorname{dist}(a', B^{ac}) < \infty$, and Theorem 9.4.6 gives M($F$). The other direction is the same with $F$ and $F'$ exchanged, since $\tau(F') = 2$.

For the description of (O2): cells 1, 2 and 3 have M, by Proposition 9.2.1, Theorem 9.3.3 and Corollary 3.59.11. By Remark 9.19.1, a field of cell 4 with $\tau = 2$ lies in (O) if and only if M fails. So a field of data of T5-R with $\tau = 2$ lies in (O2) if and only if M fails for it. $\square$

**Theorem 9.37.5 (the Artin-Schreier descent).** Let $(x, Y, z)$ be data of Target T5, with $F = K_0(Y, z)$, $\operatorname{dist}(Y, K_0) \le 0$ and $\nu(z) > 0$. Put
$$t_1^\flat = \varphi(Y) = Y^p - Y, \quad t_2^\flat = Y + z, \quad E^\flat = K_0(t_1^\flat), \quad F^\flat = K_0(t_1^\flat, t_2^\flat).$$

1. $(x, t_1^\flat, t_2^\flat)$ are data of T5-R. For every $c \in E^\flat$ we have $\nu(Y - c) < 0$. The number $\lambda_2(F^\flat) = \operatorname{dist}(Y, E^\flat)$ lies in $[\operatorname{dist}(Y, K_0), 0]$. The element $t_2^\flat$ has algebraic type over $E^\flat$, and the type does not fix the value of $X^p - X - t_1^\flat$. So $F^\flat$ lies in cell 3 or in cell 4.
2. $Y \in h(F^\flat)$, $F \subseteq h(F^\flat)$, $(F^\flat)^h = F^h$, and $[F : F^\flat] = p$. In particular $\tau(F^\flat) = \tau(F)$.
3. M($F^\flat$) implies M($F$). If $\tau(F) = 2$, then M($F$) holds if and only if M($F^\flat$) holds, and $F$ lies in (O2) if and only if $F^\flat$ lies in (O2).
4. Let $(Y, z)$ be a generalized Hahn datum. Then $(x, Y, z)$ are data of Target T5, with $\operatorname{dist}(Y, K_0) = \lambda \le 0$ and $\nu(z) > 0$. So parts 1 to 3 apply to $F^\sharp$, and the field $F^\flat$ of the datum is the field $F^\flat$ of parts 1 to 3. If $\tau(F^\sharp) = 2$, then $(x, Y, z)$ are data of T5-R, and M($F^\flat$) holds if and only if M($F^\sharp$) holds.

Every field of data of T5-R with $\lambda_1 < \infty$ has generators as in the theorem: put $Y = t_1/m_1$ and $z = m_2t_2$ with monomials $m_1, m_2$ of $K_0$ such that $\nu(m_1) \ge \lambda_1$ and $\nu(m_2) > -\nu(t_2)$.

Status: a result of this project from the round 28 research notes, checked by the referee report on them, with the cited input of [Kuh10, Theorem 1.1] through (D) of Section 9.23. The key step is the automorphism $Y \mapsto Y + 1$, as in Lemma 9.33.47. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Put $\lambda = \operatorname{dist}(Y, K_0) \le 0$. By Theorem 9.37.2, part 1, the supremum $\lambda$ is not attained, and $Y$ has transcendental type over $K_0$. Take $a_n \in K_0$ such that $\nu(Y - a_n)$ increases strictly to $\lambda$. Since $\nu(Y - a_n) < \lambda \le 0 = \nu(1)$, also $\nu(Y + 1 - a_n) = \nu(Y - a_n)$. So $Y + 1$ is a second limit of the pCs $(a_n)$, which is of transcendental type and has no limit in $K_0$. By (K3) there is a valued isomorphism $\sigma : K_0(Y) \to K_0(Y + 1) = K_0(Y)$ over $K_0$ with $\sigma(Y) = Y + 1$. Since $\varphi(Y + 1) = \varphi(Y)$, the automorphism $\sigma$ fixes $E^\flat$ pointwise. Let $c \in E^\flat$. If $\nu(Y - c) > 0$, then $\nu(Y + 1 - c) = 0$. But $Y + 1 - c = \sigma(Y - c)$, and $\sigma$ preserves the value, so $\nu(Y + 1 - c) = \nu(Y - c) > 0$. This is a contradiction. If $\nu(Y - c) = 0$, let $r \in k$ be the residue of $Y - c$. Then $c + r \in E^\flat$ and $\nu(Y - (c + r)) > 0$, which we just excluded. So $\nu(Y - c) < 0$ for every $c \in E^\flat$.

Since $\nu(z) > 0$, we get $\nu(t_2^\flat - c) = \nu(Y - c)$ for every $c \in E^\flat$. So $\lambda_2(F^\flat) = \operatorname{dist}(Y, E^\flat) \le 0$, and it is at least $\operatorname{dist}(Y, K_0)$, since $K_0 \subseteq E^\flat$. For $c \in E^\flat$ put $g(c) = c^p - c - t_1^\flat = \varphi(c) - \varphi(Y) = \varphi(c - Y)$. Since $\nu(c - Y) < 0$, we get $\nu(g(c)) = p\nu(c - Y) = p\nu(t_2^\flat - c)$. The set $\nu(t_2^\flat - E^\flat)$ has no largest element (Lemma 9.2.2, part 1), so every ball around $t_2^\flat$ contains elements $c$ with different values $\nu(t_2^\flat - c)$, and so with different values $\nu(g(c))$. So the type of $t_2^\flat$ over $E^\flat$ does not fix the value of $g$, and it is algebraic (Definition 3.58.2).

The field $F^\flat$ is a subfield of $F$ that contains $K_0$, so it is immediate over $K_0$, of rank one, and finitely generated over $k$. The element $Y$ is transcendental over $K_0$ and algebraic over $K_0(t_1^\flat)$, so $t_1^\flat$ is transcendental over $K_0$. We have $F = F^\flat(Y)$, since $z = t_2^\flat - Y$, and $Y$ is algebraic over $F^\flat$. So $F^\flat$ has the transcendence degree $m + 2$ over $k$, and $t_2^\flat$ is transcendental over $E^\flat$. With $\lambda_2(F^\flat) \le 0 < \infty$, the triple $(x, t_1^\flat, t_2^\flat)$ is data of T5-R. The type of $t_2^\flat$ over $E^\flat$ is algebraic, so $F^\flat$ lies in cell 3 or in cell 4 (Proposition 9.20.5, part 4).

(2) The roots of $X^p - X - t_1^\flat$ are $Y + i$ with $i \in \mathbb{F}_p$, and the polynomial is separable. We have $\nu(t_2^\flat - Y) = \nu(z) > 0 = \nu((Y + i) - Y)$ for $i \ne 0$. Krasner's lemma (Theorem 4.2.9) over the henselian field $h(F^\flat)$, which contains $t_2^\flat$, gives $Y \in h(F^\flat)$. Then $F = F^\flat(Y) \subseteq h(F^\flat)$. Since also $F^\flat \subseteq F$, the two fields have the same henselization in $F^h$. For the degree, put $C = K_0(t_2^\flat)$. The elements $Y$ and $z$ are algebraically independent over $K_0$, so $Y$ is transcendental over $C$. Then $F = C(Y)$ and $F^\flat = C(\varphi(Y))$, and $[C(Y) : C(\varphi(Y))] = p$, since $\varphi$ has degree $p$. The claim on $\tau$ is Remark 9.19.2.

(3) The field $F$ is a finite extension of $F^\flat$ inside $(F^\flat)^h$. So Lemma 3.45.8 gives M($F$) from M($F^\flat$). Let $\tau(F) = 2$. Then $F$ is not contained in $\operatorname{cl}(Y)$, so $z \notin \operatorname{cl}(Y)$, and $\operatorname{dist}(z, K_0(Y)) < \infty$ by Lemma 9.8.2, part 3. So $F$ and $F^\flat$ are both fields of data of T5-R, with the same henselization. Apply Lemma 9.37.4 with $s = t_2^\flat = Y + z$, which lies in $F$ and in $F^\flat$, with $a = Y$, since $F = K_0(Y + z, Y)$, and with $a' = \varphi(Y)$, since $F^\flat = K_0(Y + z, \varphi(Y))$.

(4) The field $F^\sharp$ contains $k$ and lies in $\mathbb{M}_\Gamma$, so its valuation has rank one and is trivial on $k$. It is immediate over $K_0$ by Definition 9.37.1, so $K_0(Y)$ is immediate over $K_0$ and $F^\sharp$ is immediate over $K_0(Y)$. The element $Y$ is transcendental over $K_0$, and $z$ is transcendental over $K_0(Y)$. So $(x, Y, z)$ are data of Target T5. By Theorem 9.37.2, part 3, $\operatorname{dist}(Y, K_0) = \lambda \le 0$. If $\tau(F^\sharp) = 2$, then $z \notin \operatorname{cl}(Y)$, so $\operatorname{dist}(z, K_0(Y)) \le \operatorname{dist}(z, K_0(Y)^{ac}) < \infty$ (Lemma 9.8.2, part 3), and part 3 applies. $\square$

The descent needs only $\operatorname{dist}(Y, K_0) \le 0$ and $\nu(z) > 0$. For data of Hahn type it gives the following statements for every prime $p$. For $p = 2$ they are in Lemmas 9.33.46 and 9.33.47, and Remark 9.33.55 expected them for every $p$.

**Corollary 9.37.6 (data of Hahn type for every $p$).** Let $p$ be any prime, and let $(Y, z)$ be a datum of Hahn type (Definition 9.33.45), with $t_1 = \varphi(Y)$, $t_2 = Y + z$ and $E = K_0(t_1)$.

1. $\nu(Y - c) < 0$ for every $c \in E$.
2. $\lambda_1 = \operatorname{dist}(t_1, K_0) = 0$ and $\lambda_2 = \operatorname{dist}(t_2, E) = 0$.
3. The type of $t_2$ over $E$ is algebraic, $(x, t_1, t_2)$ are data of T5-R, and $F$ lies neither in cell 1 nor in cell 2.
4. $Y \in F^h$, and $F^h = h(B(z))$.

Status: a result of this project from the round 28 research notes, checked by the referee report on them. The upper bound $\lambda_1 \le 0$ comes from the referee report, which corrects the route of the notes: it follows from Theorem 9.37.2, part 1, and not from the descent. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The datum is a generalized Hahn datum with $\lambda = 0$, and $F$ is its flat field. Parts 1 and 3 and the value $\lambda_2 \in [\operatorname{dist}(Y, K_0), 0] = \{0\}$ are Theorem 9.37.5, part 1. Part 4 is Theorem 9.37.5, part 2, since $F^\sharp = B(z)$.

It remains to show $\lambda_1 = 0$. Write $Y_{\le M} = \sum_{n \le M}c_nu^{-\delta_n} \in K_0$. Then $\varphi(Y) - \varphi(Y_{\le M}) = \varphi(Y - Y_{\le M})$ has the value $-p\delta_{M+1}$, which increases to $0$. So $\lambda_1 \ge 0$. Suppose that $\nu(\varphi(Y) - c) > 0$ for some $c \in K_0$. Let $\theta \in K_0^{ac}$ be a root of $X^p - X - c$. Then $\varphi(Y - \theta) = \varphi(Y) - c$ has a positive value. Since $\nu(\varphi(y)) = p\nu(y) < 0$ whenever $\nu(y) < 0$, we get $\nu(Y - \theta) \ge 0$. The residue $r$ of $Y - \theta$ satisfies $r^p - r = 0$, so $r = i \in \mathbb{F}_p$, and $\nu(Y - (\theta + i)) > 0$. But $Y$ has transcendental type over $K_0$ with $\operatorname{dist}(Y, K_0) = 0$ (Theorem 9.37.2, part 3), so $\nu(Y - a) < 0$ for every $a \in K_0^{ac}$, by Lemma 9.6.1, part 1, in $\mathbb{M}_\Gamma$ (or by Lemma 9.4.1). This is a contradiction. So $\nu(\varphi(Y) - c) \le 0$ for every $c \in K_0$, and $\lambda_1 = 0$. Since $\lambda_1 = 0 < \infty$, the field is not in cell 1. $\square$

### Part C. The reduction theorem

We now put the pieces together. Start with a field of (O2). Its first generator, divided by a monomial, has a canonical series by Theorem 9.37.2. The embedding along this series carries $F$ to a sharp field, and the descent carries the sharp field to a flat field. Both steps keep (O2).

**Theorem 9.37.7 (every field of (O2) is of generalized Hahn type).**

1. Let $F$ lie in (O2). Then there is a generalized Hahn datum $(Y, z)$, with $Y = y(t_1/m_1)$ the canonical series of $t_1/m_1$ for a monomial $m_1$ of $K_0$, and with $z \in \mathbb{M}_\Gamma$, such that $F^\sharp$ is the image of $F$ under a valued isomorphism over $K_0$ that maps $E$ onto $K_0(Y)$ and $U$ onto $K_0(z)$. Both $F^\sharp$ and $F^\flat$ lie in (O2). For each $\epsilon > 0$ the number $\lambda = \operatorname{dist}(Y, K_0)$ can be taken in $(-\epsilon, 0]$. If $Y$ is the image of a generator of $E$ over $K_0$, then $\lambda = 0$ is possible if and only if $\lambda_1 \in \Gamma$.
2. Let $(Y, z)$ be a generalized Hahn datum with $\tau(F^\sharp) = 2$. Then $F^\flat$ lies in (O2) if and only if $F^\sharp$ lies in (O2).
3. Let $(Y, z)$ be a generalized Hahn datum with $\tau(F^\sharp) = 2$. Then the datum is in regime (A) if and only if $F^\sharp$ lies in cell 3 or in cell 4. If the datum is not in regime (A), then $F^\sharp$ lies in cell 2, and M($F^\sharp$) and M($F^\flat$) hold.

So (O2) is empty if and only if M($F^\flat$) holds for every generalized Hahn datum $(Y, z)$ in regime (A) with $\tau(F^\sharp) = 2$.

Status: a result of this project from the round 28 research notes, checked by the referee report on them, after repairs, which we apply: the isomorphism of part 1 is over $K_0$ and maps $E$ onto $K_0(Y)$, and the criterion for $\lambda = 0$ is stated for $Y$ the image of a generator of $E$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Let $F$ lie in (O2). By Theorem 9.10.16, part 3, $\lambda_1 < \infty$. Cell 4 needs $m \ge 2$ (Section 9.1), so $\Gamma$ is dense in $\mathbb{R}$. Choose a monomial $m_1$ of $K_0$ with $\nu(m_1) \in [\lambda_1, \lambda_1 + \epsilon)$, and a monomial $m_2$ with $\nu(m_2) > -\nu(t_2)$. Put $Y_0 = t_1/m_1$ and $z_0 = m_2t_2$. Then $F = K_0(Y_0, z_0)$, $\nu(z_0) > 0$, and $\lambda := \operatorname{dist}(Y_0, K_0) = \lambda_1 - \nu(m_1) \in (-\epsilon, 0]$. By Theorem 9.37.2, part 2, there is a valued isomorphism $j : E = K_0(Y_0) \to K_0(y(Y_0))$ over $K_0$, and the exponents of $y(Y_0)$ lie in $\Gamma$ and increase to $\lambda$. By Theorem 9.37.2, part 4, $j$ extends to a valued embedding $\iota$ of $(F^h)^{ac}$ into $\mathbb{M}_\Gamma$. Put $Y = \iota(Y_0) = y(Y_0)$ and $z = \iota(z_0)$. Then $\nu(z) = \nu(z_0) > 0$. The elements $Y_0$ and $z_0$ are algebraically independent over $K_0$, since $F$ has the transcendence degree $2$ over $K_0$, and $\iota$ is a field embedding over $K_0$. So $Y$ and $z$ are algebraically independent over $K_0$, and $K_0(Y, z) = \iota(F)$ is immediate over $K_0$. So $(Y, z)$ is a generalized Hahn datum, and $\iota$ restricts to a valued isomorphism $F \to F^\sharp$ over $K_0$ that maps $E$ onto $K_0(Y)$ and $U = K_0(z_0)$ onto $K_0(z)$.

The isomorphism fixes $x$. M is defined in terms of the valued function field over $k$ alone (Definition 3.45.3), so M($F$) and M($F^\sharp$) are equivalent. By Proposition 9.20.6, membership in cell 4 depends only on $(k, x, F)$, so $F^\sharp$ lies in cell 4. By Lemma 9.8.2, part 2, $\tau$ can be computed with the embedding $\iota$, so $\tau(F^\sharp) = \tau(F) = 2$. So $F^\sharp$ lies in (O2), by the description of (O2) in Lemma 9.37.4. Theorem 9.37.5, part 3, applied to $F^\sharp$ with the generators $Y$ and $z$, gives that $F^\flat$ lies in (O2).

For the last claim, let $Y$ be the image of a generator $s'$ of $E$ over $K_0$. Then $\lambda = \operatorname{dist}(s', K_0)$, since $\iota$ is a valued embedding over $K_0$. By Proposition 9.37.3 this number is congruent to $\lambda_1$ modulo $\Gamma$. So $\lambda = 0$ forces $\lambda_1 \in \Gamma$. Conversely, if $\lambda_1 \in \Gamma$, take $\nu(m_1) = \lambda_1$ above, and get $\lambda = 0$.

(2) By Theorem 9.37.5, part 4, $F^\sharp$ and $F^\flat$ are fields of data of T5-R with the same henselization and $\tau = 2$, and M($F^\sharp$) holds if and only if M($F^\flat$) holds. By the description of (O2) in Lemma 9.37.4, $F^\sharp$ lies in (O2) if and only if $F^\flat$ does.

(3) For the data $(x, Y, z)$ of $F^\sharp$, the first field is $E = K_0(Y) = B$, and the second generator is $z$. Since $\tau(F^\sharp) = 2$, the element $z$ is not in $\operatorname{cl}(Y)$, so it is not dense over $B$. The type of $z$ over $B$ is algebraic or transcendental. If it is algebraic, the datum is in regime (A), and $F^\sharp$ lies in cell 3 or in cell 4 (Proposition 9.20.5, part 4). If it is transcendental, the datum is not in regime (A), $F^\sharp$ lies in cell 2, and Theorem 9.3.3 gives M($F^\sharp$). Then Theorem 9.37.5, part 3, gives M($F^\flat$). Cells 3 and 4 need the algebraic type, and cell 2 needs the transcendental type, so the equivalence holds.

The closing equivalence. Let (O2) be empty, and let $(Y, z)$ be a datum in regime (A) with $\tau(F^\sharp) = 2$. Then $F^\flat$ is a field of data of T5-R with $\tau = 2$. If M($F^\flat$) failed, Lemma 9.37.4 would put $F^\flat$ in (O2). Conversely, let $F$ lie in (O2). Part 1 gives a datum with $F^\flat$ in (O2), so M($F^\flat$) fails, $\tau(F^\sharp) = 2$, and $F^\sharp$ lies in cell 4, so the datum is in regime (A) by part 3. $\square$

**Remark 9.37.8 (what the reduction leaves).** A datum of Hahn type in the sense of Definition 9.33.45 is a generalized Hahn datum with two more properties.

- (i) $\lambda = 0$. If $Y$ is the image of a generator of $E$, then by Proposition 9.37.3 and Theorem 9.37.7, part 1, this is the condition $\lambda_1 \in \Gamma$. The swap of $t_1$ and $t_2$ keeps (O2) (Theorem 9.11.10, part 3), so it is enough that $\lambda_1 \in \Gamma$ or $\operatorname{dist}(t_2, K_0) \in \Gamma$.
- (ii) $z \in H$, and not only $z \in \mathbb{M}_\Gamma$.

All other features of the Hahn route are general. One approximation type over $K_0$ is automatic (Theorem 9.37.2). The exponents of $Y$ form an arbitrary sequence in $\Gamma$ that increases to $\lambda$ (Theorem 9.37.2, part 3). The element $z$ is an arbitrary element of positive value with $\tau(F^\sharp) = 2$. So for $\lambda_1 \in \Gamma$ the open cases over the bases of Section 9.33 (the class $0$ recurs with $|R| \ge 2$, one recurring class, sequences without (SEP), Case B for $p \ge 3$) together form the whole problem.

Difference (ii) does not matter for the structural results of this section and of Section 9.34. They use the big field only as an algebraically closed valued field that contains $h(B)$. The decomposition $z = b + w$ of regime (A) is Proposition 9.23.12, which is stated in $\mathbb{M}_\Gamma$. The base results of Section 9.33 concern $L = h(B)$, and $L \subseteq H$. Only explicit constructions, such as Lemma 9.8.13, use $z \in H$. Whether one can have both $Y$ canonical and $z \in H$ is the relative form of Question 9.23.11, part 1: does $F^h$ have a valued embedding into $H$ over $E$ with $t_1 \mapsto y(t_1)$? This is open, and the reduction does not need it.

Difference (i) is a real restriction for the base theory of Section 9.33. The classes $R$ and the hypotheses (H0) and (SEP) are defined for exponents $-\delta_n$ that increase to $0$. For $\lambda \notin \Gamma$ the base $K_0(Y)$ is a new kind of base. We say that it has *irrational breadth*. Theorem 9.37.5 and Theorem 9.37.12 below hold for it. Its algebraic maximality and its regime (A) are open. Irrational breadth already occurs inside the Hahn route: for a base with one recurring class $\rho_0 \ne 0$, the element $Z = W_{\rho_0}$ has $\operatorname{dist}(Z, K_0) = g_{\rho_0}/p \notin \Gamma_0$ (Lemma 9.33.27), and $h(K_0(Z)) = L(Z)$ is a base of irrational breadth.

Status: a discussion of this project from the round 28 research notes, checked by the referee report on them. The open points are listed in "What stays open".

This statement is not in Lean.

**Corollary 9.37.9 (outside regime (A), every $p$, $\tau = 2$).** Let $p$ be any prime, and let $(Y, z)$ be a datum of Hahn type with $\tau(F) = 2$ that is not in regime (A) for $B$. Then M($F$) holds, so $F$ is not in (O2).

Status: a result of this project from the round 28 research notes, checked by the referee report on them, after a repair, which we apply: the statement needs $\tau(F) = 2$. For $p = 2$ Corollary 9.33.53 gives more, with no condition on $\tau$. For $p \ge 3$ and $\tau(F) \le 1$ the property M outside regime (A) needed the form of Corollary 9.33.53 for $p \ge 3$, which Remark 9.33.55 expects. Section 9.39 proves it: Corollary 9.39.8, part 2, removes the condition $\tau(F) = 2$ for every $p$, and gives the statement for every generalized Hahn datum. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The field $F$ is the flat field of the generalized Hahn datum $(Y, z)$, and $\tau(F^\sharp) = \tau(F) = 2$ by Theorem 9.37.5, part 2. Theorem 9.37.7, part 3, gives M($F$). $\square$

For $\tau \le 1$ the passage from $F^\sharp$ to $F^\flat$ in Theorem 9.37.5, part 3, is not available, because Lemma 9.37.4 needs $\tau = 2$. Only the direction from M($F^\flat$) to M($F^\sharp$) holds then. For the target class (O2) only $\tau = 2$ matters, so the reduction is not affected.

### Part D. FIN and Corollary 9.19.6 in the language of Hahn data

Corollary 9.19.6 reduces the emptiness of (O2) to two statements: FIN at both bases, and statement (b), that no field of (O2) has $A(E) = N(E)$ and $A(U) = N(U)$ at once. We now read both in the language of generalized Hahn data. The flat fields turn out to be the wrong place to test (b), and the sharp fields the right one.

**Proposition 9.37.10 (FIN and Corollary 9.19.6 for Hahn data).** Let $(Y, z)$ be a generalized Hahn datum with $\tau(F^\sharp) = 2$, put $B = K_0(Y)$, and compute $A$ and $N$ inside $F^h = (F^\sharp)^h = (F^\flat)^h$.

1. $A(E^\flat) = A(B)$, $N(E^\flat) = h(E^\flat)$, and $[A(E^\flat) : N(E^\flat)] = p\,[A(B) : N(B)]$, both sides finite or infinite together. In particular $Y \in A(E^\flat) \setminus N(E^\flat)$, so $F^\flat$ has a gap on side 1. FIN holds at $E^\flat$ if and only if it holds at $B$.
2. Every flat field, in particular the field of every datum of Hahn type, has a gap on side 1. So statement (b) of Corollary 9.19.6 says nothing about flat fields. It is a statement about sharp fields.
3. Assume FIN at both bases for every field of (O2). If (O2) is not empty, then there is a generalized Hahn datum $(Y, z)$ with $F^\sharp$ in (O2) and with these properties.
   - (G1) $z$ has algebraic type over $B$ and over $h(B)$, and $Y$ has algebraic type over $K_0(z)$ and over $h(K_0(z))$.
   - (G2) $A(B) = h(B)$ and $A(K_0(z)) = h(K_0(z))$. That is, no element of $B^{ac}$ or of $K_0(z)^{ac}$ outside the henselization lies in $F^h$.
   - (G3) No element $b \in B^{ac}$ with $\nu(z - b) \ge \operatorname{dist}(z, B)$ lies in $F^h$. In particular the centers $b$ of Proposition 9.23.12 lie outside $F^h$.
4. Statement (b) of Corollary 9.19.6 holds if and only if no generalized Hahn datum with $F^\sharp$ in (O2) has (G2). Equivalently: for every generalized Hahn datum with $F^\sharp$ in (O2), some proper algebraic extension of $h(B)$ or of $h(K_0(z))$ lies inside $F^h$. Such an extension is immediate, since $F^h$ is immediate over $K_0$.

Status: a result of this project from the round 28 research notes, checked by the referee report on them, after repairs, which we apply: in part 3 the data of Corollary 9.19.6 are swapped with Theorem 9.11.10, part 3; part 4 speaks of proper extensions; and part 4 uses only Theorem 9.37.7, part 1, and not FIN. FIN is used only for the existence claim of part 3. Only the algebraic-type clauses of Corollary 9.19.6, part 3, are used; its transcendental-type clauses, which are relative to [Ax70], are not used. Whether some generalized Hahn datum in (O2) has (G2) is open. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The field $B = E^\flat(Y)$ is algebraic over $E^\flat$, so $B^{ac} = (E^\flat)^{ac}$, and $A(E^\flat) = A(B)$. By definition $N(E^\flat) = h(E^\flat)$. The field $h(E^\flat)(Y)$ is finite over the henselian field $h(E^\flat)$, so it is henselian. It contains $B$, and it lies in $h(B)$. So $h(B) = h(E^\flat)(Y)$. The field $h(E^\flat)$ lies in the completion of $E^\flat$ (Lemma 3.57.1, part 1), and $\operatorname{dist}(Y, E^\flat) \le 0$ by Theorem 9.37.5, part 1. So $Y \notin h(E^\flat)$, and no root $Y + i$ of $X^p - X - \varphi(Y)$ lies in $h(E^\flat)$. An Artin-Schreier polynomial with no root in a field is irreducible over it. So $[h(B) : h(E^\flat)] = p$. The tower $h(E^\flat) \subseteq h(B) \subseteq A(B) = A(E^\flat)$ gives the formula for the index. The element $Y$ lies in $B \subseteq A(E^\flat)$ and not in $h(E^\flat)$.

(2) This is part 1. A datum of Hahn type is a generalized Hahn datum, and its field is the flat field.

(3) Let $F$ lie in (O2). Corollary 9.19.6 gives $W \in A(E)$ and $V \in A(U)$ such that the field $F_{W,V} = K_0(V, W)$, with the data $(x, V, W)$, lies in (O2) and has $F_{W,V}^h = F^h$, $K_0(W)^{ac} \cap F^h = h(K_0(W))$ and $K_0(V)^{ac} \cap F^h = h(K_0(V))$. By its part 3, with no outside input, $V$ has algebraic type over $h(K_0(W))$ and $W$ has algebraic type over $h(K_0(V))$. The field $F_{W,V}$ lies in cell 4, so by Theorem 9.11.10, part 3, the swapped data $(x, W, V)$ lie in cell 4, and (O) and $\tau$ do not change. So $F_{W,V}$ with the data $(x, W, V)$ lies in (O2). Apply Theorem 9.37.7, part 1, to it. This gives a generalized Hahn datum with $Y = \iota(W/m_1)$ and $z = \iota(m_2V)$, for monomials $m_1, m_2$ and a valued embedding $\iota$ over $K_0$, and $F^\sharp = \iota(F_{W,V})$ lies in (O2). The embedding $\iota$ maps $F^h$ onto the henselization of $F^\sharp$ in $\mathbb{M}_\Gamma$, and it maps $K_0(W)$ onto $B$ and $K_0(V)$ onto $K_0(z)$. So it carries the fields $A$ and $N$ and the approximation types for $F_{W,V}$ to those for $F^\sharp$. This gives (G2) and the types over $h(B)$ and over $h(K_0(z))$ in (G1). The type of $z$ over $B$ is algebraic, because $F^\sharp$ lies in cell 4 with the data $(x, Y, z)$. The type of $Y$ over $K_0(z)$ is algebraic, because the swapped data $(x, z, Y)$ lie in cell 4 too (Theorem 9.11.10, part 3). For (G3), let $b \in B^{ac}$ with $\nu(z - b) \ge \Lambda = \operatorname{dist}(z, B)$, and assume $b \in F^h$. Then $b \in A(B) = h(B)$ by (G2). The number $\Lambda$ is finite, since $z \notin \operatorname{cl}(Y)$. Since $h(B)$ lies in the completion of $B$, there is $c \in B$ with $\nu(b - c) > \Lambda$. Then $\nu(z - c) \ge \Lambda$. But $\nu(z - B)$ has no largest element (Lemma 9.2.2, part 1), so all its values are less than $\Lambda$. This is a contradiction. The centers of Proposition 9.23.12, part 1, are elements $b \in B^{ac}$ with $\nu(z - b) \ge \Lambda$.

(4) For the data $(x, Y, z)$ of $F^\sharp$ we have $E = B$ and $U = K_0(z)$. So (G2) for the datum says that $F^\sharp$ has $A(E) = N(E)$ and $A(U) = N(U)$. If (b) holds, no field of (O2), and in particular no sharp field in (O2), has these equalities. Conversely, let a field $F$ of (O2) have $A(E) = N(E)$ and $A(U) = N(U)$. Theorem 9.37.7, part 1, gives a datum with $F^\sharp = \iota(F)$, where $\iota$ maps $E$ onto $B$ and $U$ onto $K_0(z)$. As in part 3, $\iota$ carries $A$ and $N$ for $F$ to those for $F^\sharp$, so the datum has (G2). For the equivalent form: if $A(B) \ne h(B)$, an element of $A(B) \setminus h(B)$ generates a proper algebraic extension of $h(B)$ inside $F^h$. Conversely, a proper algebraic extension of $h(B)$ inside $F^h$ lies in $A(B)$. The same holds for $K_0(z)$. $\square$

**Remark 9.37.11 (the known centers lie outside $F^h$).** In all known members of regime (A), from Corollary 9.33.41, Proposition 9.33.42 and Section 9.34, the center has the form $b = \mu Z + c$ with $\mu \in K_0^\times$, $c \in h(B)$, and $Z \notin B$ purely inseparable over $B$. Such an element never lies in $F^h$. Indeed, $F^h$ is separable algebraic over $F^\sharp$ [EP]. If $b \in F^h$, then $Z = (b - c)/\mu \in F^h$ is separable and purely inseparable over $F^\sharp$, so $Z \in F^\sharp = B(z)$. But $B$ is algebraically closed in the purely transcendental extension $B(z)$, and $Z$ is algebraic over $B$, so $Z \in B$. This is false. So these members agree with (G3), and nothing known so far decides (G2) for them.

Status: a result of this project from the round 28 research notes, checked by the referee report on them.

This statement is not in Lean.

Section 9.44 finds the first members of regime (A) whose centers lie in $F^h$ (Theorem 9.44.6). Their centers are $\mu\theta + x$, where $\theta$ is an Artin-Schreier root over $h(B)$ (Theorem 9.44.2), so they are separable over $B$. For them side 1 of (G2) and (G3) fail. They have $\tau(F^\sharp) \le 1$, so they do not contradict Proposition 9.37.10.

### Part E. The exchange for $p^e$-th roots

Let $(Y, z)$ be a datum in regime (A). Theorem 9.37.7 says that this is the only case left. The pair $(Y, z)$ is not good, because $z$ has algebraic type over $B$. Proposition 9.23.12 writes $z = b + w$ with $b \in B^{ac}$ and $\nu(w) \ge \operatorname{dist}(z, B)$. The Frobenius exchange of Section 9.34 uses such a decomposition when $b = \mu Z$ and $Z^p$ is affine in $Y$. Then $z^p - w^p$ lies in $K_0(Y)$, and $Y$ can be replaced by $w^p$. We now allow every $p$-power $q$ and every Moebius transformation.

**Theorem 9.37.12 (the exchange for $p^e$-th roots).** Let $(Y, z)$ be a generalized Hahn datum, and put $B = K_0(Y)$. Let $z = b + w$ with $b \in B^{ac}$, and assume that $b^q = \beta(Y)$ for some $q = p^e$ with $e \ge 1$ and some Moebius transformation $\beta(X) = (\alpha X + \alpha')/(\gamma X + \gamma')$ with $\alpha, \alpha', \gamma, \gamma' \in K_0$ and $\alpha\gamma' - \alpha'\gamma \ne 0$. Put $\Lambda^* = \operatorname{dist}(b, K_0)$.

1. $F^\sharp = K_0(Y, z) = K_0(z, w^q)$, and $w$ is transcendental over $K_0$.
2. M($F^\sharp$) holds as soon as one of the following holds.
   - (P1) $z$ has transcendental type over $B$.
   - (P2) $Y$ has transcendental type over $K_0(z)$.
   - (P3) $z$ has transcendental type over $K_0(w^q)$.

   The pair $(z, w^q)$ gives nothing new: $w^q$ has transcendental type over $K_0(z)$ if and only if $Y$ has.
3. Assume (a) $\nu(w) \ge \Lambda^*$, and (b) $\nu(b - a) < \Lambda^*$ for every $a \in K_0(w)^{ac}$. Then $\Lambda^*$ is finite, (P3) holds, and $\operatorname{dist}(z, K_0(w^q)) = \Lambda^*$.

Status: a result of this project from the round 28 research notes, checked by the referee report on them, after a repair, which we apply: the last claim of part 2 cites Lemma 9.4.7. For $q = p$, $b = \mu Z$ and $\beta$ affine, it is the Frobenius exchange of Section 9.34. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) In characteristic $p$, $z^q = b^q + w^q = \beta(Y) + w^q$. So $w^q = z^q - \beta(Y) \in K_0(Y, z)$. Also $\beta(Y) = z^q - w^q \in K_0(z, w^q)$, so $Y = \beta^{-1}(\beta(Y)) \in K_0(z, w^q)$. Hence the two fields agree. If $w$ were algebraic over $K_0$, then $z = b + w$ would be algebraic over $B$, against Definition 9.37.1, part 3.

(2) The field $F^\sharp$ is a valued function field over $k$ of rank one with residue field $k$, with $\nu(x_1), \dots, \nu(x_m)$ linearly independent over $\mathbb{Q}$, and it has the transcendence degree $2$ over $K_0$. By part 1 it is generated over $K_0$ by each of the pairs $(Y, z)$, $(z, Y)$ and $(w^q, z)$, and so the two elements of each pair are algebraically independent over $K_0$. In case (P1), $z$ is a limit of a pCs in $B = k(x, Y)$ of transcendental type (Lemma 3.58.4, part 2), and Corollary 3.59.11 gives M($F^\sharp$). The cases (P2) and (P3) are the same with the pairs $(z, Y)$ and $(w^q, z)$. For the last claim, put $C = K_0(z)$. The map $X \mapsto z^q - \beta(X)$ is a nonconstant rational function over $C$, and so is its inverse $X \mapsto \beta^{-1}(z^q - X)$. They send $Y$ to $w^q$ and $w^q$ to $Y$. By Lemma 9.4.7 a nonconstant rational function over $C$ keeps the transcendental type over $C$. So $w^q$ has transcendental type over $C$ if and only if $Y$ has.

(3) If $\Lambda^* = \infty$, then (a) gives $\nu(w) = \infty$, so $w = 0$, against part 1. So $\Lambda^*$ is finite. The element $w$ is purely inseparable over $K_0(w^q)$, so $K_0(w^q)^{ac} = K_0(w)^{ac}$. Let $a$ lie in this field. Then $a - w$ lies in it too, and by (b)
$$\nu(z - a) = \nu(b - (a - w)) < \Lambda^*.$$
Condition (b) for $a \in K_0$ says that $\nu(b - c) < \Lambda^*$ for every $c \in K_0$. So there are $c_n \in K_0$ with $\nu(b - c_n)$ increasing strictly to $\Lambda^*$. By (a), $\nu(w) \ge \Lambda^* > \nu(b - c_n)$, so $\nu(z - c_n) = \nu(b - c_n)$. Hence $\operatorname{dist}(z, K_0(w^q)) = \Lambda^*$, and $\nu(z - a) < \Lambda^*$ for every $a$ algebraic over $K_0(w^q)$. By Lemma 9.6.1, part 2, in the algebraically closed field $\mathbb{M}_\Gamma$, the type of $z$ over $K_0(w^q)$ is transcendental. $\square$

The theorem covers the bases with $R = \{0\}$ and centers $b = \mu Y^{1/q}$, for every $q = p^e$ with $Y^{1/q} \in H$, that is, with all $\delta_n$ in $q\Gamma_0$ after the normalization; then $\beta(Y) = \mu^qY$. It covers the bases with one recurring class and centers $b = \mu Z$ with $Z^q = u^gY$, when $g$ lies in the class of $q\Gamma_0$ that makes $Z \in H$; then $\beta(Y) = \mu^qu^gY$. Both maps are affine over $K_0$. It does not cover centers $b$ with $K_0(b^q)$ strictly smaller than $B$, and it does not cover centers that are separable over $B$, such as roots of Artin-Schreier equations.

**Proposition 9.37.13 (the cell of the sharp fields).** Let $(Y, z)$, $b$, $w$, $q$ and $\beta$ be as in Theorem 9.37.12, with (P3), and let the datum be in regime (A). Then $F^\sharp$, with the data $(x, Y, z)$, lies in cell 3. The flat field $F^\flat$ is a subfield of $F^\sharp$ of index $p$, inside its henselization.

Status: a result of this project from the round 28 research notes, checked by the referee report on them. The cell of $F^\flat$ is cell 3 when condition (W) of Theorem 9.61.10 holds (Remark 9.61.11 and Corollary 9.61.12, part 4); otherwise it is open. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* In regime (A) the element $z$ is not dense over $B$, so $(x, Y, z)$ are data of T5-R, and the type of $z$ over $B$ is algebraic. So $F^\sharp$ lies in cell 3 or in cell 4 (Proposition 9.20.5, part 4). By Theorem 9.37.12, part 1, $F^\sharp = k(x, w^q, z)$. By (P3) the pair $(w^q, z)$ is good in the sense of Section 9.1: $z$ is transcendental over $k(x, w^q)$, and it is a limit of a pCs in $k(x, w^q)$ of transcendental type (Lemma 3.58.4, part 2). So $F^\sharp$ lies in cell 3. The index is Theorem 9.37.5, part 2. $\square$

**Remark 9.37.14 (the flat field of the Frobenius exchange).** Let $b = \mu Z$ with $\mu, a_0 \in K_0^\times$, $a_1 \in K_0$ and $Z^p = a_0Y + a_1$, and let $w = z - \mu Z$, as in Section 9.34. In $F^\flat$, with $t_1 = \varphi(Y)$ and $t_2 = Y + z$, we have
$$t_2^p - t_1 = Y + \mu^pZ^p + w^p = (1 + \mu^pa_0)Y + \mu^pa_1 + w^p.$$
So $s = (1 + \mu^pa_0)Y + w^p$ lies in $F^\flat$, and $F^\flat = K_0(s, t_2)$. Take the members of regime (A) of Section 9.34 over $\delta_n = \lambda^{2n}$: there $p = 2$, $\mu = 1$, $a_0 = u_1$, $a_1 = 0$, $Z^2 = u_1Y$, and $z = Z + w$. Then $s = ((1 + u_1)/u_1)Z^2 + w^2$, so
$$Z = \rho(s^{1/2} + w), \qquad \rho = \Big(\frac{u_1}{1 + u_1}\Big)^{1/2},$$
$$t_2 = \Big[\frac s{1 + u_1} + \rho s^{1/2}\Big] + \Big[\frac{w^2}{1 + u_1} + (1 + \rho)w\Big],$$
and the first bracket lies in $K_0(s)^{ac}$. Also $s = t_2^2 + t_1$. So whether $(s, t_2)$ is a good pair of $F^\flat$ depends on how well $K_0(s)^{ac}$ approximates the additive polynomial $w^2/(1 + u_1) + (1 + \rho)w$ in $w$. The pair $(t_2, s)$ is the pair $(t_2, t_1)$ in disguise, since $s - t_1 \in K_0(t_2)$. We cannot decide either case. These fields have M and $\tau = 2$ (Section 9.34). They lie in cell 3 all the same, through the pair $(\zeta, t_2)$ (Corollary 9.61.12, part 1), so they do not answer Question 9.8.26.

Status: the identities are a result of this project from the round 28 research notes, checked by the referee report on them, which checks each identity by hand. The cell of $F^\flat$ is cell 3 by Corollary 9.61.12, part 1; whether $(s, t_2)$ or $(t_2, s)$ is good is open.

This statement is not in Lean.

The next example shows that condition (b) of Theorem 9.37.12 is not a property of the field. It depends on the decomposition $z = b + w$.

**Example 9.37.15 (condition (b) depends on the decomposition).** Let $p = 2$, $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$, $u_1 = u$, $u_2 = u^{\sqrt2}$, $K_0 = k(u_1, u_2)$ and $\lambda = \sqrt2 - 1$. Let $\sigma_n, r_n$ for $n \ge 1$ be elements that are algebraically independent over $\mathbb{F}_2$, and let $k$ be the algebraic closure of $\mathbb{F}_2(\sigma_n, r_n : n \ge 1)$. Put
$$Y = \sum_{n \ge 1}\sigma_nu^{-\lambda^{2n}}, \qquad Z = \sum_{n \ge 1}\sigma_n^{1/2}u^{\epsilon_n}, \qquad \epsilon_n = \frac{1 - \lambda^{2n}}2,$$
$$v = \sum_{n \ge 1}r_nu^{2 - \lambda^n}, \qquad z = (1 + u_1)Z + v.$$
Then the following hold.

1. $Z^2 = u_1Y$, and $(Y, z)$ is a datum of Hahn type in regime (A) for $B = K_0(Y)$, with $\operatorname{dist}(z, B) = \frac12$ and $\tau(F) = 2$.
2. For the decomposition $z = Z + w$ with $w = u_1Z + v$, so that $q = 2$ and $\beta(Y) = u_1Y$, condition (a) of Theorem 9.37.12 holds and condition (b) fails.
3. For the decomposition $z = Z' + v$ with $Z' = (1 + u_1)Z$, so that $q = 2$ and $\beta(Y) = (1 + u_1)^2u_1Y$, conditions (a) and (b) both hold. So M($F^\sharp$) and M($F$) hold, and $F^\sharp$ lies in cell 3.

Status: a result of this project from the round 28 research notes, checked by the referee report on them, after repairs, which we apply: the example states that the $\sigma_n$ and $r_n$ are algebraically independent over $\mathbb{F}_2$, as Lemma 9.8.13 needs, and it computes $\operatorname{dist}(Z', h(B))$ by scaling with a unit. The referee checked the exponents with exact arithmetic. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Exponents. All $\lambda^{2n}$ lie in the class of $1$ modulo $2\Gamma$, so $\epsilon_n \in \Gamma$ and $Z \in H$. The $\epsilon_n$ increase strictly to $\frac12$, and $\epsilon_1 = (1 - (3 - 2\sqrt2))/2 = \sqrt2 - 1$. The exponents $2 - \lambda^n$ lie in $\Gamma$ and increase strictly to $2$, and the first one is $3 - \sqrt2$. So
$$\operatorname{supp}Z \subseteq [\sqrt2 - 1, \tfrac12), \qquad \operatorname{supp}u_1Z \subseteq [\sqrt2, \tfrac32), \qquad \operatorname{supp}v \subseteq [3 - \sqrt2, 2),$$
and these three intervals are disjoint, since $\sqrt2 < \frac32 < 3 - \sqrt2$. So $\nu(z) = \sqrt2 - 1 > 0$, $\nu(u_1Z + v) = \sqrt2$ and $\nu(v) = 3 - \sqrt2$. Also $Z^2 = \sum_n\sigma_nu^{1 - \lambda^{2n}} = u_1Y$.

(1) The series $Y$ is the series of Section 9.33 with $\delta_n = \lambda^{2n}$ and $c_n = \sigma_n$. Its only recurring class is the class $[1]$ of $g_1 = 1$, so (H0) holds, and $Z = W_{[1]}$ is its class series. By Lemma 9.33.27 with $\Delta = \Gamma$, $\operatorname{dist}(Z, h(B)) = \frac12$, and it is not attained. For $c \in h(B)$ we have $\nu(Z' - c) = \nu(Z - c/(1 + u_1))$, since $\nu(1 + u_1) = 0$. So $\operatorname{dist}(Z', h(B)) = \frac12$, not attained. Since $\nu(v) = 3 - \sqrt2 > \frac12 > \nu(Z' - c)$ for every $c \in B$, we get $\nu(z - c) = \nu(Z' - c)$ for every $c \in B$. So $z$ and $Z'$ have the same approximation type over $B$, and $\operatorname{dist}(z, B) = \frac12$. The element $Z'$ is algebraic over $B$, so its type is not transcendental (Lemma 3.58.4, parts 2 and 3). The distance is finite, so the type is not dense. So the common type of $z$ and $Z'$ over $B$ is algebraic, and $z$ is not dense over $B$.

Now we compute $\tau$. For a finite set $S \subseteq \mathbb{M}_\Gamma$ let $k_S$ be the algebraic closure in $k$ of the field generated over $\mathbb{F}_2$ by the coefficients of the elements of $S$, as in Lemma 9.8.13.

- (i) $v \notin \operatorname{cl}(Y)$. Apply Lemma 9.8.13 with $S = \{Y\}$ and $\theta = v$. Here $k_S$ is the algebraic closure of $\mathbb{F}_2(\sigma_n : n \ge 1)$, and the coefficients $r_n$ of $v$ at the exponents $2 - \lambda^n$ are algebraically independent over $k_S$.
- (ii) $Y \notin \operatorname{cl}(v)$. Apply Lemma 9.8.13 with $S = \{v\}$ and $\theta = Y$, with the exponents $-\lambda^{2n}$ that increase to $0$, and the coefficients $\sigma_n$, which are algebraically independent over the algebraic closure of $\mathbb{F}_2(r_n : n \ge 1)$.
- (iii) $z \notin \operatorname{cl}(Y)$. The field $\operatorname{cl}(Y)$ contains $B^{ac}$, so it contains $Z'$, and it is a field (Lemma 9.8.2, part 1). So $z \in \operatorname{cl}(Y)$ would give $v = z - Z' \in \operatorname{cl}(Y)$, against (i). In particular $z$ is transcendental over $B$.
- (iv) $Y \notin \operatorname{cl}(z)$. Otherwise $\operatorname{cl}(Y) \subseteq \operatorname{cl}(z)$ by Lemma 9.8.2, part 1, so $Z' \in \operatorname{cl}(z)$ and $v = z - Z' \in \operatorname{cl}(z)$. Then $Y$ and $v$ both lie in $\operatorname{cl}(z)$, while neither lies in the closure of the other by (i) and (ii). This contradicts Theorem 9.8.4.

So $(Y, z)$ is a datum of Hahn type, and it is a generalized Hahn datum. By Lemma 9.8.5 with $(s_1, s_2) = (Y, z)$, applied to the field $F^\sharp = K_0(Y, z)$, the field $F^\sharp$ lies in $\operatorname{cl}(u)$ for some $u$ only if $Y \in \operatorname{cl}(z)$ or $z \in \operatorname{cl}(Y)$. By (iii) and (iv) neither holds. Since $\operatorname{cl}(\emptyset) \subseteq \operatorname{cl}(u)$, this gives $\tau(F^\sharp) = 2$, and $\tau(F) = 2$ by Theorem 9.37.5, part 2. With (iii) and the type computed above, $z$ is a member of regime (A) for $B$.

(2) The partial sums of $Z$ lie in $K_0$, and their distances $\epsilon_{n+1}$ to $Z$ increase to $\frac12$. Also $K_0 \subseteq h(B)$. So $\Lambda^* = \operatorname{dist}(Z, K_0) = \frac12$. Condition (a) holds, since $\nu(w) = \sqrt2 \ge \frac12$. Condition (b) fails. The element $a = w/u_1 = Z + v/u_1$ lies in $K_0(w)$, and
$$\nu(Z - a) = \nu(v/u_1) = (3 - \sqrt2) - 1 = 2 - \sqrt2 \ge \tfrac12 = \Lambda^*.$$

(3) Now $\Lambda^{*\prime} = \operatorname{dist}(Z', K_0) = \nu(1 + u_1) + \operatorname{dist}(Z, K_0) = \frac12$, by the normalization after Theorem 9.37.2. Condition (a) holds, since $\nu(v) = 3 - \sqrt2 \ge \frac12$. For (b), let $a \in K_0(v)^{ac}$. Then $a/(1 + u_1) \in K_0(v)^{ac}$, and $\nu(Z' - a) = \nu(Z - a/(1 + u_1))$. Apply Lemma 9.8.13 with $S = \{v\}$ and $\theta = Z$. The exponents $\epsilon_n$ increase to $\frac12$, and the coefficients $\sigma_n^{1/2}$ are algebraically independent over the algebraic closure of $\mathbb{F}_2(r_n : n \ge 1)$, because the $\sigma_n$ are. So $\nu(Z - a/(1 + u_1)) < \frac12$, and (b) holds. Theorem 9.37.12, part 3, gives (P3), and part 2 gives M($F^\sharp$). Proposition 9.37.13 puts $F^\sharp$ in cell 3. Since $\tau(F^\sharp) = 2$, Theorem 9.37.5, part 4, gives M($F^\flat$), and $F^\flat = F$. $\square$

So the open case of the exchange is this: condition (b) fails for every admissible decomposition $z = b + w$, with $b^q = \beta(Y)$ as in Theorem 9.37.12. This case and the question of Section 9.34 stay open.

### Part F. Bases with one recurring class $0$

We return to the bases of Section 9.33, and to the case $R = \{0\}$. After the normalization every $\delta_n$ lies in $p\Gamma_0$, so $Z = Y^{1/p} = \sum_nc_n^{1/p}u^{-\delta_n/p}$ lies in $H$. Proposition 9.33.42 shows that $Z$ is not in the completion of $L$ when the sequence has a finite depth in the powers of $p$, and Section 9.34 shows the same under (NR). The next theorem shows that (NR) always holds. The proof is a short divisibility argument.

**Theorem 9.37.16 ((NR) for every base with $R = \{0\}$).** Let $(\delta_n)$ be as in the Setting of Section 9.33, with $R = \{0\}$, normalized so that every $\delta_n$ lies in $p\Gamma_0$. Then for every $N_0$ there is $n \ge N_0$ such that $\delta_n/p$ is not a sum of finitely many terms of the sequence $(\delta_m)$, with any number $j \ge 1$ of terms and repetition allowed. So there are infinitely many such $n$, and (NR) holds.

Status: a result of this project from the round 28 research notes, checked by the referee report on them. The proof in this section has not had an outside reading.

Lean: `Singularity.T5ConditionNR.theorem_9_37_16` for $\Gamma_0$ with a finite $\mathbb{Z}$-basis, and `Singularity.T5ConditionNR.conditionNR_of_recurringEqZero` for $\Gamma_0$ free of finite rank (tamnd/singularity-lean#1032). The core of the proof is `Singularity.T5ConditionNR.exists_not_isSumOfTerms`. Lean does not assume the normalization: `Singularity.T5ConditionNR.eventually_mem_pPow_one` proves that all but finitely many $\delta_n$ lie in $p\Gamma_0$ when $R = \{0\}$. The step $\bigcap_lp^l\Gamma_0 = 0$ is `Singularity.T5ConditionNR.eq_zero_of_forall_mem_pPow`. In Lean $\Gamma_0$ is any subgroup of $\mathbb{R}$ with a finite basis, and the Lean index $n$ is the handbook index $n + 1$.

*Proof.* Suppose that there is $N_0$ such that for every $n \ge N_0$
$$\frac{\delta_n}p = \delta_{m_1} + \cdots + \delta_{m_j}$$
for some $j \ge 1$ and some indices $m_1, \dots, m_j$. Every term is positive and at most $\delta_n/p < \delta_n$, and the sequence decreases, so $m_i > n \ge N_0$ for every $i$. We show by induction on $l \ge 1$ that $\delta_n \in p^l\Gamma_0$ for every $n \ge N_0$. For $l = 1$ this is the normalization. Assume it for $l$. For $n \ge N_0$ the number $\delta_n/p$ is a sum of terms $\delta_{m_i}$ with $m_i \ge N_0$, and each of them lies in $p^l\Gamma_0$. So $\delta_n/p \in p^l\Gamma_0$, and $\delta_n \in p^{l+1}\Gamma_0$. This completes the induction. Hence $\delta_{N_0}$ lies in $\bigcap_lp^l\Gamma_0$. This intersection is $0$, because $\Gamma_0$ is free of finite rank. This contradicts $\delta_{N_0} > 0$. So for every $N_0$ some $n \ge N_0$ has $\delta_n/p$ not a finite sum of terms. These $n$ form an infinite set, and they witness (NR) for every $D$. $\square$

**Corollary 9.37.17 (regime (A) over every base with $R = \{0\}$).** Let $(\delta_n)$ be as in Theorem 9.37.16, and put $Z = Y^{1/p}$. Then $Z$ is not in the completion of $L$. Moreover $\nu(Z - c) \le 0$ for every $c$ in the completion of $L$, so $\operatorname{dist}(Z, L) = 0$, and it is not attained. So $L(Z)/L$ is a proper immediate purely inseparable extension that is not in the completion, and regime (A) for $B$ is not empty. Its members include the elements $z = \mu Z + x$ of Corollary 9.33.41, part 2, with $\Lambda' = \nu(\mu) \in \Gamma_0$.

Status: a result of this project from the round 28 research notes, checked by the referee report on them. It removes the hypothesis of finite depth from Proposition 9.33.42 and the hypothesis (NR) from the corresponding result of Section 9.34. The second sentence, on the distance, was added after the referee report on the research notes of round 30, which asks for it because Theorem 9.41.16 uses it; the proof below already shows it. The proof in this section has not had an outside reading.

Lean: `Singularity.T5HenselInClosure.corollary_9_37_17'` and `Singularity.T5HenselInClosure.corollary_9_37_17_series'` (tamnd/singularity-lean#1051) prove the first claim with no open hypothesis, for $\Gamma_0$ with a finite basis. They apply `Singularity.T5RegimeANonempty.corollary_9_37_17` and `Singularity.T5RegimeANonempty.corollary_9_37_17_series` (tamnd/singularity-lean#1046), which take the statement `Singularity.T5RegimeANonempty.HenselizationInClosure` (Lemma 3.57.1, part 1, for the subfields of `HahnSeries ℝ k`) as a hypothesis, to `Singularity.T5HenselInClosure.henselizationInClosure`, which proves that statement. They give that $Z$ is not in the completion of $L$ and $Z \notin L$, and the second also gives $Z^p = Y$ and $[L(Z) : L] = p$, with the coefficients of $Y$ written as $c_n = a_n^p$. `Singularity.T5RegimeANonempty.not_isInClosure_baseField` proves that $Z$ is not in the completion of $B$, with no open hypothesis. The step of the proof about exponents and supports is in `Singularity.T5ConditionNR` (tamnd/singularity-lean#1032): `finite_rep_of_locFin`, `finite_coeff_ne_zero`, `not_orderTop_sub_pos` and `not_orderTop_sub_pos_of_recurringEqZero`. For the members, `Singularity.T5RegimeANonempty.regimeA_members` gives only the distances (see Proposition 9.33.42). The immediacy of $L(Z)/L$ and the claim that the elements $z$ are members of regime (A) are not in Lean. The bound $\nu(Z - c) \le 0$ of the second sentence is the first conjunct of `Singularity.T5HenselInClosure.corollary_9_37_17'`. The claims that $\operatorname{dist}(Z, L) = 0$ and that it is not attained are not in Lean.

*Proof.* We follow the proof of Proposition 9.33.42 and change one step. The extension $L(Z)/L$ is immediate and purely inseparable of degree $p$ by Proposition 9.33.30, with $\rho_0 = 0$. Suppose that some element of the completion of $L$ has a distance greater than $0$ from $Z$. As in that proof, there is $P = \sum_{j \le d}a_jY^j$ with $a_j \in K_0$ and $\nu(Z - P) > 0$, and $P$ has the coefficient $c_n^{1/p}$ at $-\delta_n/p$ for every $n$. Let $N'$ be the infinite set of $n$ given by Theorem 9.37.16, so that $\delta_n/p$ is not a finite sum of terms of the sequence for $n \in N'$. In that proof $N'$ is the set of $n$ with $\delta_n \notin p^{a+1}\Gamma_0$. The argument of that proof, with this $N'$, gives an infinite subset of $N'$ on which
$$\frac{\delta_n}p = \sum_{i \in T}\delta_{m_i(n)}$$
with a nonempty set $T$ of at most $d$ indices. This contradicts the choice of $N'$. So no element of the completion of $L$ has a distance greater than $0$ from $Z$, that is, $\nu(Z - c) \le 0$ for every $c$ in the completion, and $Z$ is not in the completion. The partial sums $\sum_{n \le M}c_n^{1/p}u^{-\delta_n/p}$ lie in $K_0$, and their distances $-\delta_{M+1}/p$ from $Z$ tend to $0$. So $\operatorname{dist}(Z, L) = 0$. If $\nu(Z - c) = 0$ for some $c \in L$, let $\alpha \in k^\times$ be the leading coefficient of $Z - c$. Then $c + \alpha \in L$ and $\nu(Z - c - \alpha) > 0$, which is false. So the distance is not attained. The last paragraph of the proof of Proposition 9.33.42 then gives $\operatorname{dist}(\mu Z, h(B)) = \nu(\mu)$, not attained, and the members, as in the proof of Corollary 9.33.41, part 2. $\square$

**Example 9.37.18 (two sequences of infinite depth).** Let $p = 2$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$ and $\delta_n = (2\sqrt2 - 2)^n = 2^n\lambda^n$ with $\lambda = \sqrt2 - 1$. Then $0 < 2\lambda < 1$, so the sequence decreases strictly to $0$. Since $\lambda^n \notin 2\Gamma_0$, the term $\delta_n$ lies in $2^n\Gamma_0$ and not in $2^{n+1}\Gamma_0$. So every $\delta_n$ lies in $2\Gamma_0$, and $R = \{0\}$. For every $a$, all but finitely many $\delta_n$ lie in $2^a\Gamma_0$, so the depth of Proposition 9.33.42 is infinite, and that proposition does not apply. The conjugate of $2\sqrt2 - 2$ is $-2\sqrt2 - 2 < 0$. The criterion of Section 9.34 for geometric sequences in a real quadratic field asks for a conjugate of the ratio that is at least $1$, so it does not apply either. Theorem 9.37.16 and Corollary 9.37.17 cover this sequence. The same depth statement holds for $\delta_n = (6 - 3\sqrt3)^n$ with $p = 3$ and $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt3$, since $2 - \sqrt3$ is a unit. That sequence was already covered by Section 9.34, because the conjugate $6 + 3\sqrt3$ is greater than $1$.

Status: a result of this project from the round 28 research notes, checked by the referee report on them, after a repair, which we apply: the sequence $(6 - 3\sqrt3)^n$ is not a new case. The notes and the referee checked the depths with exact arithmetic for small $n$.

Lean: the claims on the first sequence are in `Singularity.T5ConditionNR` (tamnd/singularity-lean#1032): `exSeq_isExponentSeq`, `exSeq_mem_pPow` and `exSeq_not_mem_pPow` (the depth), `exSeq_recurringEqZero` ($R = \{0\}$), `exSeq_eventually_mem_pPow` (the depth of Proposition 9.33.42 is infinite) and `exSeq_conditionNR`. The comparison with Section 9.34 is `Singularity.T5RegimeANonempty.exSeq_conj_neg` (tamnd/singularity-lean#1046). The claims on the second sequence are `seq3_isExponentSeq`, `seq3_mem_pPow`, `seq3_not_mem_pPow`, `seq3_recurringEqZero`, `seq3_eventually_mem_pPow` and `seq3_not_isSumOfTerms`, in `Singularity.T5RegimeANonempty`. Here `seq3_not_isSumOfTerms` uses `not_isSumOfTerms_of_conj`, which is Theorem 9.34.19, part 3. For these sequences, Corollary 9.37.17 is proved in Lean with no open hypothesis, as `Singularity.T5HenselInClosure.corollary_9_37_17'` (tamnd/singularity-lean#1051).

The members of regime (A) over these bases have the form $z = \mu Z + w$. Those with conditions (a) and (b) for some decomposition have M by Theorem 9.37.12, and that theorem adds the decompositions with $Y^{1/q}$ for $q = p^e$.

### What stays open

1. FIN at $E$ and at $U$ on (O2), and statement (b) of Corollary 9.19.6. By Proposition 9.37.10, statement (b) is the statement that no generalized Hahn datum with $F^\sharp$ in (O2) has (G2).
2. The classes (O1-K) and (O1-W) of Theorem 9.11.17.
3. The question of Section 9.34: over a base with one recurring class $\rho_0 \ne 0$, is every $b \in B^{ac}$ with $\operatorname{dist}(b, h(B))$ finite and not attained of the form $\beta(Z) + c$, with $\beta$ a Moebius transformation over $K_0$ and $c$ in the completion of $h(B)$? Corollary 9.44.5 answers it with no.
4. Members of regime (A) for which condition (b) of Theorem 9.37.12 fails for every admissible decomposition. For them M still holds if $Y$ has transcendental type over $K_0(z)$, by (P2).
5. The cell of the flat field $F^\flat$ in Proposition 9.37.13 and Remark 9.37.14. A cell 4 answer would answer Question 9.8.26. Section 9.61 puts the flat fields of Remark 9.37.14 and Example 9.37.15 in cell 3 (Corollary 9.61.12, parts 1 and 2), and those of Proposition 9.37.13 when condition (W) of Theorem 9.61.10 holds (Corollary 9.61.12, part 4). It stays open for the data of Proposition 9.37.13 with $\tau(F^\sharp) = 2$ that fail (W).
6. The bases with $0 \in R$ and $|R| \ge 2$ (Remark 9.33.35). The divisibility argument of Theorem 9.37.16 does not apply, because $Y_0$ is a partial sum of $Y$ and not a function of $Y$. Section 9.41 proves the inseparable half for $|R| \ge 3$, and for $R = \{0, \rho_1\}$ under a hypothesis on $W_0$ (Theorem 9.41.13). Section 9.57 shows that this hypothesis is necessary (Proposition 9.57.3) and that it holds under the condition (GEN) on the coefficients (Proposition 9.57.4). Under (GEN), $L$ is algebraically maximal (Corollary 9.57.5). For the bases of Theorem 9.57.7 the Artin-Schreier half fails.
7. Sequences without (SEP). Section 9.57 decides them under (GEN) when $|R| \ge 2$ (Corollary 9.57.5).
8. Case B for $p \ge 3$ (Remark 9.33.34). Section 9.41 settles it under (H0) and (H2), for every prime (Theorem 9.41.4 and Corollary 9.41.5). The form of Corollary 9.33.53 for $p \ge 3$, which was needed for M on data of Hahn type with $\tau \le 1$ outside regime (A), is Corollary 9.39.8, part 1.
9. Bases of irrational breadth (Remark 9.37.8): their algebraic maximality and their regime (A). Section 9.57 computes the distances of the series $W_\rho$ (Proposition 9.57.14) and proves the inseparable half in $Y$-degree at most $1$ when $\lambda \notin \mathbb{Q}\Gamma$ and $|R| \ge 2$ (Theorem 9.57.15). Whether every field of (O2) has a first generator $W$ inside $F^h$ with $\operatorname{dist}(W, K_0) \in \Gamma$.
10. Whether a field of (O2) has a valued embedding into $H$ over $E$ with $t_1 \mapsto y(t_1)$, the relative form of Question 9.23.11, part 1.

### Exercises

1. Let $s$ be transcendental over $K_0$ with $K_0(s)/K_0$ immediate and $\operatorname{dist}(s, K_0) < \infty$. Show that $\nu(s) < \operatorname{dist}(s, K_0)$. *Hint:* $0 \in K_0$, and the supremum is not attained by Lemma 9.2.2.
2. Let $y = \sum_nc_nu^{e_n}$ be as in Theorem 9.37.2, part 3. Show that $\operatorname{dist}(1/y, K_0) = \lambda - 2e_1$. *Hint:* $\nu(y) = e_1$; use the proof of Proposition 9.37.3.
3. Let $L$ be a field of characteristic $p$, and let $c \in L$ be such that $X^p - X - c$ has no root in $L$. Show that the polynomial is irreducible over $L$. *Hint:* the roots are $\theta + i$ with $i \in \mathbb{F}_p$; if a factor has degree $d$ with $0 < d < p$, the sum of its roots is $d\theta + i'$ and lies in $L$.
4. In Theorem 9.37.5, show directly that $[F : F^\flat] = p$. *Hint:* over $C = K_0(Y + z)$ the element $Y$ is transcendental, and $\varphi$ is a rational function of degree $p$.
5. In Example 9.37.15, show that the decomposition $z = Z + w$ with $w = u_1Z + v$ gives $K_0(Y, z) = K_0(z, w^2)$, although (b) fails for it. *Hint:* Theorem 9.37.12, part 1, does not use (a) or (b).
6. Let $\delta_n = (2\sqrt2 - 2)^n$ and $p = 2$, as in Example 9.37.18. Show directly that for every $n$ the number $\delta_n/2$ is not a sum of terms $\delta_m$. *Hint:* $\delta_n/2 \in 2^{n-1}\Gamma_0 \setminus 2^n\Gamma_0$, and every term $\delta_m$ of such a sum has $m > n$, so it lies in $2^{n+1}\Gamma_0$.
7. Show that Theorem 9.37.16 needs that $\Gamma_0$ is free of finite rank. *Hint:* in $\mathbb{Z}[\frac12] \subseteq \mathbb{R}$ with $p = 2$, the sequence $\delta_n = 2^{-n}$ has $\delta_n/2 = \delta_{n+1}$ for every $n$.
8. Check the identities of Remark 9.37.14 in characteristic $2$: $s = t_2^2 + t_1$, $Z = \rho(s^{1/2} + w)$, and the formula for $t_2$. *Hint:* $Z^2 = u_1Y$, so $Y = Z^2/u_1$ and $s = Z^2(1 + u_1)/u_1 + w^2$.

### What this section does not prove

1. It does not prove that (O2) is empty, and it does not find a field of (O2). Target T5 stays open.
2. It does not prove FIN at either base on (O2), and it does not prove statement (b) of Corollary 9.19.6. It does not decide whether some generalized Hahn datum in (O2) has (G2).
3. It does not remove the two differences of Remark 9.37.8. It does not prove that $\lambda_1 \in \Gamma$ can be reached, and it does not embed $F^h$ into $H$ over $E$.
4. It does not decide the cell of $F^\flat$ in Proposition 9.37.13, and so it does not answer Question 9.8.26.
5. It does not answer the question of Section 9.34, and it does not treat members of regime (A) for which (b) fails for every decomposition.
6. It does not treat the bases with $0 \in R$ and $|R| \ge 2$, sequences without (SEP), Case B for $p \ge 3$, or bases of irrational breadth. Section 9.41 treats Case B (Theorem 9.41.4) and part of the bases with $0 \in R$ (Theorem 9.41.13). Section 9.57 decides the bases with $|R| \ge 2$ under the condition (GEN) on the coefficients (Corollary 9.57.5), and it treats part of the bases of irrational breadth (Theorem 9.57.15).

### The next step

Four steps are in order. First, decide the type of $Y$ over $K_0(z)$, that is the pair (P2) of Theorem 9.37.12, for the members of regime (A) of Section 9.34 and for a member where (b) fails for the natural decomposition. Second, test the question of Section 9.34 over $L(Z)$ with the Artin-Schreier extension given by a root of $X^2 - X - u^{-\gamma}Z$, with $2\gamma > 1$ and $\nu(u^{-\gamma}Z) \in 2\Gamma_0$, for $\delta_n = \lambda^{2n}$: is this extension immediate? Section 9.41 answers this test in the negative, for every $p$ (Theorem 9.41.9). Third, extend the base theory of Section 9.33 to bases of irrational breadth. Fourth, decide (G2) of Proposition 9.37.10 for the members of regime (A) of Section 9.34.

### Status

- Definition 9.37.1, Theorem 9.37.2, Proposition 9.37.3, Lemma 9.37.4, Theorem 9.37.5, Corollary 9.37.6, Theorem 9.37.7, Corollary 9.37.9, Proposition 9.37.10, Theorem 9.37.12, Proposition 9.37.13, Example 9.37.15, Theorem 9.37.16, Corollary 9.37.17 and Example 9.37.18 are results of this project from the round 28 research notes. The referee report on those notes checked them, and we apply its repairs.
- Remarks 9.37.8, 9.37.11 and 9.37.14 are discussions from the same notes, checked by the same report. Their open points are open.
- Theorem 9.37.2 and Theorem 9.37.5 use [Kuh10, Theorem 1.1] through (D) of Section 9.23. Proposition 9.37.10 does not use the clauses of Corollary 9.19.6, part 3, that are relative to [Ax70].
- The upper bound $\lambda_1 \le 0$ in Corollary 9.37.6 and the restriction to $\tau = 2$ in Corollary 9.37.9 come from the referee report.
- The notes contain heuristic remarks on another choice of the first generator and on an iteration of the exchange. They are not results, and this section does not use them.
- Theorem 9.37.16 is in Lean (tamnd/singularity-lean#1032), and so is Example 9.37.18 (tamnd/singularity-lean#1032 and #1046). The claim of Corollary 9.37.17 that $Z$ is not in the completion of $L$ is proved in Lean with no open hypothesis, as `corollary_9_37_17'` and `corollary_9_37_17_series'` (tamnd/singularity-lean#1051), because #1051 proves `HenselizationInClosure` (Lemma 3.57.1, part 1). The immediacy of $L(Z)/L$ and the members of regime (A) are not in Lean. The Lean lines give the details.
- Exercises 6 and 7 are in Lean, in `Singularity.T5ConditionNR` (tamnd/singularity-lean#1032). Exercise 6 is `exSeq_not_isSumOfTerms`. Exercise 7 is `halfSeq_recurringEqZero`, `not_halfSeq_conditionNR` and `dyadic_no_finite_basis`. None of the other statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section shows that the Hahn route of Sections 9.20, 9.23 and 9.33 is not a special family. Two observations make this work. The first is that a transcendental element of $F^h$ with finite distance to $K_0$ has a canonical Hahn series, because $K_0^h$ is algebraically maximal by Kuhlmann's generalized stability theorem [Kuh10]. The second is that the automorphism $Y \mapsto Y + 1$, which Section 9.33 used for $p = 2$, works for every $p$ and every series whose distance to $K_0$ is at most $0$, and that it gives an Artin-Schreier descent that keeps the henselization. The common coordinate lemma then transfers M in both directions, through Theorem 9.4.6. The Frobenius exchange is the one place where the structure of the center $b$ enters, and Example 9.37.15 shows that its condition (b) is a property of the decomposition. The divisibility argument of Theorem 9.37.16 is elementary. A referee of the project checked the notes and asked for the repairs that are in this text.

- [Ax70] J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417-428. Used: only to mark the clauses of Corollary 9.19.6, part 3, that rest on it. Proposition 9.37.10 does not use them.
- [EP] A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: henselizations are separable algebraic, in Remark 9.37.11, and the conjugacy theorem, through Theorem 9.23.1, in Theorem 9.37.2, part 4.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the facts (K3) and (K4) on pseudo Cauchy sequences, in Theorem 9.37.2 and Theorem 9.37.5, and the algebraic closedness of $\mathbb{M}_\Gamma$.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, through (D) of Section 9.23, for the algebraic maximality of $K_0^h$ in Theorem 9.37.2.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations in rank one lie in the completion, and immediate extensions.
