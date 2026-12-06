---
title: "The end of the chain of deformed moves"
nodes: [SG0000001E]
sources: [Kuh10b, KR23]
status: drafted
drafted_by: writer
reviewed_by: []
---

## The end of the chain of deformed moves

Section 14.33 showed that the deformed moves of the case (N) can be repeated. Proposition 14.33.7 builds a chain $F = F_0 \subsetneq F_1 \subsetneq F_2 \subsetneq \cdots$ of pairs of the same part, and it shows that the chain stops after at most $N$ moves if the finite separable immediate extensions of $h(F)$ have degree at most $p^N$. This section asks whether the chain must end. We test the criterion of Proposition 14.33.7, part 4, we look for an invariant that decreases along the chain, and we describe what an infinite chain would give. We find the following.

1. Each field $K$ of characteristic $p$ with an element $u_0 \notin \wp(K)$ has an explicit tower $K = K_0 \subsetneq K_1 \subsetneq K_2 \subsetneq \cdots$ of Artin-Schreier extensions of degree $p$. Here $K_{n+1} = K_n(\vartheta_{n+1})$, $\vartheta_{n+1}^p - \vartheta_{n+1} = u_n$ and $u_{n+1} = -u_n\vartheta_{n+1}^{p-1}$. The proof uses the trace (Lemma 14.35.1 and Proposition 14.35.2).
2. Let $K$ be a henselian field of rank one and of characteristic $p$, with an algebraically closed residue field and a $p$-divisible value group. Then each finite separable extension of $K$ of degree $p^n$ is immediate, with the defect $p^n$ (Proposition 14.35.3).
3. In the case (N) with $\rho = 0$, the field $h(F)$ has separable immediate extensions of each degree $p^n$, and they are explicit. The first one is $h(F_1)$. So the bound of Proposition 14.33.7, part 4, fails for each $N$, and the criterion never applies to these pairs (Theorem 14.35.4).
4. The value groups of the three parts are dense in $\mathbb{R}$ (Lemma 14.35.5). Along the chain the distances $\mu_j = \nu(t - a_j)$ lie in $\frac{1}{p}\Gamma$, they increase strictly, they interlace with the $\lambda_j$, and they are bounded by $\lambda_* = \sup\nu(t - E^{ac})$. By density these facts give no bound on the length of the chain (Proposition 14.35.6).
5. An infinite chain gives an algebraic immediate extension of $h(F)$ of infinite degree. If $\lambda_\infty = \sup_j\lambda_j$ is finite, then $(a_j)$ is a pCs in $E_\infty = \bigcup_jE_j$ with the limit $t$ and with no limit in $h(E_\infty)$. If $\lambda_\infty = \infty$, then $t$ lies in the completion of $E_\infty$. Neither alternative contradicts a known property of the classes (Proposition 14.35.7).
6. A pair with a valued automorphism of $\Omega_F$ that fixes $t$, scales $\nu$ and maps $(F, E)$ to $(F_1, E_1)$ has an infinite chain. Then $\lambda_j = q^j\lambda_0$ with $q > 1$ (Proposition 14.35.8). We know no such pair.
7. The *dependent defect length* $\ell(h(F))$ is the supremum of the lengths of the chains of dependent Artin-Schreier defect extensions over $h(F)$ inside $\Omega_F$. It drops by at least 1 at each deformed move. So the chain has at most $\ell(h(F))$ moves (Corollary 14.35.10).
8. Let $K$ be henselian of rank one, with an algebraically closed residue field and a $p$-divisible value group. Then $\ell(K)$ is $0$ or $\infty$, and $\ell(K) = 0$ exactly when $K$ is deeply ramified in the sense of Kuhlmann and Rzepka [KR23], that is, when the completion of $K$ is perfect (Proposition 14.35.14). So for $\rho = 0$ in the case (N) we have $\ell(h(F)) = \infty$, and the bound of item 7 is empty there (Corollary 14.35.15).

So the answer is the following. We could not show that the chain of Proposition 14.33.7 ends, and we could not construct an infinite chain, inside or outside the classes. The criterion of Proposition 14.33.7, part 4, is refuted for each pair with $\rho = 0$ and a move of type (N): the degrees of the finite separable immediate extensions of $h(F)$ are unbounded there. For $\rho \ge 1$ we do not know whether they are bounded. The distances along the chain lie in a dense group, so no argument by discreteness bounds the chain. The invariant that does decrease is the dependent defect length of $h(F_j)$, so the chain ends for each pair with $\ell(h(F)) < \infty$. This hypothesis gives nothing for $\rho = 0$: there $\ell(h(F))$ is $0$ or $\infty$, and in the case (N) it is $\infty$, because $h(F)$ is not deeply ramified. For $\rho \ge 1$ we do not know whether $\ell(h(F))$ can be finite and positive. An infinite chain produces a pCs of algebraic elements with the limit $t$, or puts $t$ into the completion of $\bigcup_jE_j$. We get no contradiction and no local uniformization from it. Part 1 of Question 14.26.18 stays open, and no case of kernel K3 is proved.

### The setting

Throughout, $k$ is an algebraically closed field of characteristic $p > 0$. We keep the setting of Section 14.33. So $(F, \nu) \in \mathcal{K}_3(k)$ has the value group $\Gamma$ and the rational rank $r$, $(E, t)$ is a dependent step of the degree $p$ with $\lambda = \sup\nu(t - E)$, and $\rho = \dim_{\mathbb{F}_p}\Gamma/p\Gamma$. In the case (N), $b$, $P = X^p - b^{p-1}X - c$, $a$ and $\vartheta = a/b$ are as in Proposition 14.32.3, and $\vartheta^p - \vartheta = c/b^p$. The chain $F_j$, $E_j$, $\lambda_j$, $c_j$, $\eta_j$, $b_j$, $a_j$ is that of Proposition 14.33.7. We say that the chain *has $m$ moves* if the hypotheses of Proposition 14.33.7 hold for this $m$, and that it is *infinite* if they hold for each $m \ge 1$.

For a field $K$ of characteristic $p$ we put $\wp(y) = y^p - y$ and $\wp(K) = \{\wp(y) : y \in K\}$. For a finite separable extension $L/K$ the *trace* is $\operatorname{Tr}_{L/K}(y) = \sum_\sigma \sigma(y)$, where $\sigma$ runs over the $[L : K]$ embeddings of $L$ over $K$ into an algebraic closure. It is $K$-linear, and its values lie in $K$. These are standard facts of field theory. We let $E^{ac}$ be the algebraic closure of $E$ in $\Omega_F$, and we put $\lambda_* = \sup\nu(t - E^{ac}) \in \mathbb{R} \cup \{\infty\}$. A dependent Artin-Schreier defect extension is meant in the sense of Section 14.33, the setting.

### Artin-Schreier towers

**Lemma 14.35.1 (trace and Artin-Schreier).** Let $K$ be a field of characteristic $p$.

