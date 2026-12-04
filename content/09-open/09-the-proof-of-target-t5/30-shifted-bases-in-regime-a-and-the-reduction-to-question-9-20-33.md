---
title: "Shifted bases in regime (A) and the reduction to Question 9.20.33"
nodes: []
sources: [Kap42, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Shifted bases in regime (A) and the reduction to Question 9.20.33

Section 9.20 builds the Test 2 family from an element $\vartheta^\circ \in H$ with $\nu(\vartheta^\circ - c'_N) = \gamma_N$ for each $N \ge 1$ (Definition 9.20.1, part 1). Corollary 9.20.18 puts each datum outside regime (A) in cell 3, and Proposition 9.20.24 turns regime (A) for a given $\vartheta^\circ$ into a question on the field $h(K_0(\vartheta^\circ))$. Sections 9.21 to 9.23 study this field only for $\vartheta^\circ = \vartheta$, where it is $L = h(K_0(Y))$. This section treats every $\vartheta^\circ$.

Part A shows that the admissible elements are exactly $\vartheta^\circ = u_1^{-1}(Y + \epsilon)$ with $\epsilon \in \mathcal O_H$ (Proposition 9.30.1). The elements $Y$ and $Y + \epsilon$ are limits of the same pseudo Cauchy sequence of transcendental type. So Kaplansky's theorem gives a valued isomorphism $K_0(Y) \to K_0(Y + \epsilon)$ over $K_0$ with $Y \mapsto Y + \epsilon$, and it extends to the henselizations (Theorem 9.30.2). The Artin-Schreier data of the shifted base are those of $B$ (Proposition 9.30.5), and regime (A) for any $\vartheta^\circ$ is regime (A) for $\vartheta$ (Corollary 9.30.7). For $k = \overline{\mathbb{F}}_2$ this is Question 9.20.33, or equivalently Question 9.21.28. As subfields of $H$, the fields $h(K_0(Y + \epsilon))$ and $L$ can be different (Remark 9.30.4).

Parts B to E study the shifted bases directly, without the isomorphism. A rational reparametrization $Y + \epsilon = T(Y)$ gives the same henselization as $Y$ (Theorem 9.30.14), and so does a small Artin-Schreier perturbation (Lemma 9.30.15). Möbius images of $Y + \epsilon$ and quadratics in them give no defect, for every $\epsilon$ (Theorems 9.30.17 and 9.30.18). Part E treats the degenerate cubics $\kappa u^{\lambda + 2s}((Y + \epsilon)^3 + e_1^2(Y + \epsilon))$. For one of them the natural test point gives no decision. We state it as Question 9.30.20 and answer it no for every $\epsilon \in \mathcal O_H$ (Theorem 9.30.22). The test point is $g_0 = \lambda^4 - \lambda^3$, and Example 9.30.25 computes $S_{g_0}$ by hand. Then no degenerate cubic of the family is an Artin-Schreier image when $s \le 0$ (Theorem 9.30.26).

Part F computes the window of Section 9.29 on the field $F_*$, on both sides, and finds it closed (Theorem 9.30.28). Part G shows that a field of the Test 2 family in (O2) would make $L$ not algebraically maximal (Corollary 9.30.31). Section 9.31 proves that $L$ is algebraically maximal (Corollary 9.31.7). With Theorem 9.30.2 this puts every datum of Test 2 type in cell 3 (Corollary 9.31.8).

The section does not prove that $L$ is algebraically maximal; Section 9.31 does. It gives no field of (O2), and it does not prove M on (O2).

The tools are Kaplansky's theorem on limits of a pseudo Cauchy sequence of transcendental type ([Kap42, Theorem 2], in the form (K3) of Section 9.23), Krasner's lemma (Theorem 4.2.9), the uniqueness of henselizations (Theorem 4.2.11), the S-test of Lemma 9.21.2 and Proposition 9.22.7, part 4, Lemma 9.22.8 on finite negative parts, and the relation $\lambda^n = \lambda^{n+2} + 2\lambda^{n+1}$.

### Setting

We use the setting and the notation of Sections 9.20, 9.21 and 9.22, and we do not repeat them. In particular $p = 2$, $k$ is an algebraically closed field of characteristic $2$, $\Gamma_0 = \mathbb{Z} + \mathbb{Z}\sqrt2$, $H = k((u^{\Gamma_0}))$, $K_0 = k(u_1, u_2)$, $\varphi(X) = X^2 + X$, $\lambda = \sqrt2 - 1$, $e_n = u^{-\lambda^n}$, $Y = u_1^{-1}w = \sum_{n \ge 1}e_n$, $Y_{\le N}$, $\Psi_N = Y - Y_{\le N}$, $B = K_0(Y)$ and $L = h(B)$. We have $\vartheta = u_1^{-1}Y$, $c'_N = u_1^{-1}Y_{\le N}$ and $\gamma_N = -1 - \lambda^{N+1}$. The letter $\Gamma$ denotes a group of odd index as in Section 9.22, with $H_\Gamma$, $K_\Gamma$, $B_\Gamma$, $L_\Gamma$, $\mathcal F_\Gamma$ and $D_\Gamma$ as there. Sections 9.23 and 9.31 write $\Delta$ for such a group. For $c \in H_\Gamma$ we use $c_-$, the coefficient $c_e$ at $u^e$, and $S_g(c)$ for $g \in \Gamma$ with $g < 0$ and $g \notin 2\Gamma$; we call such $g$ an odd point. For a field $F$, $\mathcal O_F$ is its valuation ring, and $\mathfrak m_H = \{h \in H : \nu(h) > 0\}$. For $c \ne 0$ in $H$, $\operatorname{lc}(c)$ is the coefficient of $c$ at $\nu(c)$. As in Section 9.22, $K_\Gamma = K_\Gamma^2 \oplus V$ with $V = u^{g_1}K_\Gamma^2 + u^{g_2}K_\Gamma^2 + u^{g_1 + g_2}K_\Gamma^2$ for a basis $g_1, g_2$ of $\Gamma$. A nonzero $v \in V$ has its value in an odd class, since the three summands have their values in three different odd classes.

New notation. For $\epsilon \in \mathcal O_H$ we put
$$Y^\circ = Y + \epsilon, \qquad B^\circ = K_0(Y^\circ), \qquad B^\circ_\Gamma = K_\Gamma(Y^\circ), \qquad L^\circ_\Gamma = h(B^\circ_\Gamma) \subseteq H_\Gamma,$$
and $L^\circ = L^\circ_{\Gamma_0} = h(B^\circ)$. The henselization is taken inside the henselian field $H_\Gamma$. We write $D_\Gamma(B) = D_\Gamma$ and
$$D_\Gamma(B^\circ) = (\varphi(H_\Gamma) \cap B^\circ_\Gamma)/(\varphi(B^\circ_\Gamma) + \mathcal O_{B^\circ_\Gamma}).$$
The map $\iota_\Gamma$ is the isomorphism of Theorem 9.30.2. The facts (F1) to (F3) of Section 9.22 do not involve $Y$, so they hold as stated. (F2) holds for $L^\circ_\Gamma$, since $H_\Gamma$ is henselian. (F4) holds with the limit $Y^\circ$ in place of $Y$, by Proposition 9.30.1, part 2. A *Möbius image* of $Y^\circ$ over $K_\Gamma$ is an element $(aY^\circ + b')/(cY^\circ + d)$ with $a, b', c, d \in K_\Gamma$ and $ad - b'c \ne 0$. It has the form $\mu Y^\circ + p'$ with $\mu \ne 0$ (if $c = 0$), or $p' + q'/(Y^\circ + b)$ with $q' \ne 0$ (if $c \ne 0$), with $\mu, p', q', b \in K_\Gamma$.

We use two standing facts on the powers of $\lambda$.

(U1) Let $s, t$ be powers of $2$ and $C \ne 0$ a real number. Then $s\lambda^m - t\lambda^n = C$ has only finitely many solutions $(m, n)$ with $m, n \ge 0$. Indeed, if $C > 0$, then $s\lambda^m > C$ bounds $m$, and then $\lambda^n$, so $n$, is determined. If $C < 0$, then $t\lambda^n > -C$ bounds $n$, and then $m$ is determined.

(U2) If $2^i\lambda^n = 2^{i'}\lambda^{n'}$ with $i, i', n, n' \ge 0$, then $i = i'$ and $n = n'$. Indeed, $\lambda$ is a unit of $\mathbb{Z}[\sqrt2]$ and $2$ is not, so $i = i'$, and then $\lambda^{n - n'} = 1$ gives $n = n'$. In particular $2^i\lambda^n \ne \lambda^m$ for $i \ge 1$.

We use these results of other sections by number.

- Definition 9.20.1, Lemma 9.20.2, parts 2 and 6, Corollary 9.20.18, Propositions 9.20.23 and 9.20.24, and the paragraph after the proof of Proposition 9.20.24.
- Lemma 9.21.1, Lemma 9.21.2, Propositions 9.21.13 and 9.21.14, Theorem 9.21.16, Lemma 9.21.24 and Corollary 9.21.27.
- (F1) to (F4) and the Convention of Section 9.22, Proposition 9.22.5, Proposition 9.22.7, Lemma 9.22.8, Theorem 9.22.17, Corollary 9.22.18, Proposition 9.22.20, Theorem 9.22.23, Example 9.22.29 and Remark 9.22.32.
- (K3) of Section 9.23, Lemma 9.23.19, Example 9.23.21 and Theorem 9.23.26.
- Theorems 4.2.8 (Hensel), 4.2.9 (Krasner) and 4.2.11, Lemma 3.57.1, Lemma 3.58.3, part 3, Proposition 3.23.20, and Volume 5, Corollary 4.5.6.
- For Part F: Lemmas 9.6.1, 9.8.2 and 9.8.14, Theorem 9.12.2, part 1, Lemma 9.11.2, part 2, Propositions 9.17.18 and 9.29.2, Theorem 9.18.1, Corollary 9.18.2, Lemma 9.18.10, part 2, Examples 9.19.7 and 9.19.14, Proposition 9.29.4, part 3, and Remark 9.29.9.

### Part A. The family of shifted bases and the shift isomorphism

**Proposition 9.30.1 (the shifted bases).** Let $\vartheta^\circ \in H$, and put $Y^\circ = u_1\vartheta^\circ$ and $\epsilon = Y^\circ - Y$.

1. $\vartheta^\circ$ satisfies Definition 9.20.1, part 1, if and only if $\epsilon \in \mathcal O_H$.
2. Let $\epsilon \in \mathcal O_H$. Then $\nu(Y^\circ - a) < 0$ for each $a \in K_0^{ac}$. So $Y^\circ$ is transcendental over $K_0$, and $\operatorname{dist}(Y^\circ, K_0) = 0$ is not attained. The sequence $(Y_{\le N})$ is a pCs in $K_0$ with the limit $Y^\circ$ and the values $\nu(Y^\circ - Y_{\le N}) = -\lambda^{N+1}$, and the approximation type of $Y^\circ$ over $K_0$ is transcendental.
3. Let $\epsilon \in \mathcal O_H$. Then Proposition 9.20.24 applies to $\vartheta^\circ$, with $K_0(\vartheta^\circ) = B^\circ$.
4. The automorphism $\psi$ of $H$ maps $K_0(Y + \epsilon)$ onto $K_0(Y + \psi(\epsilon))$, and $\psi(\epsilon) \in \mathcal O_H$. So the family of the fields $B^\circ$ is stable under $\psi$.

Status: a result of this project from the round 23 research notes, checked by the referee report on them. We apply its repair: $c'_N = u_1^{-1}Y_{\le N}$, with no constant term. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) We have $\vartheta^\circ - c'_N = u_1^{-1}(Y^\circ - Y_{\le N}) = u_1^{-1}(\Psi_N + \epsilon)$, so $\nu(\vartheta^\circ - c'_N) = -1 + \nu(\Psi_N + \epsilon)$. This equals $\gamma_N = -1 - \lambda^{N+1}$ if and only if $\nu(\Psi_N + \epsilon) = -\lambda^{N+1}$. If $\nu(\epsilon) \ge 0$, this holds for each $N$, since $\nu(\Psi_N) = -\lambda^{N+1} < 0$. If $\nu(\epsilon) < 0$, take $N$ with $-\lambda^{N+1} > \nu(\epsilon)$. Then $\nu(\Psi_N + \epsilon) = \nu(\epsilon) \ne -\lambda^{N+1}$.

(2) By part 1, $\vartheta^\circ$ satisfies Definition 9.20.1, part 1. Lemma 9.20.2, part 2, with $k_+ = k$, gives $\nu(\vartheta^\circ - c) < -1$ for each $c \in K_0^{ac}$. For $a \in K_0^{ac}$ put $c = u_1^{-1}a$. Then $\nu(Y^\circ - a) = 1 + \nu(\vartheta^\circ - c) < 0$. So $Y^\circ \notin K_0^{ac}$. The values $\nu(Y^\circ - Y_{\le N}) = \nu(\Psi_N + \epsilon) = -\lambda^{N+1}$ increase to $0$, so $\operatorname{dist}(Y^\circ, K_0) \ge 0$, and the bound $\nu(Y^\circ - a) < 0$ gives equality and shows that it is not attained. By Lemma 9.6.1, part 2, the type of $Y^\circ$ over $K_0$ is transcendental.

(3) Proposition 9.20.24 holds for each $\vartheta^\circ$ as in Definition 9.20.1, part 1, and $K_0(\vartheta^\circ) = K_0(u_1^{-1}Y^\circ) = B^\circ$.

(4) By Lemma 9.21.24 and Remark 9.22.32, $\psi(K_0) = K_0$ and $\psi(Y) = Y + e_1$. So $\psi(Y + \epsilon) = Y + e_1 + \psi(\epsilon)$, and $K_0(Y + e_1 + \psi(\epsilon)) = K_0(Y + \psi(\epsilon))$ since $e_1 \in K_0$. Remark 9.22.32 also gives $\psi(\mathcal O_H) = \mathcal O_H$. $\square$

**Theorem 9.30.2 (the shift isomorphism).** Let $\epsilon \in \mathcal O_H$ and $Y^\circ = Y + \epsilon$, and let $\Gamma$ be of odd index.

1. There is a unique field homomorphism $\iota_\Gamma \colon B_\Gamma \to B^\circ_\Gamma$ over $K_\Gamma$ with $\iota_\Gamma(Y) = Y^\circ$. It is an isomorphism, and it keeps $\nu$: $\nu(\iota_\Gamma(x)) = \nu(x)$ for each $x \in B_\Gamma$.
2. $\iota_\Gamma$ extends uniquely to a valued isomorphism $L_\Gamma \to L^\circ_\Gamma$, which we also call $\iota_\Gamma$. Each extension of $\iota_\Gamma$ to an isomorphism $L_\Gamma^{ac} \to (L^\circ_\Gamma)^{ac}$ keeps the unique extensions of $\nu$.
3. For $\Gamma \subseteq \Gamma'$ the map $\iota_{\Gamma'}$ restricts to $\iota_\Gamma$ on $L_\Gamma$. For $\Gamma = \Gamma_0$, the map $\iota = \iota_{\Gamma_0}$ is a valued isomorphism $L \to h(K_0(Y + \epsilon))$ over $K_0$ with $Y \mapsto Y + \epsilon$. So $h(K_0(Y + \epsilon))$ is isomorphic to $L$ as a valued field over $K_0$.

Status: a result of this project from the round 24 research notes, checked by the referee report on them. The referee report on the round 23 research notes gives the same argument. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By (F4) of Section 9.22, $(Y_{\le N})$ is a pCs in $K_\Gamma$ of transcendental type with no limit in $K_\Gamma$, and $Y$ is a limit. By Proposition 9.30.1, part 2, $Y^\circ$ is also a limit. By (K3) of Section 9.23 [Kap42, Theorem 2], $Y \mapsto Y^\circ$ gives a valued isomorphism $K_\Gamma(Y) \to K_\Gamma(Y^\circ)$ over $K_\Gamma$. A homomorphism over $K_\Gamma$ is fixed by its value at $Y$, so it is unique.

(2) By Theorem 4.2.11, part 1, a valued isomorphism extends uniquely to a valued isomorphism of the henselizations. Here $L_\Gamma$ and $L^\circ_\Gamma$ are the henselizations of $B_\Gamma$ and $B^\circ_\Gamma$ inside $H_\Gamma$. The fields $L_\Gamma$ and $L^\circ_\Gamma$ are henselian, so the valuation of each has a unique extension to its algebraic closure (Theorem 4.2.11, part 4). If $j$ extends $\iota_\Gamma$, then $\nu \circ j$ is an extension of the valuation of $L_\Gamma$, so it is $\nu$.

(3) Both maps are homomorphisms over $K_\Gamma$ on $B_\Gamma$ with $Y \mapsto Y^\circ$, so they agree on $B_\Gamma$ by part 1, and on $L_\Gamma$ by the uniqueness in part 2. The rest is parts 1 and 2 for $\Gamma = \Gamma_0$. $\square$

The isomorphism need not be the identity on $L$, even when $h(B^\circ) = L$.

**Example 9.30.3 (a nontrivial automorphism of $L$).** Let $\epsilon = Y^{-1}$. Then $\nu(\epsilon) = \lambda > 0$, $Y^\circ = Y + Y^{-1}$, and $[B : B^\circ] = 2$, since $Y$ is a root of $X^2 + Y^\circ X + 1 \in B^\circ[X]$. The other root is $Y^{-1}$. We have $\nu(Y - Y^{-1}) = -\lambda < \lambda = \nu(Y - Y^\circ)$, and the polynomial is separable, since its derivative is $Y^\circ \ne 0$. So Krasner's lemma (Theorem 4.2.9) over the henselian field $h(B^\circ)$ gives $Y \in h(B^\circ)$, and $h(B^\circ) = L$. Then $\iota$ is a valued automorphism of $L$ over $K_0$ with $\iota(Y) = Y + Y^{-1} \ne Y$.

Status: a result of this project from the round 24 research notes, checked by the referee report on them. The proof in this section has not had an outside reading.

This statement is not in Lean.

**Remark 9.30.4 (the two hypotheses on $\epsilon$).**

1. The condition $\nu(\epsilon) \ge 0$ is needed. For $\epsilon = u_1^{-1}$ we have $\nu(Y + \epsilon - Y_{\le N}) = -1$ for each $N$, so $Y + \epsilon$ is not a limit of $(Y_{\le N})$, and Proposition 9.30.1, part 1, fails.
2. As subfields of $H$, $h(B^\circ)$ and $L$ can be different. The paragraph after the proof of Proposition 9.20.24 gives an element of $u_1k[[u_1]]$ that is transcendental over a field of finite transcendence degree over $k$; apply it to $B$. For such an $\epsilon$, $h(B^\circ) = L$ would give $Y^\circ \in L$, so $\epsilon = Y^\circ - Y \in L$ would be algebraic over $B$. So $h(B^\circ) \ne L$, but the two fields are isomorphic by Theorem 9.30.2. For $\epsilon = T(Y) - Y$ with $T \in K_0(X)$, Theorem 9.30.14 gives $h(B^\circ) = L$.

Status: a remark of this project from the round 24 research notes, checked by the referee report on them. We apply its repair: part 2 cites the paragraph after Proposition 9.20.24 for the transcendental element. The proof in this section has not had an outside reading.

This statement is not in Lean.

**Proposition 9.30.5 (transfer of the Artin-Schreier data).** Let $\epsilon \in \mathcal O_H$, let $\Gamma$ be of odd index, and let $\iota = \iota_\Gamma$. For $c \in B_\Gamma$ let $y \in \mathbb{M}$ be a root of $\varphi(X) = c$, and let $y^\circ \in \mathbb{M}$ be a root of $\varphi(X) = \iota(c)$ (Lemma 9.21.1).

1. $c \in \varphi(H_\Gamma)$ if and only if $L_\Gamma(y)/L_\Gamma$ is immediate. This includes the trivial case $y \in L_\Gamma$.
2. $\iota(c) \in \varphi(H_\Gamma)$ if and only if $L^\circ_\Gamma(y^\circ)/L^\circ_\Gamma$ is immediate.
3. $c \in \varphi(H_\Gamma)$ if and only if $\iota(c) \in \varphi(H_\Gamma)$.
4. $c \in \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$ if and only if $\iota(c) \in \varphi(B^\circ_\Gamma) + \mathcal O_{B^\circ_\Gamma}$, and $c \in \varphi(L_\Gamma)$ if and only if $\iota(c) \in \varphi(L^\circ_\Gamma)$.
5. Propositions 9.21.13 and 9.21.14 hold with $L^\circ_\Gamma$ in place of $L_\Gamma$.

So $\iota$ induces an isomorphism $D_\Gamma(B) \to D_\Gamma(B^\circ)$ of $\mathbb{F}_2$-vector spaces.

Status: a result of this project from the round 24 research notes, checked by the referee report on them. We apply its note: the proof of Proposition 9.21.14 uses only $L_\Gamma \subseteq H_\Gamma$, Lemma 9.21.1 and $\operatorname{dist}(y, L_\Gamma) = 0$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (5) Let $L^\circ_\Gamma(y^\circ)/L^\circ_\Gamma$ be an immediate Artin-Schreier extension with $\varphi(y^\circ) = c^\circ \in L^\circ_\Gamma$. Extend $\iota^{-1}$ to an isomorphism $j \colon L^\circ_\Gamma(y^\circ) \to L_\Gamma(y)$ with $\varphi(y) = \iota^{-1}(c^\circ)$. It keeps $\nu$ by Theorem 9.30.2, part 2. So $L_\Gamma(y)/L_\Gamma$ is an immediate Artin-Schreier extension, and $\operatorname{dist}(y, L_\Gamma) = 0$ by Proposition 9.21.13. Since $\nu(y^\circ - e) = \nu(y - j(e))$ for $e \in L^\circ_\Gamma$, also $\operatorname{dist}(y^\circ, L^\circ_\Gamma) = 0$. This is Proposition 9.21.13 for $L^\circ_\Gamma$. The proof of Proposition 9.21.14 uses only that the base field lies in $H_\Gamma$, Lemma 9.21.1, and $\operatorname{dist} = 0$. All three hold for $L^\circ_\Gamma$, so $y^\circ \in H_\Gamma$.

(1) If $c \in \varphi(H_\Gamma)$, both roots $y$ and $y + 1$ lie in $H_\Gamma$, so $L_\Gamma(y) \subseteq H_\Gamma$, and it is immediate over $L_\Gamma$ by (F1). Conversely, if $y \in L_\Gamma$, then $y \in H_\Gamma$ by (F2). If $L_\Gamma(y)/L_\Gamma$ is immediate of degree $2$, then $y \in H_\Gamma$ by Proposition 9.21.14. In both cases $c = \varphi(y) \in \varphi(H_\Gamma)$.

(2) The same proof, with part 5 in place of Proposition 9.21.14.

(3) Extend $\iota$ to an isomorphism $L_\Gamma(y) \to L^\circ_\Gamma(y^\circ)$ with $y \mapsto y^\circ$. It keeps $\nu$ (Theorem 9.30.2, part 2), so it maps $L_\Gamma$ onto $L^\circ_\Gamma$, and one extension is immediate if and only if the other is. Parts 1 and 2 give the claim.

(4) $\iota$ is a valued isomorphism $B_\Gamma \to B^\circ_\Gamma$ and $L_\Gamma \to L^\circ_\Gamma$, and it commutes with $\varphi$. So it maps $\varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$ onto $\varphi(B^\circ_\Gamma) + \mathcal O_{B^\circ_\Gamma}$, and $\varphi(L_\Gamma)$ onto $\varphi(L^\circ_\Gamma)$.

The last claim follows from parts 3 and 4. $\square$

**Corollary 9.30.6 (the analogue of Proposition 9.22.7, parts 5 and 6).** Let $\epsilon \in \mathcal O_H$.

1. For each $\Gamma$ of odd index, $L^\circ_\Gamma$ has an immediate Artin-Schreier extension if and only if $D_\Gamma(B^\circ) \ne 0$.
2. $h(B^\circ)$ is algebraically maximal if and only if $\varphi(H_\Gamma) \cap B^\circ_\Gamma = \varphi(B^\circ_\Gamma) + \mathcal O_{B^\circ_\Gamma}$ for each $\Gamma$ of odd index.
3. $h(B^\circ)$ is algebraically maximal if and only if $L$ is algebraically maximal.

Status: a result of this project from the round 24 research notes, checked by the referee report on them. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) $L^\circ_\Gamma$ has an immediate Artin-Schreier extension if and only if $L_\Gamma$ has one, by Theorem 9.30.2, part 2. By Proposition 9.22.7, part 5, this holds if and only if $D_\Gamma(B) \ne 0$, and by Proposition 9.30.5 if and only if $D_\Gamma(B^\circ) \ne 0$.

(3) Algebraic maximality is a property of the valued field, and $h(B^\circ)$ is isomorphic to $L$ as a valued field (Theorem 9.30.2, part 3).

(2) By part 3 and Proposition 9.22.7, part 6, $h(B^\circ)$ is algebraically maximal if and only if $D_\Gamma(B) = 0$ for each $\Gamma$, and by Proposition 9.30.5 if and only if $D_\Gamma(B^\circ) = 0$ for each $\Gamma$. $\square$

**Corollary 9.30.7 (regime (A) is one question for the whole family).** Let $k$ be an algebraically closed field of characteristic $2$.

1. For each $\epsilon \in \mathcal O_H$ these statements are equivalent: regime (A) is not empty for $\vartheta^\circ = u_1^{-1}(Y + \epsilon)$; regime (A) is not empty for $\vartheta$; $L$ is not algebraically maximal. For $k = \overline{\mathbb{F}}_2$ they are equivalent to a yes to Question 9.20.33, and to a no to Question 9.21.28.
2. If $L$ is algebraically maximal, then every datum of Test 2 type, for every $\vartheta^\circ$, lies in cell 3, and M holds for its field.
3. If $L$ is not algebraically maximal, then regime (A) is not empty for every $\vartheta^\circ$ as in Definition 9.20.1, part 1.

Status: a result of this project from the round 24 research notes, checked by the referee report on them. We apply its repair: Questions 9.20.33 and 9.21.28 are posed for $k = \overline{\mathbb{F}}_2$, so part 1 names them only for this $k$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By Proposition 9.30.1, part 3, and Proposition 9.20.24, regime (A) for $\vartheta^\circ$ is not empty if and only if there is $\beta \in (B^\circ)^{ac}$ such that $\nu(\beta - h(B^\circ))$ is bounded above and has no largest element. This condition uses only the valued field $h(B^\circ)$ and the unique extension of its valuation to the algebraic closure. By Theorem 9.30.2, parts 2 and 3, an extension of $\iota^{-1}$ to the algebraic closures maps such a $\beta$ to an element $\beta'$ of $B^{ac}$ with the same property over $L$, and conversely. So regime (A) for $\vartheta^\circ$ is not empty if and only if regime (A) for $\vartheta$ is not empty. By Theorem 9.21.16, items 1 and 7, this holds if and only if $L$ is not algebraically maximal. For $k = \overline{\mathbb{F}}_2$, Question 9.20.33 asks for condition 3 of Proposition 9.20.24 with $\vartheta^\circ = \vartheta$, which is equivalent to condition 1, and Question 9.21.28 asks for item 6 of Theorem 9.21.16.

(2) By Corollary 9.30.6, part 3, $h(B^\circ)$ is algebraically maximal for each $\epsilon$. Proposition 9.20.23, part 4, gives the claim.

(3) This is part 1, together with Proposition 9.30.1, part 1. $\square$

The fields $F$ of the data with different $\vartheta^\circ$ need not be isomorphic. Corollary 9.30.7 transfers only the question whether regime (A) is empty. Section 9.31 answers it: $L$ is algebraically maximal for every algebraically closed $k$ (Corollary 9.31.7), so regime (A) is empty for every $\vartheta^\circ$ (Corollary 9.31.8, part 1).

**Corollary 9.30.8 (transfer of the removal results).** Let $\epsilon \in \mathcal O_H$, let $\Gamma$ be of odd index, and let $c(X) \in K_\Gamma(X)$ have no pole at $Y$. Then $c(Y) \in \varphi(H_\Gamma)$ if and only if $c(Y^\circ) \in \varphi(H_\Gamma)$, and $c(Y) \in \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$ if and only if $c(Y^\circ) \in \varphi(B^\circ_\Gamma) + \mathcal O_{B^\circ_\Gamma}$. So each result of the form "if $c(Y) \in \varphi(H_\Gamma)$, then $c(Y) \in \varphi(B_\Gamma) + \mathcal O_{B_\Gamma}$" for a class of $c(X)$ defined by conditions on the coefficients holds with $Y^\circ$ in place of $Y$. This applies to Theorem 9.23.26, Theorem 9.22.17, Corollary 9.22.18, Proposition 9.22.20 and Theorem 9.22.23, and to Corollary 9.31.3 and Theorem 9.31.6.

Status: a result of this project from the round 24 research notes, checked by the referee report on them, which notes that the hypotheses of the cited results are conditions on the coefficients. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* $\iota_\Gamma(c(Y)) = c(Y^\circ)$, and Proposition 9.30.5, parts 3 and 4, give the claims. $\square$

So Corollary 9.30.8 gives a second proof that the elements of Theorems 9.30.17 and 9.30.18, parts 1 and 2, below give no defect. A linear element $\mu Y^\circ + p'$ lies in the $1$-chain, so Theorem 9.22.17 applies with $k' = 1$. The element $p' + q'/(Y^\circ + b)$ is a pole chain with $S = 0$ and $e' = 1$ (Theorem 9.22.23). A quadratic in a linear element is a quadratic in $Y^\circ$ (Corollary 9.22.18(b)). For $T = p' + q'/(Y^\circ + b)$ we have
$$dT^2 + \beta T + \gamma = (dp'^2 + \beta p' + \gamma) + \frac{\beta q'}{Y^\circ + b} + \frac{dq'^2}{(Y^\circ + b)^2},$$
a pole chain with $S = 1$ and $e' = 1$. The direct proofs below give more: when $c \in \varphi(H_\Gamma)$, the negative part of $c$, after the removal of an element of $\varphi(B^\circ_\Gamma)$, is finite.

**Lemma 9.30.9 (perturbations keep the value).** Let $\epsilon \in \mathcal O_H$, let $\Gamma$ be of odd index, and let $f \in K_\Gamma(X)$ be nonzero. Then $\nu(f(Y^\circ)) = \nu(f(Y))$ and $\nu(f(Y^\circ) - f(Y)) > \nu(f(Y))$.

Status: a result of this project from the round 24 research notes, checked by the referee report on them. We apply its repair: the proof goes through Lemma 9.23.19. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Write $f = P/Q$ with $P, Q \in K_\Gamma[X]$. Then $P(Y + \epsilon) - P(Y) = \sum_{l \ge 1}P^{[l]}(Y)\epsilon^l$, a finite sum. By Lemma 9.23.19, $\nu(P^{[l]}(Y)) > \nu(P(Y))$ for each $l \ge 1$ with $P^{[l]} \ne 0$, and $\nu(\epsilon^l) \ge 0$. So $P(Y^\circ) = P(Y)(1 + \delta_P)$ with $\nu(\delta_P) > 0$. In the same way $Q(Y^\circ) = Q(Y)(1 + \delta_Q)$ with $\nu(\delta_Q) > 0$. Then $f(Y^\circ) = f(Y)(1 + \delta_P)/(1 + \delta_Q)$, and $(1 + \delta_P)/(1 + \delta_Q) - 1$ has a positive value. $\square$

The difference $f(Y^\circ) - f(Y)$ can have a negative value. For $f = \varphi(e_3X)$ it is $\varphi(e_3\epsilon)$, which has the value $-2\lambda^3$ when $\nu(\epsilon) = 0$.

### Part B. Criteria for a defect over a shifted base

**Lemma 9.30.10 (the root criterion).** Let $\epsilon \in \mathcal O_H$, let $c \in B^\circ \cap \varphi(H)$, and let $y \in H$ with $\varphi(y) = c$. These statements are equivalent.

- (a) $y \notin h(B^\circ)$.
- (b) $\nu(y - e) < 0$ for each $e \in B^\circ$.
- (c) $y_- \notin (B^\circ)_- = \{e_- : e \in B^\circ\}$.
- (d) $\nu(y + 1 - e) = \nu(y - e)$ for each $e \in B^\circ$.
- (e) $c \notin \varphi(B^\circ) + \mathcal O_{B^\circ}$.

Status: a result of this project from the round 23 research notes, checked by the referee report on them. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (a) implies (b). Let $\nu(y - e) \ge 0$ for some $e \in B^\circ$. Then $o = \varphi(y - e) = c - \varphi(e)$ lies in $\mathcal O_{B^\circ}$. The reduction of $X^2 + X - o$ has two simple roots in $k$, so both roots of $X^2 + X - o$ lie in $h(B^\circ)$ by Hensel's lemma (Theorem 4.2.8). One of them is $y - e$, so $y \in h(B^\circ)$.

(b) implies (a). The rank is one, so $h(B^\circ)$ lies in the closure of $B^\circ$ (Theorem 4.2.11, part 3). If $y \in h(B^\circ)$, there is $e \in B^\circ$ with $\nu(y - e) \ge 0$.

(b) is equivalent to (c), since $\nu(y - e) \ge 0$ holds if and only if $y_- = e_-$.

(b) implies (d), since $\nu(1) = 0 > \nu(y - e)$. Conversely, let $\nu(y - e) \ge 0$ for some $e \in B^\circ$, and let $r \in k$ be the coefficient of $y - e$ at $0$. Then $e' = e + r \in B^\circ$ has $\nu(y - e') > 0$ and $\nu(y + 1 - e') = 0$, so (d) fails.

(b) is equivalent to (e). If $\nu(y - e) \ge 0$, then $c = \varphi(e) + \varphi(y - e)$ with $\varphi(y - e) \in \mathcal O_{B^\circ}$. If $c = \varphi(e) + o$ with $o \in \mathcal O_{B^\circ}$, then $\varphi(y - e) = o$, and $\nu(y - e) < 0$ would give $\nu(o) = 2\nu(y - e) < 0$. $\square$

**Lemma 9.30.11 (the sandwich).** Let $K_0 \subseteq E \subseteq H$ be a field, let $e \in E$ with $e - Y \in \mathcal O_H$, and put $B^\circ = K_0(e)$. Assume that $E$ is separable algebraic over $B^\circ$, and let $E' \subseteq H$ be a proper separable algebraic extension of $h(E)$. Then $E'$ is a proper immediate separable algebraic extension of $h(B^\circ)$, and regime (A) is not empty for $\vartheta^\circ = u_1^{-1}e$.

Status: a result of this project from the round 23 research notes, checked by the referee report on them. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The field $h(E)$ is henselian and contains $B^\circ$, so $h(B^\circ) \subseteq h(E)$. Then $E' \supsetneq h(E) \supseteq h(B^\circ)$, and $E'$ is separable algebraic over $h(B^\circ)$, since $h(E)/E$, $E/B^\circ$ and $E'/h(E)$ are separable algebraic. The field $E'$ lies in $H$, so it has the value group $\Gamma_0$ and the residue field $k$ by (F1) of Section 9.21, and it is immediate over $h(B^\circ)$. By Proposition 9.30.1, part 1, $\vartheta^\circ$ satisfies Definition 9.20.1, part 1, and $K_0(\vartheta^\circ) = B^\circ$. The last sentence of Proposition 9.20.24 gives the claim. $\square$

We say that $\zeta \in H$ is *of type (Z0)* if $\zeta_-$ has infinite support and has only finitely many support points below each $\gamma < 0$.

**Corollary 9.30.12 (a criterion with an element of type (Z0)).** Let $\zeta \in H$ be of type (Z0), and let $T \in K_0(X)$ with $T(\varphi(\zeta)) - Y \in \mathcal O_H$. Assume that $K_0(\varphi(\zeta))$ is separable over $K_0(T(\varphi(\zeta)))$. Then regime (A) is not empty for $\vartheta^\circ = u_1^{-1}T(\varphi(\zeta))$.

Status: a result of this project from the round 23 research notes, checked by the referee report on them. We apply its repairs: (a) the proof shows that the pCs of the partial sums of $\zeta$ is of transcendental type and that $\zeta$ is transcendental, through (F3), Volume 5, Corollary 4.5.6, and Lemma 3.58.3, part 3; (b) it passes to a subsequence with strictly increasing values. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Put $E = K_0(\varphi(\zeta))$ and $e = T(\varphi(\zeta))$. For $n \ge 1$ let $d_n$ be the sum of the terms of $\zeta$ with exponents below $-1/n$. By (Z0) it is a finite sum, so $d_n \in K_0$. The value $\nu(\zeta - d_n)$ is the least support point of $\zeta_-$ that is at least $-1/n$. These values increase weakly to $0$, and they take infinitely many values, since $\zeta_-$ has infinite support. Pass to a subsequence along which they increase strictly. It is a pCs in $K_0$ with the limit $\zeta$.

Let $z$ lie in the closure of $K_0$. By (F3), $z_-$ has finite support. If $\nu(\zeta - z) \ge 0$, then $\zeta_- = z_-$, which is false. So $\operatorname{dist}(\zeta, K_0) = 0$, and the pCs has no limit in $h(K_0)$, which lies in the closure of $K_0$. As in (F4), Volume 5, Corollary 4.5.6, shows that the pCs is of transcendental type over $h(K_0)$, so over $K_0$. By Lemma 3.58.3, part 3, $\zeta$ is transcendental over $K_0$.

Now apply Proposition 3.23.20 with the base $K_0$, the element $\zeta$, $\varphi = X^2 - X$ and $\delta = 0$, as in step (3) of the proof of Proposition 9.22.5. It gives $\nu(\zeta - c) < 0$ for each $c \in E$. Since $h(E)$ lies in the closure of $E$, also $\nu(\zeta - c) < 0$ for each $c \in h(E)$. So $\zeta \notin h(E)$, and $E' = h(E)(\zeta)$ is an extension of $h(E)$ of degree $2$, separable and inside $H$. By hypothesis $e - Y \in \mathcal O_H$, and $E$ is separable algebraic over $K_0(e)$, since $E$ is algebraic over $K_0(e)$ ($\varphi(\zeta)$ is a root of $T(X) - e$) and separable by hypothesis. Lemma 9.30.11 gives the claim. $\square$

**Lemma 9.30.13 (finite negative parts).** Let $\epsilon \in \mathcal O_H$, and let $\Gamma$ be of odd index.

1. If $c \in B^\circ_\Gamma \cap \varphi(H_\Gamma)$ and $c_-$ is finite, then $c \in \varphi(B^\circ_\Gamma) + \mathcal O_{B^\circ_\Gamma}$.
2. If $\zeta \in H_\Gamma$ and $\varphi(\zeta)_-$ is finite, then $\zeta_-$ is finite.

Status: a result of this project from the round 23 research notes, checked by the referee report on them. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) $S_g(c_-) = S_g(c) = 0$ for each odd point $g$, by Proposition 9.22.7, part 4. So $c_- \in \mathcal F_\Gamma$ lies in the kernel of $S$, and Lemma 9.22.8 gives $f \in \mathcal F_\Gamma$ with $c_- = \varphi(f)$. Then $c - \varphi(f) = c - c_-$ has no negative exponents, and it lies in $B^\circ_\Gamma$, since $f \in K_\Gamma$. So $c - \varphi(f) \in \mathcal O_{B^\circ_\Gamma}$.

