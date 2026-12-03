---
title: Examples of the p-degree of the completion
nodes: []
sources: [Kap42, Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Examples of the p-degree of the completion

This section computes the pair $(s, d)$ for explicit fields in the Setting, where $s = \dim_{\mathbb{F}_p}\Gamma_F/p\Gamma_F$ and $[\hat F : \hat F^p] = p^d$ as in Lemma 6.1.3. It answers Question 6.6.14 and the first part of Question 6.6.13 with no. Theorem 6.10.15 gives a field with $m = 1$, $s = 0$ and $d = 2$, so $d > s + 1$. Corollary 6.10.17 gives for each $m \ge 1$ a field with $s = m - 1$ and $d = m + 1$. Theorem 6.10.20 gives a field with $m = 1$, $s = 0$, $d = 1$ and $F \subseteq C_x$, so $F \subseteq C_x$ does not give $d = s$. For $m = 1$ the section shows which pairs $(s, d)$ occur (Proposition 6.10.21 to Theorem 6.10.25).

All fields of this section have the form $k(x, t)$ or $k(x_1, \dots, x_m, t)$. For such a field HR($F$) holds trivially. So the section gives no new case of HR($F$), and no case of local uniformization. It gives facts on the invariant $d$ and answers to questions on it.

The tools are elementary. A derivation of a dense subfield that lowers the values by at most a constant extends to the completion and is $0$ on $\hat F^p$ (Lemma 6.10.6). A finite distance of $u$ to the algebraic closure of $K$ gives such a bound for the derivation $d/du$ of $K(u)$ (Lemma 6.10.7). For the first example the bounds come from an explicit basis of key polynomials (Lemma 6.10.13).

### Conventions

In this section $k$ is algebraically closed of characteristic $p > 0$, unless a statement says otherwise. Let $G \subseteq \mathbb{R}$ be a subgroup, and let $y$ be a symbol. The *Hahn field* $k((y^G))$ is the set of the formal sums $w = \sum_{\gamma \in G}a_\gamma y^\gamma$ with $a_\gamma \in k$ whose support $\operatorname{supp}(w) = \{\gamma : a_\gamma \ne 0\}$ is well ordered. We put $\nu(w) = \min\operatorname{supp}(w)$ and $\nu(0) = \infty$. For a subgroup $\Delta \subseteq G$ we write $H_\Delta$ for the set of the elements of $k((y^G))$ with support in $\Delta$. For $m = 1$ we use $G = \mathbb{Q}$ and write $x$ for $y$, so $H = k((x^{\mathbb{Q}}))$. For a set $A$ in a valued field and an element $c$ we put $\operatorname{dist}(c, A) = \sup_{a \in A}\nu(c - a)$, as in Section 6.8.

**Lemma 6.10.1 (the Hahn field).** Let $k$ be a perfect field of characteristic $p$, let $G \subseteq \mathbb{R}$ be a subgroup, and let $H = k((y^G))$.

1. With the sum and the product of series, $H$ is a field. In a product, the coefficient at each exponent is a finite sum. The map $\nu$ is a valuation of rank one, trivial on $k$, with the value group $G$ and the residue field $k$. For each subgroup $\Delta \subseteq G$ the set $H_\Delta$ is a subfield of $H$ with the value group $\Delta$.
2. The field $H$ is complete.
3. For $w = \sum_\gamma a_\gamma y^\gamma \in H$ we have $w^p = \sum_\gamma a_\gamma^py^{p\gamma}$.
4. Let $\gamma_1, \dots, \gamma_m \in G$ be linearly independent over $\mathbb{Q}$, put $x_i = y^{\gamma_i}$, and let $S \subseteq \{1, \dots, m\}$ with $\gamma_i/p^n \in G$ for each $i \in S$ and $n \ge 0$. Put $x_i^{1/p^n} = y^{\gamma_i/p^n}$. Let $\Sigma_S$ be the set of the elements of $H$ with support in the group $\Gamma_S$ of Section 6.2 and with finitely many elements of the support below each real bound. Then $\Sigma_S$ is a subfield of $H$, it is closed in $H$, and it is the closure in $H$ of the field $K_S$ of Section 6.2. It is the field $\Sigma_S$ of Lemma 6.2.6. The same holds for $G = \mathbb{Q}$, $m = 1$, $\gamma_1 = 1$ and the group $\mathbb{Z}[1/\ell]$ for a prime $\ell \ne p$ in place of $\Gamma_S$: the field $R_\ell$ of Example 6.6.12 is a closed subfield of $H$, and it is the closure of $k(x^{1/\ell^n} : n \ge 0)$.
5. Let $k$ be algebraically closed, let $\bar H$ be an algebraic closure of $H$, and let $\Omega_H$ be a completion of $\bar H$. The valuation $\nu$ has exactly one extension to $\bar H$, and $\Omega_H$ is algebraically closed, with the value group $\mathbb{Q}G$ and the residue field $k$. Let $F \subseteq H$ be a subfield in the Setting, and let $\hat F$ be its closure in $H$. Let $A$ be the algebraic closure of $\hat F$ in $\Omega_H$, and let $\Omega_F$ be the closure of $A$ in $\Omega_H$. Then $(\Omega_F, \nu)$ is a field $\Omega$ of Section 6.6 for $F$. For each subfield $K \subseteq \hat F$, the algebraic closure of $K$ in $\Omega_F$ is the algebraic closure of $K$ in $\Omega_H$, the closures of this field in $\Omega_F$ and in $\Omega_H$ are equal, and for $u \in \Omega_F$ the distance of $u$ to it is the same in both fields.

Status: part 1 is quoted in its first two sentences (H. Hahn; see [Kap42]), as in Example 6.2.7. The rest is elementary, and we give the proof. Parts 2 and 3 had one line by line check inside the project by a reader of the project who did not write them, and no false step was found. Parts 4 and 5 in this form, and the proof of the last sentence of part 1, are new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* (1) That $H$ is a field and that the coefficients of a product are finite sums is the theorem of Hahn that Example 6.2.7 quotes [Kap42]. Its proof also shows that for well ordered subsets $B, B' \subseteq G$ the set $B + B'$ is well ordered and each of its elements has only finitely many representations $b + b'$. Let $w, w' \in H$ be nonzero. Each pair of exponents of $w$ and $w'$ other than $(\nu(w), \nu(w'))$ has a sum larger than $\nu(w) + \nu(w')$. So the coefficient of $y^{\nu(w) + \nu(w')}$ in $ww'$ is the product of the two least coefficients, which is not $0$, and no smaller exponent occurs. So $\nu(ww') = \nu(w) + \nu(w')$. Clearly $\nu(w + w') \ge \min(\nu(w), \nu(w'))$. So $\nu$ is a valuation, with real values, so of rank one. It is trivial on $k$, and $\nu(y^\gamma) = \gamma$, so the value group is $G$. An element of value $0$ is $a_0 + u$ with $a_0 \in k^\times$ and $\nu(u) > 0$, so its residue is the residue of $a_0$, and the residue field is $k$. The supports of a sum and of a product of elements of $H_\Delta$ lie in $\Delta$, so $H_\Delta$ is a subring of $H$. It is the Hahn field $k((y^\Delta))$, which is a field by the same theorem. So the inverse in $H_\Delta$ of a nonzero element is its inverse in $H$, and $H_\Delta$ is a subfield. It contains $y^\gamma$ for each $\gamma \in \Delta$, so its value group is $\Delta$.

(2) Let $(w_n)$ be a Cauchy sequence in $H$, and let $b \in \mathbb{R}$. For large $n$ and $n'$ we have $\nu(w_n - w_{n'}) > b$, so $w_n$ and $w_{n'}$ have the same coefficient at each $\gamma \le b$. Let $a_\gamma$ be this eventual coefficient, and let $w = \sum_\gamma a_\gamma y^\gamma$. For each bound $b$, the part of $\operatorname{supp}(w)$ below $b$ is the part below $b$ of $\operatorname{supp}(w_n)$ for some $n$, so it is well ordered. A subset $T$ of $\mathbb{R}$ whose part below each bound is well ordered is well ordered: a nonempty subset $T' \subseteq T$ has an element $\tau$, and $T' \cap (-\infty, \tau]$ lies in the part of $T$ below $\tau + 1$, so it has a least element, which is the least element of $T'$. So $w \in H$, and $\nu(w - w_n) > b$ for large $n$. So $w_n$ converges to $w$.

(3) The coefficient of $y^\delta$ in $w^p$ is the sum of the products $a_{\gamma_1}\cdots a_{\gamma_p}$ over the set $T_\delta$ of the tuples $(\gamma_1, \dots, \gamma_p)$ of elements of $\operatorname{supp}(w)$ with $\gamma_1 + \dots + \gamma_p = \delta$. This set is finite: by part 1 and induction on the number of factors, a sum of finitely many well ordered sets is well ordered, and each of its elements has only finitely many representations. The cyclic shift $(\gamma_1, \dots, \gamma_p) \mapsto (\gamma_2, \dots, \gamma_p, \gamma_1)$ acts on $T_\delta$ and does not change the product. Its order is the prime $p$, so each orbit has $p$ elements or $1$ element. An orbit of $p$ elements contributes $p$ times one product, that is $0$. The fixed tuples are the constant tuples $(\gamma, \dots, \gamma)$ with $p\gamma = \delta$, and such a tuple contributes $a_\gamma^p$. So the coefficient of $y^\delta$ in $w^p$ is $a_{\delta/p}^p$, with $a_{\delta/p} = 0$ when $\delta/p$ is not in the support.

(4) Lemma 6.2.6, parts 1 and 2, says that $\Sigma_S$ with the sum and the product of series is a complete valued field of rank one, that the finite sums are dense in it, and that they form a ring with the field of fractions $K_S$. The sum and the product of $\Sigma_S$ are the restrictions of those of $H$, because both are given by the same finite sums of coefficients. So $\Sigma_S$ is a subring of $H$ and a field, and its inverses are the inverses in $H$. Its valuation is the restriction of $\nu$. A complete subset of a metric space is closed, so $\Sigma_S$ is closed in $H$. It contains $K_S$ as a dense subfield. So $\Sigma_S$ is the closure of $K_S$ in $H$. The element $y^{\gamma_i/p^n}$ is the unique $p^n$-th root of $x_i$ in $H$, because $p$-th roots are unique in characteristic $p$. For $R_\ell$ the same argument applies with Example 6.6.12, which says that the proofs of Lemma 6.2.6, parts 1 and 2, apply word for word with $\mathbb{Z}[1/\ell]$.

(5) By part 2 the field $H$ is complete of rank one, so it is henselian by (F5), and $\nu$ has exactly one extension to $\bar H$ by fact (b) of Section 3.45. By (F6) the field $\Omega_H$ is algebraically closed, with the value group $\mathbb{Q}G$ and the residue field $k$. The field $\hat F$ is a closure in the complete field $H$, so it is complete, and so it is henselian by (F5). The field $A$ is algebraically closed, because $\Omega_H$ is, and it is algebraic over $\hat F$. So $A$ is an algebraic closure of $\hat F$, and the restriction of $\nu$ to it is the unique extension of the valuation of $\hat F$. The field $\Omega_F$ is complete and $A$ is dense in it, so $\Omega_F$ is a completion of $A$. This is the definition of $\Omega$ in Section 6.6. Two such fields are isomorphic over $\hat F$ by an isomorphism that keeps the values: two algebraic closures of $\hat F$ are isomorphic over $\hat F$, the isomorphism keeps the values by the uniqueness of the extension, and it extends to the completions. Such an isomorphism maps algebraic closures, closures and distances to the same objects, so these objects do not depend on the choice. Let $K \subseteq \hat F$ and let $u \in \Omega_H$ be algebraic over $K$. Then $u$ is algebraic over $\hat F$, so $u \in A \subseteq \Omega_F$. So the algebraic closure of $K$ in $\Omega_H$ lies in $\Omega_F$, and it is the algebraic closure of $K$ in $\Omega_F$. The field $\Omega_F$ is complete, so closed in $\Omega_H$, and the two closures of this field are equal. The distance is computed with the same elements and the same valuation. $\square$

From now on, for a subfield $F \subseteq H$ we write $\hat F$ for its closure in $H$; it is a completion of $F$. We compute algebraic closures, the fields $C_K$ and distances in $\Omega_H$. By part 5 they are the objects of Sections 6.6 and 6.8. For a subfield $K$ we write $\tilde K$ for its algebraic closure in $\Omega_H$ and $C_K$ for the closure of $\tilde K$, and $C_x = C_{k(x)}$. For $m = 1$ we write $k((x)) = \Sigma_\emptyset$ and $P = \Sigma_{\{1\}}$, with $\gamma_1 = 1$. By part 4 and Lemma 6.2.6, $k((x))$ is the closure of $k(x)$, with the value group $\mathbb{Z}$, and $P$ is the closure of $k(x^{1/p^n} : n \ge 0)$, with the value group $\mathbb{Z}[1/p]$. By Lemma 6.2.6, part 3, $P$ is perfect. Both lie in $C_x$, because $x^{1/p^n}$ is algebraic over $k(x)$.

The distance to a set equals the distance to its closure. Indeed, let $a$ lie in the closure of $A$, and let $c$ be a real number with $c \le \nu(u - a)$. Take $a' \in A$ with $\nu(a - a') > c$. Then $\nu(u - a') \ge c$. So $\operatorname{dist}(u, A)$ is at least the distance to the closure, and the other inequality is clear. Also $u \in C_K$ if and only if $\operatorname{dist}(u, \tilde K) = \infty$.

### Value groups and a cyclic value group

**Lemma 6.10.2 (value groups).** Let $\Gamma \subseteq \mathbb{R}$ be a subgroup.

1. If $\Gamma = \mathbb{Z}[1/p]$, then $\Gamma = p\Gamma$, so $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = 0$.
2. If $1 \in \Gamma \subseteq \mathbb{Z}[1/\ell]$ for a prime $\ell \ne p$, then $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = 1$.
3. If $1, \gamma_2, \dots, \gamma_m$ are linearly independent over $\mathbb{Q}$ and $\Gamma = \mathbb{Z}[1/p] \oplus \bigoplus_{i = 2}^m\mathbb{Z}\gamma_i$, then $\dim_{\mathbb{F}_p}\Gamma/p\Gamma = m - 1$.

Status: elementary. We give the proof, and we do not claim it as a result of the project. Parts 1 and 2 had one line by line check inside the project by a reader of the project who did not write them, and no false step was found. Part 3 in this form had no check by a second person.

This statement is not in Lean.

*Proof.* (1) Each element $a/p^e$ of $\mathbb{Z}[1/p]$ is $p$ times $a/p^{e+1} \in \mathbb{Z}[1/p]$.

(2) If $1 = p\gamma$ with $\gamma \in \Gamma$, then $1/p = a/\ell^e$ for integers $a$ and $e \ge 0$, so $\ell^e = pa$, and the prime $p$ divides $\ell^e$. This is false, because $\ell \ne p$. So the class of $1$ is not $0$, and the dimension is at least $1$. Let $\alpha, \beta \in \Gamma$. Both are rational numbers, say $\alpha = a/b$ and $\beta = c/e$ with $b, e \ne 0$. Then $bc\alpha = ac = ae\beta$. If $(bc, ae) = (0, 0)$, then $\alpha = 0$ or $\beta = 0$. In each case there are integers $(r, q) \ne (0, 0)$ with $r\alpha = q\beta$. Divide them by their greatest common divisor. Then $p$ does not divide both, and the reduction modulo $p$ gives a nontrivial linear relation between the classes of $\alpha$ and $\beta$ over $\mathbb{F}_p$. So any two classes are linearly dependent, and the dimension is at most $1$.

(3) The sum is direct, because $1, \gamma_2, \dots, \gamma_m$ are linearly independent over $\mathbb{Q}$. So $\Gamma/p\Gamma$ is the direct sum of $\mathbb{Z}[1/p]/p\mathbb{Z}[1/p] = 0$ (part 1) and of $m - 1$ copies of $\mathbb{Z}/p\mathbb{Z}$. $\square$

**Lemma 6.10.3 (a cyclic value group).** Let $(F, \nu)$ be in the Setting with $m = 1$, and assume that $\Gamma_F = \mathbb{Z}\gamma$ with $\gamma > 0$. Let $\pi \in F$ with $\nu(\pi) = \gamma$. Then the map $k((T)) \to \hat F$, $\sum_{n \ge n_0}a_nT^n \mapsto \sum_{n \ge n_0}a_n\pi^n$, is an isomorphism of fields that multiplies the values by $\gamma$, the set $\{\pi\}$ is a $p$-basis of $\hat F$, and $s = d = 1$.

Status: elementary. We give the proof, and we do not claim it as a result of the project. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The proof that the map is a homomorphism of fields is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* The elements of $k^\times$ have the value $0$, so a nonzero Laurent polynomial $\sum_na_n\pi^n$ has distinct values at its nonzero terms, and its value is $\gamma$ times the least $n$ with $a_n \ne 0$. So the map $\varphi$ from the ring $k[T, T^{-1}]$ to $\hat F$ with $T \mapsto \pi$ is an injective ring map with $\nu(\varphi(f)) = \gamma\operatorname{ord}_T(f)$. It extends to the field $k(T)$, with $\nu(\varphi(f/g)) = \gamma(\operatorname{ord}_T(f) - \operatorname{ord}_T(g))$. So $\varphi$ is uniformly continuous for the $T$-adic topology, and it extends by continuity to the completion $k((T))$ of $k(T)$. The extension is a ring map, because sums and products are continuous, it multiplies the values by $\gamma$, and it maps $\sum_{n \ge n_0}a_nT^n$ to the convergent series $\sum_{n \ge n_0}a_n\pi^n$. Its image is complete, so it is closed in $\hat F$. It is also dense. Let $w \in \hat F^\times$. By (F4) the value group of $\hat F$ is $\mathbb{Z}\gamma$ and its residue field is $k$, so $\nu(w) = n\gamma$ for some $n$, and the residue of $w\pi^{-n}$ is some $a \in k^\times$. Then $\nu(w - a\pi^n) > n\gamma$, so $\nu(w - a\pi^n) \ge (n + 1)\gamma$. Repeat this with $w - a\pi^n$. This gives elements of the image whose distances to $w$ tend to $\infty$. So the map is onto. The ring $k((T))$ has $k((T))^p = k((T^p))$, because the Frobenius map is a continuous ring map and $k$ is perfect. Split a series by the classes of its exponents modulo $p$. Then $k((T)) = \bigoplus_{i < p}T^ik((T^p))$, so $\{T\}$ is a $p$-basis, and $d = 1$. The group $\mathbb{Z}\gamma/p\mathbb{Z}\gamma$ has $p$ elements, so $s = 1$. $\square$

### Derivations and the derivation test

A *derivation* of a ring $R$ into a ring $N \supseteq R$ is an additive map $D$ with $D(fg) = fDg + gDf$. For $D$ and a polynomial $g = \sum_jb_jX^j$ with coefficients in $R$ we write $g^D = \sum_j(Db_j)X^j$ and $g'$ for the formal derivative.

**Lemma 6.10.4 (derivations).** Let $N$ be a field.

1. Let $R \subseteq N$ be a domain with the field of fractions $K \subseteq N$, and let $D \colon R \to N$ be a derivation. Then $D$ has exactly one extension to a derivation $K \to N$, namely $D(f/g) = (gDf - fDg)/g^2$.
2. Let $K \subseteq N$ be a subfield, $D \colon K \to N$ a derivation, $u \in N$ transcendental over $K$ and $c \in N$. Then $D$ has exactly one extension to a derivation $D' \colon K(u) \to N$ with $D'u = c$. For $g \in K[X]$ it gives $D'(g(u)) = g^D(u) + cg'(u)$.
3. Let $K \subseteq L \subseteq N$ be subfields with $L | K$ separable algebraic, and let $D \colon K \to N$ be a derivation. Then $D$ has exactly one extension to a derivation $L \to N$.
4. Let $G \subseteq \mathbb{R}$, $H = k((y^G))$, $\gamma_1, \dots, \gamma_m$, $x_i = y^{\gamma_i}$ and $M = \Sigma_\emptyset$ be as in Lemma 6.10.1, part 4. Each $\gamma \in \Gamma_\emptyset$ is $\sum_jn_j\gamma_j$ with unique integers $n_j$. For $w = \sum_\gamma a_\gamma y^\gamma \in M$ put $\partial_iw = \sum_\gamma n_ia_\gamma y^{\gamma - \gamma_i}$. Then $\partial_i$ is a $k$-linear derivation of $M$, $\partial_ix_j = 1$ for $j = i$ and $0$ otherwise, and $\nu(\partial_iw) \ge \nu(w) - \gamma_i$ for each $w \in M^\times$. On $k(x_1, \dots, x_m)$ it is the partial derivative $\partial/\partial x_i$.

Status: parts 1 to 3 are standard, and part 4 is elementary. We give the proofs, and we do not claim them as results of the project. The lemma is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* (1) If an extension exists, then $D(g \cdot f/g) = Df$ gives the formula, so it is unique. The formula is well defined. Let $f/g = f_1/g_1$ and $h = f/g$. Apply $D$ to $fg_1 = f_1g$: $g_1Df + fDg_1 = gDf_1 + f_1Dg$. Divide by $gg_1$. This gives $Df/g - hDg/g = Df_1/g_1 - hDg_1/g_1$, so the two values of the formula agree. The formula is additive and satisfies the product rule on $K$; this is a direct computation with fractions.

(2) Uniqueness: a derivation $D'$ with $D'u = c$ satisfies $D'(bu^j) = (Db)u^j + jbu^{j-1}c$, so it is fixed on $K[u]$, and by part 1 on $K(u)$. Existence: define $D'$ on $K[u]$, which is a polynomial ring because $u$ is transcendental, by $D'(g(u)) = g^D(u) + cg'(u)$. It is additive. The coefficient of $X^n$ in a product $gh$ is $\sum_jb_je_{n-j}$, so $(gh)^D = g^Dh + gh^D$, and $(gh)' = g'h + gh'$. So $D'$ satisfies the product rule. Part 1 extends it to $K(u)$.

(3) First let $L = K(z)$ with $z$ separable over $K$, with the minimal polynomial $g$. A derivation $D'$ that extends $D$ satisfies $0 = D'(g(z)) = g^D(z) + g'(z)D'z$, and $g'(z) \ne 0$. So $D'z = -g^D(z)/g'(z)$, and $D'$ is unique. For existence put $c = -g^D(z)/g'(z)$ and define $E(f) = f^D(z) + cf'(z)$ for $f \in K[X]$. As in part 2, $E(fh) = f(z)E(h) + h(z)E(f)$. Also $E(g) = 0$. So $E(gq) = q(z)E(g) + g(z)E(q) = 0$, and $E$ is $0$ on the ideal $gK[X]$. So $E$ induces a map on $K[X]/gK[X] = K(z)$, and this map is a derivation that extends $D$. Now let $L | K$ be separable algebraic. Each finite subextension is $K(z)$ for some $z$, by the theorem of the primitive element. By uniqueness the extensions to two finite subextensions agree on their intersection, so they define a derivation of $L$, and it is unique.

(4) The integers $n_j$ are unique, because the $\gamma_j$ are linearly independent over $\mathbb{Q}$. The support of $\partial_iw$ lies in $\operatorname{supp}(w) - \gamma_i$, so it has finitely many elements below each bound, and $\partial_iw \in M$ with $\nu(\partial_iw) \ge \nu(w) - \gamma_i$. The map is $k$-linear, so $\nu(\partial_iw - \partial_iw') \ge \nu(w - w') - \gamma_i$, and $\partial_i$ is continuous. On monomials $\partial_i(y^\gamma y^\delta) = (n_i + n'_i)y^{\gamma + \delta - \gamma_i} = y^\gamma\partial_iy^\delta + y^\delta\partial_iy^\gamma$, where $n_i$ and $n'_i$ belong to $\gamma$ and $\delta$. By linearity the product rule holds for finite sums. Let $w, w' \in M$, and let $w_N, w'_N$ be their truncations below $N$, which are finite sums. Then $w_N \to w$, $w'_N \to w'$ and $w_Nw'_N \to ww'$. Since $\partial_i$ is continuous, $\partial_i(w_Nw'_N) = w_N\partial_iw'_N + w'_N\partial_iw_N$ tends to $\partial_i(ww')$ and to $w\partial_iw' + w'\partial_iw$. So $\partial_i$ is a derivation. On the ring $k[x_1^{\pm 1}, \dots, x_m^{\pm 1}]$ of the finite sums it is $\partial/\partial x_i$, and by part 1 it is $\partial/\partial x_i$ on $k(x_1, \dots, x_m)$. $\square$

**Lemma 6.10.5 (a closure generated over the p-th powers).** Let $N$ be a complete valued field of rank one, let $E \subseteq N$ be a dense subfield, and let $B \subseteq E$ be finite with $E = E^p(B)$. Then $N = N^p(B)$.

Status: elementary. We give the proof, and we do not claim it as a result of the project. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found.

This statement is not in Lean.

*Proof.* The Frobenius map is an injective ring map of $N$ onto $N^p$ that multiplies the values by $p$, so $N^p$ is complete. The field $N^p(B)$ is finite over $N^p$, because $b^p \in N^p$ for $b \in B$. By (F1) it is complete and closed in $N$. It contains $E^p(B) = E$, which is dense in $N$. So $N^p(B) = N$. $\square$

**Lemma 6.10.6 (the derivation test).** Let $N$ be a complete valued field of rank one, let $E \subseteq N$ be a dense subfield, let $C$ be a real number, and let $D \colon E \to N$ be a derivation with $\nu(Dh) \ge \nu(h) - C$ for each $h \in E^\times$.

1. $D$ has exactly one continuous extension $\bar D \colon N \to N$. It is a derivation, and $\nu(\bar Dh) \ge \nu(h) - C$ for each $h \in N^\times$.
2. $\bar D$ is $0$ on $N^p$.
3. Let $A \subseteq N$ with $\bar D(A) = 0$, and let $u \in N$ with $\bar Du \ne 0$. Then $u \notin N^p(A)$.

Status: elementary. We give the proof, and we do not claim it as a result of the project. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found.

This statement is not in Lean.

*Proof.* (1) For $h, h' \in E$ we have $\nu(Dh - Dh') = \nu(D(h - h')) \ge \nu(h - h') - C$. So $D$ maps Cauchy sequences to Cauchy sequences, and $D$ is uniformly continuous. Since $N$ is complete and $E$ is dense, $D$ has exactly one continuous extension $\bar D$: for $h \in N$ take $h_n \in E$ with $h_n \to h$ and put $\bar Dh = \lim Dh_n$. The limit does not depend on the sequence, by the same inequality. Additivity passes to the limit. Let $h \ne 0$ and $h_n \to h$. Then $\nu(h_n) = \nu(h)$ for large $n$, so $\nu(Dh_n) \ge \nu(h) - C$, and the set of the elements of value at least $\nu(h) - C$ is closed. So $\nu(\bar Dh) \ge \nu(h) - C$. If $h_n \to h$ and $g_n \to g$ with $h_n, g_n \in E$, then $h_ng_n \to hg$, and $D(h_ng_n) = h_nDg_n + g_nDh_n$ tends to $h\bar Dg + g\bar Dh$. So $\bar D(hg) = h\bar Dg + g\bar Dh$.

(2) By the product rule and induction, $\bar D(h^p) = ph^{p-1}\bar Dh = 0$.

(3) The kernel of a derivation is a subfield: it is closed under sums and products, and $\bar D(1/h) = -\bar Dh/h^2$. It contains $N^p$ by part 2 and $A$, so it contains $N^p(A)$. It does not contain $u$. $\square$

**Lemma 6.10.7 (the distance bound).** Let $\Omega$ be an algebraically closed valued field of rank one, let $K \subseteq \Omega$ be a subfield, let $u \in \Omega$ be transcendental over $K$, and assume that $\delta = \operatorname{dist}(u, \tilde K)$ is finite, where $\tilde K$ is the algebraic closure of $K$ in $\Omega$. Let $D$ be the $K$-linear derivation of $K(u)$ with $Du = 1$ (Lemma 6.10.4, part 2, with $D = 0$ on $K$). Then $\nu(Dh) \ge \nu(h) - \delta$ for each $h \in K(u)^\times$.

Status: elementary. We give the proof, and we do not claim it as a result of the project. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found.

Lean, in part: `Singularity.valuation_eval_derivative_mul_le_of_splits` in `Singularity/Valuation/DerivativeValueBound.lean` proves the bound for a polynomial, in multiplicative notation. Let $L$ be a field with a valuation $v$, let $u \in L$, let $g \in L[X]$ be a product of a constant and of linear factors, and let $r$ be a value with $r \le v(u - \theta)$ for each root $\theta$ of $g$. Then $v(g'(u)) \cdot r \le v(g(u))$. A larger value $\nu$ of this text is a smaller value $v$ there, so this is the inequality $\nu(g'(u)) \ge \nu(g(u)) - \delta$ of the proof. `Singularity.valuation_eval_derivative_multiset_prod_mul_le` is the same bound for a product of factors $X - \theta_j$. The derivation $D$ of $K(u)$, the step from a polynomial to a quotient $g_1(u)/g_2(u)$ and the distance $\delta$ as a supremum are not in Lean.

*Proof.* Let $g \in K[X]$ be nonconstant. In $\Omega$ we have $g = e\prod_j(X - \alpha_j)$ with $e \in K^\times$ and $\alpha_j \in \tilde K$. Then $g' = g\sum_j(X - \alpha_j)^{-1}$ as rational functions, and $g(u) \ne 0$, so $g'(u) = g(u)\sum_j(u - \alpha_j)^{-1}$. Each term has the value $-\nu(u - \alpha_j) \ge -\delta$. So $\nu(g'(u)) \ge \nu(g(u)) - \delta$. For a constant $g$ we have $g' = 0$. Now $D(g(u)) = g'(u)$. For $h = g_1(u)/g_2(u)$ we get $Dh = h\,(g_1'(u)/g_1(u) - g_2'(u)/g_2(u))$, and each of the two terms has a value at least $\nu(h) - \delta$. $\square$

**Corollary 6.10.8 (a generator at a finite distance).** Let $\Omega$ be as in Lemma 6.10.7, let $F = k(x, u) \subseteq \Omega$ with $u$ transcendental over $k(x)$, let $\hat F$ be the closure of $F$ in $\Omega$, and assume that $\operatorname{dist}(u, \widetilde{k(x)})$ is finite. Then $u \notin \hat F^p(x)$.

Status: elementary. We give the proof, and we do not claim it as a result of the project. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found.

This statement is not in Lean.

*Proof.* Lemma 6.10.7 with $K = k(x)$ gives a derivation $D$ of $F$ with $Dx = 0$, $Du = 1$ and $\nu(Dh) \ge \nu(h) - \delta$. The field $\hat F$ is complete, and $F$ is dense in it. Lemma 6.10.6 with $E = F$, $N = \hat F$ and $A = \{x\}$ gives $u \notin \hat F^p(x)$. $\square$

### The first example: d = 2 and s = 0

In this subsection $H = k((x^{\mathbb{Q}}))$, and $M = k((x))$ is the closure of $k(x)$ in $H$. For a sequence $a = (a_l)_{l \ge 1}$ in $k$ put

$$\omega(a) = \sum_{l \ge 1}a_lx^{-1/p^l} \in H.$$

The support is a subset of the increasing sequence $(-1/p^l)_l$, so it is well ordered. The map $\omega$ is $k$-linear and injective, and

$$(\ast) \qquad a \ne 0,\ l_0 = \min\{l : a_l \ne 0\} \implies \nu(\omega(a)) = -1/p^{l_0}.$$

**Definition 6.10.9 (hypothesis (G)).** Let $c = (c_i)_{i \ge 1}$ be a sequence in $k$. For $i \ge 0$ let $v^{(i)}$ be the sequence $v^{(i)}_l = c_{l+i}^{p^i}$, $l \ge 1$. For $n \ge 1$ let $A_n(c)$ be the $n \times n$ matrix with the entry $c_{l+i}^{p^i}$ in the row $l \in \{1, \dots, n\}$ and the column $i \in \{0, \dots, n - 1\}$. So its columns are the first $n$ entries of $v^{(0)}, \dots, v^{(n-1)}$. Put $D_n(c) = \det A_n(c)$ and $D_0 = 1$. The sequence $c$ satisfies *hypothesis (G)* if $D_n(c) \ne 0$ for each $n \ge 1$. For $i \ge 0$ put

$$Q_i = \sum_{l = 1}^{i}c_l^{p^i}x^{-p^{i-l}} \in k[x^{-1}],$$

so $Q_0 = 0$.

This statement is not in Lean.

**Lemma 6.10.10 (the determinants).**

1. $D_n = c_{2n-1}^{p^{n-1}}D_{n-1} + R_n$, where $R_n$ is a polynomial over $\mathbb{F}_p$ in $c_1, \dots, c_{2n-2}$.
2. As a polynomial over $\mathbb{F}_p$ in $c_1, \dots, c_{2n-1}$, $D_n$ is not $0$. So (G) holds if the $c_i$ are algebraically independent over $\mathbb{F}_p$. This needs a field $k$ of infinite transcendence degree over $\mathbb{F}_p$.
3. For each algebraically closed field $k$ of characteristic $p$ there is a sequence $c$ in $k$ with (G).
4. If $c$ satisfies (G), then $c_1 \ne 0$, and $c_i \ne 0$ for infinitely many $i$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. Part 4 in this form had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) The entry in the row $l$ and the column $i$ involves $c_{l+i}$. With $l \le n$ and $i \le n - 1$ the index $l + i = 2n - 1$ occurs only at $(l, i) = (n, n - 1)$, the last entry of the last row, and the entry there is $c_{2n-1}^{p^{n-1}}$. All other entries involve indices at most $2n - 2$. Expand the determinant along the last row. The term of the entry $(n, n - 1)$ has the sign $+$, and its minor is the determinant of the rows $1, \dots, n - 1$ and the columns $0, \dots, n - 2$, which is $D_{n-1}$. The minors of the other entries of the last row do not contain the last row, so they do not involve $c_{2n-1}$.

(2) Induction on $n$. $D_1 = c_1$. By part 1, $D_n$ is a polynomial in $c_{2n-1}$ over $\mathbb{F}_p[c_1, \dots, c_{2n-2}]$ whose coefficient of the highest power is $D_{n-1}$, and $D_{n-1} \ne 0$ by induction. So $D_n \ne 0$.

(3) Choose $c_1 \ne 0$. Then $D_1 \ne 0$. Let $n \ge 2$ and assume that $c_1, \dots, c_{2n-3}$ are chosen with $D_{n-1} \ne 0$. Choose $c_{2n-2}$ freely. Then $R_n$ is fixed. The equation $c^{p^{n-1}}D_{n-1} + R_n = 0$ has exactly one solution $c$ in $k$, because the Frobenius map is a bijection of the perfect field $k$. The field $k$ is infinite, so we can choose $c_{2n-1}$ different from this solution. Then $D_n \ne 0$.

(4) $D_1 = c_1$. If $c_i = 0$ for each $i > N$, then for $n > N$ the last column of $A_n(c)$ has the entries $c_{l+n-1}^{p^{n-1}}$ with $l + n - 1 \ge n > N$, so it is $0$, and $D_n = 0$. $\square$

From now on in this subsection $c$ satisfies (G), and

$$t = \omega(c) = \sum_{i \ge 1}c_ix^{-1/p^i}, \qquad F = k(x, t) \subseteq H.$$

**Lemma 6.10.11 (the powers of t and approximation).**

1. For $i \ge 0$ we have $t^{p^i} = Q_i + \omega(v^{(i)})$. So $w_i = \omega(v^{(i)}) = t^{p^i} - Q_i$ lies in $k[x^{-1}, t] \subseteq F$.
2. For each sequence $b$ in $k$ and each $n \ge 1$ there are $\lambda_0, \dots, \lambda_{n-1} \in k$ with $\nu(\sum_i\lambda_iw_i - \omega(b)) \ge -1/p^{n+1}$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) By Lemma 6.10.1, part 3, applied $i$ times, $t^{p^i} = \sum_{l \ge 1}c_l^{p^i}x^{-p^{i-l}}$. The terms with $l \le i$ give $Q_i$. The terms with $l = i + l'$ and $l' \ge 1$ give $\sum_{l' \ge 1}c_{i+l'}^{p^i}x^{-1/p^{l'}} = \omega(v^{(i)})$.

(2) The matrix $A_n(c)$ is invertible by (G). So there are $\lambda_0, \dots, \lambda_{n-1} \in k$ with $\sum_i\lambda_iv^{(i)}_l = b_l$ for $l = 1, \dots, n$. Then $\sum_i\lambda_iw_i - \omega(b) = \omega(\sum_i\lambda_iv^{(i)} - b)$, and the first $n$ entries of this sequence are $0$. By $(\ast)$ the value is at least $-1/p^{n+1}$, or the element is $0$. $\square$

**Lemma 6.10.12 (the key polynomials).** For each $j \ge 1$ there are $\lambda^{(j)}_0, \dots, \lambda^{(j)}_{j-1} \in k$ with $\lambda^{(j)}_{j-1} = 1$ such that

$$\psi_j(X) = \sum_{i = 0}^{j-1}\lambda^{(j)}_i\,(X^{p^i} - Q_i) \in k[x^{-1}][X]$$

is monic of degree $p^{j-1}$ and $\nu(\psi_j(t)) = -1/p^j$. Also $\psi_j'(X) = \lambda^{(j)}_0 \in k$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* By Lemma 6.10.11, part 1, $\psi_j(t) = \sum_i\lambda^{(j)}_iw_i = \omega(u)$ with $u = \sum_i\lambda^{(j)}_iv^{(i)}$. For $j = 1$ take $\lambda^{(1)}_0 = 1$. Then $\psi_1 = X$, $u = c$ and $u_1 = c_1 \ne 0$ by Lemma 6.10.10, part 4. Let $j \ge 2$ and put $\lambda_{j-1} = 1$. We want $\lambda_0, \dots, \lambda_{j-2}$ with $u_l = 0$ for $l = 1, \dots, j - 1$, that is, $\sum_{i \le j-2}\lambda_iv^{(i)}_l = -v^{(j-1)}_l$ for $l \le j - 1$. The matrix of this system is $A_{j-1}(c)$, which is invertible by (G). So such $\lambda_i$ exist. Then $A_j(c)\lambda = (u_1, \dots, u_j)^T = (0, \dots, 0, u_j)^T$ with $\lambda = (\lambda_0, \dots, \lambda_{j-1})^T \ne 0$. Since $A_j(c)$ is invertible, $A_j(c)\lambda \ne 0$, so $u_j \ne 0$. By $(\ast)$, $\nu(\psi_j(t)) = \nu(\omega(u)) = -1/p^j$. The term $X^{p^{j-1}}$ has the coefficient $1$, the other powers of $X$ are smaller, and the $Q_i$ do not involve $X$. So $\psi_j$ is monic of degree $p^{j-1}$. The derivative of $X^{p^i}$ is $0$ for $i \ge 1$, so $\psi_j' = \lambda^{(j)}_0$. $\square$

For $n \ge 1$ and $\alpha \in \{0, \dots, p - 1\}^n$ put $\Psi_\alpha = \prod_{j = 1}^n\psi_j^{\alpha_j}$ and $|\alpha| = \sum_j\alpha_jp^{-j}$.

**Lemma 6.10.13 (the expansion).**

1. The $\Psi_\alpha$ with $\alpha \in \{0, \dots, p - 1\}^n$ are a basis of the $M$-vector space of the polynomials in $M[X]$ of degree less than $p^n$.
2. If $f = \sum_\alpha a_\alpha\Psi_\alpha$ with $a_\alpha \in M$, then $\nu(f(t)) = \min_\alpha(\nu(a_\alpha) - |\alpha|)$.
3. The element $t$ is transcendental over $M$, so over $k(x)$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) $\Psi_\alpha$ is monic of degree $\sum_j\alpha_jp^{j-1}$. By the uniqueness of the digits in base $p$, these degrees are the numbers $0, 1, \dots, p^n - 1$, each once. A family of polynomials with these degrees and nonzero leading coefficients is a basis of the polynomials of degree less than $p^n$: the matrix of its coefficients is triangular with a nonzero diagonal.

(2) By Lemma 6.10.12, $\nu(a_\alpha\Psi_\alpha(t)) = \nu(a_\alpha) - |\alpha|$ when $a_\alpha \ne 0$, and $\nu(a_\alpha) \in \mathbb{Z}$. We have $0 \le |\alpha| \le (p - 1)\sum_{j = 1}^np^{-j} = 1 - p^{-n} < 1$. If $\nu(a_\alpha) - |\alpha| = \nu(a_\beta) - |\beta|$, then $|\alpha| - |\beta|$ is an integer in $(-1, 1)$, so $|\alpha| = |\beta|$. Then $p^n|\alpha| = \sum_j\alpha_jp^{n-j}$ and $p^n|\beta|$ are the same integer, and the digits in base $p$ give $\alpha = \beta$. So the nonzero terms of $f(t)$ have pairwise distinct values, and the value of the sum is the least of them.

(3) Each nonzero $f \in M[X]$ has a degree less than $p^n$ for some $n$. By parts 1 and 2, $f(t) \ne 0$. $\square$

**Lemma 6.10.14 (two derivations).** Let $D_t$ be the $M$-linear derivation of $M(t)$ with $D_tt = 1$. Let $D_x$ be the derivation of $M(t)$ that is the termwise derivative $d/dx$ on $M$ (Lemma 6.10.4, part 4, with $m = 1$ and $\gamma_1 = 1$) and has $D_xt = 0$. Both exist and are unique by Lemma 6.10.4, part 2, because $t$ is transcendental over $M$. For each $h \in M(t)^\times$

$$\nu(D_th) > \nu(h), \qquad \nu(D_xh) > \nu(h) - 2.$$

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The proof that $D_x$ is a derivation of $M$ (Lemma 6.10.4, part 4) had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* First the key polynomials. $D_t\psi_j(t) = \psi_j'(t) = \lambda^{(j)}_0 \in k$, so $\nu(D_t\psi_j(t)) \ge 0$. For $D_x$: $D_x(t^{p^i}) = p^it^{p^i - 1}D_xt = 0$, and $D_x(x^{-p^e}) = -p^ex^{-p^e - 1} = 0$ for $e \ge 1$, while $D_x(x^{-1}) = -x^{-2}$. In $Q_i$ only the term with $l = i$ has $e = 0$. So $D_xQ_i = -c_i^{p^i}x^{-2}$ for $i \ge 1$, and $D_xQ_0 = 0$. So

$$D_x\psi_j(t) = \mu_jx^{-2}, \qquad \mu_j = \sum_{i = 1}^{j-1}\lambda^{(j)}_ic_i^{p^i} \in k,$$

and $\nu(D_x\psi_j(t)) \ge -2$. For $a \in M$ we have $D_ta = 0$ and $\nu(D_xa) \ge \nu(a) - 1$ by Lemma 6.10.4, part 4.

Let $f(t) = \sum_\alpha a_\alpha\Psi_\alpha(t) \ne 0$ as in Lemma 6.10.13. For $D \in \{D_t, D_x\}$ the product rule gives

$$D(a_\alpha\Psi_\alpha(t)) = (Da_\alpha)\Psi_\alpha(t) + a_\alpha\sum_j\alpha_j\Psi_{\alpha - e_j}(t)\,D\psi_j(t),$$

where $e_j$ is the $j$-th unit vector and the sum runs over the $j$ with $\alpha_j \ge 1$. The term $a_\alpha\Psi_{\alpha - e_j}(t)D\psi_j(t)$ has a value at least $\nu(a_\alpha) - |\alpha| + p^{-j} + \nu(D\psi_j(t))$. For $D_t$ this is more than $\nu(a_\alpha\Psi_\alpha(t))$, and the first term is $0$. For $D_x$ it is more than $\nu(a_\alpha\Psi_\alpha(t)) - 2$, and the first term has a value at least $\nu(a_\alpha\Psi_\alpha(t)) - 1$. By Lemma 6.10.13, part 2, each $\nu(a_\alpha\Psi_\alpha(t))$ is at least $\nu(f(t))$, and there are finitely many terms. So $\nu(D_tf(t)) > \nu(f(t))$ and $\nu(D_xf(t)) > \nu(f(t)) - 2$. For $h = f/g$ with polynomials $f, g$ in $t$ use $Dh = Df/g - fDg/g^2$. For $D_x$ each of the two terms has a value more than $\nu(h) - 2$, or it is $0$. For $D_t$ each has a value more than $\nu(h)$, or it is $0$. $\square$

**Theorem 6.10.15 (a field with s = 0 and d = 2).** Let $c$ satisfy (G), let $t = \omega(c)$ and $F = k(x, t) \subseteq H$.

1. $F$ is in the Setting with $m = 1$.
2. $\Gamma_F = \mathbb{Z}[1/p]$ and $s = 0$.
3. The elements $x$ and $t$ are $p$-independent in $\hat F$, and $d = 2$. So $\hat F$ is separable over $F$, and no $z \in F$ has $F \subseteq C_z$.
4. For each $f \in M(t)$ we have $\nu(f - x^{1/p}) < 2/p$ and $\nu(f - t^{1/p}) < 0$. The distances are $\operatorname{dist}(x^{1/p}, F) = 2/p$ and $\operatorname{dist}(t^{1/p}, F) = 0$, and neither supremum is attained in $F$. For each $f \in \hat F$ we have $\nu(f - x^{1/p}) \le 2/p$ and $\nu(f - t^{1/p}) \le 0$. In particular $x^{1/p} \notin \hat F$ and $t^{1/p} \notin \hat F$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The last two claims of part 3 use Corollaries 6.8.10 and 6.8.14. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) The element $x$ is not in $k$, and $k$ is algebraically closed, so $x$ is transcendental over $k$. By Lemma 6.10.13, part 3, $t$ is transcendental over $k(x)$. So $\operatorname{trdeg}_kF = 2$. The valuation of $F$ is the restriction of $\nu$. It has real values, so rank one, and it is trivial on $k$. Its residue field contains $k$ and lies in the residue field $k$ of $H$, so it is $k$. Its value group is a nonzero subgroup of $\mathbb{Q}$, so it has the rational rank $1$.

(2) The elements $x$ and $t$ lie in the subfield $H_{\mathbb{Z}[1/p]}$ of Lemma 6.10.1, part 1, so $F \subseteq H_{\mathbb{Z}[1/p]}$ and $\Gamma_F \subseteq \mathbb{Z}[1/p]$. The element $\psi_j(t) \in F$ has the value $-1/p^j$ by Lemma 6.10.12, and $\nu(x) = 1$. So $\Gamma_F = \mathbb{Z}[1/p]$, and $s = 0$ by Lemma 6.10.2, part 1.

(3) The field $M$ is the closure of $k(x) \subseteq F$, so $M \subseteq \hat F$. So $E = M(t)$ lies in $\hat F$, it contains $F$, and it is dense in $\hat F$. By Lemmas 6.10.14 and 6.10.6, $D_t$ and $D_x$ extend to derivations $\bar D_t$ and $\bar D_x$ of $\hat F$ that are $0$ on $\hat F^p$. Since $\bar D_xx = 1$, we get $x \notin \hat F^p$. Since $\bar D_tx = 0$ and $\bar D_tt = 1$, Lemma 6.10.6, part 3, gives $t \notin \hat F^p(x)$. So $[\hat F^p(x) : \hat F^p] = p$ and $[\hat F^p(x, t) : \hat F^p(x)] = p$, and $x, t$ are $p$-independent in $\hat F$. So $d \ge 2$, and $d \le m + 1 = 2$ by Lemma 6.1.3. So $d = 2 = m + 1$. By Corollary 6.8.14, items 1 and 5, $\hat F$ is separable over $F$. If $F \subseteq C_z$ for some $z \in F$, then Corollary 6.8.10 with $m = 1$ gives $d \le 1$, which is false.

(4) Let $f \in M(t)$ and $h = f^p - x$. Then $h \ne 0$, because $x \notin \hat F^p$. We have $D_xh = -1$, since $D_x(f^p) = 0$. Lemma 6.10.14 gives $0 = \nu(D_xh) > \nu(h) - 2$. In characteristic $p$, $h = (f - x^{1/p})^p$, so $\nu(h) = p\,\nu(f - x^{1/p})$. So $\nu(f - x^{1/p}) < 2/p$. In the same way $h = f^p - t$ is not $0$, because $D_t(f^p) = 0 \ne 1 = D_tt$. It has $D_th = -1$, so $0 > \nu(h) = p\,\nu(f - t^{1/p})$, and $\nu(f - t^{1/p}) < 0$.

Lower bounds. Let $e_1 = (1, 0, 0, \dots)$, so $\omega(e_1) = x^{-1/p}$. By Lemma 6.10.11, part 2, there are $f_n \in k[x^{-1}, t] \subseteq F$ with $\nu(f_n - x^{-1/p}) \ge -1/p^{n+1}$. For $n \ge 1$ this is more than $-1/p$, so $\nu(f_n) = -1/p$. The element $g_n = 1/f_n \in F$ has $g_n - x^{1/p} = (x^{-1/p} - f_n)/(f_nx^{-1/p})$, which has a value at least $-1/p^{n+1} + 2/p$. Next, the element $\omega(b)$ with $b_1 = 0$ and $b_l = c_{l-1}^{1/p}$ for $l \ge 2$ has the $p$-th power $t$ by Lemma 6.10.1, part 3, so it is $t^{1/p}$. Lemma 6.10.11, part 2, gives $f_n \in F$ with $\nu(f_n - t^{1/p}) \ge -1/p^{n+1}$. So $\operatorname{dist}(x^{1/p}, F) \ge 2/p$ and $\operatorname{dist}(t^{1/p}, F) \ge 0$. Since $F \subseteq M(t)$, the strict upper bounds hold on $F$. So the distances are $2/p$ and $0$, and they are not attained in $F$.

By Lemma 6.10.6, part 1, the bounds $\nu(\bar D_xh) \ge \nu(h) - 2$ and $\nu(\bar D_th) \ge \nu(h)$ hold on $\hat F$. The argument above, with these bounds, gives $\nu(f - x^{1/p}) \le 2/p$ and $\nu(f - t^{1/p}) \le 0$ for each $f \in \hat F$. Finally $x^{1/p} \notin \hat F$, because $x \notin \hat F^p$ by part 3, and $t^{1/p} \notin \hat F$, because $t \notin \hat F^p$ by part 3. $\square$

By Lemma 6.5.4, part 3, the field $\hat F$ is finite over no base $P_{x', S}$ with $x' \in F$ and condition (a) of Definition 6.3.1, because $d \ne s$. In particular $F$ is not of dense type. The field $k(x, xt)$ is equal to $F$, so the series $\sum_ic_ix^{1 - p^{-i}} = xt$ gives the same field.

**Proposition 6.10.16 (the element t is not in C_x).** Let $c$, $t$ and $F$ be as in Theorem 6.10.15.

1. Each $\alpha \in \Omega_H$ that is algebraic over $M = k((x))$ has $\nu(t - \alpha) < 0$. Also $\operatorname{dist}(t, \widetilde{k(x)}) = 0$, and the supremum is not attained. So $t \notin C_x$, and $F \not\subseteq C_x$.
2. Each $a \in P$ has $\nu(t - a) < 0$, and $\operatorname{dist}(t, P) = 0$. So $t \notin P$. Also $P \not\subseteq \hat F$.

Status: a claim with a written proof. The proof of part 1 was found in the line by line check of the examples of this section by a reader of the project who did not write them. The writer of this text repeated it, and it had no other check by a second person. Part 2 had one line by line check inside the project, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) Assume that $\nu(t - \alpha) \ge 0$. Let $E = M(\alpha)$ and $n = [E : M]$. By (F4), the index of $\Gamma_M = \mathbb{Z}$ in $\Gamma_E$ is at most $n$. The polynomial $\psi_j$ has its coefficients in $k[x^{-1}] \subseteq M$, so $\psi_j(\alpha) \in E$. In characteristic $p$,

$$\psi_j(t) - \psi_j(\alpha) = \sum_{i = 0}^{j-1}\lambda^{(j)}_i\,(t^{p^i} - \alpha^{p^i}) = \sum_{i = 0}^{j-1}\lambda^{(j)}_i\,(t - \alpha)^{p^i},$$

and this has a value at least $0$, because $\nu(\lambda^{(j)}_i) \ge 0$. But $\nu(\psi_j(t)) = -1/p^j < 0$. So $\nu(\psi_j(\alpha)) = -1/p^j$, and $1/p^j \in \Gamma_E$ for each $j$. Then $\Gamma_E \supseteq \mathbb{Z}[1/p]$, and the index of $\mathbb{Z}$ in $\Gamma_E$ is infinite. This is a contradiction. The field $\widetilde{k(x)}$ consists of elements that are algebraic over $M$. So $\nu(t - a) < 0$ for each $a \in \widetilde{k(x)}$. The truncations $T_n = \sum_{i < n}c_ix^{-1/p^i}$ are algebraic over $k(x)$, and $\nu(t - T_n) \ge -1/p^n$. So the distance is $0$ and it is not attained. A distance $0$ is finite, so $t \notin C_x$, and $F \not\subseteq C_x$.

(2) The truncations $T_n$ lie in $P$. Let $a \in P$ with $\nu(t - a) \ge 0$. Then $t - a$ has its support in $[0, \infty)$, so $a$ and $t$ have the same coefficients below $0$. So the support of $a$ contains $-1/p^i$ for each $i$ with $c_i \ne 0$. By Lemma 6.10.10, part 4, there are infinitely many such $i$, and all these exponents are below $0$. This contradicts the description of $P$ in Lemma 6.10.1, part 4. So $\nu(t - a) < 0$ for each $a \in P$, and with the $T_n$ the distance is $0$. So $t \notin P$. By Theorem 6.10.15, part 4, $x^{1/p} \in P$ is not in $\hat F$. $\square$

Part 1 gives the case $z = x$ of the last claim of Theorem 6.10.15, part 3, without Corollary 6.8.10.

**Corollary 6.10.17 (each m: s = m - 1 and d = m + 1).** Let $m \ge 1$, and let $1, \gamma_2, \dots, \gamma_m$ be real numbers that are linearly independent over $\mathbb{Q}$. Such numbers exist, because $\mathbb{R}$ has an infinite dimension over $\mathbb{Q}$. Let $G = \mathbb{Q} + \mathbb{Q}\gamma_2 + \dots + \mathbb{Q}\gamma_m \subseteq \mathbb{R}$ and $H_G = k((y^G))$. Put $\gamma_1 = 1$, $x_i = y^{\gamma_i}$, let $c$ satisfy (G), and put

$$t = \sum_{i \ge 1}c_ix_1^{-1/p^i}, \qquad F = k(x_1, \dots, x_m, t) \subseteq H_G.$$

Then $F$ is in the Setting, $\Gamma_F = \mathbb{Z}[1/p] \oplus \bigoplus_{i = 2}^m\mathbb{Z}\gamma_i$, $s = m - 1$ and $d = m + 1$. So $\hat F$ is separable over $F$, and no $z \in F^m$ has $F \subseteq C_z$. For $m \ge 3$ the field $F$ is in the wild case of Problem 6.1.2.

Status: a claim with a written proof. An earlier form of the proof had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The proof given here uses the termwise derivations of Lemma 6.10.4, part 4, and one constant for each derivation; these parts had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* By Lemma 6.10.1, parts 2 and 3, $H_G$ is complete and the Frobenius map acts termwise. Let $\Gamma_0 = \bigoplus_{i = 1}^m\mathbb{Z}\gamma_i$, and let $M = \Sigma_\emptyset \subseteq H_G$ be the field of Lemma 6.10.1, part 4. It is the closure of $k(x_1, \dots, x_m)$, and $\Gamma_M = \Gamma_0$. Distinct monomials $x^a$ with $a \in \mathbb{Z}^m$ have the distinct values $\sum_ia_i\gamma_i$. So a nonzero polynomial in $x_1, \dots, x_m$ over $k$ has a term of least value, and it is not $0$. So $x_1, \dots, x_m$ are algebraically independent over $k$.

The proofs of Lemmas 6.10.11 and 6.10.12 use only the support of $t$ in the exponents $-1/p^l$ and Lemma 6.10.1, part 3. So they hold with $x_1$ in place of $x$: the key polynomials $\psi_j \in k[x_1^{-1}][X]$ exist, they are monic of degree $p^{j-1}$, $\psi_j' = \lambda^{(j)}_0$, and $\nu(\psi_j(t)) = -1/p^j$. Lemma 6.10.13 holds with this $M$. Parts 1 and 3 have the same proof. In part 2 the values $\nu(a_\alpha)$ lie in $\Gamma_0$. If $\nu(a_\alpha) - |\alpha| = \nu(a_\beta) - |\beta|$, then $|\alpha| - |\beta| \in \Gamma_0 \cap \mathbb{Q}$. An element $\sum_in_i\gamma_i$ of $\Gamma_0$ is rational only if $n_2 = \dots = n_m = 0$, because $1, \gamma_2, \dots, \gamma_m$ are linearly independent over $\mathbb{Q}$. So $\Gamma_0 \cap \mathbb{Q} = \mathbb{Z}$, and the proof goes on as before. So $t$ is transcendental over $M$, and $\operatorname{trdeg}_kF = m + 1$.

The value group. The elements $x_i$ and $t$ lie in the subfield $H_\Delta$ of Lemma 6.10.1, part 1, with $\Delta = \mathbb{Z}[1/p] \oplus \bigoplus_{i \ge 2}\mathbb{Z}\gamma_i$. So $\Gamma_F \subseteq \Delta$. It contains $\nu(x_i) = \gamma_i$ and $\nu(\psi_j(t)) = -1/p^j$, so $\Gamma_F = \Delta$. Its rational rank is $m$. The valuation has real values, it is trivial on $k$, and the residue field is $k$ as in Theorem 6.10.15, part 1. So $F$ is in the Setting. By Lemma 6.10.2, part 3, $s = m - 1$.

The derivations. Let $\partial_1, \dots, \partial_m$ be the derivations of $M$ of Lemma 6.10.4, part 4. Extend each $\partial_i$ to $M(t)$ by $\partial_it = 0$, and let $\partial_t$ be the $M$-linear derivation of $M(t)$ with $\partial_tt = 1$ (Lemma 6.10.4, part 2). As in the proof of Lemma 6.10.14, $\partial_t\psi_j(t) = \lambda^{(j)}_0$ and $\partial_1\psi_j(t) = \mu_jx_1^{-2}$. For $i \ge 2$ we have $\partial_i\psi_j(t) = 0$, because the coefficients of $\psi_j$ lie in $k[x_1^{-1}]$ and $\partial_it = 0$. On $M$ we have $\partial_ta = 0$ and $\nu(\partial_ia) \ge \nu(a) - \gamma_i$. The proof of Lemma 6.10.14 now gives, for each $h \in M(t)^\times$,

$$\nu(\partial_th) > \nu(h), \qquad \nu(\partial_1h) > \nu(h) - 2, \qquad \nu(\partial_ih) \ge \nu(h) - \gamma_i \quad (i \ge 2).$$

For $i \ge 2$ the term with $D\psi_j(t)$ is $0$, and the first term has a value at least $\nu(a_\alpha\Psi_\alpha(t)) - \gamma_i$. The number $\gamma_i$ may be negative; this does not matter, because Lemma 6.10.6 allows each real constant.

The field $M(t)$ lies in $\hat F$ and contains $F$, so it is dense in $\hat F$. By Lemma 6.10.6 the $m + 1$ derivations extend to derivations of $\hat F$ that are $0$ on $\hat F^p$. Write $z = (x_1, \dots, x_m, t)$ and $\bar\partial_1, \dots, \bar\partial_{m+1}$ for the extensions of $\partial_1, \dots, \partial_m, \partial_t$. Then $\bar\partial_a(z_b) = 1$ for $a = b$ and $0$ otherwise. For each $b$, the derivation $\bar\partial_b$ is $0$ on $\hat F^p$ and on $z_1, \dots, z_{b-1}$, and $\bar\partial_bz_b = 1$. By Lemma 6.10.6, part 3, $z_b \notin \hat F^p(z_1, \dots, z_{b-1})$. So each step of the tower $\hat F^p \subseteq \hat F^p(z_1) \subseteq \dots \subseteq \hat F^p(z)$ has the degree $p$, and $d \ge m + 1$. By Lemma 6.1.3, $d = m + 1$. Corollary 6.8.14, items 1 and 5, gives that $\hat F$ is separable over $F$, and Corollary 6.8.10 gives that no $z \in F^m$ has $F \subseteq C_z$. For $m \ge 3$ we have $s = m - 1 < m$. $\square$

### The second example: an Artin-Schreier tower

In this subsection $H = k((x^{\mathbb{Q}}))$ again.

**Lemma 6.10.18 (the Artin-Schreier tower).** Define sequences in $\mathbb{F}_p$ by $a^{(1)} = (1, 1, 1, \dots)$ and $a^{(i+1)}_l = \sum_{r < l}a^{(i)}_r$ for $i, l \ge 1$. Put $\theta_i = \omega(a^{(i)}) \in H$ for $i \ge 1$ and $\theta_0 = x^{-1}$. Then $\wp(\theta_i) = \theta_{i-1}$ for $i \ge 1$, $a^{(i)}_l = 0$ for $l < i$, $a^{(i)}_i = 1$, and $\nu(\theta_i) = -1/p^i$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* Let $b$ be a sequence in $\mathbb{F}_p$. By Lemma 6.10.1, part 3, and $b_l^p = b_l$, we get $\omega(b)^p = \sum_{l \ge 1}b_lx^{-1/p^{l-1}} = b_1x^{-1} + \omega((b_{l+1})_{l \ge 1})$. So $\wp(\omega(b)) = b_1x^{-1} + \omega((b_{l+1} - b_l)_{l \ge 1})$. For $b = a^{(1)}$ this gives $\wp(\theta_1) = x^{-1}$. For $i \ge 1$ we have $a^{(i+1)}_1 = 0$ and $a^{(i+1)}_{l+1} - a^{(i+1)}_l = a^{(i)}_l$, so $\wp(\theta_{i+1}) = \omega(a^{(i)}) = \theta_i$. The claim on the entries holds for $i = 1$. If it holds for $i$, then $a^{(i+1)}_l = \sum_{r < l}a^{(i)}_r = 0$ for $l \le i$, and $a^{(i+1)}_{i+1} = \sum_{r \le i}a^{(i)}_r = a^{(i)}_i = 1$. Then $(\ast)$ gives the value. $\square$

Let $L_n = k(x, \theta_1, \dots, \theta_n)$ and $L = \bigcup_nL_n$, with the closure $\hat L$ in $H$. For $\alpha \in \{0, \dots, p - 1\}^n$ put $\Theta_\alpha = \prod_j\theta_j^{\alpha_j}$, and $|\alpha|$ as before.

**Lemma 6.10.19 (the fields L_n).**

1. The $\Theta_\alpha$ with $\alpha \in \{0, \dots, p - 1\}^n$ are a basis of $L_n$ over $k(x)$, and $\nu(\sum_\alpha a_\alpha\Theta_\alpha) = \min_\alpha(\nu(a_\alpha) - |\alpha|)$ for $a_\alpha \in k(x)$.
2. $\Gamma_L = \mathbb{Z}[1/p]$. The extension $L | k(x)$ is separable algebraic, $\{x\}$ is a $p$-basis of each $L_n$, and $L = L^p(x)$.
3. Let $D$ be the derivation of $L$ that extends $d/dx$ on $k(x)$ (Lemma 6.10.4, part 3). Then $D\theta_i = (-1)^{i-1}x^{-2}$ and $\nu(Dw) > \nu(w) - 2$ for each $w \in L^\times$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) The element $\theta_i$ is a root of $X^p - X - \theta_{i-1}$ over $L_{i-1}$, so $[L_n : k(x)] \le p^n$. We have $\nu(\Theta_\alpha) = -|\alpha|$ and $\nu(a_\alpha) \in \mathbb{Z}$. As in the proof of Lemma 6.10.13, part 2, the nonzero terms of a sum $\sum_\alpha a_\alpha\Theta_\alpha$ have pairwise distinct values. So the value of the sum is the least of them, and the sum is $0$ only if all $a_\alpha$ are $0$. So the $p^n$ elements $\Theta_\alpha$ are linearly independent over $k(x)$, and they are a basis.

