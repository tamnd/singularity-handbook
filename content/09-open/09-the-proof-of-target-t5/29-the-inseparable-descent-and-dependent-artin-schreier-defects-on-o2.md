---
title: "The inseparable descent and dependent Artin-Schreier defects on (O2)"
nodes: []
sources: [Ax70, Kap42, Kuh10b, Kuh18, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The inseparable descent and dependent Artin-Schreier defects on (O2)

Section 9.27 reduced the exclusion of an independent gap on (O2) to two statements. The first one, (MS1), asks for a descent of M along the purely inseparable extension $F/F'_q$, where $F'_q = K_0(t_1^q, t_2)$ (Question 9.27.26). Section 9.27 also proved that $F'_q$ is never dense in $F$ (Proposition 9.27.28). So (MS1) is not a case of Question 3.45.16, and Theorem 9.4.6 does not apply with $B = F'_q$ and $\eta = t_1$. This section asks what kind of problem (MS1) is. At the level $q = p$ the answer is exact. For a field $F$ of the data of T5-R with $F \not\subseteq \operatorname{cl}(t_2)$, (MS1) at $q = p$ is equivalent to the ascent of M along one dependent Artin-Schreier defect extension $F/E_\sigma$, where $E_\sigma \subseteq F$ is valued isomorphic to $F'_p$ (Proposition 9.29.5 and Corollary 9.29.8). So the route through $F'_q$ does not lead to an easier problem, and we drop it.

Part A identifies the closure of $F'_p$ in $\hat F$: it is the kernel $M_0$ of the continuous extension of $\partial_1$ (Proposition 9.29.2). The distance $\rho_q = \operatorname{dist}(t_1, F'_q)$ is never attained (Lemma 9.29.1 and Proposition 9.29.2), and Theorem 9.4.6 cannot use purely inseparable data directly (Remark 9.29.3). Part B studies the perturbations $K_0(\sigma, t_2)$ of $F'_q$ that Lemma 9.4.3 gives. They are valued isomorphic to $F'_q$ on the whole open ball of radius $q\delta^{ac}$ around $t_1^q$. But $F$ can lie in the henselization of such a field only in a thin shell, of width at most $W_q = \rho_q - \operatorname{dist}(t_1, A(U))$ (Proposition 9.29.4). Part C shows what happens far outside the shell. A perturbation of $t_1^p$ by an Artin-Schreier term turns the purely inseparable step $F/F'_p$ into a separable step $F/E_\sigma$, with the same M at the bottom, and this step is a dependent Artin-Schreier defect extension in the sense of Kuhlmann (Proposition 9.29.5). The same construction works at each level $q$ (Proposition 9.29.7). Part D asks whether the shell is ever nonempty (Question 9.29.10). Part E returns to the uniform estimate of Remark 9.18.12, part 2, under FIN: it is the analogue of regime (i) at the base $A(U)$, and it does not give M by itself (Proposition 9.29.11). A Hahn field example shows Frobenius heights of approximants that grow (Example 9.29.12), but it does not model (O2) (Remark 9.29.13). Part F says what all this gives for (O2), FIN and M, and why we drop the route through $F'_q$ (Remark 9.29.14).

The section does not answer Question 9.27.26 or Question 9.27.27. It closes no case of (O2), and it does not prove M on (O2).

The tools are the perturbation lemma (Lemma 9.4.3), the kernel of $\partial_1$ (Proposition 9.16.10), the bound of Theorem 9.12.2, the rank one form of Kuhlmann's classification of Artin-Schreier defects (Definition 9.25.3 and [Kuh10b]), and the fact that an immediate extension has no best approximations (Fact C of Section 9.16 and [Kap42]).

### Setting

We use the setting and the notation of Sections 9.25 and 9.27, and we do not repeat them. In particular $K_0 = k(x)$, $E = K_0(t_1)$, $U = K_0(t_2)$, $N(U) = U^h$, $A(U) = U^{ac} \cap F^h$ and $\delta^{ac} = \operatorname{dist}(t_1, U^{ac})$. We work in the big field $\mathbb{M}$ of Section 9.8, and algebraic closures are taken in $\mathbb{M}$. Henselizations of subfields of $F$ are taken inside $F^h \subseteq \hat F$. The derivation $\partial_1$ of $F$ over $K_0(t_2)$ has $\partial_1t_1 = 1$ (Section 9.12). For $q = p^l$ with $l \ge 1$ we put $F'_q = K_0(t_1^q, t_2)$. A *finite piece* of $A(U)$ is a field $N$ with $N(U) \subseteq N \subseteq A(U)$ and $[N : N(U)] < \infty$, a finite N in the words of Section 9.19. The condition (UF$_q$ at $N'$) is the one defined before Proposition 9.27.24, and (UF$_q$) is the case $N' = A(U)$.

We use two standing facts.

(S1) Let $B$ be a field with $K_0 \subseteq B \subseteq \hat F$. Then $B$ has the value group $\Gamma = \nu(K_0^\times)$ and the residue field $k$. So $B/K_0$ and $\hat F/B$ are immediate. Indeed, the data of Target T5 make $F$ immediate over $K_0$, and the completion of a field of rank one is immediate over it. This is case (a) of Fact C in Section 9.16.

(S2) Let $B$ be a subfield of $\mathbb{M}$. The rank is one, so $B$ is dense in its henselization $h(B)$ inside $\mathbb{M}$ (Theorem 4.2.11). So $h(B)$ lies in the closure of $B$, and $\operatorname{dist}(y, h(B)) = \operatorname{dist}(y, B)$ for each $y \in \mathbb{M}$.

The property M is a property of a valued function field up to valued $k$-isomorphism. We use this as the proof of Theorem 9.4.6 uses it.

New notation.

