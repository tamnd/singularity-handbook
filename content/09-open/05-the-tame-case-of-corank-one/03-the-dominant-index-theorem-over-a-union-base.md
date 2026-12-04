---
title: The dominant index theorem over a union base
nodes: []
sources: [Kap42, Kuh-book, Kuh10]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The dominant index theorem over a union base

Sections 4.2 to 4.4 prove the dominant index theorem, Theorem 4.4.4, over a monomial base. This section moves that proof to the union base $K_G$. Most proofs of Sections 4.2 to 4.4 hold word for word. A proof changes only where it uses that the value group is finitely generated: a basis of the group, the uniqueness of the form $p^n\delta$, or the algebraic maximality of Theorem 4.2.5. We give the new statements that replace these uses (Lemmas 5.3.1, 5.3.2, 5.3.4 and 5.3.5), and for each ported proof we list each changed line. The main results are Theorem 5.3.7 on the ties and Theorem 5.3.8, the dominant index theorem over $K_G$. Remark 5.3.9 says where the proof uses that the distance $\lambda$ lies in $\mathbb{Q}G$, and Remark 5.3.10 treats $m = 1$.

### The setting of the section

We use the Setting and notation of Section 5.1. So $(G, \Gamma)$ is a union base pair, $\Omega_H$ is an algebraic closure of $H_G$, $t \in H_G$ has $\lambda = \operatorname{dist}(t, K_G) < \infty$, and $N = K_G(t)^h$. For a group $G_1$ with $G \subseteq G_1 \subseteq \mathbb{Q}\Gamma$ and $(G_1 : G)$ finite, the Hahn field $H_{G_1}$ lies in $\Omega_H$ (Lemma 5.2.4, part 4). The field $H_G$ is henselian (Lemma 5.2.4, part 3), so $N \subseteq H_G$, and $N$ has the value group $G$ and the residue field $k$. We fix a sequence $(a_r)_{r \ge 0}$ in $K_G$ such that $\gamma_r = \nu(t - a_r)$ increases strictly to $\lambda$, and we put $u_r = t - a_r$. Such a sequence exists by Proposition 5.3.3 below (Lemma 4.2.15, part 2): the supremum $\lambda$ is not attained.

Let $(G_0, \Gamma_0)$ be a union base pair. In this section a statement of Sections 4.2 to 4.4 is *read over the union base $K_{G_0}$* when we make these replacements in its statement and in its proof.

- The monomial base $K_0$ with its group $\Gamma_0$ becomes the union base $K_{G_0}$ with the group $G_0$, and $H_0$ becomes $H_{G_0}$. The fields $K, K', K_E$ become $K_G, K_{G_\lambda}, K_{G,E}$, the groups $\Gamma, \Gamma', \Gamma_E$ become $G, G_\lambda, p^{-E}G$, and the Hahn fields $H, H', H_E$ become $H_G, H_{G_\lambda}, H_{p^{-E}G}$. The ambient field $\Omega$ becomes $\Omega_H$.
- The word odd and the map $R$ refer to $G_0$: odd means $\operatorname{supp}(w) \cap pG_0 = \emptyset$, and $R$ is the map of Lemma 5.3.2.
- Theorem 4.2.5 becomes Theorem 5.11.3 (first written as Theorem 5.2.6, part 2; see Remark 5.11.11, item 1). Theorem 4.2.7 becomes Lemma 5.2.4, part 3. Lemma 4.2.18 becomes Lemma 5.3.1. Lemma 4.2.20 becomes Lemma 5.3.2. Lemmas 4.3.1 to 4.3.4 become Lemma 5.3.4. Lemma 4.3.5 becomes Lemma 5.3.5. Theorem 4.4.2 becomes Theorem 5.3.7.
- The field $F^h = N(\theta)$ of Definition 4.2.4 is written $N(\theta)$. The group of degrees, which Definition 4.3.6 calls $G = \Gamma_E/\Gamma$, is $D_E = p^{-E}G/G$. The polynomials that Lemma 4.3.9 calls $G_{j'}$ are written $Q_{j'}$.

By Lemma 5.2.4, part 1, a union base $K_{G_0}$ with a finitely generated $G_0$ is a monomial base, and then the replacements change nothing. Let $\gamma_1, \dots, \gamma_m$ be the basis of $\Gamma_0$ of Definition 5.2.1, and put $z_i = x^{\gamma_i}$. The values $\nu(z_i) = \gamma_i$ are positive and linearly independent over $\mathbb{Q}$, and $(G_0, \Gamma_0)$ is the pair $(G, \Gamma)$ of Section 5.1 for the elements $z_1, \dots, z_m$ in place of $x_1, \dots, x_m$, because $k((x^{G_0})) = k((z^{G_0}))$. So each result of this section that is stated for $(G, \Gamma)$ holds for each union base pair. Section 5.4 uses this for the pair $(n_0^{-1}G, n_0^{-1}\Gamma)$.

### The p-basis and the reduction

