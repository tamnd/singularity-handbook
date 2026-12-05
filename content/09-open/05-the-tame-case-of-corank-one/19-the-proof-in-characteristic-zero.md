---
title: The proof of Theorem 5.1.1 in characteristic 0
nodes: []
sources: [Kap42, Kuh-book, Zar40]
status: drafted
drafted_by: writer
reviewed_by: []
---
## The proof of Theorem 5.1.1 in characteristic 0

Section 5.18 proves the Lean statements of Target T2 for a prime $p$. The Lean statements also have the case $p = 0$, in which the field $k$ has the characteristic $0$. This section proves that case. Six of the fourteen inputs B1 to B14 of Section 5.18 had Lean proofs only for a prime $p$: B3, B5, B7, B9, B10 and B13. Each of them needs one fact: a henselian field of residue characteristic $0$ is algebraically maximal. We prove this fact from a trace lemma (Lemma 5.19.1 and Theorem 5.19.2). It gives fact (M1) of Section 3.55 for $p = 0$ (Corollary 5.19.3). Then we prove the six inputs for $p = 0$. Several steps of Section 5.4 become short, because the field $F^h$ is the henselization of $B(t)$ (Proposition 5.19.5). At the end we prove Theorem 5.1.1 for $p = 0$ (Theorem 5.19.14) and we state it for each characteristic (Corollary 5.19.15). Local uniformization in characteristic $0$ is a theorem of Zariski [Zar40]. The proofs in this section are results of this project, and a reader outside the project has not checked them.

### Conventions

We use the conventions of Section 5.18. Each module is the file `Singularity/Valuation/<Module>.lean` of tamnd/singularity-lean, a Lean name is written without the prefix `Singularity.`, and a number like #744 is a pull request of tamnd/singularity-lean. In Lean the function field is called $K$ and the number of monomials is called $r$. Here they are the field $F$ and the number $m$. The words *coordinate*, *support*, *full support* and the group $G_w$ are as in Section 5.18, "Conventions". In particular an element $\theta$ is a coordinate of $L$ over $B_1$ if $\theta$ is transcendental over $B_1$, $L = B_1(\theta)^h$, $L | B_1$ is immediate and $\operatorname{dist}(\theta, B_1) < \infty$. The valuation has rank one, so its values are real numbers. An element $y$ is a *limit of elements of* a field $E$ if for each real $\gamma$ some $b \in E$ has $\nu(y - b) > \gamma$, that is $\operatorname{dist}(y, E) = \infty$.

### The setting for $p = 0$

Let $k$ be an algebraically closed field of characteristic $0$, and let $m \ge 1$. Let $(F, \nu)$ be a valued function field over $k$ with $\operatorname{trdeg}_kF = m + 1$, with a valuation of rank one and the residue field $k$. Let $G = \Gamma_F$ be its value group, and assume that $G$ has the rational rank $m$. Let $\Omega$ be an algebraic closure of $F$, with an extension of $\nu$, and let $F^h \subseteq \Omega$ be the henselization. As everywhere in this chapter, $\nu$ is trivial on $k^\times$. Each integer $n \ge 1$ is a nonzero element of $k$, so $\nu(n) = 0$. This is the main point where the characteristic $0$ enters the proof.

Let $x_1, \dots, x_m \in F$ have the values $g_i = \nu(x_i)$, and assume that $g_1, \dots, g_m$ are linearly independent over $\mathbb{Z}$. Such elements exist, because $G$ has the rational rank $m$. Put $\Gamma = \bigoplus_i\mathbb{Z}g_i$. Then $G/\Gamma$ is a torsion group, and $G \subseteq \mathbb{Q}\Gamma$ is countable. The monomials $x^n$ with $n \in \mathbb{Z}^m$ have pairwise distinct values, so $x_1, \dots, x_m$ are algebraically independent over $k$. A *monomial map* is a homomorphism $\varphi \colon G \to \Omega^\times$ with $\nu(\varphi(g)) = g$ and $\varphi(g) \in F^h$ for each $g \in G$, and with $\varphi(g_i) = x_i$. We write $x^g = \varphi(g)$ and $B = h(k(x^G)) \subseteq \Omega$, the union base.

We use three facts on $B$ in this setting. First, $B$ is algebraic over $k(x)$. Indeed, for $g \in G$ some $d \ge 1$ has $dg = \sum_in_ig_i \in \Gamma$, and then $(x^g)^d = \prod_ix_i^{n_i} \in k(x)$, because $\varphi$ is a homomorphism. Second, $B \subseteq F^h$, because $F^h$ is henselian and contains $k(x^G)$ (Lemma 3.52.1, part 3). Third, $F^h | B$ is immediate. Indeed, $F^h$ has the value group $G$ and the residue field $k$ (Theorem 4.2.11, part 2), $B$ contains $k$, and $B$ contains the element $x^g$ of the value $g$ for each $g \in G$. In a finite sum $\sum_gc_gx^g$ with $c_g \in k^\times$ the terms have pairwise distinct values, so the value of the sum is the least $g$. We call this fact (V), as in Section 5.15.

The words of Sections 5.4, 5.15 and 5.18 that name $p$ have these readings for $p = 0$.

- "Linearly independent modulo $p$" means linearly independent over $\mathbb{Z}$. A relation $\sum_ic_ig_i \in 0 \cdot G$ is a relation $\sum_ic_ig_i = 0$, and the condition $0 \mid c_i$ means $c_i = 0$. This is the Lean hypothesis `IsIndependentModP 0`. The condition $\dim_{\mathbb{F}_p}G/pG = m$ of Theorem 5.1.1 has no meaning for $p = 0$. The Lean statement for $p = 0$ asks only for the independence over $\mathbb{Z}$, and this independence holds for each choice above.
- "An integer $n_0$ prime to $p$" has two readings. In Lean it means $\gcd(n_0, p) = 1$, and for $p = 0$ this forces $n_0 = 1$. In the proofs of Lemmas 3.55.10, 3.55.11 and 5.5.2 it means that $n_0$ is not $0$ in $k$, and for $p = 0$ this holds for each $n_0 \ge 1$. The chain below has $n_0 = 1$ (Corollary 5.19.6), and the tame descent below holds for each $n_0 \ge 1$ (Proposition 5.19.7). So the two readings give the same results.
- Each algebraic extension of a field of characteristic $0$ is separable. So each condition of separability in Sections 3.55, 5.4, 5.15 and 5.18 holds with no proof.
- A defect step (Section 4.5) is an extension $L(\theta) | L$ of degree $p$ with $\theta^p - \theta \in L$ in characteristic $p$. For $p = 0$ there is no defect step. In Lean, `T1DefectStep.prime_of_isDefectStep` says that a defect step exists only for a prime $p$.

### Algebraic maximality in residue characteristic 0

