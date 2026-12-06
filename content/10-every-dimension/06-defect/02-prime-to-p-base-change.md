---
title: "Prime to p base change"
nodes: [SG00000010]
sources: [KR23]
status: drafted
drafted_by: writer
reviewed_by: []
---
## Prime to p base change

This section shows that a base change of degree prime to $p$ does not change a pCs of degree $p$: the degree, the distance, the first witnesses and the kind (dependent or independent) stay the same (Theorem 6.2.3). The tool is the normalized trace, which maps a limit in the larger field to a limit in the smaller field. As corollaries, the passage to the absolute ramification field and to its intermediate fields keeps the kind (Corollary 6.2.4), a step keeps its letter under a prime to $p$ change of the base (Corollary 6.2.5), and an alteration of degree prime to $p$ of the function field can be read at a place of local degree prime to $p$ (Corollary 6.2.6). So alterations of degree prime to $p$ do not remove a step of degree $p$ and do not turn a dependent step into an independent one. Any reduction of the defect must use an extension of degree divisible by $p$. Section 6.3 uses purely inseparable extensions.

### Setting

We keep the Setting of Section 6.1. In Lemmas 6.2.1 and 6.2.2 the field $K$ is a henselian valued field of rank one and of characteristic $p$, inside an algebraically closed valued field $(\Omega, \nu)$ of rank one; we do not assume that the residue field is algebraically closed. In Theorem 6.2.3 we use the setting of Volume 9, Definition 14.26.1: $(L, \nu)$ is henselian of rank one and of characteristic $p$ with an algebraically closed residue field, $(\Omega, \nu)$ is an algebraically closed valued field of rank one that extends it, and $(c_n)$ is a pCs in $L$ of degree $p$, with $\gamma_n = \nu(c_{n+1} - c_n)$ and $\lambda = \sup_n\gamma_n < \infty$. For a subfield $K \subseteq \Omega$ we write $K^{1/p} = \{x \in \Omega : x^p \in K\}$.

We use one elementary fact on a pCs many times. Let $(c_n)$ be a pCs in $\Omega$, so that $\gamma_n$ is strictly increasing, and let $x \in \Omega$ with $\nu(x - c_n) \ge \gamma_n$ for each $n$. Then $\nu(x - c_{n+1}) \ge \gamma_{n+1} > \gamma_n = \nu(c_{n+1} - c_n)$, so $\nu(x - c_n) = \gamma_n$ for each $n$, and $x$ is a limit of $(c_n)$. We call this fact (L).

### The normalized trace

**Lemma 6.2.1 (the normalized trace).** Let $K \subseteq K' \subseteq \Omega$ with $K$ henselian and $n = [K' : K]$ finite and not divisible by $p$. Then:

