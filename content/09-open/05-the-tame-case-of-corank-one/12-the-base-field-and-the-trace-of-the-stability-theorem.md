---
title: The base field and the trace of the stability theorem
nodes: []
sources: [Kuh10, Kuh10b, Kuh-book, Lan02]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The base field and the trace of the stability theorem

Section 5.11 proves that the henselization of a monomial field is defectless, and it does not use [Kuh10, Theorem 1.1] (Theorem 5.11.8, part 1, and the paragraph after it). Lemma 3.46.6, part 1, needs more: the field $K_0 = k(u_1, \dots, u_m)$ of Setting RF itself must be defectless. Section 5.11 left the step from $K_0^h$ to $K_0$ open. This section proves this step for each valued field (Theorem 5.12.3). The proof is elementary. It uses the tensor product $L \otimes_K K^h$, the universal property of the henselization and the fundamental inequality, and it needs no hypothesis on the field. With Theorem 5.11.8 it gives Lemma 3.46.6, part 1, without [Kuh10] (Corollary 5.12.4). Then the section shows that Section 3.55 needs [Kuh10b, Proposition 2.8] only for the algebraic maximality of $K_\infty$, and that Theorem 5.11.3 gives this (Proposition 5.12.5). Remark 5.12.6 follows each use of [Kuh10, Theorem 1.1] in the proof of Theorem 5.1.1 and names the statement that now replaces it.

### The setting of the section

In Lemmas 5.12.1 and 5.12.2 and in Theorem 5.12.3, $(K, v)$ is a valued field, with no condition on its rank or on its characteristic. A henselization $(K^h, v)$ of $(K, v)$ is as in fact (a) of Section 3.45: it is a henselian valued field extension of $(K, v)$, and for each henselian valued field extension $(H, w)$ of $(K, v)$ there is exactly one embedding $K^h \to H$ over $K$ that respects the valuations. The extension $K^h | K$ is separable algebraic and immediate (fact (a)). A finite extension of a henselian field is henselian, and the valuation has exactly one extension to it (fact (b) of Section 3.45 and Theorem 4.2.11, part 4).

For a finite extension $L$ of $K$ and an extension $w$ of $v$ to $L$, let $e(w | v) = (w(L^\times) : v(K^\times))$ and let $f(w | v)$ be the degree of the residue field of $w$ over that of $v$. The field $K$ is *defectless* if for each finite extension $L$ of $K$ the valuation $v$ has finitely many extensions $w_1, \dots, w_r$ to $L$ and $\sum_ie(w_i | v)f(w_i | v) = [L : K]$. This is the definition of Section 3.46 (the paragraph before Theorem 3.46.3). For a henselian field $K$ there is one extension, and the condition is $[L : K] = e(L | K)f(L | K)$, as in Section 3.55. All rings are commutative with $1$, and a ring homomorphism maps $1$ to $1$. A ring homomorphism from a field to a nonzero ring is injective.

### The tensor product with the henselization

**Lemma 5.12.1 (finite reduced algebras).**

1. Let $F_1$ be a field, and let $A \ne 0$ be an $F_1$-algebra of finite dimension. Assume that $A$ is reduced: $0$ is its only nilpotent element. Then there are fields $N_1, \dots, N_s$ that are $F_1$-algebras, and an isomorphism of $F_1$-algebras $A \to N_1 \times \cdots \times N_s$.
2. Let $K$ be a field, let $L$ be a finite extension of $K$, and let $K'$ be a separable algebraic extension of $K$. Then the ring $L \otimes_KK'$ is reduced.

Status: standard. We give the proof, and we do not claim that it is new. It uses the theorem of the primitive element, the Chinese remainder theorem and the bases of a tensor product [Lan02].