1. Let $L/K$ be finite separable. Then $\operatorname{Tr}_{L/K}(\wp(L)) \subseteq \wp(K)$. So if $u \in L$ and $\operatorname{Tr}_{L/K}(u) \notin \wp(K)$, then $u \notin \wp(L)$.
2. Let $u \in K \setminus \wp(K)$, and let $\vartheta$ be a root of $X^p - X - u$. Then the polynomial is irreducible over $K$, its roots are $\vartheta + i$ with $i \in \mathbb{F}_p$, and $K(\vartheta)/K$ is a separable extension of degree $p$.
3. In part 2, $\operatorname{Tr}_{K(\vartheta)/K}(\vartheta^{p-1}) = -1$.

Status: elementary.

Lean: not in Lean.

*Proof.* (1) Let $y \in L$. Each embedding $\sigma$ is a ring homomorphism, and the map $z \mapsto z^p$ is additive in characteristic $p$. So $\operatorname{Tr}_{L/K}(y^p) = \sum_\sigma\sigma(y)^p = (\sum_\sigma\sigma(y))^p = \operatorname{Tr}_{L/K}(y)^p$. With linearity, $\operatorname{Tr}_{L/K}(\wp(y)) = \wp(\operatorname{Tr}_{L/K}(y))$, and $\operatorname{Tr}_{L/K}(y) \in K$.

(2) For $i \in \mathbb{F}_p$ we have $(\vartheta + i)^p - (\vartheta + i) = \vartheta^p + i - \vartheta - i = u$. So the $p$ distinct elements $\vartheta + i$ are the roots. If $\vartheta + i \in K$ for some $i$, then $u = \wp(\vartheta + i) \in \wp(K)$, which is false. Let $g$ be a monic factor over $K$ of degree $j$ with $0 < j < p$. Then $g = \prod_{i \in S}(X - \vartheta - i)$ for a set $S \subseteq \mathbb{F}_p$ with $j$ elements. The coefficient of $X^{j-1}$ in $g$ is $-(j\vartheta + \sum_{i \in S}i)$, and it lies in $K$. The integer $j$ is a unit in $\mathbb{F}_p$, so $\vartheta \in K$. This is false. So the polynomial is irreducible. Its derivative is $-1$, so its roots are simple, and $K(\vartheta)/K$ is separable of degree $p$.

(3) The embeddings of $K(\vartheta)$ over $K$ send $\vartheta$ to the roots $\vartheta + i$. So the trace is $\sum_{i \in \mathbb{F}_p}(\vartheta + i)^{p-1} = \sum_{j=0}^{p-1}\binom{p-1}{j}\vartheta^{p-1-j}S_j$, with $S_j = \sum_{i \in \mathbb{F}_p}i^j$ and $0^0 = 1$. We have $S_0 = p = 0$. Let $1 \le j \le p - 2$, and let $g$ generate the cyclic group $\mathbb{F}_p^\times$. Then $g^j \ne 1$, and $i \mapsto gi$ permutes $\mathbb{F}_p^\times$, so $g^jS_j = S_j$ and $S_j = 0$. Finally $i^{p-1} = 1$ for $i \ne 0$, so $S_{p-1} = p - 1 = -1$. Only the term $j = p - 1$ remains, and it is $\binom{p-1}{p-1}\vartheta^0 \cdot (-1) = -1$. $\square$

**Proposition 14.35.2 (an explicit tower).** Let $K$ be a field of characteristic $p$, and let $u_0 \in K \setminus \wp(K)$. Put $K_0 = K$. For $n \ge 0$ let $\vartheta_{n+1}$ be a root of $X^p - X - u_n$, and put $K_{n+1} = K_n(\vartheta_{n+1})$ and $u_{n+1} = -u_n\vartheta_{n+1}^{p-1}$.

1. For each $n$, $u_n \in K_n \setminus \wp(K_n)$, and $K_{n+1}/K_n$ is a Galois Artin-Schreier extension of degree $p$.
2. $[K_n : K] = p^n$, and $K_n/K$ is separable.
3. Let $E_0 \subseteq K$ be a subfield with $u_0 \in E_0$. Put $E_0' = E_0$ and $E'_{n+1} = E'_n(\vartheta_{n+1})$. Then $u_n \in E'_n$, $K_n = K(E'_n)$, and $[E'_n : E_0] = p^n$.

Status: elementary, given Lemma 14.35.1.

Lean: not in Lean.

*Proof.* (1) Induction on $n$. For $n = 0$ the claim $u_0 \notin \wp(K_0)$ is the hypothesis. Let $u_n \in K_n \setminus \wp(K_n)$. By Lemma 14.35.1, part 2, $K_{n+1}/K_n$ is separable of degree $p$, and it contains all the roots $\vartheta_{n+1} + i$, so it is Galois. We have $u_{n+1} \in K_{n+1}$. By Lemma 14.35.1, part 3, and linearity, $\operatorname{Tr}_{K_{n+1}/K_n}(u_{n+1}) = -u_n \cdot (-1) = u_n$. This is not in $\wp(K_n)$, so Lemma 14.35.1, part 1, gives $u_{n+1} \notin \wp(K_{n+1})$.

(2) Degrees multiply in towers, and a tower of separable extensions is separable.

(3) By induction, $u_n \in E'_n$, because $u_{n+1}$ is a polynomial in $u_n$ and $\vartheta_{n+1}$. So $\vartheta_{n+1}$ is a root of a polynomial of degree $p$ over $E'_n$, and $[E'_{n+1} : E'_n] \le p$. By induction, $K_n = K(E'_n)$. A basis of $E'_{n+1}$ over $E'_n$ spans $K_{n+1} = K_n(E'_{n+1})$ over $K_n$, so $p = [K_{n+1} : K_n] \le [E'_{n+1} : E'_n] \le p$. So each degree is $p$, and $[E'_n : E_0] = p^n$. $\square$

For $p = 2$ the tower reads $\vartheta_1^2 + \vartheta_1 = u_0$, $\vartheta_2^2 + \vartheta_2 = u_0\vartheta_1$, $\vartheta_3^2 + \vartheta_3 = u_0\vartheta_1\vartheta_2$, and so on. All the $\vartheta_n$ are algebraic over the prime field $\mathbb{F}_p(u_0)$.

### Immediate extensions when the group is $p$-divisible

**Proposition 14.35.3 (degrees $p^n$ are immediate).** Let $(K, \nu)$ be a henselian valued field of rank one and of characteristic $p$, with an algebraically closed residue field $\kappa$ and a $p$-divisible value group $\Gamma_K$. Let $L/K$ be a finite separable extension of degree $p^n$, inside an algebraically closed valued field that extends $(K, \nu)$. Then $L/K$ is immediate, and its defect in the sense of [Kuh10b, (1.1)] is $p^n$.

Status: proved here, given Theorems 4.2.10 and 4.2.11, and [Kuh10b, Section 1] for the defect.

Lean: not in Lean.

*Proof.* Let $N$ be the normal closure of $L$ over $K$. The valuation extends uniquely from $K$ to $N$ (Theorem 4.2.11, part 4). Let $\sigma$ be an embedding of $L$ over $K$ into $N$. It extends to an automorphism $\tau$ of $N$ over $K$, because $N/K$ is normal. The map $\nu \circ \tau$ is a valuation of $N$ that extends $\nu$ on $K$, so $\nu \circ \tau = \nu$ by the uniqueness. So $\nu(\sigma(y)) = \nu(y)$ for each $y \in L$. The norm of $y \in L^\times$ is $N_{L/K}(y) = \prod_\sigma\sigma(y) \in K^\times$, with $[L : K]$ factors, because $L/K$ is separable. So $p^n\nu(y) = \nu(N_{L/K}(y)) \in \Gamma_K$.

Let $x \in \Gamma_L$. Then $p^nx \in \Gamma_K$. The group $\Gamma_K$ is $p$-divisible, so $p^nx = p^n\gamma$ for some $\gamma \in \Gamma_K$. The group $\mathbb{R}$ has no torsion, so $x = \gamma$. So $\Gamma_L = \Gamma_K$. By Theorem 4.2.10 the residue field of $L$ is a finite extension of $\kappa$, and $\kappa$ is algebraically closed, so they are equal. So $L/K$ is immediate. The extension of $\nu$ to $L$ is unique, so (1.1) of [Kuh10b] gives $p^n = 1 \cdot 1 \cdot d$ for the defect $d$ of $L/K$. So $d = p^n$. $\square$

**Theorem 14.35.4 (unbounded immediate extensions).** Assume the case (N) and $\rho = 0$. Put $K = h(F)$ and $u_0 = c/b^p \in E$. Let $K_n$, $\vartheta_n$ and $E'_n$ be the fields and elements of Proposition 14.35.2 for $K$, $u_0$ and $E_0 = E$, with $\vartheta_1 = \vartheta$.

1. $u_0 \notin \wp(h(F))$.
2. For each $n \ge 1$, $K_n = h(F)(\vartheta_1, \dots, \vartheta_n)$ is a separable immediate extension of $h(F)$ of degree $p^n$, with the defect $p^n$. It is generated over $h(F)$ by the field $E'_n$, which is algebraic over $E$ with $[E'_n : E] = p^n$.
3. $K_1 = h(F_1)$, where $F_1 = F(a)$ is the field of Proposition 14.33.5.
4. For no integer $N$ does the hypothesis of Proposition 14.33.7, part 4, hold. This remains true if one asks the bound only for the extensions of $h(F)$ that are generated by elements algebraic over $E$.