**Lemma 5.3.1 (the $p$-basis over a union base).** Let $(G_0, \Gamma_0)$ be a union base pair with the basis $\gamma_1, \dots, \gamma_m$ of $\Gamma_0$, and put $z_i = x^{\gamma_i}$. Let $L$ be a separable algebraic extension of $K_{G_0}$ with the value group $G_0$, for example $L = K_{G_0}^h$. Then $L = \bigoplus_{a \in \{0, \dots, p - 1\}^m}z^aL^p$, and $\nu(\sum_az^aw_a^p) = \min_a\nu(z^aw_a^p)$. In particular each $C \in L$ is $C = \varphi^p + C'$ with $\varphi \in L$ and $C' = \sum_{a \ne 0}z^aw_a^p$, and $\nu(\varphi^p) \ge \nu(C)$, $\nu(C') \ge \nu(C)$. If $\nu(C) \notin pG_0$, then $\nu(C') = \nu(C)$. If $L \subseteq H_{G_0}$, then $C'$ is odd for $G_0$.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* Let $g \in G_0$. By Lemma 5.2.2, part 1, $g = \gamma + ph$ with $\gamma \in \Gamma_0$ and $h \in G_0$, and we can write $\gamma = \sum_ia_i\gamma_i + p\gamma'$ with $a_i \in \{0, \dots, p - 1\}$ and $\gamma' \in \Gamma_0$. So $x^g = z^a(x^{h + \gamma'})^p$ with $h + \gamma' \in G_0$. The field $k$ is perfect, so $K_{G_0} = K_{G_0}^p[z_1, \dots, z_m] = \sum_az^aK_{G_0}^p$. The field $K_{G_0}L^p$ lies between $K_{G_0}$ and $L$. The field $L$ is purely inseparable over it, because $L^p \subseteq K_{G_0}L^p$, and separable over it, because $L | K_{G_0}$ is separable. So $L = K_{G_0}L^p = \sum_az^aL^p$. The value $\nu(z^aw^p)$ with $w \in L^\times$ lies in the class $\sum_ia_i\gamma_i + pG_0$, because $\nu(w) \in G_0$. By Lemma 5.2.2, part 2, the classes of $\gamma_1, \dots, \gamma_m$ form a basis of $G_0/pG_0$ over $\mathbb{F}_p$, so these classes are pairwise distinct for distinct $a$. So the values of the nonzero terms are pairwise distinct, the value of the sum is the minimum, and the sum is direct. The claims on $C = z^0w_0^p + C'$ follow: each term has a value at least $\nu(C)$, and if $\nu(C) \notin pG_0$, the minimum is not attained at $a = 0$. If $L \subseteq H_{G_0}$, the support of $z^aw_a^p$ lies in $\sum_ia_i\gamma_i + pG_0$, which does not meet $pG_0$ for $a \ne 0$. $\square$

**Lemma 5.3.2 (the reduction over a union base).** Let $(G_0, \Gamma_0)$ be a union base pair. For $w \in H_{G_0}$ put
$$R(w) = \sum_{\delta \in G_0,\ \delta < 0,\ \delta \notin pG_0}\Big(\sum_{n \ge 0}w_{p^n\delta}^{1/p^n}\Big)x^\delta.$$
1. $R(w) \in H_{G_0}$ is well defined, and $R$ is additive.
2. $\nu(R(w)) \ge \nu(w)$, so $R(w) = 0$ if $\nu(w) \ge 0$. The support of $R(w)$ lies in $(-\infty, 0) \setminus pG_0$.
3. If $w$ is odd for $G_0$, then $R(w) = w_{<0}$.
4. If $\operatorname{supp}(w) \cap (-\infty, 0)$ is finite, then $R(w)$ has a finite support.
5. For $a \in K_{G_0}^h \cap H_{G_0}$, $R(a)$ has a finite support, and $a - R(a) \in \wp(K_{G_0}^h)$.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* Parts 1 to 4 are the proof of Lemma 4.2.20, parts 1 to 4, with $\Gamma_0$ replaced by $G_0$. That proof uses only that $\operatorname{supp}(w)$ is a well ordered subset of the group, that $p^n\delta \in G_0$ for $\delta \in G_0$, and that $u \mapsto u^{1/p^n}$ is additive on $k$.

(5) By Theorem 4.2.11, part 3, take $a' \in K_{G_0}$ with $\nu(a - a') > 0$. Then $R(a) = R(a') + R(a - a') = R(a')$ by parts 1 and 2. By Lemma 5.2.4, part 1, $a'$ lies in $K_{G_i}$ for a level $G_i$, and $K_{G_i}$ is a monomial base with $H_{G_i} \subseteq H_{G_0}$. Lemma 4.2.14 for $K_{G_i}$ gives that $\operatorname{supp}(a') \cap (-\infty, 0)$ is finite, and part 4 gives that $R(a')$ has a finite support. Write $a'_{<0} = \sum_{\epsilon \in S}c_\epsilon x^\epsilon$ with $S$ finite. It lies in $K_{G_0}$. By Lemma 5.2.2, part 5, each $\epsilon \in S$ is $\epsilon = p^n\delta$ with a unique $n \ge 0$ and a unique $\delta \in G_0 \setminus pG_0$, and $\delta < 0$. So the coefficient of $R(a')$ at $\delta$ is the sum of the $c_\epsilon^{1/p^n}$ over the $\epsilon = p^n\delta \in S$, and $R(a') = \sum_{\epsilon \in S}c_\epsilon^{1/p^n}x^\delta$ with $n$ and $\delta$ given by $\epsilon$. A telescoping sum gives
$$c_\epsilon x^\epsilon - c_\epsilon^{1/p^n}x^\delta = \sum_{i = 1}^n\wp\big(c_\epsilon^{1/p^i}x^{\epsilon/p^i}\big),$$
and $x^{\epsilon/p^i} = x^{p^{n - i}\delta} \in K_{G_0}$, because $p^{n - i}\delta \in G_0$. We add these equations over $\epsilon \in S$ and get $a'_{<0} - R(a') \in \wp(K_{G_0})$. The element $a - a'_{<0} = (a - a') + (a' - a'_{<0})$ lies in $K_{G_0}^h$, and its value is at least $0$. The field $K_{G_0}^h$ is henselian with the residue field $k$, so Lemma 4.2.19 gives $a - a'_{<0} \in \wp(K_{G_0}^h)$. So $a - R(a) = (a - a'_{<0}) + (a'_{<0} - R(a')) \in \wp(K_{G_0}^h)$. $\square$