(2) By Proposition 9.22.7, part 2, $\varphi(\zeta_-) = \varphi(\zeta)_-$, which lies in $\mathcal F_\Gamma$. It lies in $\varphi(H_\Gamma)$, so in the kernel of $S$, and Lemma 9.22.8 gives $f \in \mathcal F_\Gamma$ with $\varphi(\zeta_-) = \varphi(f)$. Then $\zeta_- - f \in \{0, 1\}$. It has only negative exponents, so it is $0$, and $\zeta_- = f$ is finite. $\square$

### Part C. Absorption of rational and Artin-Schreier perturbations

**Theorem 9.30.14 (rational reparametrizations are absorbed).** Let $T \in K_0(X)$ be nonconstant with $T(Y) - Y \in \mathcal O_H$, and put $Y^\circ = T(Y)$. Then $h(K_0(Y^\circ)) = L$ as subfields of $H$.

Status: a result of this project from the round 23 research notes, checked by the referee report on them. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Put $g = T - X$ and $\epsilon = g(Y)$. If $g$ is constant, then $B^\circ = B$. Let $g$ be nonconstant, and put $\gamma = \nu(g(Y)) \ge 0$. Let $a_j \in K_0^{ac}$ be the zeros and poles of $g$, with the multiplicities $m_j \in \mathbb{Z}$, and put $\delta_0 = \min_j(-\nu(Y - a_j))$. By Proposition 9.30.1, part 2, with $\epsilon = 0$, $\delta_0 > 0$.