Status: proved here, given Propositions 14.33.5, 14.35.2 and 14.35.3, Lemma 14.33.1 and Theorem 4.2.11, and [Kuh10b, Section 1] for the defect.

Lean: not in Lean.

*Proof.* (1) The roots of $X^p - X - c/b^p$ are the elements $\vartheta + i$ with $i \in \mathbb{F}_p$. The proof of Proposition 14.33.5, part 2, shows that none of them lies in $h(F)$. If $u_0 = \wp(y)$ with $y \in h(F)$, then $y$ would be such a root.

(2) By part 1 and Proposition 14.35.2, $K_n/K$ is separable of degree $p^n$, $K_n = K(E'_n)$, and $[E'_n : E] = p^n$. The field $K$ is henselian of rank one, its value group is $\Gamma$ and its residue field is $k$ (Theorem 4.2.11, part 2). By Lemma 14.33.1, part 1, $\rho = 0$ means that $\Gamma$ is $p$-divisible. Proposition 14.35.3 gives that $K_n/K$ is immediate with the defect $p^n$.

(3) Proposition 14.33.5, part 2, gives $h(F_1) = h(F)(\vartheta) = K_1$.

(4) Let $N$ be an integer. The field $M = K_{N+1}$ is a finite separable immediate extension of $h(F)$ inside $\Omega_F$ of degree $p^{N+1} > p^N$, and it is generated by $E'_{N+1}$, which is algebraic over $E$. $\square$

Theorem 14.35.4 answers the first question of this section for $\rho = 0$. The degree of the finite separable immediate extensions of $h(F)$ is unbounded, and the tower is explicit: $u_0 = c/b^p$, $u_1 = -(c/b^p)\vartheta^{p-1}$, and so on. The proof uses only $u_0 \notin \wp(h(F))$ and the $p$-divisibility of $\Gamma$. It says nothing on the chain itself. The fields $K_n$ for $n \ge 2$ need not be fields $h(F_n)$ of a chain, and we do not know whether $K_{n+1}/K_n$ is dependent for $n \ge 1$. Each $K_n$ has some dependent Artin-Schreier defect extension inside $\Omega_F$ (Corollary 14.35.15, part 2). The pair of Theorem 14.27.4 has $\rho = 0$, so pairs of part 1 with $\rho = 0$ and a dependent step exist. We do not know whether such a pair has a move of type (N).

For $\rho \ge 1$ the argument fails. The tower of Proposition 14.35.2 exists over $h(F)$ in the case (N), but Proposition 14.35.3 no longer applies, and a step $K_{n+1}/K_n$ can be ramified. We do not know whether the immediate extensions of $h(F)$ have bounded degree when $\rho \ge 1$.

### The distances along the chain

**Lemma 14.35.5 (dense groups).** A subgroup $G \subseteq \mathbb{R}$ is cyclic or dense in $\mathbb{R}$. In each of the three parts of Definition 14.9.1 the groups $\Gamma$ and $\frac{1}{p}\Gamma$ are dense. So for real numbers $x < B$ there is a strictly increasing sequence in $\frac{1}{p}\Gamma \cap (x, B)$.

Status: elementary, given Lemma 14.9.2.

Lean: not in Lean.

*Proof.* Let $G \ne 0$ and put $g = \inf(G \cap (0, \infty))$. If $g > 0$ and $g \notin G$, then there are $x, y \in G$ with $g < x < y < 2g$, and $0 < y - x < g$ lies in $G$. This is false. If $g > 0$ and $g \in G$, then for $x \in G$ we write $x = ng + y$ with $n \in \mathbb{Z}$ and $0 \le y < g$, and $y \in G$ gives $y = 0$. So $G = \mathbb{Z}g$. If $g = 0$, then for each $\varepsilon > 0$ some $x \in G$ has $0 < x < \varepsilon$, and the multiples of $x$ meet each interval of length $\varepsilon$. So $G$ is dense. In part 1 the group $\Gamma$ is not finitely generated, and in parts 2 and 3 its rational rank is 2 (Lemma 14.9.2). So $\Gamma$ is not cyclic, and it is dense. The group $\frac{1}{p}\Gamma$ contains $\Gamma$, so it is dense. A dense set meets each open interval in infinitely many points, so we can choose $x < y_1 < y_2 < \cdots < B$ inductively in $(y_n, B)$. $\square$

**Proposition 14.35.6 (the distances).** Let the chain have $m$ moves. For $j < m$ put $\mu_j = \nu(t - a_j)$.

1. $\mu_j = \nu(t - \eta_j) = \nu(t^p - c_j)/p$, and $\mu_j \in \frac{1}{p}\Gamma$.
2. $\lambda_0 \le \mu_0 < \lambda_1 \le \mu_1 < \cdots < \lambda_{m-1} \le \mu_{m-1}$.
3. For $i < j < m$ we have $\nu(a_j - a_i) = \mu_i$.
4. $\mu_j \le \lambda_*$ for each $j < m$.
5. $[E_m : E] = [h(E_m) : E^h] = p^m$.
6. Let $x$ be real, and let $B \in \mathbb{R} \cup \{\infty\}$ with $x < B$. Then some strictly increasing infinite sequence lies in $\frac{1}{p}\Gamma \cap (x, B)$. So the conditions of parts 1 to 4, read as conditions on real numbers, give no bound on $m$.

