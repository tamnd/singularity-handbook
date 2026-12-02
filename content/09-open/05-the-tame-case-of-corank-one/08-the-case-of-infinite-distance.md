---
title: The case of infinite distance
nodes: []
sources: [Kap42, Kuh10, Kuh10b, Kuh-book, Mat]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The case of infinite distance

The proof of Theorem 5.1.1 splits into two cases by the distance $\lambda = \operatorname{dist}(t, B)$ of the element $t$ of a $p$-basis $(x, t)$ of $F$ to the union base $B$. Step (iv) of the proof treats the case $\lambda = \infty$ through Proposition 3.55.19. This section studies that case again. It fills no gap in the proof of Theorem 5.1.1: it gives a second and more explicit account of a case that the proof already covers, and it adds facts on the completion $\hat F$ that the proof does not use.

The main results are these. When $\lambda = \infty$, the completion $\hat F$ is the closure $C$ of $B$, it is isomorphic to the field of the series in $H_G$ with a finite support below each bound, and $x$ is a $p$-basis of $\hat F$ (Theorem 5.8.3). When $\lambda < \infty$, no element algebraic over $B$ is as close to $t$ as $\lambda$ (Lemma 5.8.4), and $(x, t)$ is a $p$-basis of $\hat F$ (Theorem 5.8.5). So $\lambda = \infty$ holds exactly when $[\hat F : \hat F^p] = p^m$, and otherwise $[\hat F : \hat F^p] = p^{m+1}$ (Theorem 5.8.6). This is the main point of the section. The case split in the proof of Theorem 5.1.1 depends only on the valued field $(F, \nu)$. It does not depend on the choice of $x$, of the homomorphism $\varphi$, or of $t$. The criterion also matches the two cases of Section 6.8: the case $\lambda = \infty$ is the case $d \le m$ of Theorem 6.8.3, and the case $\lambda < \infty$ is the analytic regime $d = m + 1$ of Section 6.11. The section ends with the degree of $F^h$ over $h(k(x, w))$ in both cases (Proposition 5.8.7), which explains Remark 5.5.4, the $p$-basis $(x, V'')$ in the finite case (Corollary 5.8.8), a remark on small changes of $t$ (Remark 5.8.9), and checks on the examples of the handbook (Example 5.8.10).

### The setting of the section

We use the setting of Sections 5.4 and 5.5. So $(F, \nu)$ is as in Theorem 5.1.1 with $G = \Gamma_F$, the elements $x_1, \dots, x_m \in F$ have positive values $\gamma_i = \nu(x_i)$ whose classes form a basis of $G/pG$, $\Gamma = \bigoplus_i\mathbb{Z}\gamma_i$, and $(G, \Gamma)$ is a union base pair. The element $t \in F$ is such that $(x, t)$ is a $p$-basis of $F$. So $x_1, \dots, x_m, t$ are algebraically independent over $k$, and $F | k(x, t)$ is finite and separable (Proposition 3.55.7, part 1). The map $\varphi \colon G \to (F^h)^\times$ is the homomorphism of Lemma 3.55.11, $x^g = \varphi(g)$, $K_G = k(x^G)$, $B = K_G^h = h(K_G)$, and $\lambda = \operatorname{dist}(t, B) = \sup_{b \in B}\nu(t - b) \in \mathbb{R} \cup \{\infty\}$. For $e \in \{0, \dots, p - 1\}^m$ we put $\rho_e = \sum_ie_i\gamma_i \in \Gamma$. Then $x^{\rho_e} = x^e = x_1^{e_1}\cdots x_m^{e_m}$, because $\varphi(w(n)) = x^n$ (Lemma 3.55.11).

We fix a completion $\hat F$ of $F$ that contains $F^h$, as in Section 3.55. It exists by facts (a) and (b) of Section 3.45, because $\hat F$ is henselian. For a subfield $E \subseteq F^h$ the fields $h(E) = h_{F^h}(E)$ and $h_{\hat F}(E)$ are equal, by Lemma 3.52.1, part 3, for the inclusion $F^h \to \hat F$. So the notation of Section 3.55 and the notation of Section 5.5 agree. By Lemma 5.4.1, part 3, the field $B$ is the field $K_\infty$ of Section 3.55. Let $C$ be the closure of $B$ in $\hat F$. It is the field $C$ of Section 3.55. Let $\iota \colon C \to H_G$ be the embedding of Lemma 3.55.15, part 2. Here $H_G = k((X^G))$ is the field $H_F$ of Section 3.55, because $G = \Gamma_F$. We write $\operatorname{supp}(c) = \operatorname{supp}\iota(c)$ for $c \in C$.

Let $\Omega_1$ be an algebraic closure of $\hat F$, with the unique extension of $\nu$ (fact (b) of Section 3.45). Its values lie in $\mathbb{Q}G \subseteq \mathbb{R}$, so it has rank one. For a subfield $L \subseteq \Omega_1$ let $\tilde L$ be the algebraic closure of $L$ in $\Omega_1$. The algebraic closure of $F^h$ in $\Omega_1$ is an algebraic closure of $F^h$, so we may take it as the field $\Omega$ of Section 5.4. The value $\nu(t - b)$ for $b \in B$ does not depend on these choices, so $\lambda$ does not depend on them.

The field $B$ is algebraic over $k(x)$. Indeed, for $g \in G$ there is $n \ge 1$ with $ng \in \Gamma$, because $G/\Gamma$ is a torsion group, and then $(x^g)^n = \varphi(ng)$ is a monomial in $x$. So $K_G$ is algebraic over $k(x)$, and a henselization is algebraic (fact (a) of Section 3.45). In particular $\tilde B = \widetilde{k(x)}$, and $t$ is transcendental over $B$.