1. $K'/K$ is separable.
2. The map $\tau = n^{-1}\operatorname{Tr}_{K'/K} : K' \to K$ is $K$-linear, and $\tau(c) = c$ for each $c \in K$.
3. $\nu(\tau(z)) \ge \nu(z)$ for each $z \in K'$.

Status: proved here, given Volume 9, Theorem 4.2.11, part 4.

Lean: part 3 is the statement `Singularity.General.G6Defect.NormalizedTraceValuationLe`.

*Proof.* (1) The inseparable degree of $K'/K$ is a power of $p$ that divides $n$, so it is $1$.

(2) The trace is $K$-linear. Since $p \nmid n$, the integer $n$ is a unit in $K$. For $c \in K$ we have $\operatorname{Tr}_{K'/K}(c) = nc$, so $\tau(c) = c$.

(3) Let $\sigma_1, \dots, \sigma_n$ be the $K$-embeddings of $K'$ into $\Omega$. By part 1 there are $n$ of them, and $\operatorname{Tr}_{K'/K}(z) = \sum_i\sigma_i(z)$. For each $i$, $\nu \circ \sigma_i$ is a valuation of $K'$ that extends $\nu|_K$. The field $K$ is henselian, so $\nu|_K$ has a unique extension to the algebraic extension $K'$ (Volume 9, Theorem 4.2.11, part 4). So $\nu(\sigma_i(z)) = \nu(z)$, and $\nu(\operatorname{Tr}_{K'/K}(z)) \ge \min_i\nu(\sigma_i(z)) = \nu(z)$. The element $n$ is a nonzero element of the prime field, so $\nu(n^{-1}) = 0$. $\square$

**Lemma 6.2.2 (no new limit).** In the setting of Lemma 6.2.1, let $(c_n)$ be a pCs in $K$, and let $b \in K'$ be a limit of $(c_n)$. Then $\tau(b) \in K$ is a limit of $(c_n)$.

Status: proved here, elementary given Lemma 6.2.1.

Lean: `Singularity.General.G6Defect.not_hasLimitIn_of_retraction` proves the abstract form, for each map $K' \to K$ that fixes $K$, is additive on $K'$ and does not lower values. `hasValuationRetraction_of_normalizedTrace` shows that the normalized trace is such a map, given Lemma 6.2.1, part 3, as a hypothesis.

*Proof.* For each $n$, $\tau(b) - c_n = \tau(b - c_n)$ by Lemma 6.2.1, part 2, so $\nu(\tau(b) - c_n) \ge \nu(b - c_n) = \gamma_n$ by part 3. By fact (L), $\tau(b)$ is a limit. $\square$

### Theorem A

**Theorem 6.2.3 (prime to $p$ base change keeps the kind).** In the setting of Volume 9, Definition 14.26.1, let $(c_n)$ be a pCs of degree $p$ in $L$, and let $L \subseteq L' \subseteq \Omega$ with $n = [L' : L]$ finite and not divisible by $p$. Then:

1. $L'$ is henselian of rank one with an algebraically closed residue field, and $(c_n)$ is a pCs in $L'$ of algebraic type with no limit in $L'$, of degree $p$, with the same $\lambda$. Each first witness of $(c_n)$ over $L$ is a first witness over $L'$.
2. $(c_n)$ is dependent over $L'$ if and only if it is dependent over $L$.
3. Let $t \in \Omega$ be a limit of $(c_n)$. For each $z \in L'$ there is $n_0$ with $\nu(t - z) < \gamma_{n_0}$. So $\sup\nu(t - L') = \sup\nu(t - L) = \lambda$, and $\nu(t - L')$ has no largest element.

Status: proved here, given Lemmas 6.2.1 and 6.2.2 and Volume 9, Theorems 4.2.10, 4.2.11 and 14.25.1. It is Theorem A of the plan of target G6.

Lean: the full statement is `Singularity.General.G6Defect.PrimeToPKeepsKind`, not proved in Lean. The claim of part 1 that there is no limit in $L'$ is `pseudoCauchy_noLimit_of_coprime_degree`, and part 2 is `isDependent_iff_of_coprime_degree`. Both are proved in Lean given Lemma 6.2.1, part 3 (`NormalizedTraceValuationLe`), as a hypothesis; part 2 takes in addition the henselian property of $L^{1/p}$ and the condition $p \nmid [L'^{1/p} : L^{1/p}]$ as hypotheses, which the proof below shows on paper.

*Proof.* (1) The field $L'$ is algebraic over the henselian field $L$, so it is henselian with the unique extension of $\nu$ (Volume 9, Theorem 4.2.11, part 4), and it has rank one. Its residue field is a finite extension of the residue field of $L$ (Volume 9, Theorem 4.2.10), which is algebraically closed, so the two residue fields are equal. If $b \in L'$ were a limit of $(c_n)$, then $\tau(b) \in L$ would be a limit by Lemma 6.2.2, against the hypothesis. A first witness $P$ over $L$ lies in $L'[X]$, and $\nu(P(c_n))$ is not eventually constant, so $(c_n)$ is of algebraic type over $L'$, and the least degree $d'$ of a witness over $L'$ satisfies $d' \le p$. Volume 9, Theorem 14.25.1, applied over $L'$, gives $d' = p^{e'}$ with $e' \ge 1$. So $d' = p$, and $P$ is a first witness over $L'$. The numbers $\gamma_n$ and $\lambda$ depend only on the sequence.

