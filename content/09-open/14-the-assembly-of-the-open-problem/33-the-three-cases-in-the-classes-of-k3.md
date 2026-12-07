---
title: "The three cases of the move in the classes of K3"
nodes: [SG0000001E]
sources: [Kuh10b]
status: drafted
drafted_by: writer
reviewed_by: []
---

## The three cases of the move in the classes of K3

Section 14.32 split the move $F^\natural = F(\eta)$ of a dependent step into three cases (D), (N) and (R), and it could not decide which of them occur for the pairs of Question 14.26.18. This section asks what the data of the classes of K3 say about each case. These data are the residue field $k$, the rank one, the rational rank $r$ and the shape of the value group $\Gamma$. The w halves add a step with the full group and the condition that the pair is not in $\mathcal{D}_3$ (Definition 14.14.17). They put no condition on the defect of $F$ or of $h(F)$. We find the following.

1. The number $\rho = \dim_{\mathbb{F}_p}\Gamma/p\Gamma$ satisfies $\rho \le r$. So $\rho \in \{0, 1\}$ in part 1, $\rho \in \{0, 1, 2\}$ in part 2, and $\rho = 2$ in part 3. The group $\Gamma$ is $p$-divisible if and only if $\rho = 0$. The pair of Theorem 14.27.4 has $\rho = 0$, the pair of Example 14.9.20 has $\rho = 1$, and the pair of Example 14.9.22 has $\rho = 2$ (Lemma 14.33.1).
2. The case (R) holds if and only if some $g \in E(t)$ has $\nu(c - g^p) \notin p\Gamma$. Then $\Gamma^\natural = \Gamma + \mathbb{Z}\gamma_0$ with the index $p$, where $p\gamma_0$ is the largest value $\nu(c - f^p)$ with $f \in F$. If $\rho = 0$, the case (R) does not occur (Proposition 14.33.2).
3. In parts 1 and 2 the value group excludes the case (R) exactly for the pairs with $\rho = 0$. These pairs keep their value group along all the moves of Sections 14.26, 14.29 and 14.32. So the case (R) never occurs along a chain of moves that starts at such a pair. In part 3 the group never excludes the case (R). If it occurs there, then $\Gamma^\natural \cong \mathbb{Z}^2$ contains $\Gamma$ with the index $p$, and $(E^\natural, t)$ is no step with the full group of $F^\natural$ (Corollary 14.33.3).
4. In the case (R) a ramified base change repairs the step. Take $d \in E$ with $\nu(d) = p\gamma_0$ and $\delta$ with $\delta^p = d$. Then $\Gamma_{F(\delta)} = \Gamma^\natural$, and $(F(\delta), \nu)$ lies in $\mathcal{K}_3(k)$ in the same part, or (only in part 3) $\nu$ has local uniformization on $F(\delta)$. In the first case $(E(\delta), t)$ is a dependent step of the degree $p$ of $F(\delta)$, with the same $\lambda$ and the same $c$. Either $F(\delta) = F^\natural$, or the new move is closer: $\sup\nu(\eta - F(\delta)) > \gamma_0$. The price is a descent along the ramified purely inseparable extension $F(\delta)/F$ (Proposition 14.33.4).
5. We know no property of the classes that excludes the case (N). The deformation $F(a)/F$ of Proposition 14.32.3 stays a dependent Artin-Schreier defect extension over $h(F)$. So the defect of $E^h(a)/E^h$ from Corollary 14.25.4 survives in $h(F)$, while for an independent step it disappears in $h(F)$ (Theorem 14.26.10, part 1). The pair $(F(a), \nu)$ lies in the same part, and it has a step with the full group that is closer to $t$ (Proposition 14.33.5). If $F$ or $h(F)$ admits no dependent Artin-Schreier defect extension, the case (N) does not occur (Corollary 14.33.6).
6. The deformed moves can be repeated. Along the chain the value group, the residue field, the rank and $r$ stay the same, the distances $\lambda_m$ increase strictly, and $h(F_m)/h(F)$ is separable and immediate of the degree $p^m$. The chain is finite if the finite separable immediate extensions of $h(F)$ have bounded degree. We do not know whether this holds (Proposition 14.33.7).
7. In the cases (D) and (N) the purely inseparable move gives a step with the full group of $F^\natural$ that is closer to $t$, or it puts $F^\natural$ in $\mathcal{D}_3$. In the case (D) no deformation exists. What remains there is $\mathrm{D}^\natural$ without a dense presentation (Corollary 14.33.8 and Remark 14.33.10).

So the answer is the following. The data of the classes shrink the list of open cases in one place. The case (R) does not occur for a pair with a $p$-divisible group, and it does not occur along any chain of moves that starts at such a pair. Pairs of part 1 with $\rho = 0$ and a dependent step exist (Theorem 14.27.4), but the known one lies in $\mathcal{D}_3$. Parts 1 and 2 also allow $\rho \ge 1$, and part 3 has $\rho = 2$ always, so for these pairs the case (R) stays possible. In part 3 we describe the case (R) exactly, and a ramified base change turns it into a dependent step with the full group of a field of the same part, at the price of one more descent. The case (N) gives no contradiction. It moves the problem to a dependent Artin-Schreier defect extension outside $h(F)$, and we cannot show that the chain of such moves ends. The case (D) stays as Section 14.32 left it. Part 1 of Question 14.26.18 stays open, and no case of kernel K3 is proved.

### The setting

Throughout, $k$ is an algebraically closed field of characteristic $p > 0$. We keep the setting of Section 14.32. So $(F, \nu) \in \mathcal{K}_3(k)$ has the value group $\Gamma$ and the rational rank $r$, $(E, t)$ is a dependent step of the degree $p$ with $\lambda = \sup\nu(t - E)$, $c \in E$ has $\nu(t^p - c) \ge p\lambda$, $\eta \in \Omega_F$ has $\eta^p = c$, $\eta \notin F$, $F^\natural = F(\eta)$, $E^\natural = E(\eta)$ and $\Gamma^\natural = \Gamma_{F^\natural}$. We have $E(t) \subseteq F \subseteq h(E(t))$. The cases (D), (N) and (R) are those of Lemma 14.32.1. In the case (R), $\gamma_0$ is the largest element of $\nu(\eta - F)$, and $f_0 \in F$ has $\nu(\eta - f_0) = \gamma_0$. In the case (N), $s = \sup\nu(\eta - F)$, and $b$, $P = X^p - b^{p-1}X - c$, $a$ and $\vartheta = a/b$ are as in Proposition 14.32.3.

For a torsion-free abelian group $G$ of finite rational rank we put $\rho(G) = \dim_{\mathbb{F}_p}G/pG$, and we write $\rho = \rho(\Gamma)$. For a subgroup $G \subseteq \mathbb{R}$ we put $\frac{1}{p}G = \{x \in \mathbb{R} : px \in G\}$. *The classes* are the classes of K3.a$^{\mathrm{w}}$, K3.b$^{\mathrm{w}}$ and K3.c$^{\mathrm{w}}$ of Definition 14.14.17, as in Question 14.26.18.