As in Lemma 6.1.3, $d$ is the integer with $[\hat F : \hat F^p] = p^d$. Here $s = \dim_{\mathbb{F}_p}G/pG = m$, so Lemma 6.1.3 gives $m \le d \le m + 1$. The field $F$ is in the Setting of Section 3.50, which is the Setting of Chapter 6, so the results of Sections 6.8, 6.10 and 6.11 apply to it. The facts (F1), (F3) and (F4) are those of Section 6.1.

### The closure of the base

Let $\mathcal{S}_G$ be the set of the series $u \in H_G$ such that $\operatorname{supp}(u) \cap (-\infty, c]$ is finite for each real number $c$.

**Lemma 5.8.1 (the closure as a field of series).** The map $\iota$ is an isomorphism of valued fields from $C$ onto $\mathcal{S}_G$. In particular $\mathcal{S}_G$ is a subfield of $H_G$.

Status: a result of this project, with a written proof. It is a short step from Lemma 3.55.15, and we do not claim that it is new. The proof is new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* The map $\iota$ is an embedding that respects the valuations (Lemma 3.55.15, part 2). By Lemma 3.55.15, part 3, $\iota(C) \subseteq \mathcal{S}_G$. We show $\mathcal{S}_G \subseteq \iota(C)$. Let $u \in \mathcal{S}_G$ with $u \ne 0$. Each bound has only a finite number of points of $\operatorname{supp}(u)$ below it, so we can write $\operatorname{supp}(u) = \{a_1 < a_2 < \cdots\}$, a finite or infinite increasing sequence, with the coefficients $u_1, u_2, \dots \in k^\times$. For each $n$ put $c_n = \sum_{i \le n}u_ix^{a_i}$. Each $x^{a_i}$ lies in $K_G \subseteq B$, so $c_n \in B$, and $\iota(c_n) = \sum_{i \le n}u_iX^{a_i}$, because $\iota(x^g) = X^g$ for $g \in G$ (Lemma 3.55.15, part 1). If the support has $n$ points, then $u = \iota(c_n)$. Otherwise $a_n \to \infty$, because each bound has only a finite number of the $a_i$ below it. Then $\nu(c_{n+1} - c_n) = a_{n+1}$, so $(c_n)$ is a Cauchy sequence in $B$. The field $\hat F$ is complete, so $(c_n)$ has a limit $c \in \hat F$, and $c \in C$ because $C$ is closed. The map $\iota$ respects the valuations, so it is continuous, and $\iota(c) = \lim_n\iota(c_n)$. Also $\nu(u - \iota(c_n)) = a_{n+1} \to \infty$. So $\iota(c) = u$. So $\iota(C) = \mathcal{S}_G$. The image of a field under an embedding is a field. $\square$

**Proposition 5.8.2 (the $p$-basis of the closure).** The family $x = (x_1, \dots, x_m)$ is a $p$-basis of $C$. Each $u \in C$ has exactly one expansion $u = \sum_ex^ew_e^p$ with the sum over $e \in \{0, \dots, p - 1\}^m$ and $w_e \in C$. In particular $[C : C^p] = p^m$. This holds for each value of $\lambda$.

Status: a result of this project, with a written proof. It is elementary given Lemma 5.8.1, and we do not claim that it is new. The proof is new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* The field $C$ contains $B$, whose value group is $G$ (Lemma 3.55.14, part 1), and it lies in $\hat F$, whose value group is $G$. So $\Gamma_C = G$. The classes of $\gamma_1, \dots, \gamma_m$ in $G/pG$ are linearly independent over $\mathbb{F}_p$. Lemma 3.55.4 for the field $C$ shows that the monomials $x^e$ are linearly independent over $C^p$. This gives the uniqueness of the expansion.

For the existence, let $u \in C$, and write $\iota(u) = \sum_\gamma u_\gamma X^\gamma$. The classes of the $\gamma_i$ form a basis of $G/pG$, so each $\gamma \in G$ has the form $\gamma = \rho_e + p\beta$ with exactly one $e \in \{0, \dots, p - 1\}^m$ and one $\beta \in G$. The element $\beta$ is unique because $G$ has no torsion. For each $e$ put $q_e = \sum_\gamma u_\gamma^{1/p}X^{(\gamma - \rho_e)/p}$, with the sum over the $\gamma \in \operatorname{supp}(u)$ with $\gamma \in \rho_e + pG$. Here $u_\gamma^{1/p} \in k$, because $k$ is perfect. The map $\gamma \mapsto (\gamma - \rho_e)/p$ is injective and increasing, and $(\gamma - \rho_e)/p \le c$ holds exactly when $\gamma \le pc + \rho_e$. So $\operatorname{supp}(q_e)$ has only a finite number of points below each bound, and $q_e \in \mathcal{S}_G$. In $H_G$ we have $(\sum_\beta a_\beta X^\beta)^p = \sum_\beta a_\beta^pX^{p\beta}$ (Section 3.55, the field of Hahn). So $X^{\rho_e}q_e^p$ is the part of $\iota(u)$ with the exponents in $\rho_e + pG$, and $\iota(u) = \sum_eX^{\rho_e}q_e^p$. By Lemma 5.8.1 there are $w_e \in C$ with $\iota(w_e) = q_e$. Also $\iota(x^e) = \iota(x^{\rho_e}) = X^{\rho_e}$. So $\iota(u) = \iota(\sum_ex^ew_e^p)$, and $u = \sum_ex^ew_e^p$, because $\iota$ is injective. So the $p^m$ monomials $x^e$ form a basis of $C$ over $C^p$, and $x$ is a $p$-basis of $C$. The proof does not use $\lambda$. $\square$