Write $T = P/Q$ with coprime $P, Q \in K_0[X]$. Then $Y$ is a root of $P(X) - Y^\circ Q(X) \in B^\circ[X]$, which is not zero since $Y^\circ \notin K_0$. Its derivative at $Y$ is $Q(Y)T'(Y)$, and $T' = 1 + g'$. By Lemma 9.23.19, $\nu(g'(Y)) > \nu(g(Y)) \ge 0$ when $g' \ne 0$. So $T'(Y) \ne 0$, $Y$ is a simple root, and $Y$ is separable over $B^\circ$.

Let $Y' \ne Y$ be a conjugate of $Y$ over $h(B^\circ)$, with the unique extension of $\nu$. An isomorphism over $h(B^\circ)$ maps $Y$ to $Y'$ and fixes $Y^\circ$, so $T(Y') = T(Y)$, and $g(Y') - g(Y) = Y - Y'$. Suppose that $\nu(Y' - Y) \ge \gamma$. Put $\eta_j = (Y' - Y)/(Y - a_j)$. Then $\nu(\eta_j) \ge \nu(Y' - Y) + \delta_0 > 0$, and
$$\frac{g(Y')}{g(Y)} = \prod_j(1 + \eta_j)^{m_j}$$
gives $\nu(g(Y') - g(Y)) \ge \gamma + \nu(Y' - Y) + \delta_0 > \nu(Y' - Y)$. This contradicts $g(Y') - g(Y) = Y - Y' \ne 0$. So $\nu(Y' - Y) < \gamma = \nu(Y^\circ - Y)$ for each conjugate $Y' \ne Y$. Krasner's lemma (Theorem 4.2.9), with $Y^\circ \in h(B^\circ)$, gives $Y \in h(B^\circ)$. So $L \subseteq h(B^\circ)$. Conversely $B^\circ \subseteq B$ gives $h(B^\circ) \subseteq L$. $\square$

**Lemma 9.30.15 (Artin-Schreier perturbations are absorbed).** Let $\epsilon \in \mathfrak m_H$ with $\varphi(\epsilon) = b(Y)$ for some $b \in K_0(X)$, and assume $\nu(b(Y)) > 0$. Then $h(K_0(Y + \epsilon)) = L$ as subfields of $H$, and $\epsilon \in L$.

Status: a result of this project from the round 23 research notes, checked by the referee report on them. We apply its repair: the research notes state this as part of a heuristic, and the report promotes the checked case to a lemma and adds the separability step. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* If $b(Y) = 0$, then $\epsilon = 0$. Let $b(Y) \ne 0$. Then $\nu(\epsilon) = \nu(\varphi(\epsilon)) = \nu(b(Y)) > 0$. Write $b = P_b/Q$ with $P_b, Q \in K_0[X]$, and put
$$P(X) = Q(X)\bigl(X^2 + X + \varphi(Y^\circ)\bigr) + P_b(X) \in B^\circ[X].$$
Since $\varphi(Y^\circ + X) = X^2 + X + \varphi(Y^\circ)$ and $\varphi(Y^\circ + Y) = \varphi(\epsilon) = b(Y)$, we get $P(Y) = Q(Y)b(Y) + P_b(Y) = 0$. $P$ is not zero: otherwise $\varphi(Y^\circ) = (P_b - Q(X^2 + X))/Q$ would lie in $K_0$, but $Y^\circ$ is transcendental over $K_0$. A direct computation gives $P'(Y) = Q(Y)(1 + b'(Y))$, and $\nu(b'(Y)) > \nu(b(Y)) > 0$ by Lemma 9.23.19 when $b' \ne 0$. So $Y$ is a simple root of $P$ and separable over $B^\circ$.

Let $Y' \ne Y$ be a conjugate of $Y$ over $h(B^\circ)$, and let $\tau$ be an isomorphism over $h(B^\circ)$ with $\tau(Y) = Y'$. Then $\tau(\epsilon) = Y^\circ - Y'$ and $\varphi(\tau(\epsilon)) = b(Y')$. So $\varphi(Y - Y') = \varphi(\tau(\epsilon) - \epsilon) = b(Y') - b(Y)$. If $b$ is constant, this is $0$, so $Y - Y' = 1$ and $\nu(Y - Y') = 0$. Let $b$ be nonconstant, and suppose that $\nu(Y - Y') > 0$. Then $\nu(\varphi(Y - Y')) = \nu(Y - Y')$. The computation in the proof of Theorem 9.30.14, with $b$ in place of $g$ and $\gamma = \nu(b(Y)) > 0$, gives $\nu(b(Y') - b(Y)) > \nu(Y' - Y)$, a contradiction. So $\nu(Y - Y') \le 0 < \nu(\epsilon) = \nu(Y - Y^\circ)$ for each conjugate $Y' \ne Y$. Krasner's lemma gives $Y \in h(B^\circ)$, so $L \subseteq h(B^\circ)$.