Let $K \subseteq \Omega_F$ be a valued subfield. We say that $K$ *admits a dependent Artin-Schreier defect extension* if some Artin-Schreier extension $L/K$ of degree $p$ inside $\Omega_F$ has a unique extension of $\nu$, is immediate, and is dependent in the sense of [Kuh10b, Section 4.1]. For such an extension of degree $p$ with a unique extension of the valuation, the defect is nontrivial if and only if the extension is immediate [Kuh10b, Section 1]. So this is Kuhlmann's notion. The notations $\nu(z - K)$, $\operatorname{dist}(z, K)$ and $z \sim_K y$ are those of [Kuh10b] recalled in Section 14.32.

### The value group

**Lemma 14.33.1 (the $p$-rank in the three parts).** Let $(F, \nu) \in \mathcal{K}_3(k)$.

1. $\rho \le r$. The group $\Gamma$ is $p$-divisible if and only if $\rho = 0$, if and only if $\frac{1}{p}\Gamma = \Gamma$.
2. In part 1, $\rho \in \{0, 1\}$. In part 2, $\rho \in \{0, 1, 2\}$. In part 3, $\rho = 2$.
3. Let $\Gamma' \subseteq \mathbb{R}$ be a subgroup that contains $\Gamma$ with a finite index. Then $\rho(\Gamma') = \rho$.
4. The pair of Theorem 14.27.4 has $\Gamma = \mathbb{Z}[1/p]$ and $\rho = 0$. The pair of Example 14.9.20 has $\rho = 1$. The pair of Example 14.9.22 has $\rho = 2$.

Status: elementary, given Lemma 11.2.3, Lemma 14.9.2, Theorem 14.27.4 and Examples 14.9.20 and 14.9.22.

Lean: not in Lean.

*Proof.* (1) The group $\Gamma$ is ordered, so it is torsion-free, and its rational rank is $r$. Lemma 11.2.3, part 3, with $G = H = \Gamma$ gives $\rho \le r$. We have $\rho = 0$ if and only if $p\Gamma = \Gamma$, which is $p$-divisibility. If $p\Gamma = \Gamma$ and $px \in \Gamma$, then $px = p\gamma$ for some $\gamma \in \Gamma$, so $x = \gamma \in \Gamma$. Conversely, if $\frac{1}{p}\Gamma = \Gamma$, then $\gamma/p \in \Gamma$ for each $\gamma \in \Gamma$, so $p\Gamma = \Gamma$.

(2) Part 1 has $r = 1$, and parts 2 and 3 have $r = 2$ (Lemma 14.9.2). So part 1 follows from claim 1. In part 3, $\Gamma \cong \mathbb{Z}^2$, so $\Gamma/p\Gamma \cong (\mathbb{Z}/p\mathbb{Z})^2$.

(3) The group $\Gamma'$ is torsion-free, and $\Gamma$ has a finite index in it. Lemma 11.2.3, part 4, with $G = \Gamma'$ and $H = \Gamma$ gives the claim.

(4) Theorem 14.27.4, part 1, gives $\Gamma = \mathbb{Z}[1/p]$, which is $p$-divisible. Let $N \ge 1$ be an integer prime to $p$. The map $\mathbb{Z}[1/N] \to \mathbb{Z}/p\mathbb{Z}$, $a/N^j \mapsto aN^{-j} \bmod p$, is a well defined surjective homomorphism, because $N$ is a unit modulo $p$. Its kernel is $p\mathbb{Z}[1/N]$: if $aN^{-j} \equiv 0$, then $p \mid a$ and $a/N^j = p \cdot (a/p)/N^j$. So $\rho(\mathbb{Z}[1/N]) = 1$. In Examples 14.9.20 and 14.9.22 the primes $\ell_j$ are different from $p$. Example 14.9.20 has $\Gamma = \mathbb{Z}[1/(\ell_1\ell_2\ell_3)]$, so $\rho = 1$. Example 14.9.22 has $\Gamma = \mathbb{Z}[1/(\ell_1\ell_2)] + \mathbb{Z}\sqrt 2$. The sum is direct, because $\sqrt 2$ is irrational, so $\rho = 1 + 1 = 2$. $\square$

**Proposition 14.33.2 (the ramified case through values).** The following are equivalent.

- (a) The case (R) holds.
- (b) $\Gamma^\natural \ne \Gamma$.
- (c) Some $f \in F$ has $\nu(c - f^p) \notin p\Gamma$.
- (d) Some $g \in E(t)$ has $\nu(c - g^p) \notin p\Gamma$.

If they hold, then:

1. $p\gamma_0 = \nu(c - f_0^p)$ is the largest element of $\{\nu(c - f^p) : f \in F\}$, it lies in $\Gamma \setminus p\Gamma$, and $\gamma_0 \ge \nu(\eta - t) \ge \lambda$.
2. $(\Gamma^\natural : \Gamma) = p$. For each $f \in F$ with $\nu(c - f^p) \notin p\Gamma$ we have $\Gamma^\natural = \Gamma + \mathbb{Z}\,\nu(c - f^p)/p$. In particular $\Gamma^\natural = \Gamma + \mathbb{Z}\gamma_0$.
3. There is $g_0 \in E(t)$ with $\nu(\eta - g_0) = \gamma_0$. Each such $g_0$ is transcendental over $E$.
4. $\rho \ge 1$. So if $\Gamma$ is $p$-divisible, the case (R) does not occur.

Status: proved here, given Lemma 14.32.1, Theorem 4.2.10, Theorem 4.2.11, part 3, Lemma 3.45.5, part 4, and Proposition 14.29.6.

Lean: not in Lean.

*Proof.* In characteristic $p$ we have $c - f^p = (\eta - f)^p$, so $\nu(c - f^p) = p\,\nu(\eta - f)$ for each $f \in \Omega_F$. Since $\Gamma \subseteq \mathbb{R}$ is torsion-free, $p\,\nu(\eta - f) \in p\Gamma$ holds if and only if $\nu(\eta - f) \in \Gamma$.

(a) $\Leftrightarrow$ (b) is Lemma 14.32.1, part 3. Assume (a). Then $\gamma_0 = \nu(\eta - f_0) \notin \Gamma$ by Lemma 14.32.1, part 3, so $\nu(c - f_0^p) \notin p\Gamma$, and (c) holds. Assume (c). Then $\eta - f \in F^\natural$ has the value $\nu(\eta - f) \notin \Gamma$, so (b) holds. Since $E(t) \subseteq F$, (d) implies (c). Assume (c) with $f \in F$, and put $\beta = \nu(\eta - f)$. The field $h(E(t))$ has rank one, it contains $F$, and $E(t)$ is dense in it (Theorem 4.2.11, part 3). Lemma 3.45.5, part 4, gives $g \in E(t)$ with $\nu(f - g) > \beta$. Then $\nu(\eta - g) = \beta$, so $\nu(c - g^p) = p\beta \notin p\Gamma$, and (d) holds.

(1) The map $f \mapsto \nu(c - f^p) = p\,\nu(\eta - f)$ multiplies the values by $p$, so $p\gamma_0$ is the largest value. It lies in $\Gamma$ because $c - f_0^p \in F$, and it is not in $p\Gamma$ because $\gamma_0 \notin \Gamma$. Since $t \in F$, $\gamma_0 \ge \nu(\eta - t)$, and $\nu(\eta - t) \ge \lambda$ by Proposition 14.29.6, part 1.