Example 5.2.7 shows that the hypothesis on the orders in $G_0/\Gamma_0$ is needed here too: for $G_0 = \mathbb{Z}[1/p]$ each $\delta \in G_0$ lies in $pG_0$, so the formula gives $R = 0$.

### The lemmas of Section 4.2

**Proposition 5.3.3 (Section 4.2 over a union base).** Let $(G_0, \Gamma_0)$ be a union base pair, and let $\Omega_0$ be an algebraic closure of $H_{G_0}$, with the unique extension of $\nu$. Definitions 4.2.2 to 4.2.4 and Lemmas 4.2.12 to 4.2.32 hold when they are read over the union base $K_{G_0}$, inside $\Omega_0$. In Lemma 4.2.28, $L_1 \subseteq \Omega_0$ can be each henselian field that contains $K_{G_0}^h$, with the value group $G_0$ and the residue field $k$. For $G \subseteq G_0$ with $(G_0 : G)$ finite we can take $\Omega_0 = \Omega_H$.

Status: the proofs are those of Section 4.2, with the changed lines below. A reader of the project who did not write them compared each ported lemma line by line with Lemmas 4.2.12 to 4.2.32, and no false step was found.

This statement is not in Lean.

*Proof.* The field $H_{G_0}$ is henselian (Lemma 5.2.4, part 3), so $\nu$ has exactly one extension to $\Omega_0$ (Theorem 4.2.11, part 4). For $G \subseteq G_0$ with a finite index, $H_{G_0}$ is a finite extension of $H_G$ inside $\Omega_H$ (Lemma 5.2.4, part 4), so $\Omega_H$ is an algebraic closure of $H_{G_0}$. We go through the lemmas.

1. Lemmas 4.2.12, 4.2.13, 4.2.19, 4.2.21 and 4.2.22 do not use the base. Their proofs hold as they are. The proof of Lemma 4.2.17 uses only that the supports are well ordered, and it holds in $H_{G_0}$.
2. Lemma 4.2.14. Let $b \in K_{G_0}$. By Lemma 5.2.4, part 1, $b$ lies in $K_{G_i}$ for a level $G_i$, which is a monomial base, and Lemma 4.2.14 for $K_{G_i}$ gives the claim, because the support of $b$ in $H_{G_i}$ is its support in $H_{G_0}$.
3. Lemma 4.2.15. Part 1 is about well ordered sets. In part 2, $w_{<c}$ is a finite sum of monomials $x^g$ with $g \in G_0$, so it lies in $K_{G_0}$, and the contradiction comes from Lemma 4.2.14 as in item 2. Part 3 holds for $\gamma \in G_0$. Part 4 is general. Part 5 uses Theorem 4.2.11, part 3, which holds because $\nu$ has rank one. Lemma 4.2.16 follows from part 1 as before.
4. Lemma 4.2.18 is Lemma 5.3.1, and Lemma 4.2.20 is Lemma 5.3.2.
5. Lemma 4.2.23. The proof uses the density (item 3) and the algebraic maximality of $K_{G_0}^h$. Theorem 5.11.3, part 1, with $L = \Omega_0$ gives this maximality in place of Theorem 4.2.5. Corollary 4.2.24 and Lemmas 4.2.25, 4.2.26 and 4.2.27 use only Lemmas 4.2.13, 4.2.15, 4.2.22 and 4.2.23, and their proofs hold as they are.
6. Lemma 4.2.28. The proof uses that $L_1 | K_{G_0}^h$ is immediate, Lemma 4.2.21, part 3, the density, Lemma 4.2.17 in $H_{G_0}$, Lemmas 4.2.22 and 4.2.23, and Theorem 4.2.11, part 1. It uses no other property of $L_1$. A henselian field $L_1 \supseteq K_{G_0}^h$ with the value group $G_0$ and the residue field $k$ is immediate over $K_{G_0}^h$, because $K_{G_0}^h$ has the value group $G_0$ and the residue field $k$ (Lemma 5.2.4, part 2, and Theorem 4.2.11, part 2).
7. Lemma 4.2.29 uses Theorem 4.2.11, part 3, and Lemmas 4.2.25 and 4.2.26. Its proof holds as it is.
8. Lemma 4.2.30. The proof uses $N_0 \subseteq H_{G_0}$, which holds because $H_{G_0}$ is henselian, Lemmas 4.2.19 and 4.2.21, and Theorem 5.11.3 in place of Theorem 4.2.5.
9. Lemma 4.2.31. The proof uses Lemma 5.3.2, parts 2 and 5, in place of Lemma 4.2.20, and Lemma 4.2.21, part 2. It gives $\nu(\vartheta - e) = \delta/p$ with $\delta \in G_0 \setminus pG_0$, so $\delta/p \notin G_0$.
10. Lemma 4.2.32 uses Lemmas 4.2.26 and 4.2.29, Krasner's lemma (Theorem 4.2.9) and Theorem 4.2.11. Its proof holds as it is. $\square$

### The base changes and the grading

**Lemma 5.3.4 (the base changes over a union base).** Let $u \in H_G$.

