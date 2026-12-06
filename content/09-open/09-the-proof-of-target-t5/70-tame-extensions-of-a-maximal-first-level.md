---
title: "Tame extensions of a maximal first level"
nodes: []
sources: [Kuh-def, ER2, Kuh-book]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Tame extensions of a maximal first level

Section 9.59 gave a criterion for condition (ii) of G-TERM' at a first coordinate $s_1$ (Theorem 9.59.22). The criterion has two hypotheses on the tame tower of Section 9.6. The first, (AM-tame), asks that the first level stays separable-algebraically maximal after the tame base change (Question 9.59.25). The second, (DEG-p), asks that each Artin-Schreier step of the tower has a representative of degree $p$ form with a point (Question 9.59.26).

This section proves (AM-tame) in general (Theorem 9.70.3). Let $B_1$ be a henselian field with the value group $\Gamma$ and the residue field $k$. If $B_1$ is separable-algebraically maximal, then it stays separable-algebraically maximal when we adjoin $N$-th roots of $x_1, \dots, x_m$, for each $N$ prime to $p$. The proof needs no finite distance and no algebraic maximality of $B_1$. It uses the ramification theory of henselian fields [Kuh-def] and the Schur-Zassenhaus theorem. We also get the algebraically maximal form (Corollary 9.70.4), and we show that the condition of Proposition 9.41.14 for the Hahn bases is also necessary (Corollary 9.70.5).

For (DEG-p), we study a representative of degree $p$ form over an algebraically maximal base. Either the class contains a t-coordinate, or the representative is balanced: its constant terms give ramified classes over the base, with exactly the largest values that the frame predicts (Theorem 9.70.7). So (DEG-p) is a statement about partners (Proposition 9.70.9), and it leads to two questions (Questions 9.70.11 and 9.70.12). On (O2), (DEG-p) fails for every first coordinate with (i) (Corollary 9.70.13).

For the fields with $\tau = 1$, the route of Theorem 9.59.22 gives (TERM) at a given field (Theorem 9.70.15). On a field of (O) with $\tau = 1$, a success of this route breaks the exchange property in the henselization (Proposition 9.70.16). (TERM) as stated in Definition 9.24.17 fails at the field of Theorem 9.71.8, so we use it only at a given datum or at the fields of (O) with $\tau = 1$.

The section does not prove (DEG-p), and it does not decide whether (O) has fields. It refers to earlier sections only by number.

### Setting

We keep the setting and the notation of Section 9.59. So $k$ is algebraically closed of characteristic $p$, $(F, \nu, x, t_1, t_2)$ are data of Target T5 with $m \ge 1$, $K_0 = k(x)$, and $\Gamma = \bigoplus_i\mathbb{Z}\nu(x_i)$ is free with the basis $\nu(x_1), \dots, \nu(x_m)$. The field $\tilde\Omega$ is an algebraic closure of $\hat F$, $h(B)$ is the henselization of $B$ inside $\tilde\Omega$, $E_z = h(k(x, z))$, $N_1 = h(K_0(t_1))$ and $N_2 = h(F)$. For $s_1 \in N_2$ transcendental over $K_0$ we put $N' = E_{s_1}$. Algebraically maximal, separable-algebraically maximal and p.i.-maximal fields, the conditions (i), (ii) and (FD), defect steps, their classes $[g]_L = g + \wp(L)$ and their partners are as in the Setting of Section 9.59. We write $\wp(X) = X^p - X$.

Frames. Frames $(B, L, W)$, the distance $\lambda = \operatorname{dist}(W, B)$ and the frame supremum $D_B(g)$ are as in Definition 9.32.1. A frame over $k(y)$ is as in Section 9.45, before Corollary 9.45.9. We use frames over $k(y)$ only when the base has the value group $\Gamma' = \frac{1}{n_0}\Gamma$ and the residue field $k$. For these frames we read the results on arbitrary frames and on arbitrary henselian bases with $\Gamma'$ in place of $\Gamma$, as tier (a) of Theorem 9.49.6, part 1, allows. A *representative of degree $p$ form* of a class $[g]_L$ in the frame is an element $a_0 + a_1W + uW^p$ of $[g]_L$ with $a_0, a_1, u \in B$ (Setting of Section 9.45). Here $u = 0$ is allowed. Its numbers $\vartheta = u^{1/p}$, $\delta = \operatorname{dist}(\vartheta, B)$, $\chi = p(\delta + \lambda)$ and $\xi = \nu(\vartheta + a_1) + \lambda$, the attained and unattained obstructions, and (Sm) are those of Definition 9.35.1. Its cases (0) and (i) to (iv) are those of Theorem 9.35.4. Its $B$-points are as in Lemma 9.45.2. For $b \in B$ we put
$$W_b = W - b, \qquad a_0(b) = a_0 + a_1b + ub^p, \qquad r_b = p(\delta + \nu(W_b)).$$
Since the Frobenius map is additive, $a_0 + a_1W + uW^p = a_0(b) + a_1W_b + uW_b^p$. A pair $(b, c)$ with $c \in B$ is a $B$-point exactly when $\wp(c) = a_0(b)$, that is, when the class $[a_0(b)]_B$ is trivial.

Classes over a base. By Lemma 9.28.1, part 3, a class $[a]_B$ over a henselian base $B$ with the value group $\Gamma$ and the residue field $k$ is trivial, ramified or a defect class. A ramified class has a largest value, which is negative and not in $p\Gamma$. We also use the Hensel step of Lemma 9.28.1, part 1, in this form. Let $R$ be a henselian field with the residue field $k$, and let $a \in R$ with $\nu(a) \ge 0$. The reduction of $X^p - X - a$ has $p$ distinct roots in $k$, so by Hensel's lemma $X^p - X - a$ has a root in $R$. Hence, if $\wp(\theta) \in R$ and $\nu(\theta - c) \ge 0$ for some $c \in R$, then $\theta \in R$, because the roots of $X^p - X - \wp(\theta - c)$ are $\theta - c + i$ with $i \in \mathbb{F}_p$.

The tame tower. Let $N \ge 1$ be prime to $p$. Choose $y = (y_1, \dots, y_m)$ in $\tilde\Omega$ with $y_i^N = x_i$, and put $A_N = \{0, \dots, N - 1\}^m$. For a field $B_1 \subseteq \tilde\Omega$ with $K_0 \subseteq B_1$ we put $B_N = B_1(y)$. Two choices of $y$ differ by $N$-th roots of unity, which lie in $k$, so $B_N$ does not depend on the choice. If $N$ divides $N''$, then $B_N \subseteq B_{N''}$. Let $B_1$ be henselian with the value group $\Gamma$ and the residue field $k$. By Lemma 4.5.4, $(y^a)_{a \in A_N}$ is a basis of $B_N$ over $B_1$, and $B_N$ has the value group $\frac1N\Gamma$ and the residue field $k$. So $[B_N : B_1] = N^m = (\frac1N\Gamma : \Gamma)$. The extension $B_N/B_1$ is Galois, because it is a Kummer extension and $k$ contains the $N$-th roots of unity. For $N = n_0$ and $B_1 = E_{s_1}$ this is the field $B = E_{s_1}(y)$ of Theorem 9.59.22.

Two facts on maximality. Fact (AM): a henselian field is algebraically maximal if and only if it is separable-algebraically maximal and has no proper immediate purely inseparable extension of degree $p$. This is the first paragraph of the proof of Theorem 9.59.22, part 2 (Exercise 1). For a henselian field $R \subseteq \tilde\Omega$ we write (P$\infty$)($R$) for the property: each $\eta \in \tilde\Omega \setminus R$ with $\eta^p \in R$ and $R(\eta)/R$ immediate has $\operatorname{dist}(\eta, R) = \infty$. If $R$ is algebraically maximal, then (P$\infty$)($R$) holds, because no such $\eta$ exists.

Partners along a tower. Fix a tower $L_0 \subseteq \dots \subseteq L_n$ of Theorem 9.59.22, part 1, with $L_{i + 1} = L_i(\theta_i)$ and $\wp(\theta_i) = g_i$, and put $B = E_{s_1}(y) = h(k(y, s_1))$. We say that (PART) holds for the tower if, for each $i$, the element $s_1$ is a partner over $k(y)$ of the step $\wp(\theta_i) = g_i$: there is $\theta'_i$ with $\theta'_i - \theta_i \in L_i$ and $L_{i + 1} = h(k(y, s_1, \theta'_i))$ (Definition 9.49.1, part 6). (PART$\forall$) is the statement: for each algebraically maximal field $B = h(k(y, z))$ with the value group $\Gamma'$ and the residue field $k$, each frame $(B, L, W)$ over $k(y)$, and each defect step over $L$, the element $z$ is a partner of the step.

Exchange. The closure operator $u \mapsto \operatorname{cl}(u)$, the exchange property at a pair and (EX-O) are those of Section 9.66, Part F. We say that (EX-hgp) holds at a field $F$ of (O) with $\tau(F) = 1$ if the exchange property holds at each henselian good pair $(t'_1, t'_2)$ for $N_2 = F^h$, that is, if $t'_1 \in \operatorname{cl}(t'_2) \setminus \operatorname{cl}(\emptyset)$ implies $t'_2 \in \operatorname{cl}(t'_1)$. (TERM) at a field is as in the Setting of Section 9.66.