(2) By Theorem 4.2.10, $(\Gamma^\natural : \Gamma) \le [F^\natural : F] = p$. Let $f \in F$ with $\beta = \nu(\eta - f) \notin \Gamma$. Then $p\beta = \nu(c - f^p) \in \Gamma$. Since $p$ is prime, the group $\Gamma + \mathbb{Z}\beta \subseteq \Gamma^\natural$ contains $\Gamma$ with the index $p$. So $\Gamma^\natural = \Gamma + \mathbb{Z}\beta$, and the index is $p$. For $f = f_0$ we get $\beta = \gamma_0$.

(3) As in the proof of (c) $\Rightarrow$ (d), there is $g_0 \in E(t)$ with $\nu(f_0 - g_0) > \gamma_0$. Then $\nu(\eta - g_0) \ge \gamma_0$, and equality holds because $g_0 \in F$ and $\gamma_0$ is the largest element of $\nu(\eta - F)$. Let $g_0 \in E(t)$ be any element with $\nu(\eta - g_0) = \gamma_0$. By part 1, $\gamma_0 \ge \lambda$, while $\nu(\eta - e) < \lambda$ for each $e \in E^h$ (Lemma 14.32.1, part 1). So $g_0 \notin E$. The element $t$ is transcendental over $E$, so $E$ is algebraically closed in the field of rational functions $E(t)$. So $g_0$ is transcendental over $E$.

(4) By part 1, $\Gamma \ne p\Gamma$. $\square$

So the case (R) is visible on $E(t)$ alone: it asks whether some rational function $g$ in $t$ over $E$ gives $c - g^p$ a value outside $p\Gamma$. The class of this value in $\Gamma/p\Gamma \cong \mathbb{F}_p^\rho$ spans a line, and this line fixes $\Gamma^\natural$.

**Corollary 14.33.3 (the case (R) in the three parts).**

1. Let $\Gamma$ be $p$-divisible. Then the case (R) does not occur. Let $F = F_0 \subseteq F_1 \subseteq \cdots$ be a chain of fields in which each $(F_j, \nu)$ lies in $\mathcal{K}_3(k)$ and each $F_{j+1}$ arises from $F_j$ by one of these moves: the move $F_j(a)$ of an independent step of the degree $p$ (Corollary 14.26.11), the move $F_j^\natural$ of a dependent step of the degree $p$ of type (D) or (N), or the deformed move $F_j(a)$ of Proposition 14.33.5. Then each $F_j$ has the value group $\Gamma$. So for each $j$, each dependent step of the degree $p$ of $(F_j, \nu)$ and each choice of $c$ with $\eta \notin F_j$, the move is of type (D) or (N).
2. Let $\rho \ge 1$. Then $\Gamma \ne \frac{1}{p}\Gamma$, and the groups $\Gamma'$ with $\Gamma \subseteq \Gamma' \subseteq \frac{1}{p}\Gamma$ and $(\Gamma' : \Gamma) = p$ are $(p^\rho - 1)/(p - 1)$ in number. Each of them has the rational rank $r$, it is finitely generated if and only if $\Gamma$ is, and $\rho(\Gamma') = \rho$. So the conditions that Definitions 14.9.1, 14.9.8 and 14.14.17 put on the value group do not separate $\Gamma'$ from $\Gamma$.
3. Let $(F, \nu)$ be in part 3, and assume the case (R). Then $\Gamma^\natural \cong \mathbb{Z}^2$, and $\Gamma$ has the index $p$ in $\Gamma^\natural$. Either $(F^\natural, \nu) \in \mathcal{K}_3(k)$ lies in part 3 and $(E^\natural, t)$ is no step with the full group of it, or $\nu$ has local uniformization on $F^\natural$.

Status: proved here, given Proposition 14.33.2, Lemma 14.33.1, Corollary 14.26.11, Lemma 14.32.1, Proposition 14.33.5 and Proposition 14.29.6. The second case of part 3 has the status of Theorem 13.8.5.

Lean: not in Lean.

*Proof.* (1) The first claim is Proposition 14.33.2, part 4. An independent move keeps the value group (Corollary 14.26.11, part 1). A move of type (D) or (N) keeps it (Lemma 14.32.1, part 3). A deformed move keeps it (Proposition 14.33.5, part 1). By induction each $F_j$ has the value group $\Gamma$, which is $p$-divisible. Proposition 14.33.2, part 4, applied to $(F_j, \nu)$ excludes the case (R) at $F_j$.

(2) By Lemma 14.33.1, part 1, $\Gamma \ne \frac{1}{p}\Gamma$. The map $x \mapsto px$ is an isomorphism of $\frac{1}{p}\Gamma/\Gamma$ onto $\Gamma/p\Gamma \cong \mathbb{F}_p^\rho$. The groups $\Gamma'$ correspond to the subgroups of order $p$ of $\mathbb{F}_p^\rho$, and there are $(p^\rho - 1)/(p - 1)$ of them. The group $\Gamma'$ is torsion-free and contains $\Gamma$ with the index $p$. Lemma 11.2.3, parts 1 and 2, gives the rational rank and the finite generation, and Lemma 14.33.1, part 3, gives $\rho(\Gamma') = \rho$.

(3) By Proposition 14.33.2, part 2, $\Gamma$ has the index $p$ in $\Gamma^\natural$. Proposition 14.29.6, part 3, gives $\Gamma^\natural \cong \mathbb{Z}^2$, and it gives the alternative. In the first case Proposition 14.29.6, part 4, shows that $(E^\natural, t)$ is no step with the full group, because $\Gamma^\natural \ne \Gamma$. $\square$

In part 3 the field $F^\natural$ has elements of the value $\gamma_0 \notin \Gamma$, for example $\eta - g_0$. By Proposition 14.33.2, part 3, each such element of the form $\eta - g_0$ with $g_0 \in E(t)$ is transcendental over $E$. A base of a step with the full group of $F^\natural$ has the transcendence degree 3, so it cannot contain both $E$ and such an element. The next proposition adds an element of the value $\gamma_0$ that is algebraic over $E$.

### The case (R): a ramified base change

**Proposition 14.33.4 (a ramified base change).** Assume the case (R). Let $d \in E$ with $\nu(d) = p\gamma_0$. Such elements exist. Let $\delta \in \Omega_F$ with $\delta^p = d$, and put $F' = F(\delta)$ and $E' = E(\delta)$.

1. $d \notin F^p$. The extension $F'/F$ is purely inseparable of degree $p$, $F' \cap h(F) = F$, the extension of $\nu$ to $F'$ is unique, $\Gamma_{F'} = \Gamma^\natural$, and the residue field of $F'$ is $k$. The pair $(F', \nu)$ satisfies conditions 1 to 4 of Definition 14.9.1. If $\Gamma$ is not finitely generated, then $(F', \nu) \in \mathcal{K}_3(k)$, in the same part as $(F, \nu)$. If $\Gamma \cong \mathbb{Z}^2$, then $(F', \nu) \in \mathcal{K}_3(k)$ in part 3, or $\nu$ has local uniformization on $F'$.
2. $E'^h = E^h(\delta)$, the extension $E^h(\delta)/E^h$ has the degree $p$ and is defectless, and $\Gamma_{E'} = \Gamma^\natural$.
3. Let $(F', \nu) \in \mathcal{K}_3(k)$. Then $(E', t)$ is a step with the full group of $(F', \nu)$, and $\sup\nu(t - E') = \lambda$. The approximation type of $t$ over $E'$ is algebraic, the step has the degree $p$, and it is dependent. The same $c$ satisfies $\nu(t^p - c) \ge p\lambda$.
4. In the situation of part 3, assume that $\eta \in F'$. Then $F' = F^\natural$, and $(E'(\eta), t)$ is a step with the full group of $(F^\natural, \nu)$.
5. In the situation of part 3, assume that $\eta \notin F'$. Then $\sup\nu(\eta - F') > \gamma_0$. So the move $F'(\eta)$ of the step $(E', t)$ is of type (D) or (N) over $F'$, or of type (R) with a largest element larger than $\gamma_0$.