1. Let $\lambda \in \mathbb{Q}\Gamma$, and let $d \ge 1$ be the order of $\lambda$ modulo $G$. Then $K_{G_\lambda} = K_G(x^\lambda) = \bigoplus_{0 \le i < d}x^{i\lambda}K_G$. Also $\operatorname{dist}(u, K_{G_\lambda}) = \operatorname{dist}(u, K_G)$, and one supremum is attained exactly when the other supremum is attained.
2. Let $E \ge 1$. Then $K_{G,E} = K_G(y) = \bigoplus_{a \in \{0, \dots, p^E - 1\}^m}y^aK_G$, and the same holds for $K_{G,E}$ in place of $K_{G_\lambda}$.
3. If $d$ is prime to $p$, then $(G_\lambda, \Gamma)$ is a union base pair, and $G \cap pG_\lambda = pG$.
4. The pairs $(K_G, t)$ and $(K_{G,E}, t)$ are admissible, and so is $(K_{G_\lambda}, t)$ if $d$ is prime to $p$. They have the same distance $\lambda$ and the same sequence $(a_r)$. For $h \in K_G^h[T]$, the numbers $\beta_j(h)$ and $\lambda_{h(t)}$ and the set $M(h)$ are the same over these bases.
5. Let $\wp(\theta) = g$ be a defect step over $N$, and let $d$ be prime to $p$. Put $N_\lambda = N(x^\lambda)$. Then $N_\lambda = K_{G_\lambda}(t)^h$, and $N_\lambda(\theta) = N(\theta)(x^\lambda)$ is a defect step over $N_\lambda$ with the value group $G_\lambda$.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* (1) Each element of $G_\lambda$ is $g + j\lambda$ with $g \in G$ and $j \in \mathbb{Z}$, and $x^{g + j\lambda} = x^g(x^\lambda)^j$. So $K_{G_\lambda} = K_G(x^\lambda)$. We have $x^{d\lambda} \in K_G$, because $d\lambda \in G$, and the monomials $x^{i\lambda}$ with $0 \le i < d$ have values in distinct classes modulo $G$. From here the proof is the proof of Lemma 4.3.1, part 1, with $\Gamma$ replaced by $G$: the support of $x^{i\lambda}b_i$ with $b_i \in K_G$ lies in $i\lambda + G$, and $\operatorname{supp}(u) \subseteq G$.

(2) By Lemma 5.2.2, part 3, $p^{-E}G = p^{-E}\Gamma + G$, and the elements $\sum_ia_i\nu(x_i)/p^E$ with $a \in \{0, \dots, p^E - 1\}^m$ form a system of representatives of $p^{-E}G/G$. So $K_{G,E} = K_G(y)$, $y_i^{p^E} = x_i \in K_G$, and the monomials $y^a$ have values in distinct classes modulo $G$. The rest is the proof of Lemma 4.3.1, part 2, with $\Gamma$ replaced by $G$.

(3) Lemma 5.2.3, part 2, gives the pair. The index $(G_\lambda : G)$ is $d$. Let $h \in G_\lambda$ with $ph \in G$. Also $dh \in G$, and $d$ is prime to $p$, so $h \in G$. This is the proof of Lemma 4.3.3.

(4) This is the proof of Corollary 4.3.2 with these changed lines. The fields $K_{G_\lambda}$ and $K_{G,E}$ are the union bases of the pairs $(G_\lambda, \Gamma)$ (part 3) and $(p^{-E}G, p^{-E}\Gamma)$ (Lemma 5.2.3, part 3). Lemma 4.2.15, part 2, read over $K_G$ (Proposition 5.3.3), shows that the supremum $\lambda$ is not attained. Parts 1 and 2 with $u = t$ give the same distance, not attained, over the three bases. The field $K_G^h$ lies in $K_{G_\lambda}^h$ and in $K_{G,E}^h$ by Theorem 4.2.11, part 1. The number $\beta_j(h) = \nu(h^{[j]}(t))$ does not depend on the base. Parts 1 and 2 with $u = h(t) \in N \subseteq H_G$ show that $\lambda_{h(t)}$ does not depend on the base. The set $M(h)$ depends only on the numbers $\beta_j(h)$ and $\lambda$.

(5) This is the proof of Lemma 4.3.4 with $\Gamma$, $\Gamma'$, $K'$, $N'$ and $F'^h$ replaced by $G$, $G_\lambda$, $K_{G_\lambda}$, $N_\lambda$ and $N(\theta)(x^\lambda)$. It uses Lemma 4.2.12, the fundamental inequality (Theorem 4.2.10) and Theorem 4.2.11, part 4, and that $N(\theta)$ has the value group $G$ and the residue field $k$. $\square$

**Lemma 5.3.5 (the grading over a union base).** Let $E \ge 1$, and let $F_0 \subseteq \Omega_H$ be a field that contains $x_1, \dots, x_m$, with the value group $G$ and the residue field $k$.

1. $F_0(y) = \bigoplus_{a \in \{0, \dots, p^E - 1\}^m}y^aF_0$, and $\nu(\sum_ay^aw_a) = \min_a\nu(y^aw_a)$. So $[F_0(y) : F_0] = p^{Em}$. The value group of $F_0(y)$ is $p^{-E}G$, and its residue field is $k$.
2. $K_{G,E}^h = K_G^h(y) = (K_G^h)^{1/p^E}$.
3. Lemma 4.3.5, part 3, holds: the Hasse derivatives keep the grading, and $(P^p)^{[j]}$ is $0$ for $p \nmid j$ and $(P^{[j/p]})^p$ for $p \mid j$.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