Ramification theory. Let $K$ be a henselian field with a separable closure $K^{sep}$. Kuhlmann [Kuh-def, Section 4] uses the decomposition field $K^d$, the inertia field $K^i$ and the ramification field $K^r$ of $K^{sep}|K$, and the ramification group $G^r = \operatorname{Gal}(K^{sep}|K^r)$. For a henselian field, $K^d = K$. In his notation $v$ is the valuation, $vF$ is the value group and $Fv$ is the residue field of a field $F$. We use four of his statements, in his words.

- [Kuh-def, Theorem 4.6]: "b) For every finite subextension F|K^d of K^i|K^d, [F : K^d] = [Fv : K^d v]. c) vK^i = vK^d = vK. Further, K^i v is the separable closure of Kv."
- [Kuh-def, Theorem 4.7]: "b) For every finite subextension F|K^i of K^r|K^i, [F : K^i] = (vF : vK^i). c) K^r v = K^i v, and vK^r is the p′-divisible hull of vK."
- [Kuh-def, Theorem 4.8]: "The ramification group G^r is a p-group, hence K^sep|K^r is a p-extension."
- [Kuh-def, Lemma 4.9]: "Every p-extension is a tower of Galois extensions of degree p. In characteristic p, all of them are Artin-Schreier extensions."

We also use the Schur-Zassenhaus theorem: if $P$ is a normal subgroup of a finite group $G$ and $|P|$ is prime to $[G : P]$, then $P$ has a complement in $G$, that is, a subgroup $Q$ with $PQ = G$ and $P \cap Q = 1$. Finally we use the theorem of Ostrowski (Volume 3, Theorem 3.1.4): a finite extension $L/K$ of a henselian field $K$ has the degree $p^\nu ef$, with $e$ the ramification index, $f$ the residue degree and $\nu \ge 0$.

### Part A. The tame tower keeps separable-algebraic maximality

Section 9.59 proved the purely inseparable half of (AM-tame) (Lemma 9.59.19) and left the separable half open. The separable half is harder, because an immediate separable extension of $E_{s_1}(y)$ need not come from an immediate extension of $E_{s_1}$ (Remark 9.59.24). The plan is to go up the tame tower until the defect becomes an immediate Artin-Schreier extension, and then to come back down with a Schur-Zassenhaus complement. The key input is that an immediate Artin-Schreier extension of a field with (P$\infty$) has the distance $0$.

**Lemma 9.70.1 (immediate Artin-Schreier extensions have the distance 0).** Let $R \subseteq \tilde\Omega$ be a henselian field with the residue field $k$, and assume (P$\infty$)($R$). Let $\wp(\theta) = g$ with $g \in R$, $\theta \notin R$, and $R(\theta)/R$ immediate. Then $\operatorname{dist}(\theta, R) = 0$, and it is not attained.

Status: a result of this project from the amtame research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* The extension $R(\theta)/R$ has the degree $p$, and it is immediate. So $\nu(\theta - R)$ has no largest element (Lemma 9.33.20), and $D = \operatorname{dist}(\theta, R)$ is not attained. If $\nu(\theta - c) \ge 0$ for some $c \in R$, then the Hensel step of the Setting gives $\theta \in R$, a contradiction. So $\nu(\theta - c) < 0$ for each $c \in R$, and $D \le 0$.

Suppose that $D < 0$. Then $pD < D$. Since $D$ is the supremum and is not attained, there is $c_0 \in R$ with $pD < \delta_0 < D$, where $\delta_0 = \nu(\theta - c_0)$. Put $\vartheta = \theta - c_0$. Then $\wp(\vartheta) = g - \wp(c_0) \in R$. Let $\eta \in \tilde\Omega$ be the $p$-th root of $g - \wp(c_0)$. Then $\eta^p = \vartheta^p - \vartheta$, so
$$(\eta - \vartheta)^p = \eta^p - \vartheta^p = -\vartheta,$$
and $\nu(\eta - \vartheta) = \delta_0/p$. Since $\delta_0 > pD$, we have $\delta_0/p > D$. Let $c \in R$. Then $\eta - c = (\eta - \vartheta) + (\theta - (c + c_0))$, and $\nu(\theta - (c + c_0)) < D < \delta_0/p$. So $\nu(\eta - c) = \nu(\theta - (c + c_0))$. As $c$ runs through $R$, so does $c + c_0$. Hence $\nu(\eta - R) = \nu(\theta - R)$. This set has no largest element, and its supremum $D$ is finite. So $\eta \notin R$, the extension $R(\eta)/R$ is purely inseparable of degree $p$, and it is immediate by Lemma 9.33.20. Its distance $D$ is finite. This contradicts (P$\infty$)($R$). So $D = 0$. $\square$

This is Proposition 9.33.23 without the Hahn setting: there the hypothesis is that $L_\Delta$ has no immediate purely inseparable extension of degree $p$, which gives (P$\infty$)($L_\Delta$) vacuously.

**Lemma 9.70.2 ((P$\infty$) survives the tame base change).** Let $B_1 \subseteq \tilde\Omega$ be a henselian field with $h(K_0) \subseteq B_1$, the value group $\Gamma$ and the residue field $k$, and assume (P$\infty$)($B_1$). Let $N \ge 1$ be prime to $p$. Then (P$\infty$)($B_N$) holds.

Status: a result of this project from the amtame research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* Let $\eta \in \tilde\Omega \setminus B_N$ with $\eta^p \in B_N$ and $B_N(\eta)/B_N$ immediate. We use the decomposition of the proof of Lemma 9.59.19, with $N$ in place of $n_0$ and $\eta$ in place of $\vartheta$. That part of the proof uses only that $B_1$ is henselian with $h(K_0) \subseteq B_1$, the value group $\Gamma$ and the residue field $k$, and that $\Gamma$ is free with the basis $\nu(x_i)$. Choose $p' \ge 1$ with $pp' \equiv 1 \pmod N$, and let $a \mapsto a^*$ be the bijection of $A_N$ given there. It gives $\omega_a \in B_1^{1/p}$ with $\eta = \sum_ay^{a^*}\omega_a$ and
$$D = \operatorname{dist}(\eta, B_N) = \min_{a \in A_N}\big(\nu(y^{a^*}) + \operatorname{dist}(\omega_a, B_1)\big),$$
and the elements $c_a \in B_1$ in $c = \sum_ay^{a^*}c_a$ can be chosen independently.

Fix $a$. If $\omega_a \in B_1$, then $\operatorname{dist}(\omega_a, B_1) = \infty$. Otherwise $B_1(\omega_a)/B_1$ is purely inseparable of degree $p$, because $\omega_a^p \in B_1$. If $\operatorname{dist}(\omega_a, B_1)$ is not attained, then $\nu(\omega_a - B_1)$ has no largest element, so $B_1(\omega_a)/B_1$ is immediate (Lemma 9.33.20), and (P$\infty$)($B_1$) gives $\operatorname{dist}(\omega_a, B_1) = \infty$. So each $\operatorname{dist}(\omega_a, B_1)$ is $\infty$ or finite and attained.

Suppose that $D < \infty$. For each $a$ that realizes the minimum, the distance $\operatorname{dist}(\omega_a, B_1)$ is finite, so it is attained. Choose $c_a$ that attains it for these $a$, and choose $c_a$ with $\nu(y^{a^*}) + \nu(\omega_a - c_a) > D$ for the other $a$. Then $\nu(\eta - c) = D$, so $D$ is attained. This contradicts Lemma 9.33.20, because $B_N(\eta)/B_N$ is immediate of degree $p$. So $D = \infty$. $\square$

**Theorem 9.70.3 (the tame tower keeps separable-algebraic maximality).** Let $B_1 \subseteq \tilde\Omega$ be a henselian field with $K_0 \subseteq B_1$, the value group $\Gamma$ and the residue field $k$. Assume that $B_1$ is separable-algebraically maximal. Let $N \ge 1$ be prime to $p$. Then every field $E$ with $B_1 \subseteq E \subseteq B_N$ is separable-algebraically maximal. In particular, if $s_1 \in N_2$ satisfies (i), then $E_{s_1}(y)$ is separable-algebraically maximal for every $n_0$ prime to $p$. So (AM-tame) of Theorem 9.59.22 holds for every tower, and Question 9.59.25 has a positive answer, without the hypothesis $\operatorname{dist}(s_1, K_0) < \infty$ and with $E_{s_1}$ only separable-algebraically maximal.

Status: a result of this project from the amtame research notes, checked by the referee report on them, with the repairs R1 and R2 of the report. It is relative to [Kuh-def, Theorems 4.6, 4.7 and 4.8 and Lemma 4.9] and to the Schur-Zassenhaus theorem.

This statement is not in Lean.

Scope. The proof uses that $\nu$ has rank $1$, that $k$ is algebraically closed, and that $\Gamma$ is free with the basis $\nu(x_1), \dots, \nu(x_m)$ (Lemma 9.70.2). The field $k$ is separably closed for Theorem 4.6 of [Kuh-def] and for the roots of unity, it is perfect for the residue degrees, and it is Artin-Schreier closed for the Hensel steps. The ambient field $\tilde\Omega$ and Lemma 9.59.2 enter only in Step 0, to get (P$\infty$)($B_1$). If (P$\infty$)($B_1$) is known, for instance if $B_1$ is algebraically maximal, then the proof works for $B_1$ in any algebraically closed valued field.

