---
title: The dominant index theorem
nodes: []
sources: [Kap42, Kuh10]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The dominant index theorem

This section proves the dominant index theorem, Theorem 4.4.4. Let $\wp(\theta) = g$ be an Artin-Schreier defect step over $N = K(t)^h$, in the setting of Section 4.2. The theorem says that a change of representative gives $g - \wp(c) = f_1(t)$ with a polynomial $f_1$ whose dominant set is $M(f_1) = \{1\}$. Then $f_1(t)$ is a new coordinate of $N$, and the step is $F^h = K(\theta - c)^h$ with an element $\theta - c$ that is transcendental and immediate over $K$. The section also proves the two results that the proof needs: Lemma 4.4.1, which finds an explicit Artin-Schreier root in a tie, and Theorem 4.4.2, which says that a tie that contains the index $1$ has a top value in $p\Gamma$. Lemma 4.4.3 is an additive normal form. Proposition 4.4.5 and Examples 4.4.6 to 4.4.10 show the results on explicit series. Lemma 4.4.11 checks that the tame base $K'$ of Step 0 of Theorem 4.4.2 is a monomial base. Remarks 4.4.12 and 4.4.13 say where the proofs use $t \in H$, and that we know no example of Case 2 of Theorem 4.4.4.

Theorem 4.4.4 is used in Section 4.5 and after. It reduces each Artin-Schreier defect step over $N$ to a step over the henselization of a rational function field $K(\vartheta)$, with a coordinate $\vartheta$ at a finite distance from $K$.

### The idea

The distance of $g = f(t)$ to $K$ is the minimum of the numbers $\beta_j + j\lambda$, and $M(f)$ is the set of the indices where the minimum occurs (Lemma 4.2.26). The proof has two halves. The Frobenius reduction of Section 4.3 gives a representative $f^0$ with $1 \in M(f^0)$, and with a top index $J$ whose value $\beta_J$ is not in $p\Gamma$ if $J > 1$. Theorem 4.4.2 says that in a defect step, a tie that contains the index $1$ has $\beta_J \in p\Gamma$. Its proof finds an explicit root inside $N$ (Lemma 4.4.1). Then it moves the problem to the coordinate $\theta$ by an embedding into a Hahn field, and it finds there a ramified extension inside the immediate field $F^h$. This is a contradiction. If the Frobenius reduction gives the distance $0$, a separate argument with the additive normal form of Lemma 4.4.3 is used (Theorem 4.4.4, Case 2).

### Dependencies

We list the statements that each main proof uses, so that a reader can check that no statement is used before it is proved.

- Lemma 4.4.1 uses Lemmas 4.2.19, 4.2.25, 4.2.26 and 4.2.27.
- Theorem 4.4.2 uses Lemmas 4.3.4 and 4.3.3, Lemma 4.4.11, Corollary 4.3.2 (2), Lemmas 4.2.30, 4.2.28 and 4.2.17, Lemma 4.4.1, Lemmas 4.2.19, 4.2.15, 4.2.16, 4.2.20, 4.2.21 (2), 4.2.27 and 4.2.31. Through these it uses Theorems 4.2.5 to 4.2.8, 4.2.10 and 4.2.11 and Lemmas 4.2.12 and 4.2.13. It does not use Theorem 4.2.9.
- Lemma 4.4.11 uses Lemma 4.2.12 and Theorems 4.2.7, 4.2.10 and 4.2.11. It does not use Theorems 4.4.2 and 4.4.4. So the reference from Step 0 of Theorem 4.4.2 to Lemma 4.4.11, which comes later in the text, does not make a circle.
- Theorem 4.4.4 uses Lemmas 4.2.29, 4.2.19 and 4.2.30, Definitions 4.3.8 and 4.3.10, Lemma 4.3.9, Corollary 4.3.11, Lemmas 4.3.5 (including part 3) and 4.3.7, Corollary 4.3.2 (1), Lemmas 4.2.25, 4.2.26 and 4.2.27, Theorem 4.4.2, Lemma 4.4.3 with Lemma 4.2.18, Lemmas 4.2.31, 4.2.20, 4.2.15, 4.2.16 and 4.2.32, and Lemma 4.2.13.

The proofs do not use [Kap42, Theorem 2] as a quoted result, and they use only the lower bound of Corollary 4.3.11 (5). Theorems 4.4.2 and 4.4.4 are not used in any lemma.

### An explicit root in a tie