(2) By part 1, $\Gamma_{L_n}$ consists of the numbers $\nu(a_\alpha) - |\alpha|$, so it lies in $p^{-n}\mathbb{Z}$, and it contains $-1/p^n = \nu(\theta_n)$ and $1$. So $\Gamma_{L_n} = p^{-n}\mathbb{Z}$ and $\Gamma_L = \mathbb{Z}[1/p]$. The polynomial $X^p - X - \theta_{i-1}$ has the derivative $-1$, so it is separable. So each $L_n | k(x)$ is finite and separable, and $L | k(x)$ is separable algebraic. The set $\{x\}$ is a $p$-basis of $k(x)$ by (F3), so it is a $p$-basis of $L_n$ by Lemma 6.2.2. So $L_n = L_n^p(x) \subseteq L^p(x)$ for each $n$, and $L = L^p(x)$.

(3) Apply $D$ to $\theta_1^p - \theta_1 = x^{-1}$. Since $D(\theta_1^p) = 0$, we get $-D\theta_1 = -x^{-2}$. Apply $D$ to $\theta_{i+1}^p - \theta_{i+1} = \theta_i$. We get $-D\theta_{i+1} = D\theta_i$. So $D\theta_i = (-1)^{i-1}x^{-2}$, and $\nu(D\theta_i) = -2$. For $a \in k(x)$, $Da$ is the termwise derivative of $a$ in $k((x))$ by Lemma 6.10.4, part 4, so $\nu(Da) \ge \nu(a) - 1$. Now the proof of Lemma 6.10.14 for $D_x$ applies word for word, with $\Theta_\alpha$ in place of $\Psi_\alpha$, part 1 in place of Lemma 6.10.13, and $\nu(D\theta_j) = -2$ in place of $\nu(D_x\psi_j(t)) \ge -2$. It gives $\nu(Dw) > \nu(w) - 2$. $\square$