Status: proved here, given Propositions 14.32.3, 14.33.5 and 14.33.7, Lemma 14.35.5 and Theorem 4.2.11.

Lean: not in Lean.

*Proof.* For $j < m$ the hypotheses of Proposition 14.33.7 say that $(F_j, \nu) \in \mathcal{K}_3(k)$, that $(E_j, t)$ is a dependent step of the degree $p$ and that the move over $F_j$ is of type (N). So Proposition 14.32.3 applies at the stage $j$. We use its part 3 and not Proposition 14.33.5, part 4, because the latter assumes $(F_{j+1}, \nu) \in \mathcal{K}_3(k)$, which is not given for $j = m - 1$.

(1) Proposition 14.32.3, part 3, at the stage $j$ gives $\nu(t - a_j) = \nu(t - \eta_j)$. We have $(t - \eta_j)^p = t^p - c_j$. This is a nonzero element of $F_j$, because $t$ is transcendental over $E_j$, and $\Gamma_{F_j} = \Gamma$ (Proposition 14.33.7, part 1). So $p\mu_j \in \Gamma$.

(2) Proposition 14.32.3, part 3, at the stage $j$ gives $\mu_j = \nu(t - \eta_j) \ge \lambda_j$. The proof of Proposition 14.33.7, part 3, gives $\lambda_{j+1} > \nu(t - a_j) = \mu_j$ for $j + 1 < m$.

(3) Let $i < j$. By part 2, $\mu_j \ge \lambda_j \ge \lambda_{i+1} > \mu_i$. So $\nu(a_j - a_i) = \nu((t - a_i) - (t - a_j)) = \min(\mu_i, \mu_j) = \mu_i$.

(4) Each $a_j$ is a root of a polynomial over $E_j$, and $E_j$ is algebraic over $E$. So $a_j \in E^{ac}$.

(5) The element $a_j$ is a root of $X^p - b_j^{p-1}X - c_j$, whose coefficients lie in $E_j$. Proposition 14.33.5, part 3, at the stage $j$ gives $h(E_{j+1}) = h(E_j)(a_j)$ of degree $p$ over $h(E_j)$. So $[h(E_m) : E^h] = p^m$. We have $[E_{j+1} : E_j] \le p$, and $p = [h(E_j)(a_j) : h(E_j)] \le [E_j(a_j) : E_j]$. So $[E_m : E] = p^m$.

(6) Apply Lemma 14.35.5 to $x$ and the real number $\min(B, x + 1)$. $\square$

Part 6 is the answer to the question of discreteness. Parts 1 to 4 are all the constraints on the distances that we found. In the three parts the group $\frac{1}{p}\Gamma$ is dense, so the distances can accumulate below $\lambda_*$, and no counting of values bounds $m$. The denominators of the $\mu_j$ are bounded by $p$, but this does not help in a dense group.

### An infinite chain

**Proposition 14.35.7 (the limit of an infinite chain).** Let the chain be infinite. Put $E_\infty = \bigcup_jE_j$, $F_\infty = \bigcup_jF_j$ and $\lambda_\infty = \sup_j\lambda_j \in \mathbb{R} \cup \{\infty\}$.

1. $h(F_\infty) = \bigcup_jh(F_j)$, and it is a separable algebraic immediate extension of $h(F)$ of infinite degree.
2. $\lambda_\infty = \sup_j\mu_j \le \lambda_*$. Each $y \in h(E_\infty)$ has $\nu(t - y) < \lambda_\infty$, and $\nu(t - h(E_\infty)) = \nu(t - E_\infty)$ has the supremum $\lambda_\infty$.
3. If $\lambda_\infty < \infty$, then $(a_j)$ is a pCs in $E_\infty$ with $\nu(a_{j+1} - a_j) = \mu_j$. The element $t$ is a limit of it, and it has no limit in $h(E_\infty)$.
4. If $\lambda_\infty = \infty$, then $t$ lies in the completion of $E_\infty$, and $\lambda_* = \infty$. So if $\lambda_* < \infty$, then part 3 applies.

Status: proved here, given Propositions 14.33.7 and 14.35.6, Theorem 4.2.11 and Lemma 3.45.5, part 4.

Lean: not in Lean.

*Proof.* (1) The field $M = \bigcup_jh(F_j)$ is algebraic over $h(F)$, so it is henselian (Theorem 4.2.11, part 4), and it contains $F_\infty$. So $h(F_\infty) \subseteq M$ (Theorem 4.2.11, part 1). Each $h(F_j)$ lies in each henselian field that contains $F_j$, so $M \subseteq h(F_\infty)$. Each element of $M$ lies in some $h(F_j)$, which is separable and immediate over $h(F)$ of degree $p^j$ (Proposition 14.33.7, part 2). So $M/h(F)$ is separable, algebraic and immediate, and its degree is infinite.

(2) By Proposition 14.35.6, part 2, the sequences $(\lambda_j)$ and $(\mu_j)$ interlace, so they have the same supremum. Part 4 of the same proposition gives $\lambda_\infty \le \lambda_*$. Let $y \in E_\infty$. Then $y \in E_j$ for some $j$, and $\nu(t - y) \le \lambda_j < \lambda_{j+1} \le \lambda_\infty$. The values $\mu_j$ lie in $\nu(t - E_\infty)$, so its supremum is $\lambda_\infty$. Let $y \in h(E_\infty)$. The element $t$ is transcendental over $E$, and $h(E_\infty)$ is algebraic over $E$, so $y \ne t$. The field $E_\infty$ has rank one, so it is dense in $h(E_\infty)$ (Theorem 4.2.11, part 3). Lemma 3.45.5, part 4, gives $e \in E_\infty$ with $\nu(y - e) > \nu(t - y)$. Then $\nu(t - e) = \nu(t - y)$. So $\nu(t - h(E_\infty)) = \nu(t - E_\infty)$.

(3) By Proposition 14.35.6, parts 2 and 3, $\nu(a_k - a_j) = \mu_j$ for $j < k$, and $\mu_j$ increases strictly. So $(a_j)$ is a pCs, and $\nu(a_{j+1} - a_j) = \mu_j$. We have $\nu(t - a_j) = \mu_j$, so $t$ is a limit. Let $y \in h(E_\infty)$ be a limit. Then $\nu(y - a_j) = \mu_j$ for all large $j$. So $\nu(t - y) \ge \min(\nu(t - a_j), \nu(a_j - y)) = \mu_j$ for all large $j$, and $\nu(t - y) \ge \lambda_\infty$. This contradicts part 2.

(4) For each real $\Lambda$ some $\mu_j$ is larger than $\Lambda$, and $a_j \in E_\infty$. So $t$ lies in the closure of $E_\infty$, and $\lambda_* \ge \lambda_\infty = \infty$. $\square$