Conversely, the reduction of $X^2 + X - b(Y)$ is $X^2 + X$, with the simple root $0$. Hensel's lemma gives a root of value $> 0$ in $L$. The roots are $\epsilon$ and $\epsilon + 1$, and only $\epsilon$ has a positive value. So $\epsilon \in L$, $Y^\circ \in L$ and $h(B^\circ) \subseteq L$. $\square$

For a general $\epsilon$ that is algebraic over $B$, the equality $h(B^\circ) = L$ of subfields is not proved. The isomorphism of Theorem 9.30.2 holds for every $\epsilon$, and it is enough for regime (A).

**Remark 9.30.16 (odd degree over the shifted base).** Let $\epsilon \in \mathcal O_H$, let $R \in K_0(X)$ have odd degree $d$, and put $c = R(Y^\circ)$. Then $[B^\circ : K_0(c)] = d$, and this extension is separable, since its inseparable degree is a power of $2$ that divides $d$. Put $m = [h(B^\circ) : h(K_0(c))] \le d$. Let $c \in \varphi(H)$ with a root $y$ of type (Z0). As in the proof of Corollary 9.30.12, $y \notin h(K_0(c))$ and $[h(K_0(c))(y) : h(K_0(c))] = 2$. If $y \in h(B^\circ)$, the tower $h(K_0(c)) \subset h(K_0(c))(y) \subseteq h(B^\circ)$ gives $2 \mid m$. So if $m$ is odd, then $y \notin h(B^\circ)$, the extension $h(B^\circ)(y)$ is a proper immediate separable algebraic extension of $h(B^\circ)$, and regime (A) is not empty for $u_1^{-1}Y^\circ$. By Corollary 9.31.8 the remark has no instance.

Status: a remark of this project from the round 23 research notes, checked by the referee report on them. We apply its repair: we delete a clause of the research notes that gave an equivalent form; it is not proved, and it is not needed. The proof in this section has not had an outside reading.

This statement is not in Lean.

### Part D. Möbius images and quadratics

**Theorem 9.30.17 (Möbius images).** Let $\epsilon \in \mathcal O_H$, let $\Gamma$ be of odd index, let $r \in K_\Gamma$, and let $T$ be a Möbius image of $Y^\circ$ over $K_\Gamma$. Put $c = r + T \in B^\circ_\Gamma$. Put $\theta = \nu(\mu)$ if $T = \mu Y^\circ + p'$, and $\theta = \nu(q') - 2\nu(Y + b)$ if $T = p' + q'/(Y^\circ + b)$.

1. If $\theta \le 0$, then $c \notin \varphi(H_\Gamma)$.
2. If $\theta > 0$, then $c_-$ is finite, and $c \in \varphi(H_\Gamma)$ implies $c \in \varphi(B^\circ_\Gamma) + \mathcal O_{B^\circ_\Gamma}$.

Status: a result of this project from the round 23 research notes, checked by the referee report on them. We apply its repair: for $\theta = 0$ the collisions with the finite set $Q$ are excluded by the unit argument (U2). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* We may take $r = 0$, since $r$ can be added to $p'$.

Step 1 (the shape below $\theta$). We show: there are $N \ge 0$, $\alpha_0 \in k^\times$ and a finite set $Q$ such that the support of $c$ below $\theta$ is contained in $P \cup Q$ with $P = \{\theta - \lambda^n : n > N\}$, and the coefficient of $c$ at $\theta - \lambda^n$ is $\alpha_0$ for almost all $n > N$.

Linear case, $T = \mu Y^\circ + p'$. Put $N = 0$ and $\alpha_0 = \operatorname{lc}(\mu)$. We have $T = \mu Y + \mu\epsilon + p'$, and $\nu(\mu\epsilon) \ge \theta$. The term $\mu e_n$ has the support $\{h - \lambda^n : h \in \operatorname{supp}(\mu)\}$. A point $h - \lambda^n$ with $h > \theta$ lies below $\theta$ only if $h < \theta + \lambda$, and by (F3) there are finitely many such $h$. Each of them gives finitely many $n$. So $\mu Y$ has below $\theta$ the points $\theta - \lambda^n$ with the coefficient $\alpha_0$, up to finitely many changes, and finitely many other points. By (F3), $p'$ has finitely many points below $\theta$.