### The case of an infinite distance

**Theorem 5.8.3 (the case of an infinite distance).** Assume $\lambda = \infty$.

1. $t \in C$, $F^h = h(B(t))$, and $F \subseteq C = \hat F$.
2. The map $\iota$ is an isomorphism of valued fields from $\hat F$ onto $\mathcal{S}_G$.
3. The family $x$ is a $p$-basis of $\hat F$. So $d = m$, and $t \in \hat F^p(x)$.
4. $F \subseteq C_x$, where $C_x$ is the closure of $\widetilde{k(x)}$ in the field $\Omega$ of Section 6.8. So conditions 1 to 5 of Corollary 6.8.14 hold. In particular $\hat F$ is not separable over $F$.

Status: a result of this project, with a written proof, with cited input Proposition 3.55.16. Section 3.55 proves it through [Kuh10b, Proposition 2.8]; with Proposition 5.12.5 it needs neither that source nor [Kuh10, Theorem 1.1]. The proof is new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) For each $n$ there is $b_n \in B$ with $\nu(t - b_n) > n$, so $t$ is the limit of $(b_n)$, and $t \in C$. The element $t$ lies in $F \cap C$, it is transcendental over $k(x)$, and $F | k(x, t)$ is finite and separable. So Proposition 3.55.16 applies to $t$. It gives $F^h = h(K_\infty(t)) = h(B(t))$ and $F \subseteq C$. The field $C$ is closed in $\hat F$, and $F$ is dense in $\hat F$. So $C = \hat F$.

(2) Part 1 and Lemma 5.8.1.

(3) Part 1 and Proposition 5.8.2 give that $x$ is a $p$-basis of $\hat F$, so $[\hat F : \hat F^p] = p^m$ and $d = m$. Also $\hat F = \hat F^p(x)$, and $t \in \hat F$.

(4) The field $\Omega$ of Section 6.8 is the completion of an algebraic closure of $\hat F$. We may take that algebraic closure to be $\Omega_1$, so that $\Omega_1 \subseteq \Omega$. The field $B$ is algebraic over $k(x)$ (the setting of this section), so $B \subseteq \widetilde{k(x)}$. Each element of $C$ is a limit of elements of $B$, so $C \subseteq C_x$, and $F \subseteq C = \hat F \subseteq C_x$. The values of $x$ are linearly independent over $\mathbb{Q}$, so condition 2 of Corollary 6.8.14 holds, and the corollary gives the other conditions. Condition 5 says that $\hat F$ is not separable over $F$. Part 3 gives condition 1 again. $\square$

Part 1 is the first step of the proof of Proposition 3.55.19. That proposition then gives M($F$), a good ring and local uniformization, and step (iv) of the proof of Theorem 5.1.1 uses it. Part 4 gives a second route to HR($F$) in this case: Corollary 6.8.14 says that HR($F$) and M($F$) hold when its conditions hold, through Theorem 6.8.3. That route has its own input, listed in the Status of Section 6.8. This section does not compare the two routes in detail.

### The case of a finite distance

**Lemma 5.8.4 (algebraic elements stay away from $t$).** Assume $\lambda < \infty$.

1. The supremum $\lambda = \sup_{b \in B}\nu(t - b)$ is not attained.
2. Let $(a_r)_{r \ge 0}$ be a sequence in $B$ such that $\gamma_r = \nu(t - a_r)$ increases strictly to $\lambda$. Such a sequence exists. It is a pseudo Cauchy sequence in $B$ with no limit in $B$, and for each nonzero $P \in B[X]$ the value $\nu(P(a_r))$ is eventually constant.
3. Each $\alpha \in \Omega_1$ that is algebraic over $B$ has $\nu(t - \alpha) < \lambda$. So $\operatorname{dist}(t, \widetilde{k(x)}) = \operatorname{dist}(t, \tilde B) \le \lambda$.

Status: a result of this project, with a written proof, with cited input Theorem 4.2.6 [Kap42, Theorem 3] and the algebraic maximality of $B$ (Theorem 5.11.3, so without [Kuh10, Theorem 1.1]). The method is the method of Kaplansky [Kap42], and we do not claim that the statement is new. The proof is new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) The element $t$ is transcendental over $B$, so $t \notin B$. Assume that $\nu(t - b_0) = \lambda$ for some $b_0 \in B$. The extension $F^h | B$ is immediate (Lemma 3.55.14, part 1), so $\lambda \in G = \Gamma_B$. Take $c \in B$ with $\nu(c) = \lambda$. Then $(t - b_0)/c \in F^h$ has the value $0$. The residue field of $F^h$ is the residue field $k$ of $B$, so there is $e \in B$ with $\nu((t - b_0)/c - e) > 0$. Then $b_0 + ce \in B$ and $\nu(t - b_0 - ce) > \lambda$. This contradicts the definition of $\lambda$.

(2) By part 1 and $\lambda < \infty$, we can choose $a_{r+1} \in B$ with $\nu(t - a_{r+1}) > \max(\nu(t - a_r), \lambda - 1/(r + 1))$ for each $r$. This gives a sequence as in the statement. Let $(a_r)$ be any such sequence. For $r < r'$ we have $\nu(t - a_{r'}) = \gamma_{r'} > \gamma_r$, so $\nu(a_{r'} - a_r) = \gamma_r$. So for $r < r' < r''$ we get $\nu(a_{r''} - a_{r'}) = \gamma_{r'} > \gamma_r = \nu(a_{r'} - a_r)$, and the sequence is pseudo Cauchy. Let $b \in B$ be a limit, that is, $\nu(b - a_r) = \nu(a_{r+1} - a_r) = \gamma_r$ for each large $r$. Then $\nu(t - b) \ge \min(\nu(t - a_r), \nu(a_r - b)) = \gamma_r$ for each large $r$, so $\nu(t - b) \ge \lambda$. This contradicts part 1. So the sequence has no limit in $B$. The field $B$ is algebraically maximal (Theorem 5.11.3 through Lemma 5.4.1, part 3; also Lemma 3.55.14, part 3, and Proposition 5.12.5). If some $P \in B[X]$ had a value $\nu(P(a_r))$ that is not eventually constant, then Theorem 4.2.6 would give a proper immediate algebraic extension of $B$. So $\nu(P(a_r))$ is eventually constant for each $P \in B[X]$.