*Proof.* (1) The value $\nu(y^aw_a)$ with $w_a \ne 0$ lies in the class $\sum_ia_i\nu(x_i)/p^E + G$. By Lemma 5.2.2, part 3, these classes are pairwise distinct for distinct $a \in \{0, \dots, p^E - 1\}^m$. So the values of the nonzero terms are pairwise distinct. This gives the formula for $\nu$ and the linear independence of the $y^a$ over $F_0$. The field $F_0(y) = F_0[y]$ is spanned by the monomials $y^b$, and $y_i^{p^E} = x_i \in F_0$ reduces $b$ to $\{0, \dots, p^E - 1\}^m$. The formula for $\nu$ gives the value group $p^{-E}\Gamma + G$, which is $p^{-E}G$ by Lemma 5.2.2, part 3. If $\nu(w) = 0$, the minimum is attained only at $a = 0$, because $\sum_ia_i\nu(x_i)/p^E \notin G$ for $a \ne 0$. So $w - w_0$ has a positive value, and the residue of $w$ is the residue of $w_0$, which is in $k$.

(2) This is the proof of Lemma 4.3.5, part 2, with these changed lines. The field $K_{G,E}$ is $K_G(y)$ by Lemma 5.3.4, part 2. Part 1 with $F_0 = K_G^h$ gives $[K_G^h(y) : K_G^h] = p^{Em}$. Lemma 5.3.1 with $L = K_G^h$ and $(G_0, \Gamma_0) = (G, \Gamma)$ gives $[K_G^h : (K_G^h)^p] = p^m$. The rest is unchanged.

(3) The proof of Lemma 4.3.5, part 3, does not use the base. $\square$

In Chapter 4, Lemma 4.3.5, part 1, is stated for $F_0 \supseteq K^h$, but its proof uses only that $F_0$ contains the $x_i$ and has the value group $\Gamma$ and the residue field $k$. The proof of Lemma 4.3.7 uses it with $F_0 = K$. Lemma 5.3.5, part 1, is stated in this form.

**Proposition 5.3.6 (Section 4.3 over a union base).** Let $\wp(\theta) = g = f(t)$ be a defect step over $N$ with $f \in K_G^h[S]$. Definition 4.3.6, Lemma 4.3.7, Definitions 4.3.8 and 4.3.10, Lemma 4.3.9 and Corollary 4.3.11 hold when they are read over the union base $K_G$. In particular, for a good index $r$, the field $N_E(\theta)$ with $N_E = N(y) = K_{G,E}(t)^h$ is immediate of degree $p$ over $N_E$ with the value group $p^{-E}G$, the polynomial $h = f^{(r)} - d_0$ has $M(h) = \{1\}$ over $(K_{G,E}, t)$, $\mu' \le 0$, and $\operatorname{dist}(T, K_{G,E}) \ge \mu'/p$.

Status: the proofs are those of Section 4.3, with the changed lines below.

This statement is not in Lean.

*Proof.* We list the changed lines.

1. Definition 4.3.6. The degrees form the group $D_E = p^{-E}G/G$, which is isomorphic to $p^{-E}\Gamma/\Gamma \cong (\mathbb{Z}/p^E)^m$ by Lemma 5.2.2, part 3. The degree of $y^a$ is the class of $\sum_ia_i\nu(x_i)/p^E$, and $F_0$ is as in Lemma 5.3.5.
2. Lemma 4.3.7. The proof uses Lemma 5.3.5, part 1, with $F_0 = K_G$ and with the given $F_0$.
3. The paragraph before Definition 4.3.8. By Lemma 5.3.5, $N_E = \bigoplus_ay^aN$ and $K_{G,E}^h = \bigoplus_ay^aK_G^h$. The field $N_E$ is henselian and contains $K_{G,E}(t)$, and $K_{G,E}(t)^h$ contains $N$ and $y$. So $N_E = K_{G,E}(t)^h$.
4. Definition 4.3.8. The roots $d_j^{1/p^i}$ lie in $K_{G,E}^h$ by Lemma 5.3.5, part 2.
5. Lemma 4.3.9. The proof does not use the base. The polynomials $Q_{j'} = \sum_e(f^{[j'p^e]})^{p^{E - e}}$ lie in $K_G^h[S]$.
6. Definition 4.3.10 and the paragraph after it. Corollary 4.2.24, read over $K_G$ (Proposition 5.3.3), gives that $t$ is transcendental over $K_G^h$ and that $\nu(Q_{j'}(a_r)) = \nu(Q_{j'}(t))$ for large $r$. So each large $r$ is good.
7. Corollary 4.3.11, part 1. The fields $N(\theta)$ and $N$ contain the $x_i$, and they have the value group $G$ and the residue field $k$, because $N(\theta) | N$ is immediate and $N \subseteq H_G$. Lemma 5.3.5, part 1, for these two fields gives the degrees $p^{Em}$ and the value group $p^{-E}G$.
8. Corollary 4.3.11, part 2. Theorem 5.11.3 for the pair $(p^{-E}G, p^{-E}\Gamma)$ (Lemma 5.2.3, part 3) is used in place of Theorem 4.2.5 for $K_E$.
9. Corollary 4.3.11, parts 3 and 4. Lemmas 4.2.26 and 4.2.30, part 2, are read over the union base $K_{G,E}$ (Proposition 5.3.3), with $t \in H_G \subseteq H_{p^{-E}G}$.
10. Corollary 4.3.11, part 5. The map $R$ is the map of Lemma 5.3.2 for the pair $(p^{-E}G, p^{-E}\Gamma)$. Lemma 5.3.2, part 2, gives $\nu(R(D_s)) \notin p(p^{-E}G)$, so Lemma 4.2.21, part 2, gives $\nu(T - e_s) \notin p^{-E}G$, which contradicts item 7. The density of $K_{G,E}$ in $K_{G,E}^h$ is Lemma 4.2.15, part 5, read over $K_{G,E}$. $\square$