**Lemma 5.19.1 (the trace lemma).** Let $(\Omega, \nu)$ be an algebraically closed valued field with $\nu(n) = 0$ for each integer $n \ge 1$. Let $K \subseteq \Omega$ be a subfield, and assume that the restriction of $\nu$ to $K$ is henselian. Let $\beta \in \Omega$ be algebraic over $K$ of degree $n$, with the conjugates $\beta_1 = \beta, \beta_2, \dots, \beta_n$ over $K$ in $\Omega$. Put $b = (\beta_1 + \cdots + \beta_n)/n$.

1. $b \in K$, and $\nu(\beta - b) \ge \nu(\beta - a)$ for each $a \in K$. So $b$ is a best approximation of $\beta$ in $K$.
2. If $K(\beta) | K$ is immediate, then $\beta \in K$.

Status: the statement is known [Kuh-book], and we do not claim that it is new. The proof is a result of this project, and we give it. Part 2 is the Lean theorem `mem_of_isImmediateWithin_of_charZero` (#737), and part 1 is a step of its proof. A reader outside the project has not checked the proof.

*Proof.* The field $\Omega$ has the characteristic $0$, because $\nu(n) \ne \infty$ for each $n \ge 1$. So $\beta$ is separable over $K$, and its conjugates $\beta_1, \dots, \beta_n$ are pairwise distinct. Let $L \subseteq \Omega$ be the field that they generate over $K$. It is a finite normal extension of $K$.

(a) The conjugates have the same distances. Let $j \le n$. There is an automorphism $\sigma$ of $L$ over $K$ with $\sigma(\beta) = \beta_j$. The map $\nu \circ \sigma$ is a valuation of $L$, and it agrees with $\nu$ on $K$. The valuation of $K$ is henselian, so it has exactly one extension to $L$. So $\nu \circ \sigma = \nu$ on $L$. For $a \in K$ we get $\nu(\beta_j - a) = \nu(\sigma(\beta - a)) = \nu(\beta - a)$.

(b) The mean. The sum $\beta_1 + \cdots + \beta_n$ is minus the coefficient of $X^{n - 1}$ in the minimal polynomial of $\beta$, so it lies in $K$. Also $n \ne 0$ in $K$. So $b \in K$. Let $a \in K$. Then

$$n(\beta - b) = \sum_{j = 1}^n(\beta - \beta_j) = \sum_{j = 1}^n\big((\beta - a) - (\beta_j - a)\big).$$

By (a), each term of the last sum has a value at least $\nu(\beta - a)$. Since $\nu(n) = 0$, we get $\nu(\beta - b) \ge \nu(\beta - a)$. This is part 1.

(c) Part 2. Assume that $K(\beta) | K$ is immediate and that $\beta \ne b$. Put $\gamma = \nu(\beta - b)$. It lies in the value group of $K(\beta)$, and this group is the value group of $K$. So there is $c \in K$ with $\nu(c) = \gamma$. The element $u = (\beta - b)/c$ of $K(\beta)$ has the value $0$. Its residue lies in the residue field of $K(\beta)$, and this field is the residue field of $K$. So there is $e \in K$ with $\nu(u - e) > 0$. Put $a = b + ce \in K$. Then $\beta - a = c(u - e)$, so $\nu(\beta - a) > \gamma = \nu(\beta - b)$. This contradicts part 1. So $\beta = b$, and $\beta \in K$. $\square$

For a prime $p$ the Lean proof `mem_of_isImmediateIn_of_coprime` uses the same mean, and it needs a degree $n$ prime to $p$. In characteristic $p$ an immediate extension can have a degree divisible by $p$, and Volume 5, Theorem 4.5.24, needs a Sylow step and Artin-Schreier steps for it. In residue characteristic $0$ the mean works for each degree.

**Theorem 5.19.2 (henselian fields of residue characteristic 0).** Let $(K, \nu)$ be a henselian valued field whose residue field has the characteristic $0$. Then $K$ is algebraically maximal: each immediate algebraic extension of $K$ is $K$ itself. Also each finite extension of $K$ is defectless.

Status: the statement is classical [Kuh-book], and we do not claim that it is new. The proof of the first claim from Lemma 5.19.1 is a result of this project. Its Lean form for a subfield of an algebraically closed field is `isAlgebraicallyMaximalIn_of_isHenselianIn_of_charZero` (#737). The second claim is Volume 3, Corollary 3.2.2, and the proofs in this section do not use it.

*Proof.* The residue of each integer $n \ge 1$ is not $0$, so $\nu(n) = 0$. Let $\Omega$ be an algebraic closure of $K$. Since $K$ is henselian, $\nu$ has exactly one extension to $\Omega$, and we use it. Let $M | K$ be an immediate algebraic extension. There is an embedding of $M$ into $\Omega$ over $K$, and it keeps the valuations, because the extension of $\nu$ from $K$ to the image is unique. So we may assume that $M \subseteq \Omega$. Let $\beta \in M$. The value group and the residue field of $K(\beta)$ lie between those of $K$ and those of $M$, and these are equal. So $K(\beta) | K$ is immediate, and Lemma 5.19.1, part 2, gives $\beta \in K$. So $M = K$.

The second claim is Volume 3, Corollary 3.2.2, as in Step 3 of the proof of Proposition 13.7.3: each finite extension of a henselian field with a residue field of characteristic $0$ has the defect $1$. $\square$

**Corollary 5.19.3 (fact (M1) and the union bases for $p = 0$).** Let $k$ be a field of characteristic $0$, and let $(\Omega, \nu)$ be an algebraically closed valued field that contains $k$, with $\nu(c) = 0$ for each $c \in k^\times$. Let $N \subseteq \Omega$ be a subfield that contains $k$, and assume that the restriction of $\nu$ to $N$ is henselian. Then $N$ has no proper immediate algebraic extension inside $\Omega$. In particular, these fields are algebraically maximal.

1. The field $h(k(y))$, for $y_1, \dots, y_m \in \Omega$ with values that are linearly independent over $\mathbb{Q}$. It is also henselian and defectless. This is fact (M1) of Section 3.55 for $p = 0$.
2. In the setting of this section, the union base $B$, and the field $K' = h(k(\psi(G)))$ for each $n_0 \ge 1$ and each homomorphism $\psi \colon G \to \Omega^\times$ with $\psi(u)^{n_0} = \varphi(u)$ for each $u \in G$. This is the algebraic maximality in Lemma 5.4.1, part 3, for $p = 0$.
3. The henselization $h(E) \subseteq \Omega$ of each subfield $E$ of $\Omega$ that contains $k$.

Status: a result of this project, from Lemma 5.19.1. Lean: `T2CharZeroMaximal.monomialAlgebraicallyMaximal_zero` for part 1, that is the statement `T1CompleteCase.MonomialAlgebraicallyMaximal 0 r`, and `T2CharZeroMaximal.unionBaseMaximal_zero` and `T2CharZeroMaximal.powerBaseMaximal_zero` for part 2 (#737). The Lean statements of part 2 take $n_0$ prime to $p$ in the Lean reading, so $n_0 = 1$ for $p = 0$. A reader outside the project has not checked the proof.

*Proof.* Each integer $n \ge 1$ is a nonzero element of $k$, so $\nu(n) = 0$ (`valuation_natCast_eq_one_of_charZero`). Let $N \subseteq M \subseteq \Omega$ with $M | N$ algebraic and immediate, and let $\beta \in M$. Then $N(\beta) | N$ is immediate, as in the proof of Theorem 5.19.2, and Lemma 5.19.1, part 2, gives $\beta \in N$. So $M = N$. A henselization is henselian, and the fields in parts 1 to 3 contain $k$. This gives the algebraic maximality in each part. The residue field of $h(k(y))$ contains $k$, so it has the characteristic $0$, and Theorem 5.19.2 gives the defectlessness. $\square$

Section 3.55 gets (M1) from Volume 5, Corollary 4.5.6, and Section 13.7 gives a proof for $p = 0$ from the defect $1$. Corollary 5.19.3 gives a direct proof that does not use the defect, and it is the form of the Lean proof. For a prime $p$ the Lean proof of (M1) goes through a model in Hahn series (Section 3.55), and the Lean proof of the algebraic maximality of $B$ is Theorem 5.11.3, part 1.

### The six inputs for $p = 0$

We first give B1 and B2 in the setting for $p = 0$. Their Lean proofs hold for each $p$. Then one statement on the henselization $F^h$ makes the chain short.

**Lemma 5.19.4 (the transcendence basis and the monomials).** In the setting of this section:

1. There is $t \in F$ such that $x_1, \dots, x_m, t$ are algebraically independent over $k$. For each such $t$ the extension $F | k(x, t)$ is finite and separable.
2. There is a monomial map $\varphi \colon G \to \Omega^\times$.

These are the inputs B1 and B2 for $p = 0$.

Status: elementary. We give the proof. Lean: `T2PBasis.pBasisExists_holds 0` and `T2MonomialSection.monomialSection_holds 0` (#617), which hold for each $p$.

*Proof.* (1) The elements $x_1, \dots, x_m$ are algebraically independent over $k$, and $\operatorname{trdeg}_kF = m + 1$. So they extend to a transcendence basis $x_1, \dots, x_m, t$ of $F | k$. For each such $t$ the field $F$ is finitely generated and algebraic over $k(x, t)$, so $F | k(x, t)$ is finite. It is separable, because the characteristic is $0$.

(2) This is the proof of Lemma 3.55.11 with one change. The group $G$ is countable. Let $h_1, h_2, \dots$ be its elements, and put $\Gamma_0 = \Gamma$ and $\Gamma_i = \Gamma + \sum_{j \le i}\mathbb{Z}h_j$. Each $\Gamma_i$ is finitely generated and torsion free of rational rank $m$, so it is free of rank $m$. The group $\Gamma_{i + 1}/\Gamma_i$ is finitely generated and torsion, so the index $d' = (\Gamma_{i + 1} : \Gamma_i)$ is finite. The proof of Lemma 3.55.11 uses that $d'$ is prime to $p$ only through Lemma 3.55.10, part 2. The proof of that part uses two facts: $d' \ne 0$ in $k$, so that $1$ is a simple root of $X^{d'} - 1$, and $X^{d'} - 1$ has $d'$ distinct roots in $k$. Both facts hold for each $d' \ge 1$ in characteristic $0$. So the proof of Lemma 3.55.11 gives homomorphisms $\varphi_i \colon \Gamma_i \to (F^h)^\times$ with $\nu \circ \varphi_i = \mathrm{id}$, each extending the one before, with $\varphi_0(\sum_in_ig_i) = \prod_ix_i^{n_i}$. Their union is a monomial map. $\square$

**Proposition 5.19.5 (the henselization from one element).** Let $s \in F$ be such that $x_1, \dots, x_m, s$ are algebraically independent over $k$.

1. $s$ is transcendental over $B$, and $F^h = h(B(s))$.
2. If $\operatorname{dist}(s, B) < \infty$, then $s$ is a coordinate of $F^h$ over $B$.
3. If $\operatorname{dist}(s, B) = \infty$, then each element of $F^h$ is a limit of elements of $B$.

Status: a result of this project, from Corollary 5.19.3. Part 1 is the Lean theorem `T2CharZeroChain.henselization_eq` (#744), and part 2 is a step of `T2CharZeroChain.chainExists_zero` (#744). Part 3 is not in Lean in this form. A reader outside the project has not checked the proof.

*Proof.* (1) The field $B$ is algebraic over $k(x)$, and $s$ is transcendental over $k(x)$. So $s$ is transcendental over $B$. Put $N = h(B(s))$. The field $F^h$ is henselian, and it contains $B$ and $s$. So $N \subseteq F^h$ (Lemma 3.52.1, part 3). By Lemma 5.19.4, part 1, $F | k(x, s)$ is finite and separable, so $F = k(x, s)(\alpha)$ for a primitive element $\alpha$. The field $N(\alpha)$ is algebraic over the henselian field $N$, so it is henselian (Theorem 4.2.11, part 4). It contains $x_1, \dots, x_m$, $s$ and $\alpha$, so it contains $F$, and so it contains $F^h$. So $N \subseteq F^h \subseteq N(\alpha)$, and $F^h | N$ is algebraic. It is immediate, because $F^h | B$ is immediate and $B \subseteq N$. By Corollary 5.19.3, part 3, $N$ is algebraically maximal. So $F^h = N$.

(2) By part 1, $s$ is transcendental over $B$ and $F^h = h(B(s))$. The extension $F^h | B$ is immediate, and $\operatorname{dist}(s, B) < \infty$ by assumption. So $s$ is a coordinate of $F^h$ over $B$.

(3) Put $E = B(s)$, and choose $b_n \in B$ with $\nu(s - b_n) \to \infty$. Then $\nu(b_n) \ge \min(\nu(s), \nu(s - b_n))$ is bounded below. Let $P \in B[X]$. Then $P(s) - P(b_n) = (s - b_n)Q_n$, where $Q_n$ is a sum of products of the coefficients of $P$ with powers of $s$ and of $b_n$. So $\nu(Q_n)$ is bounded below, and $\nu(P(s) - P(b_n)) \to \infty$. Let $Q \in B[X]$ be nonzero. Then $Q(s) \ne 0$ by part 1, so $\nu(Q(b_n)) = \nu(Q(s))$ for large $n$. The identity

$$\frac{P(s)}{Q(s)} - \frac{P(b_n)}{Q(b_n)} = \frac{(P(s) - P(b_n))Q(b_n) - P(b_n)(Q(s) - Q(b_n))}{Q(s)Q(b_n)}$$

shows that the left side has a value that tends to $\infty$. So each element of $E$ is a limit of elements of $B$. The valuation has rank one, so $E$ is dense in $h(E)$ (Lemma 4.5.1, and fact (M2) of Section 3.55). By part 1, $h(E) = F^h$. So each element of $F^h$ is a limit of elements of $B$. $\square$

**Corollary 5.19.6 (the chain for $p = 0$).** Let $t \in F$ be such that $x_1, \dots, x_m, t$ are algebraically independent over $k$, and assume that $\lambda = \operatorname{dist}(t, B) < \infty$. Then $t$ is a coordinate of $F^h$ over $B$. So the input B5 holds for $p = 0$ with $n_0 = 1$, $\psi = \varphi$, $K' = B$ and a chain of length $0$, that is $L_0 = F^h = F^h(x^{G})$. Proposition 5.4.10 holds for $p = 0$ in this form: $N = F^h$, $n_0 = 1$, there is no defect step, and $W_n = t$.

Status: a result of this project, from Proposition 5.19.5. Lean: `T2CharZeroChain.chainExists_zero` (#744), that is the field `chain` of `T2Assembly.T2Hypotheses 0 r`. A reader outside the project has not checked the proof.

*Proof.* Proposition 5.19.5, part 2, shows that $t$ is a coordinate of $F^h$ over $B$. With $n_0 = 1$ and $\psi = \varphi$ we have $G' = G$ and $K' = B$. Each $x^g$ lies in $F^h$, so $F^h(x^G) = F^h$. The number $n_0 = 1$ is prime to $p$ in both readings. So the chain $L_0 = F^h$ with no step has the properties of B5. $\square$

In the proof of Proposition 5.4.10 for a prime $p$, step (b) takes the Galois group of a normal hull of $F^h$ over $N = h(B(t))$. Its Sylow subgroup for $p$ gives the defect steps, and its quotient gives $n_0$. For $p = 0$, Proposition 5.19.5 shows $F^h = N$. So this group is trivial, and steps (b) to (f) of that proof are empty.

**Proposition 5.19.7 (the tame descent for $p = 0$).** Let $n_0 \ge 1$, and let $\psi \colon G \to \Omega^\times$ be a homomorphism with $\psi(u)^{n_0} = \varphi(u)$ for each $u \in G$. Put $K' = h(k(\psi(G)))$ and $M = F^h(\psi(G))$. If $M$ has a coordinate over $K'$, then $F^h$ has a coordinate over $B$. This is the input B7 for $p = 0$, for each $n_0 \ge 1$.

Status: a result of this project, from Proposition 5.19.5. The Lean proof `T2CharZeroMaximal.tameDescent_zero` (#737) takes another route, see below. A reader outside the project has not checked the proof.

*Proof.* Lemma 5.19.4, part 1, gives $t \in F$ such that $x_1, \dots, x_m, t$ are algebraically independent over $k$. If $\operatorname{dist}(t, B) < \infty$, then $t$ is a coordinate of $F^h$ over $B$ by Proposition 5.19.5, part 2. We show that the case $\operatorname{dist}(t, B) = \infty$ does not occur.

Assume that $\operatorname{dist}(t, B) = \infty$. By Proposition 5.19.5, part 3, each element of $F^h$ is a limit of elements of $B$. Each $\varphi(u) = \psi(u)^{n_0}$ lies in $k(\psi(G))$, so $k(x^G) \subseteq K'$. The field $K'$ is henselian, so $B \subseteq K'$. Each $\psi(u)$ is algebraic over $F^h$, because $\psi(u)^{n_0} \in F^h$. So $M$ is the ring $F^h[\psi(G)]$. Since $\psi$ is a homomorphism, each element of $M$ is a finite sum $\sum_jf_j\psi(u_j)$ with $f_j \in F^h$ and $u_j \in G$. Also $\nu(\psi(u_j)) = u_j/n_0$. Let $\gamma$ be real. Choose $b_j \in B$ with $\nu(f_j - b_j) > \gamma - u_j/n_0$. Then $\sum_jb_j\psi(u_j) \in K'$, and

$$\nu\Big(\sum_jf_j\psi(u_j) - \sum_jb_j\psi(u_j)\Big) > \gamma.$$

So each element of $M$ is a limit of elements of $K'$. But a coordinate $\theta$ of $M$ over $K'$ has $\operatorname{dist}(\theta, K') < \infty$, so it is not a limit of elements of $K'$. This is a contradiction. $\square$

The proof gives more: the element $t$ of B1 is itself a coordinate of $F^h$ over $B$, and the coordinate of $M$ is not used. The Lean proof `T2CharZeroMaximal.tameDescent_zero` is `T2TameDescent.tameDescent_of_powerBaseMaximal` with `T2CharZeroMaximal.powerBaseMaximal_zero` and the lemmas `T2ConjugateSwap.conjugateApproximation_holds 0` and `T2ConjugateSwap.swapCoordinate_holds 0`. This is the route of Proposition 5.15.19 with the algebraic maximality of $K'$ from Corollary 5.19.3, part 2. In Lean $n_0 = 1$ for $p = 0$, so there $M = F^h$ and $K' = B$.

**Proposition 5.19.8 (the perturbation for $p = 0$).** Let $B_1 \subseteq \Omega$ be a subfield that contains $k$, and assume that the restriction of $\nu$ to $B_1$ is henselian. For example $B_1 = B$. Let $\theta$ be a coordinate of a field $L \subseteq \Omega$ over $B_1$, let $y_0 \in \Omega^\times$ with $\nu(\theta - b) \le \nu(y_0)$ for each $b \in B_1$, and let $\theta' \in L$ with $\nu(\theta' - \theta) > \nu(y_0)$. Then $\theta'$ is a coordinate of $L$ over $B_1$, and $\nu(\theta' - b) = \nu(\theta - b)$ for each $b \in B_1$. For $B_1 = B$ this is the input B9 for $p = 0$, and it is Lemma 5.4.3 for $p = 0$ and $B_0 = B$.

Status: a result of this project, from Corollary 5.19.3. The Lean proof `T2CharZeroMaximal.perturbation_zero` (#737) takes the route of Lemma 5.4.3, see below. A reader outside the project has not checked the proof.

*Proof.* (1) The distances. Let $b \in B_1$. Then $\nu(\theta - b) \le \nu(y_0) < \nu(\theta' - \theta)$, so $\nu(\theta' - b) = \nu(\theta - b)$. So $\nu(\theta' - b) \le \nu(y_0)$ for each $b \in B_1$, and $\operatorname{dist}(\theta', B_1) < \infty$.

(2) $\theta'$ is transcendental over $B_1$. Otherwise $B_1(\theta') \subseteq L$ is algebraic over $B_1$, and it is immediate, because $L | B_1$ is immediate. By Corollary 5.19.3, $\theta' \in B_1$. Then (1) with $b = \theta'$ gives $\infty = \nu(\theta' - \theta') \le \nu(y_0)$, which is false.

(3) The field. Put $D_0 = h(B_1(\theta'))$. The field $L = h(B_1(\theta))$ is henselian and contains $B_1(\theta')$, so $D_0 \subseteq L$. The field $L$ is algebraic over $B_1(\theta)$, so it has the transcendence degree $1$ over $B_1$. By (2), $L$ is algebraic over $B_1(\theta')$, so over $D_0$. The extension $L | D_0$ is immediate, because $L | B_1$ is immediate and $B_1 \subseteq D_0 \subseteq L$. The field $D_0$ is henselian and contains $k$, so Corollary 5.19.3 gives $L = D_0 = h(B_1(\theta'))$.

By (1) to (3), $\theta'$ is a coordinate of $L$ over $B_1$. $\square$

Part (iii) of the proof of Lemma 5.4.3 uses the proof of Lemma 4.5.18, with a derivation, Proposition 5.4.8 and Krasner's lemma. For $p = 0$, Corollary 5.19.3 replaces this part, and Proposition 5.4.8 is not used. The Lean proof `T2CharZeroMaximal.perturbation_zero` is `T2Perturbation.perturbation_of_unionBaseMaximal` with `T2CharZeroMaximal.unionBaseMaximal_zero`. That Lean proof follows the general route of Lemma 5.4.3, and it uses only the algebraic maximality of $B$ and the density of Lemma 4.5.1.

**Proposition 5.19.9 (the change of the coordinate for $p = 0$).** Let $s \in F$ be a coordinate of $F^h$ over $B$ with the support $(a_n, c_n)$.

1. $F | k(x, s)$ is finite, and $(G : G_s) \le [F : k(x, s)]$.
2. $F^h$ has a coordinate over $B$ with a full support.

Part 1 is Theorem 5.15.4 for $p = 0$, and part 2 is the input B10 for $p = 0$.

Status: a result of this project, from Lemma 5.19.1. Lean: `T2CharZeroComplete.monomialChange_zero` (#743), which is `T2SupportFiniteIndex.monomialChange_of_unionBaseMaximal` with `T2CharZeroMaximal.unionBaseMaximal_zero`. Part 1 in the weaker form that $G_s$ has a finite index in $G$ is `T2SupportFiniteIndex.supportFiniteIndex_of_unionBaseMaximal` (#743). A reader outside the project has not checked the proof.

*Proof.* (1) In route (a) of Section 5.15, Lemma 5.15.2, part 3, is the only statement that uses the prime $p$. It says that each $\beta \in \Omega$ algebraic over $B$ has a best approximation in $B$. For $p = 0$ this is Lemma 5.19.1, part 1, with $K = B$: the field $B$ is henselian, and $\nu(n) = 0$ for each $n \ge 1$. Parts 1 and 2 of Lemma 5.15.2, Lemma 5.15.3 and the proof of Theorem 5.15.4 use only this fact, (V) and the fundamental inequality. So Theorem 5.15.4 holds for $p = 0$, and this is part 1.

(2) This is step 2 of the proof of Theorem 5.5.3, in the language of supports. Put $\delta = \operatorname{dist}(s, B)$, a real number. Each partial sum $s_{(n)} = \sum_{i \le n}c_ix^{a_i}$ lies in $B$, so $a_{n + 1} = \nu(s - s_{(n)}) \le \delta$. The $a_n$ increase strictly, so $a_n < \delta$ for each $n$, and $\sup_na_n = \delta$, because the $a_n$ pass each value $\nu(s - b)$ with $b \in B$. If $G_s = G$, then $s$ is the coordinate we want. Otherwise, by part 1, $G/G_s$ is finite and not $0$. Choose $h_1, \dots, h_r \in G \setminus G_s$ whose classes generate $G/G_s$, and choose a positive $\gamma_0 \in \Gamma$, for example $\pm g_1$. Choose integers $N_1, \dots, N_r$ such that the elements $h'_j = h_j - N_j\gamma_0$ are pairwise distinct and less than $\delta$. Each $h'_j$ lies in $h_j + \Gamma$, so $h'_j \notin G_s$, and $h'_j$ is not one of the $a_n$. Put

$$b = \sum_{j = 1}^rx^{h'_j} \in B, \qquad s_1 = s + b.$$

Then $B(s_1) = B(s)$, so $s_1$ is transcendental over $B$ and $F^h = h(B(s_1))$. For $b' \in B$ we have $\nu(s_1 - b') = \nu(s - (b' - b))$, so $\operatorname{dist}(s_1, B) = \delta$. So $s_1$ is a coordinate of $F^h$ over $B$.

Let $(e_n, d_n)_{n \ge 1}$ be the sequences $(a_n, c_n)$ and $(h'_j, 1)$ together, in the increasing order of the exponents. The exponents are pairwise distinct. Each $h'_j$ is less than some $a_n$, so only finitely many terms come before each term, and $(e_n)$ is a sequence indexed by $n \ge 1$. Let $n \ge 0$, and let $a_i \le e_n < a_{i + 1}$, with $a_0 = -\infty$. Then

$$s_1 - \sum_{l \le n}d_lx^{e_l} = (s - s_{(i)}) + \sum_{h'_j > e_n}x^{h'_j}.$$

The first term has the value $a_{i + 1}$. By (V), the second term is $0$ or has the value $\min\{h'_j : h'_j > e_n\}$. These two values are distinct, so the value of the sum is the least of them, and this is $e_{n + 1}$. The $e_n$ pass each value $\nu(s_1 - b') = \nu(s - (b' - b))$, because the $a_n$ pass it. So $(e_n, d_n)$ is a support of $s_1$, and

$$G_{s_1} = G_s + \sum_j\mathbb{Z}h'_j = G_s + \sum_j\mathbb{Z}h_j = G.$$

So $s_1$ is a coordinate of $F^h$ over $B$ with a full support. $\square$

The Lean proof of part 1 gets the best approximation from the algebraic maximality of $B$ and [Kap42] (Theorem 4.2.6), as in the proof of Lemma 5.15.2, part 3. Lemma 5.19.1, part 1, gives it without [Kap42]. The Lean form of part 2 is `T2RationalSubfield.monomialChange_of_supportFiniteIndex`, which adds the monomials one at a time and holds for each $p$.

The complete case needs one step of Lemma 5.15.7 in characteristic $0$. For a prime $p$ that step perturbs $t$ by $cz^p$. For $p = 0$ it perturbs $t$ by $cz$.

**Lemma 5.19.10 (one step for $p = 0$).** Assume that each element of $F$ is a limit of elements of $B$. Let $t \in F$ be such that $x_1, \dots, x_m, t$ are algebraically independent over $k$. Then $t$ has a support. Assume that $G_t \ne G$. Then there is $t' \in F$ such that $x_1, \dots, x_m, t'$ are algebraically independent over $k$ and $G_{t'} \supsetneq G_t$.

Status: a result of this project. It is the proof of Lemma 5.15.7 with the exponent $1$ in place of $p$. Lean: `T2CharZeroComplete.supportStep_zero` (#743), which is `T2SupportChoice.exists_supportStep` with the exponent $q = 1$. A reader outside the project has not checked the proof.

*Proof.* The element $t$ is a limit of elements of $B$, so B4 (Lemma 3.55.15, part 4) gives a support $(a_n, c_n)$ of $t$, and $a_1 = \nu(t)$.

Step 1 (a new value). Take $\delta \in G \setminus G_t$ and $z_0 \in F$ with $\nu(z_0) = \delta$. If $z_0$ is transcendental over $k(x)$, put $z = z_0$. If not, put $z = z_0t$. Then $z$ is transcendental over $k(x)$. Its value $u = \nu(z)$ is $\delta$ or $\delta + a_1$, and $a_1 \in G_t$, so $u \notin G_t$. Put $w = z$. By B4, $w$ has a support $(a'_n, d_n)$ with $a'_1 = \nu(w) = u$. Put $G^* = G_t + \sum_n\mathbb{Z}a'_n$. Then $u \in G^*$, so $G^* \supsetneq G_t$. For a prime $p$, Step 1 of the proof of Lemma 5.15.7 takes $w = z^p$, and it needs a coprimality argument to get $u \in G^*$. For $p = 0$ this argument is not needed.

Step 2 (the perturbations). For $c \in k$ put $t_c = t + cw \in F$. As in Step 3 of the proof of Lemma 5.15.7, all $c$ except at most one are good, that is $x_1, \dots, x_m, t_c$ are algebraically independent over $k$. For a good $c$ the element $t_c$ is a limit of elements of $B$, so it has a support by B4. The separability part of that Step 3 is not needed, because the characteristic is $0$.

Step 3 (the end). Steps 4, 5 and 6 of the proof of Lemma 5.15.7 hold as they are, and they do not use $p$. Step 4 gives $G_{t_c} \subseteq G^*$ for each good $c$, and $G_{t_{c_1}} + G_{t_{c_2}} = G^*$ for good $c_1 \ne c_2$. Step 5 uses that $w$ is algebraic over $k(x, t)$, and it gives $D$ with $[F : k(x, t_c)] \le D$ for each good $c$. Then Lemma 5.15.5, part 2, gives $(G^* : G_{t_c}) \le D$. Step 6 uses $N = D!$, Lemma 5.15.6 and the fact that $k$ is infinite, and it gives good $c_1 \ne c_2$ with $G_{t_{c_1}} = G_{t_{c_2}} = G^*$. Put $t' = t_{c_1}$. $\square$

**Theorem 5.19.11 (the complete choice for $p = 0$).** Let $t \in F$ be such that $x_1, \dots, x_m, t$ are algebraically independent over $k$, and assume that $\operatorname{dist}(t, B) = \infty$. Then there is $t' \in F$ such that $x_1, \dots, x_m, t'$ are algebraically independent over $k$, $F \subseteq h(k(x, t'))$, $\operatorname{dist}(t', B) = \infty$, and $t'$ has a support and each support of $t'$ is full. This is the input B3 for $p = 0$.

Status: a result of this project, from Proposition 5.19.5 and Lemma 5.19.10. Lean: `T2CharZeroComplete.completeChoice_zero` (#743), that is the field `complete` of `T2Assembly.T2Hypotheses 0 r`. The Lean proof takes another route for parts (a) and (c) below. A reader outside the project has not checked the proof.

*Proof.* (a) By Proposition 5.19.5, part 3, each element of $F^h$ is a limit of elements of $B$. In particular each element of $F$ is, and $\operatorname{dist}(s, B) = \infty$ for each $s \in F$. This is Proposition 3.55.16 for $p = 0$, in the form $F \subseteq C$.

(b) By Lemma 5.15.5, part 2, the index $(G : G_t)$ is finite. As in the proof of Theorem 5.15.8, strong induction on this index with Lemma 5.19.10 gives $t' \in F$ such that $x_1, \dots, x_m, t'$ are algebraically independent over $k$ and $G_{t'} = G$. By Lemma 5.15.5, part 1, $t'$ has only one support, so each support of $t'$ is full.

(c) Put $E = h(k(x, t'))$, and let $(a_n, c_n)$ be the support of $t'$. Step (a) of the proof of Lemma 5.5.2 shows that $x^{a_n} \in E$ for each $n$. That step uses only these facts: the support property $\nu(t' - t'_{(n)}) = a_{n + 1}$, the torsion of $G/\Gamma$, the existence of $d$-th roots of $1$-units in the henselian field $E$ for some $d \ge 1$ (Lemma 3.55.10, part 2), and $\mu_d \subset k$. For $p = 0$ each $d \ge 1$ is allowed. Since $x_i \in E$ and $\varphi$ is a homomorphism, $x^g \in E$ for each $g \in G_{t'} = G$. So $k(x^G) \subseteq E$, and $B \subseteq E$, because $E$ is henselian. Also $t' \in E$. So $h(B(t')) \subseteq E$. By Proposition 5.19.5, part 1, $h(B(t')) = F^h$. So $F \subseteq F^h \subseteq E$. By (a), $\operatorname{dist}(t', B) = \infty$. $\square$

Part (c) is Proposition 3.55.19 for $p = 0$. The Lean proof gets (a) and (c) from `T2CompleteChoice.mem_limits_of_completeCase` and `T2CompleteChoice.le_henselization_of_closure_eq_top`, with the Krasner argument of Lemma 3.55.2 and the algebraic maximality of $B$ (Corollary 5.19.3, part 2). The chain of Lean theorems is this: `T2CharZeroComplete.completeChoice_zero` is `T2CompleteChoice.completeChoice_of_supportChoice` with `T2CharZeroMaximal.unionBaseMaximal_zero` and `T2CharZeroComplete.supportChoice_zero`. In turn `supportChoice_zero` is `T2SupportChoice.supportChoice_of_supportStep` with `T2CharZeroComplete.supportStep_zero`. The Lean form `T2SupportChoice.index_le_finrank` of Lemma 5.15.5, part 2, takes the algebraic maximality of $B$ as a hypothesis, but the proof of Lemma 5.15.5, part 2, does not use it.

**Proposition 5.19.12 (the property M at the level zero for $p = 0$).** Assume that $g_1, \dots, g_m$ is a basis of $G$. Let $w \in F$ be such that $x_1, \dots, x_m, w$ are algebraically independent over $k$, and assume that $w$ has a support. Then M($k(x, w)$) holds. This is the input B13 for $p = 0$.

Status: a result of this project, from Corollary 5.19.3 and Proposition 5.9.2 and Lemma 5.9.3. Lean: `T2CharZeroMaximal.finiteChainM_zero` (#737), which is `T2FiniteChainM.finiteChainM_holds 0` with `T2CharZeroMaximal.monomialAlgebraicallyMaximal_zero`. A reader outside the project has not checked the proof.

*Proof.* Since $G = \Gamma$, the union base is $B = h(k(x))$. Let $(a_n, c_n)$ be the support of $w$, and put $\delta = \sup_na_n$. The $a_n$ lie in $G = \Gamma$, they increase strictly, $c_n \in k^\times$, and $\nu(w - w_{(n)}) = a_{n + 1}$. The element $w$ is transcendental over $k(x)$. If $\delta < \infty$, then $\nu(w - c) < \delta$ for each $c \in B$, because the $a_n$ pass each value $\nu(w - c)$. So $w$ has the properties in Proposition 5.9.2, with $W = w$. If $\delta = \infty$, Proposition 5.9.2 has no other hypothesis. If $\delta < \infty$, its proof uses the algebraic maximality of $B = h(k(x))$ (Remark 5.9.5), in this form: each pseudo Cauchy sequence in $B$ with no limit in $B$ is of transcendental type. By [Kap42, Theorem 3] (Theorem 4.2.6), a pseudo Cauchy sequence of algebraic type with no limit in $B$ gives a proper immediate algebraic extension of $B$. By Corollary 5.19.3, part 1, there is no such extension. So the fact holds for $p = 0$, and Proposition 5.9.2 gives the states of $k(x, w)$. Lemma 5.9.3 gives M($k(x, w)$). $\square$

The Lean proof `T2FiniteChainM.hasPropertyM_of_isAlgebraicallyMaximalIn` of Proposition 5.9.2 takes (M1) as a hypothesis, and it uses this hypothesis directly in place of [Kap42, Theorem 3]. So for $p = 0$ the Lean proof needs only Corollary 5.19.3, part 1.

**Remark 5.19.13 (the other inputs for $p = 0$).** The input B6 has no content for $p = 0$, because there is no defect step. The inputs B4 (Lemma 3.55.15, part 4), B8 (Lemma 5.5.1, part 2), B11 (Lemma 5.5.2, parts 1 and 2, and step 4 of the proof of Theorem 5.5.3), B12 (Corollary 5.17.8) and B14 (Theorem 5.10.3) have Lean proofs for each $p$: `T2SupportSequence.completeSupport_holds 0`, `T2SupportSequence.supportSequence_holds 0`, `T2RationalSubfield.rationalSubfield_holds 0`, `T2MonomialTransform.chainM_holds` and `T2Transfer.transfer_holds 0`. The Lean proof of B6 for each $p$ is `T2CaseOneIrrational.defectStep_holds 0`. The handbook proofs of these inputs were written for a prime $p$. Where they use the algebraic maximality of $B$ or of a union base, Corollary 5.19.3 gives it for $p = 0$. Where they use roots of order $d$ prime to $p$, each $d \ge 1$ is allowed for $p = 0$.

### The theorem for $p = 0$

**Theorem 5.19.14 (Theorem 5.1.1 for $p = 0$).** Let $k$ be an algebraically closed field of characteristic $0$, and let $m \ge 1$. Let $(F, \nu)$ be a valued function field over $k$ with $\operatorname{trdeg}_kF = m + 1$, with a valuation of rank one and the residue field $k$. Assume that the value group $G = \Gamma_F$ has the rational rank $m$. Then M($F$) holds (Definition 3.45.3), and $\nu$ has local uniformization on $F$.

Status: local uniformization in characteristic $0$ is a theorem of Zariski [Zar40], for each valuation of a function field, and we do not claim that this part is new. The proof below is a result of this project. It is proved in Lean as `T2CharZero.propertyMTameCorankOne_zero` and `T2CharZero.localUniformizationTameCorankOne_zero` (#744). A reader outside the project has not checked the proof or the Lean proof.

*Proof.* Each of B1 to B14 holds for $p = 0$. B1 and B2 are Lemma 5.19.4. B3 is Theorem 5.19.11. B5 is Corollary 5.19.6. B7 is Proposition 5.19.7. B9 is Proposition 5.19.8. B10 is Proposition 5.19.9, part 2. B13 is Proposition 5.19.12. B4, B6, B8, B11, B12 and B14 are as in Remark 5.19.13. In Lean the fourteen statements are `T2CharZero.t2Hypotheses_zero`.

Proposition 5.18.2 is stated for each natural number $p$. We read its proof for $p = 0$. Since $G$ has the rational rank $m$, there are $x_1, \dots, x_m \in F$ whose values are linearly independent over $\mathbb{Z}$. If $G$ is finitely generated, then $G \cong \mathbb{Z}^m$, and we take values that form a basis of $G$. B2 gives a monomial map $\varphi$. Lemma 5.18.1 gives $w \in F$ such that $x_1, \dots, x_m, w$ are algebraically independent over $k$, $F \subseteq h(k(x, w))$, and $w$ has a full support. In its proof the case $\lambda < \infty$ is short for $p = 0$: B5 gives $n_0 = 1$ and no defect step, so $t$ is already a coordinate of $F^h$ over $B$ (Corollary 5.19.6). Put $E' = k(x, w)$. If $G$ is finitely generated, B13 gives M($E'$). If not, B12 gives M($E'$). The field $E'$ has the transcendence degree $m + 1$ over $k$, so $F | E'$ is finite, and it is separable. By Lemma 4.5.1, $E'$ is dense in $h(E')$, so it is dense in $F$. B14 gives M($F$). Lemma 3.45.6 gives local uniformization on $F$. $\square$

The proof does not use Target T1 (the input B0) for $p = 0$, and it does not use Zariski's theorem.

**Corollary 5.19.15 (Theorem 5.1.1 for each characteristic).** Let $k$ be an algebraically closed field of characteristic $p \ge 0$, and let $m \ge 1$. Let $(F, \nu)$ be a valued function field over $k$ with $\operatorname{trdeg}_kF = m + 1$, with a valuation of rank one and the residue field $k$. Assume that $G = \Gamma_F$ has the rational rank $m$, and if $p > 0$, assume that $\dim_{\mathbb{F}_p}G/pG = m$. Then M($F$) holds, and $\nu$ has local uniformization on $F$. In Lean, for each natural number $p$ and each $m$, the statements `PropertyMTameCorankOne p m` and `LocalUniformizationTameCorankOne p m` hold.

Status: a result of this project. Lean: `T2CharZero.propertyMTameCorankOne_all` and `T2CharZero.localUniformizationTameCorankOne_all` (#744). A reader outside the project has not checked the proof or the Lean proof.

*Proof.* The characteristic $p$ is $0$ or a prime. For a prime $p$ this is Theorem 5.1.1, with the proof of Section 5.18. For $p = 0$ it is Theorem 5.19.14. For the Lean statements with $p \ne 0$ not prime, no field has the characteristic $p$, and the statements hold with no content (Remark 5.18.4). $\square$

### Lean

The proof for $p = 0$ is in four modules of tamnd/singularity-lean.

- `T2CharZeroMaximal` (#737). The trace lemma `mem_of_isImmediateWithin_of_charZero` (Lemma 5.19.1, part 2), `isAlgebraicallyMaximalWithin_of_charZero` and `isAlgebraicallyMaximalIn_of_isHenselianIn_of_charZero` (Theorem 5.19.2 inside $\Omega$), and `valuation_natCast_eq_one_of_charZero` ($\nu(n) = 0$). Then `T2CharZeroMaximal.monomialAlgebraicallyMaximal_zero`, `T2CharZeroMaximal.unionBaseMaximal_zero` and `T2CharZeroMaximal.powerBaseMaximal_zero` (Corollary 5.19.3), and the fields `T2CharZeroMaximal.finiteChainM_zero` (B13), `T2CharZeroMaximal.perturbation_zero` (B9) and `T2CharZeroMaximal.tameDescent_zero` (B7).
- `T2CharZeroComplete` (#743). `T2CharZeroComplete.supportStep_zero` (Lemma 5.19.10), `T2CharZeroComplete.supportChoice_zero`, `T2CharZeroComplete.completeChoice_zero` (B3) and `T2CharZeroComplete.monomialChange_zero` (B10). The same pull request changes the hypothesis "$p$ prime" of some general theorems into the algebraic maximality of $B$: `T2SupportChoice.exists_supportStep` (now with an exponent $q$), `T2SupportChoice.supportChoice_of_supportStep`, `T2SupportChoice.index_le_finrank`, `T2CompleteChoice.completeChoice_of_supportChoice`, `T2SupportFiniteIndex.supportFiniteIndex_of_unionBaseMaximal` and `T2SupportFiniteIndex.monomialChange_of_unionBaseMaximal`.
- `T2CharZeroChain` (#744). `T2CharZeroChain.henselization_eq` (Proposition 5.19.5, part 1) and `T2CharZeroChain.chainExists_zero` (B5, Corollary 5.19.6).
- `T2CharZero` (#744). `T2CharZero.t2Hypotheses_zero` (the fourteen statements `T2Assembly.T2Hypotheses 0 m`), `T2CharZero.propertyMTameCorankOne_zero` and `T2CharZero.localUniformizationTameCorankOne_zero` (Theorem 5.19.14), and `T2CharZero.propertyMTameCorankOne_all` and `T2CharZero.localUniformizationTameCorankOne_all` (Corollary 5.19.15).

The proof of `T2CharZero.localUniformizationTameCorankOne_zero` is `T2Proof.localUniformizationTameCorankOne_of_propertyMTameCorankOne`, that is Lemma 3.45.6, so it does not use Target T1. The command `#print axioms` for the main theorems shows only `propext`, `Classical.choice` and `Quot.sound`. In the module `TameCorankOne` and in `formalization.yaml` the Lean statements `LocalUniformizationTameCorankOne` and `PropertyMTameCorankOne` have the status "proved".

### What this section does not prove

- No reader outside the project has checked the proofs of this section, the Lean proofs, or the translation of the Lean statements into the language of this section. The proofs are not published, and they are not in a journal.
- The proofs of Propositions 5.19.7 and 5.19.8 and of parts (a) and (c) of Theorem 5.19.11 are shorter than the Lean proofs, and they are not in Lean in this form. The Lean proofs follow the general routes of Sections 5.4 and 5.15 with the algebraic maximality of Corollary 5.19.3. Part 3 of Proposition 5.19.5 is not in Lean.
- The handbook proofs of B4, B8, B11, B12 and B14, of Lemma 5.18.1, of Lemma 5.15.5 and of Proposition 5.9.2 were written for a prime $p$. Remark 5.19.13 says how their uses of $p$ read for $p = 0$, and a search of these proofs found no other use of $p$. This section does not check them line by line for $p = 0$. Their Lean proofs hold for each $p$.
- It does not give a new proof of Zariski's theorem in general. It treats only the setting of Theorem 5.1.1: a valuation of rank one, with the residue field $k$ and the rational rank $m$ on a function field of transcendence degree $m + 1$.
- It does not treat Target T1 for $p = 0$. The proof does not need it.
- It does not treat Target T3, the wild case $\dim_{\mathbb{F}_p}G/pG < m$ of corank one in characteristic $p$. Target T3 is the hard part of the problem. Theorem 7.14.1 in Section 7.14 proves it, as a result of this project that no outside expert has read. Under the policy of Theorem 13.9.7 such results do not close the kernel K2 (Conjecture 2.7.11), so K2 stays open, and the open problem is not solved.

### Status

This section reports the Lean modules `T2CharZeroMaximal` (#737), `T2CharZeroComplete` (#743), `T2CharZeroChain` and `T2CharZero` (#744). Lemma 5.19.1, Theorem 5.19.2 and Corollary 5.19.3 give fact (M1) of Section 3.55 and the algebraic maximality of the union bases for $p = 0$. Their statements are known, and the proofs are results of this project. Lemma 5.19.4, Propositions 5.19.5, 5.19.7, 5.19.8, 5.19.9 and 5.19.12, Corollary 5.19.6, Lemma 5.19.10 and Theorem 5.19.11 give the inputs B1, B2, B3, B5, B7, B9, B10 and B13 for $p = 0$. They are results of this project. Theorem 5.19.14 and Corollary 5.19.15 are results of this project. For each natural number $p$ the Lean statements `LocalUniformizationTameCorankOne p m` and `PropertyMTameCorankOne p m` are proved in Lean as a result of this project (`T2CharZero.localUniformizationTameCorankOne_all` and `T2CharZero.propertyMTameCorankOne_all`). A reader outside the project has not checked them. Theorem 7.14.1 proves Target T3, as a result of this project that no outside expert has read (Section 7.14), and the open problem is not solved.

### Notes and references

The plan of this section comes from the research notes and from the Lean modules `T2CharZeroMaximal`, `T2CharZeroComplete`, `T2CharZeroChain` and `T2CharZero`. The trace lemma is the proof of `mem_of_isImmediateIn_of_coprime` for a prime $p$, with the condition on the degree replaced by the residue characteristic $0$. Propositions 5.19.5, 5.19.7 and 5.19.8 use Theorem 5.19.2 more directly than the Lean proofs.

- [Kap42] I. Kaplansky, Maximal fields with valuations, Duke Math. J. 9 (1942), 303 to 321. Used through Theorem 4.2.6 in Proposition 5.19.12 and in the Lean proof of Proposition 5.19.9, part 1. Not compared with the source here.
- [Kuh-book] F.-V. Kuhlmann, Valuation Theory, book in preparation. Used for the uniqueness of the extension of a henselian valuation, for henselizations, and for the classical form of Theorem 5.19.2. Not compared with the source here.
- [Zar40] O. Zariski, Local uniformization on algebraic varieties, Ann. of Math. 41 (1940). Cited for the theorem of local uniformization in characteristic $0$. Not compared with the source here.
- The formal proof: tamnd/singularity-lean, issue #580, with the pull requests #737 (`T2CharZeroMaximal`), #743 (`T2CharZeroComplete`) and #744 (`T2CharZeroChain` and `T2CharZero`), on top of #698 (`T2Proof`, Section 5.18).