*Proof.* Put $h = h(K_0)$. Since $B_1$ is henselian and contains $K_0$, it contains $h$.

Step 0. By Lemma 9.59.2, part 2, with $N' = B_1$, every $a$ that is algebraic over $B_1$ with $B_1(a)/B_1$ immediate has $\operatorname{dist}(a, B_1) = \infty$. So (P$\infty$)($B_1$) holds. By Lemma 9.70.2, (P$\infty$)($B_{N''}$) holds for every $N''$ prime to $p$.

Step 1: an immediate Artin-Schreier extension at a finite level. Let $E$ be a field with $B_1 \subseteq E \subseteq B_N$, and suppose that $E$ has a proper immediate separable algebraic extension. Then it has a finite one, $M/E$, and we may take $M \subseteq \tilde\Omega$. The field $E$ is henselian, because it is algebraic over $B_1$. By the theorem of Ostrowski, $[M : E] = p^k$ with $k \ge 1$, since $e = f = 1$. The degree $[B_N : E]$ divides $N^m$, so it is prime to $p$. Hence $[M B_N : B_N] = p^k$, and $[M B_N : M] = [B_N : E]$. Let $e'$ be the ramification index of $M B_N/B_N$ and $e''$ that of $M B_N/M$. By Ostrowski, $e'$ is a power of $p$, and $e''$ divides $[B_N : E]$, which is prime to $p$. Also $e' \cdot (\nu B_N : \nu E) = e'' \cdot (\nu M : \nu E) = e''$, so $e'$ divides $e''$. Hence $e' = 1$. The residue fields are $k$, so $M B_N/B_N$ is immediate of degree $p^k$.

Let $U$ be the union of the fields $B_{N'}$ over all $N' \ge 1$ prime to $p$. These fields form a directed family, so $U$ is a henselian field with the residue field $k$. Its value group $\nu U$ is the group of the elements $\gamma/N'$ with $\gamma \in \Gamma$ and $N'$ prime to $p$. So $\nu U$ is $p'$-divisible, and it is its own $p'$-divisible hull. The argument above, applied to $M B_N \subseteq M B_{N'}$ for $N$ dividing $N'$, shows that $M B_{N'}/B_{N'}$ is immediate of degree $p^k$ for each such $N'$. So $M U/U$ is separable and immediate of degree $p^k$.

We apply [Kuh-def] to $K = U$, with $K^d = U$. By Theorem 4.6, parts b) and c), $K^iv$ is the separable closure of $k$, which is $k$, so each finite subextension of $K^i|U$ has the degree $1$, and $K^i = U$. By Theorem 4.7, parts b) and c), $vK^r$ is the $p'$-divisible hull of $\nu U$, which is $\nu U$, so each finite subextension of $K^r|K^i$ has the degree $1$, and $K^r = U$. By Theorem 4.8, $U^{sep}|U$ is a $p$-extension. Let $\tilde M$ be the normal closure of $M U$ over $U$. Then $G = \operatorname{Gal}(\tilde M/U)$ is a finite $p$-group, and $H_0 = \operatorname{Gal}(\tilde M/M U)$ is a proper subgroup, since $M U \ne U$. In a finite $p$-group every proper subgroup lies in a maximal subgroup, and every maximal subgroup is normal of index $p$ (Exercise 4). Let $H \supseteq H_0$ be such a subgroup. Its fixed field is a Galois extension of $U$ of degree $p$ inside $M U$. By Lemma 4.9 of [Kuh-def], it is an Artin-Schreier extension $U(\theta)$ with $\wp(\theta) = g \in U$. It lies in $M U$, so $U(\theta)/U$ is immediate.

Choose $N''$ prime to $p$, with $N$ dividing $N''$, such that $g \in B'' = B_{N''}$. Then $\theta \notin B''$, and $B''(\theta)/B''$ is an Artin-Schreier extension of degree $p$. Its value group lies in $\nu U(\theta) = \nu U$, and it contains $\nu B''$ with an index $1$ or $p$. The group $\nu U/\nu B''$ has no $p$-torsion (Exercise 8). So the index is $1$. The residue fields are $k$. So $B''(\theta)/B''$ is an immediate Artin-Schreier extension.

Step 2: the distance. By Step 0 and Lemma 9.70.1, $\operatorname{dist}(\theta, B'') = 0$, and it is not attained.

Step 3: the Galois closure over $B_1$ is immediate over $B''$. The extension $B''/B_1$ is Galois. Let $\tilde M''$ be the normal closure of $B''(\theta)$ over $B_1$, and let $\sigma_1, \dots, \sigma_r$ be automorphisms of the separable closure of $B_1$ over $B_1$ such that $\tilde M'' = B''(\sigma_1\theta, \dots, \sigma_r\theta)$. Since $B_1$ is henselian, each $\sigma_j$ preserves $\nu$. It maps $B''$ onto $B''$, and $\wp(\sigma_j\theta) = \sigma_j g \in B''$. So $\nu(\sigma_j\theta - B'') = \nu(\theta - B'')$, and by Step 2 this set consists of negative values with the supremum $0$. Put $B''_0 = B''$ and $B''_j = B''_{j - 1}(\sigma_j\theta)$. We show by induction that $B''_j/B''$ is immediate. Let $B''_{j - 1}/B''$ be immediate, and let $\sigma_j\theta \notin B''_{j - 1}$. Then $B''_j/B''_{j - 1}$ is an Artin-Schreier extension of degree $p$. Suppose that $\nu(\sigma_j\theta - B''_{j - 1})$ has a largest element $\gamma = \nu(\sigma_j\theta - c)$. This set contains $\nu(\sigma_j\theta - B'')$, whose supremum is $0$, so $\gamma \ge 0$. The field $B''_{j - 1}$ is henselian with the residue field $k$, so the Hensel step gives $\sigma_j\theta \in B''_{j - 1}$, a contradiction. So the set has no largest element, and $B''_j/B''_{j - 1}$ is immediate by Lemma 9.33.20. Hence $\tilde M''/B''$ is immediate, and its degree is $p^s$ with $s \ge 1$.

Step 4: descent by a complement. Put $G'' = \operatorname{Gal}(\tilde M''/B_1)$ and $P = \operatorname{Gal}(\tilde M''/B'')$. Then $P$ is normal of order $p^s$, and $[G'' : P] = [B'' : B_1] = N''^m$ is prime to $p$. By the Schur-Zassenhaus theorem, $P$ has a complement $Q$ in $G''$. Let $Z$ be the fixed field of $Q$. Then $[Z : B_1] = |G''|/|Q| = p^s > 1$, and $Z/B_1$ is separable. The value group of $Z$ lies in $\nu\tilde M'' = \nu B'' = \frac{1}{N''}\Gamma$, so the ramification index of $Z/B_1$ divides $N''^m$. By Ostrowski it is a power of $p$. So it is $1$. The residue field of $Z$ is $k$. So $Z/B_1$ is a proper immediate separable algebraic extension. This contradicts the hypothesis on $B_1$. So $E$ is separable-algebraically maximal.

The last claims. Let $s_1$ satisfy (i). The field $E_{s_1}$ is henselian, it contains $K_0$, and it has the value group $\Gamma$ and the residue field $k$, because it lies in $N_2$. Apply the first claim with $B_1 = E_{s_1}$, $N = n_0$ and $E = B_N$. $\square$

**Corollary 9.70.4 (the algebraically maximal form).**

1. Let $B_1 \subseteq \tilde\Omega$ be a henselian field with $K_0 \subseteq B_1$, the value group $\Gamma$ and the residue field $k$. Assume that $B_1$ is algebraically maximal, and let $N \ge 1$ be prime to $p$. Then every field $E$ with $B_1 \subseteq E \subseteq B_N$ is algebraically maximal.
2. Let $s_1 \in N_2$ satisfy (FD) and (i). Then $E_{s_1}$ is algebraically maximal, and $B = E_{s_1}(y)$ is algebraically maximal for every $n_0$ prime to $p$.

Status: a result of this project from the amtame research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) By Theorem 9.70.3, $E$ is separable-algebraically maximal. By Fact (AM), it remains to show that $E$ has no proper immediate purely inseparable extension of degree $p$. Let $\eta \notin E$ with $\eta^p \in E$ and $E(\eta)/E$ immediate. The degree $[B_N : E]$ is prime to $p$, so $\eta \notin B_N$, and $B_N(\eta)/B_N$ is purely inseparable of degree $p$. Also $[B_N(\eta) : E(\eta)] = [B_N : E]$. Let $e'$ be the ramification index of $B_N(\eta)/B_N$ and $e''$ that of $B_N(\eta)/E(\eta)$. Then $e'$ is $1$ or $p$, and $e''$ divides $[B_N : E]$ by Ostrowski. Since $E(\eta)/E$ is immediate, $e' \cdot (\nu B_N : \nu E) = e''$. So $e'$ divides $e''$, which is prime to $p$, and $e' = 1$. The residue fields are $k$. So $B_N(\eta)/B_N$ is a proper immediate purely inseparable extension of degree $p$. Since $B_1$ is algebraically maximal, it has no such extension, and by Lemma 9.59.19 with $N$ in place of $n_0$, neither has $B_N$. This is a contradiction.