**Theorem 6.10.20 (a field with s = 0, d = 1 and F in C_x).** Let $t = \sum_{i \ge 1}x^i\theta_i \in H$ and $F = k(x, t)$.

1. $\hat F = \hat L$, and $F$ is in the Setting with $m = 1$.
2. $\Gamma_F = \mathbb{Z}[1/p]$ and $s = 0$.
3. $\{x\}$ is a $p$-basis of $\hat F$, so $d = 1$. So $s < d \le m$, and $\hat F$ is not separable over $F$.
4. $F \subseteq \hat L \subseteq C_x$, $\nu(x) = 1$, and $x$ is $p$-independent in $F$.
5. $\operatorname{dist}(x^{1/p}, F) = 2/p$, and $\nu(f - x^{1/p}) \le 2/p$ for each $f \in \hat F$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. The claim that $\hat F$ is not separable over $F$ uses Corollary 6.8.14. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* The terms $x^i\theta_i$ have the values $i - p^{-i}$, which increase to $\infty$. So the series converges in $H$, and its partial sums lie in $L$. So $t \in \hat L$ and $\hat F \subseteq \hat L$.

We show $\theta_i \in \hat F$ by induction on $i$. We have $\theta_0 = x^{-1} \in F$. Let $i \ge 1$, and assume $\theta_0, \dots, \theta_{i-1} \in \hat F$. Then