Lean: not in Lean (tamnd/singularity-lean#580, K1)

*Proof.* (1) We use induction on $\dim_{F_1}A$. Assume first that $A$ has no zero divisors. For $a \ne 0$ the map $y \mapsto ay$ is $F_1$-linear and injective, so it is onto, and $ay = 1$ for some $y$. So $A$ is a field, and $s = 1$. Assume now that $xy = 0$ with $x \ne 0$ and $y \ne 0$. The subspaces $x^jA$ decrease, and they have finite dimension, so $x^kA = x^{k+1}A$ for some $k \ge 1$. So $x^k = x^{k+1}z$ for some $z \in A$. By induction on $j$ we get $x^k = x^{k+j}z^j$ for each $j \ge 1$, and for $j = k$ this gives $x^k = x^{2k}z^k$. Put $e = x^kz^k$. Then $e^2 = x^{2k}z^k \cdot z^k = x^kz^k = e$. If $e = 0$, then $x^k = x^k \cdot x^kz^k = 0$, so $x$ is nilpotent and $x = 0$, which is false. If $e = 1$, then $x \cdot x^{k-1}z^k = 1$, so $x$ is a unit and $y = x^{-1}xy = 0$, which is false. Put $e' = 1 - e$. Then $e'^2 = e'$, $ee' = 0$ and $e + e' = 1$. The sets $eA$ and $e'A$ are rings with the units $e$ and $e'$, and $F_1$-algebras. The map $a \mapsto (ea, e'a)$ is a homomorphism of $F_1$-algebras $A \to eA \times e'A$, and $(b, b') \mapsto b + b'$ is its inverse, because $eb = b$ and $eb' = 0$ for $b \in eA$ and $b' \in e'A$. The rings $eA$ and $e'A$ are not $0$, so their dimensions are smaller than $\dim_{F_1}A$. They are reduced, because a nilpotent element of $eA$ is nilpotent in $A$. The induction hypothesis for $eA$ and $e'A$ gives part 1.

(2) Let $l_1, \dots, l_n$ be a basis of $L$ over $K$. Each element of $L \otimes_KK'$ has exactly one form $\sum_tl_t \otimes c_t$ with $c_t \in K'$ [Lan02, Chapter XVI, Section 2]. Let $a = \sum_tl_t \otimes c_t$ be nilpotent. The field $K'' = K(c_1, \dots, c_n) \subseteq K'$ is a finite separable extension of $K$. The ring homomorphism $L \otimes_KK'' \to L \otimes_KK'$ is injective, by the uniqueness of the form, and $a$ is the image of an element $a''$. If $a^r = 0$, then $a''^r = 0$. So it is sufficient to show that $L \otimes_KK''$ is reduced. By the theorem of the primitive element [Lan02, Chapter V, Section 4], $K'' = K(\beta)$ with $\beta$ separable over $K$. Let $g \in K[X]$ be its minimal polynomial, of degree $d$. Then $K'' \cong K[X]/(g)$ by $h(\beta) \mapsto h(X)$. The map $l \otimes h(\beta) \mapsto lh(X)$ is a ring homomorphism $L \otimes_KK'' \to L[X]/(g)$. It maps the $K$-basis $(l_t \otimes \beta^j)_{t \le n, j < d}$ onto the $K$-basis $(l_tX^j)_{t \le n, j < d}$, so it is an isomorphism. The polynomial $g$ has no multiple root in an algebraic closure of $L$, because it is separable. So $g = g_1 \cdots g_r$ in $L[X]$ with monic irreducible $g_t$ that are pairwise distinct, because a square factor $g_t^2$ would give a multiple root. Distinct monic irreducible polynomials are coprime. The Chinese remainder theorem [Lan02, Chapter II, Section 2] gives $L[X]/(g) \cong \prod_tL[X]/(g_t)$, and this is a product of fields. A product of fields is reduced. $\square$

**Lemma 5.12.2 (the factors of $L \otimes_KK^h$).** Let $(K, v)$ be a valued field with a henselization $K^h$, and let $L$ be a finite extension of $K$ of degree $n$. Put $A = L \otimes_KK^h$, a $K^h$-algebra of dimension $n$. By Lemma 5.12.1, with $F_1 = K^h$ and $K' = K^h$, there is an isomorphism of $K^h$-algebras $A \to N_1 \times \cdots \times N_s$ onto a product of fields. Let $\pi_j \colon A \to N_j$ be its components, and put $\lambda_j(l) = \pi_j(l \otimes 1)$ for $l \in L$ and $\kappa_j(c) = \pi_j(1 \otimes c)$ for $c \in K^h$.

1. The maps $\lambda_j \colon L \to N_j$ and $\kappa_j \colon K^h \to N_j$ are embeddings of fields that agree on $K$. Each element of $N_j$ is a finite sum $\sum\lambda_j(l)\kappa_j(c)$. The field $N_j$ is a finite extension of $\kappa_j(K^h)$, and $\sum_j[N_j : \kappa_j(K^h)] = n$.
2. Let $u_j$ be the unique extension to $N_j$ of the valuation of $\kappa_j(K^h)$, moved from $K^h$ by $\kappa_j$. Then $(N_j, u_j)$ is henselian, and $w_{(j)} = u_j \circ \lambda_j$ is an extension of $v$ to $L$.
3. Let $w$ be an extension of $v$ to $L$. Then there is exactly one $j$ with $w_{(j)} = w$. For this $j$, a henselization $L^h_w$ of $(L, w)$ and $(N_j, u_j)$ are isomorphic as valued fields over $L$, where $L$ maps to $N_j$ by $\lambda_j$.
4. The map $j \mapsto w_{(j)}$ is a bijection from $\{1, \dots, s\}$ onto the set of the extensions of $v$ to $L$. In particular this set is finite. For each $j$, $e(N_j | \kappa_j(K^h)) = e(w_{(j)} | v)$ and $f(N_j | \kappa_j(K^h)) = f(w_{(j)} | v)$.