**Lemma 4.4.1 (an explicit root).** Let $(K_0, t)$ be admissible with $K_0 \in \{K, K'\}$ and $\lambda = \operatorname{dist}(t, K_0) \in \Gamma_0$. Let $f \in K_0^h[T]$ and $g = f(t)$, and assume that $1 \in M(f)$ and $J(f) = p^\ell$ with $\ell \ge 1$. Then there is a monomial $\kappa = c\,x^{-\lambda_g}$ with $c \in k^\times$ such that for each large $r$ there is $X_r \in K_0[t]$ with $\nu(\wp(X_r) - \kappa(g - f(a_r))) > 0$. So $\kappa(g - f(a_r)) \in \wp(K_0(t)^h)$ for each large $r$.

*Proof.* Let $D = \deg f$. Since $1 \in M(f)$, Lemma 4.2.26 gives $\lambda_g = \beta_1 + \lambda$. The number $\beta_1$ is the value of an element of $K_0(t)^h \subseteq H_0$, so $\lambda_g \in \Gamma_0$. Put $\pi = x^{\lambda_g} \in K_0$ and $\epsilon_j^{(r)} = f^{[j]}(a_r)x^{j\lambda}/\pi \in K_0^h$ for $1 \le j \le D$. We need $\lambda \in \Gamma_0$ here, so that $x^{j\lambda} \in K_0$.

The residues. Choose $r_0$ so large that Lemma 4.2.25 holds for $r \ge r_0$: $\nu(f^{[j]}(a_r)) = \beta_j$, and $\psi_j(r) = \nu(f^{[j]}(t) - f^{[j]}(a_r))$ increases strictly and is larger than $\beta_j$, for each $j$ with $f^{[j]} \ne 0$. Then $\nu(\epsilon_j^{(r)}) = \beta_j + j\lambda - \lambda_g \ge 0$, with equality exactly for $j \in M(f)$. By Lemma 4.2.27, $M(f) \subseteq \{1, p, \dots, p^\ell\}$. For $p^i \in M(f)$ let $\bar e_i \in k^\times$ be the residue of $\epsilon_{p^i}^{(r_0)}$. For $p^i \notin M(f)$ put $\bar e_i = 0$. For each $j$ put $\bar e_{(j)} = \bar e_i$ if $j = p^i$, and $\bar e_{(j)} = 0$ if $j$ is not a power of $p$.

The uniform bound. We show that the residues do not depend on $r$, with a uniform bound. For $j \notin M(f)$ and $r \ge r_0$, $\nu(\epsilon_j^{(r)} - \bar e_{(j)}) = \nu(\epsilon_j^{(r)}) = \beta_j + j\lambda - \lambda_g > 0$, a constant. For $j \in M(f)$ and $r \ge r_0$,
$$\nu(\epsilon_j^{(r)} - \epsilon_j^{(r_0)}) = \nu(f^{[j]}(a_r) - f^{[j]}(a_{r_0})) - \beta_j \ge \min(\psi_j(r), \psi_j(r_0)) - \beta_j = \psi_j(r_0) - \beta_j > 0,$$
and $\nu(\epsilon_j^{(r_0)} - \bar e_{(j)}) > 0$. So the residue of $\epsilon_j^{(r)}$ is $\bar e_{(j)}$ for each $r \ge r_0$. These are finitely many positive constants, so there is $\eta > 0$ with $\nu(\epsilon_j^{(r)} - \bar e_{(j)}) \ge \eta$ for each $j$ and each $r \ge r_0$.

The additive polynomial. Put $\bar L(Z) = \sum_{i = 0}^\ell\bar e_iZ^{p^i} \in k[Z]$. It is additive. Its degree is $p^\ell$, because $\bar e_\ell \ne 0$ since $J = p^\ell \in M(f)$. It is separable, because $\bar L' = \bar e_0 \ne 0$ since $1 \in M(f)$. So its kernel $V \subset k$ is an $\mathbb{F}_p$-space with $p^\ell$ elements, and $\bar L(Z) = \bar e_\ell\prod_{\zeta \in V}(Z - \zeta)$. For a subspace $U$, the polynomial $\bar L_U(Z) = \prod_{u \in U}(Z - u)$ is additive, with the linear coefficient $\pm\prod_{u \ne 0}u \ne 0$. We prove this by induction. If $U = U_1 \oplus \mathbb{F}_pu_1$, then
$$\bar L_U(Z) = \prod_{c \in \mathbb{F}_p}\bar L_{U_1}(Z - cu_1) = \prod_{c \in \mathbb{F}_p}\big(\bar L_{U_1}(Z) - c\bar L_{U_1}(u_1)\big) = \bar L_{U_1}(Z)^p - \bar L_{U_1}(u_1)^{p - 1}\bar L_{U_1}(Z),$$
by the identity $\prod_{c \in \mathbb{F}_p}(Y - cb) = Y^p - b^{p - 1}Y$. Since $\ell \ge 1$, we can take a subspace $U \subset V$ of codimension $1$, an element $\zeta_0 \in V \setminus U$, and $b = \bar L_U(\zeta_0)$, which is not $0$. The same computation gives
$$\prod_{\zeta \in V}(Z - \zeta) = \bar L_U(Z)^p - b^{p - 1}\bar L_U(Z).$$
The root. Let $r \ge r_0$. Put $z = u_r/x^\lambda$ and $X_r = \bar L_U(z)/b$. Then $X_r \in K_0[t]$, because $x^\lambda \in K_0$. We have
$$\wp(X_r) = \frac{\bar L_U(z)^p - b^{p - 1}\bar L_U(z)}{b^p} = \frac{\bar L(z)}{\bar e_\ell b^p}.$$
The Taylor formula at $a_r$ gives
$$g - f(a_r) = \sum_{j = 1}^Df^{[j]}(a_r)u_r^j = \pi\bar L(z) + \pi\sum_{j = 1}^D(\epsilon_j^{(r)} - \bar e_{(j)})z^j.$$
Since $\nu(z) = \gamma_r - \lambda < 0$, the last sum has a value at least $\eta - D(\lambda - \gamma_r)$. Put $\kappa = 1/(\pi\bar e_\ell b^p)$. It is a monomial of value $-\lambda_g$, and
$$\wp(X_r) - \kappa(g - f(a_r)) = -\frac{1}{\bar e_\ell b^p}\sum_{j = 1}^D(\epsilon_j^{(r)} - \bar e_{(j)})z^j.$$
This has a value at least $\eta - D(\lambda - \gamma_r)$, which is positive for large $r$. The field $K_0(t)^h$ lies in $H_0$, so it has the residue field $k$, and Lemma 4.2.19 in $K_0(t)^h$ gives the last sentence. $\square$

Status: a result of this project, with cited input [Kap42, Theorem 3] and [Kuh10, Theorem 1.1] through Lemmas 4.2.25 to 4.2.27. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

### Ties that contain the index 1

**Theorem 4.4.2 (ties in a defect step).** Let $f \in K^h[T]$ and $g = f(t)$, and assume that $1 \in M(f)$ and $J = J(f) > 1$. If $\wp(\theta) = g$ is a defect step over $N$, then $\beta_J \in p\Gamma$.

*Proof.* Assume that $\wp(\theta) = g$ is a defect step and that $\beta_J \notin p\Gamma$. The number $\beta_J$ is in $\Gamma$, because it is the value of an element of $N \subseteq H$. By Lemma 4.2.27, $J = p^\ell$ with $\ell \ge 1$.

Step 0 (the base change). We have $\beta_1 + \lambda = \beta_J + J\lambda$, so $(J - 1)\lambda \in \Gamma$. So $\lambda \in \mathbb{Q}\Gamma$, and the order $d$ of $\lambda$ modulo $\Gamma$ divides $J - 1$. So $\gcd(d, p) = 1$. Let $\Gamma' = \Gamma + \mathbb{Z}\lambda$, $K'$, $N' = K'(t)^h$ and $F'^h = N'(\theta)$ be as in Lemma 4.3.4 with $\varpi = \lambda$. By that lemma, $F'^h$ is a defect step over $N'$ with the value group $\Gamma'$. Since $\lambda \in \mathbb{Q}\Gamma$, Lemma 4.4.11 shows that $K'$ is a monomial base with the value group $\Gamma'$ and the residue field $k$, and that $K'^h = K^h(x^\lambda)$. Its proof uses only Sections 4.2 and 4.3. So Corollary 4.3.2 (2) applies: $(K', t)$ is admissible with $\operatorname{dist}(t, K') = \lambda \in \Gamma'$ and the same sequence $(a_r)$, the numbers $\beta_j$ and the set $M(f)$ do not change, and $\lambda_g = \operatorname{dist}(g, K') = \operatorname{dist}(g, K)$. By Lemma 4.3.3, $\beta_J \notin p\Gamma'$. Since $\lambda \in \Gamma'$ and $p \mid J$, we have $J\lambda \in p\Gamma'$. Lemma 4.2.26 gives $\lambda_g = \beta_J + J\lambda$, so $\lambda_g \notin p\Gamma'$. In particular $\lambda_g \ne 0$. By Lemma 4.2.30 (2) over $K'$, $\lambda_g \le 0$. So $\lambda_g < 0$. From now on the base is $K'$, the Hahn field is $H' = k((x^{\Gamma'}))$, and the words odd and the map $R$ refer to $\Gamma'$.

Step 1 (the coordinate $\theta$). By Lemma 4.2.30 (3) over $K'$, $\theta$ is transcendental over $K'$ and $\operatorname{dist}(\theta, K') < \infty$. Also $\theta \notin K'^h$, because $\theta \notin N'$. We apply Lemma 4.2.28 with $K_0 = K'$, $L_1 = F'^h$ and $\vartheta = \theta$. The field $F'^h$ is henselian, it contains $K'^h$, and it has the value group $\Gamma'$ and the residue field $k$. We get $\xi \in H'$ and a valued isomorphism $\iota : N_1 = K'(\theta)^h \to K'(\xi)^h \subseteq H'$ over $K'^h$ with $\iota(\theta) = \xi$, and $\lambda_1 = \operatorname{dist}(\xi, K') = \operatorname{acc}(\xi)$. Since $g = \wp(\theta) \in N_1$ and $\iota(g) = \wp(\xi)$, Lemma 4.2.28 and Lemma 4.2.15 (2) give
$$\operatorname{acc}(\wp(\xi)) = \operatorname{dist}(\wp(\xi), K') = \operatorname{dist}(g, K') = \lambda_g < 0.$$
If $\lambda_1 \ge 0$, then $\operatorname{acc}(\xi^p) = p\lambda_1 \ge 0$ (Lemma 4.2.15 (3)), and Lemma 4.2.15 (4) gives $\operatorname{acc}(\wp(\xi)) \ge 0$, which is false. So $\lambda_1 < 0$ and $\operatorname{acc}(\xi^p) = p\lambda_1 < \lambda_1$. Lemma 4.2.15 (4) then gives $\lambda_g = p\lambda_1$.

Step 2 (the root). The hypotheses of Lemma 4.4.1 over $K_0 = K'$ hold by Step 0. That lemma gives $\kappa = c\,x^{-\lambda_g}$, a large $r$ and $X_r \in K'[t]$ with $\nu(\wp(X_r) - \kappa(g - f(a_r))) > 0$. By Lemma 4.2.19 in $N'$, take $e \in N'$ with $\wp(e) = \kappa(g - f(a_r)) - \wp(X_r)$. Put $X = X_r + e \in N' \subseteq F'^h$ and $A = f(a_r) \in K^h$. Then
$$\wp(X) = \kappa(\wp(\theta) - A) =: g^* \in N_1.$$
The field $N_1(X)$ lies in $F'^h$, so its value group lies in $\Gamma'$.

