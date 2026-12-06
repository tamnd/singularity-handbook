---
title: "The chain, the tower and the dependent move of a wild step"
nodes: [SG0000001E]
sources: [KR23, CKR25, KK09]
status: drafted
drafted_by: writer
reviewed_by: []
---

## The chain, the tower and the dependent move of a wild step

Question 14.26.18 states what stays open in the w halves of Definition 14.14.17 after the dichotomy of Section 14.26. Part 1 of the question asks about a dependent step of the degree $p$. Part 2 asks about the chain of independent moves of Remark 14.26.14: whether its fields stay in $\mathcal{K}_3(k)$, whether it ends, and whether HD holds along it. Part 3 asks about a step of the degree $p^e$ with $e \ge 2$. This section attacks the three parts. The results are these.

1. The fields of the chain of independent moves keep the value group $\Gamma$ of $F$. So in parts 1 and 2 of K3 each of them lies in $\mathcal{K}_3(k)$, in the same part as $F$, and part 2(a) of Question 14.26.18 has a positive answer there. In part 3 a field of the chain lies in $\mathcal{K}_3(k)$, or it is in the complete case and has local uniformization by the theorem of Knaf and Kuhlmann (Proposition 14.29.1).
2. The independent move $F_1 = F(a)$ of Corollary 14.26.11 is a base change from the relative algebraic closure $E'$ of $E$ in $F$. Its degree is $[E'(a) : E']$, and $F_1/F$ is Galois if $E'(a)/E'$ is Galois. Then HD($F_1/F$) is equivalent to EqLU($F_1/F$) (Proposition 14.29.2). We found no way in which the degree $p$ or the Artin-Schreier form of the extension enters EqLU or ItIso (Remark 14.29.7).
3. A finite extension of the henselian base whose degree equals its ramification index keeps the least degree $p^e$ of the pseudo Cauchy sequence of a step (Lemma 14.29.3). Over the absolute ramification field $L^r$ of $L = E^h$, the root $a$ of a first witness of degree $p^e$ generates a tower $L^r = M_0 \subset M_1 \subset \cdots \subset M_e = L^r(a)$ of normal extensions of degree $p$. Over $M_i$ the sequence has the least degree $p^{e - i}$. So over $M_{e - 1}$ it has the degree $p$, and the dichotomy of Theorem 14.26.5 applies to the top layer (Theorem 14.29.4). If the top layer is independent, then $a$ lies in the henselian field $h(F)M_{e - 1}$ (Corollary 14.29.5).
4. A dependent step moves to $F(\eta)$, where $\eta^p \in E$ and $\eta$ is closer to $t$ than each element of $E$. If $\eta \in F$, then the step moves inside $F$. Otherwise $F(\eta)/F$ is purely inseparable of degree $p$, and $F(\eta) \cap h(F) = F$. So the descent from $F(\eta)$ to $F$ is no instance of HD. If $\Gamma$ is $p$-divisible, the moved pair is again a step with the full group (Proposition 14.29.6).

So the answer is the following. Part 2(a) of Question 14.26.18 is settled for the parts 1 and 2 of K3, and in part 3 a negative answer gives local uniformization on the field of the chain where it occurs. Parts 1, 2(b), 2(c) and 3 stay open. For part 3 the dichotomy exists for the top layer of a tower over $L^r$, but the tower leaves $h(F)$. A dependent step also leaves $h(F)$, unless its $p$-th root lies in $F$. No half of Definition 14.14.17 becomes proved, and kernel K3, kernel G, kernel P and Target T0 stay open.

### The setting

Throughout, $k$ is an algebraically closed field of characteristic $p > 0$, as in Section 14.9. We keep the notation of Section 14.26: pCs, limits, first witnesses, the least degree, $\lambda$ and the root distance $\mu(P)$ are as in Definition 14.26.1 and Lemma 14.26.3. For a pair $(F, \nu) \in \mathcal{K}_3(k)$ we read the henselizations inside an algebraic closure $\Omega_F$ of $F$ with a fixed extension of $\nu$. For a valued field $N$ we write $\Gamma_N$ for its value group. The extension $h(F)/F$ is separable and immediate (fact (a) of Section 3.45). An algebraic extension of a henselian field is henselian (Theorem 4.2.11, part 4), and the residue field of a finite extension is a finite extension of the residue field (Theorem 4.2.10).

Let $(L, \nu)$ be a henselian valued field inside an algebraically closed valued field $(\Omega, \nu)$. The absolute ramification field $L^r$ is taken inside the algebraic closure of $L$ in $\Omega$, with respect to $\nu$. Kuhlmann and Rzepka call an extension tame if each finite subextension $N_0$ has a ramification index $(\Gamma_{N_0} : \Gamma_L)$ prime to the residue characteristic, a separable residue extension, and no defect, and they recall that $L^r$ is the unique maximal tame extension of the henselian field $L$ [KR23, Section 1, the definition of a tame extension and the text after it]. If the residue field of $L$ is algebraically closed, then the residue degree of $N_0/L$ is $1$, and no defect means $[N_0 : L] = (\Gamma_{N_0} : \Gamma_L)$.

The chain of independent moves is the chain of Remark 14.26.14. We put $F_0 = F$ and $(E_0, t) = (E, t)$. As long as $(F_j, \nu) \in \mathcal{K}_3(k)$ and $(E_j, t)$ is an independent step of the degree $p$ of $(F_j, \nu)$, Corollary 14.26.11 gives a root $a_j \in h(F_j)$ of a separable first witness over $E_j^h$, and $F_{j+1} = F_j(a_j)$ and $E_{j+1} = E_j(a_j)$.

### The chain of independent moves

**Proposition 14.29.1 (the chain stays in $\mathcal{K}_3(k)$).** Let $(F, \nu) \in \mathcal{K}_3(k)$ with the value group $\Gamma$ and the rational rank $r$, and let $(E, t)$ be a step with the full group. Let $m \ge 1$, and assume that for each $j < m$ the pair $(F_j, \nu)$ lies in $\mathcal{K}_3(k)$ and $(E_j, t)$ is an independent step of the degree $p$ of it, so that $F_m$ and $E_m$ are defined.