$$r_i = x^{-i}\Big(t - \sum_{j < i}x^j\theta_j\Big) \in \hat F, \qquad r_i = \theta_i + \varepsilon_i, \qquad \varepsilon_i = \sum_{j > i}x^{j-i}\theta_j.$$

The values $j - i - p^{-j}$ of the terms of $\varepsilon_i$ increase with $j$, so $\nu(\varepsilon_i) = 1 - p^{-i-1} > 0$. The map $\wp$ is additive, so $b = \wp(\varepsilon_i) = \wp(r_i) - \wp(\theta_i) = \wp(r_i) - \theta_{i-1}$ lies in $\hat F$. Since $\nu(\varepsilon_i^p) = p\nu(\varepsilon_i) > \nu(\varepsilon_i)$, we get $\nu(b) = \nu(\varepsilon_i) > 0$. In the complete field $\hat F$ the series $z = -\sum_{n \ge 0}b^{p^n}$ converges, because $\nu(b^{p^n}) = p^n\nu(b)$. The Frobenius map is additive and continuous, so $z^p = -\sum_{n \ge 1}b^{p^n}$ and $\wp(z) = b$. So $\wp(z - \varepsilon_i) = 0$. The polynomial $X^p - X$ has at most $p$ roots in $H$, and the $p$ elements of $\mathbb{F}_p$ are roots. So $z - \varepsilon_i \in \mathbb{F}_p$, and $\varepsilon_i \in \hat F$. So $\theta_i = r_i - \varepsilon_i \in \hat F$. Hence $L \subseteq \hat F$, and $\hat F = \hat L$.