Status: standard in substance. We give the proof, and we do not claim that it is new. It uses only fact (a) of Section 3.45, fact (b) of Section 3.45 with Theorem 4.2.11, part 4, and Lemma 5.12.1.

Lean: not in Lean (tamnd/singularity-lean#580, K1)

*Proof.* The ring $A$ is reduced by Lemma 5.12.1, part 2, because $K^h | K$ is separable algebraic (fact (a)). If $l_1, \dots, l_n$ is a basis of $L$ over $K$, then $l_1 \otimes 1, \dots, l_n \otimes 1$ is a basis of $A$ over $K^h$ [Lan02, Chapter XVI, Section 2]. So $\dim_{K^h}A = n$, and $A \ne 0$. Let $\varepsilon_j \in A$ be the element with $\pi_j(\varepsilon_j) = 1$ and $\pi_i(\varepsilon_j) = 0$ for $i \ne j$. Then $\varepsilon_j^2 = \varepsilon_j$, $\varepsilon_i\varepsilon_j = 0$ for $i \ne j$, and $\sum_j\varepsilon_j = 1$.

(1) The map $\pi_j$ is a surjective ring homomorphism, and $l \mapsto l \otimes 1$ and $c \mapsto 1 \otimes c$ are ring homomorphisms. So $\lambda_j$ and $\kappa_j$ are ring homomorphisms from fields to a field, and they are injective. For $a \in K$ we have $a \otimes 1 = 1 \otimes a$, so $\lambda_j(a) = \kappa_j(a)$. The ring $A$ is spanned by the elements $l \otimes c$, and $\pi_j(l \otimes c) = \lambda_j(l)\kappa_j(c)$. The algebra $K^h \to A$ is $c \mapsto 1 \otimes c$, so $K^h$ acts on $N_j$ through $\kappa_j$. The isomorphism $A \to \prod_jN_j$ is $K^h$-linear, so $n = \dim_{K^h}A = \sum_j[N_j : \kappa_j(K^h)]$.

(2) The field $\kappa_j(K^h)$ with the moved valuation is henselian. The field $N_j$ is a finite extension of it, so $N_j$ is henselian, and the valuation has exactly one extension $u_j$ to $N_j$ (fact (b) of Section 3.45 and Theorem 4.2.11, part 4). For $a \in K$ we have $u_j(\lambda_j(a)) = u_j(\kappa_j(a)) = v(a)$, because the valuation of $K^h$ extends $v$. So $u_j \circ \lambda_j$ is a valuation of $L$ that extends $v$.

(3) Existence. The field $L^h_w$ is a henselian valued field extension of $(K, v)$, through $K \subseteq L$. By fact (a) for $K$ there is an embedding $\varphi \colon K^h \to L^h_w$ over $K$ that respects the valuations. The map $(l, c) \mapsto l\varphi(c)$ from $L \times K^h$ to $L^h_w$ is $K$-bilinear, so there is a ring homomorphism $\theta \colon A \to L^h_w$ with $\theta(l \otimes c) = l\varphi(c)$. The elements $\theta(\varepsilon_j)$ are idempotents of a field, so each is $0$ or $1$. Their sum is $1$ and their products in pairs are $0$, so $\theta(\varepsilon_{j_0}) = 1$ for exactly one $j_0$. For $a \in A$ we have $\theta(a) = \theta(a)\theta(\varepsilon_{j_0}) = \theta(a\varepsilon_{j_0})$. If $\pi_{j_0}(a) = 0$, then $a\varepsilon_{j_0} = 0$ and $\theta(a) = 0$. So there is a ring homomorphism $\chi \colon N_{j_0} \to L^h_w$ with $\theta = \chi \circ \pi_{j_0}$. It is injective. It has $\chi(\lambda_{j_0}(l)) = \theta(l \otimes 1) = l$ for $l \in L$ and $\chi \circ \kappa_{j_0} = \varphi$. The valuation of $L^h_w$, moved to $N_{j_0}$ by $\chi$, extends the valuation of $\kappa_{j_0}(K^h)$, because $\varphi$ respects the valuations. By the uniqueness in part 2 it is $u_{j_0}$. So for $l \in L$ the value $w(l)$ of $l = \chi(\lambda_{j_0}(l))$ is $u_{j_0}(\lambda_{j_0}(l))$, and $w_{(j_0)} = w$.

Uniqueness. Let $j$ be an index with $w_{(j)} = w$. Then $(N_j, u_j)$, with $\lambda_j$, is a henselian valued field extension of $(L, w)$. By fact (a) for $(L, w)$ there is an embedding $\psi \colon L^h_w \to N_j$ with $\psi(l) = \lambda_j(l)$ for $l \in L$ that respects the valuations. The maps $\psi \circ \varphi$ and $\kappa_j$ are embeddings $K^h \to N_j$ that respect the valuations and agree with $\lambda_j$ on $K$. Here $(N_j, u_j)$ is a henselian valued field extension of $(K, v)$ through $\lambda_j$. By the uniqueness in fact (a) for $K$, $\psi \circ \varphi = \kappa_j$. So $\psi(\theta(l \otimes c)) = \lambda_j(l)\kappa_j(c) = \pi_j(l \otimes c)$ for all $l$ and $c$. Both $\psi \circ \theta$ and $\pi_j$ are additive, so $\psi \circ \theta = \pi_j$. Then $\pi_j(\varepsilon_{j_0}) = \psi(\theta(\varepsilon_{j_0})) = \psi(1) = 1$. So $j = j_0$.

The isomorphism. Take $j = j_0$ and $\psi$ as above. The image of $\psi$ is a subfield of $N_j$ that contains $\lambda_j(L)$ and $\psi(\varphi(K^h)) = \kappa_j(K^h)$. By part 1 it contains each element of $N_j$. So $\psi$ is an isomorphism of valued fields over $L$.

(4) By part 3 each extension $w$ of $v$ to $L$ is $w_{(j)}$ for exactly one $j$, and by part 2 each $w_{(j)}$ is an extension of $v$. This gives the bijection. Let $w = w_{(j)}$. By part 3 and fact (a) for $(L, w)$, the extension $(N_j, u_j) | (\lambda_j(L), w)$ is immediate. The extension $K^h | K$ is immediate (fact (a)). So $u_j(N_j^\times) = w(L^\times)$ and the value group of $\kappa_j(K^h)$ is $v(K^\times)$, and the same holds for the residue fields. This gives the two equalities. $\square$

**Theorem 5.12.3 (the descent of defectlessness).** Let $(K, v)$ be a valued field, and let $K^h$ be a henselization of $(K, v)$. If $K^h$ is defectless, then $K$ is defectless.

The theorem needs no hypothesis on the rank of $v$, on the characteristic or on the residue field.

Status: known. It is one direction of Theorem 2.3 of F.-V. Kuhlmann, The defect, in Commutative Algebra, Springer, 2011, 277-318, arXiv 1004.2135 (Section 4.2, the paragraph after Theorem 4.2.5, quotes it as the statement that a valued field is defectless if and only if its henselization is defectless). We give a complete proof, and we do not claim that it is new. The proof uses Lemmas 5.12.1 and 5.12.2 and the facts (a) and (b) of Section 3.45. It is not yet in a journal. The text had no check by a reader of the project who did not write it.

Lean: not in Lean (tamnd/singularity-lean#580, K1)

*Proof.* Let $L$ be a finite extension of $K$ of degree $n$, and take $A$, $N_j$, $\kappa_j$ and $w_{(j)}$ as in Lemma 5.12.2. The map $\kappa_j$ is an isomorphism of valued fields from $K^h$ onto $\kappa_j(K^h)$, so $\kappa_j(K^h)$ is henselian and defectless. The field $N_j$ is a finite extension of it. So $[N_j : \kappa_j(K^h)] = e(N_j | \kappa_j(K^h))f(N_j | \kappa_j(K^h))$. By Lemma 5.12.2, parts 1 and 4,
$$n = \sum_{j=1}^s[N_j : \kappa_j(K^h)] = \sum_{j=1}^se(w_{(j)} | v)f(w_{(j)} | v) = \sum_we(w | v)f(w | v),$$
where the last sum runs over the extensions $w$ of $v$ to $L$. These are finitely many, by Lemma 5.12.2, part 4. So $K$ is defectless. $\square$

The converse, that $K^h$ is defectless when $K$ is defectless, is the other direction of Theorem 2.3 of The defect. This section does not use it and does not prove it.

### The base field of Setting RF

**Corollary 5.12.4 (a monomial field is defectless).** Let $k$ be an algebraically closed field of characteristic $p > 0$. Let $K' = k(w_1, \dots, w_m)$ be a field with a valuation $\nu$ that is trivial on $k$ and has real values, and assume that $\nu(w_1), \dots, \nu(w_m)$ are linearly independent over $\mathbb{Q}$. Then each henselization of $K'$ is defectless, and $K'$ is defectless.

1. In Setting RF, $(K_0, v)$ is defectless. This is Lemma 3.46.6, part 1, and this proof replaces the proof there through Theorem 3.46.3.
2. Each monomial base $K_1$ of Definition 4.2.1 is defectless.

The proof uses neither [Kuh10, Theorem 1.1] nor Theorem 2.3 of The defect.

Status: a result of this project. The statement is known: it is a case of [Kuh10, Theorem 1.1]. The proof is a second proof. It rests on Volume 5, Theorem 4.5.24, through Lemma 5.11.1, Proposition 5.11.6 and Lemma 5.11.7, and on Theorem 5.12.3. It is not yet in a journal. The text had no check by a reader of the project who did not write it, and no outside expert has read it.

Lean: not in Lean (tamnd/singularity-lean#580, K1)

*Proof.* Let $N$ be a henselization of $K'$. The extension $N | K'$ is immediate (fact (a)), so the valuation of $N$ has real values, and it is trivial on $k$. By Lemma 5.11.1, part 1, for $N$ and the $w_j$, the $w_j$ are algebraically independent over $k$, and $K'$ has the value group $\Gamma' = \bigoplus_j\mathbb{Z}\nu(w_j)$ and the residue field $k$. So $N$ has the value group $\Gamma'$ and the residue field $k$. Let $\bar N$ be an algebraic closure of $N$ with the unique extension of $\nu$, and let $F \subseteq \bar N$ be a finite extension of $N$. We repeat the proof of Theorem 5.11.8, part 1, with $K'$ in place of $K_1$. The field $F$ is henselian (Theorem 4.2.11, part 4), it contains $k$, and $\nu$ is trivial on $k$. The values of $F$ lie in the divisible hull of $\Gamma'$, so they are real. The residue field of $F$ is algebraic over $k$, so it is $k$. By the fundamental inequality (Theorem 4.2.10), $(\Gamma_F : \Gamma') \le [F : N]$. So $\Gamma_F$ is a finitely generated torsion free group of rational rank $m$, and it is free of rank $m$ (Lemma 3.55.6, part 4). The field $F$ is algebraic over $K'$, so $\operatorname{trdeg}_kF = m$. Choose elements of $F$ whose values form a basis of $\Gamma_F$. Proposition 5.11.6 shows that $F$ is algebraically maximal. Each finite extension of $N$ is isomorphic over $N$ to such a field $F$, with the restricted valuation (Theorem 4.2.11, part 4). So each finite extension of $N$ is algebraically maximal. The residue field $k$ has the characteristic $p$, so Lemma 5.11.7, part 2, shows that $N$ is defectless. Theorem 5.12.3 shows that $K'$ is defectless.

(1) In Setting RF the valuation $v = \nu|_{K_0}$ is trivial on $k$, its values are real, and $\nu(u_1), \dots, \nu(u_m)$ are linearly independent over $\mathbb{Q}$ (Definition 3.46.1). Take $w_j = u_j$.

(2) A monomial base is $K_1 = k(z_1, \dots, z_m)$ with values $\nu(z_j)$ that are linearly independent over $\mathbb{Q}$ (Definition 4.2.1). Take $w_j = z_j$. $\square$

Lemma 3.46.6, part 1, is used only in Lemma 3.46.13 (the step "The field $K_0$ is defectless"). Lemma 3.46.6, part 2, does not use [Kuh10]. So Lemma 3.46.13, Proposition 3.46.14, Theorem 3.46.15 and Proposition 3.46.16 hold with Corollary 5.12.4, part 1, in place of Lemma 3.46.6, part 1, and with their other cited input, [Nar21] and [NN, Section 7]. Section 3.47 cites [Kuh10] only through Lemma 3.46.6 (its Notes and references), and Section 3.50 cites it only through Theorem 3.47.2 (its Notes and references). So Theorem 3.47.2 and Proposition 3.50.7 also hold without [Kuh10, Theorem 1.1], with the other input that they cite. We do not edit Sections 3.46, 3.47 and 3.50. Section 3.46 has a pointer to Corollary 5.12.4 after Lemma 3.46.6.

### Section 3.55 without Kuhlmann's classification

**Proposition 5.12.5 (the field $K_\infty$ without Theorem 3.55.13).** Take the tame case of Section 3.55.

1. $K_\infty$ is the field $B$ of Section 5.11 for the union base pair $(\Gamma_F, \Gamma)$, with $L = F^h$ and the homomorphism $\varphi$ of Lemma 3.55.11. So $K_\infty$ is algebraically maximal (Theorem 5.11.3, part 1) and defectless (Theorem 5.11.8, part 2). This is Lemma 3.55.14, part 3.
2. Lemma 3.55.14, part 4, Proposition 3.55.16, Lemma 3.55.18 and Proposition 3.55.19 hold with the same proofs and with part 1 in place of Lemma 3.55.14, part 3. These proofs then use neither Theorem 3.55.13 ([Kuh10b, Proposition 2.8]) nor the fact (M1) of Section 3.55, and so not [Kuh10, Theorem 1.1].

Status: a result of this project. Part 1 is Lemma 3.55.14, part 3, with a second proof, through Theorems 5.11.3 and 5.11.8, which rest on Volume 5, Theorem 4.5.24. We do not claim that the statements are new. The proof is not yet in a journal. The text had no check by a reader of the project who did not write it, and no outside expert has read it.

Lean: not in Lean (tamnd/singularity-lean#580, K1)

*Proof.* (1) In the tame case the values $\nu(x_1), \dots, \nu(x_m)$ are linearly independent over $\mathbb{Q}$, $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$, and each element of $\Gamma_F/\Gamma$ has a finite order prime to $p$ (Section 3.55, the paragraph "The tame case"). If $\nu(x_i) < 0$, we replace $x_i$ by $x_i^{-1}$. This changes neither $\Gamma$ nor the property that the classes of the values are a basis of $\Gamma_F/p\Gamma_F$. The same homomorphism $\varphi$ satisfies Lemma 3.55.11 for the new $x_i$, because $x^n$ changes as $n$ changes its signs. The fields $L_i = h(k(x^{\Gamma_i}))$ and $K_\infty = \bigcup_iL_i$ depend only on $\varphi$ and on the groups $\Gamma_i$, so they do not change. So we may assume that the values $\nu(x_i)$ are positive. In step (i) of the proof of Theorem 5.1.1 they are positive by the choice. Then the Setting of Section 5.1 holds, and $(\Gamma_F, \Gamma)$ is a union base pair (Definition 5.2.1, with $G_0 = \Gamma_F$ and $\Gamma_0 = \Gamma$). The field $F^h$ is henselian, it contains $K_{\Gamma_F} = k(x^{\Gamma_F})$, and $\varphi \colon \Gamma_F \to (F^h)^\times$ is a homomorphism with $\nu(x^\gamma) = \gamma$ (Lemma 3.55.11). So the setting of Section 5.11 holds with $G_0 = \Gamma_F$, $\Gamma_0 = \Gamma$ and $L = F^h$, and $B = h_{F^h}(K_{\Gamma_F})$. Each $k(x^{\Gamma_i})$ lies in $K_{\Gamma_F} \subseteq B$, and $B$ is henselian, so $L_i \subseteq B$ (Lemma 3.52.1, part 1). So $K_\infty \subseteq B$. The field $K_\infty$ is henselian (Lemma 3.55.14, part 1, whose proof is elementary), and it contains $\bigcup_ik(x^{\Gamma_i}) = K_{\Gamma_F}$, because $\Gamma_F = \bigcup_i\Gamma_i$. So $B \subseteq K_\infty$ (Lemma 3.52.1, part 1). So $K_\infty = B$. This is also the last claim of Lemma 5.4.1, part 3, which step (iii) of the proof of Theorem 5.1.1 uses. Theorems 5.11.3, part 1, and 5.11.8, part 2, give the two properties.

(2) The proof of Lemma 3.55.14, part 4, uses part 3 only for the algebraic maximality of $K_\infty$. The proof of Proposition 3.55.16 uses Lemma 3.55.14 only in hypothesis 3 of Lemma 3.55.2: $K_\infty$ is algebraically maximal, and $F^h | K_\infty$ is immediate. The first claim is part 1. The second claim is Lemma 3.55.14, part 1, whose proof is elementary. Lemma 3.55.18 uses Proposition 3.55.16 and Lemmas 3.55.5, 3.55.6, 3.55.15 and 3.55.17, and no other input of this kind. Proposition 3.55.19 uses Lemmas 3.55.17 and 3.55.18, Proposition 3.55.16 and Lemma 3.52.1, and Proposition 3.50.7 in its last sentence. So these proofs hold with part 1 in place of Lemma 3.55.14, part 3. In Section 3.55, Theorem 3.55.13 enters only in the proof of Lemma 3.55.14, part 3, and (M1) enters this proof only for the defectlessness of $L_0$. $\square$

The last sentence of Proposition 3.55.19 uses Proposition 3.50.7, and so Theorem 3.47.2. By the paragraph after Corollary 5.12.4, that step also holds without [Kuh10, Theorem 1.1]. It still uses [Nar21], [NN, Section 7] and [Ful93, Section 2.6].

### The trace in the proof of Theorem 5.1.1

**Remark 5.12.6 (each use of [Kuh10] in the proof of Theorem 5.1.1).** We read the proof of Theorem 5.1.1 at the end of Section 5.5, and each statement that it uses, back to the cited input. Before Sections 5.11 and 5.12, [Kuh10, Theorem 1.1] entered this proof by five routes. For each route we name the statements on the route and the statement that now replaces the use.

1. Lemma 5.2.5 and Theorem 5.2.6. Theorem 5.2.6 enters through Proposition 5.3.3, items 5 and 8, Proposition 5.3.6, item 8, and Theorems 5.3.7 and 5.3.8 (Section 5.3); Lemma 5.4.1, part 3, Lemma 5.4.2, Lemma 5.4.3, step (ii), Proposition 5.4.8 and Propositions 5.4.10 and 5.4.12 (Section 5.4); and Lemma 5.5.2, step (c), and Theorem 5.5.3 (Section 5.5). Remark 5.11.10, item 1, shows that these uses need only algebraic maximality. Theorem 5.11.3 replaces them, and Theorem 5.11.8 gives the defectlessness of Lemma 5.2.5 and of Theorem 5.2.6, part 1.
2. Theorem 4.2.5, in the lines of Sections 4.2 to 4.4 that Section 5.3 reads over a union base. Section 5.3 uses Theorem 5.2.6 in place of Theorem 4.2.5 (the list of changes before Lemma 5.3.1), so this route joins route 1. Where a line of Chapter 4 is read at a level, Lemma 5.11.1, part 3, gives Theorem 4.2.5 without [Kuh10].
3. Lemma 4.2.40, through the argument after Theorem 4.2.5. In Chapter 5 it enters only through Proposition 5.7.2, item 7, and the proof of Theorem 5.1.1 does not use Section 5.7. Theorem 5.11.8, part 2, gives its input (Remark 5.7.1).
4. Section 3.55, in step (iv) of the proof (the case $\lambda = \infty$). Proposition 3.55.19 and Lemma 3.55.18 use Proposition 3.55.16. It uses Lemma 3.55.14, part 3, which uses (M1), that is, Volume 5, Corollary 4.5.6 with Volume 5, Theorem 4.5.4, and Theorem 3.55.13. Proposition 5.12.5 replaces these uses. This route also carried [Kuh10b, Proposition 2.8], and Proposition 5.12.5 removes it too.
5. Theorem 3.47.2, case (b), at the level $0$, when $G$ is finitely generated. It enters through Proposition 3.50.7 in steps (iv) and (v) of the proof, and through the last sentence of Proposition 3.55.19. Its route is Proposition 3.46.16, Lemma 3.46.13 and Lemma 3.46.6, part 1, with Theorem 3.46.3, which is [Kuh10, Theorem 1.1]. Corollary 5.12.4, part 1, replaces Lemma 3.46.6, part 1.

When $G$ is not finitely generated, steps (iv) and (v) get M($E'$) from Proposition 5.5.8, which does not use [Kuh10] (its Status). Statements of Chapter 5 outside the proof of Theorem 5.1.1 that used [Kuh10] are: Proposition 5.9.2, step 1, through Theorem 4.2.5 at the level $0$ (Lemma 5.11.1, part 3, replaces it), Corollary 5.9.4 and Corollary 5.10.5, through routes 1, 4 and 5, and Section 5.7, through route 3. So after Sections 5.11 and 5.12 no step of the proof of Theorem 5.1.1 needs [Kuh10, Theorem 1.1] or [Kuh10b, Proposition 2.8]. The texts of Sections 3.46 to 3.55 still name these sources in their Status lines, and Section 4.2 still names [Kuh10] for Theorem 4.2.5 and Lemma 4.2.40. This section does not edit them.

Status: a reading of the proof inside the project. The reading may miss a place that cites these results without their numbers. It had no second reader.

Lean: not in Lean (tamnd/singularity-lean#580, K1)

The proof of Theorem 5.1.1 still has these outside inputs. When $G$ is not finitely generated: the toric chart of Propositions 3.47.5 and 3.47.7 for an infinite chain, through Proposition 5.5.8, with [Har, Chapter I, Theorem 1.8A]; the project knows no literature support for this chart. When $G$ is finitely generated: Theorem 3.47.2, case (b), at the level $0$, through Proposition 3.50.7, with [Nar21] and [NN, Section 7] through Proposition 3.46.16 and Theorem 3.46.5, and [Ful93, Section 2.6] through Lemma 3.47.4 or Lemma 3.50.2. In both cases: [Kap42, Theorem 3], in the form of Theorem 4.2.6, in Section 5.3, Lemma 5.4.2, part 1, Lemma 5.4.3 (through Proposition 5.4.8 and Lemma 4.5.18) and Lemma 5.5.2, step (d); [Har, Chapter II, Theorem 8.6A, and Chapter I, Theorem 4.8A] and [Mat, Section 26], through Lemma 3.55.5; the standard facts on henselizations, Hensel's lemma, Krasner's lemma, the fundamental inequality, the theorem of Ostrowski and the Hahn field, from [Kuh-book] and the textbooks; and the results of this project Volume 5, Theorem 4.5.24, and Lemma 6.23.3, through Section 5.11. Sections 5.13 and 5.14 later removed the first two inputs of this list: step (vi) of the proof in Section 5.5 now takes M($E'$) from Theorem 5.13.11 and from Corollary 5.14.6 (Remark 5.14.8).

### What this section does not prove

- It does not give a proof that an outside expert has read. Corollary 5.12.4 and Proposition 5.12.5 rest on Section 5.11, and so on Volume 5, Theorem 4.5.24, which is a second proof written in this project. No reader other than the writer has checked the text of this section.
- It does not prove the converse of Theorem 5.12.3.
- It does not edit Sections 3.46, 3.47, 3.50 and 3.55, Chapter 4 or Volume 5. Their Status lines still name [Kuh10, Theorem 1.1] or [Kuh10b, Proposition 2.8].
- It does not remove [Kap42, Theorem 3], [Nar21], [NN], [Ful93], [Har] or the toric chart of Propositions 3.47.5 and 3.47.7 from the proof of Theorem 5.1.1.
- It does not solve the problem of local uniformization in positive characteristic, and it says nothing on the wild case.

### Status

- Lemmas 5.12.1 and 5.12.2 are standard, and Theorem 5.12.3 is known (one direction of Theorem 2.3 of The defect). We give complete proofs.
- Corollary 5.12.4 and Proposition 5.12.5 are results of this project with written proofs, and their statements are known or in Section 3.55. They are second proofs that do not use [Kuh10, Theorem 1.1] or [Kuh10b, Proposition 2.8].
- Remark 5.12.6 is a reading inside the project. With it, the proof of Theorem 5.1.1 uses neither [Kuh10, Theorem 1.1] nor [Kuh10b, Proposition 2.8] on paper.
- The text of this section had no check by a reader of the project who did not write it. No outside expert has read it. It is not in a journal.
- Nothing in this section is in Lean. The map has no nodes for these statements yet.

### Notes and references

The section answers the open step that the last paragraph of Section 5.11 named: the step from $K_0^h$ to $K_0$ in Lemma 3.46.6, part 1. The research notes do not contain a proof of this step. The proof of Lemma 5.12.2 is the standard description of $L \otimes_KK^h$ as the product of the henselizations of $L$ at the extensions of $v$, written here with idempotents and fact (a) only. The observation that $K_\infty$ is a union base, so that Theorem 5.11.3 replaces Theorem 3.55.13 in Section 3.55, is also the last claim of Lemma 5.4.1, part 3.

- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Not used in the proofs of this section. Named because Sections 3.46, 4.2 and 5.2 cite Theorem 1.1, and Remark 5.12.6 traces where it entered. F.-V. Kuhlmann, The defect, in Commutative Algebra, Springer, 2011, 277-318, arXiv 1004.2135: Theorem 2.3 is named for comparison with Theorem 5.12.3 only.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), arXiv 1003.5639. Not used. Named because Section 3.55 cites Proposition 2.8 (Theorem 3.55.13), and Proposition 5.12.5 removes this use from the proof of Theorem 5.1.1.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: facts (a) and (b) of Section 3.45 on henselizations, and the fundamental inequality, through Theorems 4.2.10 and 4.2.11.
- [Lan02] S. Lang, Algebra, revised third edition, Springer, 2002. Used: the bases of a tensor product of vector spaces [Chapter XVI, Section 2], the theorem of the primitive element [Chapter V, Section 4] and the Chinese remainder theorem [Chapter II, Section 2], in Lemma 5.12.1.