Proposition 14.35.7 describes the limit of an infinite chain. In the first case the approximation type of $t$ over $E_\infty$ is given by a pCs of algebraic elements over $E$ without a limit in $h(E_\infty)$. The field $E_\infty$ is not finitely generated, so $(E_\infty, t)$ is no step in the sense of Definition 14.14.3, and Theorem 14.25.3 does not apply to it. In the second case $t$ is a limit of elements algebraic over $E$, which no property of the classes excludes. In neither case do we get a contradiction, and in neither case do we get local uniformization on $F$. The limit field $h(F_\infty)$ is an immediate algebraic extension of $h(F)$. It is again of the kind that the classes allow.

**Proposition 14.35.8 (self-similar pairs).** Assume the case (N), and let $a$, $b$, $E_1 = E(a)$ and $F_1 = F(a)$ be as in Proposition 14.33.5. Let $\varphi$ be an automorphism of the field $\Omega_F$ over $k$, and let $q > 0$ be real, such that $\nu \circ \varphi = q\nu$, $\varphi(t) = t$, $\varphi(E) = E_1$ and $\varphi(F) = F_1$. Put $E_j = \varphi^j(E)$, $F_j = \varphi^j(F)$, $c_j = \varphi^j(c)$, $\eta_j = \varphi^j(\eta)$, $b_j = \varphi^j(b)$ and $a_j = \varphi^j(a)$.

1. These data form an infinite chain in the sense of Proposition 14.33.7.
2. $\lambda_j = q^j\lambda_0$ and $q\Gamma = \Gamma$.
3. $\nu(t) = 0$, $\lambda_0 > 0$ and $q > 1$. So $\lambda_\infty = \infty$, and $t$ lies in the completion of $E_\infty$.

Status: proved here, given Propositions 14.33.5, 14.33.7 and 14.35.7 and Theorem 4.2.11.

Lean: not in Lean.

*Proof.* (1) For each $j$ the map $\varphi^j$ is a field isomorphism over $k$ with $\nu(\varphi^j(x)) = q^j\nu(x)$. It maps $F$, $E$, $t$, $c$, $\eta$, $b$ and $a$ to $F_j$, $E_j$, $t$, $c_j$, $\eta_j$, $b_j$ and $a_j$. The valuation $q^j\nu$ is equivalent to $\nu$, and it orders the values in the same way. Each condition in the hypotheses of Proposition 14.33.7 is defined through the field operations, the order of the values, the value group up to isomorphism, the residue field and henselizations. By Theorem 4.2.11, part 1, $\varphi^j$ maps $h(E)$ onto $h(E_j)$ and $h(F)$ onto $h(F_j)$. So the conditions hold at the stage $j$, because they hold at the stage 0. The suprema $s_j = \sup\nu(\eta_j - F_j)$ equal $q^js$, so the condition on $b_j$ in Proposition 14.32.3 holds. Finally $E_j(a_j) = \varphi^j(E(a)) = \varphi^{j+1}(E) = E_{j+1}$, and in the same way $F_j(a_j) = F_{j+1}$.

(2) We have $\lambda_j = \sup\nu(\varphi^j(t) - \varphi^j(E)) = q^j\lambda_0$. The value group of $F_j$ is $q^j\Gamma$, and by Proposition 14.33.7, part 1, it is $\Gamma$. So $q\Gamma = \Gamma$.

(3) By Proposition 14.33.7, part 3, $\lambda_1 > \lambda_0$, so $(q - 1)\lambda_0 > 0$ and $q \ne 1$. From $\nu(t) = \nu(\varphi(t)) = q\nu(t)$ we get $\nu(t) = 0$. The residue field of $F$ is $k$, so some $\alpha \in k \subseteq E$ has $\nu(t - \alpha) > 0$, and this value is finite because $t \notin E$. So $\lambda_0 \ge \nu(t - \alpha) > 0$, and $q > 1$. Then $\lambda_j = q^j\lambda_0$ tends to $\infty$, and Proposition 14.35.7, part 4, applies. $\square$

Proposition 14.35.8 reduces the construction of an infinite chain to the construction of a self-similar pair. We know no such pair, inside or outside the classes. If $\Gamma = \mathbb{Z}[1/p]$, then $q\Gamma = \Gamma$ forces $q = p^n$ with $n \ge 1$ (Exercise 4). Part 3 shows that a self-similar pair puts $t$ into the completion of $E^{ac}$.

### A hypothesis for the end

**Definition 14.35.9 (dependent defect length).** Let $K \subseteq \Omega_F$ be a henselian valued field. A *dependent defect chain* of length $n$ over $K$ is a chain $K = M_0 \subsetneq M_1 \subsetneq \cdots \subsetneq M_n$ of fields inside $\Omega_F$ such that each $M_{i+1}/M_i$ is a dependent Artin-Schreier defect extension. The *dependent defect length* $\ell(K) \in \{0, 1, 2, \dots\} \cup \{\infty\}$ is the supremum of the lengths of such chains.

**Corollary 14.35.10 (the dependent defect length decreases).**

1. If the chain has $m$ moves, then $\ell(h(F_{j+1})) + 1 \le \ell(h(F_j))$ for each $j < m$, with $\infty + 1 = \infty$. So $\ell(h(F)) \ge m$.
2. If $\ell(h(F)) = N < \infty$, then each chain of deformed moves that starts at $F$ has at most $N$ moves. At the stage $m \le N$ where it stops, one of the hypotheses of Proposition 14.33.7 fails for $F_m$.
3. If each finite separable immediate extension of $h(F)$ has degree at most $p^N$, then $\ell(h(F)) \le N$.
4. $\ell(h(F)) = 0$ if and only if $h(F)$ admits no dependent Artin-Schreier defect extension. Then the case (N) does not occur.
5. If the chain is infinite, then $\ell(h(F_j)) = \infty$ for each $j$.

Status: proved here, given Proposition 14.33.7 and Corollary 14.33.6.

Lean: not in Lean.

*Proof.* (1) By Proposition 14.33.7, part 2, $h(F_{j+1})/h(F_j)$ is a dependent Artin-Schreier defect extension. Let $h(F_{j+1}) = M_0 \subsetneq \cdots \subsetneq M_n$ be a dependent defect chain. Then $h(F_j) \subsetneq M_0 \subsetneq \cdots \subsetneq M_n$ is one of length $n + 1$ over $h(F_j)$. Taking suprema gives the inequality. Induction gives $\ell(h(F)) \ge m + \ell(h(F_m)) \ge m$.

(2) This follows from part 1.

(3) Let $M_0 \subsetneq \cdots \subsetneq M_n$ be a dependent defect chain over $h(F)$. Each step is an immediate Artin-Schreier extension of degree $p$, so it is separable. So $M_n/h(F)$ is separable and immediate of degree $p^n$, and $n \le N$.

(4) A chain of length 1 is a dependent Artin-Schreier defect extension of $h(F)$. The last claim is Corollary 14.33.6, part 1.

(5) This follows from part 1, applied to the chain that starts at $F_j$. $\square$

The dependent defect length is an invariant of the chain that drops strictly at each deformed move, and it depends only on $h(F)$ inside $\Omega_F$. By part 3 the hypothesis $\ell(h(F)) < \infty$ is weaker than the bound of Proposition 14.33.7, part 4. Proposition 14.35.14 and Corollary 14.35.15 below test this hypothesis. For $\rho = 0$ it fails for each pair with a move of type (N): then $\ell(h(F)) = \infty$ (Corollary 14.35.15). So for $\rho = 0$ parts 1 and 2 give no bound on a chain with at least one move. For $\rho \ge 1$ we do not know whether $\ell(h(F)) < \infty$ holds for any pair of the classes with a move of type (N).