Step 3 (the support). We have $\iota(g^*) = \kappa\xi^p - \kappa\xi - \kappa A \in H'$. We study the three terms. The exponent $-\lambda_g$ of $\kappa$ is not in $p\Gamma'$, and $\operatorname{supp}(\xi^p) \subseteq p\Gamma'$, so $\kappa\xi^p$ is odd. By Lemma 4.2.15 (3), $\operatorname{acc}(\kappa\xi^p) = -\lambda_g + p\lambda_1 = 0$. So by Lemma 4.2.15 (1), the support of $R(\kappa\xi^p) = (\kappa\xi^p)_{<0}$ (Lemma 4.2.20 (3)) is infinite in each interval $(-\epsilon, 0)$. Next, $\operatorname{acc}(\kappa\xi) = -\lambda_g + \lambda_g/p > 0$, so $R(\kappa\xi)$ has a finite support by Lemmas 4.2.16 and 4.2.20 (4). Last, $\kappa A \in K'^h$, so $R(\kappa A)$ has a finite support by Lemma 4.2.20 (5). The map $R$ is additive, so $R(\iota(g^*))$ has infinitely many support points in $(-\epsilon, 0)$. In particular $R(\iota(g^*)) \ne 0$ and $\nu(R(\iota(g^*))) < 0$. The three terms have the accumulation values $0$, a positive number, and $\infty$ (Lemma 4.2.15 (5)). So Lemma 4.2.15 (4), used twice, and Lemma 4.2.15 (2) give $\operatorname{dist}(\iota(g^*), K') = \operatorname{acc}(\iota(g^*)) = 0$. So $\nu(R(\iota(g^*))) < 0 = \operatorname{dist}(\iota(g^*), K')$.

Step 4 (the contradiction). The minimal polynomial of $X$ over $N_1$ divides $Z^p - Z - g^*$. So $\iota$ extends to a field embedding $\iota_1 : N_1(X) \to \Omega$, and $\vartheta = \iota_1(X)$ is a root of $\wp(Z) = \iota(g^*)$. The valuation of $\Omega$, pulled back by $\iota_1$, extends the valuation of the henselian field $N_1$. This extension is unique by Theorem 4.2.11 (4), so $\iota_1$ keeps $\nu$. Lemma 4.2.31 over $K'$ with $w = \iota(g^*) \in H'$ gives $e' \in K'^h$ with $\nu(\vartheta - e') \notin \Gamma'$. The map $\iota_1$ fixes $K'^h$, so $\nu(X - e') = \nu(\vartheta - e') \notin \Gamma'$. But $X - e' \in F'^h$, whose value group is $\Gamma'$. This is a contradiction. So $\beta_J \in p\Gamma$. $\square$

Status: a result of this project, with cited input Theorems 4.2.5 to 4.2.8, 4.2.10 and 4.2.11 and Lemmas 4.2.12 and 4.2.13, among them [Kap42, Theorem 3] and [Kuh10, Theorem 1.1]. The proof is new, and it is not yet in a journal. The conclusion is also stated in Remark 3.54.16, as a consequence of Volume 5, Theorem 4.7.11. The proof here is different, and it does not use that theorem.

This statement is not in Lean.

### The normal form and the main theorem

**Lemma 4.4.3 (an additive normal form).** Let $n \ge \ell \ge 1$, let $C_0, \dots, C_n \in K^h$, and let $\lambda$ be a real number. Put $\mu_i = \nu(C_i) + p^i\lambda$. Assume that $\mu_i \ge 0$ for each $i$, that $\mu_\ell = 0$ with $\nu(C_\ell) \notin p\Gamma$, and that $\mu_i > 0$ for $i > \ell$. Let $u$ be an element of a field that contains $K^h$. Then there are $\varphi_1, \dots, \varphi_n \in K^h$ and $C'_0, \dots, C'_n \in K^h$ such that, with $c_N = \sum_{i = 1}^n\varphi_iu^{p^{i - 1}}$,
$$\sum_{i = 0}^nC_iu^{p^i} - \wp(c_N) = \sum_{i = 0}^nC'_iu^{p^i}.$$
Each $C'_i$ with $i \ge 1$ is odd, $\nu(C'_\ell) = \nu(C_\ell)$, and $\nu(C'_i) + p^i\lambda \ge 0$ for each $i \ge 0$.

*Proof.* We move the $p$-th power part of each coefficient one index down, from the top. Put $C_n^{(n)} = C_n$. For $i = n, n - 1, \dots, 1$ in this order, write $C_i^{(i)} = \varphi_i^p + C'_i$ by Lemma 4.2.18 for $L = K^h$, and put $C_{i - 1}^{(i - 1)} = C_{i - 1} + \varphi_i$. The coefficient of index $i - 1$ changes only at this pass. Put $C'_0 = C_0^{(0)}$. Since
$$\wp(\varphi u^{p^{i - 1}}) = \varphi^pu^{p^i} - \varphi u^{p^{i - 1}},$$
each pass replaces $C_i^{(i)}u^{p^i}$ by $C'_iu^{p^i} + \varphi_iu^{p^{i - 1}}$, and we get the identity. For a coefficient $C$ of index $i$ write $\mu(C) = \nu(C) + p^i\lambda$. By Lemma 4.2.18, $\nu(\varphi_i^p) \ge \nu(C_i^{(i)})$, so
$$\nu(\varphi_i) + p^{i - 1}\lambda \ge \mu(C_i^{(i)})/p.$$
So a term that moves down to the index $i - 1$ has $\mu \ge 0$ if $\mu(C_i^{(i)}) \ge 0$, and $\mu > 0$ if $\mu(C_i^{(i)}) > 0$. Downward induction gives: $\mu(C_i^{(i)}) > 0$ for $i > \ell$, and $\mu(C_i^{(i)}) \ge 0$ for each $i$. At the index $\ell$, the term that moves down from $\ell + 1$ has $\mu > 0 = \mu(C_\ell)$, so $\nu(C_\ell^{(\ell)}) = \nu(C_\ell) \notin p\Gamma$. By Lemma 4.2.18, $\nu(C'_\ell) = \nu(C_\ell^{(\ell)}) = \nu(C_\ell)$, $\nu(C'_i) \ge \nu(C_i^{(i)})$ for $i \ge 1$, and each $C'_i$ with $i \ge 1$ is odd, because $K^h \subseteq H$. So $\nu(C'_i) + p^i\lambda \ge \mu(C_i^{(i)}) \ge 0$ for each $i \ge 0$. $\square$

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

**Theorem 4.4.4 (the dominant index theorem).** Let $\wp(\theta) = g$, with $g \in N$, be a defect step over $N$. Then there are $c \in N$ and $f_1 \in K^h[T]$ with $g - \wp(c) = f_1(t)$ and $J(f_1) = 1$, that is $M(f_1) = \{1\}$. So $F^h = N(\theta) = K(\theta - c)^h$, and $\theta - c$ is transcendental and immediate over $K$, with a finite distance $\operatorname{dist}(\theta - c, K)$.

*Proof.* The reduction. By Lemma 4.2.29 for $(K, t)$ there is $f \in K[S]$ with $\nu(g - f(t)) > 0$. By Lemma 4.2.19 in $N$, $g - f(t) = \wp(c_1)$ with $c_1 \in N$. So $f(t)$ is a representative, and we can assume $g = f(t)$ with $f \in K^h[S]$. At the end, $c$ is $c_1$ plus the elements of $N$ found below. By Lemma 4.2.30 (1), $f$ is not constant. If $E = 0$ in Section 4.3, then $M(f) = \{1\}$, and $f_1 = f$. Let $E \ge 1$, take a good $r$, and let $c_r$, $f^{(r)}$, $T$ and $\mu'$ be as in Definitions 4.3.8 and 4.3.10.

The components. By Lemma 4.3.5 (2) and Lemma 4.3.5 (1) for $F_0 = K^h$, $K_E^h = K^h(y) = \bigoplus_ay^aK^h$. So we can write $c_r = \sum_{a \in G}c^a$ with $c^a \in y^aK^h[S]$. Put $f^0 = f - \wp(c^0) \in K^h[S]$. It is a polynomial representative, because $c^0(t) \in N$. By Lemma 4.3.5 (1) with $F_0 = F^h$, $N_E(\theta) = F^h(y) = \bigoplus_ay^aF^h$. In this sum the components of $T = \theta - c_r(t)$ are $T_0 = \theta - c^0(t)$ and $T_a = -c^a(t)$ for $a \ne 0$. By Lemma 4.3.7 and Corollary 4.3.11 (5), $\operatorname{dist}(c^a(t), K_E) \ge \mu'/p$ for $a \ne 0$.

(a) Since $\wp$ is additive,
$$f^0 = f^{(r)} + \sum_{a \ne 0}\big((c^a)^p - c^a\big).$$
The term $(c^a)^p$ has the degree $pa$, and $-c^a$ has the degree $a \ne 0$. The polynomial $f^0$ has the degree $0$, so it is equal to its component of degree $0$:
$$f^0 = [f^{(r)}]_0 + \sum_{a \ne 0,\ pa = 0}(c^a)^p.$$
We evaluate at $t$, which has the degree $0$. By Lemma 4.3.7 with $F_0 = N$, $\operatorname{dist}([f^{(r)}]_0(t), K_E) \ge \mu'$, and $\operatorname{dist}(c^a(t)^p, K_E) \ge p\cdot\mu'/p = \mu'$. By Lemma 4.2.15 (4) and Corollary 4.3.2 (1), $\lambda_{f^0(t)} = \operatorname{dist}(f^0(t), K_E) \ge \mu'$.