(2) By (F4) and Lemma 6.10.19, part 2, $\Gamma_F = \Gamma_{\hat F} = \Gamma_{\hat L} = \Gamma_L = \mathbb{Z}[1/p]$. So $s = 0$ by Lemma 6.10.2, part 1.

(1), the rest. Assume that $t$ is algebraic over $k(x)$. Then $k((x))(t)$ is finite over the complete field $k((x))$, so it is closed by (F1). It contains $F$, so it contains $\hat F$, and $\hat F$ is finite over $k((x))$. By (F4) the index of $\mathbb{Z}$ in $\Gamma_{\hat F} = \mathbb{Z}[1/p]$ is then finite. This is false. So $t$ is transcendental over $k(x)$, and $\operatorname{trdeg}_kF = 2$. The other conditions of the Setting hold as in the proof of Theorem 6.10.15, part 1.

(3) By Lemma 6.10.19, part 2, $L = L^p(x)$, and Lemma 6.10.5 gives $\hat L = \hat L^p(x)$. So $d \le 1$. Lemma 6.10.19, part 3, and Lemma 6.10.6 with $E = L$ and $N = \hat L$ give a derivation $\bar D$ of $\hat L$ that is $0$ on $\hat L^p$, with $\bar Dx = 1$ and $\nu(\bar Dw) \ge \nu(w) - 2$ for $w \in \hat L^\times$. So $x \notin \hat L^p$, and $d = 1$. Then $s = 0 < 1 = d = m$. By Corollary 6.8.14, items 1 and 5, $\hat F$ is not separable over $F$.