### Remarks

**Remark 14.35.11 (a discrete group, outside the classes).** Suppose that the construction of Proposition 14.33.7 is carried out for a pair whose value group is $\delta\mathbb{Z}$ with $\delta > 0$, and that $\lambda_* < \infty$. Such a pair is not in $\mathcal{K}_3(k)$, so Proposition 14.33.7 does not apply, and the following is only a heuristic. If parts 1 to 4 of Proposition 14.35.6 hold, then the $\mu_j$ lie in $\frac{\delta}{p}\mathbb{Z}$ and increase strictly, so $\mu_{m-1} \ge \mu_0 + (m - 1)\delta/p$. With $\lambda_0 \le \mu_0$ and $\mu_{m-1} \le \lambda_*$ we get $m - 1 \le p(\lambda_* - \lambda_0)/\delta$. Lemma 14.35.5 shows why this has no analogue in the three parts.

**Remark 14.35.12 (how the chain can end).** The chain stops at the stage $m$ exactly when a hypothesis of Proposition 14.33.7 fails for $F_m$. The known ways are these. In part 3 the pair $(F_m, \nu)$ can leave $\mathcal{K}_3(k)$, and then $\nu$ has local uniformization on $F_m$ (Proposition 14.33.5, part 1). The approximation type of $t$ over $E_m$ can be transcendental, and then $(F_m, \nu) \in \mathcal{D}_3$ (Proposition 14.33.5, part 4). The step $(E_m, t)$ can be independent, or of the degree $p^e$ with $e \ge 2$. The move of $F_m$ can be of type (D) or (R), and the case (R) is excluded when $\rho = 0$ (Corollary 14.33.3). In each case a descent along $F_m/F$ is still needed, also when $\nu$ has local uniformization on $F_m$, and this descent lies outside $h(F)$. So even a chain that ends leaves part 1 of Question 14.26.18 open.

**Remark 14.35.13 (where part 1 of Question 14.26.18 stands).** The open list of Remark 14.33.11 stays as it is, with one change in the item (N). The end of the chain of Proposition 14.33.7 holds when $\ell(h(F)) < \infty$ (Corollary 14.35.10). The criterion of Proposition 14.33.7, part 4, fails for each pair with $\rho = 0$ and a move of type (N) (Theorem 14.35.4), and so does the hypothesis $\ell(h(F)) < \infty$ (Corollary 14.35.15). For $\rho \ge 1$ both are undecided. An infinite chain gives no contradiction (Proposition 14.35.7). So part 1 of Question 14.26.18 stays open for each prime $p$. No half of Definition 14.14.17 is proved, and K3.a, K3.b, K3.c, kernel K3, kernel G, kernel P and Target T0 stay open.

### The dependent defect length when the group is $p$-divisible

We now test the hypothesis $\ell(h(F)) < \infty$ of Corollary 14.35.10. We use the deeply ramified fields of Kuhlmann and Rzepka [KR23]. For a nontrivially valued field $K$ of characteristic $p$, [KR23, Theorem 1.2, part 3] says that the following are equivalent: the field is deeply ramified, it is an rdr field, its completion is perfect, and $K^p$ is dense in $K$. We use only these equivalences and the results of [KR23] that we name below.

**Proposition 14.35.14 (the length is $0$ or $\infty$).** Let $K \subseteq \Omega_F$ be a henselian valued field of rank one and of characteristic $p$, with an algebraically closed residue field $\kappa$ and a $p$-divisible value group $\Gamma_K$.

1. Each finite extension $M$ of $K$ inside $\Omega_F$ is henselian of rank one, with the residue field $\kappa$ and a $p$-divisible value group.
2. $K$ admits a dependent Artin-Schreier defect extension if and only if $K$ is not deeply ramified, that is, if and only if the completion of $K$ is not perfect.
3. If $K$ is not deeply ramified, then each finite extension $M$ of $K$ inside $\Omega_F$ admits a dependent Artin-Schreier defect extension inside $\Omega_F$, and there is an infinite chain $K = M_0 \subsetneq M_1 \subsetneq M_2 \subsetneq \cdots$ inside $\Omega_F$ in which each $M_{i+1}/M_i$ is a dependent Artin-Schreier defect extension.
4. $\ell(K) \in \{0, \infty\}$. Also $\ell(K) = 0$ if and only if the completion of $K$ is perfect. If $\ell(K) = \infty$, then $\ell(M) = \infty$ for each finite extension $M$ of $K$ inside $\Omega_F$.

Status: proved here, given Theorem 4.2.11 and [KR23, Theorems 1.2, 1.8 and 1.10 and Proposition 3.9]. An outside expert has not checked this use of [KR23].

Lean: not in Lean.

*Proof.* (1) The field $M$ is henselian, and the extension of $\nu$ to $M$ is unique (Theorem 4.2.11, part 4). Its residue field is algebraic over $\kappa$, so it is $\kappa$. Put $n = [M : K]$. For $\gamma \in \Gamma_M$ we have $n\gamma \in \Gamma_K$, so $\Gamma_M$ lies in the divisible hull of $\Gamma_K$ in $\mathbb{R}$, and $M$ has rank one. Let $e$ be the order of $\Gamma_M/\Gamma_K$, which is finite. Suppose that $p$ divides $e$. Then some $\gamma \in \Gamma_M \setminus \Gamma_K$ has $p\gamma \in \Gamma_K$. Since $\Gamma_K$ is $p$-divisible, $p\gamma = p\delta$ with $\delta \in \Gamma_K$, so $\gamma = \delta \in \Gamma_K$. This is a contradiction, so $e$ is prime to $p$. Let $\gamma \in \Gamma_M$. Then $e\gamma = p\delta$ with $\delta \in \Gamma_K$. Take integers $x$ and $y$ with $xe + yp = 1$. Then $\gamma = p(x\delta + y\gamma)$ with $x\delta + y\gamma \in \Gamma_M$. So $\Gamma_M$ is $p$-divisible.

(2) Here $(\nu K)_{\nu p} = \Gamma_K$ and the central residue field of $K$ is $\kappa$, by the definitions before [KR23, Theorem 1.10]. Both conditions of [KR23, Theorem 1.10, part 1] on these objects hold, because $\Gamma_K$ is $p$-divisible and $\kappa$ is perfect. So that theorem says that $K$ is an rdr field if and only if $K$ is an independent defect field. By [KR23, Theorem 1.2, part 3], $K$ is an rdr field if and only if it is deeply ramified, and if and only if its completion is perfect. By the definition before [KR23, Theorem 1.10], $K$ is an independent defect field if and only if each Galois defect extension of $K$ of degree $p$ has independent defect.