1. $F \subseteq F_m \subseteq h(F)$, the extension $F_m/F$ is finite, $h(F_m) = h(F)$, and $(F_m, \nu)$ satisfies conditions 1 to 4 of Definition 14.9.1, with the value group $\Gamma$ and the rational rank $r$.
2. If $\Gamma$ is not finitely generated, that is, if $(F, \nu)$ lies in part 1 or part 2, then $(F_m, \nu) \in \mathcal{K}_3(k)$, it lies in the same part as $(F, \nu)$, and $(E_m, t)$ is a step with the full group of $(F_m, \nu)$.
3. If $\Gamma \cong \mathbb{Z}^2$, that is, if $(F, \nu)$ lies in part 3, then one of these holds. Either $(F_m, \nu) \in \mathcal{K}_3(k)$, it lies in part 3, and $(E_m, t)$ is a step with the full group of $(F_m, \nu)$. Or $(F_m, \nu)$ is in the complete case, and $\nu$ has local uniformization on $F_m$.

Status: proved here, given Corollary 14.26.11, Lemma 14.9.2 and Corollary 13.8.6. The second case of part 3 has the status of Theorem 13.8.5, a theorem of the literature [KK09, Theorem 1.5].

Lean: not in Lean.

*Proof.* (1) We use induction on $m$. Let $j < m$. By the hypothesis, $(F_j, \nu) \in \mathcal{K}_3(k)$ and $(E_j, t)$ is an independent step of the degree $p$ of it. Corollary 14.26.11, part 1, applied to this pair and this step, gives $F_j \subseteq F_{j+1} \subseteq h(F_j)$, $F_{j+1}/F_j$ finite, $h(F_{j+1}) = h(F_j)$, and conditions 1 to 4 for $(F_{j+1}, \nu)$ with the value group of $F_j$. For $j = 0$ this is the value group $\Gamma$ and the field $h(F)$. By induction, $h(F_j) = h(F)$ and $\Gamma_{F_j} = \Gamma$ for each $j \le m$, and $F_m/F$ is finite as a tower of finite extensions. The rational rank of $\Gamma$ is $r$.

(2) By part 1 and Lemma 14.9.2, part 3, $(F_m, \nu) \in \mathcal{K}_3(k)$. The parts 1 and 2 of K3 are described by the value group alone: part 1 has $r = 1$, and part 2 has $r = 2$ and $\Gamma$ not finitely generated (Proposition 13.11.5). The pair $(F_m, \nu)$ has the same value group as $(F, \nu)$, so it lies in the same part. Corollary 14.26.11, part 2, applied to $(F_{m-1}, \nu)$ and $(E_{m-1}, t)$, says that $(E_m, t)$ is a step with the full group of $(F_m, \nu)$, because $(F_m, \nu)$ satisfies condition 5.

(3) If $(F_m, \nu)$ satisfies condition 5 of Definition 14.9.1, then $(F_m, \nu) \in \mathcal{K}_3(k)$ by part 1. It has $\Gamma \cong \mathbb{Z}^2$, so it lies in neither part 1 nor part 2 of Proposition 13.11.5, and Lemma 14.9.2, part 2, puts it in part 3. As in part 2, $(E_m, t)$ is a step with the full group. Otherwise $(F_m, \nu)$ is in the complete case. By part 1, $F_m/k$ is a function field of transcendence degree 4, $\nu$ has rank one, its residue field is $k$ and $r = 2$. So $\nu$ lies in the cell $(2, 2)$ of $F_m$, with $\Gamma \cong \mathbb{Z}^2$, and Corollary 13.8.6, part 2, gives local uniformization on $F_m$. $\square$

So part 2(a) of Question 14.26.18 has a positive answer for the classes of K3.a$^{\mathrm{w}}$ and K3.b$^{\mathrm{w}}$. For K3.c$^{\mathrm{w}}$ the answer can be negative, as far as we know. A negative answer at $F_m$ ends the chain with local uniformization on $F_m$, and then HD($F_m/F$) gives local uniformization on $F$, by Definition 14.15.8. In all three classes the field $F_m$ may lie in $\mathcal{D}_3$. Then $\nu$ has local uniformization on $F_m$ with the status of Lemma 14.9.4, and again only HD($F_m/F$) is missing.

### The independent move as a base change

**Proposition 14.29.2 (the move as a base change).** In the setting of Corollary 14.26.11, let $E'$ be the set of the elements of $F$ that are algebraic over $E$, and let $g$ be the minimal polynomial of $a$ over $E'$.

1. The polynomial $g$ is irreducible over $F$. So $[F_1 : F] = [E'(a) : E'] = \deg g$, and $E'(a) \subseteq h(F)$.
2. If $E'(a)/E'$ is Galois, then $F_1/F$ is Galois, and the restriction to $E'(a)$ is an isomorphism of $\operatorname{Gal}(F_1/F)$ onto $\operatorname{Gal}(E'(a)/E')$. If in addition $[E'(a) : E'] = p$, then $F_1 = F(\vartheta)$ for an element $\vartheta \in E'(a)$ with $\vartheta^p - \vartheta \in E'$.
3. If $F_1/F$ is Galois, then HD($F_1/F$) holds if and only if EqLU($F_1/F$) holds.

Status: proved here, given Corollaries 14.26.11 and 14.21.9. Part 3 reduces HD($F_1/F$) to EqLU($F_1/F$), and EqLU is open.

Lean: not in Lean.