(3) Let $\alpha \in \Omega_1$ be algebraic over $B$, and assume $\nu(t - \alpha) \ge \lambda$. For each $r$ we have $\nu(t - a_r) = \gamma_r < \lambda \le \nu(t - \alpha)$, so $\nu(\alpha - a_r) = \gamma_r$, and this value increases strictly. By part 2, Lemma 4.2.22 applies with $L = B$ and $z = \alpha$. It gives $P(\alpha) \ne 0$ for each nonzero $P \in B[X]$. So $\alpha$ is transcendental over $B$, which is false. So $\nu(t - \alpha) < \lambda$ for each such $\alpha$, and $\operatorname{dist}(t, \tilde B) \le \lambda$. The equality $\tilde B = \widetilde{k(x)}$ holds because $B$ is algebraic over $k(x)$. $\square$

**Theorem 5.8.5 (a finite distance gives the full $p$-degree).** Assume $\lambda < \infty$. Let $\partial$ be the $B$-linear derivation of $B(t)$ with $\partial t = 1$ (Lemma 6.10.4, part 2, with $0$ on $B$), and let $D_0$ be the closure of $B(t)$ in $\hat F$.

1. $\nu(\partial h) \ge \nu(h) - \lambda$ for each $h \in B(t)^\times$.
2. The derivation $\partial$ has exactly one continuous extension $\bar\partial \colon D_0 \to D_0$. It is a derivation, it is $0$ on $D_0^p$, and $(x, t)$ is a $p$-basis of $D_0$.
3. The field $\hat F$ is finite and separable over $D_0$, and $d = m + 1$. The family $(x, t)$ is a $p$-basis of $\hat F$, so $t \notin \hat F^p(x)$.
4. $\hat F$ is separable over $F$, and no $z \in F^m$ has $F \subseteq C_z$. In particular $F \not\subseteq C$, and $C \ne \hat F$.

Status: a result of this project, with a written proof, with cited input Theorem 4.2.6 [Kap42, Theorem 3] and Theorem 5.11.3 through Lemma 5.8.4. The proof is new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* (1) The field $\Omega_1$ is algebraically closed, and its valuation has rank one. The element $t$ is transcendental over $B$. Put $\delta = \operatorname{dist}(t, \tilde B)$. Then $\delta \ge \nu(t)$, because $0 \in \tilde B$, and $\delta \le \lambda$ by Lemma 5.8.4, part 3. So $\delta$ is finite. Lemma 6.10.7 with $K = B$ and $u = t$ gives $\nu(\partial h) \ge \nu(h) - \delta \ge \nu(h) - \lambda$.

(2) The closure $D_0$ of the subfield $B(t)$ is a subfield of $\hat F$. It is closed in the complete field $\hat F$, so it is complete, and $B(t)$ is dense in it. The map $\partial$ takes values in $B(t) \subseteq D_0$. Lemma 6.10.6, parts 1 and 2, with $N = D_0$, $E = B(t)$ and the constant $\lambda$, gives the extension $\bar\partial$ and $\bar\partial(D_0^p) = 0$. We have $\bar\partial x_i = 0$, because $x_i \in B$, and $\bar\partial t = 1$. Lemma 6.10.6, part 3, with $A = \{x_1, \dots, x_m\}$ gives $t \notin D_0^p(x)$. The field $D_0$ contains $B$ and lies in $\hat F$, so $\Gamma_{D_0} = G$. By Lemma 3.55.4, the family $x$ is $p$-independent in $D_0$, so $[D_0^p(x) : D_0^p] = p^m$. Put $L = D_0^p(x)$. The minimal polynomial of $t$ over $L$ divides $X^p - t^p = (X - t)^p$, because $t^p \in D_0^p$. So it is $(X - t)^j$ with $1 \le j \le p$. Its coefficient of $X^{j-1}$ is $-jt$, and it lies in $L$. If $j < p$, then $j$ is a unit and $t \in L$, which is false. So $[L(t) : L] = p$, and $[D_0^p(x, t) : D_0^p] = p^{m+1}$. So the $p^{m+1}$ monomials $x^et^j$ with $e \in \{0, \dots, p - 1\}^m$ and $0 \le j < p$ are linearly independent over $D_0^p$, and $[D_0 : D_0^p] \ge p^{m+1}$. We show below that equality holds, so that $(x, t)$ is a $p$-basis of $D_0$.

(3) The extension $F | k(x, t)$ is finite and separable, so $F = k(x, t)(y)$ for some $y$ that is separable over $k(x, t)$. The field $D_0(y) \subseteq \hat F$ is finite and separable over $D_0$, because $k(x, t) \subseteq D_0$. By (F1) it is complete, so it is closed in $\hat F$. It contains $k(x, t)$ and $y$, so it contains $F$, which is dense in $\hat F$. So $\hat F = D_0(y)$. Lemma 6.2.1 gives $[\hat F : \hat F^p] = [D_0 : D_0^p] \ge p^{m+1}$. Lemma 6.1.3 gives $d \le m + 1$. So $d = m + 1$, and $[D_0 : D_0^p] = p^{m+1}$. This completes part 2. The family $(x, t)$ is a $p$-basis of $F$, so $F = F^p(x, t)$, and Lemma 6.10.5 with $N = \hat F$ and $E = F$ gives $\hat F = \hat F^p(x, t)$. A family of $m + 1$ elements that generates $\hat F$ over $\hat F^p$ is a $p$-basis, because $[\hat F : \hat F^p] = p^{m+1}$. So $(x, t)$ is a $p$-basis of $\hat F$, and $t \notin \hat F^p(x)$.