(2) By (FD), $\operatorname{dist}(s_1, K_0) < \infty$, so Corollary 9.59.5, part 2, shows that $E_{s_1}$ is algebraically maximal. Apply part 1 with $B_1 = E_{s_1}$ and $N = n_0$. $\square$

The next corollary is the form of Corollary 9.70.4 for the Hahn bases of Section 9.33. There the ambient field is $\mathbb{M}$, and we keep the notation of that section. Note that $y$ in this section is a root of $x$, while $Y$ there is the series.

**Corollary 9.70.5 (the Hahn bases).** In the Setting of Section 9.33, let $L = h(K_0(Y))$ be algebraically maximal. Then every $L_\Delta$ is algebraically maximal, and $\varphi(H_\Delta) \cap L_\Delta = \varphi(L_\Delta)$ for every admissible $\Delta$. So, under the hypothesis of Proposition 9.41.14, $L$ is algebraically maximal if and only if $\varphi(H_\Delta) \cap L_\Delta = \varphi(L_\Delta)$ for every admissible $\Delta$.

Status: a result of this project from the amtame research notes, checked by the referee report on them, in the form of the repair R3 of the report.

This statement is not in Lean.

*Proof.* The field $L$ is henselian. It contains $K_0 = k(u^{g_1}, \dots, u^{g_r})$, it has the value group $\Gamma_0 = \bigoplus_j\mathbb{Z}g_j$, which is free with the basis $\nu(u^{g_j})$, and it has the residue field $k$. Since $L$ is algebraically maximal, (P$\infty$)($L$) holds, so Step 0 of the proof of Theorem 9.70.3 needs no Lemma 9.59.2. By the scope paragraph after Theorem 9.70.3, the theorem holds for $L$ inside the algebraically closed field $\mathbb{M}$. The proofs of Lemma 9.59.19 and of Corollary 9.70.4, part 1, use the ambient field only through these properties, so they hold for $L$ inside $\mathbb{M}$ as well. Let $\Delta$ be admissible, and put $N = [\Delta : \Gamma_0]$, which is prime to $p$. Then $N\Delta \subseteq \Gamma_0$, so $\Delta \subseteq \frac1N\Gamma_0$, and $K_\Delta \subseteq K_0(u^{g_j/N} : j \le r)$. The field $L \cdot K_\Delta$ is algebraic over $L$, so it is henselian, and it contains $B_\Delta = K_\Delta(Y)$. So $L_\Delta \subseteq L \cdot K_\Delta$. Conversely $L \subseteq L_\Delta$ and $K_\Delta \subseteq L_\Delta$. So $L_\Delta = L \cdot K_\Delta \subseteq L(u^{g_j/N} : j \le r) = L_N$ (Exercise 9). Corollary 9.70.4, part 1, gives that $L_\Delta$ is algebraically maximal. Let $c \in H_\Delta$ with $\varphi(c) \in L_\Delta$. Then $L_\Delta(c) \subseteq H_\Delta$ is algebraic over $L_\Delta$, and it is immediate, because each field between $K_\Delta$ and $H_\Delta$ is immediate over $K_\Delta$. So $c \in L_\Delta$. This gives $\varphi(H_\Delta) \cap L_\Delta = \varphi(L_\Delta)$. The equivalence is this with Proposition 9.41.14, part 2. $\square$

**Remark 9.70.6 (the scope of Part A).**

1. Theorem 9.70.3 uses rank $1$, an algebraically closed residue field, and a free group $\Gamma$ with the basis $\nu(x_i)$. Its tame extensions are Kummer extensions by roots of the $x_i$. It is not the general statement that a finite tame extension of a separable-algebraically maximal field is separable-algebraically maximal. We do not claim that statement, and the proof of Target T5 does not need it.
2. The property (P$\infty$) is essential in Step 3. Without it, an immediate Artin-Schreier extension of $B''$ could have a negative distance. Then the values in Step 3 could stop below $0$ over $B''_j$, and the induction would fail.
3. Remark 9.59.24 shows that a counterexample to (AM-tame) needs an $\alpha$ with $E_{s_1}(\alpha)/E_{s_1}$ ramified. Theorem 9.70.3 shows that no counterexample exists. Its Step 4 handles the ramified $\alpha$: the Schur-Zassenhaus complement descends the $p$-part of the Galois closure, not $\alpha$ itself.
4. The next step of Section 9.59 proposes to decide Question 9.59.25 for $n_0 > 1$ on the Hahn bases. Theorem 9.70.3 decides it for every base at once, and Corollary 9.70.5 gives the Hahn form.

Status: a remark of this project from the amtame research notes, checked by the referee report on them, with the repair R2 of the report.

This statement is not in Lean.

### Part B. Representatives of degree $p$ form over an algebraically maximal base

With (AM-tame) proved, the criterion of Theorem 9.59.22 rests on (DEG-p) alone. We now ask what a representative of degree $p$ form can look like when the base is algebraically maximal. Two things are excluded at once: the class does not meet the base (Proposition 9.59.17), and the unattained obstruction does not occur (Remark 9.59.21, part 1). What is left is one balanced configuration, which we now define.

Let $(B, L, W)$ be a frame and $a_0 + a_1W + uW^p$ a representative of degree $p$ form of a class $[g]_L$. We say that the representative satisfies (BAL) if:

1. $\delta$ is finite and attained, $\chi \le 0$ and $\xi \ge \chi$; and
2. for every $b \in B$, the class $[a_0(b)]_B$ is ramified, and its largest value is $r_b = p(\delta + \nu(W_b))$.

Item 1 says that the representative is in case (iii) of Theorem 9.35.4 or is an attained obstruction (Exercise 6). A representative with (BAL) has no $B$-point, because a $B$-point $(b, c)$ makes $[a_0(b)]_B$ trivial (Exercise 7).

**Theorem 9.70.7 (a t-coordinate or a balanced representative).** Let $(B, L, W)$ be a frame over $k(x)$, or a frame over $k(y)$ whose base has the value group $\Gamma'$ and the residue field $k$. Assume that $B$ is algebraically maximal. Let $\wp(\theta) = g$ be a defect step over $L$, and let $a_0 + a_1W + uW^p$ be a representative of degree $p$ form of $[g]_L$. Then exactly one of the following holds.

- (a) $[g]_L$ contains a t-coordinate of $L$ over $B$.
- (b) The representative satisfies (BAL).

In particular, (a) holds if and only if the representative is in case (0) with $\vartheta + a_1 \ne 0$ or in case (i) of Theorem 9.35.4 (Proposition 9.68.6, consequence (c)).

Status: a result of this project from the amtame research notes, checked by the referee report on them, with the repairs R4 and R8 of the report.

This statement is not in Lean.

*Proof.* We may replace $g$ by the representative, since the class and the step do not change. So $g = a_0 + a_1W + uW^p$. Over $k(y)$ all results on frames below are read as in tier (a) of Theorem 9.49.6, part 1, with $\Gamma'$ in place of $\Gamma$.

The class does not meet $B$. The field $L$ is henselian and immediate over $B$, and $B$ is separable-algebraically maximal. By Proposition 9.59.17, $[g]_L$ does not meet $B$. By Proposition 9.32.3, part 2, $D = D_B(g) < \infty$.

The cases. If $\delta$ is finite and not attained, then $\vartheta \notin B$, $B(\vartheta)/B$ is purely inseparable of degree $p$, and it is immediate by Lemma 9.33.20. This contradicts the algebraic maximality of $B$. The same argument applies if $\delta = \infty$ and $\vartheta \notin B$. So $\delta$ is $\infty$ with $\vartheta \in B$, or finite and attained. If $\delta = \infty$ and $\vartheta + a_1 = 0$, or if the representative is in case (ii), then $[g]_L$ meets $B$ (Theorem 9.35.4), which we excluded. If $\delta = \infty$ and $\vartheta + a_1 \ne 0$, or if the representative is in case (i), then (a) holds by Theorem 9.35.4. The unattained obstruction is excluded. What is left is case (iii) and the attained obstruction. In both, item 1 of (BAL) holds, and it remains to prove item 2.

The numbers. Choose $b_0 \in B$ with $\nu(\vartheta - b_0) = \delta$. In case (iii) we may take $b_0 = -a_1$. The value $p\delta$ lies in $\Gamma \setminus p\Gamma$: in case (iii) by Lemma 9.35.5, part 2, since $\nu(W) \in \Gamma$, and for the attained obstruction by Theorem 9.35.3, part 0. Fix $b \in B$. By Lemma 9.26.7, part 2, $W_b$ is a t-element over $B$ with the distance $\lambda$, and $L = B(W_b)^h$, so $(B, L, W_b)$ is a frame with the same numbers $\delta$, $\chi$ and $\xi$. By (Imm), $\lambda > \nu(W_b)$. So $\delta + \nu(W_b) < \delta + \lambda = \chi/p \le 0$, and $r_b < \chi \le 0$. Since $\nu(W_b) \in \Gamma$, we get $r_b \in \Gamma \setminus p\Gamma$.