Status: proved here, given Proposition 14.33.2, Proposition 14.29.6, Lemma 14.29.3, Lemma 14.26.7, Theorem 14.25.3, Definition 14.26.8, Proposition 14.26.9, Theorems 4.2.10 and 4.2.11, Lemma 14.9.2 and Corollary 13.8.6. The second case of part 1 has the status of Theorem 13.8.5.

Lean: not in Lean.

*Proof.* By Proposition 14.33.2, part 1, $p\gamma_0 \in \Gamma = \Gamma_E$, so $d$ exists.

(1) The value of a $p$-th power of an element of $F$ lies in $p\Gamma$, and $\nu(d) = p\gamma_0 \notin p\Gamma$. So $d \notin F^p$. The proof of Proposition 14.29.6, part 3, with $d$ and $\delta$ in place of $c$ and $\eta$, gives the irreducibility of $X^p - d$ over $F$, the degree $p$, the pure inseparability, $F' \cap h(F) = F$, $\Gamma \subseteq \Gamma_{F'} \subseteq \frac{1}{p}\Gamma$, the residue field $k$, conditions 1 to 4, and the claims on the parts. The extension of $\nu$ is unique, because $z^p \in F$ for each $z \in F'$, so each extension $w$ has $w(z) = \nu(z^p)/p$. The group $\Gamma_{F'}$ contains $\Gamma$ and $\nu(\delta) = \gamma_0$, so it contains $\Gamma + \mathbb{Z}\gamma_0 = \Gamma^\natural$ (Proposition 14.33.2, part 2). By Theorem 4.2.10, $(\Gamma_{F'} : \Gamma) \le p = (\Gamma^\natural : \Gamma)$. So $\Gamma_{F'} = \Gamma^\natural$.

(2) The field $E^h(\delta)$ is algebraic over the henselian field $E^h$, so it is henselian (Theorem 4.2.11, part 4). It contains $E'$, so it contains $E'^h$ (Theorem 4.2.11, part 1). The field $E'^h$ is henselian and contains $E$, so it contains $E^h$, and it contains $\delta$. So $E'^h = E^h(\delta)$. The group $\Gamma_{E^h} = \Gamma$ does not contain $\gamma_0$, so $d \notin (E^h)^p$, and $[E^h(\delta) : E^h] = p$ as in part 1. The group $\Gamma_{E^h(\delta)}$ contains $\Gamma + \mathbb{Z}\gamma_0 = \Gamma^\natural$, so its index over $\Gamma$ is at least $p$. By Theorem 4.2.10 it is exactly $p$, and the residue degree is $1$. So $e \cdot f = p = [E^h(\delta) : E^h]$, and the extension is defectless. Henselization is immediate (Theorem 4.2.11, part 2), so $\Gamma_{E'} = \Gamma_{E'^h} = \Gamma^\natural$.

(3) We have $k \subseteq E \subseteq E' \subseteq F'$, because $\delta \in F'$. The field $E'$ is algebraic over $E$, so $\operatorname{trdeg}_kE' = 3$, and $t$ is transcendental over $E'$. The field $h(E'(t))$ is henselian and contains $E(t)$, so it contains $h(E(t)) \supseteq F$ (Theorem 4.2.11, part 1). It contains $\delta$, so it contains $F'$. By part 2 and part 1, $\Gamma_{E'} = \Gamma^\natural = \Gamma_{F'}$. So $(E', t)$ is a step with the full group (Definition 14.14.3).

Let $(c_n)$ be a pCs as in Theorem 14.25.3 for the step $(E, t)$, and put $L = E^h$ and $N = E^h(\delta)$. The only finite subextensions of $N/L$ are $L$ and $N$, because $[N : L] = p$ is prime, and $[N : L] = p = (\Gamma_N : \Gamma_L)$ by part 2. So Lemma 14.29.3, part 1, applies. The sequence $(c_n)$ is of algebraic type over $N$, it has no limit in $N$, its least degree over $N$ is $p$, and $\lambda$ does not change. Let $e' \in E'$. If $\nu(t - e') \ge \lambda$, then $e' \in N$ is a limit of $(c_n)$ by Lemma 14.26.7, part 2. This is false. So each value of $\nu(t - E')$ is less than $\lambda$, and $\sup\nu(t - E') = \lambda$, because $E \subseteq E'$. The values $\nu(t - c_n)$ have the supremum $\lambda$ (Lemma 14.26.7, part 1), so they are cofinal in $\nu(t - E')$. So $(c_n)$ is a pCs as in Theorem 14.25.3 for the step $(E', t)$, with $E'^h = N$. It is of algebraic type over $N$, so condition 2 of Theorem 14.25.3 fails, and the approximation type of $t$ over $E'$ is algebraic. The least degree of $(c_n)$ over $N$ is $p$, so the step $(E', t)$ has the degree $p$ (Definition 14.26.8). The element $c \in E \subseteq E'$ satisfies $\nu(t^p - c) \ge p\lambda$, and $\lambda = \sup\nu(t - E')$. So the step is dependent by Proposition 14.26.9.

(4) We have $F \subsetneq F^\natural \subseteq F'$, and $[F' : F] = p = [F^\natural : F]$. So $F^\natural = F'$. Proposition 14.29.6, part 2, applied to $(F', \nu)$, the dependent step $(E', t)$ of the degree $p$, the element $c$ and the root $\eta \in F'$, shows that $(E'(\eta), t)$ is a step with the full group of $(F', \nu)$.

(5) The element $\delta \in F'$ has the value $\gamma_0$. The element $w = (\eta - f_0)/\delta$ of $F(\delta, \eta)$ has the value $0$. Each element $z$ of $F(\delta, \eta) = F[\delta, \eta]$ has $z^p \in F[d, c] = F$. So the valuation of $F(\delta, \eta)$ is the only extension of $\nu$, and its residue field is purely inseparable over $k$, so it is $k$. Let $\alpha \in k^\times$ be the residue of $w$. Then $\nu(w - \alpha) > 0$, so $\nu(\eta - (f_0 + \alpha\delta)) > \gamma_0$, and $f_0 + \alpha\delta \in F'$. By part 3 the move $F'(\eta)$ of the step $(E', t)$ is defined, and Lemma 14.32.1 applies to it. $\square$