Suppose that $K$ is not deeply ramified. Then some Galois defect extension $L/K$ of degree $p$ has dependent defect in the sense of [KR23]. A Galois extension of degree $p$ in characteristic $p$ is an Artin-Schreier extension, by Artin-Schreier theory. Since $\Omega_F$ is an algebraic closure of $K$, we can take $L \subseteq \Omega_F$, and the valuation of $L$ is the restriction of the valuation of $\Omega_F$, because the extension of $\nu$ to $L$ is unique. By [KR23, Proposition 3.9], $L/K$ is dependent in the sense of [Kuh10b, Section 4.1]. Conversely, let $L/K$ be a dependent Artin-Schreier defect extension. By [KR23, Proposition 3.9] it has dependent defect in the sense of [KR23], so $K$ is not an independent defect field, and $K$ is not deeply ramified.

(3) Let $M$ be a finite extension of $K$ inside $\Omega_F$. If $M$ were deeply ramified, then $K$ would be deeply ramified by [KR23, Theorem 1.8]. So $M$ is not deeply ramified. By part 1, $M$ satisfies the hypotheses of the proposition, and part 2 for $M$ gives a dependent Artin-Schreier defect extension $M'/M$ inside $\Omega_F$. Its degree is $p$, so $M'$ is again a finite extension of $K$. Put $M_0 = K$, and let $M_{i+1}$ be such an extension of $M_i$. This gives the chain.

(4) If the completion of $K$ is perfect, then $K$ is deeply ramified, and part 2 gives $\ell(K) = 0$. Otherwise the chains of part 3 give $\ell(K) = \infty$. If $\ell(K) = \infty$, then $K$ is not deeply ramified, and by the proof of part 3 a finite extension $M$ of $K$ inside $\Omega_F$ is not deeply ramified and satisfies the hypotheses, so $\ell(M) = \infty$. $\square$

**Corollary 14.35.15 (the length for $\rho = 0$).** Assume that $\rho = 0$.

1. $\ell(h(F)) \in \{0, \infty\}$. Also $\ell(h(F)) = 0$ if and only if the completion of $F$ is perfect, and if and only if $F$ is deeply ramified in the sense of [KR23].
2. In the case (N), $\ell(h(F)) = \infty$, the completion of $F$ is not perfect, and $\ell(K_n) = \infty$ for each field $K_n$ of Theorem 14.35.4. In particular each $K_n$ admits a dependent Artin-Schreier defect extension inside $\Omega_F$.
3. So $\ell(h(F)) < \infty$ holds only if $\ell(h(F)) = 0$, and then the case (N) does not occur and the chain of Proposition 14.33.7 has no move. For $\rho = 0$, Corollary 14.35.10, part 2, gives no information beyond Corollary 14.33.6, part 1.
4. If $\rho \ge 1$, then the completion of $F$ is not perfect, so $F$ and $h(F)$ are not deeply ramified. Proposition 14.35.14 does not apply, and we do not know whether $\ell(h(F))$ is finite.

Status: proved here, given Proposition 14.35.14, Proposition 14.33.5, Lemma 14.33.1, Theorem 14.35.4, Theorem 4.2.11, Proposition 14.32.3 and [KR23, Theorem 1.2 and Corollary 1.7].

Lean: not in Lean.

*Proof.* (1) The field $h(F)$ is henselian of rank one, with the value group $\Gamma$ and the residue field $k$ (Theorem 4.2.11, part 2). By Lemma 14.33.1, part 1, $\rho = 0$ means that $\Gamma$ is $p$-divisible. So Proposition 14.35.14 applies to $K = h(F)$. The field $F$ is dense in $h(F)$ (Theorem 4.2.11, part 3), so $F$ and $h(F)$ have the same completion. By [KR23, Corollary 1.7, part 2], $h(F)$ is deeply ramified if and only if $F$ is.

(2) By Proposition 14.33.5, part 2, $h(F_1)/h(F)$ is a dependent Artin-Schreier defect extension, so $\ell(h(F)) \ge 1$. Part 1 gives $\ell(h(F)) = \infty$, and Proposition 14.35.14, part 4, gives that the completion of $F$ is not perfect. Each $K_n$ is a finite extension of $h(F)$ inside $\Omega_F$ (Theorem 14.35.4, part 2), so $\ell(K_n) = \infty$ by Proposition 14.35.14, part 4. We check the second claim directly. Let $s = \sup\nu(\eta - F)$, which is a real number (Proposition 14.32.3). If the completion $\hat F$ of $F$, taken inside a completion of $\Omega_F$, were perfect, then it would contain the $p$-th root of $c$, which is $\eta$. Then $\nu(\eta - F)$ would be unbounded. This contradicts $s < \infty$.

(3) This follows from parts 1 and 2 and Corollary 14.35.10, part 4.

(4) The completion of $F$ has the value group $\Gamma$. If it were perfect, its value group would be $p$-divisible, but $\rho \ge 1$ means that $\Gamma \ne p\Gamma$ (Lemma 14.33.1). So the completion is not perfect. By [KR23, Theorem 1.2, part 3], $F$ is not deeply ramified, and by [KR23, Corollary 1.7, part 2], $h(F)$ is not deeply ramified. Proposition 14.35.14 needs a $p$-divisible group. When the group is not $p$-divisible, [KR23, Theorem 1.10, part 1] shows that $h(F)$ is not an rdr field for a reason that does not involve the defect, so it gives no information on the dependent defect of $h(F)$. $\square$

**Remark 14.35.16 (the layers of the tower of Theorem 14.35.4).** Assume the case (N) and $\rho = 0$, and use the notation of Theorem 14.35.4.

1. The first layer $K_1/K_0 = h(F_1)/h(F)$ is dependent (Proposition 14.33.5, part 2). Its distance can be read off. By the proof of Proposition 14.33.5, part 2, $\nu(\vartheta - y) = \nu(\eta - by) - \nu(b)$ for each $y \in h(F)$, and $\nu(\eta - h(F)) = \nu(\eta - F)$. So the set $\nu(\vartheta - h(F))$ has the supremum $\sigma = s - \nu(b)$. Since $s > \nu(\eta)$ and $(p - 1)\nu(b) + \nu(\eta) > ps$, we get $(p - 1)\nu(b) > (p - 1)s$, so $\nu(b) > s$ and $\sigma < 0$. In rank one the cut $p\,\mathrm{dist}(\vartheta, h(F))$ has the supremum $p\sigma < \sigma$, so the distance is not idempotent. This agrees with [Kuh10b, Proposition 4.2], which says that an Artin-Schreier defect extension is independent if and only if its distance $\delta$ satisfies $\delta = p\delta$.
2. For $n \ge 1$ the layer $K_{n+1}/K_n$ is an Artin-Schreier defect extension of degree $p$, by Proposition 14.35.2, and by Proposition 14.35.3 applied to $K_n$, which satisfies its hypotheses by Proposition 14.35.14, part 1. From $\vartheta_n^p - \vartheta_n = u_{n-1}$ and $u_n = -u_{n-1}\vartheta_n^{p-1}$ we get $u_n = \vartheta_n^p - \vartheta_n^{2p-1}$ for $n \ge 1$. We have $\nu(\vartheta_1) = \nu(\eta) - \nu(b) < 0$, because $\nu(\vartheta - \eta/b) > s - \nu(b) > \nu(\eta) - \nu(b)$ (Proposition 14.32.3, part 1). By induction $\nu(\vartheta_n) < 0$, $\nu(u_n) = (2p - 1)\nu(\vartheta_n)$ and $\nu(\vartheta_{n+1}) = \frac{2p - 1}{p}\nu(\vartheta_n)$. We did not compute the distances of these layers, so we do not know whether they are dependent. This question does not affect $\ell(h(F))$, which is $\infty$ by Corollary 14.35.15.