- $\rho_q = \operatorname{dist}(t_1, F'_q)$, as in Proposition 9.27.28.
- $W_q = \rho_q - \operatorname{dist}(t_1, A(U))$, the *window* at the level $q$. It is $\ge 0$ by Proposition 9.29.2, part 3.
- $\varepsilon_0 = \delta^{ac} - \operatorname{dist}(t_1, A(U))$, the level $0$ gap of the pair $(A(U), t_1)$. If $A(U)$ is a finite piece, this is the number $\varepsilon_0(A(U))$ of Proposition 9.19.13, and then we also write $\varepsilon_l = \varepsilon_l(A(U)) = p^l\delta^{ac} - \operatorname{dist}(t_1^{p^l}, A(U))$.

### Part A. The closure of $F'_p$ and the non-attainment of $\rho_q$

Proposition 9.27.28 bounds $\rho_q$ from both sides. To compare $F'_q$ with subfields of $F$ that are close to it, we need two more facts: the exact closure of $F'_p$, and the fact that no element of the closure of $F'_q$ realizes the distance $\rho_q$. The second fact is a general property of immediate extensions.

**Lemma 9.29.1 (no best approximation in an immediate extension).** Let $M \subseteq \Omega$ be valued fields of rank one with $\Omega/M$ immediate, and let $z \in \Omega$ lie outside the closure of $M$ in $\Omega$. Then $\operatorname{dist}(z, M) < \infty$, and $\nu(z - c) < \operatorname{dist}(z, M)$ for each $c \in M$.

Status: standard. It is Fact C of Section 9.16 in the form that we use, and it is the classical fact of Kaplansky [Kap42] that $\nu(z - M)$ has no largest element in an immediate extension; see also [Kuh10b, Theorem 2.19]. It is stated in the round 22 research notes, checked by the referee report on them, which asked for these citations.

This statement is not in Lean.

*Proof.* If $\operatorname{dist}(z, M) = \infty$, then $z$ lies in the closure of $M$. So $\gamma = \operatorname{dist}(z, M)$ is finite. Suppose that $\nu(z - c) = \gamma$ for some $c \in M$. The value $\gamma$ lies in the value group of $\Omega$, which is that of $M$. So there is $m \in M$ with $\nu(m) = \gamma$. The element $(z - c)/m$ has the value $0$, and its residue lies in the residue field of $\Omega$, which is that of $M$. So there is $d \in M$ with $\nu((z - c)/m - d) > 0$. Then $\nu(z - (c + md)) > \gamma$, and $c + md \in M$. This contradicts the definition of $\gamma$. $\square$

**Proposition 9.29.2 (the closure of $F'_p$ is the kernel of $\partial_1$).** Let $F$ be data of T5-R with $F \not\subseteq \operatorname{cl}(t_2)$. This holds for each $F$ in (O2). By Theorem 9.12.2, part 1, $\delta^{ac} < \infty$ and $\partial_1$ is bounded with the constant $\delta^{ac}$. Let $D$ be the continuous extension of $\partial_1$ to $\hat F$ (Lemma 9.11.2, part 2), and let $M_0 = \hat F^p(x, t_2)$ be its kernel (Proposition 9.16.10, part 2). Let $q = p^l$ with $l \ge 1$.

1. $F'_p = F^p(x, t_2)$, and the closure of $F'_p$ in $\hat F$ is $M_0$. So $\rho_p = \operatorname{dist}(t_1, M_0)$.
2. $\rho_p \le C$ for each constant $C$ of $\partial_1$. In particular $\rho_p \le \delta^{ac}$.
3. $\operatorname{dist}(t_1, A(U)) \le \rho_q \le \rho_p$, and $\rho_q$ is nonincreasing in $q$.
4. Each $c$ in the closure of $F'_q$ in $\hat F$ has $\nu(t_1 - c) < \rho_q$. So $\rho_q$ is not attained, and $\rho_q > \nu(t_1)$.

Status: a result of this project from the round 22 research notes, checked by the referee report on them. We apply its repair: the identification of the kernel is Proposition 9.16.10, part 2, which needs only that $\partial_1$ is bounded, and no $p$-basis and no (O2). New here are the equality $F'_p = F^p(x, t_2)$ and the identification of the closure of $F'_p$ with $M_0$ in part 1, and part 4. Part 3 is Proposition 9.27.28, parts 1 and 3, and the bound in part 2 is the argument of Proposition 9.16.10, part 1. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The field $k$ is perfect, so $F^p = k(x^p, t_1^p, t_2^p)$, and $F^p(x, t_2) = k(x, t_1^p, t_2) = F'_p$. The field $\hat F^p$ is complete, since the Frobenius map multiplies values by $p$. The field $M_0$ is finite over $\hat F^p$, so it is complete, hence closed in $\hat F$. It contains $F'_p$, so it contains the closure of $F'_p$. Conversely, $M_0 = \hat F^p[x, t_2]$, so each element of $M_0$ is a finite sum $\sum_jb_j^pm_j$ with $b_j \in \hat F$ and monomials $m_j$ in $x$ and $t_2$. Choose $b_{j,n} \in F$ with $b_{j,n} \to b_j$. Then $\nu(b_j^p - b_{j,n}^p) = p\,\nu(b_j - b_{j,n}) \to \infty$, so the elements $\sum_jb_{j,n}^pm_j \in F^p[x, t_2] = F'_p$ converge to $\sum_jb_j^pm_j$. So $M_0$ lies in the closure of $F'_p$. The distance to a field equals the distance to its closure.

(2) Let $C$ be a constant of $\partial_1$. By Lemma 9.11.2, part 2, $\nu(Dy) \ge \nu(y) - C$ for each $y \in \hat F$. For $s \in M_0$ we have $D(t_1 - s) = 1$, so $0 \ge \nu(t_1 - s) - C$. Take the supremum over $s$ and use part 1. Theorem 9.12.2, part 1, gives the constant $C = \delta^{ac}$.

(3) This is Proposition 9.27.28, part 3. Its proof of the lower bound uses only that $F^h/F_q'^h$ is purely inseparable and that $A(U)$ is separable algebraic over $U$ (Theorem 9.16.2, part 1). So it holds for each datum of T5-R. Since $F'_q \subseteq F'_p$, we get $\rho_q \le \rho_p$.

(4) Let $M$ be the closure of $F'_q$ in $\hat F$. It contains $K_0$, so $\hat F/M$ is immediate by (S1). By Proposition 9.27.28, part 1, $t_1 \notin M$, and $M$ is closed. Lemma 9.29.1 with $\Omega = \hat F$ and $z = t_1$ gives $\nu(t_1 - c) < \operatorname{dist}(t_1, M) = \rho_q$ for each $c \in M$. For $c = 0$ this gives $\nu(t_1) < \rho_q$. $\square$

So the bound $\operatorname{dist}(t_1, \hat S_L) \le \delta^{ac}$ of Remark 9.19.16(c) becomes exact at the level $p$: the closure of $F'_p$ is the whole kernel of $D$, not only a subfield of it. The finite quantity $\rho_p$ is the distance from $t_1$ to this kernel.

Why does Theorem 9.4.6 not reach $F$ from $F'_q$ directly? That theorem needs $B \subseteq F$, $\eta \in F^h$ transcendental over $B$, $F \subseteq h(B(\eta))$, M($B(\eta)$) and $\operatorname{dist}(\eta, B^{ac}) < \infty$. Two simple facts show where it fails.

**Remark 9.29.3 (purely inseparable data are excluded from Theorem 9.4.6).**

1. Let $B \subseteq F$, let $\eta$ be transcendental over $B$, and let $F \subseteq h(B(\eta))$. Then each element of $F$ that is purely inseparable over $B$ lies in $B$. So no field $B$ with $t_1^q \in B$ and $t_1 \notin B$, for example $B = K_0(t_1^q)$, can serve in Theorem 9.4.6 for $F$ itself.
2. The choice $B = F'_q$ and $\eta = t_1$ fails, since $t_1$ is purely inseparable over $F'_q$, so $\operatorname{dist}(t_1, F_q'^{ac}) = \infty$. The finite quantity is $\rho_q$ instead.

Status: a result of this project from the round 22 research notes, checked by the referee report on them. Part 2 is also recorded after Proposition 9.27.28. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Let $z \in F$ be purely inseparable over $B$. The field $h(B(\eta))$ is separable algebraic over $B(\eta)$, and $z$ is purely inseparable over $B(\eta)$. An element that is both separable and purely inseparable over a field lies in it, so $z \in B(\eta)$. Also $z$ is algebraic over $B$, and $B$ is relatively algebraically closed in the rational function field $B(\eta)$. So $z \in B$.

(2) $t_1 \in F_q'^{ac}$, so the supremum is $\infty$. $\square$

So the only way to use M($F'_q$) through the methods of Section 9.4 is through a valued isomorphism of $F'_q$ onto a field $E'$ with $F \subseteq h(E')$, followed by Lemma 3.45.8, as in the proof of Theorem 9.4.6. The natural candidates are the perturbations of Lemma 9.4.3: $E' = K_0(\sigma, t_2)$ with $\sigma$ close to $t_1^q$.

### Part B. The perturbation window

**Proposition 9.29.4 (the window).** Let $F$ be data of T5-R with $F \not\subseteq \operatorname{cl}(t_2)$, for example a field of (O2). Let $q = p^l$ with $l \ge 1$, and let $\sigma \in \mathbb{M}$ with
$$\nu(\sigma - t_1^q) = q\delta^{ac} + \varepsilon, \qquad \varepsilon > 0.$$

1. The element $\sigma$ is transcendental over $U$, and the $U$-isomorphism $\varphi \colon F'_q = U(t_1^q) \to U(\sigma) = K_0(\sigma, t_2)$ with $\varphi(t_1^q) = \sigma$ keeps $\nu$. So M($K_0(\sigma, t_2)$) holds if and only if M($F'_q$) holds.
2. If $\varepsilon \ge W_q$, then $t_1$ is not in the closure of $A(U)(\sigma)$ in $\mathbb{M}$. In particular $F \not\subseteq h(K_0(\sigma, t_2))$, and the route of the proof of Theorem 9.4.6, through Lemma 3.45.8, cannot carry M from $K_0(\sigma, t_2)$ to $F$.
3. $W_q \le \varepsilon_0$, and $W_q$ is nonincreasing in $q$. If $W_q = 0$, then no $\sigma$ in the open ball of Lemma 9.4.3 around $t_1^q$ has $F \subseteq h(K_0(\sigma, t_2))$.
4. $W_p \le \rho_p - \nu(t_1)$.

Status: a result of this project from the round 22 research notes, checked by the referee report on them. We apply its repair of scope: the result concerns only the fields $K_0(\sigma, t_2)$ with $\sigma$ in the open ball of Lemma 9.4.3 around $t_1^q$, with $x$ and $t_2$ kept. It says nothing about the sphere $\varepsilon = 0$, about $\sigma$ farther away, or about other valued embeddings of $F'_q$ into $\mathbb{M}$, for example ones that move $t_2$ or $x$. Part 4 is the consistency check of the referee report. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) The perfect field $U^{ac}$ is mapped onto itself by $y \mapsto y^q$, and this map multiplies values by $q$. So $\Lambda = \operatorname{dist}(t_1^q, U^{ac}) = q\delta^{ac}$, as in Lemma 9.27.22, part 2. Apply Lemma 9.4.3 with $B = U$, $\eta = t_1^q$ and $\eta' = \sigma$, inside the valued field $\mathbb{M}$. It gives part 1, since M is invariant under valued $k$-isomorphisms.

(2) Apply Lemma 9.4.3 again, now with $B = A(U)$ and $\eta = t_1^q$. The element $t_1^q$ is transcendental over $A(U)$, since $A(U)$ is algebraic over $U$. Also $A(U)^{ac} = U^{ac}$, so the number $\Lambda$ is again $q\delta^{ac}$, with the same $\varepsilon$. We get an $A(U)$-isomorphism $\varphi_A \colon A(U)(t_1^q) \to A(U)(\sigma)$ that keeps $\nu$ and has $\nu(\varphi_A(y) - y) \ge \nu(y) + \varepsilon$ (Lemma 9.4.3, part 3). Put $\Psi = \varphi_A^{-1}$. For $y' = \varphi_A(y)$,
$$\nu(\Psi(y') - y') = \nu(y - \varphi_A(y)) \ge \nu(y) + \varepsilon = \nu(y') + \varepsilon.$$
The map $\Psi$ is a field embedding that keeps $\nu$, so it is an isometry. It extends by continuity to a field embedding $\hat\Psi$ of the closure of $A(U)(\sigma)$ in $\mathbb{M}$ into the closure of $A(U)(t_1^q)$, which lies in $\hat F$. The inequality passes to the limit: for $y \ne 0$ and $y_n \to y$, $\nu(y_n) = \nu(y)$ for large $n$. So $\nu(\hat\Psi(y) - y) \ge \nu(y) + \varepsilon$, and $\hat\Psi$ fixes $A(U)$.

Suppose that $t_1$ lies in the closure of $A(U)(\sigma)$, and put $w = \hat\Psi(t_1)$. By the proof of Proposition 9.27.28, part 3, $A(U) \subseteq F_q'^h$, and $F'_q$ is dense in $F_q'^h$ by (S2). So $w$ lies in the closure of $A(U)(t_1^q)$, which lies in the closure of $F'_q$. For $c \in A(U)$ we have $\hat\Psi(t_1 - c) = w - c$, so
$$\nu(t_1 - w) = \nu\bigl((t_1 - c) - \hat\Psi(t_1 - c)\bigr) \ge \nu(t_1 - c) + \varepsilon.$$
The supremum over $c$ gives $\nu(t_1 - w) \ge \operatorname{dist}(t_1, A(U)) + \varepsilon$. By Proposition 9.29.2, part 4, $\nu(t_1 - w) < \rho_q$. So $\varepsilon < W_q$. This proves the first claim by contraposition. Last, $F \subseteq h(K_0(\sigma, t_2))$ would put $t_1$ in the closure of $K_0(\sigma, t_2)$ by (S2), and this closure lies in the closure of $A(U)(\sigma)$, since $t_2 \in A(U)$.

(3) $\rho_q \le \rho_p \le \delta^{ac}$ by Proposition 9.29.2, parts 2 and 3. So $W_q \le \delta^{ac} - \operatorname{dist}(t_1, A(U)) = \varepsilon_0$. Since $\rho_q$ is nonincreasing, so is $W_q$. If $W_q = 0$, each $\varepsilon > 0$ satisfies $\varepsilon \ge W_q$, and part 2 applies.

(4) $0 \in A(U)$ gives $\operatorname{dist}(t_1, A(U)) \ge \nu(t_1)$. $\square$

What does this say? The valued isomorphism of Lemma 9.4.3 holds on the whole open ball of radius $q\delta^{ac}$ around $t_1^q$. But for $\sigma$ in this ball, with $x$ and $t_2$ kept, $F$ can lie in $h(K_0(\sigma, t_2))$ only in the shell
$$q\delta^{ac} < \nu(\sigma - t_1^q) < q\delta^{ac} + W_q.$$
The condition $\varepsilon < W_q$ is only necessary. Nothing shows that it is sufficient, so the shell is the region that this argument does not exclude. Its width is at most the level $0$ gap $\varepsilon_0$. If $\rho_q = \operatorname{dist}(t_1, A(U))$, the shell is empty, and this form of a "Theorem 9.4.6 with a purely inseparable twist" is impossible at the level $q$.

### Part C. The dependent Artin-Schreier defect at the level $p$

Far outside the shell, a perturbation of $t_1^p$ turns the purely inseparable step $F/F'_p$ into a separable step, with the same M at the bottom. We make this explicit with an Artin-Schreier term. Recall Definition 9.25.3: an immediate Artin-Schreier extension $L(\theta)/L$ of degree $p$ of a henselian field $L$ of rank one with the residue field $k$ is dependent if its distance $\operatorname{dist}(\theta, L)$ is $< 0$, and independent if the distance is $0$.

**Proposition 9.29.5 (the inseparable descent at the level $p$ is an ascent along a dependent Artin-Schreier defect).** Let $F$ be data of T5-R with $F \not\subseteq \operatorname{cl}(t_2)$, for example a field of (O2). Let $\lambda \in K_0^\times$ with
$$\varepsilon := (p - 1)\nu(\lambda) + \nu(t_1) - p\delta^{ac} > \rho_p - \nu(t_1). \qquad (\star)$$
Such $\lambda$ exist, since the value group $\Gamma$ of $K_0$ is not bounded above. By Proposition 9.29.2, part 4, $\rho_p > \nu(t_1)$, so $(\star)$ gives $\varepsilon > 0$. Put
$$\sigma = t_1^p - \lambda^{p-1}t_1 \in F, \qquad E_\sigma = K_0(\sigma, t_2) \subseteq F, \qquad y = t_1/\lambda.$$

1. M($E_\sigma$) holds if and only if M($F'_p$) holds.
2. $\operatorname{dist}(t_1, E_\sigma) = \rho_p$, and the supremum is not attained.
3. $F = E_\sigma(y)$ with $y^p - y = \sigma/\lambda^p \in E_\sigma$. So $F/E_\sigma$ is an Artin-Schreier extension of degree $p$, $t_1 \notin h(E_\sigma)$, and $F^h = h(E_\sigma)(y)$ is an immediate Artin-Schreier extension of degree $p$ of $h(E_\sigma)$. So $F^h/h(E_\sigma)$ is an Artin-Schreier defect extension.
4. $\operatorname{dist}(y, h(E_\sigma)) = \rho_p - \nu(\lambda) < 0$. So $F^h/h(E_\sigma)$ is dependent in the sense of Definition 9.25.3, and also in the sense of [Kuh10b, Section 4.1]: the element $\eta = \sigma^{1/p}/\lambda$ has $\eta^p \in h(E_\sigma)$ and $\nu(y - \eta) > \operatorname{dist}(y, h(E_\sigma))$.
5. So, for each $\lambda$ with $(\star)$, the statement "M($F'_p$) implies M($F$)" is equivalent to the statement "M($E_\sigma$) implies M($F$)", the ascent of M along the dependent Artin-Schreier defect extension $F/E_\sigma$.

Status: a result of this project from the round 22 research notes, checked by the referee report on them. The notes call it a theorem, and we call it a proposition, as the referee report suggests. We apply the repairs of the citations in part 4: the definition of a dependent extension is in [Kuh10b, Section 4.1], display (4.2), and not in the statement after [Kuh10b, Proposition 4.2] (Corollary 4.3 of arXiv 1003.5639v1), which the notes cite by mistake. That statement says only that a field with no proper immediate purely inseparable extension has no dependent Artin-Schreier defect extension. The characterization by distances is [Kuh10b, Lemma 4.1, Proposition 4.2, Lemma 2.14 and Corollary 2.30], and its rank one form is Definition 9.25.3. The explicit element $\eta$ in part 4 comes from the referee report. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* First, $\nu(\sigma - t_1^p) = \nu(\lambda^{p-1}t_1) = (p - 1)\nu(\lambda) + \nu(t_1) = p\delta^{ac} + \varepsilon$, with $\varepsilon > 0$.

(1) This is Proposition 9.29.4, part 1, with $q = p$.

(2) Let $\varphi \colon F'_p \to E_\sigma$ be the valued $U$-isomorphism of part 1. By Lemma 9.4.3, part 3, $\nu(\varphi(c') - c') \ge \nu(c') + \varepsilon$ for $c' \in F'_p$. As in the proof of Proposition 9.29.4, part 2, also $\nu(\varphi^{-1}(c) - c) \ge \nu(c) + \varepsilon$ for $c \in E_\sigma$. Let $c \in E_\sigma$. If $\nu(t_1 - c) \le \nu(t_1)$, then $\nu(t_1 - c) < \rho_p$. Otherwise $\nu(c) = \nu(t_1)$, and $c' = \varphi^{-1}(c) \in F'_p$ has $\nu(c - c') \ge \nu(t_1) + \varepsilon > \rho_p$ by $(\star)$. If $\nu(t_1 - c) \ge \rho_p$, then $\nu(t_1 - c') \ge \rho_p$, against Proposition 9.29.2, part 4. So $\nu(t_1 - c) < \rho_p$ in all cases. Conversely, let $c' \in F'_p$ with $\nu(t_1) < \nu(t_1 - c') < \rho_p$. Then $\nu(c') = \nu(t_1)$, and $c = \varphi(c')$ has $\nu(c - c') \ge \nu(t_1) + \varepsilon > \rho_p > \nu(t_1 - c')$. So $\nu(t_1 - c) = \nu(t_1 - c')$. Since $\rho_p > \nu(t_1)$ and $\rho_p$ is not attained, such $c'$ exist with $\nu(t_1 - c')$ as close to $\rho_p$ as we like. So $\operatorname{dist}(t_1, E_\sigma) = \rho_p$, and it is not attained.

(3) We compute $y^p - y = (t_1^p - \lambda^{p-1}t_1)/\lambda^p = \sigma/\lambda^p$. The field $E_\sigma(y)$ contains $x$, $t_1 = \lambda y$ and $t_2$, so it is $F$. By part 2 the distance $\operatorname{dist}(t_1, E_\sigma)$ is finite, so $t_1$ is not in the closure of $E_\sigma$, and by (S2) $t_1 \notin h(E_\sigma)$. So $y \notin h(E_\sigma)$. An Artin-Schreier polynomial $X^p - X - a$ with no root in a field is irreducible over it: its roots are $y + j$ with $j \in \mathbb{F}_p$, and a factor of degree $d$ with $0 < d < p$ would have the coefficient $-(dy + j')$ with $j' \in \mathbb{F}_p$, which would put $y$ in the field. So $[F : E_\sigma] = p$ and $[h(E_\sigma)(y) : h(E_\sigma)] = p$. The field $h(E_\sigma)(y)$ is algebraic over a henselian field, so it is henselian. It contains $F$ and lies in $F^h$, so it is $F^h$. It is immediate over $h(E_\sigma)$ by (S1). An immediate extension of degree $p$ of a henselian field has the defect $p$.

(4) For $c \in h(E_\sigma)$ we have $y - c/\lambda = (t_1 - c)/\lambda$, and $c \mapsto c/\lambda$ is a bijection of $h(E_\sigma)$. By (S2) and part 2, $\operatorname{dist}(y, h(E_\sigma)) = \operatorname{dist}(t_1, E_\sigma) - \nu(\lambda) = \rho_p - \nu(\lambda)$. We show $\nu(\lambda) > \rho_p$. By $(\star)$, $(p - 1)\nu(\lambda) > p\delta^{ac} + \rho_p - 2\nu(t_1)$. With $\rho_p \le \delta^{ac}$ (Proposition 9.29.2, part 2) and $p \ge 2$,
$$(p - 1)(\nu(\lambda) - \rho_p) > p\delta^{ac} - (p - 2)\rho_p - 2\nu(t_1) \ge 2(\delta^{ac} - \nu(t_1)) > 0,$$
since $\delta^{ac} \ge \rho_p > \nu(t_1)$. So the distance is $< 0$, and the extension is dependent by Definition 9.25.3.

For the form of [Kuh10b], let $\eta = \sigma^{1/p}/\lambda \in \mathbb{M}$. Then $\eta^p = \sigma/\lambda^p = y^p - y \in h(E_\sigma)$, and $(y - \eta)^p = y^p - \eta^p = y$. So $\nu(y - \eta) = \nu(y)/p = (\nu(t_1) - \nu(\lambda))/p$. This is larger than $\rho_p - \nu(\lambda)$ if and only if $(p - 1)\nu(\lambda) > p\rho_p - \nu(t_1)$. By $(\star)$ and $\delta^{ac} \ge \rho_p$,
$$(p - 1)\nu(\lambda) > p\delta^{ac} + \rho_p - 2\nu(t_1) \ge p\rho_p - \nu(t_1) + (\rho_p - \nu(t_1)) > p\rho_p - \nu(t_1).$$
So $\nu(y - \eta) > \operatorname{dist}(y, h(E_\sigma))$. In particular $\eta \notin h(E_\sigma)$, so $h(E_\sigma)(\eta)/h(E_\sigma)$ is purely inseparable of degree $p$. By [Kuh10b, Lemma 2.21, part 2], as in the proof of [Kuh10b, Proposition 4.2], it is immediate. This is the condition (4.2) of [Kuh10b] that defines a dependent extension.

(5) This follows from part 1, since $F$ is the same field in both statements. $\square$

We record a consistency check. By Proposition 9.29.4, part 4, $W_p \le \rho_p - \nu(t_1)$, and $(\star)$ asks $\varepsilon > \rho_p - \nu(t_1)$. So $\varepsilon > W_p$, and Proposition 9.29.4, part 2, also gives $t_1 \notin h(E_\sigma)$, in agreement with part 3. The band $W_p \le \varepsilon \le \rho_p - \nu(t_1)$ is covered by Proposition 9.29.4, part 2, but not by the distance formula of part 2.

**Remark 9.29.6 (the link with Kuhlmann's deformation).** Proposition 9.29.5 is the analogue, inside $F$, of the deformation of [Kuh10b, Proposition 4.3 and Section 4.2]. It is not an instance of it. Kuhlmann starts from a field $K$, an immediate purely inseparable extension $K(\eta)/K$ of degree $p$ with $\eta$ not in the completion of $K$ and $\epsilon = \operatorname{dist}(\eta, K)$, and an element $b \in K^\times$ with $(p - 1)\nu(b) + \nu(\eta) > p\epsilon$, which is the condition (4.3) of [Kuh10b]. He gets a root $\theta$ of $X^p - X - (\eta/b)^p$ with $\operatorname{dist}(\theta, K) = \operatorname{dist}(\eta, K) - \nu(b)$, and $K(\theta)/K$ is dependent. So Kuhlmann keeps the base $K$ and adjoins a new element. Proposition 9.29.5 changes the base instead, from $F'_p$ to the isomorphic copy $E_\sigma$ inside $F$, and it keeps the top field $F$. The formula $\operatorname{dist}(y, h(E_\sigma)) = \rho_p - \nu(\lambda)$ has the form of Kuhlmann's formula with $b = \lambda$, and $(\star)$ is stronger than (4.3) with $\epsilon = \rho_p$, since $\delta^{ac} \ge \rho_p > \nu(t_1)$. In the language of cuts of [Kuh10b, Section 4.1], the distance of $F^h/h(E_\sigma)$ is the cut $(\rho_p - \nu(\lambda))^-$. The element $\sigma^{1/p}$ plays for $E_\sigma$ the role that $t_1$ plays for $F'_p$. Kuhlmann describes the deformation of Proposition 4.4 informally in Section 4.2, and we do not claim a formal statement there that dependent extensions are "derived from" purely inseparable ones.

Status: a remark of this project from the round 22 research notes, checked by the referee report on them. We apply its repair: the notes call Proposition 9.29.5 an instance of a classical passage, and the referee report shows that it is the analogue of [Kuh10b, Proposition 4.3], not an instance.

This statement is not in Lean.

The same construction works at each level $q$. We do not know the type of the resulting extension, since it is not an Artin-Schreier extension of degree $p$ when $q > p$.

**Proposition 9.29.7 (the construction at the level $q$).** Let $F$ be data of T5-R with $F \not\subseteq \operatorname{cl}(t_2)$, let $q = p^l$ with $l \ge 1$, and let $\lambda \in K_0^\times$ with
$$\varepsilon_q := (q - 1)\nu(\lambda) + \nu(t_1) - q\delta^{ac} > \rho_q - \nu(t_1).$$
Put $\sigma_q = t_1^q - \lambda^{q-1}t_1$ and $E_{\sigma_q} = K_0(\sigma_q, t_2) \subseteq F$.

1. $E_{\sigma_q}$ is valued isomorphic to $F'_q$ over $U$. So M($E_{\sigma_q}$) holds if and only if M($F'_q$) holds.
2. $\operatorname{dist}(t_1, E_{\sigma_q}) = \rho_q$, not attained, and $t_1 \notin h(E_{\sigma_q})$.
3. The roots of $X^q - \lambda^{q-1}X - \sigma_q$ are the elements $t_1 + \lambda\zeta$ with $\zeta \in \mathbb{F}_q$. So $F/E_{\sigma_q}$ is a Galois extension of degree $q$ with a group isomorphic to $(\mathbb{F}_q, +)$, and $F^h/h(E_{\sigma_q})$ is a nontrivial immediate Galois extension whose group is a subgroup of $(\mathbb{F}_q, +)$.

Status: a result of this project. The round 22 research notes state it as a remark without proof. The referee report on them asks for a proof or for the mark "unproved", and indicates the proof, which is that of Proposition 9.29.5, parts 2 and 3, at the level $q$. We give this proof here. The referee report has not checked it, and the proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* By Proposition 9.29.2, part 4, $\rho_q > \nu(t_1)$, so $\varepsilon_q > 0$, and $\nu(\sigma_q - t_1^q) = (q - 1)\nu(\lambda) + \nu(t_1) = q\delta^{ac} + \varepsilon_q$.

(1) This is Proposition 9.29.4, part 1.

(2) The proof of Proposition 9.29.5, part 2, applies word for word, with $q$, $\rho_q$, $\varepsilon_q$ and $F'_q$ in place of $p$, $\rho_p$, $\varepsilon$ and $F'_p$, and with Proposition 9.29.2, part 4, at the level $q$. The condition on $\varepsilon_q$ gives $\nu(t_1) + \varepsilon_q > \rho_q$, which is the inequality used there. Since the distance is finite, $t_1$ is not in the closure of $E_{\sigma_q}$, and $t_1 \notin h(E_{\sigma_q})$ by (S2).

(3) For $\zeta \in \mathbb{F}_q$ we have $(t_1 + \lambda\zeta)^q - \lambda^{q-1}(t_1 + \lambda\zeta) = t_1^q + \lambda^q\zeta^q - \lambda^{q-1}t_1 - \lambda^q\zeta = \sigma_q$, since $\zeta^q = \zeta$. These are $q$ distinct roots, so they are all the roots, and the polynomial is separable. They lie in $F$, since $\mathbb{F}_q \subseteq k$. So $F = E_{\sigma_q}(t_1)$ is the splitting field of a separable polynomial over $E_{\sigma_q}$, hence Galois. The element $t_1$ is transcendental over $U$, and $\sigma_q$ is a polynomial of degree $q$ in $t_1$ over $U$, so $[U(t_1) : U(\sigma_q)] = q$. Each $g$ in the group sends $t_1$ to $t_1 + \lambda\zeta_g$, and $g \mapsto \zeta_g$ is an injective homomorphism into $(\mathbb{F}_q, +)$, since $g$ fixes $\lambda$ and $\mathbb{F}_q$. The group has order $q$, so the map is an isomorphism. The field $F^h = h(E_{\sigma_q})(t_1)$ is Galois over $h(E_{\sigma_q})$ with a group that restricts injectively to a subgroup of the group of $F/E_{\sigma_q}$. It is nontrivial by part 2, and immediate by (S1). $\square$

Now we restate the inseparable descent at the level $p$ in these terms.

**Corollary 9.29.8 (Question 9.27.26 at the level $p$).** Let $F$ be a field of Question 9.27.26 with $F \not\subseteq \operatorname{cl}(t_2)$. This holds for each field of cell 4 with $\tau(F) = 2$, by Definition 9.8.1, and for each field with $F \not\subseteq \operatorname{cl}(t_1) \cup \operatorname{cl}(t_2)$.

1. For each $\lambda$ with $(\star)$, Question 9.27.26 at $q = p$ has a positive answer for $F$ if and only if M($E_\sigma$) implies M($F$). Here $F/E_\sigma$ is separable of degree $p$, $E_\sigma$ is valued isomorphic to $F'_p$, and $F^h/h(E_\sigma)$ is a dependent Artin-Schreier defect extension.
2. If $F$ lies in (O2), then M($F$) fails (Remark 9.19.1). So a positive answer at $F$ and $q = p$ says that M($F'_p$) fails, equivalently that M($E_\sigma$) fails for each $\lambda$ with $(\star)$.
3. Let $q = p^l$ with $l \ge 1$. Consider a perturbation $\sigma$ of $t_1^q$ in the open ball of Lemma 9.4.3, with $x$ and $t_2$ kept: $\sigma \in \mathbb{M}$ with $\nu(\sigma - t_1^q) = q\delta^{ac} + \varepsilon$ and $\varepsilon > 0$. The route of the proof of Theorem 9.4.6, from M($F'_q$) through the valued isomorphism onto $K_0(\sigma, t_2)$ and then Lemma 3.45.8, can reach $F$ only if $\varepsilon < W_q$.

Status: a result of this project from the round 22 research notes, checked by the referee report on them. We apply its repair of scope in part 3: the statement concerns only perturbations of $t_1^q$ that keep $x$ and $t_2$, in the open ball of Lemma 9.4.3. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Proposition 9.29.5, parts 3 to 5. (2) Remark 9.19.1, and Proposition 9.29.5, part 1. (3) Proposition 9.29.4, part 2. $\square$

### Part D. The window and the level $0$ gap

**Remark 9.29.9 (a link between the window and the uniform estimate).** Proposition 9.29.4, part 3, bounds the window by the level $0$ gap: $W_q \le \varepsilon_0 = \delta^{ac} - \operatorname{dist}(t_1, A(U))$ for each $q$. Proposition 9.29.11, part 5, below records the same bound in the setting of FIN. Let $F$ lie in (O2) with FIN at $U$. Then $\varepsilon_0 > 0$ by Lemma 9.18.10, part 2, with $N = A(U)$. So this bound does not exclude the shell of Proposition 9.29.4. Whether the shell is nonempty is Question 9.29.10.

Status: a remark of this project from the round 22 research notes, checked by the referee report on them.

This statement is not in Lean.

**Question 9.29.10 (is the window open?).** Let $F$ lie in (O2), and let $M_0 = \hat F^p(x, t_2)$ be the kernel of the continuous extension of $\partial_1$ (Proposition 9.16.10, part 2). Is
$$\operatorname{dist}(t_1, M_0) > \operatorname{dist}(t_1, A(U))?$$
By Proposition 9.29.2, part 1, this asks whether $\rho_p > \operatorname{dist}(t_1, A(U))$, that is, whether $W_p > 0$.

Status: open. It comes from the round 22 research notes, and the referee report on them found it well posed and gave the form with $M_0$. If the answer is no, then $W_q = 0$ for each $q$, since $0 \le W_q \le W_p$, and the perturbation route of Proposition 9.29.4 is closed at every level.

This statement is not in Lean.

We know the chain
$$\operatorname{dist}(t_1, A(U)) \le \operatorname{dist}(t_1, \hat S_L) \le \rho_p \le \delta^{ac},$$
since $A(U) \subseteq S_L$ (Theorem 9.16.2, part 2) and $\hat S_L \subseteq M_0$ (Proposition 9.16.10, part 2). Under FIN, $\operatorname{dist}(t_1, A(U)) < \delta^{ac}$ (Proposition 9.27.24, part 4), so the interval that contains $\rho_p$ has positive length. Lemma 9.19.15 says that $\hat S_L$ meets $F^h$ only in $A(U)$, but this does not decide the distance. A positive answer needs an element of $M_0$ that is closer to $t_1$ than each element of $A(U)$. Natural candidates are elements of $\hat F^p(x, t_2)$ built from $p$-th powers of approximants of $t_1$ in $F$. Such elements are not in $A(U)$.

### Part E. The uniform estimate under FIN

Remark 9.18.12, part 2, asks for an estimate of the Frobenius levels that is uniform in $q$. Under FIN we can say exactly what such an estimate is, and what it gives. Let $F$ lie in (O2) with FIN at $U$. By Proposition 9.19.3, $A(U) = h(K_0(V))$ for some $V$, so $A(U)$ is a finite piece, and the numbers $\varepsilon_l = \varepsilon_l(A(U))$ of Proposition 9.19.13 are defined. The estimate is

(UE) there is a constant $C$ with $p^{-l}\operatorname{dist}(t_1^{p^l}, A(U)) \ge \delta^{ac} - C/p^l$ for each $l \ge 0$, that is, $\sup_l\varepsilon_l \le C$.

**Proposition 9.29.11 (what (UE) is, and what it gives).** Let $F$ lie in (O2) with FIN at $U$.

1. $\varepsilon_0 > 0$, $\varepsilon_l \ge 0$ and $\varepsilon_{l+1} \le p\varepsilon_l$ for each $l$. Also $\varepsilon_l = o(p^l)$. The condition (UE) is regime (i) of the paragraph after Proposition 9.19.13, read at the base $A(U)$ in place of $U^h$. The bound $\varepsilon_l = o(p^l)$ excludes regime (iii) at $A(U)$, and the condition (UE) excludes regime (ii) and also the unbounded case in which $\varepsilon_l$ does not tend to infinity.
2. The numbers $\varepsilon_l$ depend only on $t_1$, $A(U)$ and $\delta^{ac}$. So they are the same for $F$, for the field $F_V$ of Proposition 9.19.3, and for each field $F_N$ of Proposition 9.19.9. For $F'_q$ with $q = p^{l_q}$, in the formal sense of Lemma 9.27.22, the number at the level $l$ is $\varepsilon_{l + l_q}$, a shift. The condition (UE) and the regime do not change under this shift.
3. $\varepsilon_l = 0$ if and only if (UF$_q$) holds with $q = p^l$, and then M($F'_q$) holds. If Question 9.27.26 has a positive answer for $F$ at the level $q$, then $\varepsilon_l > 0$.
4. The condition (UE) does not by itself give $\varepsilon_l = 0$ for some $l$. We know no way to get (UF$_q$) or M($F'_q$) from (UE).
5. $W_q \le \varepsilon_0$ for each $q$. The condition (UE) gives no information on $W_q$.

Status: a result of this project from the round 22 research notes, checked by the referee report on them. We apply its repairs. Part 1 says that (UE) is regime (i), and not "exactly the exclusion of regime (ii)": the regimes are cases a priori, not a partition, and the oscillating unbounded case lies in none of them (Exercise 5). Part 2 records the shift for $F'_q$. Part 4 is stated only in its formal form: no field of (O2) with (UE) is known, and (O2) may be empty. The bound $\varepsilon_l = o(p^l)$ comes from Proposition 9.19.13, part 2. It was relative to [Ax70, p. 417] through that part, and it no longer needs [Ax70], since that part now rests on Theorem 9.17.12, part 3. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* (1) Proposition 9.19.13, part 1, with $N = A(U)$, gives $\varepsilon_l \ge 0$ and $\varepsilon_{l+1} \le p\varepsilon_l$. Lemma 9.18.10, part 2, with $N = A(U)$, gives $\operatorname{dist}(t_1, A(U)) < \delta^{ac}$, that is $\varepsilon_0 > 0$. The direction "FIN gives $\varepsilon_l(N) = o(p^l)$ for $N = A(U)$" of Proposition 9.19.13, part 2, excludes $\varepsilon_l \ge cp^l$ with $c > 0$, that is regime (iii). The condition $\sup_l\varepsilon_l < \infty$ is the definition of regime (i). A sequence with $\varepsilon_l = o(p^l)$ that is not bounded either tends to infinity, which is regime (ii), or has $\limsup\varepsilon_l = \infty$ and $\liminf\varepsilon_l < \infty$. The condition (UE) excludes both.

(2) The definition of $\varepsilon_l$ uses only $t_1$, $A(U)$ and $\delta^{ac}$. Proposition 9.19.3, part 5, gives $A_{F_V}(K_0(V)) = A(U)$, and $K_0(V)^{ac} = U^{ac}$, so $\delta^{ac}$ is the same. Proposition 9.19.9, part 5, gives the same for $F_N$. For $F'_q$, Lemma 9.27.22, parts 1 and 2, gives the base $A(U)$ and the number $q\delta^{ac}$ in place of $\delta^{ac}$, with $t_1^q$ in place of $t_1$. So the number at the level $l$ is
$$p^l \cdot q\delta^{ac} - \operatorname{dist}\bigl((t_1^q)^{p^l}, A(U)\bigr) = p^{l + l_q}\delta^{ac} - \operatorname{dist}(t_1^{p^{l + l_q}}, A(U)) = \varepsilon_{l + l_q}.$$
A shift does not change boundedness or the behaviour at infinity.

(3) By definition, (UF$_q$) is the equality $\operatorname{dist}(t_1^q, A(U)) = q\delta^{ac}$, that is $\varepsilon_l = 0$. Under FIN, $A(U)$ is a finite piece, so Proposition 9.27.24, part 3, gives M($F'_q$). If Question 9.27.26 has a positive answer for $F$ at the level $q$, then Proposition 9.27.24, part 5, says that (UF$_q$) fails.

(4) A bounded sequence of nonnegative numbers need not vanish anywhere. The only known ways to M($F'_q$) on (O2) go through (UF$_q$ at $N$) for a finite piece $N$ (Proposition 9.27.24, part 3), and (UE) does not give it.

(5) This is Proposition 9.29.4, part 3. $\square$

So the uniform estimate under FIN has a smaller role than Remark 9.18.12, part 2, suggests. This is a reading of Proposition 9.29.11, not a further result. Remark 9.18.12 needed the estimate to prove $\delta^* = \delta^{ac}$ for the fixed generator $t_2$. Under FIN, the base $A(U)$ already has no gap (Proposition 9.19.9, part 5), so (UE) only adds a rate. The statement that would feed M through Proposition 9.27.24 is the vanishing $\varepsilon_l = 0$ at one level. It is stronger than (UE), and on (O2) a positive answer to Question 9.27.26 excludes it.

Can the Frobenius heights of approximants grow in a controlled way? The next example shows the pattern of the numbers $\varepsilon_l$ in a Hahn field. It is a valuation-theoretic illustration only.

**Example 9.29.12 (Frobenius heights of approximants in a Hahn field).** Let $k$ be the algebraic closure of $\mathbb{F}_p$. It is countable and perfect. Let $H = k((u^{\mathbb{Q}}))$ be the Hahn field with the $u$-adic valuation $\nu$, of rank one, and let $L = h(k(u))$, taken inside $k((u)) \subseteq H$. Fix $\delta \in \mathbb{Z}$ and integers $g_n \ge 1$ for $n \ge 1$ with $p \nmid g_n$, $g_{n+1} < pg_n$ and $g_n/p^n \to 0$. Put $r_n = \delta - g_n/p^n$. Then $r_1 < r_2 < \cdots$ and $r_n \to \delta$. For a sequence $(a_n)$ in $k^\times$ put $t = \sum_{n \ge 1}a_nu^{r_n} \in H$.

1. $\operatorname{dist}(t, L^{1/p^l}) = r_{l+1}$ for each $l \ge 0$, and it is attained. Equivalently $\operatorname{dist}(t^{p^l}, L) = p^lr_{l+1}$.
2. $\operatorname{dist}(t, L^{perf}) = \delta$, and it is not attained, where $L^{perf} = \bigcup_lL^{1/p^l}$.
3. For all sequences $(a_n)$ outside a countable set, $t$ is transcendental over $L$, $\operatorname{dist}(t, L^{ac}) = \delta$, and $\nu(t - a) < \delta$ for each $a \in L^{ac}$.
4. For such $t$: $\operatorname{dist}(t, L^{1/p^l}) < \operatorname{dist}(t, L^{ac})$ for each $l$, and $\operatorname{dist}(t, L^{perf}) = \operatorname{dist}(t, L^{ac})$. The distance at each finite level is attained, and its value $r_{l+1}$ is not in the value group $p^{-l}\mathbb{Z}$ of $L^{1/p^l}$. So $L^{1/p^l}(t)/L^{1/p^l}$ is not immediate, and $t$ has no approximation type over $L^{1/p^l}$ in the sense of Lemma 9.6.1 and Lemma 9.16.11.
5. $\varepsilon'_l := p^l\operatorname{dist}(t, L^{ac}) - \operatorname{dist}(t^{p^l}, L) = g_{l+1}/p$. With $g_n = 1$ this is the constant $1/p$, bounded and never $0$. With $g_n = np + 1$ it is $l + 1 + 1/p$, which tends to infinity and is $o(p^l)$.

Status: a result of this project from the round 22 research notes, checked by the referee report on them. Parts 1, 2, 3 and 5 are as in the notes. Part 4 is the repaired form that the referee report asks for. The notes claim that $t$ has algebraic type over each $L^{1/p^l}$ in the sense of Lemma 9.6.1, and that the model is compatible with the properties of (O2). This is wrong as worded, and Remark 9.29.13 explains why. The model is not immediate at the finite levels, and so it does not model (O2). The facts on Hahn fields are standard. The proof in this section has not had an outside reading.

This statement is not in Lean.

*Proof.* The sequence $r_n$ increases strictly if and only if $g_{n+1}/p^{n+1} < g_n/p^n$, that is $g_{n+1} < pg_n$. It tends to $\delta$ since $g_n/p^n \to 0$. The support of $t$ is an increasing sequence, so it is well ordered, and $t \in H$. Since $p \nmid g_n$ and $\delta \in \mathbb{Z}$, the number $r_n = (\delta p^n - g_n)/p^n$ has the exact denominator $p^n$.

(1) $L \subseteq k((u))$, and $k$ is perfect, so $L^{1/p^l} \subseteq k((u^{1/p^l}))$. So each $c \in L^{1/p^l}$ has its support in $p^{-l}\mathbb{Z}$. For $n \ge l + 1$ we have $r_n \notin p^{-l}\mathbb{Z}$. The exponents $r_n$ are distinct, so the coefficient of $u^{r_{l+1}}$ in $t - c$ is $a_{l+1} \ne 0$, and $\nu(t - c) \le r_{l+1}$. The partial sum $c_l = \sum_{n \le l}a_nu^{r_n}$ lies in $k(u^{1/p^l}) = k(u)^{1/p^l} \subseteq L^{1/p^l}$, and $\nu(t - c_l) = r_{l+1}$. The Frobenius map $y \mapsto y^{p^l}$ carries $L^{1/p^l}$ onto $L$ and multiplies values by $p^l$.

(2) Each $c \in L^{perf}$ lies in some $L^{1/p^l}$, so $\nu(t - c) \le r_{l+1} < \delta$ by part 1. The numbers $r_{l+1}$ increase to $\delta$.

(3) The field $H$ is algebraically closed. Indeed, $H$ is maximal [Kap42], so a finite extension of $H$ has no defect [Kuh-book], and its ramification index and residue degree are $1$, since $\mathbb{Q}$ is divisible and $k$ is algebraically closed. So $L^{ac}$ can be taken inside $H$, and it is countable, since $k$ is countable. Suppose that some $a \in L^{ac}$ has $\nu(t - a) \ge \delta$. Then the coefficients of $a$ at the exponents below $\delta$ are those of $t$: the coefficient $a_n$ at $r_n$, and $0$ elsewhere. So each $a$ determines at most one sequence $(a_n)$. The set of sequences for which such an $a$ exists is countable, while $(k^\times)^{\mathbb{N}}$ is uncountable. For the other sequences, $\nu(t - a) < \delta$ for each $a \in L^{ac}$. So $t \notin L^{ac}$, and $\operatorname{dist}(t, L^{ac}) \le \delta$. Since $L^{perf} \subseteq L^{ac}$, part 2 gives $\operatorname{dist}(t, L^{ac}) \ge \delta$.

(4) The inequalities follow from parts 1 to 3, since $r_{l+1} < \delta$. The value group of $L$ is $\mathbb{Z}$, so that of $L^{1/p^l}$ is $p^{-l}\mathbb{Z}$. The element $t - c_l$ of $L^{1/p^l}(t)$ has the value $r_{l+1} \notin p^{-l}\mathbb{Z}$. So the extension is not immediate, and $\nu(t - L^{1/p^l})$ has the largest element $r_{l+1}$. Lemma 9.16.11 needs that this set has no largest element, and an approximation type in the sense of Lemma 9.6.1 is the type of a pseudo Cauchy sequence without a limit in the base, which needs the same.

(5) $p^l\delta - p^lr_{l+1} = p^lg_{l+1}/p^{l+1} = g_{l+1}/p$. For $g_n = np + 1$: $p \nmid g_n$; $(n + 1)p + 1 < p(np + 1)$ for $n \ge 1$, since $np(p - 1) \ge 2 > 1$; and $g_n/p^n \to 0$. Then $g_{l+1}/p = ((l + 1)p + 1)/p = l + 1 + 1/p$. $\square$

**Remark 9.29.13 (why the example does not model (O2)).** Let $F$ be data of T5-R, and let $q = p^l$. The map $y \mapsto y^{1/q}$ is a field isomorphism of $F^h$ onto $(F^h)^{1/q}$ that multiplies values by $1/q$ and carries $K_0$ onto $K_0^{1/q}$. So $(F^h)^{1/q}$ is immediate over $K_0^{1/q}$, by (S1). It contains $t_1$ and $A(U)^{1/q}$. The distance $\operatorname{dist}(t_1, A(U)^{1/q}) = q^{-1}\operatorname{dist}(t_1^q, A(U))$ is at most $\delta^{ac} < \infty$. So Lemma 9.29.1, with $M = A(U)^{1/q}$ and $\Omega = (F^h)^{1/q}$, says that this distance is never attained. Each value $\nu(t_1 - c)$ with $c \in A(U)^{1/q}$ lies in the value group of $A(U)^{1/q}$, and the type notions of Section 9.6 apply, as in Lemma 9.18.10, part 2, and Proposition 9.27.24, part 2. In Example 9.29.12 the situation is the opposite. The distance at each finite level is attained, and $\varepsilon'_l \ne 0$ comes from the growth of the value group: the value $r_{l+1}$ has a new denominator $p^{l+1}$. This mechanism is impossible for the pair $(A(U), t_1)$ of a datum of T5-R. So the naive reading of the example, that $t_1$ has algebraic type at each finite level and that the model has the properties that the handbook proves on (O2), fails. The example has only a weaker property that looks the same, the metric inequality of part 4. It does not show that (UE) needs input beyond the known properties of $(A(U), t_1)$ on (O2). A model in an immediate setting, over a base whose value group is already $p$-divisible, with $t$ of immediate type at each level, would be needed for that, and we do not have one.

Status: a remark of this project. It records the reason, given in the referee report on the round 22 research notes, why part 4 of the example in the notes is wrong as worded and why the reading after it overclaims.

This statement is not in Lean.

### Part F. Why the route through $F'_q$ is dropped

**Remark 9.29.14 (what Parts A to E give for (O2), FIN and M).**

1. (The passage $F'_q \subset F$.) The density question is settled: $F'_q$ is never dense in $F$ when $F \not\subseteq \operatorname{cl}(t_2)$ (Proposition 9.27.28), so Question 3.45.16 does not bear on Question 9.27.26. The closure of $F'_p$ is the kernel $M_0$ of $D$ (Proposition 9.29.2). For perturbations of $t_1^q$ that keep $x$ and $t_2$, in the open ball of Lemma 9.4.3, the analogue of Theorem 9.4.6 across $F/F'_q$ is not available outside a shell of width $W_q \le \varepsilon_0$ (Proposition 9.29.4). Far from $t_1^p$, a perturbation trades the purely inseparable step for a separable one with the same M at the bottom, and the step is a dependent Artin-Schreier defect extension (Proposition 9.29.5). So Question 9.27.26 at the level $p$ is, field by field, the ascent of M along one dependent Artin-Schreier defect extension $F/E_\sigma$ with $E_\sigma \cong F'_p$ (Corollary 9.29.8).
2. (A reading, not a checked claim.) We know no result of the handbook that moves M along a defect extension. Lemma 3.45.8 works inside a henselization, which is not a defect extension, and Theorem 9.4.6 uses a transcendental element $\eta$.
3. ((O2).) No field of (O2) is excluded here, and no new class is shown empty. A proof that goes through $F'_q$ must either answer Question 9.29.10 positively and work inside the shell of Proposition 9.29.4, or prove an ascent of M along the dependent Artin-Schreier defect extension of Proposition 9.29.5. Under FIN at both bases, (O2) is empty if and only if statement (b) of Corollary 9.19.6 holds (Remark 9.27.29, part 2). Without FIN, the chains of Propositions 9.19.11 and 9.19.12 remain.
4. (FIN.) Under FIN, (UE) is regime (i) at the base $A(U)$ (Proposition 9.29.11, part 1). We know no derivation of (UE) from the known properties of $(A(U), t_1)$ on (O2). Even if it holds, we know no way to get (UF$_q$) or M($F'_q$) from it (Proposition 9.29.11, part 4). Its purpose in Remark 9.18.12, part 2, is already served by FIN through Proposition 9.19.9, part 5.
5. (Questions 9.27.26 and 9.27.27 together.) On (O2), a positive answer to Question 9.27.26 alone excludes (UF$_q$ at $N$) for each $q$ and each finite piece $N$ (Proposition 9.27.24, part 5). With Proposition 9.29.5, positive answers to both questions would exclude an independent gap on (O2) by an ascent of M along a dependent Artin-Schreier defect extension. This is not a reduction to an easier problem.

Status: a remark of this project from the round 22 research notes, checked by the referee report on them. We apply its repairs: the scope qualifier in item 1, the mark "a reading" in item 2, and in item 4 the sentence "we know no derivation of (UE) from these properties" in place of a claim based on Example 9.29.12. The proof is the list of citations in it.

This statement is not in Lean.

We therefore drop the route through $F'_q$. The handbook already advised against it: item 4 of the strategy after Question 9.18.21 says not to work on the passage of M along $K_0(t_1^q, t_2) \subset F$, and item 5 of the strategy after Question 9.19.26 says not to work on Question 3.45.16 in general. Proposition 9.29.5 and Corollary 9.29.8 now give the reason. The inseparable descent at the level $p$ is not a special case of something easier. It is, for each field, the ascent of M along a dependent Artin-Schreier defect extension, and the handbook has no tool for such an ascent. The fields here are special: $F'_p$ is a Frobenius twist of a field with the same $p$-basis structure, and the defect comes from a perturbation inside $F$. But we found no way to use this special structure. The only perturbative room left is the shell of Proposition 9.29.4, and its existence is Question 9.29.10.

### What stays open

1. Question 9.29.10: is $\operatorname{dist}(t_1, M_0) > \operatorname{dist}(t_1, A(U))$ on (O2)?
2. Questions 9.27.26 and 9.27.27, (MS1) and (MS2). By Corollary 9.29.8, the first at the level $p$ is the ascent of M along a dependent Artin-Schreier defect extension.
3. Whether $\rho_q < \delta^{ac}$. Proposition 9.29.2 settles the other half of item 6 of Section 9.27: $\rho_q$ is never attained.
4. The structure of $F^h/h(E_{\sigma_q})$ for $q > p$ in Proposition 9.29.7: its degree, and the types of the Artin-Schreier steps inside it.
5. The condition (UE) under FIN, and whether regime (ii) or the oscillating case occurs at the base $A(U)$ for some field of (O2).
6. A model of the Frobenius levels in an immediate setting, which would replace Example 9.29.12 as a test of (UE).

### Exercises

1. Let $k$ be perfect. Show that $F^p(x, t_2) = k(x, t_1^p, t_2)$. *Hint:* $k^p = k$, and $x_i^p, t_2^p$ lie in $k(x, t_2)$.
2. Show that Lemma 9.29.1 fails without immediacy. Take $M = k(u)$ with the $u$-adic valuation, inside $k((u^{\mathbb{Q}}))$, and $z = u^{1/2}$. *Hint:* the values of the elements of $k(u)$ are integers, so $\nu(z - c) \le 1/2$, with equality at $c = 0$.
3. Let $\sigma = t_1^p - \lambda^{p-1}t_1$, $y = t_1/\lambda$ and $\eta^p = \sigma/\lambda^p$. Check that $y^p - y = \sigma/\lambda^p$ and $(y - \eta)^p = y$. *Hint:* in characteristic $p$, $(a - b)^p = a^p - b^p$.
4. In Proposition 9.29.7, show that $g \mapsto (g(t_1) - t_1)/\lambda$ is an injective homomorphism from the Galois group of $F/E_{\sigma_q}$ into $(\mathbb{F}_q, +)$. *Hint:* $g$ fixes $\lambda$ and $\mathbb{F}_q$, and $g(t_1 + \lambda\zeta) = g(t_1) + \lambda\zeta$.
5. Construct a sequence of real numbers $\varepsilon_l \ge 0$ with $\varepsilon_{l+1} \le p\varepsilon_l$ and $\varepsilon_l = o(p^l)$ that is unbounded and does not tend to infinity. Conclude that the three regimes after Proposition 9.19.13 are not a partition. *Hint:* write blocks $1, p, p^2, \dots, p^j$ for $j = 0, 1, 2, \dots$ one after the other. The block $j$ starts near the index $j^2/2$, and its largest term is $p^j$.
6. In Example 9.29.12, show that $L^{1/p^l}(t)$ has an element whose value is not in $p^{-l}\mathbb{Z}$. *Hint:* use $t - c_l$.
7. Show that $(\star)$ in Proposition 9.29.5 forces $\varepsilon > W_p$. *Hint:* Proposition 9.29.4, part 4.

### What this section does not prove

1. It does not answer Question 9.27.26 or Question 9.27.27, and so it does not exclude an independent gap on (O2).
2. It does not decide Question 9.29.10, so it does not decide whether the shell of Proposition 9.29.4 is ever nonempty.
3. It does not prove an ascent of M along any dependent Artin-Schreier defect extension.
4. It does not prove (UE), and it does not show that (UE) needs input beyond the known properties of $(A(U), t_1)$ on (O2). Example 9.29.12 is not immediate at the finite levels, so it does not model (O2).
5. It does not prove FIN, statement (b) of Corollary 9.19.6, or M on (O2). Target T5 stays open.

### The next step

The route through $F'_q$ is dropped. The primary target is Question 9.19.26, part 1: an explicit $z$ for the data of Test 2 (Example 9.1.8, $p = 2$). Sections 9.20 to 9.23 have narrowed the search since that question was stated. Corollary 9.20.18 puts $F$ in cell 3 in the listed cases outside regime (A), and Corollary 9.20.19 treats the data of Question 3.59.23. So the explicit $z$ must be sought in regime (A). The open inputs there are Question 9.20.33, on an immediate algebraic extension of $h(k(u_1, u_2, w))$ outside its completion, and Question 9.21.28, on whether $L = h(k(u_1, u_2, w))$ is relatively algebraically closed in $H$. Question 9.22.36 and Theorem 9.23.26 bound the explicit algebraic relations that a candidate $z$ can satisfy. The first task is to state exactly which $z$ remain in regime (A). Then one explicit $z$ should be tried: decide $\tau(F)$ and the cell, and, if $\tau(F) = 2$ with no good pair, compute $\delta^{ac}$, $\delta^*$ and $A(U)$. This would give the first explicit candidate for (O2), on which FIN, (UE) and Question 9.29.10 could be tested.

A secondary, small target is Question 9.29.10 on a computable field, in the form $\operatorname{dist}(t_1, M_0)$ against $\operatorname{dist}(t_1, A(U))$. One candidate is $F_*$ (Theorem 9.8.15), on side 1 with the data of Example 9.19.14, where the roles of $t_1$ and $t_2$ are exchanged. A strict inequality in one model would show that the shell can be nonempty. Equality in all models would suggest that the perturbation route is closed at every level.

We do not recommend work on (UE) in general, or on any general inseparable form of Theorem 9.4.6. By Proposition 9.29.5 such a form contains the ascent of M along dependent Artin-Schreier defect extensions.

### Status

- Lemma 9.29.1, Propositions 9.29.2, 9.29.4, 9.29.5 and 9.29.11, Remarks 9.29.3, 9.29.6, 9.29.9 and 9.29.14, Corollary 9.29.8 and Example 9.29.12 are results of this project from the round 22 research notes. The referee report on those notes checked them, and we apply its repairs. Lemma 9.29.1 is standard. Proposition 9.29.2, part 3, is Proposition 9.27.28. Example 9.29.12, part 4, is the repaired form; the original part 4 was wrong as worded.
- Proposition 9.29.7 is stated without proof in the round 22 research notes. The proof here follows the indication of the referee report, and the referee report has not checked it.
- Remark 9.29.13 records the reason, from the referee report on the round 22 research notes, why the original part 4 of Example 9.29.12 and the reading after it fail.
- Question 9.29.10 is open.
- Proposition 9.29.11, part 1, and Remark 9.29.14, part 4, do not use [Ax70]. They use Proposition 9.19.13, part 2, and Proposition 9.19.9, part 5, which were relative to [Ax70, p. 417] and now rest on Theorem 9.17.12, part 3, which has a proof without [Ax70].
- Proposition 9.29.5, part 4, uses [Kuh10b] only to compare with Kuhlmann's definition. The rank one form of the definition is Definition 9.25.3.
- None of the statements of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section answers the question left by Section 9.27 about the nature of the inseparable descent. The key step is to compare $F'_p$ not with $F$ itself but with the perturbed copies $E_\sigma = K_0(t_1^p - \lambda^{p-1}t_1, t_2)$ inside $F$. Lemma 9.4.3 makes them valued isomorphic to $F'_p$, and the Artin-Schreier term makes $F/E_\sigma$ separable. The non-attainment of $\rho_p$, which is Fact C of Section 9.16 in the form of Lemma 9.29.1, then computes the distance of the Artin-Schreier generator, and its sign gives the type through Definition 9.25.3. The construction is the analogue inside $F$ of Kuhlmann's deformation of a purely inseparable defect extension into a dependent Artin-Schreier defect extension [Kuh10b, Proposition 4.3 and Section 4.2]. A referee of the project checked the results, found the miscitation of the statement after [Kuh10b, Proposition 4.2] and the error in the original form of Example 9.29.12, part 4, and supplied the explicit element $\eta$ of Proposition 9.29.5, part 4.

- [Ax70] J. Ax, Zeros of polynomials over local fields: the Galois action, J. Algebra 15 (1970), 417-428. Not used. Earlier versions used it through Propositions 9.19.9 and 9.19.13, in Proposition 9.29.11 and Remark 9.29.14. Those propositions now have proofs without it.
- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: an immediate extension has no best approximations, in Lemma 9.29.1, and a field of Hahn series is maximal, in Example 9.29.12.
- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), 397-448, arXiv 1003.5639. Used: Theorem 2.19 (no best approximation in immediate extensions), Lemma 2.14 (idempotent cuts), Lemma 2.21 (immediacy of a close element), Corollary 2.30 (the distance of an Artin-Schreier defect extension is at most $0^-$), Section 4.1 with display (4.2) (the definition of a dependent extension), Lemma 4.1, Proposition 4.2, and Proposition 4.3 with (4.3) and Section 4.2 (the deformation), in Lemma 9.29.1, Proposition 9.29.5 and Remark 9.29.6. The statement after Proposition 4.2 (Corollary 4.3 of arXiv 1003.5639v1) is not the place of the definition.
- [Kuh18] F.-V. Kuhlmann, Correction and notes to the paper "A classification of Artin-Schreier defect extensions and characterizations of defectless fields", Illinois J. Math. 63 (2019), 463-468, arXiv 1812.01836. Used: only to check that the results of [Kuh10b] that we cite are not affected.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: henselizations in rank one lie in the completion, immediate extensions, and the fact that a maximal field has no defect, in Example 9.29.12.