The base change of Proposition 14.33.4 has a price. Local uniformization on $F$ follows from local uniformization on $F'$ only through a descent along $F'/F$. This extension is purely inseparable and ramified, and $F' \cap h(F) = F$. So the descent HD of Definition 14.15.8, which is stated for finite extensions inside $h(F)$, does not apply. If $F' \ne F^\natural$, the descent $\mathrm{D}^\natural$ of Definition 14.30.1 does not cover it either. The proofs of Proposition 14.30.7 and Theorem 14.30.8 use of $c$ and $\eta$ only the facts (P1) and (P2) of Section 14.30, and these hold for $d$ and $\delta$. So the same proofs reduce the descent along $F'/F$ to three instances of T7$^{\mathrm{rc}}$ in the cell 5, which are open.

### The case (N): the deformed move

**Proposition 14.33.5 (the deformed move).** Assume the case (N), and put $E_1 = E(a)$ and $F_1 = F(a)$.

1. The extension $F_1/F$ is separable of degree $p$, the extension of $\nu$ to $F_1$ is unique, $F_1/F$ is immediate, and $F_1 \cap h(F) = F$. The pair $(F_1, \nu)$ satisfies conditions 1 to 4 of Definition 14.9.1, with the value group $\Gamma$ and the residue field $k$. If $\Gamma$ is not finitely generated, then $(F_1, \nu) \in \mathcal{K}_3(k)$, in the same part as $(F, \nu)$. If $\Gamma \cong \mathbb{Z}^2$, then $(F_1, \nu) \in \mathcal{K}_3(k)$ in part 3, or $\nu$ has local uniformization on $F_1$.
2. $h(F_1) = h(F)(a) = h(F)(\vartheta)$, and $h(F_1)/h(F)$ is an immediate Artin-Schreier extension of degree $p$. It is a dependent Artin-Schreier defect extension of $h(F)$. More precisely, $h(F)(\eta) = h(F^\natural)$ is an immediate purely inseparable extension of $h(F)$ of degree $p$, $\nu(\eta - h(F)) = \nu(\eta - F)$, and $\vartheta \sim_{h(F)} \eta/b$.
3. $h(E_1) = E^h(a)$, the extension $E^h(a)/E^h$ is immediate of degree $p$, and $\Gamma_{E_1} = \Gamma$.
4. Let $(F_1, \nu) \in \mathcal{K}_3(k)$. Then $(E_1, t)$ is a step with the full group of $(F_1, \nu)$, and $\nu(t - a) = \nu(t - \eta) \ge \lambda$. Either the approximation type of $t$ over $E_1$ is transcendental, and then $(F_1, \nu) \in \mathcal{D}_3$ and $\nu$ has local uniformization on $F_1$, or it is algebraic, and then $\sup\nu(t - E_1) > \nu(t - \eta) \ge \lambda$.

Status: proved here, given Proposition 14.32.3, Proposition 14.29.6, Lemma 14.26.2, Theorem 4.2.11, Lemma 3.45.5, part 4, Lemma 14.9.2, Corollary 13.8.6, Lemma 14.14.6 and Theorem 14.25.3, and, for part 2, the definition in [Kuh10b, Section 4.1] and [Kuh10b, Section 1]. The second case of part 1 has the status of Theorem 13.8.5. The local uniformization in part 4 has the status of Lemma 14.9.4.

Lean: not in Lean.

*Proof.* (1) By Proposition 14.32.3, part 2, $F_1/F$ is an Artin-Schreier extension of degree $p$ with a unique extension of $\nu$, and it is immediate. An Artin-Schreier extension is separable. The degree $p$ is prime, so the only fields between $F$ and $F_1$ are $F$ and $F_1$. By Proposition 14.32.3, part 4, $a \notin h(F)$, so $F_1 \not\subseteq h(F)$ and $F_1 \cap h(F) = F$. The field $F_1$ is finitely generated over $k$ of transcendence degree 4, its value group is $\Gamma$, and its residue field is $k$. So conditions 1 to 4 hold. If $\Gamma$ is not finitely generated, Lemma 14.9.2, part 3, gives $(F_1, \nu) \in \mathcal{K}_3(k)$, and the part is fixed by $r$ and by the group. If $\Gamma \cong \mathbb{Z}^2$, then either condition 5 holds, or the pair is in the complete case and Corollary 13.8.6, part 2, gives local uniformization on $F_1$, as in the proof of Proposition 14.29.1, part 3.

(2) The field $h(F)(a)$ is algebraic over $h(F)$, so it is henselian (Theorem 4.2.11, part 4), and it contains $F_1$. So it contains $h(F_1)$ (Theorem 4.2.11, part 1). The field $h(F_1)$ is henselian and contains $F$ and $a$, so it contains $h(F)(a)$. So $h(F_1) = h(F)(a)$, and $h(F)(a) = h(F)(\vartheta)$ because $b \in E$. The element $\vartheta$ is a root of $X^p - X - c/b^p$, whose roots are $\vartheta + i$ with $i \in \mathbb{F}_p$, and $b(\vartheta + i)$ is a root of $P$. No root of $P$ lies in $h(F)$ (Proposition 14.32.3, part 4). So no root of $X^p - X - c/b^p$ lies in $h(F)$. The argument of the proof of Proposition 14.32.3, part 2, with $h(F)$ in place of $F$, shows that this polynomial is irreducible over $h(F)$. So $h(F_1)/h(F)$ is an Artin-Schreier extension of degree $p$. The extension of $\nu$ to it is unique (Theorem 4.2.11, part 4). The groups of $h(F)$ and $h(F_1)$ are $\Gamma$ and $\Gamma_{F_1} = \Gamma$, and both residue fields are $k$, because henselization is immediate (Theorem 4.2.11, part 2). So $h(F_1)/h(F)$ is immediate, and by [Kuh10b, Section 1] it is a defect extension.

As above, $h(F)(\eta) = h(F^\natural)$. By Proposition 14.29.6, part 2, $\eta \notin h(F)$. The polynomial $X^p - c$ is irreducible over $h(F)$, by the argument of the proof of Proposition 14.29.6, part 3. So $h(F)(\eta)/h(F)$ is purely inseparable of degree $p$. In the case (N), $\Gamma^\natural = \Gamma$ (Lemma 14.32.1, part 3), so $h(F^\natural)$ has the group $\Gamma$ and the residue field $k$, and $h(F)(\eta)/h(F)$ is immediate.

We show $\nu(\eta - h(F)) = \nu(\eta - F)$. The inclusion $\supseteq$ holds since $F \subseteq h(F)$. Let $y \in h(F)$. The field $F$ has rank one and is dense in $h(F)$ (Theorem 4.2.11, part 3). Lemma 3.45.5, part 4, gives $f \in F$ with $\nu(y - f) > \nu(\eta - y)$. Then $\nu(\eta - f) = \nu(\eta - y)$.

So each value $\nu(\eta/b - y)$ with $y \in h(F)$ equals $\nu(\eta - by) - \nu(b) \le s - \nu(b)$, because $by \in h(F)$. By Proposition 14.32.3, part 1, $\nu(\vartheta - \eta/b) = \nu(a - \eta) - \nu(b) > s - \nu(b)$. So for each $y \in h(F)$ we get $\nu(\vartheta - y) = \nu(\eta/b - y) < \nu(\vartheta - \eta/b)$. So $\nu(\vartheta - \eta/b)$ is larger than each element of $\nu(\vartheta - h(F))$ and of $\nu(\eta/b - h(F))$. These sets are the lower cut sets $\Lambda^{\mathrm{L}}(\vartheta, h(F))$ and $\Lambda^{\mathrm{L}}(\eta/b, h(F))$ of [Kuh10b, Lemma 2.16], because the extensions are immediate and the sets have no largest element (Lemma 14.32.1, part 3, and [Kuh10b, Theorem 2.19]). So $\vartheta \sim_{h(F)} \eta/b$. The extension $h(F)(\eta/b) = h(F)(\eta)$ is immediate, purely inseparable and of degree $p$. By the definition in [Kuh10b, Section 4.1], the Artin-Schreier defect extension $h(F)(\vartheta)/h(F)$ is dependent.