*Proof.* (1) The set $E'$ is a field, because sums, products and inverses of elements algebraic over $E$ are algebraic over $E$. The element $a$ is a root of a polynomial over $E^h$, and $E^h$ is algebraic over $E$, so $a$ is algebraic over $E$ and over $E'$. Let $f \in F[X]$ be a monic divisor of $g$. In $\Omega_F[X]$ the polynomial $g$ is a product of linear factors, and $f$ is the product of some of them. So each coefficient of $f$ is a sum of products of roots of $g$, and it is algebraic over $E'$, so over $E$. It lies in $F$, so it lies in $E'$. So $f \in E'[X]$, and $f$ divides $g$ in $E'[X]$. Since $g$ is irreducible over $E'$, $f = 1$ or $f = g$. So $g$ is irreducible over $F$, and $[F(a) : F] = \deg g = [E'(a) : E']$. The field $E'(a)$ lies in $F(a) = F_1 \subseteq h(F)$ (Corollary 14.26.11, part 1).

(2) Let $E'(a)/E'$ be Galois. Then $g$ is separable, and it splits into linear factors in $E'(a)[X] \subseteq F_1[X]$. So $F_1 = F(a)$ is a splitting field over $F$ of the separable polynomial $g$, and $F_1/F$ is Galois. Each $\sigma \in \operatorname{Gal}(F_1/F)$ fixes $E'$ and sends $a$ to a root of $g$, which lies in $E'(a)$. So $\sigma(E'(a)) = E'(a)$, and the restriction is a homomorphism of groups. It is injective, because $F_1 = F(a)$, so $\sigma$ is determined by $\sigma(a)$. Both groups have the order $[F_1 : F] = [E'(a) : E']$, by part 1. So the restriction is an isomorphism. If $[E'(a) : E'] = p$, then $E'(a)/E'$ is a Galois extension of degree $p$ in characteristic $p$, and by the theorem of Artin and Schreier $E'(a) = E'(\vartheta)$ with $\vartheta^p - \vartheta \in E'$. Then $\vartheta \in F_1$ and $a \in E'(\vartheta) \subseteq F(\vartheta)$, so $F_1 = F(\vartheta)$.

(3) The extension $F_1/F$ is finite and $F \subseteq F_1 \subseteq h(F)$ (Corollary 14.26.11, part 1). This is the setting of Section 14.21, and Corollary 14.21.9, part 2, gives the claim. $\square$

If $a \in F$, then $F_1 = F$, and the move stays inside $F$. Then $(E_1, t)$ is a step with the full group of $(F, \nu)$ itself, with a larger distance, and no descent is needed.

### A tame base change and the tower over $L^r$

**Lemma 14.29.3 (a defectless base change keeps the degree).** In the setting of Definition 14.26.1, let $p^e$ with $e \ge 1$ be the least degree of $(c_n)$ over $L$. Let $N \subseteq \Omega$ be an algebraic extension of $L$ such that $[N_0 : L] = (\Gamma_{N_0} : \Gamma_L)$ for each finite subextension $N_0$ of $N/L$.

1. The field $N$, the field $\Omega$ and $(c_n)$ satisfy the hypotheses of Definition 14.26.1, with $N$ in place of $L$. The least degree of $(c_n)$ over $N$ is $p^e$, and the value $\lambda$ does not change.
2. Each first witness $P$ of $(c_n)$ over $L$ is a first witness over $N$. It is irreducible over $N$, and for each root $a$ of $P$ the extension $N(a)/N$ is immediate of degree $p^e$.
3. Parts 1 and 2 hold for each field $N$ with $L \subseteq N \subseteq L^r$.

Status: proved here, given Lemma 14.26.2 and Theorems 4.2.10 and 4.2.11. Part 3 uses [KR23, Section 1]. For $N = L^r$ the degree and the immediacy in part 2 are also [KR23, Proposition 2.13].

Lean: not in Lean.