(4) Each $\theta_i$ is algebraic over $k(x)$. So $L \subseteq \widetilde{k(x)}$, and $\hat L \subseteq C_x$. We have $F^p \subseteq \hat F^p$ and $x \notin \hat F^p$, so $x$ is $p$-independent in $F$.

(5) Let $f \in \hat F$ and $h = f^p - x$. Then $h \ne 0$ and $\bar Dh = -1$, so $0 \ge \nu(h) - 2$ and $\nu(f - x^{1/p}) = \nu(h)/p \le 2/p$. For the lower bound, the first $n$ entries of $a^{(1)}, \dots, a^{(n)}$ form a triangular matrix with $1$ on the diagonal, by Lemma 6.10.18. It is invertible. As in the proof of Lemma 6.10.11, part 2, there is $f_n \in L$, a linear combination of $\theta_1, \dots, \theta_n$, with $\nu(f_n - x^{-1/p}) \ge -1/p^{n+1}$. As in the proof of Theorem 6.10.15, part 4, $1/f_n \in L$ has $\nu(1/f_n - x^{1/p}) \ge 2/p - 1/p^{n+1}$. So $\operatorname{dist}(x^{1/p}, L) = 2/p$. The fields $F$ and $L$ are both dense in $\hat L = \hat F$, so their distances to $x^{1/p}$ are both equal to the distance to $\hat F$. $\square$

The field $F$ answers the first part of Question 6.6.13 with no: $x \in F$ has $\nu(x) = 1$, which is linearly independent over $\mathbb{Q}$, and $F \subseteq C_x$, but $d = 1 \ne 0 = s$. By Theorem 6.6.3 with this $x$ the field $F$ has HR($F$), which is also trivial here, because $F = k(x, t)$.

### The pairs (s, d) for m = 1

For $m = 1$ we have $s \in \{0, 1\}$ by Lemma 3.55.6, part 1, and $s \le d \le 2$ by Lemma 6.1.3. So the possible pairs are $(0, 0)$, $(0, 1)$, $(0, 2)$, $(1, 1)$ and $(1, 2)$, and the pair $(1, 0)$ is excluded. Each of the five pairs occurs. The pair $(0, 2)$ is Theorem 6.10.15, and the pair $(0, 1)$ is Theorem 6.10.20.

**Proposition 6.10.21 (the pair (1, 1)).** Let $(F, \nu)$ be in the Setting with $m = 1$.

1. If $\Gamma_F$ is cyclic, then $(s, d) = (1, 1)$.
2. Let $u = \sum_{n \ge 1}x^{n!} \in k((x)) \subseteq H$ and $F = k(x, u)$. Then $F$ is in the Setting with $m = 1$, $\hat F = k((x))$, $(s, d) = (1, 1)$, and $F \subseteq C_x$.
3. The field of Example 6.6.12 has $(s, d) = (1, 1)$, and its value group is not finitely generated.

Status: elementary. We give the proof, and we do not claim it as a result of the project. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found.

This statement is not in Lean.

*Proof.* (1) The group $\Gamma_F$ is not $0$, so it is $\mathbb{Z}\gamma$ with $\gamma > 0$. Lemma 6.10.3 gives $s = d = 1$.

(2) Example 6.6.10 shows that $u$ is transcendental over $k(x)$; its proof uses no hypothesis on $p$. So $\operatorname{trdeg}_kF = 2$, and the other conditions of the Setting hold as in the proof of Theorem 6.10.15, part 1. The field $k((x))$ is closed in $H$, it contains $F$, and $k(x)$ is dense in it. So $\hat F = k((x))$ and $\Gamma_F = \mathbb{Z}$. Part 1 gives $(s, d) = (1, 1)$. Also $F \subseteq k((x)) \subseteq C_x$.

(3) Example 6.6.12, parts 2 and 3. $\square$

**Example 6.10.22 (the pair (0, 0): a perfect completion).** Let $u = \sum_{i \ge 1}x^{i - p^{-i}} \in H$ and $F = k(x, u)$. Then $\hat F = P$, so $\hat F$ is perfect, $(s, d) = (0, 0)$, $F$ is in the Setting with $m = 1$, and $F \subseteq P \subseteq C_x$.

Status: a claim with a written proof. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* The exponents $i - p^{-i}$ lie in $\mathbb{Z}[1/p]$, and only finitely many of them lie below each bound. So $u \in P$ by Lemma 6.10.1, part 4, and $\hat F \subseteq P$, because $P$ is closed. We show $x^{1/p^n} \in \hat F$ by induction on $n$. The case $n = 0$ is clear. Let $x^{1/p^n} \in \hat F$, so $x^{a/p^n} \in \hat F$ for each $a \in \mathbb{Z}$. Let $N \ge 1$. By Lemma 6.10.1, part 3, $u^{p^N} = \sum_{i \ge 1}x^{p^Ni - p^{N-i}}$. For $i \le N$ the exponent is an integer. So

$$z_N = u^{p^N} - \sum_{i \le N}x^{p^Ni - p^{N-i}} = \sum_{l \ge 1}x^{p^N(N+l) - p^{-l}} \in F,$$

where $i = N + l$. The terms with $l \le n$ have exponents in $p^{-n}\mathbb{Z}$, so they lie in $\hat F$. Subtract them from $z_N$, and multiply by $x^{-p^N(N+n+1)}$. The result lies in $\hat F$, and it is

$$\sum_{l \ge n+1}x^{p^N(l - n - 1) - p^{-l}} = x^{-1/p^{n+1}}(1 + \varepsilon_N), \qquad \varepsilon_N = \sum_{l \ge n+2}x^{p^N(l - n - 1) - p^{-l} + p^{-n-1}}.$$