(3) The polynomial $P$ is a first witness over $E^h$ (Proposition 14.32.3, part 3). By Lemma 14.26.2, parts 3 and 4, it is irreducible over $E^h$, and $E^h(a)/E^h$ is immediate of degree $p$. The field $E^h(a)$ is henselian and contains $E_1$, and $h(E_1)$ contains $E^h$ and $a$. So $h(E_1) = E^h(a)$ and $\Gamma_{E_1} = \Gamma_{E^h(a)} = \Gamma$.

(4) We have $k \subseteq E_1 \subseteq F_1$, the field $E_1$ is algebraic over $E$, so $\operatorname{trdeg}_kE_1 = 3$ and $t$ is transcendental over $E_1$. The field $h(E_1(t))$ contains $h(E(t)) \supseteq F$ and $a$, so it contains $F_1$. With part 3, $\Gamma_{E_1} = \Gamma = \Gamma_{F_1}$. So $(E_1, t)$ is a step with the full group. Proposition 14.32.3, part 3, gives $\nu(t - a) = \nu(t - \eta) \ge \lambda$, and $a \in E_1$. If the approximation type of $t$ over $E_1$ is transcendental, Theorem 14.25.3 gives the first alternative. Otherwise, $\nu(t - E_1)$ has no largest element (Lemma 14.14.6), so its supremum is larger than $\nu(t - a)$. $\square$

Proposition 14.33.5 answers the question whether the case (N) contradicts a property of the classes. Corollary 14.25.4 says that $E^h$ has an immediate extension $E^h(a)/E^h$ of degree $p$ with the defect $p$, for each root $a$ of a first witness. For an independent step this defect disappears in $h(F)$, because $a \in h(F)$ (Theorem 14.26.10, part 1). In the case (N) the defect survives: $h(F)(a)/h(F)$ is again a dependent Artin-Schreier defect extension. The classes put no condition on the defect of $h(F)$ (Definition 14.9.1 and the text after it), so this is no contradiction. The problem moves to the pair $(F_1, \nu)$ of the same part, with a step with the full group that is closer to $t$.

**Corollary 14.33.6 (fields without dependent defect).**

1. If $F$ admits no dependent Artin-Schreier defect extension, then the case (N) does not occur. The same holds if $h(F)$ admits no dependent Artin-Schreier defect extension, and if each Artin-Schreier defect extension of $h(F)$ has an idempotent distance.
2. Assume that $\Gamma$ is $p$-divisible and that one of the hypotheses of part 1 holds. Then the move is of type (D). So $F$ is dense in $F^\natural$.

Status: proved here, given Propositions 14.32.3 and 14.33.5, Proposition 14.33.2 and Proposition 14.32.2, and [Kuh10b, Proposition 4.2].

Lean: not in Lean.

*Proof.* (1) In the case (N), $F(a)/F$ is an Artin-Schreier extension of degree $p$ with a unique extension of $\nu$, it is immediate, and it is dependent (Proposition 14.32.3, part 2). So $F$ admits a dependent Artin-Schreier defect extension. By Proposition 14.33.5, part 2, the same holds for $h(F)$. By [Kuh10b, Proposition 4.2], the dependent extension $h(F)(\vartheta)/h(F)$ has a distance that is not idempotent.

(2) By Proposition 14.33.2, part 4, the case (R) does not occur. By part 1, the case (N) does not occur. So the case (D) holds, and Proposition 14.32.2 gives the density. $\square$

Part 1 for $F$ agrees with [Kuh10b, Corollary 4.6]: if a field $K$ admits no dependent Artin-Schreier defect extension, then each immediate purely inseparable extension of $K$ lies in the completion of $K$. For $K = F$ and the extension $F^\natural/F$ of the cases (D) and (N), this says that the case (D) holds.

**Proposition 14.33.7 (a chain of deformed moves).** Put $F_0 = F$, $E_0 = E$ and $\lambda_0 = \lambda$. Let $m \ge 1$, and assume that for each $j < m$ the following holds. The pair $(F_j, \nu)$ lies in $\mathcal{K}_3(k)$, $(E_j, t)$ is a dependent step of the degree $p$ of it with $\lambda_j = \sup\nu(t - E_j)$, $c_j \in E_j$ has $\nu(t^p - c_j) \ge p\lambda_j$, the root $\eta_j$ of $X^p - c_j$ is not in $F_j$, and the move is of type (N) over $F_j$. Let $a_j$ be a root of a polynomial $X^p - b_j^{p-1}X - c_j$ as in Proposition 14.32.3, and put $E_{j+1} = E_j(a_j)$ and $F_{j+1} = F_j(a_j)$.

1. $[F_m : F] = p^m$, the extension $F_m/F$ is separable, and each $F_j$ with $j \le m$ has the value group $\Gamma$, the residue field $k$ and the rational rank $r$.
2. $h(F_m) = h(F)(a_0, \dots, a_{m-1})$, and $h(F) \subsetneq h(F_1) \subsetneq \cdots \subsetneq h(F_m)$. The extension $h(F_m)/h(F)$ is separable and immediate of degree $p^m$. Each step $h(F_{j+1})/h(F_j)$ is a dependent Artin-Schreier defect extension.
3. $\lambda_0 < \lambda_1 < \cdots < \lambda_{m-1}$, and $\nu(t - E_m)$ contains the value $\nu(t - a_{m-1}) \ge \lambda_{m-1}$.
4. Assume that there is an integer $N$ with $[M : h(F)] \le p^N$ for each finite separable immediate extension $M$ of $h(F)$ inside $\Omega_F$. Then $m \le N$. So each such chain stops after at most $N$ deformed moves.

Status: proved here, given Proposition 14.33.5.

Lean: not in Lean.

*Proof.* (1) and (2). Proposition 14.33.5, parts 1 and 2, applied at the stage $j$, gives that $F_{j+1}/F_j$ is separable, immediate and of degree $p$, and that $h(F_{j+1}) = h(F_j)(a_j)$ is a dependent Artin-Schreier defect extension of $h(F_j)$ of degree $p$, with the group $\Gamma$ and the residue field $k$. Degrees multiply in towers, and a tower of separable extensions is separable. Induction gives the claims.

(3) Let $j + 1 < m$. Proposition 14.33.5, part 4, at the stage $j$ gives $\nu(t - a_j) = \nu(t - \eta_j) \ge \lambda_j$, with $a_j \in E_{j+1}$. The step $(E_{j+1}, t)$ is dependent of the degree $p$, so its approximation type is algebraic, and $\lambda_{j+1} > \nu(t - a_j) \ge \lambda_j$. For $j = m - 1$ we get the last claim.

(4) By part 2, $h(F_m)$ is a separable immediate extension of $h(F)$ of degree $p^m$. So $p^m \le p^N$. $\square$