(4) By part 3, condition 1 of Corollary 6.8.14 fails. So all its conditions fail. Condition 5 fails, so $\hat F$ is separable over $F$. Condition 3 fails, so no $z \in F^m$ has $F \subseteq C_z$. If $F \subseteq C$, then $C = \hat F$, because $C$ is closed and $F$ is dense, and Proposition 5.8.2 would give $d = m$. So $F \not\subseteq C$ and $C \ne \hat F$. $\square$

The proof of part 1 uses Lemma 5.8.4 only through the bound $\operatorname{dist}(t, \tilde B) < \infty$. The derivation is defined on $B(t)$ and on its closure $D_0$. The field $B(t)$ need not be dense in $\hat F$ when $\lambda < \infty$, because $F^h | h(B(t))$ can be a tower of defect steps (Proposition 5.4.10). This is why part 3 passes from $D_0$ to $\hat F$ through the finite extension $\hat F | D_0$ and Lemma 6.2.1.

### The criterion

**Theorem 5.8.6 (the criterion for an infinite distance).** These conditions are equivalent.

1. $\lambda = \infty$.
2. $t \in C$.
3. $F \subseteq C$.
4. $C = \hat F$.
5. $d = m$, that is, $[\hat F : \hat F^p] = p^m$.
6. $\hat F$ is not separable over $F$.
7. There is $z \in F^m$ with $F \subseteq C_z$.