A second representative. Put
$$e_b = g - \wp(b_0W_b) = a_0(b) + R_b, \qquad R_b = (a_1 + b_0)W_b + (u - b_0^p)W_b^p.$$
Here $u - b_0^p = (\vartheta - b_0)^p$ has the value $p\delta$, so the second term of $R_b$ has the value $r_b$. For the first term, $\nu(a_1 + b_0) \ge \min(\nu(\vartheta + a_1), \delta) = \min(\xi - \lambda, \delta) \ge \min(\chi - \lambda, \delta)$. Now $\delta + \nu(W_b) > r_b$, because $\delta + \nu(W_b) < 0$. Also $\chi - \lambda + \nu(W_b) > r_b$, because this is $(p - 1)\lambda > (p - 1)\nu(W_b)$. So the first term has a value greater than $r_b$, or it is $0$, and $\nu(R_b) = r_b$. The element $e_b$ lies in $[g]_L$.

The class of a defect step has no value outside $p\Gamma$ below $0$. Let $e \in [g]_L$ with $\nu(e) < 0$, and let $\theta' \in L(\theta)$ satisfy $\wp(\theta') = e$. Then $p\nu(\theta') = \nu(e)$. Since $L(\theta)/L$ is immediate, $\nu(\theta') \in \Gamma$, so $\nu(e) \in p\Gamma$.

The class of $a_0(b)$. Since $B$ is algebraically maximal, $[a_0(b)]_B$ is not a defect class: an Artin-Schreier root $\eta$ of $a_0(b)$ with $\eta \notin B$ would give a proper immediate algebraic extension $B(\eta)/B$. If $[a_0(b)]_B$ were trivial, say $a_0(b) = \wp(c)$ with $c \in B$, then $e_b - \wp(c) = R_b$ would lie in $[g]_L$ with the value $r_b < 0$, $r_b \notin p\Gamma$. This is impossible. So $[a_0(b)]_B$ is ramified (Lemma 9.28.1, part 3). Let $\gamma(b)$ be its largest value. Then $\gamma(b) < 0$ and $\gamma(b) \notin p\Gamma$, and there is $c \in B$ with $\nu(a_0(b) - \wp(c)) = \gamma(b)$.

The comparison. Suppose that $\gamma(b) \ne r_b$. The element $e_b - \wp(c) = (a_0(b) - \wp(c)) + R_b$ lies in $[g]_L$, and its value is $\min(\gamma(b), r_b)$. This value is negative and not in $p\Gamma$, which is impossible. So $\gamma(b) = r_b$, and item 2 of (BAL) holds.

Exclusivity. If (BAL) holds, then the representative is in case (iii) or is an attained obstruction, and $D < \infty$. By Proposition 9.68.6, parts 3 and 4, $[g]_L$ contains no t-coordinate of $L$ over $B$. Proposition 9.68.6 is a frame statement, so it holds for frames over $k(y)$ by tier (a) of Theorem 9.49.6. When $\lambda \in \Gamma$, this also follows from Lemma 9.35.5, part 1, which makes case (iii) empty, and Theorem 9.35.3, part 2. The last claim is Proposition 9.68.6, consequence (c), since $D < \infty$. $\square$

Over an algebraically maximal $B$, the proof shows that the first item of (BAL) implies the second for every representative of degree $p$ form of a defect class over $L$. So, for such a representative, (BAL) holds if and only if the representative is in case (iii) or is an attained obstruction. Then $D_B(g) = 0$ or $D_B(g) = \chi < 0$, and it is attained (Proposition 9.68.6, parts 3 and 4). The translate classes of (BAL) are the case $J = p$ of the Shadow Lemma 9.75.11.

**Corollary 9.70.8 (when a representative gives a t-coordinate).** In the setting of Theorem 9.70.7:

1. Assume that for some $b \in B$ the class $[a_0(b)]_B$ is trivial, that is, the representative has a $B$-point, or that it is ramified with a largest value different from $r_b$. Then $[g]_L$ contains a t-coordinate $V$ of $L$ over $B$. If also $B = E_z$ with $z \in L$, and $L$ is immediate over $K_0$, then Proposition 9.59.20, part 2, applied to the frame $(E_z, L, V)$ and the representative $V$, gives a frame $(E_z, L(\theta), \theta')$ with $L(\theta) = h(k(x, z, \theta'))$. Over $k(y)$ the same holds by Proposition 9.59.20, part 3.
2. If the representative satisfies (Sm) in some frame $(B, L, W_b)$, then $[g]_L$ contains a t-coordinate of $L$ over $B$.
3. For each $b \in B$, the class $[a_0(b)]_B$ is trivial or ramified. It is never a defect class. Compare Example 9.59.29, part 4, where the base $N_1$ fails (i).
4. Assume (SHI). Let $\wp(\theta) = g$ be a defect step over $N_2$ whose class meets $V_1$ and $V_2$ and is in the configuration (D-aa) of Section 9.40. If $B_2$ is algebraically maximal, then $[g]_{N_2}$ contains no t-coordinate of $N_2$ over $B_2$, and every representative of degree $p$ form of $[g]_{N_2}$ in every frame $(B_2, N_2, W)$ satisfies (BAL). The same holds with $N_1$ in place of $B_2$. For data of T5-R in cell 4 the hypothesis fails: neither $B_2 = E_{t_2}$ nor $N_1 = E_{t_1}$ is algebraically maximal (Proposition 9.59.8).

Status: a result of this project from the amtame research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) In both cases item 2 of (BAL) fails, so (a) of Theorem 9.70.7 holds. A t-coordinate $V$ is the representative $0 + 1 \cdot V + 0 \cdot V^p$ in the frame $(B, L, V)$, with the $B$-point $(0, 0)$ (Lemma 9.45.2, part 2). So Proposition 9.59.20 applies to it.

(2) Let (Sm) hold in the frame $(B, L, W_b)$, for the representative $a_0(b) + a_1W_b + uW_b^p$. If this representative were in case (iii), Lemma 9.35.5, part 3, would show that $\wp(\theta) = g$ is not a defect step. If it were an attained obstruction, Lemma 9.35.6 would show the same. So it is in neither, item 1 of (BAL) fails, and (a) of Theorem 9.70.7 holds in this frame. The t-coordinate does not depend on the frame.

(3) An Artin-Schreier root $\eta \notin B$ of $a_0(b)$ with $B(\eta)/B$ immediate would contradict the algebraic maximality of $B$. So the class is not a defect class, and Lemma 9.28.1, part 3, leaves the two other kinds.

(4) Let $B_2$ be algebraically maximal. By Proposition 9.40.12, part 4, the frame $(B_2, N_2, t_1)$ has an attained obstruction for the representative of the nine term family. By Proposition 9.68.6, part 4, $[g]_{N_2}$ contains no t-coordinate of $N_2$ over $B_2$. So (a) of Theorem 9.70.7 fails for every representative of degree $p$ form in every frame over $B_2$, and (b) holds. The case of $N_1$ is the same with the frame $(N_1, N_2, t_2)$. The last sentence is Proposition 9.59.8 with $(u, v) = (t_2, t_1)$ and $(u, v) = (t_1, t_2)$. $\square$

Part 4 answers the last question of the (DEG-p) paragraph of Remark 9.59.24 for an algebraically maximal base: in (D-aa) no representative of degree $p$ form has a point.

**Proposition 9.70.9 ((DEG-p) is a partner statement).**