Pole case, $T = p' + q'/(Y^\circ + b)$. Put $D_0 = Y + b$ and $\delta = -\nu(D_0)$. By Proposition 9.30.1, part 2, $\delta > 0$, and $\nu(Y^\circ + b) = \nu(D_0)$ since $\nu(\epsilon) \ge 0$. So $\theta = \nu(q') + 2\delta$, and
$$\frac{q'}{Y^\circ + b} - \frac{q'}{D_0} = \frac{q'\epsilon}{D_0(Y^\circ + b)}$$
has a value $\ge \theta$. Choose $N$ with $2\lambda^{N+1} < \delta$, and put $m = b + Y_{\le N} \in K_\Gamma$. Then $D_0 = m + \Psi_N$, $\nu(m) = -\delta$, and
$$\frac{q'}{D_0} = \frac{q'}{m}\sum_{j \ge 0}\Bigl(\frac{\Psi_N}{m}\Bigr)^j.$$
The term $j$ has the value $\nu(q') + \delta + j(\delta - \lambda^{N+1})$. For $j \ge 2$ this is $> \theta$, since $2\lambda^{N+1} < \delta$. The term $j = 0$ lies in $K_\Gamma$. The term $j = 1$ is $(q'/m^2)\Psi_N$ with $q'/m^2 \in K_\Gamma$ of value $\theta$. As in the linear case, with $\alpha_0 = \operatorname{lc}(q'/m^2)$, it has the required shape below $\theta$.

Step 2 (an infinite set of odd test points). Since $\lambda^n \equiv 1 + n\sqrt2$ modulo $2\Gamma_0 \subseteq 2\Gamma$, the points $\theta - \lambda^n$ lie in two classes modulo $2\Gamma$, one for even $n$ and one for odd $n$. These classes differ by the class of $\sqrt2$, which is not in $2\Gamma$, since $2\Gamma \cap \Gamma_0 = 2\Gamma_0$. So at most one of them is $2\Gamma$. Let $I$ be the infinite set of $n > N$ with $g_n = \theta - \lambda^n$ in an odd class.

Step 3 ($\theta < 0$). For $n \in I$ we have $g_n < \theta < 0$, and $S_{g_n}(c) = \sum_i(c_{2^ig_n})^{1/2^i}$. All points $2^ig_n$ lie below $\theta$. The support of $c$ below $\theta$ has a least element, since $P$ is bounded below by $\theta - \lambda$ and $Q$ is finite. Since $2^ig_n < 2^i\theta$, the index $i$ is bounded independently of $n$. A collision $2^ig_n = \theta - \lambda^m \in P$ with $i \ge 1$ means $2^i\lambda^n - \lambda^m = (2^i - 1)\theta$, a nonzero number. By (U1), each $i$ gives finitely many $n$. A collision $2^ig_n = q \in Q$ fixes $n$ for each $i$. So for almost all $n \in I$, the only term of $S_{g_n}(c)$ is the term $i = 0$, and $S_{g_n}(c) = \alpha_0 \ne 0$. By Proposition 9.22.7, part 4, $c \notin \varphi(H_\Gamma)$.

Step 4 ($\theta = 0$). Now $g_n = -\lambda^n$ for $n \in I$. A collision $2^ig_n = -\lambda^m$ with $i \ge 1$ is impossible by (U2). A point $q \in Q$ is equal to $-2^i\lambda^n$ for at most one pair $(i, n)$, by (U2). So for almost all $n \in I$ again $S_{g_n}(c) = \alpha_0 \ne 0$, and $c \notin \varphi(H_\Gamma)$.

Step 5 ($\theta > 0$). The point $\theta - \lambda^n$ is negative only if $\lambda^n > \theta$, so only for finitely many $n$. All other points of $c$ below $0$ lie in the finite set $Q$, and the rest of $c$ has a value $\ge \theta > 0$. So $c_-$ is finite, and Lemma 9.30.13, part 1, gives the claim. $\square$

**Theorem 9.30.18 (quadratics in a Möbius image).** Let $\epsilon \in \mathcal O_H$, let $\Gamma$ be of odd index, let $T$ be a Möbius image of $Y^\circ$ over $K_\Gamma$, let $d, \beta, \gamma \in K_\Gamma$, and put $c = dT^2 + \beta T + \gamma$.

1. Let $T = \mu Y^\circ + p'$. If $c \in \varphi(H_\Gamma)$, then $c \in \varphi(B^\circ_\Gamma) + \mathcal O_{B^\circ_\Gamma}$.
2. Let $T = p' + q'/(Y^\circ + b)$. Then the same holds.
3. Let $\zeta \in H$ with $Y^\circ \in K_0(\zeta)$ and $[K_0(\zeta) : B^\circ] = 2$. Then $\zeta \in h(B^\circ)$.
4. Let $T_0 \in K_0[X]$ have degree $1$ or $2$. There is no $\zeta \in H$ of type (Z0) with $T_0(\varphi(\zeta)) = Y^\circ$.

Status: a result of this project from the round 23 research notes, checked by the referee report on them. We apply its repairs: the proofs of parts 1 and 2 are written out, and part 4 is restricted to polynomials of degree $1$ or $2$, with the three-case proof of the report; the step in the research notes that passed from a finite negative part of $c''$ to one of $c$ fails when $\nu(\alpha/\beta) > 0$. The case of a rational $T_0$ of degree $2$ is open. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) and (2). Write $d = d_0^2 + d'$ with $d_0 \in K_\Gamma$ and $d' \in V$. Since $(d_0T)^2 = \varphi(d_0T) + d_0T$, we have $c = \varphi(d_0T) + c'$ with
$$c' = d'T^2 + \beta'T + \gamma, \qquad \beta' = \beta + d_0.$$
As $d_0T \in B^\circ_\Gamma$, it suffices to prove the claim for $c'$. If $d' = 0$ and $\beta' \ne 0$, then $c'$ is an element of $K_\Gamma$ plus a Möbius image of $Y^\circ$, and Theorem 9.30.17 applies. If $d' = \beta' = 0$, then $c' \in K_\Gamma$ has a finite negative part by (F3), and Lemma 9.30.13, part 1, applies. Let $d' \ne 0$. Let $\theta_w$ be the number $\theta$ of $T$. By Step 1 of the proof of Theorem 9.30.17, the support of $T$ below $\theta_w$ lies in $\{\theta_w - \lambda^n : n > N\} \cup Q_T$ with $Q_T$ finite, and the coefficient at $\theta_w - \lambda^n$ is some $\alpha_0 \in k^\times$ for almost all $n$. Squaring is additive in characteristic $2$, so the support of $T^2$ below $2\theta_w$ lies in $\{2\theta_w - 2\lambda^n : n > N\} \cup 2Q_T$, with the coefficient $\alpha_0^2$ at $2\theta_w - 2\lambda^n$ for almost all $n$. Put $\theta_1 = \nu(\beta') + \theta_w$ (with $\theta_1 = \infty$ if $\beta' = 0$) and $\theta_2 = \nu(d') + 2\theta_w$. Since $\nu(d')$ lies in an odd class, so does $\theta_2$, and $\theta_2 \ne 0$. As in Step 1 of the proof of Theorem 9.30.17, below $\theta^* = \min(\theta_1, \theta_2)$ the support of $c'$ lies in $P_1 \cup P_2 \cup Q$, with
$$P_1 = \{\theta_1 - \lambda^n : n > N\}, \qquad P_2 = \{\theta_2 - 2\lambda^n : n > N\},$$
and a finite set $Q$. For almost all $n$, the term $\beta'T$ contributes $\beta_0 = \operatorname{lc}(\beta')\alpha_0$ at $\theta_1 - \lambda^n$, and $d'T^2$ contributes $d_1 = \operatorname{lc}(d')\alpha_0^2$ at $\theta_2 - 2\lambda^n$.

If $\theta^* > 0$, then only finitely many points of $P_1 \cup P_2$ are negative, and $c'_-$ is finite. Lemma 9.30.13, part 1, gives the claim.

Case $\theta_1 \le \theta_2$ and $\theta_1 \le 0$. Let $I$ be the infinite set of $n > N$ with $g_n = \theta_1 - \lambda^n$ in an odd class (Step 2 of the proof of Theorem 9.30.17). The collisions with $P_1$ and $Q$ are excluded for almost all $n \in I$ as in Steps 3 and 4 of that proof. Collisions with $P_2$:

- $i = 0$: $2\lambda^m - \lambda^n = \theta_2 - \theta_1$. If $\theta_2 > \theta_1$, (U1) leaves finitely many $n$. If $\theta_2 = \theta_1$, then $2\lambda^m = \lambda^n$, which (U2) excludes.
- $i = 1$: $2\lambda^m - 2\lambda^n = \theta_2 - 2\theta_1$. This number is not $0$, since $\theta_2$ is in an odd class and $2\theta_1 \in 2\Gamma$. (U1) leaves finitely many $n$.
- $i \ge 2$ and $\theta_1 < 0$: $i$ is bounded, as in Step 3. The equation is $2\lambda^m - 2^i\lambda^n = \theta_2 - 2^i\theta_1$. The right side is not $0$, as for $i = 1$, and (U1) leaves finitely many $n$ for each $i$.
- $i \ge 2$ and $\theta_1 = 0$: then $\theta_2 > 0$, since $\theta_2 \ge \theta_1$ and $\theta_2 \ne 0$. The equation $2\lambda^m - 2^i\lambda^n = \theta_2$ bounds $m$, and for each $m$, (U2) leaves at most one pair $(i, n)$.