### Ties and the dominant index theorem

**Theorem 5.3.7 (ties over a union base).** Let $f \in K_G^h[T]$ and $g = f(t)$, and assume that $1 \in M(f)$ and $J = J(f) > 1$. If $\wp(\theta) = g$ is a defect step over $N$, then $\beta_J \in pG$.

Status: a result of this project, with cited input [Kap42, Theorem 3] (through Proposition 5.3.3). The algebraic maximality of the union base comes from Theorem 5.11.3, so the proof does not use [Kuh10, Theorem 1.1] (Remark 5.12.6, route 1). The proof is the proof of Theorem 4.4.2 with the changed lines below. It is new, and it is not yet in a journal. The changed lines had one line by line check by a reader of the project who did not write them, and no false step was found.

This statement is not in Lean.

*Proof.* Assume that $\wp(\theta) = g$ is a defect step and that $\beta_J \notin pG$. The number $\beta_J$ lies in $G$, because it is the value of an element of $N \subseteq H_G$. By Lemma 4.2.27, read over $K_G$, $J = p^\ell$ with $\ell \ge 1$.

Step 0 (the base change). We have $\beta_1 + \lambda = \beta_J + J\lambda$, so $(J - 1)\lambda = \beta_1 - \beta_J \in G$. So $\lambda \in \mathbb{Q}G = \mathbb{Q}\Gamma$, and the order $d$ of $\lambda$ modulo $G$ divides $J - 1 = p^\ell - 1$. So $d$ is prime to $p$. By Lemma 5.3.4, part 3, $(G_\lambda, \Gamma)$ is a union base pair. By Lemma 5.3.4, part 5, $N_\lambda(\theta)$ is a defect step over $N_\lambda = K_{G_\lambda}(t)^h$ with the value group $G_\lambda$. By Lemma 5.3.4, part 4, $(K_{G_\lambda}, t)$ is admissible with $\operatorname{dist}(t, K_{G_\lambda}) = \lambda \in G_\lambda$ and the same sequence $(a_r)$, the numbers $\beta_j$ and the set $M(f)$ do not change, and $\lambda_g = \operatorname{dist}(g, K_{G_\lambda}) = \operatorname{dist}(g, K_G)$. By Lemma 5.3.4, part 3, $G \cap pG_\lambda = pG$, so $\beta_J \notin pG_\lambda$. Since $\lambda \in G_\lambda$ and $p \mid J$, we have $J\lambda \in pG_\lambda$. Lemma 4.2.26 gives $\lambda_g = \beta_J + J\lambda$, so $\lambda_g \notin pG_\lambda$. In particular $\lambda_g \ne 0$. By Lemma 4.2.30, part 2, read over $K_{G_\lambda}$, $\lambda_g \le 0$. So $\lambda_g < 0$. From now on the base is $K_{G_\lambda}$, the Hahn field is $H_{G_\lambda} \subseteq \Omega_H$, and the word odd and the map $R$ refer to $G_\lambda$.

Steps 1 to 4 are the Steps 1 to 4 of the proof of Theorem 4.4.2, read over the union base $K_{G_\lambda}$, with these changed lines.