If they fail, then $d = m + 1$. Let $x'$, $\varphi'$, $B'$ and $t'$ be another choice of the data of the setting: $x' \in F^m$ with positive values whose classes form a basis of $G/pG$, the homomorphism $\varphi'$ of Lemma 3.55.11 for $x'$, the union base $B' = h(k(x'^G))$ that $\varphi'$ defines, and $t' \in F$ such that $(x', t')$ is a $p$-basis of $F$. Then $\operatorname{dist}(t', B') = \infty$ if and only if $\lambda = \infty$.

Status: a result of this project, with a written proof, with cited input Proposition 3.55.16 through Theorem 5.8.3 (with Proposition 5.12.5 in place of [Kuh10b, Proposition 2.8]), Theorem 4.2.6 [Kap42, Theorem 3] and Theorem 5.11.3 through Theorem 5.8.5, and Corollary 6.8.14. The proof is new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* Conditions 1 and 2 are equivalent by the definition of the closure: $t \in C$ holds exactly when for each real $c$ there is $b \in B$ with $\nu(t - b) > c$. Condition 2 gives condition 3 by Theorem 5.8.3, part 1. Condition 3 gives condition 2, because $t \in F$. Conditions 3 and 4 are equivalent, because $C$ is closed in $\hat F$, $F$ is dense in $\hat F$, and $F \subseteq \hat F$. Condition 4 gives condition 5 by Proposition 5.8.2. Condition 5 gives condition 1 by Theorem 5.8.5, part 3, which says that $\lambda < \infty$ gives $d = m + 1$. Since $m \le d \le m + 1$ (Lemma 6.1.3 with $s = m$), condition 5 is the same as $d \le m$. So conditions 5, 6 and 7 are equivalent by Corollary 6.8.14, items 1, 5 and 3. If the conditions fail, then $d \ne m$, so $d = m + 1$.

The new data satisfy the setting of this section, and $d$ depends only on the valued field $\hat F$. So the equivalence of conditions 1 and 5 for the new data gives $\operatorname{dist}(t', B') = \infty$ if and only if $d = m$, and so if and only if $\lambda = \infty$. $\square$

So the split of the proof of Theorem 5.1.1 into step (iv) and step (v) is a split by the invariant $d$ of the completion. Step (iv) is the case $d = m$, in which Theorem 6.8.3 also gives HR($F$). Step (v) is the case $d = m + 1$ with $s = m$. This is the analytic regime of Section 6.11, the case of Problem 6.8.16 in which HR($F$) is open for $s < m$. For $s = m$, Theorem 5.1.1 claims HR($F$) in this regime, as Section 6.8 notes after Problem 6.8.16.

### The index formula and the $p$-basis

In the case $\lambda = \infty$ the choice of $t'$ in Lemma 3.55.18 asks for $G(t') = G$. In the case $\lambda < \infty$ Step 2 of the proof of Theorem 5.5.3 asks for $G_{V''} = G$, and Remark 5.5.4 shows that an element of $F$ close to $V$ need not satisfy it. The next statement shows in both cases that this condition is exactly what is needed, and it computes the degree when the condition fails. For $u \in C$ the group $G(u) = \Gamma + \sum_{a \in \operatorname{supp}(u)}\mathbb{Z}a$ is as in Lemma 3.55.17. For a coordinate $W$ of $F^h$ over $B$ the group $G_W = \Gamma + \mathbb{Z}S(W)$ is as in Section 5.5.

**Proposition 5.8.7 (the index formula).** Let $w \in F^h$ and a subgroup $G_w$ of $G$ be as in one of these two cases.

- Case (a): $w$ is a coordinate of $F^h$ over $B$, and $G_w$ is the group of Section 5.5.
- Case (b): $\lambda = \infty$, $w \in F$, $(x, w)$ is a $p$-basis of $F$, and $G_w = G(w)$.

Put $E_w = h(k(x, w))$. Then the index $(G : G_w)$ is finite and prime to $p$, and $F^h = E_w(x^g : g \in G)$. Let $R \subseteq G$ be a set of representatives of $G/G_w$. Then the elements $x^r$ with $r \in R$ form a basis of $F^h$ over $E_w$. In particular $[F^h : E_w] = (G : G_w)$, the residue degree of $F^h | E_w$ is $1$, the extension $F^h | E_w$ is defectless, and $F^h = h(k(x, w))$ holds if and only if $G_w = G$.

Status: a result of this project, with a written proof, with cited input [Kap42, Theorem 3] and Theorem 5.11.3 through Lemma 5.5.2 in case (a), and Proposition 3.55.16 in case (b), with Proposition 5.12.5 in place of [Kuh10b, Proposition 2.8]. The proof is new in this text and had no check by a second person. No outside expert has read it, and it is not in a journal.

This statement is not in Lean.

*Proof.* Step 1 (the facts on $E_w$). In case (a), $w$ is transcendental over $B$, and $F^h = h(B(w))$, by the definition of a coordinate (Section 5.1). Lemma 5.5.2, parts 1 and 2, gives $x^g \in E_w$ for each $g \in G_w$, and the value group of $k(x, w)$ is $G_w$. In case (b), Theorem 5.8.3, part 1, gives $F \subseteq C$, so $w \in C$. By Lemma 3.55.5, part 2, $w$ is transcendental over $k(x)$, and so over $B$, because $B$ is algebraic over $k(x)$. Also $F | k(x, w)$ is finite and separable. Lemma 3.55.17 gives $x^g \in E_w$ for each $g \in G(w)$, and the value group of $k(x, w)$ is $G(w)$. Proposition 3.55.16 for $w$ gives $F^h = h(K_\infty(w)) = h(B(w))$. In both cases the extension $E_w | k(x, w)$ is immediate (fact (a) of Section 3.45), so $\Gamma_{E_w} = G_w$, and the residue field of $E_w$ is $k$.

Step 2 (the index). The values of $x_1, \dots, x_m$ are linearly independent over $\mathbb{Q}$, so these elements are algebraically independent over $k$. The element $w$ is transcendental over $B \supseteq k(x)$. So $\operatorname{trdeg}_kk(x, w) = m + 1$. The field $F(w) \subseteq F^h$ is finitely generated over $k$, and it is algebraic over $F$, because $F^h | F$ is algebraic. So $\operatorname{trdeg}_kF(w) = m + 1$, and $F(w)$ is finite over $k(x, w)$. Its value group lies between $\Gamma_F = G$ and $\Gamma_{F^h} = G$, so it is $G$. The fundamental inequality (F4) gives $(G : G_w) \le [F(w) : k(x, w)] < \infty$. The group $G/G_w$ is a quotient of $G/\Gamma$, because $\Gamma \subseteq G_w$. So each of its elements has an order prime to $p$. By the theorem of Cauchy, a finite group in which each element has an order prime to $p$ has an order prime to $p$.

Step 3 (the span). We may take $0 \in R$. Let $M'$ be the $E_w$-linear span of the elements $x^r$ with $r \in R$ inside $F^h$. Each $g \in G$ is $g = r + g'$ with $r \in R$ and $g' \in G_w$, and $x^{g'} \in E_w$ by Step 1. So $x^g = x^rx^{g'} \in M'$. In particular the product of two of the elements $x^r$ lies in $M'$, so $M'$ is a ring. It is a domain of finite dimension over the field $E_w$, so it is a field, and $M' = E_w(x^g : g \in G)$. It is finite over the henselian field $E_w$, so it is henselian (fact (b) of Section 3.45). It contains $K_G$, so it contains $B = h(K_G)$ by Lemma 3.52.1, part 1. It contains $w$, so it contains $h(B(w)) = F^h$ (Step 1). So $F^h = M'$, and $[F^h : E_w] \le |R| = (G : G_w)$.

Step 4 (the degree). The value group of $F^h$ is $G$, and $\Gamma_{E_w} = G_w$. The fundamental inequality for the finite extension $F^h | E_w$ gives $(G : G_w) \le [F^h : E_w]$. So $[F^h : E_w] = (G : G_w) = |R|$, and the $|R|$ elements $x^r$ that span $F^h$ over $E_w$ form a basis. Both fields have the residue field $k$, so the residue degree is $1$. So $[F^h : E_w]$ is the product of the ramification index and the residue degree, and the extension is defectless. The last claim holds, because $F^h = E_w$ holds exactly when $[F^h : E_w] = 1$. $\square$

In case (a) the formula explains Remark 5.5.4. Let $V$ be as in Theorem 5.5.3, and let $V' \in F$ with $\nu(V' - V) > \lambda_V$. By Lemma 5.5.1, part 3, $V'$ is a coordinate with $G_{V'} = G_V$. So $[F^h : h(k(x, V'))] = (G : G_V)$, and $F^h = h(k(x, V'))$ holds exactly when $G_V = G$. In Example 5.6.2 we have $G = \frac13\mathbb{Z}[1/2]$ and $G_V = \mathbb{Z}[1/2]$, so the index is $3$.

**Corollary 5.8.8 (the $p$-basis in the finite case).** Assume $\lambda < \infty$, and let $V''$ be as in Theorem 5.5.3. Then $F | k(x, V'')$ is finite, separable and immediate, and $(x, V'')$ is a $p$-basis of $F$. Also $\operatorname{dist}(V'', B) < \infty$, in agreement with Theorem 5.8.6.

Status: elementary given Theorem 5.5.3. The proof is new in this text and had no check by a second person. The research notes state the $p$-basis property without a proof. The proof of Theorem 5.1.1 does not use it, because step (vi) of that proof, like statement 3 of Proposition 3.50.7, asks only for $k(x, V'') \subseteq F \subseteq k(x, V'')^h$.

This statement is not in Lean.

*Proof.* By Theorem 5.5.3, part 3, there is an embedding of $F$ in $k(x, V'')^h$ over $k(x, V'')$. The extension $k(x, V'')^h | k(x, V'')$ is separable algebraic (fact (a) of Section 3.45). So $F | k(x, V'')$ is separable algebraic. The field $F$ is finitely generated over $k$, so it is finite over $k(x, V'')$. The value group of $k(x, V'')$ is $G = \Gamma_F$ (Theorem 5.5.3, part 2), and its residue field is $k$ (Lemma 5.5.2, part 2). So $F | k(x, V'')$ is immediate. Put $L' = F^p(x, V'')$. It contains $k = k^p$, because $k$ is perfect, so it contains $k(x, V'')$. Let $\alpha \in F$. Then $\alpha$ is separable over $k(x, V'')$, so it is separable over $L'$. It is a root of $X^p - \alpha^p = (X - \alpha)^p \in L'[X]$. Its minimal polynomial over $L'$ divides $(X - \alpha)^p$ and has distinct roots, so it is $X - \alpha$, and $\alpha \in L'$. This is Step 1 of the proof of Lemma 3.55.5. So $F = F^p(x, V'')$, and Lemma 3.55.5, part 2, with $n = m + 1$ gives that $(x, V'')$ is a $p$-basis of $F$. By Theorem 5.8.6, applied to the data $x$, $\varphi$, $B$ and $t' = V''$, the distance $\operatorname{dist}(V'', B)$ is infinite exactly when $\lambda$ is infinite. So it is finite. Theorem 5.5.3, part 1, gives the value $\lambda_V$ directly. $\square$

**Remark 5.8.9 (close elements can lose the $p$-basis).** Assume $\lambda = \infty$. Then $F^p(x)$ is dense in $\hat F$. So for each $u \in F$ and each real number $c$ there is $u'' \in F$ with $\nu(u - u'') > c$ such that $(x, u'')$ is not a $p$-basis of $F$. This is why Lemma 3.55.18 changes $t$ only by $p$-th powers, $t_\epsilon = t + (\epsilon z)^p$, which keep the field $F^p(x, t) = F$.

Status: elementary given Theorem 5.8.3. The proof is new in this text and had no check by a second person.

This statement is not in Lean.

*Proof.* Let $w \in \hat F$ and let $c$ be a real number. By Theorem 5.8.3, part 3, and Proposition 5.8.2, $w = \sum_ex^ew_e^p$ with $w_e \in \hat F$. The field $F$ is dense in $\hat F$, so there are $f_e \in F$ with $p\,\nu(w_e - f_e) > c$. Put $w'' = \sum_ex^ef_e^p \in F^p(x)$. The values $\nu(x^e)$ are at least $0$, because the $\gamma_i$ are positive. So $\nu(w - w'') \ge \min_e(\nu(x^e) + p\,\nu(w_e - f_e)) > c$. So $F^p(x)$ is dense in $\hat F$. Now let $u \in F$, and take $u'' \in F^p(x)$ with $\nu(u - u'') > c$. Then $F^p(x, u'') = F^p(x)$, and $[F^p(x) : F^p] \le p^m < p^{m+1} = [F : F^p]$ by (F3). So $(x, u'')$ does not generate $F$ over $F^p$, and it is not a $p$-basis of $F$. $\square$

### Checks on examples

**Example 5.8.10 (the criterion on the examples of the handbook).** Theorem 5.8.6 agrees with the values of $d$ that other sections compute by other means.

1. Let $m = 1$, $u = \sum_{n \ge 1}x^{n!}$ and $F = k(x, u)$, as in Proposition 6.10.21, part 2. Here $\Gamma_F = \mathbb{Z}$ and $B = k(x)^h$. The truncations of $u$ lie in $k(x)$, so $\lambda = \infty$, and Theorem 5.8.3 gives $d = 1$. Proposition 6.10.21 gives $(s, d) = (1, 1)$ through Lemma 6.10.3.
2. Let $m = 1$, let $\ell \ne p$ be a prime, and let $F = k(x, t)$ with $t = \sum_{n \ge 0}X^{n + \ell^{-n}}$, as in the first part of Example 3.55.21. There $G = \mathbb{Z}[1/\ell]$ and $t \in C$. So $\lambda = \infty$, Theorem 5.8.3 gives $d = 1$, and $\hat F \cong \mathcal{S}_G$. Also $G(t) = G$, so Proposition 5.8.7, case (b), gives $F^h = h(k(x, t))$.
3. Let $m = 1$, let $\ell \ne p$ be a prime, and let $F' = k(u, y)$ with $y = \sum_{i \ge 1}u^{1 - \ell^{-i}}$, as in the third part of Example 3.55.21 and in Example 5.6.3. There the distance of $y$ to the base is $1$. So Theorem 5.8.5 gives $d = 2$, and $(u, y)$ is a $p$-basis of $\hat F'$. Theorem 6.10.25 gives $(s, d) = (1, 2)$ for this field by another proof, through Lemma 6.10.24 and Corollary 6.10.8.

In parts 2 and 3 the pair $(x, t)$ or $(u, y)$ is a $p$-basis of the field, because the field is generated by it over $k$.

Status: elementary given the cited statements. These checks had no check by a second person.

This statement is not in Lean.

### What this section does not prove

- It fills no gap in the proof of Theorem 5.1.1. Step (iv) of that proof already treats the case $\lambda = \infty$ through Proposition 3.55.19. This section gives a second account of that case and new facts on $\hat F$. It gives no new case of M($F$) or of local uniformization.
- It does not prove M($F$) in the case $\lambda = \infty$ by a new route. In Section 5.5, M($F$) comes from step (vi) of the proof of Theorem 5.1.1, with $W = t'$ from the proof of Proposition 3.55.19 up to its last sentence, and with Corollary 5.14.6 or Theorem 5.13.11. An earlier text took it from the last sentence of Proposition 3.55.19, so from Proposition 3.50.7 and Theorem 3.47.2. The second route through Corollary 6.8.14 and Theorem 6.8.3 has the input listed in Section 6.8.
- It does not give a new proof of Lemma 3.55.18. The research notes give another proof of that lemma, with one change of $t$ by a combination of several $p$-th powers and a degree bound by the theorem of Cayley and Hamilton. We checked its outline and found no false step, but we do not write it here.
- It does not prove that $(x, u'')$ stays a $p$-basis of $F$ for each $u'' \in F$ close to $t$ when $\lambda < \infty$. Remark 5.8.9 shows that this fails when $\lambda = \infty$.
- It does not treat the wild case $\dim_{\mathbb{F}_p}G/pG < m$. There $s \le d \le m + 1$ can hold with $d - s \ge 2$ (Theorem 6.10.15), and the union base of this chapter is not defined.
- The research notes state the criterion of Theorem 5.8.6 first with one direction only, that $\lambda = \infty$ gives $[\hat F : \hat F^p] = p^m$. Their proof of the other direction uses a bound $\nu(\partial h) \ge \nu(h) - c$ for the derivation $\partial$ of $B(t)$, and at that place they cite it from an earlier part of the notes without a proof. This section does not use that citation. It proves the bound through Kaplansky's lemma (Lemma 5.8.4) and Lemma 6.10.7. The notes state $[C : C^p] = p^m$ only for $\lambda = \infty$. Proposition 5.8.2 proves it for each $\lambda$.
- The research notes claim that $(x, V'')$ is a $p$-basis of $F$ in the finite case, without a proof. Corollary 5.8.8 gives the proof, which is one step.
- The research notes also give other proofs of Propositions 3.55.16 and 3.55.19, with a lemma on the closure of an algebraically maximal field in place of Krasner's lemma, and they identify $C$ with $\hat F$. This section proves $C = \hat F$ by Proposition 3.55.16 as it stands (Theorem 5.8.3, part 1). It does not write the other proofs.

### Status

- Lemma 5.8.1, Proposition 5.8.2, Theorems 5.8.3, 5.8.5 and 5.8.6, Lemma 5.8.4 and Proposition 5.8.7 are results of this project with a written proof. They had no check by a second person. No outside expert has read them, and they are not in a journal. The open problem is not solved by this section.
- Corollary 5.8.8, Remark 5.8.9 and Example 5.8.10 are elementary given the cited statements. They had no check by a second person.
- Theorem 5.8.3, Theorem 5.8.6 and Proposition 5.8.7, case (b), depend on Proposition 3.55.16. Section 3.55 proves it through [Kuh10b, Proposition 2.8] (Theorem 3.55.13), and Proposition 5.12.5 removes that source. Proposition 5.8.7, case (a), and Corollary 5.8.8 depend on Lemma 5.5.2 and Theorem 5.5.3, with the input listed in the Status of Section 5.5. Lemma 5.8.4 and Theorem 5.8.5 depend on Theorem 4.2.6 [Kap42, Theorem 3], which is quoted, and on the algebraic maximality of $B$ (Theorem 5.11.3, which does not use [Kuh10, Theorem 1.1]). Theorems 5.8.3 and 5.8.6 also use Corollary 6.8.14, which had one check inside the project.
- Nothing in this section is in Lean. The map has no nodes for these statements yet.

### Notes and references

The section follows the research notes on the complete case of the tame case of corank one, their part on the rational subfield (for Proposition 5.8.7, case (a)), and their later audit of the criterion for an infinite distance. An audit of the notes inside the project found the criterion correct, and found it new relative to this handbook. We did not search the literature for it. We checked each step of the notes that we use, and the changes are listed in the section "What this section does not prove". The derivation test (Lemma 6.10.6) and the distance bound (Lemma 6.10.7) are the tools of Section 6.10. Theorem 5.8.5 applies them with the base $B$ in place of $k(x)$, and the closure of $B(t)$ in place of the completion of $k(x, t)$. Kaplansky's lemma (Lemma 4.2.22) gives the finite distance to the algebraic closure.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, in the form of Theorem 4.2.6, and the method of Lemma 4.2.22, in Lemma 5.8.4. Not compared with the source.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Not used in the proofs of this section since Section 5.11. An earlier text used Theorem 1.1 through Theorem 5.2.6 in Lemma 5.8.4.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), arXiv 1003.5639. Not used in the proofs of this section since Section 5.12. Section 3.55 uses Proposition 2.8 (Theorem 3.55.13) for Proposition 3.55.16, which Theorem 5.8.3 and Proposition 5.8.7, case (b), use; Proposition 5.12.5 gives Proposition 3.55.16 without it.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: completions, henselizations, Hahn fields and the fundamental inequality, through (F1), (F4), facts (a) and (b) of Section 3.45 and Section 3.55. The section numbers were not compared.
- [Mat] H. Matsumura, Commutative Ring Theory. Used: Section 26 ($p$-bases), through Lemma 3.55.5, Lemma 6.2.1 and Corollary 6.8.14.