No invariant of Definition 14.9.1 changes along the chain: the value group, the residue field, the rank one and $r$ are the same for each $F_j$. So no induction on these invariants can show that the chain stops. In the chain of independent moves of Remark 14.26.14 the fields $E_m^h$ stay inside $\operatorname{IC}(E(t)/E) \subseteq h(F)$. Here $a_j \notin h(F_j)$, so the chain leaves $h(F)$ at each step, and $\operatorname{IC}(E(t)/E)$ gives no bound. We do not know whether the bound of part 4 holds for the pairs of the classes. Section 14.35 shows that it fails for each pair with $\rho = 0$ and a move of type (N) (Theorem 14.35.4), and that the chain has at most $\ell(h(F))$ moves for the dependent defect length $\ell$ of Definition 14.35.9 (Corollary 14.35.10). For $\rho = 0$ and a move of type (N), $\ell(h(F)) = \infty$, so this bound is empty there (Corollary 14.35.15).

### The cases (D) and (N): the purely inseparable move

**Corollary 14.33.8 (the immediate moves).** Assume the case (D) or the case (N).

1. $\Gamma^\natural = \Gamma$, and $F^\natural/F$ is immediate, purely inseparable of degree $p$, with $F^\natural \cap h(F) = F$.
2. If $\Gamma$ is not finitely generated, then $(F^\natural, \nu) \in \mathcal{K}_3(k)$, in the same part, and $(E^\natural, t)$ is a step with the full group of it. If $\Gamma \cong \mathbb{Z}^2$, then either the same holds with part 3, or $\nu$ has local uniformization on $F^\natural$.
3. Let $(E^\natural, t)$ be a step with the full group of $(F^\natural, \nu) \in \mathcal{K}_3(k)$. Either the approximation type of $t$ over $E^\natural$ is transcendental, and then $(F^\natural, \nu) \in \mathcal{D}_3$ and $\nu$ has local uniformization on $F^\natural$, or it is algebraic, and then $\sup\nu(t - E^\natural) > \nu(t - \eta) \ge \lambda$.
4. In the case (D), $\eta$ lies in the completion of $F$, and no $y \in \Omega_F$ with $y \ne \eta$ has $\nu(y - \eta) > \nu(\eta - f)$ for each $f \in F$.
5. If $\nu$ has local uniformization on $F^\natural$ and $\mathrm{D}^\natural(F, \nu)$ holds, then $\nu$ has local uniformization on $F$.

Status: proved here, given Lemma 14.32.1, Proposition 14.29.6, Theorem 14.25.3, Lemma 14.14.6, Proposition 14.32.2 and Definition 14.30.1. The second case of part 2 has the status of Theorem 13.8.5, and the local uniformization in part 3 has the status of Lemma 14.9.4.

Lean: not in Lean.

*Proof.* (1) Lemma 14.32.1, part 3, and Proposition 14.29.6, part 3. (2) Proposition 14.29.6, parts 3 and 4, with $\Gamma^\natural = \Gamma$. (3) The value $\nu(t - \eta) \ge \lambda$ lies in $\nu(t - E^\natural)$ (Proposition 14.29.6, part 1). Theorem 14.25.3 gives the first alternative. Otherwise Lemma 14.14.6 says that $\nu(t - E^\natural)$ has no largest element. (4) By Proposition 14.32.2, $F$ is dense in $F^\natural$, which is the first claim. The set $\nu(\eta - F)$ has no upper bound in $\mathbb{R}$, so $\nu(y - \eta) = \infty$ and $y = \eta$. (5) This is the status of Definition 14.30.1. $\square$

### Remarks

**Remark 14.33.9 (what the data of the classes can say).** Definitions 14.9.1, 14.9.8 and 14.14.17 fix the residue field $k$, the rank one, the rational rank $r$, the shape of $\Gamma$, the existence of a step with the full group, and the conditions that the pair is not in $\mathcal{D}_3$ and, in part 3, not in $\mathcal{T}_5$. The three cases depend on the position of $\eta$ relative to $F$. The case (R) depends on the classes of the values $\nu(c - g^p)$, $g \in E(t)$, in $\Gamma/p\Gamma$ (Proposition 14.33.2). The case (N) depends on the dependent Artin-Schreier defect of $F$ and $h(F)$ (Corollary 14.33.6). The case (D) depends on the completion of $F$. Only the case (R) touches the value group, through $\rho$. Corollary 14.25.4 and Proposition 14.14.19, part 3, say that $E^h$ carries a defect and is not algebraically maximal in part 3. They say nothing on the defect of $h(F)$. So, as far as this section shows, the data of the classes exclude the case (R) only through $\rho = 0$. We know no way in which they exclude the cases (N) and (D). This is a statement on the known results, not a proof that such an exclusion is impossible.

**Remark 14.33.10 (the case (D): what remains).** Let $(F, \nu)$ be a pair of the classes with a move of type (D). The following is known.

- $F$ is dense in $F^\natural$, $E(t)$ is dense in $E(t, \eta)$, $c$ is a limit of $p$-th powers of elements of $E(t)$, and $\Gamma^\natural = \Gamma$ (Proposition 14.32.2). No deformation exists (Corollary 14.33.8, part 4).
- $(E^\natural, t)$ is a step with the full group of $F^\natural$, closer to $t$, or $F^\natural \in \mathcal{D}_3$, or (in part 3) $\nu$ has local uniformization on $F^\natural$ (Corollary 14.33.8).
- Local uniformization on $F$ follows from local uniformization on $F^\natural$ and $\mathrm{D}^\natural(F, \nu)$. The descent $\mathrm{D}^\natural(F, \nu)$ follows from three instances of T7$^{\mathrm{rc}}$ in the cell 5 (Theorem 14.30.8). At a fixed finite set it holds in the strong form (Par) exactly when a stable model exists (Theorem 14.30.5).
- At a regular local ring $R$, (Par) is one condition on the form $dc$ (Theorem 14.32.4). Density gives no control of it (Corollary 14.32.5 and Remark 14.32.8).
- A dense presentation of $F^\natural$ over a subfield $L \subseteq F$ gives (Par) for each finite set (Theorem 14.31.4). If $F$ is separably generated over $L$, the pair lies in $\mathcal{D}_3$ (Proposition 14.31.5). So for a pair of the classes, a dense presentation can exist only over a field $L$ over which $F$ is not separably generated. We know no such presentation.
- The only known move of type (D) is that of Theorem 14.27.4, and that pair lies in $\mathcal{D}_3$ (Remark 14.32.7).

The moves of type (D) can be repeated, as long as the next move is again of type (D). They give fields $F \subsetneq F^\natural \subsetneq F^{\natural\natural} \subsetneq \cdots$ inside $F^{1/p^\infty}$, each of degree $p$ over the previous one, with strictly increasing distances by Corollary 14.33.8, part 3. The extension $F^{1/p^\infty}/F$ is infinite, and we know no reason why such a chain should stop. So the open statement in the case (D) is: prove $\mathrm{D}^\natural(F, \nu)$ and local uniformization on $F^\natural$, or show that the case (D) does not occur for the pairs of the classes.

**Remark 14.33.11 (where part 1 of Question 14.26.18 stands).** Let $(F, \nu)$ be a pair of the classes with a dependent step of the degree $p$ and $\eta \notin F$. After this section the open list is the following.