### Exercises

1. Let $p = 2$ and $K = \mathbb{F}_2(x)$ with $u_0 = 1/x$. Show that $u_0 \notin \wp(K)$, and compute $u_1$ and $u_2$ of Proposition 14.35.2. Check directly that $\operatorname{Tr}_{K_1/K}(u_1) = u_0$.
2. Let $(K, \nu)$ be henselian with an algebraically closed residue field of characteristic $p$. Show with [Kuh10b, (1.1)] that each finite immediate extension of $K$ has a degree that is a power of $p$. So, if $\Gamma_K$ is $p$-divisible, the finite immediate extensions of $K$ are exactly the finite extensions of $p$-power degree.
3. Show that the group $\mathbb{Z}[1/p] + \mathbb{Z}\sqrt 2$ is not cyclic, and find an explicit strictly increasing sequence in it that converges to $1$.
4. Let $q > 0$ be real with $q\mathbb{Z}[1/p] = \mathbb{Z}[1/p]$. Show that $q = p^n$ for some $n \in \mathbb{Z}$. Hint: $q$ and $1/q$ lie in $\mathbb{Z}[1/p]$.
5. In Proposition 14.35.7, show that the residue field of $F_\infty$ is $k$ and its value group is $\Gamma$, and that $F_\infty$ is not finitely generated over $k$.

### What this section does not prove

- It does not prove that the chain of Proposition 14.33.7 ends, and it does not construct an infinite chain, inside or outside the classes.
- It does not decide whether the finite separable immediate extensions of $h(F)$ have bounded degree when $\rho \ge 1$.
- It does not decide whether $\ell(h(F)) < \infty$ for any pair of the classes with $\rho \ge 1$ and a move of type (N). For $\rho = 0$ and a move of type (N) it shows $\ell(h(F)) = \infty$ (Corollary 14.35.15).
- It does not decide whether the steps $K_{n+1}/K_n$ of Theorem 14.35.4 with $n \ge 1$ are dependent.
- It does not show that a self-similar pair in the sense of Proposition 14.35.8 exists.
- It does not prove local uniformization, (Par) or $\mathrm{D}^\natural$ for any pair of the classes. Part 1 of Question 14.26.18 stays open.
- It does not prove kernel K3, K3.a, K3.b, K3.c, any of the six halves of Definition 14.14.17, kernel G, kernel P or Target T0.
- Nothing in this section is in Lean.

### Status

- Lemma 14.35.1: elementary.
- Proposition 14.35.2: elementary, given Lemma 14.35.1.
- Proposition 14.35.3: proved here, given Theorems 4.2.10 and 4.2.11. The defect rests on [Kuh10b, Section 1, (1.1)].
- Theorem 14.35.4: proved here, given Propositions 14.33.5, 14.35.2 and 14.35.3, Lemma 14.33.1 and Theorem 4.2.11. The defect rests on [Kuh10b, Section 1, (1.1)].
- Lemma 14.35.5: elementary, given Lemma 14.9.2.
- Proposition 14.35.6: proved here, given Propositions 14.32.3, 14.33.5 and 14.33.7, Lemma 14.35.5 and Theorem 4.2.11.
- Proposition 14.35.7: proved here, given Propositions 14.33.7 and 14.35.6, Theorem 4.2.11 and Lemma 3.45.5, part 4.
- Proposition 14.35.8: proved here, given Propositions 14.33.5, 14.33.7 and 14.35.7 and Theorem 4.2.11.
- Definition 14.35.9 and Corollary 14.35.10: proved here, given Proposition 14.33.7 and Corollary 14.33.6.
- Remarks 14.35.11 to 14.35.13: remarks. Question 14.26.18 stays open for each prime $p$.
- Proposition 14.35.14: proved here, given Theorem 4.2.11 and [KR23, Theorems 1.2, 1.8 and 1.10 and Proposition 3.9].
- Corollary 14.35.15: proved here, given Propositions 14.32.3, 14.33.5 and 14.35.14, Lemma 14.33.1, Theorems 4.2.11 and 14.35.4, and [KR23, Theorem 1.2 and Corollary 1.7].
- Remark 14.35.16: a remark, given Propositions 14.32.3, 14.33.5, 14.35.2, 14.35.3 and 14.35.14, Corollary 14.35.15 and [Kuh10b, Proposition 4.2].
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The tower of Proposition 14.35.2 is a standard device: the trace maps $\wp(L)$ into $\wp(K)$, and $\operatorname{Tr}(\vartheta^{p-1}) = -1$ lets one push a non-Artin-Schreier element up the tower. Proposition 14.35.3 uses the norm to show that $[L : K]\Gamma_L \subseteq \Gamma_K$ for a finite separable extension $L$ of a henselian field $K$, and then uses $p$-divisibility. We know no source that treats the end of the chain of deformed moves, or the dependent defect length of Definition 14.35.9. Proposition 14.35.14 is a direct consequence of the theory of deeply ramified fields in [KR23].

- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), arXiv 1003.5639. Used: Section 1, the lemma of Ostrowski (1.1), $[L : K] = (vL : vK) \cdot [Lv : Kv] \cdot p^\nu$ for a finite extension with a unique extension of the valuation, and the definition of the defect $p^\nu$, in Proposition 14.35.3, Theorem 14.35.4 and Exercise 2; Section 1 and the definition of a dependent Artin-Schreier defect extension in Section 4.1, through Section 14.33, in Definition 14.35.9 and Corollary 14.35.10; Proposition 4.2, an Artin-Schreier defect extension with the distance $\delta$ is independent if and only if $\delta = p\delta$, in Remark 14.35.16.
- [KR23] F.-V. Kuhlmann and A. Rzepka, The valuation theory of deeply ramified fields and its connection with defect extensions, Trans. Amer. Math. Soc. 376 (2023), arXiv 1811.04396. Used, with the numbering of the arXiv version: Theorem 1.2, part 3, for a nontrivially valued field of characteristic $p$ the properties semitame, deeply ramified, rdr, (DRvr), perfect completion, dense in the perfect hull and $K^p$ dense in $K$ are equivalent; Corollary 1.7, part 2, $K^h$ is deeply ramified if and only if $K$ is; Theorem 1.8, if $L/K$ is finite and $L$ is deeply ramified, then $K$ is deeply ramified; the definition of an independent defect field before Theorem 1.10, and of $(\nu K)_{\nu p}$ and of the central residue field, which in equal characteristic are $\nu K$ and $K\nu$; Theorem 1.10, part 1, $K$ is an rdr field if and only if $(\nu K)_{\nu p}$ is $p$-divisible, the central residue field is perfect and $K$ is an independent defect field; Proposition 3.9, an Artin-Schreier defect extension is dependent in the sense of [Kuh10b] if and only if it has dependent defect in the sense of [KR23]. All in Proposition 14.35.14 and Corollary 14.35.15.