1. Step 1. Lemma 4.2.28 is read over $K_{G_\lambda}$ (Proposition 5.3.3), with $L_1 = N_\lambda(\theta)$. This field is henselian (Theorem 4.2.11, part 4), it contains $K_{G_\lambda}^h$, and it has the value group $G_\lambda$ and the residue field $k$ by Step 0. We get $\xi \in H_{G_\lambda}$ and the valued isomorphism $\iota : N_1 = K_{G_\lambda}(\theta)^h \to K_{G_\lambda}(\xi)^h$ over $K_{G_\lambda}^h$.
2. Step 2. Lemma 4.4.1 is used with $K_0 = K_{G_\lambda}$. Its proof holds over a union base $K_0 \in \{K_G, K_{G_\lambda}\}$ with the group $G_0 \in \{G, G_\lambda\}$, under its hypothesis $\lambda \in G_0$: the number $\lambda_g = \beta_1 + \lambda$ lies in $G_0$, so $\pi = x^{\lambda_g} \in K_0$ and $x^{j\lambda} \in K_0$; Lemmas 4.2.19 and 4.2.25 to 4.2.27 are read over $K_0$ (Proposition 5.3.3); and $K_0(t)^h \subseteq H_{G_0}$ has the residue field $k$. The element $X$ lies in $N_\lambda \subseteq N_\lambda(\theta)$, and $A = f(a_r) \in K_G^h$.
3. Step 3. The exponent $-\lambda_g$ of $\kappa$ is not in $pG_\lambda$ by Step 0, and $\operatorname{supp}(\xi^p) \subseteq pG_\lambda$, so $\kappa\xi^p$ is odd for $G_\lambda$. Lemma 5.3.2, parts 3, 4 and 5, for the pair $(G_\lambda, \Gamma)$, is used in place of Lemma 4.2.20. Lemmas 4.2.15 and 4.2.16 are read over $K_{G_\lambda}$.
4. Step 4. Lemma 4.2.31, read over $K_{G_\lambda}$, gives $e' \in K_{G_\lambda}^h$ with $\nu(\vartheta - e') \notin G_\lambda$. So $\nu(X - e') \notin G_\lambda$. But $X - e' \in N_\lambda(\theta)$, whose value group is $G_\lambda$. This is a contradiction.

So $\beta_J \in pG$. $\square$

The conclusion is $\beta_J \in pG$, and not $\beta_J \in p\Gamma$. Example 5.6.1 has a tie with $\beta_J \in pG \setminus p\Gamma$. Theorem 5.3.8 uses only $\beta_J \in pG$.

**Theorem 5.3.8 (the dominant index theorem over a union base).** Let $\wp(\theta) = g$, with $g \in N$, be a defect step over $N = K_G(t)^h$. Then there are $c \in N$ and $f_1 \in K_G^h[T]$ with $g - \wp(c) = f_1(t)$ and $J(f_1) = 1$, that is $M(f_1) = \{1\}$. So $N(\theta) = K_G(\theta - c)^h$, and $\theta - c$ is transcendental and immediate over $K_G$, with a finite distance $\operatorname{dist}(\theta - c, K_G)$.

Status: a result of this project, with cited input [Kap42, Theorem 3], Krasner's lemma and the other quoted results of Section 4.2. Theorem 5.11.3 replaces Theorem 4.2.5 here, so the proof does not use [Kuh10, Theorem 1.1] (Remark 5.12.6, route 1). The proof is the proof of Theorem 4.4.4 with the changed lines below. It is new, and it is not yet in a journal. The changed lines had one line by line check by a reader of the project who did not write them, and no false step was found.

This statement is not in Lean.

*Proof.* We follow the proof of Theorem 4.4.4, read over the union base $K_G$. These are the changed lines.

1. The reduction. Lemmas 4.2.29, 4.2.19 and 4.2.30 are read over $K_G$ (Proposition 5.3.3). The Frobenius data are those of Proposition 5.3.6.
2. The components. By Lemma 5.3.5, parts 1 and 2, $K_{G,E}^h = K_G^h(y) = \bigoplus_ay^aK_G^h$, so $c_r = \sum_{a \in D_E}c^a$ with $c^a \in y^aK_G^h[S]$. By Lemma 5.3.5, part 1, with $F_0 = N(\theta)$, $N_E(\theta) = \bigoplus_ay^aN(\theta)$. Lemma 4.3.7 and Corollary 4.3.11, part 5, are those of Proposition 5.3.6.
3. Items (a) and (b). They hold as they are, with Lemma 5.3.5, part 3, in place of Lemma 4.3.5, part 3, and with Lemma 4.2.15, part 4, and Lemma 5.3.4, part 4, in place of Corollary 4.3.2.
4. The classes. Let $a \in D_E$ with $a \ne 0$ and $pa = 0$. Then $a = p^{E - 1}a'$ with $a' \in \{0, \dots, p - 1\}^m \setminus \{0\}$, and $y^{pa} = x^{a'}$. Put $e_a = \sum_ia'_i\nu(x_i) \in \Gamma$. These numbers are not in $pG$, and they are pairwise distinct modulo $pG$. Indeed, a difference $\sum_i(a'_i - a''_i)\nu(x_i)$ of two of them, or one of them, has integer coefficients in $(-p, p)$, not all $0$. So it is not in $p\Gamma$, and $\Gamma \cap pG = p\Gamma$ by Lemma 5.2.2, part 1. For $l \ge 0$, $((c^a)^{[l]}(t))^p = x^{a'}w_a^p$ with $w_a \in N$. The value of $w_a^p$ lies in $pG$, so the value of this element, if it is not $0$, lies in $e_a + pG$.
5. Case 1: $\mu' < 0$. The proof holds as it is, with Lemma 5.3.5, part 1, for $F_0 = N$ in place of Lemma 4.3.5, part 1. The value of $\Sigma$ lies in some class $e_a + pG$, so $\beta_J(f^0) \notin pG$. Theorem 5.3.7, in place of Theorem 4.4.2, gives $\beta_J(f^0) \in pG$. This is the contradiction.
6. Sub-case 2a: $\beta_J \in pG$. Then $\beta_J/p \in G$, and $b = \alpha^{1/p}x^{\beta_J/p} \in K_G$. The rest holds as it is.
7. Sub-case 2b: $\beta_J \notin pG$. If $\lambda \in G$, then $J\lambda \in pG$ and $\beta_J = -J\lambda \in pG$, which is false. So $\lambda \notin G$. Then $1 \notin M(f_1)$, because $\beta_1 \in G$ and $\beta_1 + \lambda = 0$ would give $\lambda \in G$. Lemma 4.4.3 is used over $K_G^h$. Its proof holds with $K^h$ replaced by $K_G^h$, $p\Gamma$ replaced by $pG$, and Lemma 4.2.18 replaced by Lemma 5.3.1 for $L = K_G^h \subseteq H_G$. It gives $\nu(C'_\ell) = \nu(C_\ell) \notin pG$, and each $C'_i$ with $i \ge 1$ is odd for $G$. Next, $\mu'_0 \ne 0$, because $\nu(C'_0) \in G$ and $\lambda \notin G$. The element $O_r$ is odd for $G$: the support of $C'_iu_r^{p^i}$ lies in $\operatorname{supp}(C'_i) + pG$, which does not meet $pG$. Lemma 5.3.2, parts 3, 4 and 5, for the pair $(G, \Gamma)$ replaces Lemma 4.2.20. Lemma 4.2.31, read over $K_G$, gives $e \in K_G^h$ with $\nu(\vartheta - e) \notin G$. But $\vartheta \in N(\theta)$, whose value group is $G$. This is the contradiction.
8. The last sentence. Lemma 4.2.32, read over $K_G$, with $T = t$ and $q = f_1$, gives $N = K_G(f_1(t))^h$. Theorem 4.2.11, part 4, and Lemma 4.2.30, part 3, read over $K_G$, give the rest, and $N(\theta)$ has the value group $G$ and the residue field $k$. $\square$

### Remarks

**Remark 5.3.9 (where the proof uses $\lambda \in \mathbb{Q}G$).** Over a monomial base, Chapter 4 uses $\lambda \in \mathbb{Q}\Gamma$ to form the tame base $K'$ of Corollary 4.3.2. The radical base $K_E$ needs no hypothesis on $\lambda$. Over the union base $K_G$ the proof uses $\lambda \in \mathbb{Q}G$ in two places only.

1. Theorem 5.3.7, Step 0. There $(J - 1)\lambda \in G$ gives $\lambda \in \mathbb{Q}G$ and the order $d \mid J - 1$, which is prime to $p$. So $(G_\lambda, \Gamma)$ is a union base pair. If the order of $\lambda$ modulo $G$ were divisible by $p$, the group $G_\lambda$ would not give a union base pair, and Theorem 5.11.3 would not apply to $K_{G_\lambda}$. In Step 0 this does not occur.
2. Lemma 4.4.1, in Step 2 of Theorem 5.3.7. It needs $\lambda \in G_0$ for its base $K_0$, so that $x^{j\lambda} \in K_0$. Step 0 gives $\lambda \in G_\lambda$.

The radical change (Lemma 5.3.5 and Proposition 5.3.6) and the rest of the proof of Theorem 5.3.8 do not use $\lambda \in \mathbb{Q}G$. Sub-case 2b of Theorem 5.3.8 uses $\lambda \notin G$, and it shows this from $\beta_J \notin pG$.

**Remark 5.3.10 (the case $m = 1$).** Over the monomial base $k(x_1)$, Theorem 4.4.4 has no instance with $m = 1$ (Remark 4.6.7), because the value group $\mathbb{Z}\nu(x_1)$ is discrete. Over a union base the value group can be dense for $m = 1$, and Theorem 5.3.8 has instances. Let $m = 1$, $\nu(x_1) = 1$, $\Gamma = \mathbb{Z}$, and let $\ell \ne p$ be a prime. Then $(\mathbb{Z}[1/\ell], \mathbb{Z})$ is a union base pair, because each element of $\mathbb{Z}[1/\ell]/\mathbb{Z}$ has an order that is a power of $\ell$. The element $s = \sum_{n \ge 1}x_1^{1 - \ell^{-n}}$ of $H_{\mathbb{Z}[1/\ell]}$ has $\operatorname{acc}(s) = 1$, so $\operatorname{dist}(s, K_{\mathbb{Z}[1/\ell]}) = 1$ by Lemma 4.2.15, part 2, read over this union base. Section 5.6 gives fields with such elements $s$ (Examples 5.6.2 and 5.6.3). The proofs of this section use $m \ge 1$ only. They do not use $m \ge 2$.

### What this section does not prove

- The section does not give new proofs of the lemmas of Sections 4.2 to 4.4. It gives the changed lines, and the other lines are those of Chapter 4.
- It does not treat a defect step over a base whose value group pair is not a union base pair. Example 5.2.7 shows that the map $R$ and the algebraic maximality can fail then.
- It does not treat defect steps that are not of Artin-Schreier form, and it does not go back from $N(\theta)$ to a function field. Section 5.4 does this.

### Status

- Lemmas 5.3.1, 5.3.2, 5.3.4 and 5.3.5 are elementary.
- Propositions 5.3.3 and 5.3.6 and Theorems 5.3.7 and 5.3.8 are results of this project. Their proofs are the proofs of Chapter 4 with the listed changed lines. They are new, and they are not yet in a journal.
- The changed lines of this section had one line by line check by a reader of the project who did not write them, against Sections 4.2 to 4.4, and no false step was found. No outside expert has read them.
- The section depends on Theorem 5.11.3, which does not use [Kuh10, Theorem 1.1], and on [Kap42, Theorem 3] through Lemma 4.2.23. An earlier text used Theorem 5.2.6 and, through it, [Kuh10, Theorem 1.1].
- Nothing in this section is in Lean. The map has no nodes for these statements yet.

### Notes and references

The proof of Chapter 4 uses a basis of the value group in three ways: in the $p$-basis (Lemma 4.2.18), in the uniqueness of the form $p^n\delta$ in the reduction (Lemma 4.2.20, part 5), and in the classes of the grading (Lemma 4.3.5 and the proof of Theorem 4.4.4). Over a union base, Lemma 5.2.2 replaces each of these uses. The algebraic maximality of Theorem 4.2.5 is replaced by Theorem 5.11.3, which Section 5.11 proves without [Kuh10, Theorem 1.1]. The conclusion of the ties changes from $p\Gamma$ to $pG$.

- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Not used in the proofs of this section since Section 5.11. Named because the earlier text used Theorem 1.1 through Theorem 5.2.6 and Lemma 5.2.5, and because Chapter 4 uses it for Theorem 4.2.5.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, in the form of Theorem 4.2.6, through Lemma 4.2.23 read over a union base. Not compared with the source.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations (Theorem 4.2.11), Hensel's lemma, Krasner's lemma and the fundamental inequality, in the form of Section 4.2. The section numbers were not compared.