*Proof.* The elements $c_n$ lie in $N$, and $\Omega$ is an algebraically closed valued field of rank one that extends $N$. The field $N$ is henselian, its valuation has rank one, because it is a restriction of the valuation of $\Omega$, and it has the characteristic $p$. Its residue field is algebraic over the residue field of $L$, by Theorem 4.2.10 applied to the finite subextensions. That field is algebraically closed, so the two residue fields are equal. The value $\lambda = \sup_n\gamma_n$ depends only on $(c_n)$. The elements $c_n$ are pairwise distinct, because $\nu(c_{n'} - c_n) = \gamma_n < \infty$ for $n' > n$.

We show the key claim: for each nonzero $Q \in N[X]$ with $\deg Q < p^e$, the value $\nu(Q(c_n))$ is eventually constant. Let $N_0 \subseteq N$ be the field generated over $L$ by the coefficients of $Q$. It is a finite subextension, so $m = [N_0 : L] = (\Gamma_{N_0} : \Gamma_L)$. Choose $\theta_1, \dots, \theta_m \in N_0$ whose values represent the $m$ cosets of $\Gamma_L$ in $\Gamma_{N_0}$. Let $l_1, \dots, l_m \in L$ be not all $0$. The nonzero terms $l_j\theta_j$ have the values $\nu(l_j) + \nu(\theta_j)$, which lie in distinct cosets, so they are pairwise distinct. So $\sum_jl_j\theta_j$ has the least of these values, and it is not $0$. So the $\theta_j$ are linearly independent over $L$, and they form a basis of $N_0$ over $L$. Write $Q = \sum_j\theta_jQ_j$ with $Q_j \in L[X]$. Then $\deg Q_j \le \deg Q < p^e$. Let $Q_j \ne 0$. By the definition of the least degree, $\nu(Q_j(c_n))$ is eventually constant. The polynomial $Q_j$ has finitely many roots, and the $c_n$ are pairwise distinct, so $Q_j(c_n) \ne 0$ for each large $n$, and the constant value $\rho_j$ lies in $\Gamma_L$. For each large $n$ the nonzero terms $\theta_jQ_j(c_n)$ have the values $\nu(\theta_j) + \rho_j$, which lie in distinct cosets of $\Gamma_L$. So $\nu(Q(c_n)) = \min_j(\nu(\theta_j) + \rho_j)$ for each large $n$, and this is constant.

(1) Let $P$ be a first witness over $L$. Then $P \in N[X]$ and $\nu(P(c_n))$ is not eventually constant, so $(c_n)$ is of algebraic type over $N$. Assume that $b \in N$ is a limit of $(c_n)$. Then $\nu(c_n - b) = \gamma_n$ for each $n$ (Lemma 14.26.2, part 1), and these values increase strictly. So $X - b$ is a nonzero polynomial of degree $1 < p^e$ whose values are not eventually constant, against the key claim. So $(c_n)$ has no limit in $N$, and the hypotheses of Definition 14.26.1 hold over $N$. The least degree over $N$ is at most $\deg P = p^e$, and it is at least $p^e$ by the key claim.

(2) The polynomial $P \in N[X]$ is monic of the least degree $p^e$ over $N$, and $\nu(P(c_n))$ is not eventually constant. So it is a first witness over $N$. Lemma 14.26.2, parts 3 and 4, over $N$ gives the rest.

(3) Let $N_0$ be a finite subextension of $N/L$. It is a finite subextension of $L^r/L$, so it is tame [KR23, Section 1]. It has no defect, and its residue degree is $1$, so $[N_0 : L] = (\Gamma_{N_0} : \Gamma_L)$, as in the setting. $\square$

**Theorem 14.29.4 (the tower over the absolute ramification field).** In the setting of Definition 14.26.1, let $p^e$ with $e \ge 1$ be the least degree of $(c_n)$ over $L$, let $P$ be a first witness, and let $a$ be a root of $P$.

1. The extension $L^r(a)/L^r$ is immediate of degree $p^e$. There are fields $L^r = M_0 \subset M_1 \subset \cdots \subset M_e = L^r(a)$ such that $M_{i+1}/M_i$ is normal of degree $p$ for each $i < e$.
2. Fix such a chain, and let $0 \le i \le e - 1$. Then the hypotheses of Definition 14.26.1 hold over $M_i$, the least degree of $(c_n)$ over $M_i$ is $p^{e - i}$, and $M_i(a) = M_e$.
3. Let $\lambda < \infty$, and let $P_{e-1}$ be the minimal polynomial of $a$ over $M_{e-1}$. Then $(c_n)$ has the degree $p$ over $M_{e-1}$, and $P_{e-1}$ is a first witness of it. Exactly one of these holds. Either $M_e/M_{e-1}$ is purely inseparable, $P_{e-1} = X^p - b$ with $b \in M_{e-1}$, and $(c_n)$ is dependent over $M_{e-1}$. Or $M_e/M_{e-1}$ is an Artin-Schreier defect extension, $P_{e-1}$ is separable, and $(c_n)$ is dependent over $M_{e-1}$ if and only if $\mu(P_{e-1}) > \lambda$. If $P$ is separable, the second case holds.

Status: proved here, given Lemma 14.29.3, Lemma 14.26.2, Theorem 14.26.5, Theorem 4.2.11 and [KR23, Lemma 2.14].

Lean: not in Lean.

*Proof.* (1) By Lemma 14.29.3, parts 2 and 3, $L^r(a)/L^r$ is immediate of degree $p^e$. The residue field of $L$ has the characteristic $p$, so by [KR23, Lemma 2.14] the finite extension $L^r(a)$ of $L^r$ is a tower of normal extensions of degree $p$. Its degree is $p^e$, so the tower has $e$ steps.

(2) The field $M_i$ is algebraic over $L^r$, so it is henselian. Its valuation has rank one. Its residue field lies between those of $L^r$ and of $M_e$, which are equal, because $M_e/L^r$ is immediate, and the residue field of $L^r$ is that of $L$ (Lemma 14.29.3, part 1). So it is algebraically closed. The algebraic closure of $M_i$ in $\Omega$ is that of $L$. The polynomial $P$ lies in $M_i[X]$, and $\nu(P(c_n))$ is not eventually constant, so $(c_n)$ is of algebraic type over $M_i$. By Lemma 14.29.3, part 1, and Lemma 14.26.2, part 5, over $L^r$, each limit $y$ of $(c_n)$ in the algebraic closure satisfies $[L^r(y) : L^r] \ge p^e$. A limit $y \in M_i$ would give $[L^r(y) : L^r] \le [M_i : L^r] = p^i < p^e$. So $(c_n)$ has no limit in $M_i$, and the hypotheses of Definition 14.26.1 hold over $M_i$. Let $d_i$ be the least degree over $M_i$. By Lemma 14.26.2, part 5, over $M_i$, there is a limit $y$ with $[M_i(y) : M_i] = d_i$. Then

$$p^e \le [L^r(y) : L^r] \le [M_i(y) : L^r] = p^id_i,$$

so $d_i \ge p^{e - i}$. The root $a$ is a limit (Lemma 14.26.2, part 3), and $[M_i(a) : M_i] \le [M_e : M_i] = p^{e - i}$. So $d_i \le p^{e - i}$. So $d_i = p^{e - i}$, and $[M_i(a) : M_i] = [M_e : M_i]$, which gives $M_i(a) = M_e$.

(3) By part 2 with $i = e - 1$, the least degree over $M_{e-1}$ is $p$. The value $\lambda$ is finite, so $(c_n)$ has the degree $p$ over $M_{e-1}$. The polynomial $P_{e-1}$ is monic of degree $p$, and its root $a$ is a limit, so its values are not eventually constant (Lemma 14.26.2, part 5, over $M_{e-1}$). So it is a first witness over $M_{e-1}$. Let $a$ be inseparable over $M_{e-1}$. Then $P_{e-1}$ is not separable, so by Lemma 14.26.2, part 7, it is $X^p - b$ with $b \in M_{e-1} \setminus M_{e-1}^p$. Then $M_e = M_{e-1}(a)$ is purely inseparable over $M_{e-1}$, and $(c_n)$ is dependent over $M_{e-1}$, by the same part. Let $a$ be separable over $M_{e-1}$. Then $M_e/M_{e-1}$ is normal and separable of degree $p$, so it is Galois, and by the theorem of Artin and Schreier it is an Artin-Schreier extension. By Lemma 14.26.2, part 4, over $M_{e-1}$ it is immediate of degree $p > 1$, so it is a defect extension. By Theorem 14.26.5 over $M_{e-1}$, with the separable first witness $P_{e-1}$, the pCs is dependent over $M_{e-1}$ if and only if $\mu(P_{e-1}) > \lambda$. The two cases exclude each other, because $a$ is either separable or inseparable over $M_{e-1}$. If $P$ is separable, then $a$ is separable over $L$, so over $M_{e-1}$. $\square$

For $e = 1$ we have $M_0 = L^r$ and $M_1 = L^r(a)$, and part 3 is Proposition 14.26.6, part 2. For $e \ge 2$ the theorem gives a dichotomy for the top layer $M_e/M_{e-1}$ of each chain. We do not know whether the kind of the top layer depends on the choice of the chain.

**Corollary 14.29.5 (the top layer of a step).** Let $(F, \nu) \in \mathcal{K}_3(k)$, and let $(E, t)$ be a step with the full group of algebraic type, with the degree $p^e$ of Lemma 14.26.7, part 3, where $e \ge 1$. Let $(c_n)$, $L = E^h$ and $\Omega = \Omega_F$ be as in Lemma 14.26.7, let $P$ be a first witness over $L$ with a root $a$, and let $M_0 \subset \cdots \subset M_e$ be a chain as in Theorem 14.29.4. Let $H = h(F)M_{e-1}$ be the compositum inside $\Omega_F$.

1. The field $H$ is henselian, its residue field is $k$, and it contains $M_{e-1}$ and $t$. The pCs $(c_n)$ has the degree $p$ over $M_{e-1}$.
2. If $(c_n)$ is independent over $M_{e-1}$, then $a \in H$, so $L^r(a) \subseteq H$.
3. If $(c_n)$ is dependent over $M_{e-1}$, then there is $\eta \in \Omega_F$ with $\eta^p \in M_{e-1}$ and $\nu(t - \eta) \ge \lambda$.

Status: proved here, given Theorem 14.29.4, Lemmas 14.26.2, 14.26.4 and 14.26.7, Theorem 14.26.5 and Theorems 4.2.10 and 4.2.11.

Lean: not in Lean.

*Proof.* (1) The field $M_{e-1}$ is algebraic over $E$, so $H$ is algebraic over $h(F)$, and it is henselian. Its residue field is algebraic over $k$, by Theorem 4.2.10 applied to the finite subextensions, so it is $k$. It contains $M_{e-1}$, and it contains $t \in F$. By Lemma 14.26.7, part 1, $\lambda < \infty$, so Theorem 14.29.4, part 3, applies.

(2) Let $(c_n)$ be independent over $M_{e-1}$. By Theorem 14.29.4, part 3, the second case holds, so $P_{e-1}$ is a separable first witness over $M_{e-1}$ and $M_e/M_{e-1}$ is Galois. By Theorem 14.26.5, $\mu(P_{e-1}) = \lambda$. The element $t$ is a limit of $(c_n)$ (Lemma 14.26.7, part 1). Lemma 14.26.4, applied over $M_{e-1}$ with the henselian field $H$, gives a root $a'$ of $P_{e-1}$ in $H$. The extension $M_e/M_{e-1}$ is normal and contains the root $a$ of the irreducible polynomial $P_{e-1}$, so $a' \in M_e$, and $M_{e-1}(a') = M_e$, because both have the degree $p$ over $M_{e-1}$. So $a \in M_e = M_{e-1}(a') \subseteq H$, and $L^r(a) = M_e \subseteq H$.

(3) This is the definition of a dependent pCs over $M_{e-1}$, together with Lemma 14.26.2, part 2, for the limits $t$ and $\eta$. $\square$

For $e = 1$, part 2 gives $a \in h(F)L^r$, and Theorem 14.26.10, part 1, gives the stronger $a \in h(F)$. For $e \ge 2$ the field $H$ is algebraic over $h(F)$, but we do not know whether $a$ lies in $h(F)$, and we know no analogue of the chain of Remark 14.26.14 for $e \ge 2$.

### The move of a dependent step

**Proposition 14.29.6 (the move of a dependent step).** Let $(F, \nu) \in \mathcal{K}_3(k)$ with the value group $\Gamma$, let $(E, t)$ be a dependent step of the degree $p$, and let $\lambda = \sup\nu(t - E)$. Let $c \in E$ with $\nu(t^p - c) \ge p\lambda$ (Proposition 14.26.9), let $\eta \in \Omega_F$ with $\eta^p = c$, and put $E^\natural = E(\eta)$ and $F^\natural = F(\eta)$.

1. The element $\eta$ is a limit of each pCs $(c_n)$ of Lemma 14.26.7, $\nu(t - \eta) \ge \lambda$, and $\eta \notin E^h$. The extension $E^h(\eta)/E^h$ is immediate and purely inseparable of degree $p$, and $\Gamma_{E^\natural} = \Gamma$. Each value of $\nu(t - E)$ is less than $\lambda$, and $\nu(t - E^\natural)$ contains the value $\nu(t - \eta) \ge \lambda$.
2. Either $\eta \in F$, or $\eta \notin h(F)$. If $\eta \in F$, then $F^\natural = F$, and $(E^\natural, t)$ is a step with the full group of $(F, \nu)$.
3. Let $\eta \notin F$. Then $F^\natural/F$ is purely inseparable of degree $p$, $F^\natural \cap h(F) = F$, and $\Gamma \subseteq \Gamma_{F^\natural} \subseteq \frac{1}{p}\Gamma$. The pair $(F^\natural, \nu)$ satisfies conditions 1 to 4 of Definition 14.9.1, with the residue field $k$ and the rational rank of $\Gamma$. If $\Gamma$ is not finitely generated, then $(F^\natural, \nu) \in \mathcal{K}_3(k)$, in the same part as $(F, \nu)$. If $\Gamma \cong \mathbb{Z}^2$, then $(F^\natural, \nu) \in \mathcal{K}_3(k)$ in part 3, or $\nu$ has local uniformization on $F^\natural$.
4. Let $\eta \notin F$ and $(F^\natural, \nu) \in \mathcal{K}_3(k)$. Then $(E^\natural, t)$ is a step with the full group of $(F^\natural, \nu)$ if and only if $\Gamma_{F^\natural} = \Gamma$. This holds if $\Gamma$ is $p$-divisible.

Status: proved here, given Proposition 14.26.9, Lemmas 14.26.2, 14.26.7, 14.14.6 and 14.9.2, Corollary 13.8.6, Theorem 4.2.11 and fact (a) of Section 3.45. The second case of part 3 has the status of Theorem 13.8.5.

Lean: not in Lean.

*Proof.* (1) In characteristic $p$, $(t - \eta)^p = t^p - c$, so $\nu(t - \eta) \ge \lambda$, and $\eta$ is a limit by Lemma 14.26.7, part 2. The pCs has no limit in $E^h$ (Lemma 14.26.7, part 1), so $\eta \notin E^h$. The polynomial $X^p - c \in E^h[X]$ is monic of the least degree $p$, and its root $\eta$ is a limit. So its values are not eventually constant (Lemma 14.26.2, part 5), and it is a first witness. By Lemma 14.26.2, parts 3 and 4, it is irreducible over $E^h$, and $E^h(\eta)/E^h$ is immediate of degree $p$. It is purely inseparable, because $\eta^p \in E^h$. The field $E^h(\eta)$ is henselian and contains $E^\natural$, and the henselization of $E^\natural$ contains $E^h$ and $\eta$. So the henselization of $E^\natural$ is $E^h(\eta)$, and $\Gamma_{E^\natural} = \Gamma_{E^h(\eta)} = \Gamma_{E^h} = \Gamma_E = \Gamma$. By Lemma 14.14.6, $\nu(t - E)$ has no largest element, and its supremum is $\lambda$, so each of its values is less than $\lambda$. The value $\nu(t - \eta)$ lies in $\nu(t - E^\natural)$.

(2) Let $\eta \in h(F)$. The extension $h(F)/F$ is separable, so $\eta$ is separable over $F$. It is also purely inseparable over $F$, because $\eta^p = c \in F$. So $\eta \in F$. Let $\eta \in F$. Then $F^\natural = F$ and $k \subseteq E^\natural \subseteq F$. The field $E^\natural$ is algebraic over $E$, so $\operatorname{trdeg}_kE^\natural = 3$ and $t$ is transcendental over $E^\natural$. The field $h(E^\natural(t))$ contains $E(t)$, so it contains $h(E(t)) \supseteq F$. With $\Gamma_{E^\natural} = \Gamma$ from part 1, Definition 14.14.3 holds for $(E^\natural, t)$.

(3) In characteristic $p$ we have $X^p - c = (X - \eta)^p$ in $\Omega_F[X]$. A monic divisor of degree $j$ with $0 < j < p$ in $F[X]$ is $(X - \eta)^j$, and its coefficient of $X^{j-1}$ is $-j\eta$ with $j \ne 0$ in $F$. This would give $\eta \in F$. So $X^p - c$ is irreducible over $F$, and $[F^\natural : F] = p$. Each $z \in F^\natural$ has the form $\sum_{i < p}f_i\eta^i$ with $f_i \in F$, so $z^p = \sum_if_i^pc^i \in F$. So $F^\natural/F$ is purely inseparable. An element of $h(F)$ that is purely inseparable over $F$ lies in $F$, as in part 2, so $F^\natural \cap h(F) = F$. For $z \ne 0$ in $F^\natural$ we get $p\nu(z) = \nu(z^p) \in \Gamma$, so $\Gamma_{F^\natural} \subseteq \frac{1}{p}\Gamma$. The field $F^\natural$ is finitely generated over $k$ of transcendence degree 4. Its valuation has rank one, because $\Gamma_{F^\natural}$ is a nonzero subgroup of $\mathbb{R}$. Let $z \in F^\natural$ with $\nu(z) = 0$. The residue of $z^p \in F$ lies in $k$, and it is the $p$-th power of the residue of $z$. Since $k$ is perfect, the residue of $z$ lies in $k$. So the residue field is $k$. The groups $\Gamma \subseteq \Gamma_{F^\natural} \subseteq \frac{1}{p}\Gamma$ have the same rational rank $r$. So conditions 1 to 4 hold. The map $x \mapsto px$ is an isomorphism of $\Gamma_{F^\natural}$ onto the subgroup $p\Gamma_{F^\natural}$ of $\Gamma$. If $\Gamma$ is finitely generated, then so is its subgroup $p\Gamma_{F^\natural}$, and so is $\Gamma_{F^\natural}$. If $\Gamma_{F^\natural}$ is finitely generated, then so is its subgroup $\Gamma$. If $\Gamma$ is not finitely generated, then neither is $\Gamma_{F^\natural}$, and Lemma 14.9.2, part 3, gives $(F^\natural, \nu) \in \mathcal{K}_3(k)$. Its part is fixed by $r$ and by the fact that the group is not finitely generated, so it is the part of $(F, \nu)$. If $\Gamma \cong \mathbb{Z}^2$, then $\Gamma_{F^\natural}$ is a finitely generated torsion free group of rational rank 2, so $\Gamma_{F^\natural} \cong \mathbb{Z}^2$. As in the proof of Proposition 14.29.1, part 3, either condition 5 holds and the pair lies in part 3, or Corollary 13.8.6, part 2, gives local uniformization on $F^\natural$.

(4) As in part 2, $k \subseteq E^\natural \subseteq F^\natural$, $\operatorname{trdeg}_kE^\natural = 3$, $t$ is transcendental over $E^\natural$, and $F^\natural = F(\eta) \subseteq h(E^\natural(t))$, because $F \subseteq h(E(t)) \subseteq h(E^\natural(t))$ and $\eta \in E^\natural$. By part 1, $\Gamma_{E^\natural} = \Gamma$. So Definition 14.14.3 holds for $(E^\natural, t)$ if and only if $\Gamma_{F^\natural} = \Gamma$. If $\Gamma$ is $p$-divisible, then $\frac{1}{p}\Gamma = \Gamma$, and part 3 gives $\Gamma_{F^\natural} = \Gamma$. A $p$-divisible nonzero subgroup of $\mathbb{R}$ is not finitely generated, so $(F^\natural, \nu) \in \mathcal{K}_3(k)$ by part 3. $\square$

So a dependent step also moves closer to $t$. If $\eta \in F$, the move stays inside $F$ and needs no descent. If $\eta \notin F$, the field $F^\natural$ lies outside $h(F)$, and local uniformization on $F^\natural$ gives it on $F$ only through a descent along the purely inseparable extension $F^\natural/F$ of degree $p$. HD covers only fields inside $h(F)$, so it does not give this descent, and no result before Section 14.30 gives it. Section 14.30 studies this descent. The element $c$ need not lie in $k$, so this descent is not a constant field extension either.

### Remarks

**Remark 14.29.7 (HD for the independent move).** Proposition 14.29.2 gives the shape of $F_1/F$: a base change of $E'(a)/E'$, and an Artin-Schreier extension of degree $p$ when $E'(a)/E'$ is Galois of degree $p$. The statements Iso, ItIso and EqLU of Sections 14.15, 14.21 and 14.22, which we use to reach HD, are statements on the affine models of $\nu$ and of its extension to $F_1$. For a Galois extension inside $h(F)$ the group acts on the centers with trivial stabilizers, for each order of the group (Lemma 14.22.1). We found no place in the proofs of Sections 14.21 and 14.22 where the degree $p$, an Artin-Schreier generator or its conductor could enter. So the shape of $F_1/F$ does not give HD($F_1/F$) by itself, and part 2(c) of Question 14.26.18 is HD for a special finite extension inside $h(F)$. We do not know whether $E'(a)/E'$ is Galois. A base change cannot make it Galois inside $h(F)$. Indeed, by [KR23, Lemma 2.14, last claim] there is a finite tame extension $N$ of $E^h$ such that $N(a)/N$ is a tower of normal extensions of degree $p$. The field $N$ lies in $L^r$ for $L = E^h$, so $[N(a) : N] = p$ by Lemma 14.29.3. The root $a$ is separable over $E^h$, by Theorem 14.26.10, so $N(a)/N$ is normal and separable of degree $p$, and it is Galois. But a tame extension $N$ of $E^h$ inside $h(F)$ has $\Gamma \subseteq \Gamma_N \subseteq \Gamma_{h(F)} = \Gamma$ and the residue field $k$, and it has no defect, so $N = E^h$. So the base change leaves $h(F)$ unless $E^h(a)/E^h$ is Galois already.

Status: a remark. Its claims on $N$ are proved in the remark, given [KR23, Section 1 and Lemma 2.14] and Lemma 14.29.3.

Lean: not in Lean.

**Remark 14.29.8 (the lower layers and the fields inside $E^h(a)$).** Theorem 14.29.4 divides only the top layer of a chain. Over $M_i$ with $i < e - 1$ the pCs has the least degree $p^{e - i} \ge p^2$, so Definition 14.26.1 does not classify the layer $M_{i+1}/M_i$ through $(c_n)$. A classification of the lower layers would need other pseudo Cauchy sequences, and we did not find one attached to the step. Inside $E^h$, with no base change, a tower of fields of degree $p$ between $E^h$ and $E^h(a)$ need not exist for reasons of field theory alone. For example, let $K'/K$ be a Galois extension with the alternating group $A_4$, and let $K_1$ be the fixed field of a subgroup of order $3$. Then $[K_1 : K] = 4 = 2^2$, and there is no field strictly between $K$ and $K_1$, because $A_4$ has no subgroup of order $6$. We did not check whether such an extension can be generated over $E^h$ by the root of a first witness. So part 3 of Question 14.26.18 has no answer inside $E^h$, and the answer of Theorem 14.29.4 needs the passage to $L^r$, which leaves $h(F)$ for $e \ge 2$ as far as we know.

Status: a remark. The example is elementary group theory.

Lean: not in Lean.

**Remark 14.29.9 (the literature on the two kinds of defect).** We read three sources for part 1 of Question 14.26.18.

1. Kuhlmann and Rzepka write that, after work of Temkin and of Kuhlmann, dependent defect "appears to be more harmful" to local uniformization and to the model theory of valued fields than independent defect [KR23, Section 1]. They give no theorem of local uniformization.
2. In the proof of [KR23, Proposition 3.9], a dependent Artin-Schreier defect extension with the generator $\vartheta$ gives an element $c$ of the base and a root $\eta$ of $X^p - ((\vartheta - c)^p - (\vartheta - c))$ with $\vartheta - c \sim_K \eta$, in their notation. In [KR23, Section 3.3] a dependent Artin-Schreier defect extension is defined through such an $\eta$ that generates an immediate purely inseparable extension of degree $p$. Proposition 14.29.6 is the same move for a step: the $p$-th root $\eta$ of an element of $E$ is a limit of the step, and it generates an immediate purely inseparable extension of $E^h$.
3. Cutkosky, Kuhlmann and Rzepka show for a Galois defect extension $L/K$ of prime degree $p$ (with the $p$-th roots of unity in $K$ if $K$ has the characteristic $0$) that the defect is independent if and only if the module of Kähler differentials $\Omega_{\mathcal{O}_L|\mathcal{O}_K}$ of the valuation rings is $0$, and if and only if the ramification ideal $I$ satisfies $I^p = I$ [CKR25, Theorem 1.4]. These are statements on the valuation rings, which are not essentially of finite type over $k$. We found no way to turn them into a regular model of finite type, so they give no local uniformization and no HD.

So we found no theorem in these sources that proves local uniformization for a pair with a dependent or an independent step. This agrees with Remark 14.26.16.

Status: a remark. It adds no claim beyond the cited results.

Lean: not in Lean.

**Remark 14.29.10 (where Question 14.26.18 stands).** Part 1: a dependent step moves to $(E^\natural, t)$, closer to $t$ (Proposition 14.29.6). If $\eta \in F$, the move stays inside $F$. Otherwise the move leaves $h(F)$, and three questions stay open: whether $\Gamma_{F^\natural} = \Gamma$ when $\Gamma$ is not $p$-divisible, whether the moves of both kinds end with a step of transcendental type, and the descent along $F^\natural/F$, which Section 14.30 studies (Remark 14.30.13). Part 2(a): yes for K3.a$^{\mathrm{w}}$ and K3.b$^{\mathrm{w}}$, and for K3.c$^{\mathrm{w}}$ a negative answer gives local uniformization on the field where it occurs (Proposition 14.29.1). Part 2(b): open, with no new result. Part 2(c): open; for a Galois move it is EqLU($F_m/F$) (Proposition 14.29.2, and Corollary 14.21.9 for $F_m/F$ in general). Part 3: the top layer of a tower over $L^r$ is dependent or independent, and an independent top layer puts $a$ into $h(F)M_{e-1}$ (Theorem 14.29.4, Corollary 14.29.5). We do not know whether this gives local uniformization on $F$, because $M_{e-1}$ is not known to lie in a finite extension of $F$ inside $h(F)$. So no half of Definition 14.14.17 is proved, and K3.a, K3.b, K3.c, kernel K3, kernel G, kernel P and Target T0 stay open.

Status: a remark.

Lean: not in Lean.

### Exercises

1. In Lemma 14.29.3, let $N = L(a)$ for a root $a$ of a first witness. Show that the hypothesis on $N$ fails, and that $(c_n)$ has a limit in $N$.
2. Show that for $e = 1$ Theorem 14.29.4 is Proposition 14.26.6, part 2.
3. In Proposition 14.29.2, show that $F$ and $E'(a)$ are linearly disjoint over $E'$.
4. Show that each finite tame extension of $E^h$ inside $h(F)$ is $E^h$, as in Remark 14.29.7.

### What this section does not prove

- It does not prove local uniformization for a pair with a dependent step, an independent step or a step of the degree $p^e$ with $e \ge 2$.
- It does not prove that the chain of Remark 14.26.14 ends, and it does not prove HD($F_m/F$) or EqLU($F_m/F$).
- It does not prove that $E'(a)/E'$ of Proposition 14.29.2 is Galois.
- It does not decide whether $\eta \in F$ in Proposition 14.29.6, or whether $\Gamma_{F^\natural} = \Gamma$ when $\Gamma$ is not $p$-divisible, and it gives no descent along $F^\natural/F$ (see Section 14.30).
- It does not decide whether the kind of the top layer in Theorem 14.29.4 depends on the chain, and it does not classify the lower layers.
- It does not prove kernel K3, K3.a, K3.b, K3.c, any of the six statements of Definition 14.14.17, kernel G, kernel P or Target T0.
- Nothing in this section is in Lean.

### Status

- Proposition 14.29.1: proved here, given Corollary 14.26.11, Lemma 14.9.2 and Corollary 13.8.6. The second case of part 3 has the status of Theorem 13.8.5 [KK09, Theorem 1.5].
- Proposition 14.29.2: proved here, given Corollaries 14.26.11 and 14.21.9. EqLU is open.
- Lemma 14.29.3: proved here, given Lemma 14.26.2 and Theorems 4.2.10 and 4.2.11. Part 3 uses [KR23, Section 1].
- Theorem 14.29.4: proved here, given Lemma 14.29.3, Lemma 14.26.2, Theorem 14.26.5, Theorem 4.2.11 and [KR23, Lemma 2.14].
- Corollary 14.29.5: proved here, given Theorem 14.29.4 and the results of Section 14.26 cited in the proof.
- Proposition 14.29.6: proved here, given Proposition 14.26.9, Lemmas 14.26.2, 14.26.7, 14.14.6 and 14.9.2, Corollary 13.8.6 and fact (a) of Section 3.45. The second case of part 3 has the status of Theorem 13.8.5.
- Remarks 14.29.7 to 14.29.10: remarks. Question 14.26.18 stays open for each prime $p$, with part 2(a) answered for K3.a$^{\mathrm{w}}$ and K3.b$^{\mathrm{w}}$.
- An outside expert has not read this section. Nothing is in Lean.

### Notes and references

The passage to the absolute ramification field and the tower of normal extensions of degree $p$ follow [KR23, Section 2]. Lemma 14.29.3 proves the part of [KR23, Proposition 2.13] that we need with a valuation basis, so that it applies to each defectless extension with a trivial residue extension. The move of a dependent step is the construction in the proof of [KR23, Proposition 3.9], read for the limits of a step.

- [KR23] F.-V. Kuhlmann and A. Rzepka, The valuation theory of deeply ramified fields and its connection with defect extensions, Trans. Amer. Math. Soc. 376 (2023), arXiv 1811.04396. Used: the definition of a tame extension in Section 1 and the text after it (the absolute ramification field is the unique maximal tame extension of a henselian field), in the setting, Lemma 14.29.3 and Remark 14.29.7; Lemma 2.14, in Theorem 14.29.4 and Remark 14.29.7; Proposition 2.13, for comparison, in Lemma 14.29.3; Section 1, Section 3.3 and Proposition 3.9 with its proof, for comparison, in Remark 14.29.9.
- [CKR25] S. D. Cutkosky, F.-V. Kuhlmann and A. Rzepka, On the computation of Kähler differentials and characterizations of Galois extensions with independent defect, Math. Nachr. 298 (2025), no. 5, 1549-1577, arXiv 2305.10022. Used: Theorem 1.4, for comparison, in Remark 14.29.9.
- [KK09] H. Knaf and F.-V. Kuhlmann, Every place admits local uniformization in a finite extension of the function field, Adv. Math. 221 (2009), 428-453, arXiv math/0702856. Used: Theorem 1.5, through Theorem 13.8.5 and Corollary 13.8.6, in Propositions 14.29.1 and 14.29.6.