(b) The Hasse derivatives keep the degree, and Lemma 4.3.5 (3) applies to polynomials over $K_E^h$. So for $j \ge 1$,
$$f^{0[j]} = [f^{(r)[j]}]_0 + \sum_{a \ne 0,\ pa = 0}\big((c^a)^{[j/p]}\big)^p,$$
where the sum occurs only if $p \mid j$.

The classes. Let $a \ne 0$ with $pa = 0$ in $G$. Then $a = p^{E - 1}a'$ with $a' \in \{0, \dots, p - 1\}^m \setminus \{0\}$, and $y^{pa} = x^{a'}$. Put $e_a = \sum_ia'_i\nu(x_i)$. These numbers are not in $p\Gamma$, and they are pairwise distinct modulo $p\Gamma$, because $\nu(x_1), \dots, \nu(x_m)$ is a basis of $\Gamma$. For $l \ge 0$, $(c^a)^{[l]}(t) \in y^aN$. So $((c^a)^{[l]}(t))^p = x^{a'}w_a^p$ with $w_a \in N$, and its value, if it is not $0$, lies in $e_a + p\Gamma$.

Case 1: $\mu' < 0$. Since the derivative of a $p$-th power is $0$, (a) gives $\partial_Sf^0 = \partial_Sf^{(r)} - \sum_{a \ne 0}\partial_Sc^a$. By Corollary 4.3.11 (3), $\nu(\partial_Sf^{(r)}(t)) = \nu(h^{[1]}(t)) = \mu' - \lambda$. Let $a \ne 0$. If $c^a$ is not constant, Lemma 4.2.26 over $(K_E, t)$ gives $\operatorname{dist}(c^a(t), K_E) \le \nu(\partial_Sc^a(t)) + \lambda$. So $\nu(\partial_Sc^a(t)) \ge \mu'/p - \lambda > \mu' - \lambda$, and here we use $\mu' < 0$. If $c^a$ is constant, then $\partial_Sc^a = 0$. So $\beta_1(f^0) = \mu' - \lambda$. Lemma 4.2.26 over $(K, t)$ gives $\lambda_{f^0(t)} \le \beta_1(f^0) + \lambda = \mu'$. With (a), $\lambda_{f^0(t)} = \mu'$ and $1 \in M(f^0)$. Assume that $J = J(f^0) > 1$. By Lemma 4.2.27, $J$ is a power of $p$, so $p \mid J$. Since $J \in M(f^0)$, $\beta_J(f^0) = \mu' - J\lambda$. We use (b) with $j = J$. By Lemma 4.3.5 (1) for $F_0 = N$, the first term has a value at least $\nu(f^{(r)[J]}(t)) = \nu(h^{[J]}(t))$. By Corollary 4.3.11 (3), the index $1$ is the only index in $M(h)$, so $\nu(h^{[J]}(t)) + J\lambda > \mu'$. So the sum
$$\Sigma = \sum_{a \ne 0,\ pa = 0}\big((c^a)^{[J/p]}(t)\big)^p$$
has the value $\mu' - J\lambda$. In particular $\Sigma \ne 0$. The nonzero terms of $\Sigma$ have values in the pairwise distinct classes $e_a + p\Gamma$. So the value of $\Sigma$ is the least of these values, and it lies in some $e_a + p\Gamma$, not in $p\Gamma$. So $\beta_J(f^0) \notin p\Gamma$. But $\wp(\theta - c^0(t)) = f^0(t)$ is a defect step, with the same field $F^h$, and $1 \in M(f^0)$ and $J(f^0) > 1$. So Theorem 4.4.2 gives $\beta_J(f^0) \in p\Gamma$. This is a contradiction. So $J(f^0) = 1$, and we take $f_1 = f^0$.

Case 2: $\mu' = 0$. By (a), $\lambda_{f^0(t)} \ge 0$, and by Lemma 4.2.30 (2), $\lambda_{f^0(t)} \le 0$. So the set of the polynomial representatives $f_1$ with $\lambda_{f_1(t)} = 0$ is not empty. Each of them is not constant (Lemma 4.2.30 (1)). Choose $f_1$ in this set with $J = J(f_1) = \max M(f_1)$ as small as possible, and assume that $J > 1$. By Lemma 4.2.27, $J = p^\ell$ with $\ell \ge 1$. Write $\beta_j = \beta_j(f_1)$. By Lemma 4.2.26, $\beta_j + j\lambda \ge 0$ for each $j$, with equality exactly for $j \in M(f_1)$.

Sub-case 2a: $\beta_J \in p\Gamma$. Let $\alpha x^{\beta_J}$ be the term of least value of $f_1^{[J]}(t) \in H$, and put $b = \alpha^{1/p}x^{\beta_J/p} \in K$. Put
$$f_2 = f_1 - \wp(bS^{J/p}) = f_1 - b^pS^J + bS^{J/p}.$$
It is a polynomial representative, and it is not constant by Lemma 4.2.30 (1). By Lemma 4.2.13 (1), $(S^J)^{[j]} = 0$ for $0 < j < J$ and $(S^J)^{[J]} = 1$. In the same way, $(S^{J/p})^{[j]}$ is $1$ for $j = J/p$ and $0$ for the other $j \ge 1$. So $f_2^{[j]} = f_1^{[j]}$ for $j \notin \{J/p, J\}$. Next, $\nu(f_2^{[J]}(t)) = \nu(f_1^{[J]}(t) - b^p) > \beta_J$, so $\beta_J(f_2) + J\lambda > 0$. Last, $\nu(b) + (J/p)\lambda = (\beta_J + J\lambda)/p = 0$, so $\beta_{J/p}(f_2) + (J/p)\lambda \ge 0$. By Lemma 4.2.26, $\lambda_{f_2(t)} \ge 0$, and by Lemma 4.2.30 (2), $\lambda_{f_2(t)} = 0$. So $M(f_2) \subseteq (M(f_1) \setminus \{J\}) \cup \{J/p\}$. Since $J = \max M(f_1)$, each element of $M(f_2)$ is smaller than $J$, so $J(f_2) < J$. This contradicts the choice of $f_1$. So this sub-case does not occur.

Sub-case 2b: $\beta_J \notin p\Gamma$. If $\lambda \in \Gamma$, then $J\lambda \in p\Gamma$ and $\beta_J = -J\lambda \in p\Gamma$, which is false. So $\lambda \notin \Gamma$. Then $1 \notin M(f_1)$, because $\beta_1 + \lambda = 0$ would give $\lambda \in \Gamma$. Fix a large $r$ such that Lemma 4.2.25 holds for $f_1$ and all its Hasse derivatives. Let $n$ be the largest integer with $p^n \le \deg f_1$. Then $n \ge \ell$. The Taylor formula at $a_r$ gives
$$f_1(t) = A_r + \sum_{i = 0}^nC_iu_r^{p^i} + B_r,$$
with $A_r = f_1(a_r)$, $C_i = f_1^{[p^i]}(a_r)$, and $B_r = \sum_jf_1^{[j]}(a_r)u_r^j$ over the $j \ge 1$ that are not powers of $p$. Let $j = j'p^e$ with $p \nmid j'$, $j' > 1$ and $f_1^{[j]} \ne 0$. Lemma 4.2.27 gives $\beta_j + j\lambda > \beta_{p^e} + p^e\lambda \ge 0$. So for large $r$ the term of index $j$ has the value $\beta_j + j\gamma_r > 0$. So $\nu(B_r) > 0$, and $B_r = \wp(c_B)$ with $c_B \in N$ by Lemma 4.2.19. Put $\mu_i = \nu(C_i) + p^i\lambda$. By Lemma 4.2.25, $\mu_i = \beta_{p^i} + p^i\lambda$. Then $\mu_i \ge 0$ for each $i$, $\mu_\ell = 0$ with $\nu(C_\ell) = \beta_J \notin p\Gamma$, $\mu_i > 0$ for $i > \ell$ because $J = \max M(f_1)$, and $\mu_0 > 0$ because $1 \notin M(f_1)$.

The normal form. Lemma 4.4.3 with $u = u_r$ gives $c_N \in N$ and $C'_0, \dots, C'_n \in K^h$ with
$$\sum_{i = 0}^nC_iu_r^{p^i} - \wp(c_N) = C'_0u_r + \sum_{i \ge 1}C'_iu_r^{p^i}.$$
Put $\mu'_i = \nu(C'_i) + p^i\lambda$. Then $\mu'_\ell = 0$ and $\mu'_i \ge 0$ for each $i \ge 1$, so $\min_{i \ge 1}\mu'_i = 0$. Also $\mu'_0 = \nu(C'_0) + \lambda \ge 0$, and $\mu'_0 \ne 0$, because $\nu(C'_0) \in \Gamma$ and $\lambda \notin \Gamma$. So $\mu'_0 > 0$, or $C'_0 = 0$.

The ramification. Put
$$\tilde g = f_1(t) - \wp(c_B) - \wp(c_N) = A_r + C'_0u_r + O_r, \qquad O_r = \sum_{i \ge 1}C'_iu_r^{p^i}.$$
It is a representative, and $\tilde g \in H$. Consider the polynomial $\tilde f = A_r + C'_0(S - a_r) + \sum_{i \ge 1}C'_i(S - a_r)^{p^i}$. By Lemma 4.2.13 (1), $\tilde f^{[1]} = C'_0$, $\tilde f^{[p^i]} = C'_i$, and $\tilde f$ has no other nonzero Hasse derivative of positive order. So Lemma 4.2.26 gives $\operatorname{dist}(\tilde g, K) = \min(\mu'_0, \min_{i \ge 1}\mu'_i) = 0$. For the polynomial $\tilde f - A_r - C'_0(S - a_r)$, which is not constant because $C'_\ell \ne 0$, it gives $\operatorname{dist}(O_r, K) = 0$. So $\operatorname{acc}(O_r) = 0$ by Lemma 4.2.15 (2). Each $C'_i$ with $i \ge 1$ is odd, and $\operatorname{supp}(u_r^{p^i}) \subseteq p\Gamma$, so $O_r$ is odd. So $R(O_r) = (O_r)_{<0}$ has infinitely many support points in each interval $(-\epsilon, 0)$ (Lemma 4.2.20 (3) and Lemma 4.2.15 (1)). By Lemma 4.2.15 (5), $\operatorname{acc}(C'_0u_r) = \nu(C'_0) + \lambda = \mu'_0 > 0$ if $C'_0 \ne 0$. So $R(C'_0u_r)$ has a finite support (Lemmas 4.2.16 and 4.2.20 (4)). The element $R(A_r)$ has a finite support (Lemma 4.2.20 (5)). Finitely many support points cannot cancel the infinitely many points of $(O_r)_{<0}$ near $0$. So $R(\tilde g) \ne 0$ and $\nu(R(\tilde g)) < 0 = \operatorname{dist}(\tilde g, K)$. Let $c'_1 \in N$ be the sum of the elements of $N$ that we used, so that $\vartheta = \theta - c'_1 \in F^h$ is a root of $\wp(X) = \tilde g$. Lemma 4.2.31 over $K$ gives $e \in K^h$ with $\nu(\vartheta - e) \notin \Gamma$. But $F^h$ has the value group $\Gamma$. This is a contradiction. So this sub-case does not occur.

So $J(f_1) = 1$ in each case. Since $f_1$ is not constant, $M(f_1) = \{1\}$.

The last sentence. Let $c \in N$ with $g - \wp(c) = f_1(t)$. Lemma 4.2.32 with $K_0 = K$, $T = t$ and $q = f_1$ gives $N = K(t)^h = K(f_1(t))^h$. Since $f_1(t) = \wp(\theta - c) \in K(\theta - c)$, we get $N \subseteq K(\theta - c)^h$. So $F^h = N(\theta - c) \subseteq K(\theta - c)^h$. Conversely, $F^h$ is henselian (Theorem 4.2.11 (4)) and contains $K(\theta - c)$, so $K(\theta - c)^h \subseteq F^h$. So $F^h = K(\theta - c)^h$. By Lemma 4.2.30 (3), $\theta - c$ is transcendental over $K$ and has a finite distance to $K$. It is immediate over $K$, because $F^h$ has the value group $\Gamma$ and the residue field $k$. $\square$

Status: a result of this project, with cited input [Kap42, Theorem 3], [Kuh10, Theorem 1.1], Krasner's lemma and the other quoted results of Section 4.2. The proof is new, and it is not yet in a journal. Corollary 3.54.17 (1) gives the conclusion for representatives of the form $A + CT + BT^p$.

This statement is not in Lean.

### Worked examples

The common data. Let $m = 2$, $\nu(x_1) = 1$ and $\nu(x_2) = \sqrt2$, so $\Gamma = \mathbb{Z} + \mathbb{Z}\sqrt2$. Let $(P_0, Q_0) = (1, 1)$ and $(P_{j + 1}, Q_{j + 1}) = (P_j + 2Q_j, P_j + Q_j)$. Let $n_j = x_1^{1 + P_j}x_2^{-Q_j}$ if $P_j < Q_j\sqrt2$, and $n_j = x_1^{1 - P_j}x_2^{Q_j}$ otherwise. Then $\nu(n_j) = 1 - |P_j - Q_j\sqrt2|$, and these values increase strictly to $1$. Put $s = \sum_{j \ge 0}n_j \in H$. The first exponents are $(2, -1)$, $(-2, 2)$, $(8, -5)$, $(-16, 12)$, $(42, -29)$ and $(-98, 70)$, and $\nu(s) = 2 - \sqrt2$. We have $\operatorname{acc}(s) = 1$, so by Lemma 4.2.15 (2), $\operatorname{dist}(s, K) = 1$, and the supremum is not attained. So $(K, s)$ is admissible, and $s$ is transcendental by Corollary 4.2.24. With $a_r = \sum_{j < r}n_j$ we have $\gamma_r = \nu(n_r) = 1 - |P_r - Q_r\sqrt2|$, for example $\gamma_0 = 0.5858$ and $\gamma_5 = 0.9949$ to four places. The exponents of the $n_j$ have the classes $(0, 0)$ and $(0, 1)$ modulo $2\mathbb{Z}^2$.

For $p$ prime let $\sigma = x_1^{-2}s$. Then $\operatorname{acc}(\sigma) = -1$. Let $t = \wp(\sigma)$. By Lemma 4.2.15 (3) and (4), $\operatorname{acc}(t) = \operatorname{acc}(\sigma^p) = -p$, so $\lambda = -p$. Let $b = x_1^{p - 1}$.

**Proposition 4.4.5 (a defect step with a tie).** The equation $\wp(\theta) = t$ is a defect step over $N = K(t)^h$, and $g' = (1 + b)t - b^pt^p = t - \wp(bt)$ is a representative with $M(g') = \{1, p\}$ and $\beta_p = p(p - 1) \in p\Gamma$.

*Proof.* An element $z \in H$ that is algebraic over $K$ lies in $K^h$, because $K^h(z) \subseteq H$ is immediate and algebraic over $K^h$ (Theorem 4.2.5). Such an element has an infinite distance to $K$. The element $\sigma$ has the finite distance $-1$, so $\sigma$ is transcendental, and so is $t$. By Lemma 4.2.15 (2), $(K, t)$ is admissible. The field $N(\sigma)$ lies in $H$, so $N(\sigma)/N$ is immediate. Assume that $\sigma \in N$. By Lemma 4.2.29, take $f \in K[T]$ with $\nu(\sigma - f(t)) > 0$. Then $\operatorname{dist}(f(t), K) = \operatorname{dist}(\sigma, K) = -1$ by Lemma 4.2.15 (4), so $f$ is not constant. Put $h = f^p - f - T$. Then $h(t) = \wp(f(t) - \sigma)$ has a positive value, so $\operatorname{dist}(h(t), K) > 0$, and Lemma 4.2.26 gives $\nu(h^{[1]}(t)) + \lambda > 0$. Since $h^{[1]} = -f^{[1]} - 1$, we get $\nu(f^{[1]}(t) + 1) > p > 0$, so $\nu(f^{[1]}(t)) = 0$. Lemma 4.2.26 for $f$ gives $-1 \le 0 + \lambda = -p$, which is false. So $\sigma \notin N$, and $N(\sigma) = N(\theta)$ is immediate of degree $p$ (Lemma 4.2.21 (1)). For $g'$: the coefficient of $T$ is $1 + b$, so $\beta_1 = \nu(1 + b) = 0$. The Hasse derivatives of $T^p$ of order $0 < j < p$ vanish (Lemma 4.2.13 (1)), so $g'^{[j]} = 0$ for $1 < j < p$, and $\beta_p = \nu(b^p) = p(p - 1)$. So $\beta_1 + \lambda = -p = \beta_p + p\lambda$, and $M(g') = \{1, p\}$. $\square$

Theorem 4.4.2 allows this tie, because $\beta_p \in p\Gamma$.

Status: a result of this project, with cited input [Kuh10, Theorem 1.1] and [Kap42, Theorem 3]. The proof is new, and it is not yet in a journal.

This statement is not in Lean.

**Example 4.4.6 (a tie that is not a defect step, $p = 3$).** Let $p = 3$, $t = s$, $\lambda = 1$ and $f = x_1^{-2}T + x_1^{-4}T^3$, and let $g = f(s)$. In characteristic $3$, $f^{[1]} = x_1^{-2}$, $f^{[2]} = 0$ and $f^{[3]} = x_1^{-4}$. So $\beta_1 = -2$ and $\beta_3 = -4$, and $\beta_1 + \lambda = \beta_3 + 3\lambda = -1$. So $\lambda_g = -1$, $M(f) = \{1, 3\}$, $J(f) = 3$, and $\beta_3 = -4 \notin 3\Gamma$. Theorem 4.4.2 says that $\wp(\theta) = g$ is not a defect step.

The data of Lemma 4.4.1 are these. We have $\pi = x_1^{-1}$, $\epsilon_1 = \epsilon_3 = 1$, $\bar e_0 = \bar e_1 = 1$ and $\bar L = Z^3 + Z$. The kernel is $V = \{0, \pm i\}$ with $i^2 = -1$ in $\mathbb{F}_9$. We take $U = 0$ and $\zeta_0 = i$, so $b = i$ and $\kappa = 1/(\pi\bar e_1b^3) = i\,x_1$. Here $g - f(a_r) = \pi(z + z^3)$ exactly, with $z = u_r/x_1$, and $\wp(z/i) = i(z^3 + z)$ in characteristic $3$. So $X_r = -i\,u_r/x_1$ is an exact root of $\wp(X) = \kappa(g - f(a_r))$.

The data of the Frobenius reduction are these. We have $D = 3$ and $E = 1$. Then $c_r = x_1^{-4/3}(S - a_r)$, $b_1 = x_1^{-2} + x_1^{-4/3}$, $G_1 = x_1^{-6} + x_1^{-4}$, $\tilde\beta_1 = -2$, $j_* = 1$ and $\mu' = -2 + 1 = -1 < 0$, which is Case 1 of Theorem 4.4.4. The monomial $x_1^{-4/3} = y_1^2x_1^{-2}$ has the degree $a = a' = (2, 0)$. So $c^0 = 0$ and $f^0 = f$. In formula (b) at $j = 3$, $f^{(r)}$ has the degree $1$ in $S$, so $f^{0[3]} = ((c^a)^{[1]})^3 = (x_1^{-4/3})^3 = x_1^{-4}$. This is $f^{[3]}$, with $e_a = 2 \notin 3\Gamma$ and $-4 \in e_a + 3\Gamma$. This is the configuration that Case 1 excludes in a defect step.

This statement is not in Lean.

**Example 4.4.7 (the Frobenius reduction for Proposition 4.4.5).** Take $f = (1 + b)T - b^pT^p$ in the setting of Proposition 4.4.5. Then $D = p$, $E = 1$, $d_1 = 1 + b$ and $d_p = -b^p$. So $c_r = -b(S - a_r)$, $b_1 = (1 + b) - b = 1$, $G_1 = (1 + b)^p - b^p = 1$, $\tilde\beta_1 = 0$, $f^{(r)} = d_0 + (S - a_r)$, and $\mu' = 0 + \lambda = -p < 0$. This is Case 1. The coefficient $-b = -x_1^{p - 1}$ lies in $K$, so $c_r = c^0$ and $f^0 = f^{(r)}$, with $M(f^0) = \{1\}$ and $J(f^0) = 1$, as Theorem 4.4.4 says. The identity $(1 + b)T - b^pT^p - \wp(-b\rho) = f(a_r) + \rho$ with $T = a_r + \rho$ holds in each characteristic $p$.

This statement is not in Lean.

**Example 4.4.8 (the defect hypothesis in Corollary 4.3.11, $p = 2$).** Let $p = 2$, $t = s$, $\lambda = 1$ and $f = x_1^{-3}T^2 + x_1^2T^3$. In characteristic $2$, $f^{[1]} = x_1^2T^2$, $f^{[2]} = x_1^{-3} + x_1^2T$ and $f^{[3]} = x_1^2$. So $\beta_1 = 2 + 2\nu(s) = 6 - 2\sqrt2$, $\beta_2 = -3$ and $\beta_3 = 2$. The numbers $\beta_j + j\lambda$ are $7 - 2\sqrt2$, $-1$ and $5$. So $\lambda_g = -1$, $M(f) = \{2\}$, $J(f) = 2$, $\beta_2 = -3 \notin 2\Gamma$, and $1 \notin M(f)$.

The Frobenius reduction has $D = 3$ and $E = 1$. Then $G_1 = (f^{[1]})^2 + f^{[2]}$ with $\nu(G_1(t)) = -3$, so $\tilde\beta_1 = -3/2$. Next, $G_3 = (f^{[3]})^2 = x_1^4$, so $\tilde\beta_3 = 2$. So $j_* = 1$ and $\mu' = -3/2 + 1 = -1/2$. Here $c_r = d_2^{1/2}(S - a_r)$ with $d_2^{1/2} = x_1^{-3/2} + x_1a_r^{1/2}$. The exponents of the $n_j$ have the classes $(0, 0)$ and $(0, 1)$ modulo $2\mathbb{Z}^2$, so $x_1a_r^{1/2}$ has components of the degrees $(0, 0)$ and $(0, 1)$ only. So the component of degree $(1, 0)$ is $c^{(1, 0)} = x_1^{-3/2}(S - a_r)$, and $\operatorname{dist}(c^{(1, 0)}(t), K_E) = -3/2 + \lambda = -1/2$ by Lemma 4.2.15 (5) and Corollary 4.3.2 (1). If $\wp(\theta) = g$ were a defect step, Lemma 4.3.7 and Corollary 4.3.11 (5) would give $\operatorname{dist}(c^{(1, 0)}(t), K_E) \ge \mu'/2 = -1/4$. So $\wp(\theta) = f(s)$ is not a defect step. In the same way, Case 1 would give $\nu(\partial_Sf^0(t)) = \mu' - \lambda = -3/2 \notin \Gamma$, which is impossible for an element of $N$.

This statement is not in Lean.

**Example 4.4.9 (a defect step with $M(f) = \{1, 2, 4\}$, $p = 2$).** Let $p = 2$, $\sigma = x_1^{-2}s$ and $t = \wp(\sigma)$, so $\lambda = -2$, and $\wp(\theta) = t$ is a defect step by Proposition 4.4.5. Here $a_r = \sum_{j < r}x_1^{-4}n_j^2$, and $\gamma_r = -4 + 2\nu(n_r)$. The representative
$$f = T - \wp(x_1T) - \wp(x_1^3T^2) = (1 + x_1)T + (x_1^3 + x_1^2)T^2 + x_1^6T^4$$
has $f^{[1]} = 1 + x_1$, $f^{[2]} = x_1^2 + x_1^3$, $f^{[3]} = 0$ and $f^{[4]} = x_1^6$. So $\beta_1 = 0$, $\beta_2 = 2$ and $\beta_4 = 6$, and $\beta_j + j\lambda = -2$ for $j = 1, 2, 4$. So $M(f) = \{1, 2, 4\}$ and $J = 4$. Theorem 4.4.2 requires $\beta_4 \in 2\Gamma$, and $6 \in 2\Gamma$.

The data of Lemma 4.4.1 are these. We have $\pi = x_1^{-2}$, $\epsilon_1 = \epsilon_2 = 1 + x_1$ and $\epsilon_4 = 1$, so $\bar e_0 = \bar e_1 = \bar e_2 = 1$ and $\bar L = Z + Z^2 + Z^4$. Its kernel is $V = \{0\} \cup \{\zeta : \zeta^3 + \zeta + 1 = 0\} \subset \mathbb{F}_8$. This is an $\mathbb{F}_2$-space of dimension $2$, and it is not a subfield. For $U = \{0, \zeta_1\}$ and $\zeta_0 \in V \setminus U$ we have $\prod_{\zeta \in V}(Z - \zeta) = \bar L_U^2 + b\bar L_U$ with $b = \bar L_U(\zeta_0)$. The remainder of Lemma 4.4.1 is $-b^{-2}(x_1z + x_1z^2)$, with $\nu(z) = \gamma_r - \lambda < 0$. Its value is $1 + 2(\gamma_r - \lambda)$. For $r = 0, 1, 2, 3, 4, 5$ this value is $-0.6569$, $0.3137$, $0.7157$, $0.8823$, $0.9512$ and $0.9798$ to four places. So it is negative for $r = 0$ and positive for $r \ge 1$. This shows that the words "for each large $r$" in Lemma 4.4.1 are necessary.

The Frobenius reduction has $D = 4$ and $E = 2$. Then $b_1 = 1$ and $b_3 = 0$. The terms with $x_1^{3/2}$ cancel, so $c_r = x_1(S - a_r) + x_1^3(S - a_r)^2$, which has the degree $0$. So $\mu' = \lambda = -2 < 0$, which is Case 1, and $f^0 = d_0 + (S - a_r)$ has $M(f^0) = \{1\}$. This agrees with Theorem 4.4.4.

This statement is not in Lean.

**Example 4.4.10 (a tame base change of order 3, $p = 2$).** Let $p = 2$. Since $\Gamma$ is dense in $\mathbb{R}$, we can choose $\delta_j \in \Gamma$ with $-2/3 < \delta_0 < \delta_1 < \cdots$ and $\delta_j \to -1/3$. Put $\sigma = \sum_jx^{\delta_j} \in H$. Then $\operatorname{acc}(\sigma) = -1/3$. Let $t = \wp(\sigma)$. Then $\operatorname{acc}(t) = \lambda = -2/3$, which is not in $\Gamma$, and $a_r = \sum_{j < r}x^{2\delta_j}$ with $\gamma_r = 2\delta_r$. The proof of Proposition 4.4.5 applies with no change, with $-1/3$ in place of $-1$: it ends with the false inequality $-1/3 \le 0 + \lambda = -2/3$. So $\wp(\theta) = t$ is a defect step. The representative $f = T - \wp(x_1T^2) = T + x_1T^2 + x_1^2T^4$ has $\beta_1 = 0$, $\beta_2 = 1$ and $\beta_4 = 2$, and $\beta_j + j\lambda = -2/3, -1/3, -2/3$ for $j = 1, 2, 4$. So $M(f) = \{1, 4\}$, $J = 4$, and $\beta_4 = 2 \in 2\Gamma$, as Theorem 4.4.2 requires.

In Step 0 of Theorem 4.4.2, $(J - 1)\lambda = -2 \in \Gamma$, $d = 3$ and $\Gamma' = \Gamma + \mathbb{Z}\frac13$. Lemma 4.4.1 over $K'$ has $\bar L = Z + Z^4$, $V = \mathbb{F}_4$, $U = \mathbb{F}_2$, $\bar L_U = Z^2 + Z$, $b = 1$ and $\kappa = x_1^{2/3}$. The exact remainder is $x_1^{1/3}z^2$, with the value $1/3 + 2(\gamma_r - \lambda)$. This value is positive exactly when $\gamma_r > -5/6$, so it is positive for large $r$, and it is negative for $r = 0$ if $\delta_0 < -5/12$. The Frobenius reduction gives $b_1 = 1$ and $c_r = x_1(S - a_r)^2$, which has the degree $0$. So $\mu' = \lambda = -2/3 < 0$, which is Case 1, and $M(f^0) = \{1\}$.

This statement is not in Lean.

### The tame base and two remarks

**Lemma 4.4.11 (the tame base is a monomial base).** Let $\lambda \in \mathbb{Q}\Gamma$, let $d$ be the order of $\lambda$ modulo $\Gamma$, let $\Gamma' = \Gamma + \mathbb{Z}\lambda$, and let $K' = k(x^{\Gamma'})$ be the subfield of $H' = k((x^{\Gamma'}))$ generated over $k$ by the monomials $x^\gamma$ with $\gamma \in \Gamma'$.

1. The group $\Gamma'$ is free of rank $m$, and it has a basis $\gamma_1, \dots, \gamma_m$ of positive real numbers. These numbers are linearly independent over $\mathbb{Q}$.
2. Let $\gamma_1, \dots, \gamma_m$ be such a basis, and put $z_i = x^{\gamma_i}$. Then $z_1, \dots, z_m$ are algebraically independent over $k$, and $K' = k(z_1, \dots, z_m)$. For a Laurent polynomial, $\nu(\sum_ac_az^a) = \min\{\sum_ia_i\gamma_i : c_a \ne 0\}$. The value group of $K'$ is $\Gamma'$, and its residue field is $k$. So $K'$ is a monomial base in the sense of Definition 4.2.1, with $\Gamma_0 = \Gamma'$ and the Hahn field $H'$.
3. $K' = K(x^\lambda) = \bigoplus_{0 \le i < d}x^{i\lambda}K$, and $[K' : K] = d$.
4. $K'^h = K^h(x^\lambda)$, $[K'^h : K^h] = d$, and $K'^h \subseteq H'$.

*Proof.* (1) We have $d\lambda \in \Gamma$. So $\Gamma'/\Gamma$ is cyclic of order $d$, and $\Gamma'$ is a finitely generated subgroup of $\mathbb{R}$ that contains $\Gamma \cong \mathbb{Z}^m$ with the finite index $d$. A finitely generated subgroup of $\mathbb{R}$ has no torsion, so it is free. Its rank is the rank of $\Gamma$, that is $m$. Take a basis of $\Gamma'$. Change the sign of the first element, if necessary, so that $\gamma_1 > 0$. For a large integer $n$, replace $\gamma_i$ by $\gamma_i + n\gamma_1$ for $i \ge 2$. This change has an inverse with integer coefficients, so we get a basis, and each element of it is positive. The $\mathbb{Q}$-span of $\Gamma'$ is $\mathbb{Q}\Gamma$, which has dimension $m$ over $\mathbb{Q}$. The $m$ elements $\gamma_i$ span it, so they are linearly independent over $\mathbb{Q}$.

(2) In $H'$ we have $x^\gamma x^{\gamma'} = x^{\gamma + \gamma'}$ and $\nu(x^\gamma) = \gamma$. So $z^a = x^{\sum_ia_i\gamma_i}$ for $a \in \mathbb{Z}^m$. By (1) the map $a \mapsto \sum_ia_i\gamma_i$ is injective. Let $\sum_ac_az^a$ be a Laurent polynomial with finitely many nonzero coefficients $c_a \in k$. As an element of $H'$ it is the series with the finite support $\{\sum_ia_i\gamma_i : c_a \ne 0\}$, and with the coefficient $c_a$ at the point $\sum_ia_i\gamma_i$. Distinct $a$ give distinct points, so no two terms cancel. So the element is not $0$ if some $c_a \ne 0$, and its value is the least point of the support. This gives the algebraic independence and the formula for $\nu$. The value of a quotient of two Laurent polynomials is the difference of their values, so it lies in $\Gamma'$. Each element of $\Gamma'$ is the value of a monomial in $z$. So the value group of $k(z)$ is $\Gamma'$. For the residue field, let $u = f/g$ with Laurent polynomials $f$ and $g$ and $\nu(u) = 0$. Let $cz^a$ and $c'z^{a'}$ be the terms of least value of $f$ and of $g$. Then $\nu(f) = \nu(g)$ gives $a = a'$. In $c'f - cg$ the terms of the exponent $a$ cancel, and each other term has a value larger than $\nu(f)$. So $\nu(u - c/c') = \nu((c'f - cg)/(c'g)) > 0$, and the residue of $u$ is $c/c' \in k$. Last, each $x^\gamma$ with $\gamma \in \Gamma'$ is a Laurent monomial in $z$, and each $z_i$ is such an $x^\gamma$. So $K' = k(z)$.

(3) Each $\gamma \in \Gamma'$ is $\gamma_0 + n\lambda$ with $\gamma_0 \in \Gamma$ and $n \in \mathbb{Z}$, and $x^\gamma = x^{\gamma_0}(x^\lambda)^n$. So $K' = K(x^\lambda)$. Since $(x^\lambda)^d = x^{d\lambda} \in K$, we get $K' = \sum_{0 \le i < d}x^{i\lambda}K$. Let $b_i \in K$. The nonzero terms $x^{i\lambda}b_i$ have values in the cosets $i\lambda + \Gamma$, and these cosets are distinct for $0 \le i < d$. So the values of the nonzero terms are distinct, and the value of the sum is the least of them. In particular the sum is $0$ only if each $b_i$ is $0$. So the sum is direct, and $[K' : K] = d$.

(4) The field $K^h(x^\lambda)$ is algebraic over the henselian field $K^h$, so it is henselian (Theorem 4.2.11 (4)). It contains $K' = K(x^\lambda)$, so it contains $K'^h$ (Theorem 4.2.11 (1)). The field $K'^h$ is henselian and contains $K$, so it contains $K^h$, and it contains $x^\lambda$. So $K'^h = K^h(x^\lambda)$. Lemma 4.2.12 with $L = K^h$ gives $[K^h(x^\lambda) : K^h] \le d$. The value group of $K^h(x^\lambda)$ contains $\Gamma'$, and $K^h$ has the value group $\Gamma$ (Theorem 4.2.11 (2)). So Theorem 4.2.10 gives $[K^h(x^\lambda) : K^h] \ge (\Gamma' : \Gamma) = d$. By part 2, $K'$ is a monomial base, so its Hahn field $H'$ is henselian (Theorem 4.2.7). It contains $K'$, so it contains $K'^h$ (Theorem 4.2.11 (1)). $\square$

With part 2, the results of Section 4.2 for an arbitrary monomial base apply to $K'$. Among them are Theorem 4.2.5 and Lemma 4.2.28. For $u \in H$, Lemma 4.3.1 (1) gives $\operatorname{dist}(u, K') = \operatorname{dist}(u, K)$, and one supremum is attained exactly when the other one is attained. Lemma 4.3.4 gives $K'(t)^h = N(x^\lambda)$.

Status: elementary. We give the proof, and we do not claim that it is new.

This statement is not in Lean.

**Remark 4.4.12 (where the proofs use $t \in H$).** In the setting of Section 4.2 the coordinate $t$ is an element of the Hahn field $H$. The proofs of this section use this in two places. First, in sub-case 2b of Theorem 4.4.4, $u_r = t - a_r$ is an element of $H$ with support in $\Gamma$. So $\operatorname{supp}(u_r^{p^i}) \subseteq p\Gamma$, the element $O_r$ is odd, $\tilde g$ is an element of $H$, and Lemma 4.2.31 applies to $w = \tilde g$. Second, in Theorem 4.4.2 the element $\theta$ is not in $H$. There Lemma 4.2.28 gives a valued isomorphism $\iota$ of $K'(\theta)^h$ onto a subfield of $H'$, and Step 4 moves the root $X$ by an extension $\iota_1$ of $\iota$. The map $\iota_1$ keeps $\nu$, because the valuation of the henselian field $K'(\theta)^h$ has only one extension to $K'(\theta)^h(X)$. An argument that reads the supports of $t - a_r$ for an element $t$ that is only given as an element of a henselian field $K(t)^h$ has a gap. It must first give a valued embedding of $K(t)^h$ into $H$ that maps $t$ into $H$, and then extend it to the defect step by the uniqueness of the extension of the valuation. Proposition 4.5.12, parts (b) to (d), does this for each coordinate over each henselian monomial base. The proof of Theorem 4.1.2 applies Theorem 4.4.4 only through Proposition 4.5.12.

**Remark 4.4.13 (no example of Case 2).** We know no defect step in Case 2 ($\mu' = 0$) of Theorem 4.4.4. The defect steps of this section are Proposition 4.4.5 (with Example 4.4.7) and Examples 4.4.9 and 4.4.10, and each of them is in Case 1. Examples 4.4.6 and 4.4.8 are not defect steps. We do not know whether Case 2 occurs, and we do not claim that it is empty. The proof of Theorem 4.4.4 treats Case 2 in full, so the theorem does not depend on the answer. In Case 2, sub-case 2a lowers $J(f_1)$ against the choice of $f_1$, and sub-case 2b gives a value outside $\Gamma$. So each sub-case ends in a contradiction, and $J(f_1) = 1$. These two arguments were checked only by reading the proof, not on an example.

### What this section does not prove

- It does not treat all finite immediate extensions of $N$, or towers of defect steps. It treats one Artin-Schreier defect step over $N = K(t)^h$.
- It does not prove local uniformization in any dimension. Local uniformization in characteristic $p$ in dimension 4 or more is open, and it is not proved here.
- It covers one class of valuations: rank one, rational rank $m$, an algebraically closed residue field $k$, a finitely generated value group $\Gamma$ with the monomial base $K = k(x_1, \dots, x_m)$, and a coordinate $t \in H$ with $\operatorname{dist}(t, K) < \infty$.
- It does not treat steps that are not of Artin-Schreier type, steps of a degree other than $p$, or the case $\operatorname{dist}(t, K) = \infty$.
- We have no certified example of a defect step in Case 2 ($\mu' = 0$) of Theorem 4.4.4 (Remark 4.4.13). Sub-cases 2a and 2b were checked only by reading the proof, not on an example.
- Examples 4.4.6 and 4.4.8 are not defect steps. They do not show that the hypothesis "defect step" of Theorem 4.4.2 can be removed.

### Status

- Lemma 4.4.1, Theorems 4.4.2 and 4.4.4 and Proposition 4.4.5 are a result of this project, with cited input [Kap42, Theorem 3], [Kuh10, Theorem 1.1] and the other quoted results of Section 4.2. Lemmas 4.4.3 and 4.4.11 are elementary.
- Lemma 4.4.11 was added after the two line by line checks of the chapter. It gives in full the check that Corollary 4.3.2 (2) does in short: the positive basis of $\Gamma'$, the injectivity of the map from the monomials to $\Gamma'$, the algebraic independence, the monomial valuation, the residue field and $K'^h = K^h(x^\lambda)$. Its author checked it line by line. No second reader has checked it yet.
- Each proof of this section was read line by line by two readers of the project who did not write it. They found no false step. The chapter as one whole then had a new line by line check by two readers of the project, each on one half. They found no false step. The repairs that came from this check are in this text. An outside expert has not read the proofs, and the proofs are not in a journal.
- We compared Theorems 2.3 and 5.1 of Kuhlmann, The defect, and [Kuh10, Theorem 1.1] with the arXiv text. We checked [Kap42, Theorem 3] only through secondary sources. We did not compare the section numbers of Engler and Prestel with the book.
- The steps that need the most care are the forms of Theorems 4.2.5 and 4.2.6; the downward induction of Lemma 4.4.3 in sub-case 2b of Theorem 4.4.4, with $\operatorname{dist}(O_r, K) = 0$ and the count of support points near $0$; Steps 1 and 4 of Theorem 4.4.2, with Lemma 4.2.28 over $K'$ and the transport of the root by $\iota_1$; and Corollary 4.3.11 (5).
- The numbers of Examples 4.4.6 to 4.4.10 were computed by hand and checked again with exact arithmetic: the exponents of $s$ in $\mathbb{Q} + \mathbb{Q}\sqrt2$, the Hasse derivatives, the data of the Frobenius reduction, and the additive polynomials over $\mathbb{F}_4$, $\mathbb{F}_8$ and $\mathbb{F}_9$.
- No statement of this section is in Lean. The map has no nodes for the statements of this section yet.

### Notes and references

Theorem 4.4.4 extends the results of Section 3.54 for representatives of the form $A + CT + BT^p$ to all polynomial representatives. The conclusion of Theorem 4.4.2 also follows from Volume 5, Theorem 4.7.11, as Remark 3.54.16 explains. The proof of Theorem 4.4.2 is different: it uses the supports in the Hahn fields $H$ and $H'$, the embedding of Lemma 4.2.28, and the ramified root of Lemma 4.2.31. The quoted results are listed in Section 4.2.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303-321. Used: Theorem 3, through Theorem 4.2.6.
- [Kuh10] F.-V. Kuhlmann, Elimination of ramification I: the generalized stability theorem, Trans. Amer. Math. Soc. 362 (2010), 5697-5727. Used: Theorem 1.1, through Theorem 4.2.5, in Proposition 4.4.5 and through the lemmas of Sections 4.2 and 4.3.
- F.-V. Kuhlmann, The defect, in Commutative Algebra, Springer, 2011, 277-318, arXiv 1004.2135. Used: Theorems 2.3 and 5.1, through Theorem 4.2.5.
- A. J. Engler and A. Prestel, Valued Fields, Springer, 2005. Used: Krasner's lemma, through Theorem 4.2.9, in Lemma 4.2.32, which gives the last sentence of Theorem 4.4.4.