(2) If $(c_n)$ is dependent over $L$, there is a limit $\eta \in \Omega$ with $\eta^p \in L \subseteq L'$, so it is dependent over $L'$. Conversely, let $\eta' \in \Omega$ be a limit with $\eta'^p \in L'$. The map $x \mapsto x^p$ is an isomorphism of fields from $L'^{1/p}$ onto $L'$, and it maps $L^{1/p}$ onto $L$. So $[L'^{1/p} : L^{1/p}] = [L' : L] = n$. The field $L^{1/p}$ is algebraic over $L$, so it is henselian (Volume 9, Theorem 4.2.11, part 4). The sequence $(c_n)$ lies in $L \subseteq L^{1/p}$, and $\eta' \in L'^{1/p}$. Lemma 6.2.2, applied to $K = L^{1/p}$ and $K' = L'^{1/p}$, shows that $\eta = \tau(\eta') \in L^{1/p}$ is a limit of $(c_n)$. Since $\eta^p \in L$, the pCs is dependent over $L$.

(3) Let $z \in L'$, and assume that $\nu(t - z) \ge \gamma_n$ for each $n$. Since $t$ is a limit, $\nu(t - c_n) = \gamma_n$ (Volume 9, Lemma 14.26.2, part 1), so $\nu(z - c_n) \ge \min(\nu(z - t), \nu(t - c_n)) \ge \gamma_n$ for each $n$. By fact (L), $z$ is a limit in $L'$, against part 1. So there is $n_0$ with $\nu(t - z) < \gamma_{n_0}$. Since $c_{n_0} \in L$ and $\nu(t - c_{n_0}) = \gamma_{n_0}$, the set $\nu(t - L')$ has no largest element, and its supremum is at most $\lambda$. The values $\gamma_n = \nu(t - c_n)$ lie in $\nu(t - L) \subseteq \nu(t - L')$, so both suprema are $\lambda$. $\square$

The proof of part 2 is the only place where the kind enters. The point is that the trace of $L'^{1/p}$ over $L^{1/p}$ has the same degree $n$ as the trace of $L'$ over $L$, and it maps a limit whose $p$-th power lies in $L'$ to a limit whose $p$-th power lies in $L$.

### Corollaries