1. Let $(B, L, W)$ be a frame as in Theorem 9.70.7 with $B$ algebraically maximal, and let $\wp(\theta) = g$ be a defect step over $L$. The following are equivalent.
   - ($\alpha$) In some frame $(B, L, W')$, the class $[g]_L$ has a representative of degree $p$ form with a $B$-point.
   - ($\beta$) $[g]_L$ contains a t-coordinate of $L$ over $B$.
   - ($\gamma$) In some frame $(B, L, W')$, the class $[g]_L$ has a representative of degree $p$ form that does not satisfy (BAL).

   If also $B = E_z$ with $z \in L$ and $L$ immediate over $K_0$, or $B = h(k(y, z))$ with $z \in L$ and $L$ immediate over $k(y)$, then they are also equivalent to ($\delta$): $z$ is a partner of the step.
2. Let $s_1 \in N_2$ satisfy (FD) and (i), let $N_2/N'$ be separable, and fix a tower of Theorem 9.59.22, part 1. Then (DEG-p) holds for the tower if and only if (PART) holds for it.
3. Question 9.59.26, read for bases with the value group $\Gamma'$ and the residue field $k$, has a positive answer if and only if (PART$\forall$) holds.

Status: a result of this project from the amtame research notes, checked by the referee report on them, with the repair R5 of the report.

This statement is not in Lean.

*Proof.* (1) ($\alpha$) $\Rightarrow$ ($\gamma$). A $B$-point $(b, c)$ makes $[a_0(b)]_B$ trivial, so item 2 of (BAL) fails. ($\gamma$) $\Rightarrow$ ($\beta$). This is Theorem 9.70.7 in the frame $(B, L, W')$. ($\beta$) $\Rightarrow$ ($\alpha$). Let $V \in [g]_L$ be a t-coordinate of $L$ over $B$. Then $(B, L, V)$ is a frame, and $V = 0 + 1 \cdot V + 0 \cdot V^p$ is a representative of degree $p$ form, with the $B$-point $(0, 0)$ (Lemma 9.45.2, part 2). ($\beta$) $\Leftrightarrow$ ($\delta$). This is Lemma 9.43.1, read for $L$ as in the proof of Proposition 9.59.20, part 1. Over $k(y)$ it is Lemma 9.43.1 in tier (a) of Theorem 9.49.6, with the partner of Definition 9.49.1, part 6.

(2) By Corollary 9.70.4, part 2, $B = E_{s_1}(y)$ is algebraically maximal. By Theorem 9.59.22, part 1, $B = h(k(y, s_1))$, and $B$ has the value group $\Gamma'$ and the residue field $k$. Each $L_i$ is immediate over $B$, and so over $k(y)$. Assume (DEG-p). The induction in the proof of Theorem 9.59.22 shows that each $L_i$ has a t-coordinate over $B$, and (DEG-p) gives ($\alpha$) at each index. By part 1, ($\delta$) holds at each index with $z = s_1$, which is (PART). Conversely, assume (PART). The field $L_0$ has the t-coordinate $t$ over $B$. Let $L_i$ have a t-coordinate over $B$. By (PART) and part 1, ($\delta$) gives ($\alpha$) at the index $i$, which is the condition of (DEG-p) there. By Proposition 9.59.20, parts 2 and 3, applied to a frame $(B, L_i, V)$ with a t-coordinate $V \in [g_i]_{L_i}$, the field $L_{i + 1}$ has a t-coordinate over $B$. So (DEG-p) holds at every index.

(3) Question 9.59.26 asks for ($\alpha$) for each such base, frame and step, and (PART$\forall$) asks for ($\delta$). In a frame over $k(y)$ with such a base, $L$ is immediate over $k(y)$. Part 1 gives the equivalence. $\square$

**Remark 9.70.10 (choosing the data does not help).** Suppose that (ii) holds for $s_1$, say $N_2 = h(k(x, s_1, s))$ with $s \in N_2$. If $(x, s_1, s)$ are data of Target T5 for which Proposition 9.59.14 applies with $t = s$, then $N'' = N_2$, the tower has $n = 0$ steps, and (DEG-p) holds vacuously. Conversely, (DEG-p) for any admissible data gives (ii) (Theorem 9.59.22, with Theorem 9.70.3). So (DEG-p) for some choice of the data is (ii) in another form. The hypothesis has content only for fixed data $(x, t_1, t_2)$. A choice of the tower or of the data cannot prove (DEG-p) without a proof of (ii).

Status: a remark of this project from the amtame research notes, checked by the referee report on them.

This statement is not in Lean.

By Proposition 9.70.9 and Theorem 9.70.7, (DEG-p) fails at a step exactly when every representative of degree $p$ form of the class, in every frame over $B$, satisfies (BAL), or when there is no such representative. This leads to two questions. We state both so that a positive answer is the good case.

**Question 9.70.11 (Q-deg).** Let $(B, L, W)$ be a frame as in Theorem 9.70.7 with $B$ algebraically maximal, and let $\wp(\theta) = g$ be a defect step over $L$. Does $[g]_L$ have a representative of degree $p$ form in some frame $(B, L, W')$?

Status: open. A question of this project from the amtame research notes, checked by the referee report on them.

This statement is not in Lean.

This is the dominant index question over an algebraically maximal base (Remark 9.59.24 and row K3 of Remark 9.59.16). Over $K_0^h$ the analogue is the dominant index theorem, Theorem 4.4.4. At the second level, Theorem 9.28.23 gives a negative answer over the base $N_1$, which is not separable-algebraically maximal (Remark 9.59.11).

**Question 9.70.12 (BAL-excl).** In the setting of Question 9.70.11, is it true that no representative of degree $p$ form of $[g]_L$, in any frame $(B, L, W')$, is in case (iii) of Theorem 9.35.4 or is an attained obstruction?

Status: open. A question of this project from the amtame research notes, checked by the referee report on them, in the form of the repair R8 of the report.

This statement is not in Lean.

By the paragraph after Theorem 9.70.7, Question 9.70.12 asks whether no representative of degree $p$ form satisfies (BAL). The two questions are not independent leaves. For one class, ($\beta$) of Proposition 9.70.9 holds if and only if both questions have positive answers for this class. Indeed, a t-coordinate is a representative of degree $p$ form, and by Theorem 9.70.7 no representative satisfies (BAL) when the class contains one. Conversely, a representative of degree $p$ form that is not in case (iii) and is not an attained obstruction does not satisfy (BAL), so Theorem 9.70.7 gives ($\beta$). So (DEG-p) at a step of a tower of Theorem 9.59.22 at which $L_i$ has a t-coordinate over $B$ is equivalent to positive answers to both questions for the class of that step, and Question 9.59.26 is equivalent to positive answers to both for all classes over $k(y)$. A class with no representative of degree $p$ form answers Question 9.70.11 in the negative and Question 9.70.12 vacuously in the positive. Only the two answers together decide the partner. Section 9.75 shows how they interact: when the class contains no t-coordinate, exactly one of them has a negative answer (Theorem 9.75.3), and together they are Question 9.75.19 at each step.

### Part C. The first level on (O2)

On (O2) the criterion of Theorem 9.59.22 must fail, because (ii) fails there (Corollary 9.59.23, part 1). Before this section we did not know which hypothesis fails. Now (AM-tame) always holds, so the failure is in (DEG-p), and Part B describes it.

**Corollary 9.70.13 ((DEG-p) fails on (O2)).** Let $F$ lie in (O2). Let $s_1 \in N_2$ satisfy (i), and let $N_2/N'$ be separable.

1. $s_1$ satisfies (FD), (AM-tame) holds for every tower of Theorem 9.59.22, part 1, and $B = E_{s_1}(y)$ is algebraically maximal.
2. (DEG-p) fails for every tower of Theorem 9.59.22, part 1.
3. Fix a tower. There is a least index $i$ such that $L_i$ has a t-coordinate over $B$ and the condition of (DEG-p) fails at $i$. At this index $s_1$ is not a partner of the step, $[g_i]_{L_i}$ contains no t-coordinate of $L_i$ over $B$, and every representative of degree $p$ form of $[g_i]_{L_i}$ in every frame $(B, L_i, W)$ satisfies (BAL). There may be no such representative.
4. So if some field of (O2) has such an $s_1$, then Question 9.59.26 and (PART$\forall$) have negative answers, and Question 9.70.11 or Question 9.70.12 has a negative answer for the class of part 3.

Status: a result of this project from the amtame research notes, checked by the referee report on them.

This statement is not in Lean.

*Proof.* (1) A field of (O2) lies in cell 4 and has $\tau(F) = 2$. So $s_1$ satisfies (FD) (Theorem 9.59.4, part 2, applied to $s_1$ and to $t_1$). By Corollary 9.59.5, part 2, (i) is then the algebraic maximality of $N'$, so here Lemma 2.6.11 is not needed. Theorem 9.70.3 gives (AM-tame), and Corollary 9.70.4, part 2, gives that $B$ is algebraically maximal.

(2) By Corollary 9.59.23, part 1, (ii) fails for $s_1$. By Theorem 9.59.22, part 2, and part 1 of this corollary, (DEG-p) fails for every tower.

(3) The field $L_0$ has the t-coordinate $t$ over $B$. By the induction in the proof of Theorem 9.59.22, if the condition of (DEG-p) holds at all indices below $i$, then $L_i$ has a t-coordinate over $B$. Since (DEG-p) fails, there is a least index $i$ at which it fails, and $L_i$ has a t-coordinate over $B$. At this index ($\alpha$) of Proposition 9.70.9 fails. So ($\beta$), ($\gamma$) and ($\delta$) fail, which is the claim.

(4) A positive answer to Question 9.59.26 gives ($\alpha$) at every index, so (DEG-p) for the tower, against part 2. By Proposition 9.70.9, part 3, (PART$\forall$) fails as well. If both Questions 9.70.11 and 9.70.12 had positive answers for the class of part 3, then ($\beta$) would hold, by the paragraph after Question 9.70.12. $\square$

So on (O2) the hypothesis that fails is (DEG-p), and the qualifier "if $n_0 = 1$" of Corollary 9.59.23, part 2, is no longer needed. The conditional route of Corollary 9.59.23, part 4, loses one hypothesis. A positive answer to Question 9.59.26, together with a positive answer to Question 9.59.28 on every field of T5-R in cell 4 with $\tau = 2$, gives (TERM) for all data of T5-R in cell 4 with $\tau = 2$, and (O2) is empty. By Corollary 9.60.7, part 3, (TERM) on the data with $\tau = 2$ implies that (O2) is empty. The converse is not known: a field of cell 4 with $\tau = 2$ outside (O2) is not known to have a henselian good pair.

**Remark 9.70.14 (the known candidates).** On every known candidate for (O2) the natural first coordinate already fails (i). So Part B is not tested there. Section 9.59 treats the first member of a generating pair of a field of cell 4 (Proposition 9.59.8), the $p$-th powers in Setting H (Proposition 9.59.10), the base $N_1$ of Theorem 9.28.23 (Remark 9.59.11) and the examples of Example 9.59.29. We add the following.

1. The family $\mathcal{C}$ of Section 9.64, including Example 9.64.15 with the base E8 at $p = 3$. For a member, $h(B)(A)/h(B)$ is immediate of degree $p$ with $\wp(A) = Y$, so $h(B)$ is not algebraically maximal (Proposition 9.64.11, parts 1 and 5).
2. The one-class bases. They are not p.i.-maximal (Proposition 9.33.30), and they have a separable defect (Corollary 9.44.3). When the distance is finite, Corollary 9.59.5 links the two failures.
3. The bases $\varphi(Y)$ with $Y$ a one-class series and $\rho_0 \ne 0$. They are p.i.-maximal (Lemma 9.63.1), but $N_1(Y)/N_1$ is an immediate Artin-Schreier extension (Theorem 9.63.2, parts 2 and 3). So $N_1$ fails (i).
4. The bases with $0 \in R$ of Theorem 9.57.7. There $L_\Delta(A)/L_\Delta$ is an immediate Artin-Schreier extension at every admissible $\Delta$ (Theorem 9.57.7, part 3). So they fail (i).
5. The bases with $|R| \ge 2$ and (GEN). Here $h(B)$ is algebraically maximal (Corollary 9.57.5, part 1). But no generalized Hahn datum over such a base lies in (O2) (Corollary 9.57.5, part 2). Algebraic maximality of the base and membership in (O2) exclude each other here, as in Corollary 9.63.10.

So no $s_1$ with (i) is known on any candidate for (O2), and Question 9.59.28 is open. If one exists, (DEG-p) fails for it at some step, in the form of Corollary 9.70.13, part 3. (AM-tame) never fails.

Status: a remark of this project from the amtame research notes, checked by the referee report on them. It is proved by citation.

This statement is not in Lean.

### Part D. (TERM) at a field, and exchange on (O) with $\tau = 1$

With (AM-tame) proved, Theorem 9.59.22 becomes a sufficient condition for (TERM) at a given field, for any $\tau$. On a field of (O) with $\tau = 1$, a henselian good pair breaks the exchange property (Proposition 9.66.13). So a success of the route there would exhibit a failure of exchange. We work field by field: (TERM) as stated in Definition 9.24.17 fails at the field of Theorem 9.71.8, so we use it only at a given datum or at the fields of (O) with $\tau = 1$.

**Theorem 9.70.15 ((TERM) at a field from (DEG-p)).** Let the data be data of T5-R in cell 4, with any $\tau(F)$. Let $s_1 \in N_2$ satisfy (FD) and (i), let $N_2/N'$ be separable, and let (DEG-p) hold for some tower of Theorem 9.59.22, part 1, or equivalently (PART) (Proposition 9.70.9, part 2). Then (ii) holds for $s_1$, $N_2$ has a henselian good pair $(s_1, s)$, and (TERM) holds at $F$.

Status: a result of this project from the amtame research notes, checked by the referee report on them. It is relative to Theorem 2.6.8 [ER2], through Theorem 9.59.22.

This statement is not in Lean.

*Proof.* The value $\tau(F)$ enters Theorem 9.59.22 only through (FD), which we assume. Its hypothesis (AM-tame) holds by Theorem 9.70.3. So Theorem 9.59.22, part 2, gives (ii). By Corollary 9.59.5, part 2, $N'$ is algebraically maximal, so Proposition 9.59.6, part 3, gives a henselian good pair $(s_1, s)$. Then the conclusion of (TERM) in Definition 9.24.17, part 2, holds for $F$, so (TERM) holds at $F$. This is also Proposition 9.48.9, part 2. $\square$

**Proposition 9.70.16 (on (O) with $\tau = 1$, a success of (DEG-p) breaks exchange).** Let the data be data of T5-R, and let $F$ lie in (O) with $\tau(F) = 1$. Let $s_1 \in N_2$ satisfy (FD) and (i), let $N_2/N'$ be separable, and let (DEG-p) hold for some tower of Theorem 9.59.22, part 1. Then:

1. there is $s \in N_2$ such that $(s_1, s)$ is a henselian good pair for $N_2$;
2. $s_1 \notin F$, $s \notin \operatorname{cl}(s_1)$, $s_1 \in \operatorname{cl}(s) \setminus \operatorname{cl}(\emptyset)$, $F^h \subseteq \operatorname{cl}(s)$, $F \not\subseteq \operatorname{cl}(s_1)$, and M($K_0(s_1, s)$) holds; for each $s' \in F$ with $\nu(s' - s) > \operatorname{dist}(s, K_0(s_1)^{ac})$, the pair $(s', s_1)$ is in configuration (R);
3. the exchange property fails at $(s_1, s)$; it also fails at $(s_1, t_2)$ if $F \subseteq \operatorname{cl}(t_2)$, and at $(s_1, t_1)$ if $F \subseteq \operatorname{cl}(t_1)$; one of these two inclusions holds.

Status: a result of this project from the amtame research notes, checked by the referee report on them, with the repairs R7 and R9 of the report. It is relative to Theorem 2.6.8 [ER2], through Theorem 9.59.22.

This statement is not in Lean.

*Proof.* (1) A field of (O) lies in cell 4, so this is Theorem 9.70.15.

(2) By Proposition 9.59.9, $s_1 \notin F$. By Proposition 9.66.7, part 1, $(F, x) \in (\mathrm O)_G$. Corollary 9.66.11, part 2, for the henselian good pair $(t'_1, t'_2) = (s_1, s)$ of $F^h = N_2$ gives the other claims.

(3) By part 2, $s_1 \in \operatorname{cl}(s) \setminus \operatorname{cl}(\emptyset)$ and $s \notin \operatorname{cl}(s_1)$. So the exchange property fails at $(s_1, s)$ by its definition in Section 9.66, Part F. By Theorem 9.11.10, part 5, $F \subseteq \operatorname{cl}(t_2)$ or, after a swap, $F \subseteq \operatorname{cl}(t_1)$. The swapped data $(x, t_2, t_1)$ are data of T5-R for the same field, they lie in cell 4, and the class (O), the invariant $\tau(F)$ and the field $N_2$ do not depend on the order (Theorem 9.11.10, parts 1 and 3). Proposition 9.66.13, part 2, applied to the given data or to the swapped data, gives the failure at $(s_1, t_2)$ or at $(s_1, t_1)$. $\square$

So the exchange property fails in $F^h$ at the henselian good pair $(s_1, s)$, and at $(s_1, t_2)$ or $(s_1, t_1)$. In particular (EX-hgp) and (EX-O) fail at $F$. Equivalently: at a field $F$ of (O) with $\tau(F) = 1$ at which (EX-hgp) holds, for instance at which (EX-O) holds, (DEG-p) fails for every $s_1$ with (FD), (i) and $N_2/E_{s_1}$ separable. In a form that does not name (O): if (EX-hgp) holds at all fields of (O) with $\tau = 1$, and a field $F$ of T5-R in cell 4 with $\tau(F) = 1$ has an $s_1$ with (FD), (i), $N_2/E_{s_1}$ separable and (DEG-p), then $F$ does not lie in (O), so M($F$) holds (Theorem 9.10.16, part 1). The proof assumes no form of exchange. Parts 2 and 3 exhibit pairs of elements of $F^h$ at which exchange fails.

**Remark 9.70.17 ((TERM) at the fields with $\tau = 1$).**

1. A sufficient condition. By Theorem 9.70.15, (TERM) at $F$ follows from an $s_1$ with (FD), (i), $N_2/N'$ separable and (DEG-p), that is (PART) for some tower. The hypothesis (AM-tame) is no longer needed. The only open input on this route is (DEG-p), and by the paragraph after Question 9.70.12 it is positive answers to Questions 9.70.11 and 9.70.12 for the classes of the tower.
2. Not an equivalence. G-TERM' is sufficient for (TERM) at $F$. It is not known to be necessary: a henselian good pair need not have a separable-algebraically maximal first level, and Remark 9.59.11 gives a henselian good pair whose first level fails (i). Also no $s_1$ with (i) is known on any field of (O) (Question 9.59.28 and Remark 9.70.14).
3. Outside (O). On the fields of cell 4 that are not in (O), M already holds (Theorem 9.10.16, part 1), and Theorem 9.70.15 is a route to (TERM) at $F$ with no conflict.
4. On (O) with $\tau = 1$. There (TERM) at $F$ says that $N_2$ has a henselian good pair (Setting of Section 9.66). By Proposition 9.66.13, such a pair breaks exchange in $F^h$. So at a field of (O) with $\tau = 1$ where (EX-hgp) holds, (TERM) at $F$ fails. (EX-O), together with (TERM) at each field of (O) with $\tau = 1$, implies that (O) has no field with $\tau = 1$ (Corollary 9.66.14, part 2). Under (TERM) at these fields, (EX-O) is equivalent to this conclusion (the paragraph after Corollary 9.66.14). So it is a reformulation, not a reduction to weaker statements. (TERM) at each field of (O) with $\tau = 1$ is consistent with a field of (O) with $\tau = 1$ only if (EX-hgp) fails at every such field. A proof of (TERM) at a field of (O) with $\tau = 1$ by Theorem 9.70.15 would exhibit a failure of exchange there (Proposition 9.70.16).
5. (TERM) is not M. Theorem 9.70.15 gives a henselian good pair, not M. M on the fields of (O) with $\tau = 1$ is equivalent to (N1) and (N2) (Proposition 9.66.7, part 2), and M on (O) is equivalent to (O2) being empty, (N1) and (N2) (Theorem 9.46.5, part 2).

(TERM) as stated in Definition 9.24.17 fails at the field of Theorem 9.71.8, so we use it only at a given datum or at the fields of (O) with $\tau = 1$. No statement of this remark is about (TERM) on all data with $\tau = 1$.

Status: a remark of this project from the amtame research notes, checked by the referee report on them, with the repair R9 of the report.

This statement is not in Lean.

### What stays open

1. (DEG-p) for a tower of Theorem 9.59.22, and Questions 9.70.11 and 9.70.12, which together decide it at each step, and Question 9.75.19, which is the two together along a tower.
2. Questions 9.59.26, 9.59.27 and 9.59.28.
3. Whether (O2) is empty.
4. (TERM) at the fields of (O) with $\tau = 1$, and M on the fields of (O) with $\tau = 1$, that is (N1) and (N2). Status note: Section 9.105 proves (N1) (Corollary 9.105.51, part 4).
5. (EX-O), and (EX-hgp) at the fields of (O) with $\tau = 1$.
6. The general statement that a finite tame extension of a separable-algebraically maximal field is separable-algebraically maximal. The proof of Target T5 does not need it.
7. The converse of Corollary 9.60.7, part 3: whether an empty (O2) gives (TERM) for all data of T5-R in cell 4 with $\tau = 2$.

### Exercises

1. Prove Fact (AM). *Hint:* in a proper immediate algebraic extension, the separable closure of the base is immediate over the base. If it is the base, take an element $b \notin B$ with $b^p \in B$, as in the proof of Theorem 9.59.22, part 2.
2. In the proof of Lemma 9.70.1, check that $(\eta - \vartheta)^p = -\vartheta$ and that $\nu(\eta - c) = \nu(\theta - (c + c_0))$ for every $c \in R$. *Hint:* the Frobenius map is additive, and $\nu(\theta - (c + c_0)) < D < \delta_0/p$.
3. In the proof of Lemma 9.59.19, show that $a \mapsto a^*$ is a bijection of $A_N$. *Hint:* $p'$ is invertible modulo $N$.
4. Let $G$ be a finite $p$-group. Show that every proper subgroup lies in a maximal subgroup and that every maximal subgroup is normal of index $p$. *Hint:* a proper subgroup of a finite $p$-group is properly contained in its normalizer.
5. Let $\vartheta^p = u$ and $b_0 \in B$. Show that $u - b_0^p = (\vartheta - b_0)^p$, and deduce the value of the second term of $R_b$ in the proof of Theorem 9.70.7. *Hint:* the Frobenius map is additive.
6. Show that item 1 of (BAL) holds if and only if the representative is in case (iii) of Theorem 9.35.4 or is an attained obstruction. *Hint:* for finite $\delta$, Theorem 9.35.4 lists four cases, exactly one of which holds, and case (iii) has $\delta$ attained at $-a_1$.
7. Show that a representative with (BAL) has no $B$-point. *Hint:* a $B$-point $(b, c)$ gives $\wp(c) = a_0(b)$.
8. Let $U$ and $B'' = B_{N''}$ be as in Step 1 of the proof of Theorem 9.70.3. Show that $\nu U/\nu B''$ has no $p$-torsion. *Hint:* the class of $\gamma/N'$ is killed by $N'$, which is prime to $p$.
9. In the setting of Corollary 9.70.5, show that $L_\Delta = L \cdot K_\Delta$. *Hint:* a field algebraic over a henselian field is henselian, and a henselization is the smallest henselian field that contains the field.

### What this section does not prove

1. It does not prove (DEG-p) for any tower, and it does not decide Questions 9.70.11 and 9.70.12.
2. It does not prove condition (ii) for any first level of a field of cell 4. Theorem 9.59.22 is now conditional on (DEG-p) alone.
3. It does not find an $s_1$ with (i) on any field of (O), and it does not decide Question 9.59.28.
4. It does not prove (TERM) at any field of (O), and it does not state (TERM) on all data with $\tau = 1$. (TERM) as stated in Definition 9.24.17 fails at the field of Theorem 9.71.8.
5. It does not prove (EX-O), (N1), (N2) or that (O2) is empty.
6. It does not prove the general statement on tame extensions of separable-algebraically maximal fields (Remark 9.70.6, part 1).
7. No statement of this section is in Lean.

### The next step

The proved part is this. A separable-algebraically maximal first level stays separable-algebraically maximal along the tame tower (Theorem 9.70.3), so (AM-tame) is no longer a hypothesis. Over an algebraically maximal base, a representative of degree $p$ form gives a t-coordinate or is balanced (Theorem 9.70.7), and (DEG-p) is the statement that $s_1$ is a partner at each step of the tower (Proposition 9.70.9). On (O2), (DEG-p) fails for every first coordinate with (i) (Corollary 9.70.13), and on (O) with $\tau = 1$ a success of (DEG-p) breaks exchange (Proposition 9.70.16).

So the next step is the pair of Questions 9.70.11 and 9.70.12. They are not independent: at a class without a t-coordinate exactly one of them has a negative answer, and both have positive answers exactly when the condition (C-step) holds (Section 9.75, Theorem 9.75.3). A first test is the balanced configuration (BAL) itself: one can try to show that a defect class over $L$ never has a representative in case (iii) or in the attained obstruction over an algebraically maximal base, by a comparison of the representatives $e_b$ for different $b$. The other open input is Question 9.59.28, the existence of a first coordinate with (i) on cell 4.

### Status

- Lemmas 9.70.1 and 9.70.2, Theorem 9.70.3, Corollaries 9.70.4 and 9.70.5, Remark 9.70.6, Theorem 9.70.7, Corollary 9.70.8, Proposition 9.70.9, Remark 9.70.10, Questions 9.70.11 and 9.70.12, Corollary 9.70.13, Remark 9.70.14, Theorem 9.70.15, Proposition 9.70.16 and Remark 9.70.17 come from the amtame research notes. A referee report checked the notes. It found no wrong result. The only wrong item was a claimed equivalence of (O2) being empty with (TERM) on the data with $\tau = 2$, which the report replaced by the implication of the paragraph after Corollary 9.70.13 (repair R6).
- The section uses the repairs R1 to R9 of the report. R1: the citations of [Kuh-def] in the proof of Theorem 9.70.3. R2: the scope paragraph after Theorem 9.70.3. R3: the form of Corollary 9.70.5. R4: the exclusive form of Theorem 9.70.7. R5: the proof of ($\beta$) $\Rightarrow$ ($\alpha$) in Proposition 9.70.9. R6: the paragraph after Corollary 9.70.13. R7: the pair $(s', s_1)$ in Proposition 9.70.16, part 2. R8: the paragraph after Theorem 9.70.7 and the form of Question 9.70.12. R9: (EX-O) and (EX-hgp) in place of an unrestricted exchange property, in Proposition 9.70.16, the paragraph after it and Remark 9.70.17.
- Theorem 9.70.3 is relative to [Kuh-def, Theorems 4.6, 4.7 and 4.8 and Lemma 4.9] and to the Schur-Zassenhaus theorem. Theorem 9.70.15 and Proposition 9.70.16 are relative to Theorem 2.6.8 [ER2], through Theorem 9.59.22.
- The fact that (TERM) as stated fails at the field of Theorem 9.71.8 rests on the fact that this field lies in cell 4. This fact is Corollary 9.79.3, and Corollary 9.79.5 gives the failure of (TERM). The section uses it only to restrict (TERM) to a given datum or to the fields of (O) with $\tau = 1$.
- Status notes added to earlier sections: in Section 9.59, the introduction, Remark 9.59.16, Theorem 9.59.22, Corollary 9.59.23, Remark 9.59.24, the paragraph after Proposition 9.59.20, Remark 9.59.21, part 1, Questions 9.59.25, 9.59.26 and 9.59.28, and the closing lists; in Section 9.41, Proposition 9.41.14 and its applications; in Section 9.63, the clauses on Lemma 2.6.11 and item 6 of What this section does not prove.
- Left out: the list of known candidates of the notes has one more item from a research note that is not in the handbook, and we do not cite it. The effect of the results on the proof tree of the notes is turned into the status notes above. The unrestricted exchange property of an earlier note is not used, because it is false (Section 9.66, Part F).
- Section 9.75 shows how Questions 9.70.11 and 9.70.12 depend on each other (Theorem 9.75.3), and it extends the translate classes of (BAL) to representatives of any degree (Lemma 9.75.11).
- No statement of this section is in Lean.
- No outside expert has read this section.

### Notes and references

The section has two ideas. The first is that the separable defect of a tame extension can be pushed up the tame tower until it becomes an Artin-Schreier extension, because the ramification field of the union of the tower is the union itself. There the property (P$\infty$) gives the distance $0$, the Galois closure over the bottom field stays immediate, and a Schur-Zassenhaus complement brings a defect of $p$-power degree back to the bottom field. The second is that, over an algebraically maximal base, the constant terms of a representative of degree $p$ form are trivial or ramified, and a comparison of values in $p\Gamma$ fixes their largest values. So a representative either gives a t-coordinate or is balanced.

- [Kuh-def] F.-V. Kuhlmann, The defect, arXiv 1004.2135. Used: Theorems 4.6, 4.7 and 4.8 and Lemma 4.9, in Theorem 9.70.3.
- [ER2] F.-V. Kuhlmann, Elimination of ramification II: henselian rationality, Israel J. Math. 234 (2019), arXiv 1701.05508. Used: Theorem 2.6.8, through Theorem 9.59.22, in Theorem 9.70.15 and Proposition 9.70.16.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used: Artin-Schreier classes over a henselian base, through Lemma 9.28.1, and the theorem of Ostrowski (Volume 3, Theorem 3.1.4), in Theorems 9.70.3 and 9.70.7.