- (R) The case occurs only if $\rho \ge 1$, and it never occurs along a chain of moves that starts at a pair with $\rho = 0$ (Corollary 14.33.3, part 1). In part 3 it is always allowed by the group. If it occurs, the ramified base change of Proposition 14.33.4 gives a dependent step of the degree $p$ with the full group of $F' = F(\delta)$, in the same part, or local uniformization on $F'$. Open: the descent along $F'/F$, and the new move of $F'$.
- (N) We know no contradiction from the case. The deformed move gives a pair $(F_1, \nu)$ of the same part with a step with the full group that is closer to $t$, or local uniformization on $F_1$ (Proposition 14.33.5). Open: the descent along $F_1/F$, which lies outside $h(F)$, and the end of the chain of Proposition 14.33.7. Section 14.35 shows that the chain ends when $\ell(h(F)) < \infty$, and that for $\rho = 0$ both the criterion of Proposition 14.33.7, part 4, and the hypothesis $\ell(h(F)) < \infty$ fail (Corollary 14.35.10, Theorem 14.35.4 and Corollary 14.35.15). The case is excluded for the pairs where $h(F)$ admits no dependent Artin-Schreier defect extension (Corollary 14.33.6).
- (D) Open as in Remark 14.33.10.

In each case the open statements are descents along extensions outside $h(F)$ and the end of a chain of moves. So part 1 of Question 14.26.18 stays open for each prime $p$. No half of Definition 14.14.17 is proved, and K3.a, K3.b, K3.c, kernel K3, kernel G, kernel P and Target T0 stay open.

### Exercises

1. Show that the group $\mathbb{Z}[1/p] + \mathbb{Z}[1/p]\sqrt 2$ is $p$-divisible, of rational rank 2, and not finitely generated. So the value group alone does not exclude $\rho = 0$ in part 2. We know no pair of part 2 with this group in the handbook.
2. In Proposition 14.33.2, show that the line in $\Gamma/p\Gamma$ spanned by the class of $\nu(c - f^p)$ does not depend on the choice of $f \in F$ with $\nu(c - f^p) \notin p\Gamma$. Hint: compare the groups $\Gamma + \mathbb{Z}\,\nu(c - f^p)/p$.
3. In part 3, in the case (R), show that there are $x_1 \in F^\natural$ and $x_2 \in E$ such that $\nu(x_1), \nu(x_2)$ is a basis of $\Gamma^\natural$, with $x_1 = e(\eta - f_0)$ for some $e \in E$. Hint: choose a basis $\varepsilon_1, \varepsilon_2$ of $\Gamma^\natural$ with $\Gamma = \mathbb{Z}\varepsilon_1 + \mathbb{Z}p\varepsilon_2$, write $\gamma_0 = u\varepsilon_1 + v\varepsilon_2$ with $p \nmid v$, and solve $py - vx = 1$.
4. In Proposition 14.33.4, show that $F' = F^\natural$ if and only if $c \in F^p(d)$.
5. In Proposition 14.33.7, show that $[E_m^h : E^h] = p^m$ and that $E_m^h \cap h(F) = E^h$ for $m = 1$.

### What this section does not prove

- It does not prove local uniformization, (Par) or $\mathrm{D}^\natural$ for any pair of the classes. Part 1 of Question 14.26.18 stays open.
- It does not decide whether the cases (D), (N) and (R) occur for the pairs of the classes. It excludes the case (R) only for $p$-divisible value groups.
- It does not give a descent along the extension $F'/F$ of Proposition 14.33.4 or along the extension $F_1/F$ of Proposition 14.33.5.
- It does not prove that the chain of Proposition 14.33.7 or the chain of moves of type (D) stops.
- It does not show that a pair of part 2 with a $p$-divisible value group exists, and it does not show that a pair of part 3 exists.
- It does not prove kernel K3, K3.a, K3.b, K3.c, any of the six halves of Definition 14.14.17, kernel G, kernel P or Target T0.
- Nothing in this section is in Lean.

### Status

- Lemma 14.33.1: elementary, given Lemma 11.2.3, Lemma 14.9.2, Theorem 14.27.4 and Examples 14.9.20 and 14.9.22.
- Proposition 14.33.2: proved here, given Lemma 14.32.1, Theorems 4.2.10 and 4.2.11, Lemma 3.45.5 and Proposition 14.29.6.
- Corollary 14.33.3: proved here, given Proposition 14.33.2, Lemma 14.33.1, Lemma 11.2.3, Corollary 14.26.11, Lemma 14.32.1, Proposition 14.33.5 and Proposition 14.29.6. The second case of part 3 has the status of Theorem 13.8.5.
- Proposition 14.33.4: proved here, given Proposition 14.33.2, Proposition 14.29.6, Lemmas 14.29.3 and 14.26.7, Theorem 14.25.3, Definition 14.26.8, Proposition 14.26.9, Theorems 4.2.10 and 4.2.11, Lemma 14.9.2 and Corollary 13.8.6. The second case of part 1 has the status of Theorem 13.8.5.
- Proposition 14.33.5: proved here, given Propositions 14.32.3 and 14.29.6, Lemmas 14.26.2, 14.14.6 and 14.9.2, Theorems 4.2.11 and 14.25.3, Lemma 3.45.5 and Corollary 13.8.6. Part 2 rests on [Kuh10b, Section 1, Lemma 2.16, Theorem 2.19 and the definition in Section 4.1].
- Corollary 14.33.6: proved here, given Propositions 14.32.2, 14.32.3, 14.33.2 and 14.33.5 and [Kuh10b, Proposition 4.2].
- Proposition 14.33.7: proved here, given Proposition 14.33.5.
- Corollary 14.33.8: proved here, given Lemma 14.32.1, Propositions 14.29.6 and 14.32.2, Theorem 14.25.3, Lemma 14.14.6 and Definition 14.30.1.
- Remarks 14.33.9 to 14.33.11: remarks. Question 14.26.18 stays open for each prime $p$.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The $p$-rank $\dim_{\mathbb{F}_p}\Gamma/p\Gamma$ is the invariant of the tame and wild parts of the cell 4 in Definition 11.1.4, and Lemma 11.2.3 gives its basic properties. The base change of Proposition 14.33.4 uses the defectless base change of Lemma 14.29.3. The deformed move of Proposition 14.33.5 is the construction in the proof of [Kuh10b, Proposition 4.3], carried over from $F$ to $h(F)$. We know no source that treats the three cases of the move of a dependent step inside a class of valued function fields.

- [Kuh10b] F.-V. Kuhlmann, A classification of Artin-Schreier defect extensions and characterizations of defectless fields, Illinois J. Math. 54 (2010), arXiv 1003.5639. Used: Section 1, the statement that an extension of degree $p$ with a unique extension of the valuation is a defect extension if and only if it is immediate, in the setting and in Proposition 14.33.5; Lemma 2.16 and the definitions of $\operatorname{dist}(z, K)$ and of $z \sim_K y$ after it, and Theorem 2.19, in Proposition 14.33.5; the definition of a dependent Artin-Schreier defect extension in Section 4.1, in Proposition 14.33.5 and Corollary 14.33.6; Proposition 4.2, in Corollary 14.33.6; Corollary 4.6, in the remark after Corollary 14.33.6.