The exponents of $\varepsilon_N$ increase with $l$, so $\nu(\varepsilon_N) = p^N + p^{-n-1} - p^{-n-2}$, which tends to $\infty$ as $N \to \infty$. So these elements of $\hat F$ converge to $x^{-1/p^{n+1}}$, and $x^{-1/p^{n+1}} \in \hat F$, because $\hat F$ is closed. So $x^{1/p^{n+1}} \in \hat F$. This ends the induction. So $\hat F$ contains $k(x^{1/p^n} : n \ge 0)$, and so its closure $P$. So $\hat F = P$. By Lemma 6.2.6, part 3, $P$ is perfect, so $d = 0$. By (F4), $\Gamma_F = \Gamma_P = \mathbb{Z}[1/p]$, and $s = 0$ by Lemma 6.10.2, part 1. If $u$ were algebraic over $k(x)$, then as in the proof of Theorem 6.10.20, part 1, $\hat F$ would be finite over $k((x))$, and $\mathbb{Z}$ would have a finite index in $\mathbb{Z}[1/p]$, which is false. So $\operatorname{trdeg}_kF = 2$, and the other conditions of the Setting hold as in the proof of Theorem 6.10.15, part 1. Finally $P \subseteq C_x$. $\square$

For the pair $(1, 2)$ let $\ell \ne p$ be a prime, and let $R_\ell \subseteq H$ be the field of Example 6.6.12 and of Lemma 6.10.1, part 4: the sums with exponents in $\mathbb{Z}[1/\ell]$ and with finitely many exponents below each bound. For $n \ge 0$ let $K_n \subseteq R_\ell$ be the set of the sums with exponents in $\ell^{-n}\mathbb{Z}$ and with finitely many exponents below each bound. By Lemma 6.10.1, part 4, with $\gamma_1 = \ell^{-n}$, $K_n$ is the closure of $k(x^{1/\ell^n})$, it is complete, and its value group is $\ell^{-n}\mathbb{Z}$. By Example 6.6.12, $R_\ell$ is complete with the value group $\mathbb{Z}[1/\ell]$ and the residue field $k$, and $[R_\ell : R_\ell^p] \le p$. Since $\nu(x) = 1 \notin p\mathbb{Z}[1/\ell]$, we have $x \notin R_\ell^p$. So $[R_\ell : R_\ell^p] = p$, and the field $R_\ell^{1/p} \subseteq \Omega_H$ of the $p$-th roots of the elements of $R_\ell$ has the degree $p$ over $R_\ell$, by the Frobenius isomorphism $R_\ell^{1/p} \to R_\ell$. It contains $x^{1/p}$.

**Lemma 6.10.23 (no immediate finite extension of R_l).** Let $E \subseteq \Omega_H$ be a finite extension of $R_\ell$ with $\Gamma_E = \mathbb{Z}[1/\ell]$. Then $E = R_\ell$.

Status: a claim with a written proof, from Krasner's lemma. An earlier form of the proof had one line by line check inside the project by a reader of the project who did not write it, and the repair of that check (the definition of $g_n$ by truncation) is in the text. The proof of the equality $[E_n : K_n] = e$ below replaces a quoted fact and had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* The separable case. Assume that $E | R_\ell$ is separable, and let $E = R_\ell(\alpha)$ with the minimal polynomial $g = \sum_ja_jX^j$ and $n_E = \deg g$. If $n_E = 1$ there is nothing to prove, so let $n_E \ge 2$. For $n \ge 0$ and $a \in R_\ell$ let $a^{[n]}$ be the sum of the terms of $a$ with exponents in $\ell^{-n}\mathbb{Z}$. It lies in $K_n$. Let $g_n = \sum_ja_j^{[n]}X^j$. It is monic of degree $n_E$, with coefficients in $K_n$. For each coefficient $a$ and each bound $b$, the finitely many exponents of $a$ below $b$ lie in $\ell^{-n}\mathbb{Z}$ for large $n$, so $\nu(a - a^{[n]}) \ge b$ for large $n$. So $a^{[n]} \to a$, and $g_n(\alpha) = g_n(\alpha) - g(\alpha) = \sum_j(a_j^{[n]} - a_j)\alpha^j$ tends to $0$. Write $g_n = \prod_{r = 1}^{n_E}(X - \beta_{n,r})$ in $\Omega_H$. Then $\sum_r\nu(\alpha - \beta_{n,r}) = \nu(g_n(\alpha)) \to \infty$, so some root $\beta = \beta_{n,r}$ has $\nu(\alpha - \beta) \ge \nu(g_n(\alpha))/n_E$. Choose $n$ so large that $\nu(\alpha - \beta) > \nu(\alpha - \alpha')$ for each conjugate $\alpha' \ne \alpha$ of $\alpha$ over $R_\ell$.

The field $R_\ell$ is complete of rank one, so it is henselian by (F5). Krasner's lemma (fact (c) of Section 3.45, Volume 5, Lemma 4.10.1) gives $E = R_\ell(\alpha) \subseteq R_\ell(\beta)$. Since $[R_\ell(\beta) : R_\ell] \le \deg g_n = n_E$, we get $E = R_\ell(\beta)$, and $g_n$ is the minimal polynomial of $\beta$ over $R_\ell$. So $g_n$ is irreducible over $R_\ell$, and so over $K_n \subseteq R_\ell$. Let $E_n = K_n(\beta)$. Then $[E_n : K_n] = n_E$.

We show that $e = [\Gamma_{E_n} : \ell^{-n}\mathbb{Z}]$ is equal to $n_E$. By (F4), $e \le n_E$. The group $\Gamma_{E_n}$ is a subgroup of $\mathbb{Q}$ with $e\Gamma_{E_n} \subseteq \ell^{-n}\mathbb{Z}$, so it lies in the cyclic group $(e\ell^n)^{-1}\mathbb{Z}$, and it is cyclic, say $\Gamma_{E_n} = \delta\mathbb{Z}$ with $\delta > 0$ and $e\delta = \ell^{-n}$. Let $\pi \in E_n$ with $\nu(\pi) = \delta$. The field $E_n$ is finite over the complete field $K_n$, so it is complete by (F1). Its residue field contains $k$ and lies in the residue field $k$ of $\Omega_H$, so it is $k$. Let $w \in E_n^\times$. Then $\nu(w) = j\delta + q\ell^{-n}$ with $0 \le j < e$ and $q \in \mathbb{Z}$. The element $\pi^jx^{q/\ell^n}$ has the value $\nu(w)$, so the residue of $w/(\pi^jx^{q/\ell^n})$ is some $a \in k^\times$, and $\nu(w - a\pi^jx^{q/\ell^n}) > \nu(w)$, so it is at least $\nu(w) + \delta$. Repeat this with the difference. After $N$ steps, $w$ differs from a sum $\sum_{j < e}\pi^jb_{j,N}$ with $b_{j,N} \in K_n$ by an element of value at least $\nu(w) + N\delta$. In each step the term added to $b_{j,N}$ has a value at least $\nu(w) + N\delta - j\delta$. So for each $j$ the sequence $(b_{j,N})_N$ is a Cauchy sequence in the complete field $K_n$, with a limit $b_j$, and $w = \sum_{j < e}\pi^jb_j$. So $n_E = [E_n : K_n] \le e$, and $e = n_E$.

So $\Gamma_{E_n} = (\ell^nn_E)^{-1}\mathbb{Z}$. It lies in $\Gamma_E = \mathbb{Z}[1/\ell]$, so $1/(\ell^nn_E) = q/\ell^r$ for some integers $q$ and $r$, and $n_E$ divides $\ell^r$. So $n_E = \ell^a$ for some $a \ge 1$. Let $\pi \in E_n$ with $\nu(\pi) = \ell^{-n-a}$. Then $\pi^{\ell^a} = x^{1/\ell^n}v$ with $v \in E_n$ and $\nu(v) = 0$. Let $v_0 \in k^\times$ be the residue of $v$. The field $E_n$ is complete of rank one, so Hensel's lemma (fact (b) of Section 3.45) applies to $X^{\ell^a} - v/v_0$: its reduction $X^{\ell^a} - 1$ has the simple root $1$, because $p \nmid \ell^a$. So it has a root $r \in E_n$. Take $v_1 \in k$ with $v_1^{\ell^a} = v_0$. Then $(\pi/(v_1r))^{\ell^a} = \pi^{\ell^a}/v = x^{1/\ell^n}$. So $\pi/(v_1r) \in E_n$ is a root of $X^{\ell^a} - x^{1/\ell^n}$. The roots of this polynomial in $\Omega_H$ are the $\ell^a$ distinct elements $\zeta x^{1/\ell^{n+a}}$ with $\zeta \in k$ and $\zeta^{\ell^a} = 1$. So $x^{1/\ell^{n+a}} \in E_n$, and $K_n(x^{1/\ell^{n+a}}) \subseteq E_n$. Split an element of $K_{n+a}$ by the classes of its exponents modulo $\ell^{-n}\mathbb{Z}$. This gives $K_{n+a} = \sum_{i < \ell^a}x^{i/\ell^{n+a}}K_n = K_n(x^{1/\ell^{n+a}})$, so $[K_{n+a} : K_n] \le \ell^a$. By (F4), $[K_{n+a} : K_n] \ge \ell^a$, because the index of the value groups is $\ell^a$. So $[K_{n+a} : K_n] = \ell^a$. So $K_{n+a} \subseteq E_n$, both have the degree $\ell^a$ over $K_n$, and $E_n = K_{n+a} \subseteq R_\ell$. So $\beta \in R_\ell$ and $E = R_\ell(\beta) = R_\ell$.

The general case. Let $E_s$ be the separable closure of $R_\ell$ in $E$. Then $\mathbb{Z}[1/\ell] = \Gamma_{R_\ell} \subseteq \Gamma_{E_s} \subseteq \Gamma_E = \mathbb{Z}[1/\ell]$, so the separable case gives $E_s = R_\ell$, and $E | R_\ell$ is purely inseparable. Assume that $E \ne R_\ell$. Take $w \in E \setminus R_\ell$, and the least $e \ge 1$ with $w^{p^e} \in R_\ell$. Then $w' = w^{p^{e-1}}$ is not in $R_\ell$, and $w'^p \in R_\ell$. So $R_\ell(w') \subseteq R_\ell^{1/p}$, and both have the degree $p$ over $R_\ell$. So $R_\ell(w') = R_\ell^{1/p}$ contains $x^{1/p}$, and $1/p \in \Gamma_E = \mathbb{Z}[1/\ell]$. This is false, as in the proof of Lemma 6.10.2, part 2. So $E = R_\ell$. $\square$

**Lemma 6.10.24 (a finite distance).** Let $u = \sum_{i \ge 1}x^{1 - \ell^{-i}} \in H$. Each $\alpha \in \Omega_H$ that is algebraic over $R_\ell$ has $\nu(u - \alpha) < 1$. In particular $\operatorname{dist}(u, \widetilde{k(x)}) \le 1$, and $u$ is transcendental over $k(x)$.

Status: a claim with a written proof, from Lemma 6.10.23. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* Put $T_r = \sum_{i < r}x^{1 - \ell^{-i}} \in R_\ell$ and $\gamma_r = \nu(u - T_r) = 1 - \ell^{-r}$. The numbers $\gamma_r$ increase strictly to $1$. No $w \in R_\ell$ has $\nu(u - w) \ge 1$. Otherwise $w$ and $u$ have the same coefficients below $1$, and the support of $w$ contains each $1 - \ell^{-i}$, infinitely many exponents below $1$.

For a nonzero $g \in R_\ell[X]$ write $g = e\prod_j(X - \alpha_j)$ in $\Omega_H$, and let $k_g$ be the number of the roots $\alpha_j$ with $\nu(u - \alpha_j) \ge 1$. For such a root, $\nu(T_r - \alpha_j) = \gamma_r$, because $\nu(T_r - u) = \gamma_r < 1 \le \nu(u - \alpha_j)$. For a root with $\nu(u - \alpha_j) < 1$ we have $\nu(T_r - \alpha_j) = \nu(u - \alpha_j)$ as soon as $\gamma_r > \nu(u - \alpha_j)$. So for large $r$

$$\nu(g(T_r)) = \nu(e) + \sum_{\nu(u - \alpha_j) < 1}\nu(u - \alpha_j) + k_g\gamma_r.$$

So $\nu(g(T_r))$ is constant for large $r$ if and only if $k_g = 0$. In this case we call this constant the eventual value of $g$. It is a value of an element of $R_\ell$, so it lies in $\mathbb{Z}[1/\ell]$.