So $S_{g_n}(c') = \beta_0 \ne 0$ for almost all $n \in I$, and $c' \notin \varphi(H_\Gamma)$.

Case $\theta_2 < \theta_1$. Then $\theta_2 < 0$, since $\theta^* \le 0$ and $\theta_2 \ne 0$. Put $g_n = \theta_2 - 2\lambda^n$ for $n > N$. It lies in the odd class of $\theta_2$. A point $\theta_1 - \lambda^m$ of $P_1$ lies below $\theta_2$ only if $\lambda^m > \theta_1 - \theta_2 > 0$, so only finitely many points of $P_1$ lie below $\theta_2$. The index $i$ is bounded as in Step 3. A collision $2^ig_n = \theta_2 - 2\lambda^m$ with $i \ge 1$ means $2\lambda^m - 2^{i+1}\lambda^n = -(2^i - 1)\theta_2 > 0$, and (U1) leaves finitely many $n$ for each $i$. Collisions with the finitely many points of $P_1$ below $\theta_2$ and with $Q$ fix $n$ for each $i$. So $S_{g_n}(c') = d_1 \ne 0$ for almost all $n$, and $c' \notin \varphi(H_\Gamma)$.

(3) The element $\zeta$ is transcendental over $K_0$, since $Y^\circ$ is. First let $K_0(\zeta)/B^\circ$ be separable. It has degree $2$, so it is Galois, with an automorphism $\sigma \ne 1$. Then $\sigma$ is an automorphism of $K_0(\zeta)$ over $K_0$, so $\sigma(\zeta) = (a\zeta + b')/(c_1\zeta + d)$ with $a, b', c_1, d \in K_0$, and the matrix has a scalar square. In characteristic $2$ the off-diagonal entries of the square are $b'(a + d)$ and $c_1(a + d)$, and the diagonal entries are $a^2 + b'c_1$ and $d^2 + b'c_1$. So $a^2 = d^2$, and $a = d$.

If $c_1 = 0$, then $\sigma(\zeta) = \zeta + b'/a$. Put $\zeta' = (a/b')\zeta$. Then $\sigma(\zeta') = \zeta' + 1$, and $\varphi(\zeta')$ is fixed by $\sigma$. Since $[K_0(\zeta') : K_0(\varphi(\zeta'))] = 2$, the fixed field $B^\circ$ is $K_0(\varphi(\zeta'))$. So $\varphi(\zeta') = M(Y^\circ)$ is a Möbius image of $Y^\circ$ over $K_0$, and it lies in $\varphi(H)$. By Theorem 9.30.17, $M(Y^\circ) \in \varphi(B^\circ) + \mathcal O_{B^\circ}$, and Lemma 9.30.10 gives $\zeta' \in h(B^\circ)$. So $\zeta \in h(B^\circ)$.

If $c_1 \ne 0$, put $\zeta'' = \zeta + a/c_1$. A short computation gives $\sigma(\zeta'') = d_2/\zeta''$ with $d_2 = (a^2 + b'c_1)/c_1^2 \ne 0$. Put $s = \zeta'' + d_2/\zeta''$. It is fixed by $\sigma$, and $s \notin K_0$. Since $\zeta''$ is a root of $X^2 + sX + d_2$, we get $K_0(s) = B^\circ$. So $s$, and also $t = 1/s$, is a Möbius image of $Y^\circ$ over $K_0$. Put $y = \zeta''/s \in H$. Then $\varphi(y) = (\zeta''^2 + s\zeta'')/s^2 = d_2t^2$. This is the element $c$ of part 1 or part 2, with $T = t$, $d = d_2$ and $\beta = \gamma = 0$, and it lies in $\varphi(H)$. So $d_2t^2 \in \varphi(B^\circ) + \mathcal O_{B^\circ}$, and Lemma 9.30.10 gives $y \in h(B^\circ)$. Then $\zeta'' = sy \in h(B^\circ)$, and $\zeta \in h(B^\circ)$.

Now let $K_0(\zeta)/B^\circ$ be inseparable. Then it is purely inseparable of degree $2$, so $\zeta^2 \in B^\circ$, and $B^\circ = K_0(\zeta^2)$. So $\zeta^2$ is a Möbius image of $Y^\circ$ over $K_0$. By Step 1 of the proof of Theorem 9.30.17, it has support points $\theta - \lambda^n$ for almost all $n$, and by Step 2 some of them lie in an odd class. A square in $H$ has its support in $2\Gamma_0$. This is a contradiction.

(4) Write $T_0 = \alpha X^2 + \beta X + \gamma$ with $\alpha, \beta, \gamma \in K_0$, and suppose that $T_0(c) = Y^\circ$ with $c = \varphi(\zeta)$ and $\zeta$ of type (Z0).

If $\alpha = 0$, then $c = (Y^\circ - \gamma)/\beta$ is a Möbius image of $Y^\circ$ in $\varphi(H)$. By Theorem 9.30.17, $c_-$ is finite, and by Lemma 9.30.13, part 2, $\zeta_-$ is finite. This contradicts (Z0).

If $\alpha \ne 0$ and $\beta = 0$, then $(Y^\circ - \gamma)/\alpha = c^2$ is a square, which the last paragraph of the proof of part 3 excludes.

Let $\alpha \ne 0$ and $\beta \ne 0$. Put $b = \alpha/\beta$, $\mu = \alpha/\beta^2$ and $c'' = bc$. Then
$$\varphi(c'') = b^2c^2 + bc = \mu(\alpha c^2 + \beta c) = \mu(Y^\circ - \gamma),$$
a Möbius image of $Y^\circ$ in $\varphi(H)$. By Theorem 9.30.17, $\nu(\mu) > 0$ and $\varphi(c'')_-$ is finite. By Lemma 9.30.13, part 2, $c''_-$ is finite: $c'' = f + o'$ with $f \in \mathcal F_{\Gamma_0}$ and $o' \in \mathcal O_H$. There are three cases.

- $\nu(b) \le 0$. Then $c = f/b + o'/b$ with $f/b \in K_0$ and $\nu(o'/b) \ge 0$. By (F3), $c_- = (f/b)_-$ is finite, and Lemma 9.30.13, part 2, makes $\zeta_-$ finite. This contradicts (Z0).
- $\nu(\beta) > 0$. Then $\nu(\alpha) > 2\nu(\beta) > \nu(\beta)$, since $\nu(\mu) > 0$. Put $A(X) = \alpha X^4 + (\alpha + \beta)X^2 + \beta X$. It is additive, and $Y^\circ - \gamma = \alpha c^2 + \beta c = A(\zeta)$. For $\delta > 0$ write $\zeta = f_\delta + r_\delta$, where $f_\delta$ is the sum of the terms of $\zeta$ with exponents below $-\delta$. By (Z0), $f_\delta \in K_0$, and $\nu(r_\delta) \ge -\delta$. So $\nu(A(r_\delta)) \ge \nu(\beta) - 4\delta$. Take $\delta < \nu(\beta)/4$. Then $\nu(Y^\circ - \gamma - A(f_\delta)) > 0$ with $\gamma + A(f_\delta) \in K_0$. This contradicts Proposition 9.30.1, part 2.
- $\nu(\beta) \le 0 < \nu(b)$. Put $q = \mu(Y^\circ - \gamma) - \varphi(f) = \varphi(o')$. Then $q \in \mathcal O_H$, so $q = q_0 + q_+$ with $q_0 \in k$, and Lemma 9.21.1 gives $o' = a_0 + \sum_{j \ge 0}q_+^{2^j}$ with $a_0 \in k$. Here $q_+ = \mu Y^\circ + \kappa_1$ with $\kappa_1 \in K_0$, and $\mu/b = 1/\beta$. So
$$c = \frac{f + a_0}{b} + \frac{Y^\circ}{\beta} + \frac{\kappa_1}{b} + \sum_{j \ge 1}\frac{q_+^{2^j}}{b}.$$
We have $\theta = \nu(\mu) = \nu(b) - \nu(\beta) \ge \nu(b)$. As in Step 1 of the proof of Theorem 9.30.17, $q_+$ has only finitely many support points below $\nu(b)/2$, since $\nu(\mu\epsilon) \ge \theta > \nu(b)/2$. A negative point of $q_+^{2^j}/b$ with $j \ge 1$ has the form $2^jh + h'$ with $h \in \operatorname{supp}(q_+)$, $h > 0$, and $h' \in \operatorname{supp}(1/b)$, $h' \ge -\nu(b)$. So $2^jh < \nu(b)$. This leaves finitely many $h$ and, since $h$ is bounded below by a positive number, finitely many $j$. For each of them, (F3) leaves finitely many $h'$. So the sum over $j \ge 1$ has only finitely many negative points, and $c_- = (\beta^{-1}Y)_- + f_1$ with $f_1$ finite, because $\nu(\beta^{-1}\epsilon) \ge 0$. If $\nu(\beta) < 0$, then $\beta^{-1}Y$ has a finite negative part by Step 5 of the proof of Theorem 9.30.17, so $c_-$ is finite, and Lemma 9.30.13, part 2, contradicts (Z0). If $\nu(\beta) = 0$, then below $0$ the element $c$ has the shape of Step 1 of that proof with $\theta = 0$ and $\alpha_0 = \operatorname{lc}(\beta^{-1})$. Step 4 gives $S_{-\lambda^n}(c) \ne 0$ for some $n$, so $c \notin \varphi(H)$. This contradicts $c = \varphi(\zeta)$. $\square$

### Part E. The degenerate cubic and Question 9.30.20

**Lemma 9.30.19 (the threshold).** Let $\epsilon \in \mathcal O_H$, and let $R \in K_0[X]$ be nonconstant.

1. Put $\kappa^* = \min_{l \ge 1}\nu(R^{[l]}(Y))$, over the $l$ with $R^{[l]} \ne 0$. Then $R(Y^\circ)$ and $R(Y)$ have the same terms below $\kappa^*$. In particular $S_g(R(Y^\circ)) = S_g(R(Y))$ for each odd point $g < \kappa^*$.
2. Assume that $R'(Y) \ne 0$, and let $v_0 \in \Gamma_0$ with $v_0 \ge 0$ and $\nu(R'(Y)) + v_0 < \nu(R^{[l]}(Y)) + lv_0$ for each $l \ge 2$. Then for each $\eta \in H$ with $\nu(\eta) \ge \nu(R'(Y)) + v_0$ there is $\epsilon' \in H$ with $\nu(\epsilon') \ge v_0$ and $R(Y + \epsilon') = R(Y) + \eta$.

Status: a result of this project from the round 23 research notes, checked by the referee report on them. We apply its repair: part 2 assumes $R'(Y) \ne 0$ and $v_0 \in \Gamma_0$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) $R(Y^\circ) - R(Y) = \sum_{l \ge 1}R^{[l]}(Y)\epsilon^l$ has a value $\ge \kappa^*$. The sum $S_g$ uses only the points $2^ig \le g$.

(2) Put $t = u^{v_0}$ and
$$P(X) = \frac{R(Y + tX) - R(Y) - \eta}{R'(Y)t} = X + \sum_{l \ge 2}\frac{R^{[l]}(Y)t^{l-1}}{R'(Y)}X^l - \frac{\eta}{R'(Y)t}.$$
The coefficient of $X^l$ for $l \ge 2$ has a positive value, and the constant term has a value $\ge 0$. So $P \in \mathcal O_H[X]$, and its reduction is $X - \bar a$ for some $\bar a \in k$, with a simple root. The field $H$ is henselian, and Hensel's lemma in the form for simple roots [Kuh-book] gives a root $x \in \mathcal O_H$. Put $\epsilon' = tx$. $\square$

Put $a = \lambda - 2\lambda^3 = 13 - 9\sqrt2$ and $\alpha = e_1^{-1}e_3^2 = u^a$. Numerically $a \approx 0.27208$.

**Question 9.30.20 (the degenerate cubic over a shifted base).** Is there $\epsilon \in \mathcal O_H$ such that $c_* = \alpha(Y^{\circ3} + e_1^2Y^\circ) \in B^\circ$ lies in $\varphi(H)$ and a root $y \in H$ of $\varphi(X) = c_*$ has $y_- \notin (B^\circ)_-$?

Status: answered. The answer is no for every $\epsilon \in \mathcal O_H$, by Theorem 9.30.22: $c_*$ does not lie in $\varphi(H)$. The question comes from the round 23 research notes, and the referee report on them answers it. By Lemma 9.30.10, the second condition says that $y \notin h(B^\circ)$.

This statement is not in Lean.

**Lemma 9.30.21 (four monomial identities).** Put $g_0 = \lambda^4 - \lambda^3 = 24 - 17\sqrt2 \approx -0.04163$. Then
$$\alpha e_1 = e_3^2, \qquad \alpha e_2^2 = e_3, \qquad \alpha e_2^3 = e_2e_3, \qquad \alpha e_2e_3^2 = u^{g_0}.$$
Moreover $\nu(\alpha e_2) = \lambda^2 - \lambda^3 > 0$, $\nu(\alpha e_2e_n^2) = \lambda^2 - \lambda^3 - 2\lambda^n \ge \lambda^3 - \lambda^4 > 0$ for $n \ge 4$, and $\nu(\alpha e_3^3) = \lambda - 5\lambda^3 = 34 - 24\sqrt2 > 0$. The point $g_0$ lies in the class of $\sqrt2$, so it is an odd point of every $\Gamma$ of odd index.

Status: a result of this project from the round 24 research notes, checked by the referee report on them. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* We use $\lambda = \lambda^3 + 2\lambda^2$ and $\lambda^2 = \lambda^4 + 2\lambda^3$. The first identity is the definition. For the second, $a - 2\lambda^2 = \lambda - 2\lambda^2 - 2\lambda^3 = -\lambda^3$. The third follows from the second. For the fourth, $a - \lambda^2 - 2\lambda^3 = \lambda - \lambda^2 - 4\lambda^3 = \lambda^2 - 3\lambda^3 = \lambda^4 - \lambda^3$. Next, $a - \lambda^2 = \lambda - \lambda^2 - 2\lambda^3 = \lambda^2 - \lambda^3$, and $\lambda^2 - \lambda^3 - 2\lambda^4 = \lambda^3 - \lambda^4$. Finally $a - 3\lambda^3 = \lambda - 5\lambda^3 = 34 - 24\sqrt2$, which is positive since $34^2 = 1156 > 1152 = 24^2 \cdot 2$. Also $g_0 = 24 - 17\sqrt2 < 0$ since $24^2 = 576 < 578 = 17^2 \cdot 2$. The class: $24 - 17\sqrt2 \equiv \sqrt2$ modulo $2\Gamma_0$, and $2\Gamma \cap \Gamma_0 = 2\Gamma_0$. $\square$

**Theorem 9.30.22 (the cubic $c_*$ is not an Artin-Schreier image).** Let $\epsilon \in \mathcal O_H$, put $Z = Y^\circ + e_1 = \Psi_1 + \epsilon$ and $W = Z + e_2 = \Psi_2 + \epsilon$, and let $\Gamma$ be of odd index. Then
$$c_* = \varphi(e_3Z) + u^{g_0} + r, \qquad r = \sum_{n \ge 4}\alpha e_2e_n^2 + \alpha e_2\epsilon^2 + \alpha W^3,$$
with $\nu(r) > 0$. So $c_* \notin \varphi(H_\Gamma)$, and the answer to Question 9.30.20 is no for every $\epsilon \in \mathcal O_H$.

Status: a result of this project from the round 24 research notes, checked by the referee report on them, which notes that the identity holds as a polynomial identity in $\epsilon$. The referee report on the round 23 research notes gives the same test point. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* We have $Y^{\circ3} + e_1^2Y^\circ = Y^\circ(Y^\circ + e_1)^2 = (Z + e_1)Z^2$. So, by Lemma 9.30.21,
$$c_* = \alpha Z^3 + \alpha e_1Z^2 = \alpha Z^3 + e_3^2Z^2 = \varphi(e_3Z) + \alpha Z^3 + e_3Z.$$
Next, $Z = W + e_2$, and Lemma 9.30.21 gives
$$\alpha Z^3 = \alpha W^3 + \alpha e_2W^2 + \alpha e_2^2W + \alpha e_2^3 = \alpha W^3 + \alpha e_2W^2 + e_3(W + e_2) = \alpha W^3 + \alpha e_2W^2 + e_3Z.$$
In characteristic $2$ the two terms $e_3Z$ cancel, so $c_* = \varphi(e_3Z) + \alpha W^3 + \alpha e_2W^2$. Now $W^2 = \Psi_2^2 + \epsilon^2 = e_3^2 + \sum_{n \ge 4}e_n^2 + \epsilon^2$, and $\alpha e_2e_3^2 = u^{g_0}$. This gives the formula. Since $\nu(W) = -\lambda^3$, Lemma 9.30.21 gives $\nu(\alpha W^3) = \lambda - 5\lambda^3 > 0$, $\nu(\alpha e_2\epsilon^2) \ge \lambda^2 - \lambda^3 > 0$, and $\nu(\alpha e_2e_n^2) \ge \lambda^3 - \lambda^4 > 0$ for $n \ge 4$. So $\nu(r) > 0$, and $r = \varphi(\sum_{j \ge 0}r^{2^j})$. Hence $c_* \in \varphi(H_\Gamma)$ if and only if $u^{g_0} \in \varphi(H_\Gamma)$. The point $g_0$ is odd, and $S_{g_0}(u^{g_0}) = 1$, since $u^{g_0}$ has no other support point. By Proposition 9.22.7, part 4, $u^{g_0} \notin \varphi(H_\Gamma)$. $\square$

**Proposition 9.30.23 (scalar multiples of $c_*$).** Let $\epsilon \in \mathcal O_H$, let $\Gamma$ be of odd index, and let $\kappa \in k^\times$. Then $\kappa c_* \notin \varphi(H_\Gamma)$. For $\kappa \ne 1$ the test point is $g_1 = -\lambda^2 - \lambda^3 = 4 - 3\sqrt2$: with $Z$ and $r$ as in Theorem 9.30.22,
$$\kappa c_* = \varphi(\kappa^{1/2}e_3Z) + (\kappa + \kappa^{1/2})e_3Z + \kappa u^{g_0} + \kappa r,$$
and $S_{g_1}((\kappa + \kappa^{1/2})e_3Z + \kappa u^{g_0}) = \kappa + \kappa^{1/2} \ne 0$.

Status: a result of this project from the round 24 research notes, checked by the referee report on them. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* For $x \in H$ we have $\kappa\varphi(x) = \varphi(\kappa^{1/2}x) + (\kappa + \kappa^{1/2})x$. Apply this to $x = e_3Z$ in Theorem 9.30.22. Since $\nu(\kappa r) > 0$, $\kappa r \in \varphi(H_\Gamma)$. The element $e_3Z = \sum_{n \ge 2}e_3e_n + e_3\epsilon$ has the least support point $g_1 = -\lambda^3 - \lambda^2$, from $n = 2$ only, because $\nu(e_3\epsilon) \ge -\lambda^3$. Also $g_0 > g_1$. So the coefficient at $g_1$ is $\kappa + \kappa^{1/2}$, and nothing lies below $g_1$. The point $g_1$ lies in the class of $\sqrt2$, so it is odd. The sum $\kappa + \kappa^{1/2} = \kappa^{1/2}(\kappa^{1/2} + 1)$ is not $0$ for $\kappa \ne 0, 1$. The case $\kappa = 1$ is Theorem 9.30.22. $\square$

The point $g_0$ does not work for all $\kappa$. At $g_0$ and $2g_0 = -\lambda^3 - \lambda^5$ the sum is $\kappa + (\kappa + \kappa^{1/2})^{1/2} = \kappa + \kappa^{1/2} + \kappa^{1/4}$, together with a possible term of $e_3\epsilon$ at $g_0 > -\lambda^3$. With $x = \kappa^{1/4}$ the first part is $x(x^3 + x + 1)$, which vanishes for $x \in \mathbb{F}_8 \setminus \mathbb{F}_2$.

**Remark 9.30.24 (the $\epsilon$ part of $c_*$).** Put $R(X) = \alpha(X^3 + e_1^2X)$. Then
$$R(Y + \epsilon) - R(Y) = \alpha(\epsilon^3 + Y\epsilon^2 + \Psi_1^2\epsilon) = \varphi(e_3\epsilon) + \rho, \qquad \rho = \alpha\epsilon^3 + \alpha\Psi_1\epsilon^2 + \alpha\Psi_2^2\epsilon,$$
with $\nu(\rho) > 0$. So $R(Y^\circ) \in \varphi(H)$ if and only if $R(Y) \in \varphi(H)$, for every $\epsilon \in \mathcal O_H$. This gives a second proof of Theorem 9.30.22, uniform in $\epsilon$, once $R(Y) \notin \varphi(H)$ is known (Example 9.30.25).

Status: a remark of this project from the round 24 research notes, checked by the referee report on them. The referee report on the round 23 research notes gives the same computation. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* $(Y + \epsilon)^3 - Y^3 = Y^2\epsilon + Y\epsilon^2 + \epsilon^3$, and $Y^2 + e_1^2 = \Psi_1^2$. This gives the first form. Lemma 9.30.21 gives $\alpha Y = e_3^2 + \alpha\Psi_1$ and $\alpha\Psi_1^2 = e_3 + \alpha\Psi_2^2$. So the difference is $e_3^2\epsilon^2 + e_3\epsilon + \rho = \varphi(e_3\epsilon) + \rho$. The three terms of $\rho$ have values at least $a$, $a - \lambda^2 = \lambda^2 - \lambda^3$ and $a - 2\lambda^3 = \lambda - 4\lambda^3 \approx 0.1299$, all positive. Then $\rho \in \varphi(\mathfrak m_H)$. $\square$

**Example 9.30.25 (the test point $g_0$ by hand).** We have $Y^3 + e_1^2Y = Y\Psi_1^2$, so
$$R(Y) = \alpha\sum_{m \ge 1}\sum_{n \ge 2}e_me_n^2,$$
and the coefficient of $R(Y)$ at a point is the number of pairs $(m, n)$ with $m \ge 1$, $n \ge 2$ and $a - \lambda^m - 2\lambda^n$ equal to that point, modulo $2$. We compute $S_{g_0}(R(Y)) = \sum_i(R(Y)_{2^ig_0})^{1/2^i}$. A pair gives the point $2^ig_0$ if and only if
$$\lambda^m + 2\lambda^n = a - 2^ig_0.$$
We use $\lambda \approx 0.41421$, $\lambda^2 \approx 0.17157$, $\lambda^3 \approx 0.07107$, $\lambda^4 \approx 0.02944$, $\lambda^5 \approx 0.01219$, $\lambda^6 \approx 0.00505$, and $2g_0 = -\lambda^3 - \lambda^5$.

- $i = 0$. The target is $a - g_0 = 2\lambda^2 - \lambda^4 \approx 0.31370$. The pair $(2, 3)$ solves it: $\lambda^2 + 2\lambda^3 = 2\lambda^2 - \lambda^4$. For $m = 1$ the target is too small. For the other $m$ the required $\lambda^n$ is $(0.31370 - \lambda^m)/2$: about $0.12132$ for $m = 3$, $0.14213$ for $m = 4$, $0.15076$ for $m = 5$, and in $(0.1543, 0.1569)$ for $m \ge 6$. None is a power of $\lambda$.
- $i = 1$. The target is $a - 2g_0 = 2\lambda^2 + \lambda^5 \approx 0.35534$. The pair $(5, 2)$ solves it. The required $\lambda^n$ is about $0.09188$ for $m = 2$, $0.14214$ for $m = 3$, $0.16295$ for $m = 4$, $0.17515$ for $m = 6$, and in $(0.1766, 0.1777)$ for $m \ge 7$. For $m = 1$ the target is too small. None is a power of $\lambda$.
- $i = 2$. The target is $a - 4g_0 = \lambda + 2\lambda^5 \approx 0.43859$. The pair $(1, 5)$ solves it. The required $\lambda^n$ is about $0.13351$ for $m = 2$, $0.18376$ for $m = 3$, $0.20458$ for $m = 4$, $0.21320$ for $m = 5$, and in $(0.2167, 0.2193)$ for $m \ge 6$. None is a power of $\lambda$.
- $i = 3$. The target is $a - 8g_0 \approx 0.60512$. For $m = 1$ the required $\lambda^n$ is about $0.09545$. For $m \ge 2$ it lies in $[0.21678, 0.30256)$. There is no solution.
- $i \ge 4$. The target is at least $a - 16g_0 \approx 0.9382$, which exceeds the largest possible sum $\lambda + 2\lambda^2 \approx 0.7574$.

So each of the points $g_0$, $2g_0$ and $4g_0$ comes from exactly one pair, and $S_{g_0}(R(Y)) = 1 + 1 + 1 = 1$ in $k$. With Proposition 9.22.7, part 4, $R(Y) \notin \varphi(H_\Gamma)$ for every $\Gamma$ of odd index, and with Remark 9.30.24 the same holds for $R(Y^\circ)$ for every $\epsilon \in \mathcal O_H$.

Status: a computation of this project from the referee report on the round 23 research notes, which the round 24 research notes confirm at the level of the value $g_0$. The decimal values are given to five places, and each case is decided by a margin far larger than this error. The proof in this section has not had an outside reading.

This statement is not in Lean.

**Theorem 9.30.26 (the degenerate cubic family).** Let $\epsilon \in \mathcal O_H$, let $\Gamma$ be of odd index, let $\kappa \in k^\times$, and let $s$ be a real number with $\lambda + 2s \in \Gamma$. Put
$$c = \kappa u^{\lambda + 2s}(Y^{\circ3} + e_1^2Y^\circ) \in B^\circ_\Gamma.$$

1. If $s > 0$, then $c_-$ is finite, and $c \in \varphi(H_\Gamma)$ implies $c \in \varphi(B^\circ_\Gamma) + \mathcal O_{B^\circ_\Gamma}$.
2. If $s \le 0$, then $c \notin \varphi(H_\Gamma)$.

For $s = 0$ and $\kappa = 1$, $c$ is the element of Examples 9.22.29 and 9.23.21. For $s = -\lambda^3$ and $\kappa = 1$, $c = c_*$.

Status: a result of this project from the round 23 research notes, checked by the referee report on them. We apply its repair: the research notes leave the case $\kappa = 1$, $s = -\lambda^3$ open, and we close it with Theorem 9.30.22 as Step 5, so there is no exception. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Step 1 (the element at $\epsilon = 0$). As in Example 9.30.25, $c(Y) = \kappa\sum_{m \ge 1, n \ge 2}u^{\lambda + 2s - \lambda^m - 2\lambda^n}$.

Step 2 (the $\epsilon$ part). As in Remark 9.30.24, $c(Y^\circ) - c(Y) = \kappa u^{\lambda + 2s}(\epsilon^3 + Y\epsilon^2 + \Psi_1^2\epsilon)$, which has a value at least $\lambda + 2s + \min(0, -\lambda, -2\lambda^2) = 2s$.

Step 3 (the points below $2s$). The pairs with $m = 1$ give the points $2s - 2\lambda^n$ for $n \ge 2$; call this set (A). The pair $(2, 2)$ gives $2s + \lambda - 3\lambda^2 = 2s + \lambda^3 - \lambda^2$; call this point (B). The pair $(3, 2)$ gives exactly $2s$, since $\lambda^3 + 2\lambda^2 = \lambda$. Every other pair has $\lambda^m + 2\lambda^n < \lambda$ and gives a point above $2s$. Each point of (A) and (B) comes from one pair. The point (B) is not in (A): the points of (A) lie in the class of $2s$, and (B) lies in the class of $2s + \sqrt2$. So below $2s$ the element $c$ has exactly the points of (A) and (B), each with the coefficient $\kappa$.

Step 4 (the S-test). Case (i): $s > 0$. Only finitely many points of (A) are negative, and the rest of $c$ has a value $\ge \min(2s, 2s + \lambda^3 - \lambda^2)$, with finitely many points below $0$. So $c_-$ is finite, and Lemma 9.30.13, part 1, gives part 1.

Case (ii): $s \le 0$ and $2s \notin 2\Gamma$. Then $s < 0$, and each point $g = 2s - 2\lambda^n$ of (A) is odd. For $i \ge 1$, $2^ig \in 2\Gamma$, so it is not in (A). It equals (B) for at most one $n$ for each $i$, and $i$ is bounded since $2^ig < 2^{i+1}s$. So $S_g(c) = \kappa$ for almost all $n$.

Case (iii): $s \le 0$ and $2s \in 2\Gamma$. Take $g$ = (B), which lies in the class of $\sqrt2$ and is negative. For $i \ge 1$, $2^ig$ lies in (A) if and only if $(2^{i+1} - 2)s = 2^i(\lambda^2 - \lambda^3) - 2\lambda^n$ for some $n \ge 2$. The left side is $\le 0$, so $\lambda^n \ge 2^{i-1}(\lambda^2 - \lambda^3) \approx 2^{i-1} \cdot 0.1005$. For $i = 1$ this forces $n = 2$ and then $s = -\lambda^3$. For $i \ge 2$ it has no solution with $n \ge 2$. So $S_g(c) = \kappa$, except for $s = -\lambda^3$, where $g = g_1$ and $S_{g_1}(c) = \kappa + \kappa^{1/2}$.

In cases (ii) and (iii), $S_g(c) \ne 0$ except for $\kappa = 1$ and $s = -\lambda^3$, and Proposition 9.22.7, part 4, gives $c \notin \varphi(H_\Gamma)$.

Step 5. For $\kappa = 1$ and $s = -\lambda^3$, $u^{\lambda + 2s} = \alpha$ and $c = c_*$, and Theorem 9.30.22 gives $c \notin \varphi(H_\Gamma)$. $\square$

Part 1 has a second proof through Corollary 9.30.8 and Theorem 9.23.26, since $c(X)$ is a cubic. That route gives no information on part 2.

**Proposition 9.30.27 (what Parts C to E exclude).** Let $\Gamma$ be of odd index.

1. If $Y^\circ = T(Y)$ with $T \in K_0(X)$, then $h(B^\circ) = L$ (Theorem 9.30.14).
2. For every $\epsilon \in \mathcal O_H$, none of the following elements $c$ has $c \in \varphi(H_\Gamma)$ and $c \notin \varphi(B^\circ_\Gamma) + \mathcal O_{B^\circ_\Gamma}$: Möbius images of $Y^\circ$ plus elements of $K_\Gamma$ (Theorem 9.30.17); quadratics in such images (Theorem 9.30.18, parts 1 and 2); the degenerate cubics of Theorem 9.30.26, with no exception; and the elements $c(Y^\circ)$ for $c(X)$ in a class of Corollary 9.30.8. No $\zeta \in H$ with $Y^\circ \in K_0(\zeta)$ and $[K_0(\zeta) : B^\circ] = 2$ lies outside $h(B^\circ)$ (Theorem 9.30.18, part 3).
3. Corollary 9.30.12 cannot be applied with $T$ of degree $1$, or with a polynomial $T$ of degree $2$ (Theorem 9.30.18, part 4).
4. By Corollary 9.30.6, part 2, the condition in part 2 for all $c \in B^\circ_\Gamma$ and all $\Gamma$ is the algebraic maximality of $h(B^\circ)$. Theorem 9.31.6 with Proposition 9.30.5 gives $D_\Gamma(B^\circ) = 0$ for every $\epsilon$ and every $\Gamma$.

Status: a result of this project from the round 23 research notes, checked by the referee report on them. We apply its repairs: part 2 has no exception, and part 3 reads "T of degree 1, or polynomial T of degree 2". The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* Each part cites its source. $\square$

### Part F. The window on $F_*$

We use the notation of Sections 9.8 and 9.29 for the field $F_*$ of Theorem 9.8.15: $t_1 = \vartheta'^2 + \vartheta'$, $t_2 = \vartheta' + z$, $E = K_0(t_1)$, $U = K_0(t_2)$, $z_N \in K_0$ and $b_N = t_2^2 + t_2 + z_N^2 + z_N \in U$ (Corollary 9.18.2), with $\nu(z - z_N) = \nu(t_1 - b_N) = 1 + s_{N+1}$, which increases to $2$. On side 2 the base is $U$ and the element is $t_1$; on side 1 the base is $E$ and the element is $t_2$. Question 9.29.10 compares $\operatorname{dist}(t_1, M_0)$ with $\operatorname{dist}(t_1, A(U))$, where $M_0 = \hat F^2(x, t_2)$.

**Theorem 9.30.28 (the window of $F_*$ is closed on both sides).** Let $F = F_*$ and $p = 2$.

1. (Side 2.) $\operatorname{dist}(t_1, \hat F^2(x, t_2)) = 2 = \operatorname{dist}(t_1, A(U)) = \delta^{ac}$. So $W_2 = 0$ and $\varepsilon_0 = 0$, and $W_q = 0$ for each $q = 2^l$ with $l \ge 1$.
2. (Side 1.) $\operatorname{dist}(t_2, \hat F^2(x, t_1)) = 2 = \operatorname{dist}(t_2, A(E)) = \operatorname{dist}(t_2, E^{ac})$.
3. $\operatorname{dist}(\vartheta', M_0) = \operatorname{dist}(z, M_0) = 2 = \operatorname{dist}(z, U) = \operatorname{dist}(\vartheta', U)$. So $M_0$ does not approximate $z$ or $\vartheta'$ better than $U = K_0(t_2)$ does.

Status: a result of this project from the round 23 research notes, checked by the referee report on them. We apply its repair: part 3 compares with $U = K_0(t_2)$, not with $K_0$, since $\operatorname{dist}(\vartheta', K_0) = -1$ (Lemma 9.8.14, part 4). The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) By Proposition 9.17.18, part 3, $F_*$ is a field of data of T5-R. By Theorem 9.18.1, part 2, $\delta^{ac} = \operatorname{dist}(t_1, U^{ac}) = 2$ is finite, so $t_1 \notin \operatorname{cl}(t_2)$ by Lemma 9.8.2, part 3, and $F \not\subseteq \operatorname{cl}(t_2)$. By Proposition 9.29.2, parts 1 and 2, $\operatorname{dist}(t_1, M_0) = \rho_2 \le \delta^{ac} = 2$. Each $b_N$ lies in $U \subseteq M_0$, and $\nu(t_1 - b_N) \to 2$. So $\rho_2 = 2$. By Theorem 9.18.1, part 3, $A(U) = N(U) = U^h$. The rank is one, so $U$ is dense in $U^h$ (Theorem 4.2.11, part 3), and $\operatorname{dist}(t_1, U^h) = \operatorname{dist}(t_1, U) = 2$ by Corollary 9.18.2. So $W_2 = \rho_2 - \operatorname{dist}(t_1, A(U)) = 0$ and $\varepsilon_0 = \delta^{ac} - \operatorname{dist}(t_1, A(U)) = 0$. By Proposition 9.29.2, part 3, $W_q \ge 0$, and by Proposition 9.29.4, part 3, $W_q \le \varepsilon_0 = 0$.

(2) By Proposition 9.17.18, part 1, $\operatorname{dist}(t_2, E^{ac}) = 2$ is finite, so $F \not\subseteq \operatorname{cl}(t_1)$. The second sentence of Theorem 9.12.2, part 1, makes $\partial_2$ bounded with the constant $2$. Let $D$ be its continuous extension to $\hat F$ (Lemma 9.11.2, part 2). Then $D$ vanishes on $\hat F^2$, on $x$ and on $t_1$, so on $\hat F^2(x, t_1)$. For $c \in \hat F^2(x, t_1)$ we get $D(t_2 - c) = 1$, so $0 \ge \nu(t_2 - c) - 2$. Hence $\operatorname{dist}(t_2, \hat F^2(x, t_1)) \le 2$. Conversely, $\vartheta' \in A(E) \subseteq F^h \subseteq \hat F$ by Example 9.19.7, part 1, so $\vartheta' = t_1 + \vartheta'^2 \in \hat F^2(x, t_1)$, and $z_N \in K_0$. Then $\nu(t_2 - \vartheta' - z_N) = \nu(z - z_N) \to 2$. So the distance is $2$. Example 9.19.14 with $l = 0$ gives $\varepsilon_0(A(E)) = 0$, that is $\operatorname{dist}(t_2, A(E)) = \operatorname{dist}(t_2, E^{ac}) = 2$.

(3) The element $\vartheta'^2$ lies in $\hat F^2 \subseteq M_0$, so $c \mapsto c - \vartheta'^2$ is a bijection of $M_0$, and $\operatorname{dist}(\vartheta', M_0) = \operatorname{dist}(t_1, M_0) = 2$ by part 1. Since $t_2 \in M_0$, $c \mapsto t_2 - c$ is a bijection of $M_0$, and $\operatorname{dist}(z, M_0) = \operatorname{dist}(\vartheta', M_0)$. By Theorem 9.18.1, part 1, $\operatorname{dist}(z, U^{ac}) = 2$, and $z_N \in K_0 \subseteq U$ gives $\operatorname{dist}(z, U) \ge 2$. So $\operatorname{dist}(z, U) = 2$. Since $t_2 \in U$, $\operatorname{dist}(\vartheta', U) = \operatorname{dist}(z, U)$. $\square$

**Remark 9.30.29 (why such test fields cannot decide Question 9.29.10).** Let $F$ be data of T5-R with $F \not\subseteq \operatorname{cl}(t_2)$. If $t_1$ has transcendental type over $A(U)$, or over a finite subextension $N$ of $A(U)/N(U)$, then $\operatorname{dist}(t_1, A(U)) = \operatorname{dist}(t_1, U^{ac}) = \delta^{ac}$ by Lemma 9.6.1, part 3. So $\varepsilon_0 = 0$, and $0 \le W_q \le \varepsilon_0 = 0$ by Propositions 9.29.2 and 9.29.4. This happens on both sides of $F_*$: on side 2 by Corollary 9.18.2, and on side 1 by Example 9.19.7, parts 3 and 4. On a field of (O2) with FIN at $U$, Lemma 9.18.10, part 2, gives $\varepsilon_0 > 0$ (Remark 9.29.9). So a field with a good pair of transcendental type gives no test of Question 9.29.10. A member of regime (A) of the Test 2 family would be a natural test, but only Proposition 9.20.23 applies to it. It gives $\Lambda$ and a defect over $h(B)$, and nothing on $\delta^{ac}$, $\tau(F)$ or $A(U)$, which would have to be computed directly. By Corollary 9.31.8, regime (A) is empty.

Status: a remark of this project from the round 23 research notes, checked by the referee report on them. We apply its repair: the last part cites Proposition 9.20.23, since Theorems 9.20.15 and 9.20.17 need $z$ of transcendental type over $B$ and do not apply to regime (A).

This statement is not in Lean.

**Remark 9.30.30 (the constant of $\partial_1$ on $F_*$).** For a field of data of T5-R with $F \not\subseteq \operatorname{cl}(t_2)$, Proposition 9.29.2, part 2, and Theorem 9.12.2, part 1, give $\rho_2 \le C \le \delta^{ac}$ for the least constant $C$ of $\partial_1$. On $F_*$ we have $\rho_2 = \delta^{ac} = 2$ (Theorem 9.30.28, part 1), so $C = \delta^{ac}$. Read as a heuristic: on $F_*$ the derivation $\partial_1$ is as large as Theorem 9.12.2 allows, and the inseparable field $M_0$ gains nothing over $U$.

Status: a remark of this project from the round 23 research notes, checked by the referee report on them. We apply its repair: the comparison is with $U$, not with $K_0$.

This statement is not in Lean.

### Part G. Regime (A), (O2) and Question 9.20.33

**Corollary 9.30.31 ((O2) in the Test 2 family).** Let $k$ be an algebraically closed field of characteristic $2$. If the field of some datum of Test 2 type, for some $\vartheta^\circ$, lies in (O2), then $L$ is not algebraically maximal. For $k = \overline{\mathbb{F}}_2$ the answer to Question 9.20.33 is then yes.

Status: a result of this project from the round 24 research notes, checked by the referee report on them. We apply its repair: Question 9.20.33 is named only for $k = \overline{\mathbb{F}}_2$. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* A field of (O2) lies in cell 4 (Remark 9.19.1), so not in cell 3. By Corollary 9.20.18, a datum outside regime (A) gives a field of cell 3. So the datum lies in regime (A) for its $\vartheta^\circ$, and Corollary 9.30.7, part 1, shows that $L$ is not algebraically maximal, and gives the answer for $k = \overline{\mathbb{F}}_2$. $\square$

The converse is not known: a yes to Question 9.20.33 would give members of regime (A), which are candidates for cell 4, but not fields of (O2). Section 9.31 settles the matter in the other direction: $L$ is algebraically maximal (Corollary 9.31.7), so no field of the Test 2 family lies in (O2) (Corollary 9.31.8, part 2).

### What stays open

1. Theorem 9.30.18, part 4, for a rational function $T_0$ of degree $2$.
2. Whether $h(K_0(Y + \epsilon)) = L$ as subfields of $H$ for every $\epsilon \in \mathcal O_H$ that is algebraic over $B$. Theorem 9.30.14 and Lemma 9.30.15 cover two classes, and Remark 9.30.4 shows that the equality fails for some transcendental $\epsilon$.
3. Question 9.29.10 on a field of (O2). Theorem 9.30.28 decides it on $F_*$, where it gives equality, and Remark 9.30.29 explains why such fields cannot decide it.

### Exercises

1. Prove $\lambda^n = \lambda^{n+2} + 2\lambda^{n+1}$ and the four identities of Lemma 9.30.21. *Hint:* $\lambda^2 = 1 - 2\lambda$.
2. Show that $2\lambda^m - \lambda^n = C$ has finitely many solutions for each $C \ne 0$ and none for $C = 0$. *Hint:* (U1) and (U2).
3. In Example 9.30.3, show that $\iota$ has infinite order. *Hint:* as a rational function of $Y$, $\iota^n(Y)$ has degree $2^n$.
4. Let $\epsilon \in \mathfrak m_H$ with $\varphi(\epsilon) \in K_0$. Show directly that $h(K_0(Y + \epsilon)) = L$. *Hint:* $\nu(\varphi(\epsilon)) > 0$, so Hensel's lemma puts $\epsilon$ in $h(K_0)$.
5. Show that a Möbius image of $Y^\circ$ over $K_0$ is not a square in $H$. *Hint:* Steps 1 and 2 of the proof of Theorem 9.30.17 give support points in an odd class.
6. Show that $x^4 + x^2 + x = 0$ for each $x \in \mathbb{F}_8$, and conclude that $\kappa + \kappa^{1/2} + \kappa^{1/4} = 0$ for $\kappa \in \mathbb{F}_8$. *Hint:* $x^8 = x$, and $X^3 + X + 1$ is irreducible over $\mathbb{F}_2$.
7. In Example 9.30.25, check the case $i = 3$. *Hint:* $a - 8g_0 = \lambda + 2\lambda^3 + 4\lambda^5$.
8. In Theorem 9.30.26, case (iii), show that $2^ig \notin$ (A) for $i \ge 2$. *Hint:* $2^{i-1}(\lambda^2 - \lambda^3) > \lambda^2$ for $i \ge 2$.

### What this section does not prove

1. It does not prove that $L$ is algebraically maximal, and so by itself it does not decide Question 9.20.33 or Question 9.21.28. Section 9.31 does.
2. It does not decide whether $h(K_0(Y + \epsilon))$ and $L$ are equal as subfields of $H$ for every algebraic $\epsilon$. Regime (A) does not need this.
3. It gives no field of (O2), and it does not decide Question 9.29.10 on (O2).
4. It does not prove FIN or M on (O2). Target T5 stays open.

### The next step

Within the Test 2 family, T5-R rested on Question 9.20.33, equivalently Question 9.21.28. Corollary 9.30.7 shows that the choice of $\vartheta^\circ$ does not matter for this question. The planned next step was Question 9.23.27, the removal lemma for polynomials in degree $7$. Section 9.31 has since proved the removal lemma in every degree (Theorem 9.31.2, Corollary 9.31.3 and Theorem 9.31.6), so Conjecture 9.22.35 is true. Corollary 9.31.7 makes $L$ algebraically maximal for every algebraically closed $k$; for $k = \overline{\mathbb{F}}_2$ the answer to Question 9.20.33 is no and the answer to Question 9.21.28 is yes. Corollary 9.31.8, with Theorem 9.30.2, puts every datum of Test 2 type in cell 3 with M. So no field of the Test 2 family lies in (O2), and the answer to Question 3.59.23 is yes for $k = \overline{\mathbb{F}}_2$. A new model for (O2) needs a different approximation type over $K_0$, not a different $\vartheta^\circ$.

### Status

- Propositions 9.30.1 and 9.30.27, Lemmas 9.30.10, 9.30.11, 9.30.13 and 9.30.19, Corollary 9.30.12, Theorems 9.30.14, 9.30.17, 9.30.18, 9.30.26 and 9.30.28, Lemma 9.30.15 and Remarks 9.30.16, 9.30.29 and 9.30.30 are results of this project from the round 23 research notes. The referee report on those notes checked them, and we apply its repairs. Lemma 9.30.15 is the checked case of a heuristic of the research notes. Theorem 9.30.18, part 4, is the repaired form for polynomials; the case of rational functions of degree $2$ is open.
- Theorem 9.30.2, Example 9.30.3, Remark 9.30.4, Proposition 9.30.5, Corollaries 9.30.6, 9.30.7, 9.30.8 and 9.30.31, Lemmas 9.30.9 and 9.30.21, Theorem 9.30.22, Proposition 9.30.23 and Remark 9.30.24 are results of this project from the round 24 research notes. The referee report on those notes checked them, and we apply its repairs. The referee report on the round 23 research notes gives the shift isomorphism and the test point $g_0$ independently.
- Question 9.30.20 comes from the round 23 research notes. Theorem 9.30.22 answers it no for every $\epsilon \in \mathcal O_H$.
- Example 9.30.25 is the computation of the referee report on the round 23 research notes.
- Lemma 9.30.19, part 2, uses Hensel's lemma for simple roots of a polynomial that need not be monic [Kuh-book].
- None of the statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The main point of the section is that the base of the Test 2 family depends only on the approximation type of $\vartheta^\circ$ over $K_0$. Every admissible $\vartheta^\circ$ is a limit of the same pseudo Cauchy sequence $(c'_N)$ of transcendental type, so Kaplansky's theorem makes the bases valued isomorphic. The direct computations of Parts C to E are not needed for regime (A) after this, but they show what the shifted bases look like inside $H$: rational reparametrizations are absorbed, and the S-test decides Möbius images, quadratics in them and the degenerate cubics for every $\epsilon$. A referee of the project found the test point $g_0$ for the cubic $c_*$ and the shift isomorphism, and repaired part 4 of Theorem 9.30.18.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 2 (limits of a pseudo Cauchy sequence of transcendental type), through (K3) of Section 9.23, in Theorem 9.30.2; Theorem 3 through Proposition 9.20.23.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations in rank one lie in the completion, the unique extension of the valuation of a henselian field, and Hensel's lemma for simple roots, in Theorem 9.30.2, Lemma 9.30.10 and Lemma 9.30.19.