**Corollary 6.2.4 (the absolute ramification field).** In the setting of Theorem 6.2.3 (without the field $L'$), let $L^r \subseteq \Omega$ be the absolute ramification field of $L$, and let $N$ be a field with $L \subseteq N \subseteq L^r$. Then $(c_n)$ is a pCs in $N$ of degree $p$ with no limit in $N$ and with the same $\lambda$, each first witness over $L$ is a first witness over $N$, and $(c_n)$ is dependent over $N$ if and only if it is dependent over $L$.

Status: proved here, given Theorem 6.2.3 and [KR23, Section 1]. For finite $N$ and the first two claims, it is Volume 9, Lemma 14.29.3, part 3. Compare [KR23, Proposition 3.8], which gives the same conclusion for the distance and the kind of a Galois defect extension of degree $p$ in Kuhlmann's terms.

Lean: not in Lean.

*Proof.* By [KR23, Section 1], the extension $L^r/L$ is tame: each finite subextension $N_0/L$ is defectless, its residue field extension is separable, and its ramification index is prime to $p$. The residue field of $L$ is algebraically closed, so $[N_0 : L] = (\Gamma_{N_0} : \Gamma_L)$ is prime to $p$. So Theorem 6.2.3 applies to each finite $N_0$ with $L \subseteq N_0 \subseteq N$. A limit of $(c_n)$ in $N$, a polynomial in $N[X]$ of degree less than $p$, and a limit $\eta$ with $\eta^p \in N$ each involve finitely many elements of $N$, so they live over some finite $N_0$. Theorem 6.2.3 over $N_0$ shows that there is no limit in $N$, that $\nu(Q(c_n))$ is eventually constant for each nonzero $Q \in N[X]$ of degree less than $p$, and that dependence over $N$ gives dependence over $L$. A first witness over $L$ stays a first witness over $N$, so $(c_n)$ has degree $p$ over $N$. The field $N$ is henselian with an algebraically closed residue field, by Volume 9, Theorem 4.2.11, part 4, and because its residue field is algebraic over that of $L$. $\square$

**Corollary 6.2.5 (a prime to $p$ change of the base of a step).** Let $(E, t)$ be a step of degree $p$ of $(F, \nu) \in \mathcal{C}(m, k)$ with distance $\lambda$, and let $E'$ be a field with $E \subseteq E' \subseteq \Omega_F$, algebraic over $E$, such that $[E'^h : E^h]$ is finite and prime to $p$. Then:

1. $\sup\nu(t - E'^h) = \lambda$, the pCs of the step is of degree $p$ over $E'^h$, and it is dependent over $E'^h$ if and only if the step is dependent.
2. If $(E', t)$ is a step of a pair $(F', \nu) \in \mathcal{C}(m, k)$ with $F' \subseteq \Omega_F$, then $(E', t)$ has the distance $\lambda$ and the same letter as $(E, t)$.

Status: proved here, given Theorem 6.2.3, Lemma 6.1.2 and Volume 9, Theorem 4.2.11, part 1. It is Corollary A.2 of the plan of target G6, with part 2 added.

Lean: not in Lean.

*Proof.* (1) The field $E'^h$ is henselian and contains $E$, so it contains $E^h$ (Volume 9, Theorem 4.2.11, part 1). Let $(c_n)$ be a pCs of the step as in Lemma 6.1.2, part 2. Theorem 6.2.3 with $L = E^h$ and $L' = E'^h$, and with the limit $t$, gives part 1.

(2) By Lemma 6.1.2, part 1, for the step $(E', t)$, $\nu(t - E') = \nu(t - E'^h)$, so the distance of $(E', t)$ is $\lambda$ by part 1, and $(c_n)$, which lies in $E \subseteq E'$, is cofinal in $\nu(t - E')$. A root $y$ of a first witness over $E^h$ is algebraic over $E'$ and has $\nu(t - y) \ge \lambda$ (Lemma 6.1.2, part 3), so by Lemma 6.1.2, part 4, for the step $(E', t)$, the approximation type of $t$ over $E'$ is algebraic. So Lemma 6.1.2, part 2, applies to $(E', t)$ with the pCs $(c_n)$, which has degree $p$ over $E'^h$ and the same kind, by part 1. $\square$

**Corollary 6.2.6 (a place of local degree prime to $p$).** Let $(F, \nu) \in \mathcal{C}(m, k)$, and let $F'/F$ be a finite extension of degree $n$ with $p \nmid n$. Then $F'/F$ is separable, and there is an $F$-embedding $\sigma : F' \to \Omega_F$ such that $[h(\sigma F') : F^h]$ is prime to $p$. So the extension $\nu' = \nu \circ \sigma$ of $\nu$ to $F'$ has a local degree prime to $p$, and $(F', \nu') \in \mathcal{C}(m, k)$.

Status: proved here, given Volume 9, Theorem 4.2.11, parts 1 and 4. It is Corollary A.3 of the plan of target G6.

Lean: not in Lean.