Assume that some nonzero $g$ has $k_g > 0$. Take such a $g$ of least degree, and a root $\alpha$ of $g$ with $\nu(u - \alpha) \ge 1$. Let $E = R_\ell(\alpha)$. Then $[E : R_\ell] \le \deg g$. Each nonzero element of $E$ is $f(\alpha)$ for some nonzero $f \in R_\ell[X]$ with $\deg f < [E : R_\ell] \le \deg g$. By the choice of $g$, $k_f = 0$. So each root $\beta$ of $f$ has $\nu(u - \beta) < 1 \le \nu(u - \alpha)$, and so $\nu(\alpha - \beta) = \nu(u - \beta)$. So $\nu(f(\alpha))$ is the eventual value of $f$, and it lies in $\mathbb{Z}[1/\ell]$. So $\Gamma_E = \mathbb{Z}[1/\ell]$, and Lemma 6.10.23 gives $E = R_\ell$. Then $\alpha \in R_\ell$ with $\nu(u - \alpha) \ge 1$, which is false by the first paragraph. So $k_g = 0$ for each nonzero $g$. Each $\alpha$ algebraic over $R_\ell$ is a root of such a $g$, so $\nu(u - \alpha) < 1$.

The elements of $\widetilde{k(x)}$ are algebraic over $k(x) \subseteq R_\ell$, so the distance is at most $1$. If $u$ were algebraic over $k(x)$, then $\alpha = u$ would give $\nu(u - \alpha) = \infty$. $\square$

The truncations $T_r$ are algebraic over $k(x)$, so in fact $\operatorname{dist}(u, \widetilde{k(x)}) = 1$.

**Theorem 6.10.25 (the pair (1, 2)).** Let $\ell \ne p$ be a prime, $u = \sum_{i \ge 1}x^{1 - \ell^{-i}} \in H$ and $F = k(x, u)$. Then $F$ is in the Setting with $m = 1$, $s = 1$ and $d = 2$. Also $F \not\subseteq C_x$, and $\Gamma_F$ is not cyclic.

Status: a claim with a written proof, from Lemmas 6.10.23 and 6.10.24. It had one line by line check inside the project by a reader of the project who did not write it, and no false step was found. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* By Lemma 6.10.24, $u$ is transcendental over $k(x)$, so $\operatorname{trdeg}_kF = 2$, and the other conditions of the Setting hold as in the proof of Theorem 6.10.15, part 1. The elements $x$ and $u$ lie in $H_{\mathbb{Z}[1/\ell]}$, so $1 \in \Gamma_F \subseteq \mathbb{Z}[1/\ell]$, and $s = 1$ by Lemma 6.10.2, part 2. Since $1/p \notin \mathbb{Z}[1/\ell]$ and $\Gamma_{\hat F} = \Gamma_F$ by (F4), the element $x$ is not a $p$-th power in $\hat F$. By Lemma 6.10.24 and Corollary 6.10.8, with $\Omega = \Omega_H$, $u \notin \hat F^p(x)$. So $x, u$ are $p$-independent in $\hat F$, $d \ge 2$, and $d = 2$ by Lemma 6.1.3. By Lemma 6.10.24, $u \notin C_x$, so $F \not\subseteq C_x$. By Lemma 6.10.3 a cyclic $\Gamma_F$ would give $d = 1$. $\square$

As in Theorem 6.10.15, here $d = m + 1$, so $\hat F$ is separable over $F$ (Corollary 6.8.14), and no $z \in F$ has $F \subseteq C_z$ (Corollary 6.8.10). This field does not answer Question 6.6.14, because $d = s + 1$.

The table collects the pairs for $m = 1$.

| $(s, d)$ | occurs | example | $F \subseteq C_x$ for the $x$ of the example |
|---|---|---|---|
| $(1, 0)$ | no | Lemma 6.1.3 | |
| $(1, 1)$ | yes; each cyclic $\Gamma_F$ gives it | Proposition 6.10.21, Example 6.6.12 | yes |
| $(1, 2)$ | yes | Theorem 6.10.25 | no |
| $(0, 0)$ | yes | Example 6.10.22 | yes |
| $(0, 1)$ | yes | Theorem 6.10.20 | yes |
| $(0, 2)$ | yes | Theorem 6.10.15 | no |

The last column agrees with Corollaries 6.8.10 and 6.8.14: for $m = 1$ a field with $d = 2$ lies in no $C_z$ with $z \in F$, and a field with $d \le 1$ lies in some $C_x$ by Theorem 6.8.3.

### Answers to the questions of Section 6.6

- Question 6.6.14: no. Theorem 6.10.15 gives a field in the Setting with $m = 1$, $s = 0$ and $d = 2 > s + 1$. Corollary 6.10.17 gives for each $m \ge 1$ a field with $s = m - 1$ and $d = m + 1 = s + 2$. For $m \ge 3$ these fields lie in the wild case $s < m$. By Lemma 6.5.4, part 3, the completion of each of these fields is finite over no base $P_{x,S}$ with condition (a) of Definition 6.3.1, because $d \ne s$.
- Question 6.6.13, first part: no. Theorem 6.10.20 gives a field in the Setting with $m = 1$ and $x \in F$ with $F \subseteq C_x$, and there $d = 1 \ne 0 = s$. This answers the question as it is posed. The counterexample has $m = 1$. For $m \ge 2$, and in particular in the wild case of Problem 6.1.2 with $m \ge 3$, this section gives no field with $F \subseteq C_x$ and $d \ne s$ (Question 6.10.28).
- Question 6.6.13, second part, and Question 6.6.15 were answered in Section 6.8. The examples of this section agree with these answers.

What is not known. We do not know which pairs $(s, d)$ with $s \le d \le m + 1$ occur for $m \ge 2$. We know $(m, m)$ and $(m, m + 1)$ from Chapter 5 and Section 6.6, and $(m - 1, m + 1)$ from Corollary 6.10.17, and Section 6.5 gives fields of dense type with $d = s$. We know no field with $d \ge s + 3$. We do not know the pair $(s, d)$ of the field of Theorem 6.10.15 for a sequence $c$ with some $D_n(c) = 0$.

**Question 6.10.26 (the degenerate sequences).** Let $c$ be a sequence in $k$ with $c_1 \ne 0$ and $D_n(c) = 0$ for some $n$, and let $t = \omega(c)$ be transcendental over $k(x)$. What is $d$ for $F = k(x, t)$? For example, what is $d$ when $c$ is a sequence of $0$ and $1$ with growing gaps between the entries $1$?

Status: open.

This statement is not in Lean.

If all $c_i$ are $1$, then $t = \theta_1$ is algebraic over $k(x)$, and $F$ is not in the Setting. Hypothesis (G) is used only in Lemma 6.10.11, part 2, and in Lemma 6.10.12.

**Question 6.10.27 (a larger gap).** Is there a field in the Setting with $d \ge s + 3$? Can a field $k(x_1, \dots, x_m, t)$ in which $t$ is a sum of series of the form $\omega$ in several of the $x_i$ have $s < m - 1$ and $d = m + 1$?

Status: both parts have the answer yes for each $m \ge 2$, by Proposition 6.22.16, with its status. Let the sequence $(a_r)$ have the condition $(\mathrm{G}_T)$ of Section 6.22. Such a sequence exists by Lemma 6.22.13, part 3. Then the field $k(x_1, \dots, x_m, T)$ of Section 6.22 is in the Setting with $s = 0$ and $d = m + 1 \ge s + 3$ (Proposition 6.22.16, parts 1, 2 and 4), and $T = \sum_{i=1}^m\sum_{l \ge 1}a_{ml+1-i}x_i^{-1/p^l}$ is a sum of series of the form $\omega$ in the $x_i$.

This statement is not in Lean.

**Question 6.10.28 (the first part of Question 6.6.13 for larger m).** Let $m \ge 2$, or $m \ge 3$ and $s < m$. Is there a field in the Setting with $s < d \le m$? By Theorem 6.8.3 such a field has $x \in F^m$ with values that are linearly independent over $\mathbb{Q}$ and $F \subseteq C_x$, and so it answers the first part of Question 6.6.13 with no for this $m$.

Status: open.

This statement is not in Lean.

### What this section does not prove

- It does not prove HR($F$) or M($F$) in any new case. All fields of this section have the form $k(x, t)$ or $k(x_1, \dots, x_m, t)$, so HR($F$) holds trivially for them. The section does not prove local uniformization in any case, and it does not solve Problem 6.1.2 or Problem 6.8.16.
- It does not prove $\mathrm{Res}(p, 4)$, and it proves nothing on resolution of singularities.
- It answers the first part of Question 6.6.13 only with a field with $m = 1$. It gives no field with $m \ge 2$ and $s < d \le m$ (Question 6.10.28). Example 7.8.5 gives such a field for each $m \ge 2$.
- It does not compute $d$ for $t = \omega(c)$ when some $D_n(c) = 0$ (Question 6.10.26), and it does not decide whether $d \ge s + 3$ occurs (Question 6.10.27). Section 6.22 decides this question: Proposition 6.22.16 gives fields with $s = 0$ and $d = m + 1$ for each $m \ge 2$.
- For the field of Theorem 6.10.20 it does not decide whether $F \cap \hat F^p \ne F^p$. Remark 6.8.15 shows that this condition is not equivalent to $d \le m$ in general.
- The claim that no $z \in F^m$ has $F \subseteq C_z$, in Theorems 6.10.15 and 6.10.25 and in Corollary 6.10.17, depends on Corollary 6.8.10. Only the case $z = x$ of Theorem 6.10.15 has a direct proof here (Proposition 6.10.16), and Lemma 6.10.24 gives the case $z = x$ of Theorem 6.10.25.
- It does not prove the quoted facts: that a Hahn field is a field [Kap42], Krasner's lemma, Hensel's lemma, the facts (F1), (F3), (F4), (F5) and (F6), and the handbook statements that it uses (Lemmas 3.55.5, 3.55.6, 6.1.3, 6.2.2, 6.2.6 and 6.5.4, Examples 6.6.10 and 6.6.12, Theorem 6.8.3 and Corollaries 6.8.10 and 6.8.14).

### Status

- Lemmas 6.10.10 to 6.10.14, 6.10.18, 6.10.19, 6.10.23 and 6.10.24, Theorems 6.10.15, 6.10.20 and 6.10.25, Corollary 6.10.17, Proposition 6.10.16 and Example 6.10.22 are claims with a written proof. An earlier form of their proofs had one line by line check inside the project by a reader of the project who did not write them, and no false step was found. The repair of that check (the definition of $g_n$ by truncation in Lemma 6.10.23) is in the text. No outside expert has read them, and they are not in a journal.
- Lemmas 6.10.2 to 6.10.7, Corollary 6.10.8, Proposition 6.10.21 and parts 2 and 3 of Lemma 6.10.1 are elementary or standard, with proofs.
- These parts are new in this text and had no check by a second person: Lemma 6.10.1, parts 4 and 5, and the proof of the last sentence of part 1; Lemma 6.10.2, part 3; Lemma 6.10.4; the proof in Lemma 6.10.3 that the map is a homomorphism of fields; Lemma 6.10.10, part 4; the proof of the equality $[E_n : K_n] = e$ in Lemma 6.10.23; the use of one constant for each derivation in Corollary 6.10.17. The proof of Proposition 6.10.16, part 1, was found in the line by line check, and it had no other check by a second person.
- The quoted facts are the theorem of Hahn that a Hahn field is a field [Kap42], Krasner's lemma (Volume 5, Lemma 4.10.1, with a proof there), Hensel's lemma (fact (b) of Section 3.45) and the facts (F1), (F3), (F4), (F5) and (F6). The claims on separability and on the fields $C_z$ in Theorems 6.10.15, 6.10.20 and 6.10.25 and in Corollary 6.10.17 use Corollaries 6.8.10 and 6.8.14, with the status that Section 6.8 gives them.
- Question 6.10.26 is open. Question 6.10.28 has the answer yes by Example 7.8.5 of Section 7.8, with its status. Question 6.10.27 has the answer yes by Proposition 6.22.16 of Section 6.22, with its status.
- The bound for a polynomial in the proof of Lemma 6.10.7 is in Lean, in `Singularity/Valuation/DerivativeValueBound.lean` (the declarations named at the lemma). The derivations, the fields of the examples and each other statement of this section are not in Lean. The map has no nodes for these statements yet.

### Notes and references

The two tools, the extension of a derivation with a bound to the completion and the bound from a finite distance, are elementary, and we do not claim them as new. Key polynomials of the kind of Lemma 6.10.12 are a classical tool of valuation theory, in the tradition of MacLane. We know no source for the examples of Theorems 6.10.15 and 6.10.20 and of Corollary 6.10.17 in this form. This was not checked against the literature in full, and it does not show that they are new. Defect extensions given by Artin-Schreier towers in Hahn fields, as in Lemma 6.10.18, are classical; Example 6.2.7 uses the first step.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: the theorem of Hahn that a Hahn field is a field, in Lemma 6.10.1, part 1, as in Example 6.2.7. Not compared: we did not compare the statement with the paper.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, henselizations, the fundamental inequality and algebraic closures, through (F1), (F4), (F5) and (F6).
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 26 ($p$-bases and the criterion of MacLane), through (F3), Lemma 3.55.5 and Corollary 6.8.14.