*Proof.* The inseparable degree of $F'/F$ divides $n$, so $F'/F$ is separable. Write $F' = F(\beta)$ with the minimal polynomial $g$ of $\beta$ over $F$. Over $F^h$ the separable polynomial $g$ factors as $g = g_1 \cdots g_s$ with distinct monic irreducible $g_i \in F^h[X]$. Since $\sum_i\deg g_i = n$ is prime to $p$, some $g_i$ has a degree prime to $p$. Let $\beta' \in \Omega_F$ be a root of this $g_i$, and let $\sigma$ map $\beta$ to $\beta'$. The field $F^h(\beta')$ is algebraic over $F^h$, so it is henselian (Volume 9, Theorem 4.2.11, part 4), and it contains $F(\beta') = \sigma F'$, so $h(\sigma F') \subseteq F^h(\beta')$. Conversely, $h(\sigma F')$ is henselian and contains $F$, so it contains $F^h$ (Volume 9, Theorem 4.2.11, part 1), and it contains $\beta'$. So $h(\sigma F') = F^h(\beta')$, of degree $\deg g_i$ over $F^h$. The residue field of $F'$ under $\nu'$ is finite over $k$, so it is $k$, and the value group of $\nu'$ is a subgroup of $\mathbb{R}$; so $(F', \nu') \in \mathcal{C}(m, k)$. $\square$

**Remark 6.2.7 (what the corollaries leave open).** Corollaries 6.2.5 and 6.2.6 together say: after an alteration of degree prime to $p$, read at a place of local degree prime to $p$, each new base $E'$ of the step with $[E'^h : E^h]$ prime to $p$ keeps the distance and the letter. They do not treat a new base $E'$ inside $h(\sigma F')$ with $[E'^h : E^h]$ divisible by $p$. Such a base can occur only if the implicit constant field of $E(t)/E$ is larger than $E^h$, which is the setting of an independent step (Volume 9, Theorem 14.26.10, part 1). This is Gap 6 of the plan of target G6, and it is open.

### Exercises

1. Show that Lemma 6.2.1, part 3, fails without the hypothesis that $K$ is henselian. Hint: take $K = \mathbb{F}_p(x)$ with the $x$-adic valuation and $K' = K(y)$ with $y^2 = x + 1$, for $p \ne 2$, and an extension of $\nu$ under which $\nu(y - 1) > 0$; compute $\tau(y - 1)$ and compare its value with $\nu(y - 1)$.
2. In the proof of Theorem 6.2.3, part 2, check that $x \mapsto x^p$ maps $L'^{1/p}$ onto $L'$, and that it maps the trace of $L'^{1/p}/L^{1/p}$ to the trace of $L'/L$.
3. Show that Theorem 6.2.3 fails for $n = p$: give a henselian $L$ as in Volume 9, Definition 14.26.1, and a pCs $(c_n)$ of degree $p$ in $L$ that has a limit in an extension $L'$ of degree $p$. Hint: $L' = L(a)$ for a root $a$ of a first witness.
4. Let $(E, t)$ be a step of degree $p$, and let $E' = E(\zeta)$ for an element $\zeta \in \Omega_F$ algebraic over $E$ of degree prime to $p$ over $E^h$. Show that $(E', t)$ has the same letter, if it is a step of $(F(\zeta), \nu)$.
5. Prove the last claim of Corollary 6.2.4 for $N = L^r$ directly from Volume 9, Proposition 14.26.6, part 2.

### What this section does not prove

- It does not show that a base change of degree divisible by $p$ keeps or changes the kind. Section 6.3 treats the purely inseparable case.
- It does not settle Gap 6 (Remark 6.2.7).
- It proves no case of local uniformization. It shows that alterations of degree prime to $p$ do not help to remove a step of degree $p$.

### Status

- Lemmas 6.2.1 and 6.2.2 are proved here, elementary given Volume 9, Theorem 4.2.11, part 4. Part 3 of Lemma 6.2.1 is stated in Lean.
- Theorem 6.2.3 is proved here. It is a result of this project; the method of the normalized trace is standard. Its statement is in Lean. The no limit claim of part 1 and part 2 are proved in Lean given the trace bound of Lemma 6.2.1, part 3, and the facts on $L^{1/p}$ as hypotheses.
- Corollary 6.2.4 is proved here, given [KR23, Section 1]. For Galois defect extensions in Kuhlmann's terms, compare [KR23, Proposition 3.8].
- Corollaries 6.2.5 and 6.2.6 are proved here.
- Remark 6.2.7 states an open question (Gap 6).

### Notes and references

- [KR23] F.-V. Kuhlmann and A. Rzepka, The valuation theory of deeply ramified fields and its connection with defect extensions, Trans. Amer. Math. Soc. 376 (2023), arXiv 1811.04396. Used: Section 1, the definition of a tame extension and the absolute ramification field as the maximal tame extension, in Corollary 6.2.4; Proposition 3.8, for comparison.
- The other inputs are sections of this handbook: Volume 9, Definition 3.58.2, Theorems 4.2.10 and 4.2.11, Theorem 14.25.1, Definition 14.26.1, Lemma 14.26.2, Proposition 14.26.6, Theorem 14.26.10 and Lemma 14.29.3; and Section 6.1 of this volume.
